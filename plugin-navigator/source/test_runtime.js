/* Проверка рантайма Windows-версии: файловое хранилище данных, резервные копии
 * и обновление изнутри. Запускается в Node с подставным Neutralino.
 *   node test_runtime.js
 */
const fs = require('fs');
const path = require('path');
const vm = require('vm');
const crypto = require('crypto');

const SCRIPT = path.join(__dirname, 'app_runtime.js');
const MANIFEST_URL = 'https://example.invalid/latest.json';
const EXE = 'C:\\Apps\\Plugin Navigator\\Plugin_Navigator_Full.exe';

function memoryFileSystem(seed) {
  const files = new Map(Object.entries(seed || {}));
  return {
    files,
    api: {
      getJoinedPath: async (...parts) => parts.join('\\'),
      createDirectory: async () => ({}),
      writeFile: async (p, data) => { files.set(p, String(data)); return {}; },
      readFile: async (p) => {
        if (!files.has(p)) throw new Error('ENOENT: ' + p);
        return files.get(p);
      },
      readBinaryFile: async (p) => {
        if (!files.has(p)) throw new Error('ENOENT: ' + p);
        const value = files.get(p);
        return Buffer.isBuffer(value) ? value.buffer.slice(value.byteOffset, value.byteOffset + value.byteLength) : new TextEncoder().encode(String(value)).buffer;
      },
      remove: async (p) => {
        if (!files.has(p)) throw new Error('ENOENT: ' + p);
        files.delete(p);
        return {};
      },
      move: async (from, to) => {
        if (!files.has(from)) throw new Error('ENOENT: ' + from);
        files.set(to, files.get(from));
        files.delete(from);
        return {};
      },
      copy: async (from, to) => {
        if (!files.has(from)) throw new Error('ENOENT: ' + from);
        files.set(to, files.get(from));
        return {};
      },
      getStats: async (p) => {
        if (!files.has(p)) {
          const prefix = p + '\\';
          const isDir = [...files.keys()].some((key) => key.startsWith(prefix));
          if (isDir) return { isFile: false, isDirectory: true, size: 0 };
          throw new Error('ENOENT: ' + p);
        }
        const value = files.get(p);
        const size = Buffer.isBuffer(value) ? value.length : Buffer.byteLength(String(value));
        return { isFile: true, isDirectory: false, size };
      },
      readDirectory: async (dir) => {
        const prefix = dir + '\\';
        const entries = new Map();
        for (const key of files.keys()) {
          if (!key.startsWith(prefix)) continue;
          const rest = key.slice(prefix.length);
          const slash = rest.indexOf('\\');
          const name = slash < 0 ? rest : rest.slice(0, slash);
          if (!name) continue;
          const type = slash < 0 ? 'FILE' : 'DIRECTORY';
          if (entries.get(name) !== 'DIRECTORY') entries.set(name, type);
        }
        return [...entries].map(([entry, type]) => ({ entry, type, path: prefix + entry }));
      },
    },
  };
}

function baseState() {
  return {
    view: 'dashboard',
    favorites: new Set(),
    owned: new Set(),
    notes: {},
    builder: [],
    builderSource: '',
    builderPreset: '',
    savedChains: [],
    mode: 'simple',
    sessionChecks: {},
    sessionLead: '',
    aiBackend: 'webllm',
    aiOllamaModel: '',
  };
}

