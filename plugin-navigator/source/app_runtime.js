/* Plugin Navigator — настольный runtime (Windows и macOS).
 * Хранит пользовательские данные в файле, делает резервные копии и обновляет
 * приложение изнутри. В обычном браузере модуль неактивен: всё работает как
 * раньше на localStorage, экран «О программе» просто сообщает об этом.
 */
(function () {
  'use strict';

  function hasNativeToken() {
    try {
      if (typeof window.NL_TOKEN === 'string' && window.NL_TOKEN.length > 0) return true;
      // tokenSecurity: one-time — после перезагрузки окна сервер отдаёт пустой
      // NL_TOKEN, а рабочий токен лежит в sessionStorage клиента Neutralino.
      return !!(window.sessionStorage && window.sessionStorage.getItem('NL_TOKEN'));
    } catch (e) { return false; }
  }
  const NL = (typeof Neutralino !== 'undefined' && Neutralino && typeof Neutralino.init === 'function' &&
    typeof window.NL_PORT === 'number' && hasNativeToken()) ? Neutralino : null;

  // Один и тот же рантайм используется в Windows- и macOS-сборках. В
  // браузере платформа нужна только для текстов; в тестах NL_ARGS[0] с .exe
  // даёт win32, поэтому старые сценарии остаются прежними.
  const PLATFORM = (function () {
    try {
      const declared = String(window.NL_PLATFORM || '').toLowerCase();
      if (declared) return declared;
    } catch (e) { /* noop */ }
    try {
      // Neutralino всегда определяет NL_OS: Darwin / Windows / Linux.
      const os = String(window.NL_OS || '').toLowerCase();
      if (os === 'darwin') return 'darwin';
      if (os === 'windows') return 'win32';
      if (os === 'linux') return 'linux';
    } catch (e) { /* noop */ }
    try {
      const ua = String((window.navigator && window.navigator.userAgent) || '');
      if (/Macintosh|Mac OS X|darwin/i.test(ua)) return 'darwin';
      if (/Windows|win32/i.test(ua)) return 'win32';
    } catch (e) { /* noop */ }
    try {
      const args = window.NL_ARGS || [];
      if (args.length && typeof args[0] === 'string' && /\.exe$/i.test(args[0])) return 'win32';
    } catch (e) { /* noop */ }
    return 'linux';
  })();
  const IS_MAC = PLATFORM === 'darwin';
  const IS_WIN = PLATFORM === 'win32';
  const PATH_SEP = IS_WIN ? '\\' : '/';
  const APP_EXE_NAME = 'Plugin_Navigator_Full.exe';
  const MAC_BINARY_NAME = 'Plugin_Navigator_Full';
  const UPDATE_RESOURCE_NAME = 'resources.neu';
  const DATA_FOLDER = 'PluginNavigator';
  const USER_FILE = 'userdata.json';
  const BACKUP_LIMIT = 10;
  const USER_SCHEMA = 2;
  const CHECK_INTERVAL_MS = 24 * 60 * 60 * 1000;
  const UPDATE_MANIFEST_URL = '__UPDATE_MANIFEST_URL__';
  const UPDATE_PAGE_URL = '__UPDATE_PAGE_URL__';

  const RT = {
    nl: !!NL,
    ready: false,
    error: '',
    dir: '',
    file: '',
    portable: false,
    size: 0,
    savedAt: '',
    saving: false,
    saveTimer: 0,
    backups: [],
    lastBackup: '',
    update: {
      state: 'idle', // idle | checking | none | available | downloading | ready | installing | error
      info: null,
      error: '',
      progress: 0,
      message: '',
      checkedAt: '',
      skipped: '',
      channelVersion: ''
    },
    pending: null,
    legacy: null
  };

  window.PN_RUNTIME = RT;

  /* ---------------------------------------------------------------- utils */

  function safeName(value) {
    return String(value == null ? '' : value);
  }

  function today() {
    const d = new Date();
    return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
  }

  function stamp() {
    const d = new Date();
    return today() + '_' + String(d.getHours()).padStart(2, '0') + '-' + String(d.getMinutes()).padStart(2, '0') + '-' + String(d.getSeconds()).padStart(2, '0');
  }

  function bytes(n) {
    const v = Number(n) || 0;
    if (v < 1024) return v + ' Б';
    if (v < 1024 * 1024) return (v / 1024).toFixed(1).replace('.0', '') + ' КБ';
    return (v / 1024 / 1024).toFixed(1).replace('.0', '') + ' МБ';
  }

  function parseVersion(value) {
    return safeName(value).split('-')[0].split('.').map(function (part) { return parseInt(part, 10) || 0; });
  }

  function compareVersions(a, b) {
    const left = parseVersion(a);
    const right = parseVersion(b);
    for (let i = 0; i < 3; i += 1) {
      if ((left[i] || 0) > (right[i] || 0)) return 1;
      if ((left[i] || 0) < (right[i] || 0)) return -1;
    }
    return 0;
  }

  function currentVersion() {
    try { return safeName(DB && DB.version); } catch (e) { return '0.0.0'; }
  }

  // Single decision point for the updater: 'available' only when the channel
  // really carries a newer build than the installed one.
  function updateStatusFor(manifestVersion, installed) {
    const channel = safeName(manifestVersion);
    if (!channel) return 'error';
    return compareVersions(channel, safeName(installed || currentVersion())) > 0 ? 'available' : 'none';
  }

  function showToast(text) {
    try { if (typeof toast === 'function') toast(text); } catch (e) { /* noop */ }
  }

  function pathJoin(base, name) {
    const root = safeName(base).replace(/[\\/]+$/, '');
    return root + PATH_SEP + safeName(name);
  }

  async function joinPath() {
    const parts = Array.prototype.slice.call(arguments);
    try { return await NL.filesystem.getJoinedPath.apply(null, parts); } catch (e) { return parts.join(PATH_SEP); }
  }

  function execOptions() {
    return { background: false };
  }

  async function run(command) {
    return NL.os.execCommand(command, execOptions());
  }

  /* ------------------------------------------------------------ file store */

  function buildPayload() {
    try {
      return {
        schema: 'plugin-navigator-user-data',
        schemaVersion: USER_SCHEMA,
        appVersion: currentVersion(),
        savedAt: new Date().toISOString(),
        data: {
          favorites: Array.from(state.favorites || []),
          owned: Array.from(state.owned || []),
          notes: state.notes || {},
          builder: state.builder || [],
          builderContext: { source: state.builderSource || '', preset: state.builderPreset || '' },
          savedChains: state.savedChains || [],
          sessionChecks: state.sessionChecks || {},
          sessionLead: state.sessionLead || '',
          aiBackend: state.aiBackend || 'webllm',
          aiOllamaModel: state.aiOllamaModel || ''
        }
      };
    } catch (e) {
      return null;
    }
  }

  function looksLikeUserData(doc) {
    const data = doc && typeof doc === 'object' ? (doc.data && typeof doc.data === 'object' ? doc.data : doc) : null;
    if (!data) return false;
    return ['favorites', 'owned', 'notes', 'builder', 'savedChains', 'sessionChecks'].some(function (key) {
      return Object.prototype.hasOwnProperty.call(data, key);
    });
  }

  function applyPayload(doc, silent) {
    const raw = doc && typeof doc === 'object' ? (doc.data && typeof doc.data === 'object' ? doc.data : doc) : null;
    if (!raw) return false;
    const has = function (key) { return Object.prototype.hasOwnProperty.call(raw, key); };
    try {
      if (has('favorites')) state.favorites = new Set((Array.isArray(raw.favorites) ? raw.favorites : []).filter(function (n) { return plugin_names_ui.has(n); }));
      if (has('owned')) state.owned = new Set((Array.isArray(raw.owned) ? raw.owned : []).filter(function (n) { return plugin_names_ui.has(n); }));
      if (has('notes')) state.notes = normalizeNotes(raw.notes || {});
      if (has('builder')) state.builder = normalizeBuilder(raw.builder || []);
      if (has('savedChains')) state.savedChains = normalizeSavedChains(raw.savedChains || []);
      if (has('sessionChecks')) state.sessionChecks = normalizeSessionChecks(raw.sessionChecks || {});
      if (has('sessionLead')) state.sessionLead = validSourceName(raw.sessionLead) ? raw.sessionLead : '';
      if (typeof raw.aiBackend === 'string') state.aiBackend = raw.aiBackend === 'ollama' ? 'ollama' : 'webllm';
      if (typeof raw.aiOllamaModel === 'string') state.aiOllamaModel = raw.aiOllamaModel;
      const context = (raw.builderContext && typeof raw.builderContext === 'object') ? raw.builderContext : {};
      const inferred = state.builder.find(function (x) { return validSourceName(x.source); });
      state.builderSource = validSourceName(context.source) ? context.source : (inferred ? inferred.source : '');
      state.builderPreset = (typeof context.preset === 'string' && DB.chains.some(function (c) { return c.id === context.preset; })) ? context.preset : '';
    } catch (e) {
      return false;
    }
    mirrorToLocalStorage();
    if (!silent) {
      try { render(); } catch (e) { /* noop */ }
    }
    return true;
  }

  function mirrorToLocalStorage() {
    const payload = buildPayload();
    if (!payload) return;
    const data = payload.data;
    try {
      localStorage.setItem('pn-favorites', JSON.stringify(data.favorites));
      localStorage.setItem('pn-owned', JSON.stringify(data.owned));
      localStorage.setItem('pn-notes', JSON.stringify(data.notes));
      localStorage.setItem('pn-builder', JSON.stringify(data.builder));
      localStorage.setItem('pn-builder-context', JSON.stringify(data.builderContext));
      localStorage.setItem('pn-saved-chains', JSON.stringify(data.savedChains));
      localStorage.setItem('pn-session-checks', JSON.stringify(data.sessionChecks));
      localStorage.setItem('pn-session-lead', JSON.stringify(data.sessionLead));
      localStorage.setItem('pn-ai-backend', JSON.stringify(data.aiBackend));
      localStorage.setItem('pn-ai-ollama-model', JSON.stringify(data.aiOllamaModel));
      localStorage.setItem('pn-mirror-saved-at', JSON.stringify(payload.savedAt));
    } catch (e) { /* noop */ }
  }

  function readLocalMirror() {
    return {
      savedAt: safeName(safeStore.get('pn-mirror-saved-at', '')),
      favorites: safeStore.get('pn-favorites', []),
      owned: safeStore.get('pn-owned', []),
      notes: safeStore.get('pn-notes', {}),
      builder: safeStore.get('pn-builder', []),
      builderContext: safeStore.get('pn-builder-context', {}),
      savedChains: safeStore.get('pn-saved-chains', []),
      sessionChecks: safeStore.get('pn-session-checks', {}),
      sessionLead: safeStore.get('pn-session-lead', ''),
      aiBackend: safeStore.get('pn-ai-backend', 'webllm'),
      aiOllamaModel: safeStore.get('pn-ai-ollama-model', '')
    };
  }

  function scheduleSave() {
    if (!RT.ready) return;
    if (RT.saveTimer) clearTimeout(RT.saveTimer);
    RT.saveTimer = setTimeout(function () { saveNow(); }, 600);
  }

  async function saveNow(force) {
    if (!RT.ready) return false;
    if (RT.saving && !force) return false;
    const payload = buildPayload();
    if (!payload) return false;
    RT.saving = true;
    const next = RT.file + '.next';
    try {
      await NL.filesystem.writeFile(next, JSON.stringify(payload, null, 2));
      const backupName = RT.file + '.bak';
      try { await NL.filesystem.remove(backupName); } catch (e) { /* нет файла */ }
      try { await NL.filesystem.move(RT.file, backupName); } catch (e) { /* первый запуск */ }
      await NL.filesystem.move(next, RT.file);
      RT.savedAt = payload.savedAt;
      try {
        const stats = await NL.filesystem.getStats(RT.file);
        RT.size = stats.size || 0;
      } catch (e) { /* noop */ }
      return true;
    } catch (e) {
      RT.error = 'Не удалось сохранить данные: ' + (e && e.message ? e.message : e);
      return false;
    } finally {
      RT.saving = false;
    }
  }

  async function listBackups() {
    try {
      const entries = await NL.filesystem.readDirectory(RT.dir);
      RT.backups = entries
        .filter(function (entry) { return entry.type === 'FILE' && /^userdata-.*\.json$/.test(entry.entry); })
        .map(function (entry) { return entry.entry; })
        .sort()
        .reverse();
    } catch (e) {
      RT.backups = [];
    }
    return RT.backups;
  }

  async function backupNow(reason) {
    if (!RT.ready) return '';
    try {
      await saveNow(true);
      const target = await joinPath(RT.dir, 'userdata-' + stamp() + '.json');
      await NL.filesystem.copy(RT.file, target, { overwrite: true });
      await listBackups();
      while (RT.backups.length > BACKUP_LIMIT) {
        const oldest = RT.backups.pop();
        try { await NL.filesystem.remove(await joinPath(RT.dir, oldest)); } catch (e) { /* noop */ }
      }
      RT.lastBackup = today();
      safeStore.set('pn-backup-date', RT.lastBackup);
      if (reason) showToast('Резервная копия: ' + reason);
      return target;
    } catch (e) {
      RT.error = 'Резервная копия не создана: ' + (e && e.message ? e.message : e);
      return '';
    }
  }

  async function restoreBackup(name) {
    if (!RT.ready || !/^userdata-[A-Za-z0-9._-]+\.json$/.test(name)) return false;
    try {
      const path = await joinPath(RT.dir, name);
      const text = await NL.filesystem.readFile(path);
      const doc = JSON.parse(text);
      if (!looksLikeUserData(doc)) {
        showToast('В файле нет данных Plugin Navigator');
        return false;
      }
      if (!applyPayload(doc, true)) return false;
      await saveNow(true);
      showToast('Данные восстановлены из ' + name);
      try { render(); } catch (e) { /* noop */ }
      return true;
    } catch (e) {
      RT.error = 'Не удалось восстановить копию: ' + (e && e.message ? e.message : e);
      showToast(RT.error);
      return false;
    }
  }

  async function maybeDailyBackup() {
    const last = safeName(safeStore.get('pn-backup-date', ''));
    if (last === today()) return;
    if (!RT.size) return;
    await backupNow('');
  }

  /* -------------------------------------------- перенос из прежних версий */

  // До 3.11.0 данные лежали в localStorage, а профиль WebView2 создавался
  // по имени EXE: у каждого релиза была своя папка. Здесь читаем leveldb
  // старых профилей и переносим найденное в userdata.json.
  const LEGACY_KEYS = {
    'pn-builder-context': 'builderContext',
    'pn-ai-ollama-model': 'aiOllamaModel',
    'pn-session-checks': 'sessionChecks',
    'pn-session-lead': 'sessionLead',
    'pn-saved-chains': 'savedChains',
    'pn-favorites': 'favorites',
    'pn-ai-backend': 'aiBackend',
    'pn-owned': 'owned',
    'pn-notes': 'notes',
    'pn-builder': 'builder',
  };
  const LEGACY_STORAGE_DIRS = [
    ['EBWebView', 'Default', 'Local Storage', 'leveldb'],
    ['Default', 'Local Storage', 'leveldb'],
    ['Local Storage', 'leveldb']
  ];

  function sliceJSONValue(text, start) {
    const first = text.charAt(start);
    if (first === '{' || first === '[') {
      const stack = [];
      let inString = false, escaped = false;
      for (let i = start; i < text.length; i += 1) {
        const ch = text.charAt(i);
        if (inString) {
          if (escaped) escaped = false;
          else if (ch === '\\') escaped = true;
          else if (ch === '"') inString = false;
          continue;
        }
        if (ch === '"') inString = true;
        else if (ch === '{') stack.push('}');
        else if (ch === '[') stack.push(']');
        else if (ch === '}' || ch === ']') {
          if (stack.pop() !== ch) return null;
          if (!stack.length) return text.slice(start, i + 1);
        }
      }
      return null;
    }
    if (first === '"') {
      let escaped = false;
      for (let i = start + 1; i < text.length; i += 1) {
        const ch = text.charAt(i);
        if (escaped) escaped = false;
        else if (ch === '\\') escaped = true;
        else if (ch === '"') return text.slice(start, i + 1);
      }
      return null;
    }
    if (/[-0-9]/.test(first)) {
      const match = /^-?[0-9]+(?:\.[0-9]+)?/.exec(text.slice(start, start + 24));
      return match ? match[0] : null;
    }
    if (/[tfn]/.test(first)) {
      const match = /^(true|false|null)/.exec(text.slice(start, start + 8));
      return match ? match[0] : null;
    }
    return null;
  }

  function extractLegacyValue(text, key) {
    let index = text.lastIndexOf(key);
    while (index >= 0) {
      let i = index + key.length;
      while (i < text.length && text.charCodeAt(i) < 32) i += 1;
      if (i < text.length && !/[-0-9A-Za-z_$]/.test(text.charAt(i))) {
        const slice = sliceJSONValue(text, i);
        if (slice) {
          try { return JSON.parse(slice); } catch (e) { /* пробуем следующее вхождение */ }
        }
      }
      if (index === 0) break;
      index = text.lastIndexOf(key, index - 1);
    }
    return undefined;
  }

  function decodeLegacyBytes(buffer) {
    if (!buffer) return '';
    let bytes = buffer;
    if (typeof bytes === 'string') return bytes;
    if (bytes instanceof ArrayBuffer) bytes = new Uint8Array(bytes);
    try {
      const utf16 = new TextDecoder('utf-16le').decode(bytes);
      const utf8 = new TextDecoder('utf-8').decode(bytes);
      const score = function (value) {
        return Object.keys(LEGACY_KEYS).filter(function (key) { return value.indexOf(key) >= 0; }).length;
      };
      return score(utf16) >= score(utf8) ? utf16 : utf8;
    } catch (e) {
      return '';
    }
  }

  function readLegacyValues(text) {
    const values = {};
    if (!text) return values;
    Object.keys(LEGACY_KEYS).forEach(function (key) {
      const value = extractLegacyValue(text, key);
      if (value !== undefined) values[LEGACY_KEYS[key]] = value;
    });
    return values;
  }

  async function legacyProfileDirs() {
    // Профили прежних Windows-версий на macOS не существуют.
    if (IS_MAC) return [];
    let root = '';
    try { root = await NL.os.getPath('data'); } catch (e) { return []; }
    const mine = APP_EXE_NAME.toLowerCase();
    let entries = [];
    try { entries = await NL.filesystem.readDirectory(root); } catch (e) { return []; }
    const dirs = [];
    for (const entry of entries) {
      const name = safeName(entry.entry);
      if (!/^Plugin_Navigator_Full.*\.exe$/i.test(name)) continue;
      if (name.toLowerCase() === mine) continue;
      const path = await joinPath(root, name);
      try {
        const stats = await NL.filesystem.getStats(path);
        if (stats && stats.isDirectory) dirs.push(path);
      } catch (e) { /* пропускаем */ }
    }
    return dirs.sort().reverse();
  }

  async function legacyValuesFrom(dir) {
    for (const rel of LEGACY_STORAGE_DIRS) {
      const storage = await joinPath.apply(null, [dir].concat(rel));
      let entries = [];
      try {
        const stats = await NL.filesystem.getStats(storage);
        if (!stats || !stats.isDirectory) continue;
        entries = await NL.filesystem.readDirectory(storage);
      } catch (e) { continue; }
      const values = {};
      for (const entry of entries) {
        if (entry.type !== 'FILE' || !/\.(ldb|log|sst)$/i.test(entry.entry)) continue;
        const file = await joinPath(storage, entry.entry);
        try {
          const buffer = await NL.filesystem.readBinaryFile(file);
          const parsed = readLegacyValues(decodeLegacyBytes(buffer));
          Object.keys(parsed).forEach(function (key) {
            if (!Object.prototype.hasOwnProperty.call(values, key)) values[key] = parsed[key];
          });
        } catch (e) { /* файл занят или пуст */ }
      }
      if (Object.keys(values).length) return values;
    }
    return {};
  }

  function legacyIsEmpty(values) {
    if (!values) return true;
    const counts = [
      Array.isArray(values.favorites) ? values.favorites.length : 0,
      Array.isArray(values.owned) ? values.owned.length : 0,
      Array.isArray(values.savedChains) ? values.savedChains.length : 0,
      Array.isArray(values.builder) ? values.builder.length : 0,
      values.notes && typeof values.notes === 'object' ? Object.keys(values.notes).length : 0
    ];
    return counts.reduce(function (sum, n) { return sum + n; }, 0) === 0;
  }

  function mergeUserValues(current, legacy) {
    const merged = Object.assign({}, legacy);
    if (!current) return merged;
    const union = function (a, b) { return Array.from(new Set([].concat(a || [], b || []))); };
    if (current.favorites || legacy.favorites) merged.favorites = union(legacy.favorites, current.favorites);
    if (current.owned || legacy.owned) merged.owned = union(legacy.owned, current.owned);
    if (current.notes || legacy.notes) merged.notes = Object.assign({}, legacy.notes || {}, current.notes || {});
    if (current.savedChains || legacy.savedChains) {
      const seen = new Set();
      merged.savedChains = [].concat(current.savedChains || [], legacy.savedChains || []).filter(function (chain) {
        const id = chain && (chain.id || chain.name);
        if (!id) return true;
        if (seen.has(id)) return false;
        seen.add(id);
        return true;
      });
    }
    if (Array.isArray(current.builder) && current.builder.length) merged.builder = current.builder;
    if (current.builderContext && (current.builderContext.source || current.builderContext.preset)) {
      merged.builderContext = current.builderContext;
    }
    // Значения по умолчанию не должны перекрывать перенесённые настройки.
    if (current.mode && current.mode !== 'simple') merged.mode = current.mode;
    if (current.sessionChecks && Object.keys(current.sessionChecks).length) merged.sessionChecks = current.sessionChecks;
    if (current.sessionLead) merged.sessionLead = current.sessionLead;
    if (current.aiBackend && current.aiBackend !== 'webllm') merged.aiBackend = current.aiBackend;
    if (current.aiOllamaModel) merged.aiOllamaModel = current.aiOllamaModel;
    return merged;
  }

  function legacyLabel(dir) {
    const name = safeName(dir).split(/[\\/]/).pop() || '';
    const match = /v([0-9]+\.[0-9]+\.[0-9]+)/i.exec(name);
    return match ? match[1] : name;
  }

  async function importLegacy(options) {
    const opts = options || {};
    if (!NL) return 0;
    const dirs = await legacyProfileDirs();
    for (const dir of dirs) {
      const values = await legacyValuesFrom(dir);
      if (legacyIsEmpty(values)) continue;
      const current = buildPayload();
      const merged = mergeUserValues(current ? current.data : null, values);
      if (!applyPayload(merged)) continue;
      if (RT.ready || opts.save !== false) await saveNow(true);
      RT.legacy = {
        at: new Date().toISOString(),
        from: legacyLabel(dir),
        notes: Object.keys(merged.notes || {}).length,
        chains: (merged.savedChains || []).length,
        favorites: (merged.favorites || []).length
      };
      try {
        const stats = await NL.filesystem.getStats(RT.file);
        RT.size = stats.size || 0;
      } catch (e) { /* noop */ }
      if (opts.toast !== false) {
        showToast('Данные перенесены из ' + RT.legacy.from + ': заметок ' + RT.legacy.notes + ', цепочек ' + RT.legacy.chains);
      }
      return 1 + Object.keys(merged).length * 0;
    }
    return 0;
  }

  function exeDir() {
    // macOS: бинарник и resources.neu лежат в Contents/MacOS, NL_PATH
    // указывает именно туда. Windows: имя EXE берём из NL_ARGS[0].
    if (IS_MAC) return window.NL_PATH || '';
    try {
      const args = window.NL_ARGS || [];
      if (args.length && typeof args[0] === 'string' && /\.exe$/i.test(args[0])) {
        return args[0].replace(/[\\/][^\\/]+$/, '');
      }
    } catch (e) { /* noop */ }
    return window.NL_PATH || '';
  }

  function exePath() {
    // На macOS обновляется не бинарник, а resources.neu рядом с ним.
    if (IS_MAC) return pathJoin(window.NL_PATH || '', UPDATE_RESOURCE_NAME);
    try {
      const args = window.NL_ARGS || [];
      if (args.length && typeof args[0] === 'string' && /\.exe$/i.test(args[0])) return args[0];
    } catch (e) { /* noop */ }
    return pathJoin(window.NL_PATH || '', APP_EXE_NAME);
  }

  async function initStore() {
    if (!NL) return;
    let base = '';
    try {
      const dataRoot = await NL.os.getPath('data');
      base = await joinPath(dataRoot, DATA_FOLDER);
    } catch (e) {
      RT.error = 'Не удалось определить папку данных: ' + (e && e.message ? e.message : e);
      return;
    }
    RT.portable = false;
    try {
      const portableFlag = await joinPath(exeDir(), 'portable.txt');
      const stats = await NL.filesystem.getStats(portableFlag);
      if (stats && stats.isFile) {
        RT.portable = true;
        base = await joinPath(exeDir(), 'data');
      }
    } catch (e) { /* обычный режим */ }
    try { await NL.filesystem.createDirectory(base); } catch (e) { /* уже есть */ }
    RT.dir = base;
    RT.file = await joinPath(base, USER_FILE);

    let loaded = null;
    let legacyImported = false;
    try {
      const text = await NL.filesystem.readFile(RT.file);
      if (text && text.trim()) loaded = JSON.parse(text);
    } catch (e) { loaded = null; }

    if (loaded && looksLikeUserData(loaded)) {
      const fileSavedAt = safeName(loaded.savedAt);
      const mirrorSavedAt = safeName(safeStore.get('pn-mirror-saved-at', ''));
      if (fileSavedAt && mirrorSavedAt && fileSavedAt < mirrorSavedAt) {
        await saveNow(true);
      } else {
        applyPayload(loaded, true);
      }
      RT.savedAt = fileSavedAt;
    } else {
      const mirror = readLocalMirror();
      const hasData = (mirror.favorites && mirror.favorites.length) || (mirror.owned && mirror.owned.length) ||
        (mirror.notes && Object.keys(mirror.notes).length) || (mirror.savedChains && mirror.savedChains.length) ||
        (mirror.builder && mirror.builder.length);
      if (hasData) {
        applyPayload(mirror, true);
        await saveNow(true);
      } else if (loaded) {
        applyPayload(loaded, true);
      } else {
        // Первый запуск после смены имени EXE: данные могли остаться
        // в профиле прежней версии — переносим их сами.
        try { await importLegacy({ toast: true }); } catch (e) { /* профиль недоступен */ }
        legacyImported = !!RT.legacy;
      }
    }

    try {
      const stats = await NL.filesystem.getStats(RT.file);
      RT.size = stats.size || 0;
    } catch (e) { RT.size = 0; }

    await listBackups();
    RT.ready = true;
    if (legacyImported) await saveNow(true);
    const originalSet = safeStore.set.bind(safeStore);
    safeStore.set = function (key, value) {
      const result = originalSet(key, value);
      scheduleSave();
      return result;
    };
    await maybeDailyBackup();
  }

  /* -------------------------------------------------------------- updater */

  function manifestUrl() {
    return safeName(UPDATE_MANIFEST_URL);
  }

  function skippedVersion() {
    return safeName(safeStore.get('pn-update-skip', ''));
  }

  function setUpdate(patch) {
    Object.assign(RT.update, patch);
    try { if (typeof renderContent === 'function') renderContent(); } catch (e) { /* noop */ }
  }

  async function ensureUpdatesDir() {
    const dir = await joinPath(RT.dir, 'updates');
    try { await NL.filesystem.createDirectory(dir); } catch (e) { /* уже есть */ }
    return dir;
  }

  function directDownloadUrl(url) {
    const value = safeName(url);
    // Google Drive отдаёт большие файлы через страницу подтверждения. Прямой
    // usercontent-адрес с confirm=t отдаёт сам файл и не зависит от cookie.
    let match = /drive\.google\.com\/(?:uc\?[^#]*?id=|file\/d\/)([A-Za-z0-9_-]{10,})/.exec(value);
    if (!match) return value;
    return 'https://drive.usercontent.google.com/download?id=' + match[1] + '&export=download&confirm=t';
  }

  async function runDownload(url, target, timeoutSeconds) {
    const limit = timeoutSeconds || 900;
    const direct = directDownloadUrl(url);
    const curlArgs = ' -L --fail --silent --show-error --retry 2 --max-time ' + limit +
      ' -o "' + target + '" "' + direct + '"';
    const commands = IS_MAC
      ? ['curl' + curlArgs]
      : [
        'curl.exe' + curlArgs,
        `powershell.exe -NoProfile -NonInteractive -Command "Invoke-WebRequest -UseBasicParsing -Uri '${direct}' -OutFile '${target}'"`
      ];
    let result = null;
    for (const command of commands) {
      result = await run(command);
      if (result.exitCode === 0) return result;
    }
    const detail = (result && result.stdErr || '').trim().split('\n').pop() || ('код ' + (result && result.exitCode));
    throw new Error('загрузка не удалась: ' + detail);
  }

  async function downloadTo(url, target, expectedSize) {
    await ensureUpdatesDir();
    try { await NL.filesystem.remove(target); } catch (e) { /* нет файла */ }
    await runDownload(url, target, 900);
    const stats = await NL.filesystem.getStats(target);
    if (!stats || !stats.isFile) throw new Error('файл не скачался');
    if (expectedSize && stats.size !== expectedSize) {
      throw new Error('размер не совпадает: ' + stats.size + ' вместо ' + expectedSize);
    }
    return stats.size;
  }

  async function sha256File(path) {
    const buffer = await NL.filesystem.readBinaryFile(path);
    const digest = await crypto.subtle.digest('SHA-256', buffer);
    return Array.from(new Uint8Array(digest)).map(function (b) { return b.toString(16).padStart(2, '0'); }).join('');
  }

  async function fetchManifest() {
    const url = manifestUrl();
    if (!url) throw new Error('канал обновлений не настроен');
    const target = await joinPath(RT.dir, 'updates', 'latest.json');
    await ensureUpdatesDir();
    try {
      await runDownload(url, target, 120);
    } catch (e) {
      throw new Error('нет связи с сервером обновлений');
    }
    const text = await NL.filesystem.readFile(target);
    const doc = JSON.parse(text);
    if (!doc || !doc.version) throw new Error('манифест обновления повреждён');
    return doc;
  }

  async function checkForUpdates(manual) {
    if (!NL) {
      if (manual) showToast('Обновление доступно в настольной версии');
      return null;
    }
    if (!RT.ready) {
      RT.update.state = 'error';
      RT.update.error = 'Хранилище данных ещё не готово';
      if (manual) setUpdate({});
      return null;
    }
    RT.update.state = 'checking';
    RT.update.error = '';
    if (manual) setUpdate({ message: 'Проверяем обновления…' });
    try {
      const doc = await fetchManifest();
      const version = safeName(doc.version);
      RT.update.checkedAt = new Date().toISOString();
      RT.update.channelVersion = version;
      safeStore.set('pn-update-checked', RT.update.checkedAt);
      if (updateStatusFor(version, currentVersion()) === 'none') {
        RT.update.state = 'none';
        RT.update.info = null;
        setUpdate({ message: 'Установлена последняя версия ' + currentVersion() });
        if (manual) showToast('Установлена последняя версия ' + currentVersion() + '. В канале: ' + version + '.');
        return null;
      }
      RT.update.state = 'available';
      RT.update.info = doc;
      if (skippedVersion() === version) {
        RT.update.state = 'available';
      }
      setUpdate({ message: 'Доступна версия ' + version });
      return doc;
    } catch (e) {
      RT.update.state = 'error';
      RT.update.error = e && e.message ? e.message : String(e);
      setUpdate({ message: 'Не удалось проверить обновления' });
      return null;
    }
  }

  async function maybeAutoCheck() {
    const last = safeName(safeStore.get('pn-update-checked', ''));
    if (last) {
      const age = Date.now() - Date.parse(last);
      if (Number.isFinite(age) && age < CHECK_INTERVAL_MS) return;
    }
    const doc = await checkForUpdates(false);
    if (doc && safeName(doc.version) !== skippedVersion()) {
      showToast('Доступно обновление ' + doc.version + ' — «Ещё → О программе»');
    }
  }

  function windowsAsset(info) {
    if (!info || !info.windows || !info.windows.zip) return null;
    return info.windows.zip;
  }

  function macResourcesAsset(info) {
    if (!info || !info.macos || !info.macos.resources) return null;
    return info.macos.resources;
  }

  function macZipAsset(info) {
    if (!info || !info.macos || !info.macos.zip) return null;
    return info.macos.zip;
  }

  function updateAsset(info) {
    if (!IS_MAC) return windowsAsset(info);
    // Для macOS основной вариант — полный ZIP: внутри resources.neu лежит
    // сжатым, поэтому обновление весит ~8 МБ, а не ~50 МБ.
    return macResourcesAsset(info) || macZipAsset(info);
  }

  async function installUpdate() {
    const info = RT.update.info;
    const asset = updateAsset(info);
    if (!info || !asset) {
      RT.update.state = 'error';
      RT.update.error = IS_MAC
        ? 'В манифесте нет файла resources.neu для macOS'
        : 'В манифесте нет данных для Windows';
      setUpdate({});
      return false;
    }
    const updatesDir = await joinPath(RT.dir, 'updates');
    const macResourceOnly = IS_MAC && !!(info.macos && info.macos.resources) &&
      asset === info.macos.resources;
    const fallbackName = IS_MAC
      ? (macResourceOnly
        ? ('Plugin_Navigator_' + info.version + '_resources.neu')
        : ('Plugin_Navigator_Full_v' + info.version + '_macOS_universal.zip'))
      : ('Plugin_Navigator_Full_v' + info.version + '_Windows_x64.zip');
    const assetPath = await joinPath(updatesDir, asset.name || fallbackName);
    RT.update.state = 'downloading';
    RT.update.progress = 0;
    setUpdate({ message: 'Скачиваем ' + info.version + '…' });
    try {
      await downloadTo(asset.url, assetPath, asset.size);
      RT.update.progress = 60;
      RT.update.message = 'Проверяем файл…';
      setUpdate({});
      const hash = await sha256File(assetPath);
      if (safeName(asset.sha256).toLowerCase() !== hash) {
        throw new Error('контрольная сумма не совпала');
      }
      RT.update.progress = 75;
      await backupNow('перед обновлением на ' + info.version);
      RT.update.progress = 90;
      RT.update.state = 'installing';
      setUpdate({ message: 'Устанавливаем ' + info.version + '…' });

      let swapped;
      if (IS_MAC) {
        let newResource = assetPath;
        if (!macResourceOnly) {
          const extractDir = await joinPath(updatesDir, 'unpacked');
          try { await NL.filesystem.remove(extractDir); } catch (e) { /* нет папки */ }
          await NL.filesystem.createDirectory(extractDir);
          const member = 'Plugin Navigator.app/Contents/MacOS/resources.neu';
          const unzip = await run('unzip -o -q "' + assetPath + '" "' + member + '" -d "' + extractDir + '"');
          if (unzip.exitCode !== 0) {
            throw new Error('не удалось распаковать resources.neu: ' +
              ((unzip.stdErr || '').trim().split('\n').pop() || 'unzip'));
          }
          newResource = await joinPath(extractDir, 'Plugin Navigator.app', 'Contents', 'MacOS', 'resources.neu');
        }
        swapped = await swapMacResources(newResource);
        if (!swapped) throw new Error('не удалось заменить resources.neu');
      } else {
        const extractDir = await joinPath(updatesDir, 'unpacked');
        try { await NL.filesystem.remove(extractDir); } catch (e) { /* нет папки */ }
        await NL.filesystem.createDirectory(extractDir);
        const exeName = safeName((info.windows && info.windows.exe) || APP_EXE_NAME);
        const tar = await run('tar.exe -xf "' + assetPath + '" -C "' + extractDir + '" "' + exeName + '"');
        if (tar.exitCode !== 0) {
          throw new Error('не удалось распаковать архив: ' + ((tar.stdErr || '').trim().split('\n').pop() || 'tar'));
        }
        const newExe = await joinPath(extractDir, exeName);
        swapped = await swapExecutable(exePath(), newExe, assetPath);
        if (!swapped) throw new Error('не удалось заменить файл программы');
      }

      safeStore.set('pn-update-pending', { version: safeName(info.version), from: currentVersion(), startedAt: new Date().toISOString() });
      RT.update.progress = 100;
      RT.update.state = 'ready';
      setUpdate({ message: 'Готово, перезапускаем…' });
      setTimeout(function () { restartApp(); }, 900);
      return true;
    } catch (e) {
      RT.update.state = 'error';
      RT.update.error = e && e.message ? e.message : String(e);
      setUpdate({ message: 'Обновление не установлено' });
      return false;
    }
  }

  async function swapMacResources(newResource) {
    const target = exePath();
    const previous = target + '.previous';
    try {
      try { await NL.filesystem.remove(previous); } catch (e) { /* нет файла */ }
      await NL.filesystem.move(target, previous);
      try {
        await NL.filesystem.copy(newResource, target, { overwrite: true });
      } catch (copyError) {
        // Не оставляем приложение без рабочего resources.neu.
        try { await NL.filesystem.move(previous, target); } catch (e) { /* noop */ }
        return false;
      }
      return true;
    } catch (e) {
      return false;
    }
  }

  async function swapExecutable(target, newExe, zipPath) {
    const previous = target + '.previous';
    try {
      try { await NL.filesystem.remove(previous); } catch (e) { /* нет файла */ }
      await NL.filesystem.move(target, previous);
      await NL.filesystem.copy(newExe, target, { overwrite: true });
      return true;
    } catch (e) {
      return await swapWithScript(target, newExe, previous);
    }
  }

  async function swapWithScript(target, newExe, previous) {
    try {
      const scriptPath = await joinPath(RT.dir, 'updates', 'apply-update.cmd');
      const pid = await NL.app.getProcessId();
      const lines = [
        '@echo off',
        'setlocal',
        'set "TARGET=' + target + '"',
        'set "NEW=' + newExe + '"',
        'set "PREV=' + previous + '"',
        'set "PID=' + pid + '"',
        ':wait',
        'tasklist /FI "PID eq %PID%" 2>nul | find "%PID%" >nul',
        'if not errorlevel 1 (',
        '  timeout /t 1 /nobreak >nul',
        '  goto wait',
        ')',
        'if exist "%PREV%" del /f /q "%PREV%" >nul 2>nul',
        'move /y "%TARGET%" "%PREV%" >nul 2>nul',
        'copy /y "%NEW%" "%TARGET%" >nul 2>nul',
        'start "" "%TARGET%"',
        '(goto) 2>nul & del "%~f0"'
      ];
      await NL.filesystem.writeFile(scriptPath, lines.join('\r\n'));
      await NL.os.spawnProcess('cmd.exe /c "' + scriptPath + '"', {});
      setTimeout(function () { NL.app.exit(); }, 800);
      return true;
    } catch (e) {
      return false;
    }
  }

  async function restartApp() {
    try {
      if (NL && typeof NL.app.restartProcess === 'function') {
        NL.app.restartProcess();
        return;
      }
    } catch (e) { /* noop */ }
    // Neutralino 6.10 не умеет restartProcess: запускаем новый экземпляр
    // и только потом закрываем старый. На macOS — через LaunchServices,
    // чтобы приложение стартовало как обычный .app, а не как бинарник.
    try {
      if (IS_MAC) {
        const dir = exeDir();
        const bundle = dir.replace(/[\\/]Contents[\\/]MacOS[\\/]?$/, '');
        if (bundle && bundle !== dir) {
          await NL.os.spawnProcess('open -n "' + bundle + '"', {});
        }
      } else if (IS_WIN) {
        await NL.os.spawnProcess('"' + exePath() + '"', {});
      }
    } catch (e) { /* ниже всё равно выходим */ }
    setTimeout(function () { try { if (NL) NL.app.exit(); } catch (e) { /* noop */ } }, 400);
  }

  async function previousExists() {
    try {
      const stats = await NL.filesystem.getStats(exePath() + '.previous');
      return !!(stats && stats.isFile);
    } catch (e) {
      return false;
    }
  }

  async function rollback() {
    try {
      const target = exePath();
      const previous = target + '.previous';
      const failed = target + '.failed';
      try { await NL.filesystem.remove(failed); } catch (e) { /* нет файла */ }
      await NL.filesystem.move(target, failed);
      await NL.filesystem.move(previous, target);
      safeStore.set('pn-update-pending', {});
      showToast('Возвращаемся на предыдущую версию…');
      setTimeout(restartApp, 600);
      return true;
    } catch (e) {
      showToast('Не удалось вернуться: ' + (e && e.message ? e.message : e));
      return false;
    }
  }

  function pendingInfo() {
    const raw = safeStore.get('pn-update-pending', null);
    if (!raw || typeof raw !== 'object') return null;
    return raw;
  }

  async function bootCheck() {
    const pending = pendingInfo();
    if (!pending || !pending.version) return;
    if (safeName(pending.version) === currentVersion()) {
      // Обновление применилось: отмечаем успех и чистим маркер.
      setTimeout(function () { safeStore.set('pn-update-pending', {}); }, 20000);
      return;
    }
    RT.pending = pending;
    showToast('Обновление до ' + pending.version + ' не применилось');
  }

  /* ------------------------------------------------------------------ ui */

  function updateCard() {
    const u = RT.update;
    const parts = [];
    parts.push('<div class="panel"><h3>Версия и обновления</h3>');
    parts.push('<p class="muted">Установлено: <b>' + escapeHTML(currentVersion()) + '</b>' +
      (RT.nl ? (IS_MAC ? ' · macOS-приложение' : ' · Windows-приложение') : ' · браузерная версия') +
      (u.channelVersion ? ' · в канале: <b>' + escapeHTML(u.channelVersion) + '</b>' : '') + '</p>');
    if (!RT.nl) {
      parts.push('<p class="muted">Это браузерная версия: обновление ставится вручную. Скачайте новый HTML или сборку для своей платформы по кнопке ниже, данные и цепочки останутся в браузере.</p>');
      parts.push('<div class="toolbar"><button class="primary" id="updateOpenPage">Скачать новую версию</button></div>');
    } else if (!manifestUrl()) {
      parts.push('<p class="muted">Канал обновлений не настроен в этой сборке.</p>');
    }
    if (u.state === 'checking') {
      parts.push('<p>Проверяем обновления…</p>');
    } else if (u.state === 'available' && u.info) {
      const notes = Array.isArray(u.info.notes) ? u.info.notes : [];
      parts.push('<div class="notice"><b>Доступна версия ' + escapeHTML(u.info.version) + '</b>' +
        (u.info.released ? ' · ' + escapeHTML(u.info.released) : '') +
        (updateAsset(u.info) && updateAsset(u.info).size ? ' · ' + bytes(updateAsset(u.info).size) : '') + '</div>');
      if (notes.length) {
        parts.push('<ul>' + notes.map(function (n) { return '<li>' + escapeHTML(n) + '</li>'; }).join('') + '</ul>');
      }
      parts.push('<div class="toolbar"><button class="primary" id="updateInstall">Обновить и перезапустить</button>' +
        '<button class="ghost" id="updateSkip">Пропустить эту версию</button></div>');
    } else if (u.state === 'downloading' || u.state === 'installing' || u.state === 'ready') {
      parts.push('<p>' + escapeHTML(u.message || 'Обновляемся…') + '</p>');
      parts.push('<div class="notice">Данные сохраняются в отдельную папку и не затрагиваются.</div>');
    } else if (u.state === 'none') {
      parts.push('<p class="muted">Установлена последняя версия' + (u.channelVersion ? ' (' + escapeHTML(u.channelVersion) + ')' : '') + '.</p>');
    } else if (u.state === 'error') {
      parts.push('<p class="muted">Не удалось проверить обновления: ' + escapeHTML(u.error || 'нет связи') + '</p>');
    }
    if (RT.nl) {
      parts.push('<div class="toolbar"><button class="ghost" id="updateCheck">Проверить обновления</button>' +
        '<button class="ghost" id="updateOpenPage">Скачать вручную</button>' +
        ((u.info && u.info.version === skippedVersion()) ? '<button class="ghost" id="updateUnskip">Вернуть пропущенную</button>' : '') + '</div>');
      if (RT.update.checkedAt) parts.push('<p class="muted" style="font-size:12px">Проверено: ' + escapeHTML(new Date(RT.update.checkedAt).toLocaleString('ru')) + '</p>');
    }
    if (RT.pending && RT.pending.version) {
      parts.push('<div class="notice">Предыдущее обновление до ' + escapeHTML(RT.pending.version) + ' не применилось. Можно вернуть предыдущую версию.</div>');
    }
    parts.push('</div>');
    return parts.join('');
  }

  function dataCard() {
    const parts = [];
    parts.push('<div class="panel"><h3>Ваши данные</h3>');
    if (!RT.nl) {
      parts.push('<p class="muted">В браузере данные хранятся в localStorage этого браузера. Резервная копия — кнопка «Резервная копия» в разделе «Ещё».</p>');
      parts.push('</div>');
      return parts.join('');
    }
    parts.push('<p class="muted">Заметки, цепочки, избранное и «у меня есть» лежат отдельным файлом и не зависят от версии программы.</p>');
    parts.push('<p class="muted">Папка: <b>' + escapeHTML(RT.dir || '—') + '</b><br>Файл: ' + escapeHTML(USER_FILE) +
      (RT.size ? ' · ' + bytes(RT.size) : '') + (RT.portable ? ' · портативный режим' : '') + '</p>');
    if (RT.savedAt) parts.push('<p class="muted" style="font-size:12px">Последнее сохранение: ' + escapeHTML(new Date(RT.savedAt).toLocaleString('ru')) + '</p>');
    parts.push('<p class="muted" style="font-size:12px">Резервных копий: ' + RT.backups.length + (RT.lastBackup ? ' · сегодня сделана' : '') + '</p>');
    if (RT.backups.length) {
      parts.push('<div style="margin:8px 0 10px"><b style="font-size:13px">Сохранённые копии</b><div style="display:grid;gap:6px;margin-top:7px">' +
        RT.backups.slice(0, 8).map(function (name) {
          return '<div class="toolbar" style="margin:0;gap:8px;align-items:center"><button class="ghost" data-restore-backup="' + escapeHTML(name) + '" style="padding:4px 9px">Восстановить</button><span class="muted" style="font-size:12px">' + escapeHTML(name.replace(/^userdata-/, '').replace(/\.json$/, '')) + '</span></div>';
        }).join('') + '</div><p class="muted" style="font-size:12px;margin:7px 0 0">Восстановление заменит текущие избранное, заметки и цепочки данными из копии. Сначала будет создана ещё одна копия текущего состояния.</p></div>');
    }
    if (RT.legacy) {
      parts.push('<p class="muted" style="font-size:12px">Перенесено из версии ' + escapeHTML(RT.legacy.from) + ': заметок ' +
        RT.legacy.notes + ', цепочек ' + RT.legacy.chains + ', избранного ' + RT.legacy.favorites + '.</p>');
    }
    parts.push('<div class="toolbar"><button class="ghost" id="dataBackup">Сделать резервную копию</button>' +
      '<button class="ghost" id="dataExport">Скачать JSON</button>' +
      '<button class="ghost" id="dataImport">Восстановить из JSON</button>' +
      '<button class="ghost" id="dataFolder">Открыть папку</button>' +
      '<button class="ghost" id="dataLegacy">Перенести из прежней версии</button>' +
      '<button class="ghost" id="dataRollback"' + (RT.pending ? '' : ' hidden') + '>Вернуть предыдущую версию</button></div>');
    parts.push('<p class="muted" style="font-size:12px">Кнопка возврата меняет EXE на сохранённый перед последним обновлением (например, 3.15.3 → 3.15.2). Ваши данные при этом не откатываются.</p>');
    parts.push('<input type="file" id="dataImportFile" accept="application/json,.json" hidden>');
    if (RT.error) parts.push('<p class="muted">' + escapeHTML(RT.error) + '</p>');
    parts.push('</div>');
    return parts.join('');
  }

  function escapeHTML(value) {
    return String(value == null ? '' : value).replace(/[&<>"']/g, function (ch) {
      return ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[ch];
    });
  }

  function aboutView() {
    return '<div class="section-head"><div><h2>О программе</h2><p>Версия, обновление изнутри и хранение ваших данных.</p></div></div>' +
      '<div class="grid">' + updateCard() + dataCard() + '</div>' +
      '<div class="panel" style="margin-top:14px"><h3>Что нового</h3>' +
      '<p class="muted">Версия ' + escapeHTML(currentVersion()) + ': один интерфейс без режимов, один конструктор, каталог порциями по 24, вкладки карточки Быстро / Настройки / Controls / Подробнее, восстановление из резервных копий и возврат на предыдущую версию.</p>' +
      '<p class="muted" style="font-size:12px">Обновления ставятся только по кнопке. Программа не подписана сертификатом, поэтому SmartScreen может предупредить при первом запуске.</p></div>';
  }

  async function attachAbout() {
    if (!RT.ready && NL) return;
    const check = document.getElementById('updateCheck');
    if (check) check.onclick = function () { checkForUpdates(true); };
    const install = document.getElementById('updateInstall');
    if (install) install.onclick = function () { installUpdate(); };
    const skip = document.getElementById('updateSkip');
    if (skip) skip.onclick = function () {
      if (!RT.update.info) return;
      safeStore.set('pn-update-skip', safeName(RT.update.info.version));
      showToast('Версия ' + RT.update.info.version + ' пропущена');
      renderContent();
    };
    const unskip = document.getElementById('updateUnskip');
    if (unskip) unskip.onclick = function () { safeStore.set('pn-update-skip', ''); renderContent(); };
    const openPage = document.getElementById('updateOpenPage');
    if (openPage) openPage.onclick = function () {
      const url = (RT.update.info && RT.update.info.downloadPage) || UPDATE_PAGE_URL;
      if (!url) return;
      if (NL) NL.os.open(url); else window.open(url, '_blank');
    };
    const backup = document.getElementById('dataBackup');
    if (backup) backup.onclick = function () { backupNow('вручную'); renderContent(); };
    const exportBtn = document.getElementById('dataExport');
    if (exportBtn) exportBtn.onclick = function () { try { exportUserData(); } catch (e) { showToast('Экспорт недоступен'); } };
    const importBtn = document.getElementById('dataImport');
    const importFile = document.getElementById('dataImportFile');
    if (importBtn && importFile) {
      importBtn.onclick = function () { importFile.click(); };
      importFile.onchange = function () {
        try { importUserDataFile(importFile.files && importFile.files[0]); } catch (e) { showToast('Файл не подошёл'); }
        importFile.value = '';
      };
    }
    const legacyBtn = document.getElementById('dataLegacy');
    if (legacyBtn) legacyBtn.onclick = async function () {
      legacyBtn.disabled = true;
      const found = await importLegacy({ toast: true });
      legacyBtn.disabled = false;
      if (!found) showToast('Профилей прежних версий с данными не найдено');
      setUpdate({});
    };
    const folder = document.getElementById('dataFolder');
    if (folder) folder.onclick = function () { if (NL && RT.dir) NL.os.open(RT.dir); };
    const restoreButtons = document.querySelectorAll('[data-restore-backup]');
    Array.prototype.forEach.call(restoreButtons, function (btn) {
      btn.onclick = async function () {
        const name = btn.getAttribute('data-restore-backup') || '';
        if (!confirm('Восстановить данные из копии ' + name + '? Текущие данные будут заменены.')) return;
        btn.disabled = true;
        await backupNow('перед восстановлением');
        const ok = await restoreBackup(name);
        if (ok) renderContent();
        btn.disabled = false;
      };
    });
    const rollbackBtn = document.getElementById('dataRollback');
    if (rollbackBtn) rollbackBtn.onclick = function () { rollback(); };
    if (RT.nl) {
      const hasPrevious = await previousExists();
      if (!hasPrevious && rollbackBtn && !rollbackBtn.hidden) rollbackBtn.hidden = true;
    }
  }

  /* ---------------------------------------------------------------- boot */

  async function boot() {
    if (!NL) {
      RT.ready = true;
      return;
    }
    try {
      NL.init();
      await initStore();
      await bootCheck();
      setTimeout(function () { maybeAutoCheck(); }, 4000);
    } catch (e) {
      RT.error = e && e.message ? e.message : String(e);
      RT.ready = true;
    }
  }

  window.aboutView = aboutView;
  window.attachAbout = attachAbout;
  window.PN_PLATFORM = PLATFORM;
  window.PN_CHECK_UPDATES = checkForUpdates;
  window.PN_UPDATE_STATUS = updateStatusFor;
  window.PN_COMPARE_VERSIONS = compareVersions;
  window.PN_CURRENT_VERSION = currentVersion;
  window.PN_INSTALL_UPDATE = installUpdate;
  window.PN_BACKUP_NOW = backupNow;
  window.PN_RESTORE_BACKUP = restoreBackup;
  window.PN_IMPORT_LEGACY = importLegacy;

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', boot);
  } else {
    boot();
  }
})();
