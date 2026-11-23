"""Beginner-facing Russian copy for plugin cards.

Keeps English control and product names. Does not invent official manual facts:
plugin-specific sentences are built from the catalog kind, description and note.
"""
import re

CATEGORY = {
    'Cleanup и restoration': {
        'tool': 'инструмент очистки записи',
        'what': 'Он убирает то, что мешает слушать: шум, резкие «с», колкий верх, дыхание или гул комнаты. Хороший результат звучит как более чистая запись, а не как эффект.',
        'hear': 'Проблема становится тише, а голос или инструмент остаются собой. Если появился «водянистый» призвук или шепелявость — обработки слишком много.',
        'when': 'Когда грязь слышна ещё до эквалайзера и компрессора.',
        'start': 'Сначала обработайте самый плохой кусок. Сравнивайте с выключенным плагином на одной громкости.',
    },
    'EQ и tone shaping': {
        'tool': 'эквалайзер',
        'what': 'Он меняет баланс частот: низ, середину или верх можно поднять или опустить. Звук становится темнее, светлее, толще или тоньше.',
        'hear': 'Источник занимает другое место в песне: меньше гула, больше ясности или другой характер середины. Слушайте не в solo, а в полном миксе.',
        'when': 'Когда на фейдерах картина уже есть, но источник мешает другому или звучит плоско.',
        'start': 'Сначала убирайте лишнее, потом добавляйте. Всегда сравнивайте с выключенным плагином при одинаковой громкости.',
    },
    'Dynamics': {
        'tool': 'динамический процессор',
        'what': 'Он управляет разницей между тихим и громким: выравнивает фразу, добавляет удар или не даёт пикам вылезти.',
        'hear': 'Атака становится резче или мягче, хвост короче или длиннее, громкость ровнее. Цифры Attack и Release важнее «красивого» Gain Reduction.',
        'when': 'Когда уровень прыгает или удар пропадает в миксе, а баланс фейдерами уже сделан.',
        'start': 'Найдите 1–4 dB работы и верните Output к громкости Bypass. Иначе «громче» всегда покажется лучше.',
    },
    'Low-end processing': {
        'tool': 'обработка низа',
        'what': 'Он работает с фундаментом: бочка, бас, 808. Можно добавить вес, собрать хвост или сделать низ слышнее на маленькой колонке.',
        'hear': 'Низ становится плотнее или собраннее. Проверяйте mono и запас по уровню: лишний sub быстро съедает headroom.',
        'when': 'Когда низ либо не слышен, либо гудит и мешает другим инструментам.',
        'start': 'Сначала фаза и баланс бочки с басом, потом этот плагин. Слушайте тихо и в моно.',
    },
    'Saturation и color': {
        'tool': 'сатурация или окраска',
        'what': 'Он добавляет гармоники и плотность, как лёгкий перегруз лампы, ленты или трансформатора. Звук ближе и «дороже», но это не замена баланса.',
        'hear': 'Появляется тепло, плотность или грязь. Если просто стало громче — сначала выровняйте Output.',
        'when': 'Когда источник чистый, но пустой, и нужна характерная плотность.',
        'start': 'Малый драйв, затем обязательное сравнение на одинаковой громкости. Слушайте низ середин и резкий верх.',
    },
    'Channel strips и macros': {
        'tool': 'готовая цепочка в одном окне',
        'what': 'Внутри сразу несколько стадий: фильтр, EQ, компрессия, иногда saturation и limiter. Удобно быстро получить рабочий тон.',
        'hear': 'Источник сразу звучит «собраннее». Но не каждый модуль обязан быть включён — лишние стадии только добавляют громкость.',
        'when': 'Когда нужен быстрый старт, а не тонкая хирургия одной проблемы.',
        'start': 'Выключите ненужные модули. Настройте Input без клипа и сравните с чистым сигналом на одной громкости.',
    },
    'Delay': {
        'tool': 'задержка',
        'what': 'Он повторяет звук через короткое или ритмичное время: slap, echo, рисунок доли.',
        'hear': 'Появляются повторы. На посыле их легче фильтровать и не заглушить сухой голос или гитару.',
        'when': 'Когда источнику нужна глубина или ритм, а не целая реверберация помещения.',
        'start': 'Лучше через посыл, возврат полностью обработанный. Фильтруйте повторы сильнее, чем кажется в соло.',
    },
    'Reverb': {
        'tool': 'реверберация',
        'what': 'Он добавляет помещение: комнату, plate, hall или камеру. Источник получает глубину и общий воздух.',
        'hear': 'Появляется хвост и ощущение пространства. Если слова или атака смазались — увеличьте Pre-delay или уберите низ на return.',
        'when': 'Когда источник слишком сухой или не сидит в одной комнате с остальными.',
        'start': 'Обычно через посыл, возврат полностью обработанный. Сначала тип пространства, потом короткая длина.',
    },
    'Modulation и stereo': {
        'tool': 'модуляция или стерео-утилита',
        'what': 'Он двигает звук во времени, по панораме, фазе или ширине: chorus, doubler, M/S, mono check.',
        'hear': 'Появляется движение или ширина. В mono центр не должен провалиться.',
        'when': 'Когда нужно оживить статичный источник или проверить, как он звучит в одном канале.',
        'start': 'Малая глубина. Обязательно сравнивайте стерео и моно.',
    },
    'Guitar и bass rigs': {
        'tool': 'усилитель, кабинет или педаль',
        'what': 'Он красит гитару или бас как железный усилитель: преамп, кабинет, микрофон, иногда педали.',
        'hear': 'Меняется сам тон инструмента: чистый, хруст, высокий gain, характер кабинета. Кабинет и IR часто важнее, чем EQ после.',
        'when': 'Когда нужен звук усилителя с нуля, а не правка уже готового тона.',
        'start': 'Сначала вход и выбор кабинета, потом гейн. Проверяйте низ: гитара не должна есть бас.',
    },
    'Creative FX и sound design': {
        'tool': 'творческий эффект',
        'what': 'Он заметно меняет звук: granular, spectral, случайные цепочки, вокальные превращения. Это уже не «починить», а сделать новый слой.',
        'hear': 'Источник становится другим объектом. Сухой оригинал лучше оставить отдельно.',
        'when': 'Для акцентов, переходов и отдельных слоёв, не на весь микс постоянно.',
        'start': 'Копия дорожки или Send. Удачный случайный результат лучше записать в audio.',
    },
    'Instruments': {
        'tool': 'виртуальный инструмент',
        'what': 'Он сам создаёт звук: бас, лид, пэд. Это источник, а не обработка уже записанной дорожки.',
        'hear': 'Появляется новая партия. Её лучше сразу строить под роль в аранжировке.',
        'when': 'Когда нужен синтезаторный или спроектированный тембр, а не эффект на записи.',
        'start': 'Сначала тембр и огибающие, потом уже inserts. Не чините плохой патч десятью плагинами.',
    },
    'Metering и utility': {
        'tool': 'измеритель или служебная утилита',
        'what': 'Он помогает слышать и сравнивать: громкость, спектр, mono, маленький динамик, референс. Сам по себе микс обычно не украшает.',
        'hear': 'Вы лучше понимаете проблему. Если утилита меняет звук, её чаще нельзя печатать в export.',
        'when': 'Для проверки, обучения и сравнения, не как «красивый эффект».',
        'start': 'Держите в Monitoring. Перед render убедитесь, что служебный плагин выключен из экспорта.',
    },
}