function buildWorld(options) {
  const opts = options || {};
  const store = memoryFileSystem(opts.seed);
  const commands = [];
  const downloads = opts.downloads || {};
  const localStorageMap = new Map();
  const toasts = [];
  const state = baseState();
  const db = { version: opts.version || '3.12.0', chains: [], plugins: [] };

  const localStorage = {
    getItem: (k) => (localStorageMap.has(k) ? localStorageMap.get(k) : null),
    setItem: (k, v) => localStorageMap.set(k, String(v)),
    removeItem: (k) => localStorageMap.delete(k),
  };

  const Neutralino = {
    init() {},
    filesystem: store.api,
    os: {
      getPath: async () => 'C:\\Users\\tester\\AppData\\Roaming',
      getEnv: async () => '',
      open: async () => ({}),
      execCommand: async (command) => {
        commands.push(command);
        const out = /-o "([^"]+)"/.exec(command);
        if (out) {
          const target = out[1];
          if (target.endsWith('latest.json') && downloads.manifest) {
            store.files.set(target, JSON.stringify(downloads.manifest));
            return { exitCode: 0, stdOut: '', stdErr: '' };
          }
          if (downloads.zip) {
            store.files.set(target, downloads.zip);
            return { exitCode: 0, stdOut: '', stdErr: '' };
          }
        }
        return { exitCode: 7, stdOut: '', stdErr: 'curl: (7) Failed to connect' };
      },
      spawnProcess: async () => ({ id: 1 }),
    },
    app: {
      getProcessId: async () => 4242,
      exit: async () => ({ success: true }),
      restartProcess: async () => ({ success: true }),
    },
  };

  const sandbox = {
    console,
    setTimeout,
    clearTimeout,
    crypto: { subtle: crypto.webcrypto.subtle },
    Uint8Array,
    ArrayBuffer,
    TextEncoder,
    TextDecoder,
    JSON,
    Date,
    Promise,
    Set,
    Map,
    Object,
    Number,
    String,
    Math,
    RegExp,
    Error,
    Buffer,
    Neutralino,
    NL_TOKEN: 'token-1',
    NL_PORT: 49491,
    NL_PATH: 'C:\\Apps\\Plugin Navigator',
    NL_ARGS: [EXE],
    localStorage,
    document: {
      readyState: 'complete',
      addEventListener() {},
      getElementById() { return null; },
      querySelector() { return null; },
      querySelectorAll() { return []; },
    },
    DB: db,
    state,
    safeStore: {
      get(key, fallback) {
        const raw = localStorage.getItem(key);
        if (raw == null) return fallback;
        try { return JSON.parse(raw); } catch (e) { return fallback; }
      },
      set(key, value) {
        localStorage.setItem(key, JSON.stringify(value));
        return true;
      },
    },
    plugin_names_ui: new Set(['Pro-Q 4', 'Pro-C 2']),
    normalizeNotes: (raw) => Object.assign({}, raw),
    normalizeBuilder: (raw) => (Array.isArray(raw) ? raw : []),
    normalizeSavedChains: (raw) => (Array.isArray(raw) ? raw : []),
    normalizeSessionChecks: (raw) => Object.assign({}, raw),
    validSourceName: () => false,
    toast: (text) => toasts.push(text),
    render: () => {},
    renderContent: () => {},
    exportUserData: () => {},
    importUserDataFile: () => {},
  };
  sandbox.window = sandbox;
  sandbox.globalThis = sandbox;

  return { sandbox, store, commands, toasts, state, localStorageMap, db };
}


function buildMacWorld(options) {
  const opts = options || {};
  const dataRoot = '/Users/tester/Library/Application Support';
  const appDir = '/Applications/Plugin Navigator.app/Contents/MacOS';
  const world = buildWorld({ version: opts.version || '3.12.0', seed: opts.seed, downloads: opts.downloads });
  world.sandbox.NL_PLATFORM = 'darwin';
  world.sandbox.NL_PATH = appDir;
  world.sandbox.NL_ARGS = [appDir + '/Plugin_Navigator_Full'];
  world.sandbox.navigator = { userAgent: 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15' };
  world.sandbox.Neutralino.os.getPath = async () => dataRoot;
  world.store.api.getJoinedPath = async (...parts) => parts.join('/');
  world.store.api.getStats = async (p) => {
    if (world.store.files.has(p)) {
      const value = world.store.files.get(p);
      const size = Buffer.isBuffer(value) ? value.length : Buffer.byteLength(String(value));
      return { isFile: true, isDirectory: false, size };
    }
    const prefix = String(p).replace(/\/$/, '') + '/';
    const isDir = [...world.store.files.keys()].some((key) => key.startsWith(prefix));
    if (isDir) return { isFile: false, isDirectory: true, size: 0 };
    throw new Error('ENOENT: ' + p);
  };
  const originalExec = world.sandbox.Neutralino.os.execCommand;
  world.sandbox.Neutralino.os.execCommand = async (command) => {
    if (String(command).startsWith('unzip ')) {
      world.commands.push(command);
      const zipMatch = /unzip -o -q "([^"]+)"/.exec(command);
      const dirMatch = /-d "([^"]+)"/.exec(command);
      if (!zipMatch || !dirMatch) return { exitCode: 9, stdOut: '', stdErr: 'bad unzip command' };
      const payload = world.store.files.get(zipMatch[1]);
      if (!payload) {
        return { exitCode: 9, stdOut: '', stdErr: 'unzip: resource missing' };
      }
      world.store.files.set(dirMatch[1] + '/Plugin Navigator.app/Contents/MacOS/resources.neu', Buffer.from('NEW-NEU'));
      return { exitCode: 0, stdOut: '', stdErr: '' };
    }
    return originalExec(command);
  };
  world.store.api.readDirectory = async (dir) => {
    const prefix = String(dir).replace(/\/$/, '') + '/';
    const entries = new Map();
    for (const key of world.store.files.keys()) {
      if (!key.startsWith(prefix)) continue;
      const rest = key.slice(prefix.length);
      const slash = rest.indexOf('/');
      const name = slash < 0 ? rest : rest.slice(0, slash);
      if (!name) continue;
      const type = slash < 0 ? 'FILE' : 'DIRECTORY';
      if (entries.get(name) !== 'DIRECTORY') entries.set(name, type);
    }
    return [...entries].map(([entry, type]) => ({ entry, type, path: prefix + entry }));
  };
  return world;
}

