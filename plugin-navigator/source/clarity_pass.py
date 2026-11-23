#!/usr/bin/env python3
"""Редакторский проход по всем карточкам перед сериализацией.

Ключевая идея: самый понятный слой уже написан в plain_language_guide.json.
Он становится основой быстрых карточек («что это», «что услышишь», «зачем»),
а технические поля чистятся от шаблонных хвостов и повторов.
"""
from __future__ import annotations

import re

from clarity_rules import clean_boilerplate, fix_name_repeat, sentence_case, too_far_for, translate_terms

GENERIC = re.compile(r'^(Стерео-компонент|Моно-компонент|Формат-компонент)[^.]*\.\s*', re.I)
DEV = re.compile(r'^[A-ZА-ЯЁ][^.]{1,80}? разработан(?:а)? [^.]+\.\s*')
CATALOG_SENT = re.compile(r'\s*В каталоге он встречается[^.]*\.', re.I)
CATALOG_SENT2 = re.compile(r'\s*В каталоге она встречается[^.]*\.', re.I)
BOILER = re.compile(r'\s*Названия ручек оставляйте[^.]*\.(?:\s*Если карта ручек[^.]*\.)?', re.I)
SPECIFIC = re.compile(
    r'Чем этот экземпляр отличается в каталоге:\s*(.+?)(?=\s+(?:В картах|В каталоге|Включайте|Названия|Пометка|Против |Это карта|$))',
    re.S,
)
SENT_SPLIT = re.compile(r'(?<=[.!?])\s+')


def _sentences(text: str) -> list[str]:
    return [s.strip() for s in SENT_SPLIT.split((text or '').strip()) if s.strip()]


def _dedupe_sentences(text: str) -> str:
    seen = set()
    out = []
    for s in _sentences(text):
        key = re.sub(r'[^а-яёa-z0-9]+', ' ', s.casefold()).strip()
        if key and key not in seen:
            seen.add(key)
            out.append(s)
    return ' '.join(out)


_STOP = set('это как для или при чем что чтобы быть может можно нужно очень более менее также только уже еще всё все этот эта эти'.split())


def _content_words(text: str) -> set[str]:
    ws = re.findall(r'[а-яёa-z0-9]{4,}', text.casefold())
    return {w for w in ws if w not in _STOP}


def _dedupe_similar(text: str, threshold: float = 0.45) -> str:
    """Убирает почти одинаковые предложения (пересказ одного и того же)."""
    kept, kept_words = [], []
    for s in _sentences(text):
        w = _content_words(s)
        if w and any(len(w & k) / max(1, len(w | k)) >= threshold for k in kept_words):
            continue
        kept.append(s)
        kept_words.append(w)
    return ' '.join(kept)


def _strip_name_lead(text: str, name: str) -> str:
    text = (text or '').strip()
    for lead in (f'{name} — ', f'{name} - ', f'{name}: '):
        if text.casefold().startswith(lead.casefold()):
            rest = text[len(lead):].strip()
            return rest[:1].upper() + rest[1:] if rest else text
    if name and text.casefold().startswith(name.casefold() + ' '):
        rest = text[len(name):].lstrip()
        if rest and rest[0].islower():
            # «AHEAD объединяет» → «Этот плагин объединяет»
            return 'Этот плагин ' + rest
    return text


def _specific_from_full(p: dict) -> str:
    full = ((p.get('guide') or {}).get('fullDescription') or '').strip()
    m = SPECIFIC.search(full)
    if m:
        return _dedupe_sentences(m.group(1).strip())
    rest = GENERIC.sub('', full)
    rest = re.sub(r'^[A-ZА-ЯЁ][^.]{1,80}? разработан(?:а)? [^.]+\.\s*', '', rest)
    rest = re.split(r'(?=\s(?:Против |В картах |Это карта|Пометка:|Названия ручек))', rest)[0]
    parts = _sentences(rest)
    return ' '.join(parts[:2]).strip()