FAMILY_HINT = {
    'De-essers': 'Специально ловит сибилянты — резкие «с», «ш», «ц».',
    'De-harsh и spectral repair': 'Сглаживает колкую середину и резкие призвуки, когда обычный EQ уже груб.',
    'Noise, breath и de-reverb': 'Убирает шум, лишние вдохи или хвост комнаты.',
    'Stem separation и drum production': 'Разделяет микс или барабаны на отдельные стемы; это перебалансировка слоёв, а не окраска.',
    'Pitch correction': 'Исправляет pitch и timing отдельных нот. Ручная graphical correction обычно естественнее полной автоматической обработки.',
    'FET-компрессоры': 'Быстрые и напористые, часто в духе 1176: вокал, барабаны, бас.',
    'Opto-компрессоры': 'Плавные, как LA-2A: выравнивают фразу, не откусывая атаку сразу.',
    'VCA и bus-компрессоры': 'Точный glue на группах и mix bus: небольшая работа, общая склейка.',
    'Vari-mu и tube compression': 'Мягкое ламповое округление и плотность.',
    'Чистые и универсальные компрессоры': 'Прозрачное выравнивание уровня без сильного характера.',
    'Brickwall limiters': 'Жёсткий потолок пиков. Обычно в конце цепи или на мастере.',
    'Clippers': 'Срезает самые короткие пики и добавляет плотность, сильнее чем мягкий компрессор.',
    'Gate и expander': 'Тише делает то, что ниже порога: bleed барабана или шум гитары.',
    'Broadband transient shaping': 'Меняет удар и хвост, почти не трогая «компрессорный» характер.',
    'Leveling, riders и upward compression': 'Подтягивает тихие места, вместо того чтобы давить громкие.',
    'API и proportional-Q EQ': 'Напористая середина и punch в духе API.',
    'Neve и British EQ': 'Плотная, тёплая середина в британском консольном вкусе.',
    'Pultec и passive EQ': 'Широкие музыкальные полки; классический одновременный boost и cut низа.',
    'Чистый parametric и dynamic EQ': 'Точная коррекция. Dynamic EQ трогает частоту только когда она вылезает.',
    'Linear-phase и mastering EQ': 'Аккуратный тон на шине/мастере; linear phase берегите из‑за pre-ringing.',
    'High-gain guitar amps и suites': 'Набор гитарных усилителей: от плотного crunch до сильного Gain.',
    'Clean, crunch и boutique guitar amps': 'Чистый или слегка хрустящий гитарный amp.',
    'Bass amps, DI и multiband rigs': 'Басовый усилитель или DI: фундамент плюс читаемый верх.',
    'Pedals, cabinets и IR': 'Педаль, кабинет или проигрыватель IR — тон кабинета часто решает всё.',
    'Kick, bass и body processors': 'Собрать или подчеркнуть тело бочки и баса.',
    'Subharmonic и psychoacoustic bass': 'Добавляет слышимые гармоники, чтобы низ читался на маленькой акустике.',
    'Tube и transformer saturation': 'Ламповая или трансформаторная плотность и тепло.',
    'Tape machine': 'Ленточная компрессия, мягкий верх и плотность.',
    'Vocal chains': 'Готовая вокальная стойка: несколько стадий в одном окне.',
    'Console channel strips': 'Канал большого пульта: фильтры, EQ и динамика вместе.',
    'Bus и mastering finishers': 'Быстрый финиш группы или шины. Чистый premaster лучше сохранить отдельно.',
    'Algorithmic reverbs': 'Считанное помещение: room, hall, plate без записи реальной комнаты.',
    'Plate и chamber reverbs': 'Классические plate и камерные пространства, часто для вокала и малого.',
    'Doubling и widening': 'Имитация второго дубля или расширение, сухой центр лучше оставить.',
    'M/S, stereo matrix и mono control': 'Работа с центром и краями, либо проверка mono.',
    'Phase и time alignment': 'Совмещение микрофонов по polarity и времени, до EQ.',
    'Drum, kick и snare macros': 'Готовая стойка для барабана: тон, атака и плотность в одном окне.',
    'Instrument-specific macros': 'Готовая обработка под конкретный инструмент: несколько стадий сразу.',
    'Современные универсальные strips': 'Современный канал: фильтры, EQ и динамика в одном окне.',
    'Harmonic enhancers': 'Подчёркивает гармоники и ясность; не всегда синтезирует новые призвуки.',
    'Modular и multi-FX': 'Набор эффектов в одном рэке: включайте только нужные модули.',
    'Pitch, granular и lo-fi delays': 'Delay с pitch, freeze или зернистой текстурой, не просто эхо.',
    'Универсальные и character delays': 'Обычный или окрашенный delay: slap, tempo repeat, analog echo.',
    'Multiband и spectral dynamics': 'Динамика по полосам спектра, а не весь сигнал сразу.',
    'Overdrive, distortion и fuzz': 'Перегруз: от лёгкого drive до грубого fuzz.',
    'Vocal pitch, formant и resynthesis': 'Меняет высоту, formant или превращает голос в другой тембр.',
    'Synthesizers': 'Сам создаёт звук: бас, лид или пэд.',
    'Creative и extreme compression': 'Компрессия как эффект: crush, negative ratio, сильный характер.',
    'Precision mastering compression': 'Очень тонкий glue на шине или мастере.',
    'Multiband maximizers': 'Лимитирование по нескольким полосам, не один потолок на весь спектр.',
    'Frequency-dependent transient shaping': 'Атака и хвост по выбранным частотам, не весь сигнал.',
    'Shelving, BAX и broad tone': 'Очень широкие полки: двигают весь баланс, не точечная хирургия.',
    'Workflow и session utilities': 'Организация сессии или цепочки плагинов, обычно не красит звук само по себе.',
    'Tremolo, autopan и rhythmic movement': 'Качает громкость или панораму в ритме.',
    'Creative и granular spaces': 'Необычное пространство: granular, dark, не стандартный room.',
    'Cinematic и lo-fi transformations': 'Кинематографическая или lo-fi трансформация отдельного слоя.',
    'Cinematic и multi-stage dynamics': 'Несколько динамических стадий сразу, для плотного cinematic слоя.',
    'Educational и diagnostic utilities': 'Подсказка или диагноз сессии, не обработка звука.',
    'Cassette и lo-fi': 'Кассетная грязь, drift и мягкий верх.',
    'Фильтры и resonators': 'Режет или подчёркивает полосу: filter sweep, резонанс, formant.',
    'Air, presence и high-frequency tone': 'Открывает верх: air и presence. Легко добавить резкость.',
    'Console, preamp и analog path': 'Окрас преампа или консольного тракта до EQ.',
    'Multi-tap и layered delays': 'Несколько повторов в разных долях — ритмический рисунок, не одно эхо.',
    'Reference, loudness и spectrum': 'Показывает LUFS, True Peak, спектр и stereo. Не печатать в export.',
    'Chorus, flanger и phaser': 'Добавляет движение через расстройку, гребёнку или фазовые провалы.',
    'Monitoring и translation': 'Проверка mono, маленькой колонки или translation. Не экспортировать.',
}