function load(world, manifestUrl) {
  const source = fs.readFileSync(SCRIPT, 'utf8')
    .replace(/__UPDATE_MANIFEST_URL__/g, manifestUrl || MANIFEST_URL)
    .replace(/__UPDATE_PAGE_URL__/g, 'https://example.invalid/download');
  vm.createContext(world.sandbox);
  new vm.Script(source, { filename: 'app_runtime.js' }).runInContext(world.sandbox);
  return world.sandbox.PN_RUNTIME;
}

const tick = (ms) => new Promise((resolve) => setTimeout(resolve, ms || 0));

async function scenarioStoreAndRestore() {
  const world = buildWorld({ seed: {} });
  world.state.notes = { 'Pro-Q 4': 'ставлю 2 дБ на 3 кГц' };
  world.state.favorites = new Set(['Pro-Q 4']);
  const runtime = load(world);
  await tick(50);
  if (!runtime.ready) throw new Error('хранилище не инициализировалось');
  world.state.notes = { 'Pro-Q 4': 'ставлю 2 дБ на 3 кГц', 'Pro-C 2': 'быстрый' };
  world.sandbox.safeStore.set('pn-notes', world.state.notes);
  await tick(800);
  const dataFile = [...world.store.files.keys()].find((k) => k.endsWith('userdata.json'));
  if (!dataFile) throw new Error('userdata.json не создан');
  const saved = JSON.parse(world.store.files.get(dataFile));
  if (!saved.data.notes['Pro-C 2']) throw new Error('заметка не попала в файл');
  if (saved.schemaVersion !== 2) throw new Error('неверная версия схемы: ' + saved.schemaVersion);

  // Второй запуск: данные читаются из файла, даже если localStorage пуст.
  const second = buildWorld({ seed: { [dataFile]: world.store.files.get(dataFile) } });
  const runtime2 = load(second);
  await tick(50);
  if (runtime2.error) throw new Error('ошибка второго запуска: ' + runtime2.error);
  if (!second.state.notes['Pro-C 2']) throw new Error('данные не восстановились из файла');
  if (!second.state.favorites.has('Pro-Q 4')) throw new Error('избранное не восстановилось из файла');
  return 'store/restore ok';
}

async function scenarioBackup() {
  const world = buildWorld({ seed: {} });
  const runtime = load(world);
  await tick(50);
  world.state.notes = { 'Pro-Q 4': 'x' };
  await world.sandbox.PN_BACKUP_NOW('тест');
  const backups = [...world.store.files.keys()].filter((k) => /userdata-\d{4}-\d{2}-\d{2}_/.test(k));
  if (!backups.length) throw new Error('резервная копия не создана');
  const name = backups[0].split('\\').pop();
  world.state.notes = { 'Pro-Q 4': 'изменено после копии' };
  const restored = await world.sandbox.PN_RESTORE_BACKUP(name);
  if (!restored) throw new Error('восстановление из копии не сработало');
  if (world.state.notes['Pro-Q 4'] !== 'x') throw new Error('данные из копии не применились');
  return 'backup/restore ok (' + backups.length + ')';
}

async function scenarioUpdateAvailable() {
  const world = buildWorld({
    seed: {},
    downloads: {
      manifest: {
        version: '3.12.1',
        notes: ['обновление изнутри'],
        windows: { exe: 'Plugin_Navigator_Full.exe', zip: { name: 'Plugin_Navigator_Full_v3.12.1_Windows_x64.zip', size: 4, sha256: 'x', url: 'https://example.invalid/app.zip' } },
      },
    },
  });
  const runtime = load(world);
  await tick(50);
  await world.sandbox.PN_CHECK_UPDATES(true);
  if (runtime.update.state !== 'available') throw new Error('обновление не найдено: ' + runtime.update.state + ' ' + runtime.update.error);
  if (runtime.update.info.version !== '3.12.1') throw new Error('неверная версия в манифесте');
  return 'update check ok';
}