def _clean_plain_text(text: str, name: str, names: list[str]) -> str:
    text = (text or '').strip()
    text = translate_terms(text, names)
    text = clean_boilerplate(text)
    text = _strip_name_lead(text, name)
    text = fix_name_repeat(text, name)
    # Единицы измерения — по-русски; это не названия ручек.
    text = re.sub(r'(\d)\s*dB\b', r'\1 дБ', text)
    text = re.sub(r'(\d)\s*kHz\b', r'\1 кГц', text)
    text = re.sub(r'(\d)\s*Hz\b', r'\1 Гц', text)
    text = re.sub(r'(\d)\s*ms\b', r'\1 мс', text)
    text = text.replace('В автоматический режим используется', 'В автоматическом режиме используется')
    # Заглавное «И» в середине фразы — след англоязычного шаблона.
    text = re.sub(r'(?<=[а-яёa-z0-9,;:])\s+И\s+', ' и ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    keep = bool(name) and text.startswith(name) and name[:1].islower()
    return sentence_case(text, keep_first=keep)


def clean_quick(p: dict, names: list[str]) -> str:
    g = p.get('guide') or {}
    pl = g.get('plain') or {}
    name = p['name']
    base = (pl.get('what') or g.get('simple') or p.get('description') or '').strip()
    base = re.sub(r'^Моно-компонент\s+', 'Моно-версия ', base)
    base = re.sub(r'^Стерео-компонент\s+', 'Стерео-версия ', base)
    base = _clean_plain_text(base, name, names)
    # Убираем машинные хвосты, если они попали в plain-слой.
    for pattern in (CATALOG_SENT, CATALOG_SENT2):
        base = pattern.sub('', base)
    base = re.sub(r'\s+', ' ', base).strip()
    # Длинные перечни через точку с запятой разбиваем на предложения.
    if len(base.split()) > 32 and ';' in base:
        chunks = [c.strip() for c in base.split(';') if c.strip()]
        if len(chunks) > 1:
            base = '. '.join(chunks)
            base = sentence_case(base)
    if p.get('name') in LONG_QUICK_FIX:
        base = LONG_QUICK_FIX[p['name']]
    if base and not base.endswith(('.', '!', '?')):
        base += '.'
    return base


def _mostly_english(text: str) -> bool:
    cyr = len(re.findall(r'[А-Яа-яЁё]', text))
    lat = len(re.findall(r'[A-Za-z]', text))
    return lat >= 40 and cyr * 3 < lat


def _has_english_sentence(text: str) -> bool:
    """Первое предложение — английское или полупереведённое."""
    first = re.split(r'(?<=[.!?])\s+', text or '', maxsplit=1)[0]
    lt = re.findall(r"[A-Za-z][A-Za-z'\-]*", first)
    cyr = re.findall(r'[А-Яа-яЁё]{2,}', first)
    return len(lt) >= 5 and len(cyr) * 2 <= len(lt)


def clean_description(p: dict, names: list[str]) -> str:
    d = (p.get('description') or '').strip()
    english_old = _has_english_sentence(d)
    name = p['name']
    pl = ((p.get('guide') or {}).get('plain') or {})
    generic = bool(GENERIC.match(d))
    # Варианты Waves вида «Стерео-компонент ...» не описывают продукт.
    if generic or DEV.match(d) and len(d) < 140:
        specific = _specific_from_full(p)
        candidate = (pl.get('what') or specific or '').strip()
        if len(candidate) >= 55:
            d = candidate
    d = GENERIC.sub('', d)
    d = re.sub(r'^Моно-компонент\s+', 'Моно-версия ', d)
    d = re.sub(r'^Стерео-компонент\s+', 'Стерео-версия ', d)
    d = DEV.sub('', d)
    for pattern in (CATALOG_SENT, CATALOG_SENT2):
        d = pattern.sub('', d)
    d = _clean_plain_text(d, name, names)
    # Не оставляем пустую служебную фразу.
    if len(d) < 30:
        d = _clean_plain_text(pl.get('what') or p.get('kind') or '', name, names)
    d = re.sub(r'^Моно-компонент\s+', 'Моно-версия ', d)
    d = re.sub(r'^Стерео-компонент\s+', 'Стерео-версия ', d)
    # Короткий обрывок, англоязычный остаток или рекламная цитата вместо
    # описания — берём уже вычищенный быстрый текст.
    q = (p.get('guide') or {}).get('simple') or ''
    if q and (len(d) < 70 or d.startswith('«') or english_old or _mostly_english(d)):
        d = q
    return d


def clean_full(p: dict, names: list[str]) -> str:
    """Полное описание — связный русский текст, а не старый шаблон.

    Технические детали остаются в блоках ручек, стартовых настроек и проверок;
    здесь важны «что это», «зачем», «что услышишь» и «куда ставить».
    """
    g = p.get('guide') or {}
    pl = g.get('plain') or {}
    dev = (p.get('developer') or '').strip()
    parts = []
    if dev:
        parts.append(f'{p["name"]} — плагин от {dev}.')
    for value in (g.get('simple'), g.get('whyChoose'), g.get('sound')):
        if value:
            value = value.strip()
            if dev:
                # Разработчик уже назван в первом предложении — не повторяем в скобках.
                value = re.sub(r'\s*\((?:%s)\)' % re.escape(dev), '', value, flags=re.I)
            parts.append(value)
    place = (g.get('placement') or '').strip()
    if place:
        parts.append(f'Куда ставить: {place.rstrip(".")}.')
    route = (g.get('routing') or '').strip()
    if route and route.casefold() != place.casefold():
        parts.append(f'Как подключить: {route.rstrip(".")}.')
    full = ' '.join(parts)
    full = translate_terms(full, names)
    full = clean_boilerplate(full)
    full = _dedupe_sentences(full)
    full = _dedupe_similar(full)
    full = sentence_case(full, keep_first=True)
    if len(full) < 280:
        full += ' Ручки, стартовые настройки и проверки — ниже в карточке.'
    return full


def _clean_list(items, names, name):
    out = []
    for item in items or []:
        if not isinstance(item, str):
            out.append(item)
            continue
        s = _clean_plain_text(item, name, names)
        if s and s not in out:
            out.append(s)
    return out



LONG_QUICK_FIX = {
    'elysia mpressor': 'Дискретный Class-A компрессор elysia. Auto Fast подстраивает атаку, Anti Log даёт характерное дыхание, отрицательные значения ratio превращают сжатие в эффект, Gain управляет уровнем. Начните с умеренной атаки и проверьте крайние режимы отдельно.',
    'FabFilter Volcano 3': 'Модуляционный фильтр FabFilter: до четырёх фильтров с маршрутизацией, панорамой и M/S. Движением управляют XLFO, огибающие, MIDI и XY. Начните с одного фильтра и одного модулятора.',
    'ATTRACTOR': 'Компрессор с четырьмя секциями: Low и High двигают края спектра, Compression сжимает, Saturation добавляет гармоники, Volume управляет уровнем. Начните с малой компрессии и проверьте общий баланс.',
    'CHANNEV': 'Большой канальный стрип: микрофонный преамп с PAD и фазой, фильтры, де-эссер, четырёхполосный EQ, компрессор и лимитер, ленточная сатурация. Начните с чистого преампа, затем EQ и только потом компрессор.',
    'DrGate': 'Гейт с порогом, удержанием и плавным восстановлением. FILTER помогает смешать закрытый гейт с исходником. Начните с мягкого порога и проверьте, не пропадают ли тихие удары.',
    'Unfiltered Audio Instant Delay': 'Эхо Unfiltered Audio: режим Modern Instant из Sandman Pro, мультимод-фильтр и мягкая сатурация из Indent. Начните с короткого повтора и фильтра.',
    'TestGenerator': 'Генератор тестовых сигналов Steinberg: синус, треугольник, меандр, пила и шесть цветов шума. Частоту и уровень задавайте вручную; используйте для проверки тракта.',
    'VST Amp Rack': 'Полная гитарная стойка Cubase: пре-эффекты, усилители, кабинеты, пост-эффекты, микрофоны и мастер. Начните с одного усилителя и кабинета, затем добавляйте педали.',
    'kHs Nonlinear Filter': 'Мультирежимный фильтр с драйвом в цепи обратной связи: от мягкого смягчения до агрессивного гроула. Подходит для баса, барабанов и звукового дизайна.',
    'DeWind:Dialogue': 'AI-удаление ветра из речи без снятия профиля шума. Работает на диалоге, подкастах и репортаже.',
    'DeRustle:Dialogue': 'AI-удаление шороха одежды и трения петлички (rustle) в диалоге, не трогая голос.',
    'DeBuzz:Dialogue': 'AI-удаление электрического гудения (buzz) и сетевого фона из диалога. Не трогает голос и не съедает согласные.',
    'DeClick:Dialogue': 'Убирает щелчки рта и причмокивания (lip smacks), не трогая виниловый треск.',
    'DeBird': 'AI-инструмент, который убирает птичье пение с локации, сохраняя речь и общий фон сцены.',
    'Remix': 'AI-разделение готового микса на вокал, пианино, бас, барабаны и остальные инструменты.',
    'Equalize 2': 'EQ до 12 полос с настраиваемой крутизной и тремя фазовыми режимами — для точной правки тона.',
    'Limit': 'Двухступенчатый лимитер-«кирпичная стена»: Pre-Compressor и Peak Suppression.',
    'Multiply 2': 'Хорус до шести голосов с фильтром случайной фазы, AM/FM и EQ. От мягкого расширения до заметного вибрато.',
    'Acoustica ARA2': 'ARA2-плагин, который встраивает полный редактор клипов Acoustica в DAW.',
    'Link': 'AAX-мост между Pro Tools и Acoustica через AudioSuite: переносит обработку в редактор.',
    'Hall of Fame': 'Готовая стерео-реверберация типа hall с окраской, подкачкой и алгоритмом Abbey Road.',
    'Slap Happy': 'Короткий слэпбэк-дилей с характером, эмбиенсом и подкачкой. Добавляет глубину, не размывая микс.',
    'StereoScope Multi 2': 'Многоканальная версия стереоанализатора: до 16 кривых и Diff-режим для проверки фазы и ширины.',
    'Spinal Vibe': 'Ротационный спикер с одним–тремя динамиками, эффектом Доплера и тремоло — винтажное вращение.',
    'DeClick:Dialogue': 'Убирает щелчки рта и причмокивания (lip smacks), не трогая виниловый треск. Работает на диалоге и вокале.',
    'Remix:Drums': 'AI-разделение барабанной записи на Kick, Snare, Hi-Hat, Cymbals, Toms и Other для отдельной обработки.',
    'DeBleed:Drums': 'AI-инструмент, который убирает проникновение соседних барабанов в микрофон и оставляет чистый удар.',
    'Dynamics': 'Универсальный компрессор с auto-release, look-ahead, hold и parallel Mix для треков и шин.',
    'Multiband Dynamics': 'Четыре независимых компрессора для Low, Low Mid, High Mid и High Band — полосная динамика без сложной маршрутизации.',
    'Limit': 'Двухступенчатый лимитер-«кирпичная стена»: Pre-Compressor и Peak Suppression для громкого мастера.',
    'Verberate Immersive 2': 'Surround/3D-версия Verberate 2 с отдельными 3D-паннерами для dry, ER и reverb — пространство для кино и immersive.',
    'Convolve': 'Конволюционный реверб: накладывает записанный импульс реального пространства на сухой сигнал.',
    'Acoustica ARA2': 'ARA2-плагин, который встраивает полный редактор клипов Acoustica прямо в окно DAW.',
    'PITCHSHIFT PRO': 'Питч-шифтер с шестью алгоритмами и независимым управлением формантами — от коррекции до эффекта.',
    'PITCHMAP::COLORS': 'Творческая версия PITCHMAP с электронным характером и тремя режимами агрессии для смелых трансформаций.',
    'UNVEIL': 'De-reverberation в реальном времени. Отделяет прямой сигнал от реверба и фона, уменьшая гулкость.',
    'UNFILTER': 'Адаптивный корректор АЧХ. Оценивает искажения записи и строит обратный фильтр для их компенсации.',
    'Spring Time': 'Стерео spring reverb на двух пружинах с ламповой сатурацией и autopan — винтажное пространство.',
    'StereoScope Pro 2': 'Анализатор стереополя: 3D-водопад, корреляция, ширина и уровни каналов для контроля микса.',
    'Miaow Wah': 'Виртуальный wah с 29 моделями, auto/LFO-режимами и редактором фильтров для гитары и клавиш.',
    'Verberate 2': 'Алгоритмический реверб с Vivid Hall, Legacy Hall и раздельными early reflections/tail. Даёт натуральные залы и пластины без лишней гулкости.',
    'Phono Filter': 'Phono-корректор: коррекция предыскажений для винила и LP-мастера, плюс режимы PCM. Выравнивает АЧХ и убирает лишний верх.',
}

CONTROL_FALLBACK = {
    'plain': 'Управляет своей частью обработки.',
    'turn': 'Двигайте постепенно и слушайте, как меняется источник.',
    'start': 'Начните с умеренного значения и правьте по слуху.',
    'tooFar': 'Крайнее положение ухудшает результат — вернитесь к умеренному значению.',
}


def fill_controls(p: dict) -> None:
    """Заполняет прочерки в ручках из второго слоя, не выдумывая новых фактов.

    Слой `plain` остаётся исходным: правим только `guide.controls`, который
    показывается в карточке.
    """
    g = p.get('guide') or {}
    plain = g.get('plain') or {}
    gc = {c.get('name'): c for c in (g.get('controls') or []) if c.get('name')}
    pc = {c.get('name'): c for c in (plain.get('controls') or []) if c.get('name')}
    for name in set(gc) & set(pc):
        a, b = gc[name], pc[name]
        for src, dst in (('role', 'plain'), ('hear', 'turn'), ('start', 'start'), ('tooFar', 'tooFar')):
            val = (a.get(src) or '').strip()
            other = (b.get(dst) or '').strip()
            if (not val or val in ('—', '-') or len(val) < 12) and len(other) >= 12 and other not in ('—', '-'):
                a[src] = other
        for key, fallback in (('role', 'plain'), ('hear', 'turn'), ('start', 'start'), ('tooFar', 'tooFar')):
            val = (a.get(key) or '').strip()
            if not val or val in ('—', '-'):
                a[key] = CONTROL_FALLBACK.get(fallback)


def polish_plugins(plugins: list[dict]) -> dict:
    names = sorted(
        {p['name'] for p in plugins}
        | {c.get('name', '') for p in plugins for c in ((p.get('guide') or {}).get('controls') or []) if c.get('name')},
        key=len,
        reverse=True,
    )
    stats = {'quick_from_plain': 0, 'description_rebuilt': 0, 'toofar_added': 0, 'full_cleaned': 0}
    for p in plugins:
        g = p.setdefault('guide', {})
        pl = g.get('plain') or {}
        if pl.get('what'):
            g['simple'] = clean_quick(p, names)
            stats['quick_from_plain'] += 1
        else:
            g['simple'] = _clean_plain_text(g.get('simple') or p.get('description') or '', p['name'], names)
        if pl.get('hear'):
            g['sound'] = _clean_plain_text(pl['hear'], p['name'], names)
        if pl.get('why'):
            g['whyChoose'] = _clean_plain_text(pl['why'], p['name'], names)
        old_desc = p.get('description') or ''
        p['description'] = clean_description(p, names)
        if p['description'] != old_desc:
            stats['description_rebuilt'] += 1
        if g.get('fullDescription'):
            g['fullDescription'] = clean_full(p, names)
            stats['full_cleaned'] += 1
        for key in ('notFor', 'techniques', 'checks', 'workflow'):
            if isinstance(g.get(key), list):
                g[key] = _clean_list(g[key], names, p['name'])
        for key in ('placement', 'routing', 'controlNote'):
            if isinstance(g.get(key), str):
                g[key] = _clean_plain_text(g[key], p['name'], names)
        for c in g.get('controls') or []:
            for key in ('role', 'hear', 'start'):
                if isinstance(c.get(key), str):
                    c[key] = _clean_plain_text(c[key], p['name'], names)
            if not (c.get('tooFar') or '').strip():
                c['tooFar'] = too_far_for(c.get('name') or '', c.get('hear') or '')
                stats['toofar_added'] += 1
        fill_controls(p)
        # Заметка каталога: точки с запятой → предложения.
        note = (p.get('note') or '').strip()
        if note:
            note = translate_terms(note, names)
            parts = [x.strip() for x in note.split(';') if x.strip()]
            if len(parts) > 1:
                note = '. '.join(parts)
            p['note'] = sentence_case(note)
        for s in g.get('settings') or []:
            for key in ('goal', 'settingsText', 'status', 'title'):
                if isinstance(s.get(key), str):
                    s[key] = _clean_plain_text(s[key], p['name'], names)
            if isinstance(s.get('order'), list):
                s['order'] = _clean_list(s['order'], names, p['name'])
        for u in g.get('useCases') or []:
            for key in ('goal', 'why', 'setup', 'position', 'listenFor'):
                if isinstance(u.get(key), str):
                    u[key] = _clean_plain_text(u[key], p['name'], names)
    return stats