KEYWORD_HINTS = [
    (r'de-ess|sibil|сибилянт|S-sound', 'убирает резкие «с» и «ш», стараясь не сделать голос шепелявым'),
    (r'de-harsh|harsh', 'сглаживает колкую верхнюю середину'),
    (r'de-reverb|dereverb', 'укорачивает комнатный хвост записи'),
    (r'denoise|noise reduc|шумопод', 'убирает постоянный шум и гул'),
    (r'pro-q 4|eq sketch', 'dynamic и spectral EQ плюс EQ Sketch: можно нарисовать кривую и точечно давить вылезающие частоты'),
    (r'crystallizer|reverse pitch|pitch-shifted reverse', 'делает обратные повторы со сдвигом высоты — текстура, не обычный delay'),
    (r'(?<![a-z])pitch correction|autotune|retune', 'подтягивает высоту нот'),
    (r'flip-top|B-15', 'тёплый округлый тон маленького винтажного басового комбо'),
    (r'\bSVT\b', 'плотный громкий басовый amp-характер'),
    (r'rockrack', 'восемь amp в одном окне: от clean Marshall до metal; не только высокий Gain'),
    (r'decapitator|punish', 'аналоговая сатурация пяти характеров: от лёгкой плотности до сильного перегруза'),
    (r'sidechain|ducking|UltraPump', 'ритмично приседает по внешнему ключу — классический pump, не автоматический фейдер'),
    (r'nameless|granophyre|extremely tight high gain', 'плотный современный перегруз с сильным Gain'),
    (r'clean/crunch|boutique clean|pedal-platform', 'чистый или слегка хрустящий тон, удобный под педали'),
    (r'LA-2A|CLA-2A|CLA-3A|Gem Comp LA|bx_opto|оптическ', 'сжимает плавно, как оптический компрессор'),
    (r'1176|FET|CLA-76', 'сжимает быстро и напористо'),
    (r'vari-mu|vari mu', 'мягко округляет и уплотняет по-ламповому'),
    (r'glue|VCA|bus compress', 'слегка склеивает группу, чтобы дорожки звучали вместе'),
    (r'brickwall|maximizer|true-peak limiter', 'держит пики у потолка и поднимает общую громкость'),
    (r'clipper|клиппер', 'срезает самые короткие пики и добавляет плотность'),
    (r'(?<!не )(?<!not a )transient shap|attack/sustain|attack и sustain', 'меняет удар начала и длину хвоста'),
    (r'gate/expander|\bexpander\b|(?<![/])\bgate\b', 'тише делает то, что ниже порога'),
    (r'EQP-1A|\bpultec\b(?! midrange)(?!-style)', 'широкие музыкальные полки и характерный трюк с подъёмом и срезом низа'),
    (r'proportional-Q|API 55', 'напористый API-тон: узкий boost звучит острее'),
    (r'linear phase', 'минимальный сдвиг фазы; на транзиентах возможен pre-ringing'),
    (r'dynamic eq', 'трогает частоту только когда она вылезает'),
    (r'plate', 'металлический плотный хвост, частый выбор для вокала и малого'),
    (r'\bIR-1\b|convolution reverb', 'помещение из записи реального пространства или кабинета'),
    (r'doubler|MicroShift|Double Dare', 'имитирует второй дубль небольшой разницей по времени и высоте'),
    (r'widener|widening|width', 'делает сигнал шире; проверяйте mono'),
    (r'chorus|flanger|phaser', 'добавляет движение через расстройку, гребёнку или фазовые провалы'),
    (r'\btape machine\b|J37|Kramer Master Tape|Gem Tapedesk|Monarch Tape|ленточн', 'ленточная плотность, мягкий верх и лёгкая компрессия'),
    (r'cassette|lo-fi|felt', 'ностальгическая грязь, мягкость и нестабильность'),
    (r'\bLoAir\b|subharmonic generator', 'синтезирует частоты ниже исходника — это sub, не гармоники для маленькой колонки'),
    (r'MaxxBass|Renaissance Bass|\bRBass\b', 'добавляет гармоники, чтобы низ читался на маленькой акустике'),
    (r'EchoBoy|echo boy', 'delay с характером разных эхо-машин: от slap до грязного analog repeat'),
    (r'multi-tap|taps для|SuperTap', 'ставит несколько повторов в разных долях — ритмический рисунок, а не одно эхо'),
    (r'IR player|cabinet IR|SuperCabinet', 'подставляет кабинет из импульса; тон кабинета важнее EQ после'),
    (r'reference|Metric AB', 'сравнивает ваш микс с референсом на одной громкости'),
    (r'mono speaker|translation', 'показывает, как микс сядет на маленькой моно-колонке'),
    (r'Vocal Rider|Bass Rider', 'едет по уровню как автоматический фейдер, а не как обычный компрессор'),
]