async function scenarioUpdateSame() {
  const world = buildWorld({
    seed: {},
    downloads: { manifest: { version: '3.12.0', windows: { zip: { name: 'z.zip', size: 1, sha256: 'x', url: 'u' } } } },
  });
  const runtime = load(world);
  await tick(50);
  await world.sandbox.PN_CHECK_UPDATES(true);
  if (runtime.update.state !== 'none') throw new Error('должна быть «последняя версия», а не ' + runtime.update.state);
  if (runtime.update.channelVersion !== '3.12.0') throw new Error('версия канала не сохранилась');
  return 'same version ok';
}

async function scenarioDriveUrl() {
  const manifestId = '1-lHfa-c662btVL5ql7Q75Q5xsGp_Ups3';
  const world = buildWorld({
    seed: {},
    downloads: {
      manifest: {
        version: '3.12.1',
        windows: { exe: 'Plugin_Navigator_Full.exe', zip: { name: 'app.zip', size: 4, sha256: 'x', url: 'https://drive.google.com/uc?export=download&id=1oEsQc4AIR0LhhdpwHhrNCL4tBArYZmfC' } },
      },
    },
  });
  const runtime = load(world, 'https://drive.google.com/uc?export=download&id=' + manifestId);
  await tick(50);
  await world.sandbox.PN_CHECK_UPDATES(true);
  const command = world.commands.find((line) => line.includes('latest.json'));
  if (!command) throw new Error('команда загрузки манифеста не найдена');
  if (!command.includes('drive.usercontent.google.com/download?id=' + manifestId)) {
    throw new Error('Google Drive не переведён на прямой адрес: ' + command);
  }
  if (command.includes('drive.google.com/uc?')) throw new Error('остался старый адрес Drive');
  return 'drive direct url ok';
}

async function scenarioUpdateOffline() {
  const world = buildWorld({ seed: {}, downloads: {} });
  const runtime = load(world);
  await tick(50);
  await world.sandbox.PN_CHECK_UPDATES(true);
  if (runtime.update.state !== 'error') throw new Error('офлайн должен давать error, а не ' + runtime.update.state);
  return 'offline ok';
}

async function scenarioBadChecksum() {
  const world = buildWorld({
    seed: {},
    downloads: {
      manifest: {
        version: '3.12.1',
        windows: { exe: 'Plugin_Navigator_Full.exe', zip: { name: 'app.zip', size: 4, sha256: 'deadbeef', url: 'https://example.invalid/app.zip' } },
      },
      zip: 'ZIP!',
    },
  });
  const runtime = load(world);
  await tick(50);
  await world.sandbox.PN_CHECK_UPDATES(true);
  if (runtime.update.state !== 'available') throw new Error('манифест не прочитан');
  const ok = await world.sandbox.PN_INSTALL_UPDATE();
  if (ok) throw new Error('установка должна была отменить себя');
  if (runtime.update.state !== 'error') throw new Error('нет состояния ошибки: ' + runtime.update.state);
  const swapped = [...world.store.files.keys()].some((k) => k.endsWith('.previous'));
  if (swapped) throw new Error('файл программы не должен меняться при плохой сумме');
  return 'checksum guard ok';
}



async function scenarioMacResourcesUpdate() {
  const macDir = '/Applications/Plugin Navigator.app/Contents/MacOS';
  const oldNeu = 'OLD-NEU';
  const newNeu = 'NEW-NEU';
  const hash = crypto.createHash('sha256').update(newNeu).digest('hex');
  const world = buildMacWorld({
    seed: { [macDir + '/resources.neu']: oldNeu },
    downloads: {
      manifest: {
        version: '3.12.1',
        notes: ['macOS resources update'],
        macos: {
          zip: {
            name: 'Plugin_Navigator_Full_v3.12.1_macOS_universal.zip',
            size: Buffer.byteLength('ZIP-CONTAINER'),
            sha256: crypto.createHash('sha256').update('ZIP-CONTAINER').digest('hex'),
            url: 'https://example.invalid/macos.zip',
          },
        },
      },
      zip: Buffer.from('ZIP-CONTAINER'),
    },
  });
  const runtime = load(world);
  await tick(80);
  if (world.sandbox.PN_PLATFORM !== 'darwin') throw new Error('платформа не определилась как darwin');
  await world.sandbox.PN_CHECK_UPDATES(true);
  if (runtime.update.state !== 'available') {
    throw new Error('macOS-обновление не найдено: ' + runtime.update.state + ' ' + runtime.update.error);
  }
  const installed = await world.sandbox.PN_INSTALL_UPDATE();
  if (!installed) throw new Error('macOS-обновление не установилось: ' + runtime.update.error);
  const targetValue = world.store.files.get(macDir + '/resources.neu');
  if (!targetValue || targetValue.toString() !== newNeu) {
    throw new Error('resources.neu не заменён');
  }
  const previousValue = world.store.files.get(macDir + '/resources.neu.previous');
  if (!previousValue || previousValue.toString() !== oldNeu) {
    throw new Error('предыдущий resources.neu не сохранён');
  }
  const pending = JSON.parse(world.localStorageMap.get('pn-update-pending') || '{}');
  if (pending.version !== '3.12.1') throw new Error('маркер обновления не записан');
  if (world.commands.some((line) => line.includes('curl.exe'))) {
    throw new Error('на macOS остался curl.exe');
  }
  if (!world.commands.some((line) => line.includes('unzip -o -q'))) {
    throw new Error('ZIP не распакован через unzip');
  }
  return 'mac zip update ok';
}