def _cyr_ratio(text):
    text = text or ''
    cyr = sum(('а' <= ch.lower() <= 'я') or ch.lower() == 'ё' for ch in text)
    return cyr / max(1, len(text))


def _sentence(text):
    text = re.sub(r'\s+', ' ', (text or '').strip())
    if not text:
        return ''
    return text if text.endswith(('.', '!', '?')) else text + '.'


def _content_words(text):
    return {w for w in re.findall(r'[а-яёa-z0-9]{3,}', (text or '').casefold())}


def _repeats_fragment(a, b, min_len=18):
    """True when предложение повторяет длинный кусок уже сказанного."""
    na = re.sub(r'[^а-яёa-z0-9]+', ' ', (a or '').casefold()).strip()
    nb = re.sub(r'[^а-яёa-z0-9]+', ' ', (b or '').casefold()).strip()
    if not na or not nb:
        return False
    for size in range(min(len(na), len(nb)), min_len - 1, -1):
        for start in range(len(na) - size + 1):
            if na[start:start + size] in nb:
                return True
    return False


def _redundant(a, b, threshold=0.34):
    """True when two sentences say почти одно и то же (общая лексика)."""
    wa, wb = _content_words(a), _content_words(b)
    if not wa or not wb:
        return False
    return len(wa & wb) / len(wa | wb) >= threshold


def _keyword_hint(plugin):
    blob = f'{plugin.get("name", "")} {plugin.get("kind", "")}'.casefold()
    for pattern, hint in KEYWORD_HINTS:
        if re.search(pattern, blob, re.I):
            return hint
    return ''


def _family_hint_for(plugin):
    family = plugin.get('family') or ''
    kind = (plugin.get('kind') or '').casefold()
    name = (plugin.get('name') or '').casefold()
    if 'sidechain' in kind or 'ducking' in kind or 'ultrapump' in name:
        return 'Ритмичный sidechain-pump: место под удар, не автоматический фейдер.'
    if 'rockrack' in name:
        return 'Восемь amp от clean до metal плюс кабинеты; не один high-gain пресет.'
    if 'meq-5' in name or 'meq 5' in name:
        return 'Pultec для середины: peak и dip в mid, а не классический подъём и срез низа.'
    if 'dopamine' in name:
        return 'Оживляет уже существующие гармоники как tape encoder, не рисует новые и не делает transient shaping.'
    if 'oneknob pressure' in name:
        return 'Одной ручкой добавляет плотность и pump — это не прозрачный компрессор.'
    if 'mondomod' in name:
        return 'Качает громкость, высоту или панораму — tremolo, vibrato, auto-pan.'
    if 'exodelay' in name:
        return 'Modulation delay нескольких эр: chorus/flange как режимы echo, не doubler.'
    if name.endswith('torque') or name == 'waves torque':
        return 'Перенастраивает тональный резонанс барабана, а не просто добавляет низ.'
    if family == 'Subharmonic и psychoacoustic bass' and ('loair' in name or 'subharmonic generator' in kind):
        return 'Синтезирует частоты ниже исходника — это sub, не гармоники для маленькой колонки.'
    if family == 'Leveling, riders и upward compression' and 'rider' not in name and 'rider' not in kind:
        return 'Выравнивает громкость: подтягивает тихое или слегка давит громкое.'
    if family == 'High-gain guitar amps и suites' and re.search(r'clean|crunch|jazz|multi-amp|suite', kind):
        return 'Несколько каналов amp: не только высокий Gain.'
    if name == 'flint':
        return 'Быстрый пик-лимитирующий компрессор: ловит пики и окрашивает транзиенты, release меняет характер.'
    return FAMILY_HINT.get(family, '')


# Русские версии практических заметок (перенос смысла без потери фактов).
# Файл пополняется партиями; ключ — исходная заметка из каталога.
from pathlib import Path as _Path
import json as _json
_NOTES_RU = {}
_np = _Path(__file__).with_name("notes_ru.json")
if _np.exists():
    _NOTES_RU = _json.loads(_np.read_text(encoding="utf-8"))