function legacyLevelDb(entries) {
  // Приблизительный формат leveldb-лога: ключ и значение лежат рядом,
  // localStorage хранит строки в UTF-16LE с байтом 0x01 перед значением.
  const parts = [];
  for (const [key, value] of Object.entries(entries)) {
    parts.push('_https://neutralino.js.org\u0000\u0001' + key + '\u0001' + JSON.stringify(value) + '\u0000');
  }
  return Buffer.from(parts.join(''), 'utf16le');
}

async function scenarioLegacyImport() {
  const profile = 'C:\\Users\\tester\\AppData\\Roaming\\Plugin_Navigator_Full_v3.10.1_Windows_x64.exe';
  const leveldb = profile + '\\EBWebView\\Default\\Local Storage\\leveldb\\000003.log';
  const seed = {
    [leveldb]: legacyLevelDb({
      'pn-notes': { 'Pro-Q 4': '2 дБ на 3 кГц', 'Pro-C 2': 'быстрый' },
      'pn-favorites': ['Pro-Q 4'],
      'pn-saved-chains': [{ id: 'chain-1', name: 'Вокал', steps: [] }],
      'pn-owned': ['Pro-C 2'],
      'pn-session-checks': { clipGain: true },
    }),
  };
  const world = buildWorld({ seed });
  const runtime = load(world);
  await tick(80);
  if (!runtime.legacy) throw new Error('перенос из прежней версии не сработал');
  if (runtime.legacy.from !== '3.10.1') throw new Error('неверная версия источника: ' + runtime.legacy.from);
  if (!world.state.notes['Pro-C 2']) throw new Error('заметки не перенеслись');
  if (!world.state.favorites.has('Pro-Q 4')) throw new Error('избранное не перенеслось');
  if (!world.state.savedChains.length) throw new Error('цепочки не перенеслись');
  if (!world.state.owned.has('Pro-C 2')) throw new Error('«у меня есть» не перенеслось');
  const dataFile = [...world.store.files.keys()].find((k) => k.endsWith('userdata.json'));
  if (!dataFile) throw new Error('userdata.json не создан после переноса');
  const saved = JSON.parse(world.store.files.get(dataFile));
  if (saved.data.notes['Pro-Q 4'] !== '2 дБ на 3 кГц') throw new Error('перенос не сохранён в файл');

  // Повторный запуск не должен дублировать цепочки.
  const second = buildWorld({ seed: { ...seed, [dataFile]: world.store.files.get(dataFile) } });
  const runtime2 = load(second);
  await tick(80);
  if (second.state.savedChains.length !== 1) throw new Error('цепочки продублировались: ' + second.state.savedChains.length);
  if (runtime2.legacy) throw new Error('повторный импорт не нужен: данные уже в файле');
  return 'legacy import ok';
}

(async () => {
  const results = [];
  results.push(await scenarioStoreAndRestore());
  results.push(await scenarioBackup());
  results.push(await scenarioUpdateAvailable());
  results.push(await scenarioUpdateSame());
  results.push(await scenarioDriveUrl());
  results.push(await scenarioUpdateOffline());
  results.push(await scenarioBadChecksum());
  results.push(await scenarioMacResourcesUpdate());
  results.push(await scenarioLegacyImport());
  console.log(JSON.stringify({ status: 'PASS', checks: results }));
  process.exit(0);
})().catch((e) => {
  console.error('FAIL:', e && e.stack ? e.stack : e);
  process.exit(1);
});