def ru_note(text: str) -> str:
    key = (text or "").strip()
    if not key:
        return text
    for variant in (key, key.rstrip("."), key.rstrip(".") + "."):
        if variant in _NOTES_RU:
            return _NOTES_RU[variant]
    # каталог хранит укороченную заметку: ищем русскую версию по началу
    base = key.rstrip(".")
    if len(base) >= 40:
        for src, ru in _NOTES_RU.items():
            if src.startswith(base):
                return ru
    return text

PRODUCT_SIMPLE={
    'Chakra':'Одним главным macro смешивает три harmonic colors, затем Tone EQ, THD и Mix формируют weight, density, openness и analog-style color',
    'Ultimate Snare':'Специализированно формирует snare через Heat, Body, Crack, Air, Punch, Plate и Bomb — от тонкого усиления до dramatic destruction',
    'Session Inspector':'Отдельно открывает DAW session в Safari на macOS и показывает metadata, tracks, plugin list и audio previews без запуска DAW; это не VST insert',
    'Mixing Cheat Sheet':'Обучает слышать frequency regions через Frequency Map, solo диапазонов, instrument pages и подсказки по EQ/compression',
    'Portable Mono Speaker Check':'Проверяет balance и translation через virtual Bluetooth speaker, Pink Noise и level-matched reference workflow',
}


def _this_one_does(plugin):
    if plugin.get('name') in PRODUCT_SIMPLE:
        return PRODUCT_SIMPLE[plugin['name']]
    desc = (plugin.get('description') or '').strip()
    kind = (plugin.get('kind') or '').strip()
    name = plugin.get('name', '')
    # Не повторять название: первая фраза карточки уже „<name> — <роль>“.
    for lead in (f"{name} — ", f"{name} - ", f"{name}: "):
        if desc.casefold().startswith(lead.casefold()):
            desc = desc[len(lead):].strip()
            break
    # Описание может начинаться с названия без тире: «AHEAD объединяет...».
    # Заменяем на «Этот плагин», чтобы не повторять имя в одном абзаце.
    if name and desc.casefold().startswith(name.casefold() + ' '):
        rest = desc[len(name):].lstrip()
        if rest and rest[0].islower():
            desc = 'Этот плагин ' + rest
    hint = _keyword_hint(plugin)
    if _cyr_ratio(desc) >= 0.18 and len(desc) >= 60:
        # У карточки уже есть конкретное русское описание. Общий подсказчик
        # по ключевому слову здесь только добавляет шум и иногда противоречит
        # продукту (например, «sidechain» в описании компрессора).
        return desc.rstrip('.')
    if _cyr_ratio(desc) >= 0.18 and len(desc) >= 24:
        core = desc.rstrip('.')
        if hint and hint[:18].casefold() not in core.casefold():
            return f'{core}: {hint}'
        return core
    if hint:
        return hint
    if kind and _cyr_ratio(kind) >= 0.18:
        return kind.rstrip('.')
    family_hint = _family_hint_for(plugin)
    if family_hint:
        return family_hint.rstrip('.')
    if kind:
        return f'в каталоге его роль записана как {kind}'
    return 'меняет звук в рамках своего семейства'


def _source_phrase(sources):
    names = [s for s in sources if s][:4]
    if not names:
        return 'тех дорожках, где он указан в каталоге'
    if len(names) == 1:
        return names[0]
    return ', '.join(names[:-1]) + ' и ' + names[-1]


def beginner_copy(plugin, profile, sources):
    cat = CATEGORY.get(plugin.get('category'), {
        'tool': 'плагин обработки',
        'what': 'Он меняет звук под конкретную задачу.',
        'hear': 'Слушайте разницу с выключенным плагином на одной громкости.',
        'when': 'Когда задача уже слышна без стойки.',
        'start': 'Начните с малого Amount и сравните Bypass.',
    })
    if plugin.get('name') == 'Session Inspector':
        cat = {
            'tool': 'отдельное HTML-приложение для просмотра DAW-сессии',
            'what': 'Оно открывает поддерживаемый project/session file в Safari на macOS и показывает metadata, tracks, plugins и доступные audio previews без запуска DAW.',
            'hear': 'Session Inspector не обрабатывает и не меняет звук: это read-only просмотр проекта.',
            'when': 'Перед открытием или передачей session, чтобы проверить структуру и зависимости.',
            'start': 'Запустить отдельно в Safari на Mac. Не добавлять в Inserts, Sends или Monitoring chain.',
        }
    ACOUSTICA_CAT = {
        'Remix': {
            'tool': 'AI-инструмент разделения микса на стемы',
            'what': 'Он разделяет готовый микс на Vocals, Piano, Bass, Drums и Other и показывает микшер с фейдерами, Solo, Mute и Sensitivity.',
            'hear': 'Стемы можно перебалансировать или обработать отдельно. Проверяйте сумму: разделение может добавить фазовые потери и spill.',
            'when': 'Для ремикса, анализа или отдельной обработки слоёв готового микса.',
            'start': 'Sensitivity 0%, все Stem Gain 0 dB. Меняйте только один стем и проверяйте sum с bypass.',
        },
        'Remix:Drums': {
            'tool': 'AI-инструмент разделения барабанов на стемы',
            'what': 'Он разделяет барабанную запись на Kick, Snare, Hi-Hat, Cymbals, Toms и Other с независимыми Gain, Pan, Solo, Mute и Sensitivity.',
            'hear': 'Появляется возможность пересобрать kit и обработать стемы отдельно. Следите за ghost notes и spill между микрофонами.',
            'when': 'Для живых барабанов, drum loops и параллельной обработки отдельных элементов kit.',
            'start': 'Sensitivity 0%, Stem Gain 0 dB. Для параллели используйте multi-channel outputs, а не только внутренние фейдеры.',
        },
        'DeBleed:Drums': {
            'tool': 'AI-инструмент удаления mic bleed',
            'what': 'Он уменьшает проникновение соседних барабанов и тарелок в микрофон выбранного инструмента, сохраняя естественный удар.',
            'hear': 'Микрофон становится чище и суше. Если исчезают слабые удары, de-bleeding слишком сильный.',
            'when': 'Когда bleed мешает gate, EQ или компрессии живого kit.',
            'start': 'Drum Type по микрофону, Sensitivity 0%, Floor −60 dB. Trigger Threshold — по самым тихим полезным ударам.',
        },
        'Dither': {
            'tool': 'утилита dither и noise shaping',
            'what': 'Она добавляет очень тихий шум при уменьшении bit depth, чтобы убрать корреляцию ошибок квантования, и может переместить этот шум по спектру.',
            'hear': 'На слух dither почти незаметен; его задача — не оставить цифровую грязь на тихих хвостах. Слишком сильный noise shaping слышен как шипение.',
            'when': 'Только на экспорте при переходе с большей разрядности на меньшую.',
            'start': 'Target 16 или 24 bit, Dither level 100%. Noise shaping включайте для 16 bit; Max. noise shaping не выкручивайте в максимум.',
        },
        'Acoustica ARA2': {
            'tool': 'ARA2-плагин для редактирования клипов',
            'what': 'Он встраивает полный clip editor Acoustica в ARA2-совместимую DAW, чтобы правки клипа синхронизировались с сессией.',
            'hear': 'Сам плагин не окрашивает звук: меняется удобство редактирования. После завершения правок изменения лучше зарендерить.',
            'when': 'Когда нужно редактировать клип в Acoustica, не экспортируя файлы вручную.',
            'start': 'Поставить первым insert на дорожку. В Luna использовать Warp/ARA, в Fender Studio Pro — Event FX.',
        },
        'Link': {
            'tool': 'AAX-мост между Pro Tools и Acoustica',
            'what': 'Он передаёт выбранный клип из Pro Tools в Acoustica и возвращает результат обратно через AudioSuite и Render.',
            'hear': 'Звук меняется только после обработки в Acoustica; Link отвечает за transfer, а не за окраску.',
            'when': 'Когда работа идёт в Pro Tools, а редактирование удобнее в Acoustica.',
            'start': 'AudioSuite > Other > Acoustica 8 Link, отправить клип, отредактировать и нажать Render.',
        },
        'Vitalize': {
            'tool': 'гармонический enhancer присутствия',
            'what': 'Он добавляет presence и sparkle синтезом гармоник, а не подъёмом EQ, поэтому меньше усиливает шум и сибилянты.',
            'hear': 'Источник становится ярче и ближе. Если появилась резкость, добавки слишком много.',
            'when': 'Когда верх кажется закрытым, но обычный high shelf делает звук резким.',
            'start': 'Dry 0 dB, Vitalize −6 dB. Low cut 100–200 Hz; высокий shelf поднимать осторожно.',
        },
        'Phono Filter': {
            'tool': 'phono-корректор и PCM emphasis',
            'what': 'Он воспроизводит кривую phono-преампа для винила и PCM emphasis/de-emphasis для DAT и ранних CD.',
            'hear': 'Меняется наклон всего спектра, а не отдельная частота. Неверная кривая делает запись тонкой или глухой.',
            'when': 'При оцифровке винила без корректора или подготовке LP-мастера.',
            'start': 'De-emphasis + RIAA для винила. Output level выровнять с bypass; T1/T2/T3 менять только по документации.',
        },
        'DeFilter': {
            'tool': 'автоматический эквалайзер и анализатор резонансов',
            'what': 'Он анализирует спектр и строит корректирующий фильтр, который выравнивает тон, убирает резонансы и comb filtering.',
            'hear': 'Запись становится ровнее и чище, но при слишком сильной коррекции теряет характер. Сравнивайте с bypass на одной громкости.',
            'when': 'Когда комната, микрофоны или разные дубли дают неровный тембр.',
            'start': 'Learn 15–30 секунд busy material, затем выключить Learn. Target Speech для речи, Automatic для сохранения тембра.',
        },
    }
    if plugin.get('name') in ACOUSTICA_CAT:
        cat = ACOUSTICA_CAT[plugin['name']]
    if plugin.get('family') == 'Pitch correction':
        cat = {
            'tool': 'редактор высоты и времени нот',
            'what': 'Он анализирует музыкальные ноты и позволяет исправлять pitch и timing отдельных мест, не обрабатывая всю дорожку одинаково.',
            'hear': 'Исполнение становится точнее, но должно сохранять естественные переходы, vibrato, согласные и фразировку. Если голос звучит механически — коррекции слишком много.',
            'when': 'После comping и clip editing, когда слышны конкретные неточные ноты или timing-проблемы.',
            'start': 'Работайте на чистом dry-сигнале до EQ, compression и пространственных эффектов. Сначала исправляйте только явные ошибки.',
        }
    family_hint = '' if plugin.get('name') in PRODUCT_SIMPLE else _family_hint_for(plugin)
    does = _this_one_does(plugin)
    src = _source_phrase(sources)
    name = plugin['name']
    dev = plugin.get('developer') or 'разработчика'
    note = (plugin.get('note') or '').strip()

    many_sources = len(sources or []) >= 6
    catalog_line = (
        'Это отдельная standalone utility, а не плагин внутри DAW.'
        if plugin.get('standalone') else
        'В каталоге он встречается на разных источниках — это карта базы, не официальное «типичное применение».'
        if many_sources else
        f'В каталоге он встречается в том числе на {src}. Это карта этой базы, не официальный список типичных задач.'
    )
    # Быстрая карточка отвечает на три вопроса: что это, что делает именно
    # этот продукт и чем он полезен. Служебную строку «в каталоге встречается»
    # оставляем только в полном описании, иначе она повторяется в 594 карточках.
    simple = ' '.join(filter(None, [
        _sentence(f'{name} — {cat["tool"]}'),
        _sentence(does[0].upper() + does[1:] if does and does[0].islower() else does),
        _sentence(family_hint) if family_hint and len(does) < 90 and family_hint[:24].casefold() not in does.casefold() and not _redundant(family_hint, does) and not _repeats_fragment(family_hint, does) else '',
    ]))

    # «Что изменится в звуке» — это слуховая реакция, а не повтор описания.
    # Шаблон «Именно у X это звучит так» читался как машинная вставка.
    sound_parts = [cat['hear']]
    if does and not _redundant(does, cat['hear']) and not _repeats_fragment(does, cat['hear']):
        sound_parts.append(does)
    sound_parts.append(cat['start'])
    sound = ' '.join(filter(None, (_sentence(x) for x in sound_parts)))

    note = ru_note(note)
    why_bits = [
        _sentence(cat['when']),
    ]
    if note and len(note) > 20:
        _note = note.rstrip(".")
        why_bits.append(_sentence(_note[0].upper() + _note[1:]))
    choose = (profile or {}).get('choose') or ''
    if choose and _cyr_ratio(choose) >= 0.30:
        why_bits.append(_sentence(choose))
    why = ' '.join(why_bits)

    full = ' '.join(filter(None, [
        _sentence(f'{name} разработан {dev}. Это {cat["tool"]}'),
        _sentence(cat['what']),
        _sentence(f'Чем этот экземпляр отличается в каталоге: {does}'),
        _sentence(family_hint) if family_hint and not _redundant(family_hint, does) and not _redundant(family_hint, cat['what']) and not _repeats_fragment(family_hint, does) else '',
        _sentence('В Plugin Navigator это standalone utility: она не участвует в plugin chains и не загружается как insert') if plugin.get('standalone') else _sentence(f'В картах этой базы он встречается в том числе на {src}. Это порядок каталога, не официальное типичное применение'),
        _sentence(cat['hear']),
        _sentence(cat['start']),
        _sentence(f'Пометка: {note.rstrip(".")}') if note else '',
    ]))

    return {
        'simple': simple,
        'sound': sound,
        'why': why,
        'full': full,
    }
