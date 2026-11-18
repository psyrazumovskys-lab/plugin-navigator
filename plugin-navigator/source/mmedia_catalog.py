"""M Media Bundle 26.10: the sixteen Audioloom products missing from 3.22.0.

The user's bundle screenshot lists 68 products. Fifty-one were already in the
catalogue; Box Of Color is already present under its official name
"Box Of Color 1" (v2), so it is not duplicated here. The remaining sixteen are
added with full cards, product-specific controls and starting points.

Facts, control names and signal-flow descriptions come from the official
Audioloom product pages linked in each card. Prices are deliberately omitted.
"""

CAT_DYN = 'Dynamics'
CAT_EQ = 'EQ и tone shaping'
CAT_SAT = 'Saturation и color'
CAT_STRIP = 'Channel strips и macros'
CAT_LOW = 'Low-end processing'
CAT_FX = 'Creative FX и sound design'

FAM_CINEMATIC = 'Cinematic и multi-stage dynamics'
FAM_AIR = 'Air, presence и high-frequency tone'
FAM_HARM = 'Harmonic enhancers'
FAM_CLEAN_COMP = 'Чистые и универсальные компрессоры'
FAM_CREATIVE_COMP = 'Creative и extreme compression'
FAM_GATE = 'Gate и expander'
FAM_DRUM_MACRO = 'Drum, kick и snare macros'
FAM_LOFI = 'Cassette и lo-fi'
FAM_LOW = 'Kick, bass и body processors'
FAM_MODULAR = 'Modular и multi-FX'
FAM_DARK_FX = 'Cinematic и lo-fi transformations'
FAM_ANALOG = 'Console, preamp и analog path'


def card(name, category, family, kind, where, description, analogues,
         priority, note, link):
    return {
        'id': __import__('re').sub(r'[^a-z0-9]+', '-', name.casefold()).strip('-'),
        'category': category, 'family': family, 'name': name,
        'developer': {
            'DUEL XT': 'Audiorift',
            'AirXciter': 'Audiotoolshed',
            'HarXciter': 'Audiotoolshed',
            'HarXciter XL': 'Audiotoolshed',
            'Flint': 'Canvas Audio',
            'Super Awesome Drum Gate': 'Gelbertone Audio',
            'Percussive': 'Kura Plugins',
            'Lo-Fi': 'Raytown Productions',
            '808 AUTHORITY': 'ShaneRoss',
            'DARK AUTHORITY': 'ShaneRoss',
            'MENACE': 'ShaneRoss',
            'Emulsion': 'Smart Audio Solution',
            'TIMBRAL BOX': 'Smart Audio Solution',
            'Ultimate Cymbals And Rooms': 'The Ultimate Production',
            'Ultimate Kick': 'The Ultimate Production',
            'Ultimate Toms': 'The Ultimate Production',
        }[name],
        'kind': kind, 'where': where,
        'description': description, 'analoguesText': analogues,
        'priority': priority, 'note': note, 'link': link,
    }


MMEDIA_PLUGINS = [
    card(
        'DUEL XT', CAT_DYN, FAM_CINEMATIC,
        'Трёхстадийный кинематографичный движок: сатурация, динамика и limiter',
        'Трейлеры, кинематографичная музыка, басы, удары, синты, шины и мастер',
        'DUEL XT — расширенная версия бесплатного DUEL LT для тех, кому нужен полный контроль над импактом. Одна ручка AMOUNT двигает всю цепочку, а CHARGE управляет основной компрессией и плотностью, ENERGY поднимает тихие детали и sustain. Шесть режимов сатурации с Drive, Output и фильтрами до стадии позволяют выбрать характер гармоник. Low/Mid/High правят тон уже внутри движка. Финальный limiter (ограничитель пиков) работает в характерах Safe, Modern и Punch, с Gain, Ceiling и Release. Input Gain Link, Auto Gain и Gain Match дают честное сравнение без обмана громкостью. Oversampling до 16x (внутреннее повышение частоты) и браузер пресетов завершают рабочий процесс.',
        'DUEL LT, Epicizer, Busboy, The Compressor Code, Ozone 12 suite',
        'Основной',
        'Версия 1.0.1 из комплекта. Начните с AMOUNT 20–40%, CHARGE 25–40%, ENERGY 15–25% и Gain Match On. Сатурацию и limiter включайте после того, как найден баланс. На мастере держите Ceiling −0.3…−1 dBFS и не пытайтесь limiter-ом исправить пики микса.',
        'https://www.audioloom.com/audiorift/duel-xt',
    ),
    card(
        'AirXciter', CAT_EQ, FAM_AIR,
        'Одной ручкой добавляет воздух и шёлк, сохраняя транзиенты',
        'Вокал, тарелки, акустическая гитара, синты и весь микс',
        'AirXciter — намеренно простой эксайтер: одна ручка AIR одновременно открывает верх и добавляет ламповые гармоники. Под капотом линейно-фазовый высокочастотный диапазон идёт параллельно с сатурацией, поэтому подъём остаётся музыкальным, а атака не размывается. Плагин бесплатный, работает до 16x oversampling и имеет регулируемый Output. На тусклом материале ручка действует быстро, но передозировка легко утомляет слух: начинайте с малых значений и возвращайтесь к dry.',
        'HarXciter, HarXciter XL, Chakra, 8K',
        'Быстрый workflow',
        'Версия 1.0.0 из комплекта. Начните с AIR 10–20% на вокале и 5–15% на тарелках. Если верх стал резким, уменьшите ручку вдвое, а не поднимайте Output. Проверяйте на моно-системе и в полном миксе.',
        'https://www.audioloom.com/audiotoolshed/airxciter',
    ),
    card(
        'HarXciter', CAT_SAT, FAM_HARM,
        'Толщина, презенс и воздух через параллельную ламповую сатурацию',
        'Вокал, барабаны, бас, гитара, синты и шины',
        'HarXciter добавляет частотный подъём, гармоники, сатурацию и даже дисторшн, не съедая транзиенты. Большая ручка DRIVE задаёт силу, а слайдер — область, где появляется улучшение. RMS-калибровка автоматически ставит внутренние уровни в рабочую зону и согласует вход с выходом, поэтому плагин не обманывает громкостью. Дополнительно есть hi- и low-pass фильтры, Output gain и oversampling до 16x. Это инструмент для случаев, когда EQ и обычная сатурация не дают нужной плотности.',
        'AirXciter, HarXciter XL, Chakra, Forge',
        'Основной',
        'Версия 1.0.0 из комплекта. Начните с DRIVE 20–35% и среднего положения слайдера. На вокале двигайте слайдер в область презенса, на басу — ниже, чтобы добавить слышимых гармоник. Сравнивайте при одинаковом Output.',
        'https://www.audioloom.com/audiotoolshed/harxciter',
    ),
    card(
        'HarXciter XL', CAT_SAT, FAM_HARM,
        'Расширенный HarXciter: режимы, mid/side, parallel length и ширина',
        'Вокал, барабаны, бас, гитара, синты, шины и мастер',
        'HarXciter XL сохраняет идею параллельной ламповой сатурации HarXciter, но добавляет контроль над тем, где и как она работает. Три режима сатурации меняют характер гармоник, выбор Mid, Side или Full Stereo определяет область обработки, а отдельная ручка длины параллельного слоя управляет его поведением. Есть стереоширина, hi- и low-pass фильтры, Output и калибровка уровня. На мастере и шинах работает как тонкий enhancer, на отдельных инструментах — как плотный характер.',
        'HarXciter, AirXciter, Chakra, Forge',
        'Основной',
        'Версия 1.0.0 из комплекта. Начните с DRIVE 15–30%, режима 1 и Full Stereo. Для ширины используйте Mid/Side только после проверки моно. Parallel length меняйте небольшими шагами: это не dry/wet, а отдельная характеристика слоя.',
        'https://www.audioloom.com/audiotoolshed/harxciter-xl',
    ),
    card(
        'Flint', CAT_DYN, FAM_CREATIVE_COMP,
        'Пик-лимитирующий компрессор с фиксированно быстрой атакой и регулируемым release',
        'Агрессивный вокал, барабанные шины, комнаты, параллельная компрессия и мастер',
        'Flint — Dynamic Limiting Amplifier от Canvas Audio: компрессор-ограничитель пиков с очень быстрой фиксированной атакой (срабатывает сразу, без настройки). Он ловит агрессивные транзиенты раньше, чем они успевают выйти из микса, а регулируемый Release меняет характер от дикого и агрессивного до прозрачного и мощного. Основную работу делает COMPRESSION; Input и Output могут дополнительно загнать каскад в более грязный режим. Release Mod возвращает жизнь пережатому материалу, Lookahead (упреждение) смягчает начальные пики. Есть sidechain high-pass (управляющий вход с фильтром низа), Mix, Lo-Fi для телефонного эффекта, 4x oversampling (внутреннее повышение частоты) и metering.',
        'Busboy, The Compressor Code, Smashburger Compressor, Ozone 12 suite',
        'Быстрый workflow',
        'Версия 1.0.0 из комплекта. Начните с COMPRESSION 25–40%, Release в среднем положении и Mix 100%. Lookahead включайте только при экстремальном сжатии. На барабанах сначала сравните с bypass при одинаковом Output.',
        'https://www.audioloom.com/canvas-audio/flint',
    ),
    card(
        'Super Awesome Drum Gate', CAT_DYN, FAM_GATE,
        'Де-блидинг и многополосный gate для близких микрофонов барабанов',
        'Бочка, малый, томы, перкуссия и близкие микрофоны установки',
        'Super Awesome Drum Gate делает чистку близких микрофонов простой: одна ручка MAGIC вырезает тарелки, протекающие в канал, а HIT RECOVERY возвращает удары, которые нельзя потерять. Многополосный режим с четырьмя ручками задаёт threshold (порог срабатывания), crossover (частоту раздела полос) и отдельные release для высоких и низких полос — получается почти сэмпловый контроль. Внешний sidechain (управляющий сигнал с другой дорожки) с key-spike (коротким щелчком-триггером) или очищенной копией дорожки работает точнее всего. Lookahead (упреждение) и анти-чаттер (защита от дребезга) помогают избежать ложных срабатываний.',
        'Gateway, DeBleed:Drums, Drumformer, Ultimate Snare',
        'Основной',
        'Версия 1.0.7 из комплекта. Сначала настройте MAGIC и HIT RECOVERY без многополосности. Затем включите sidechain от key-spike дорожки. Threshold ставьте по самым тихим полезным ударам, а release high/low — по длине хвоста. Проверяйте, чтобы gate не обрезал ghost notes.',
        'https://www.audioloom.com/gelbertone-audio/super-awesome-drum-gate',
    ),
    card(
        'Percussive', CAT_STRIP, FAM_DRUM_MACRO,
        'Канальная полоса для барабанов: EQ, drive, транзиенты, sustain и clipper',
        'Бочка, малый, томы, перкуссия, лупы и барабанная шина',
        'Percussive собирает в одном окне инструменты, которые обычно занимают пять плагинов. Tone даёт четыре музыкальные полосы: low shelf (низкая полка) 60/100 Гц, bell (узкая полоса) 200/500 Гц, bell 1/3 кГц и high shelf (высокая полка) 5/10 кГц. При полном спаде low shelf превращается в low cut (срез низа). Drive предлагает два характера: трансформатор (Mode I) и ленту (Mode II). Dynamics — это Attack-транзиент-шейпер (управление атакой), Sustain, clipper (срез пиков), оптимизированный под перкуссию, и Make-Up (компенсация уровня). Всё вместе работает как быстрый drum strip без длинной цепи.',
        'Kick Slammer, Ultimate Snare, Deux Clipper, The Compressor Code',
        'Основной',
        'Версия 1.0.4 из комплекта. Начните с Tone: low shelf +1…2 dB, лёгкий спад 200–500 Гц, presence 1–3 кГц по вкусу. Drive Mode I для плотности, Mode II для мягкости. Attack +10–20%, Sustain по длине удара, clipper — только после настройки баланса.',
        'https://www.audioloom.com/kura-plugins/percussive',
    ),
    card(
        'Lo-Fi', CAT_SAT, FAM_LOFI,
        'Одна ручка Lo-Fi, независимый crackle, резонансный фильтр и дисторшн',
        'Лупы, сэмплы, вокал, акустическая гитара, синты и переходы',
        'Lo-Fi даёт винтажный характер за одно движение. Большая ручка LO-FI — сердце плагина: она умно усиливает остальные параметры и ведёт звук от чистого и современного к тёплому, шумному и пыльному. CRACKLE остаётся независимым, потому что виниловый шум нужен не всегда. RESO добавляет резонансный фильтр — от едва заметного движения до драматического свиста, DISTORT — тёплый сатурационный рык. Три ручки легко автоматизировать, чтобы строить энергию и переходы.',
        'Tape MELLO-FI, Unfiltered Audio lo-fi-af, 8K',
        'Быстрый workflow',
        'Версия 1.0.10 из комплекта. Начните с LO-FI 15–30%, CRACKLE 0–10%, RESO по вкусу. Для телефонного эффекта поднимите Reso и Distort, но проверьте разборчивость вокала. Автоматизируйте LO-FI на переходах, а не крутите её вручную.',
        'https://www.audioloom.com/raytown-productions/lo-fi',
    ),
    card(
        '808 AUTHORITY', CAT_LOW, FAM_LOW,
        'Семь ручек для веса, переводимости и контроля 808',
        '808, саб-бас, бочка, бас-гитара и низкие шины',
        '808 AUTHORITY решает типовые проблемы низа без длинной цепи. SUB FOCUS добавляет контролируемый вес, TRANSLATE создаёт гармоники, благодаря которым 808 слышно на телефонах и маленьких колонках, TAIL TIGHTEN подтягивает хвост, чтобы длинный бас не расползался. KICK SPACE освобождает место для бочки, MONO LOCK сводит низ к центру, OUTPUT MATCH компенсирует уровень для честного сравнения. Центральная AUTHORITY подмешивает параллельный слой плотности и импакта.',
        'SubTec, SubMass, Kick Slammer',
        'Основной',
        'Версия 1.0.2 из комплекта. Начните с SUB FOCUS 20–30%, TRANSLATE 25–40%, TAIL TIGHTEN 20–30%. KICK SPACE поднимайте только если бочка действительно конфликтует. MONO LOCK держите включённым на 808. AUTHORITY — по вкусу, но не вместо баланса.',
        'https://www.audioloom.com/shaneross/eightzeroeight-authority',
    ),
    card(
        'DARK AUTHORITY', CAT_FX, FAM_MODULAR,
        'Пять движков тьмы: CORRUPT, MALFORM, DOMINION, ABYSS и POSSESS',
        'Мелодии, синты, пэды, бас, вокал, сэмплы и саунд-дизайн',
        'DARK AUTHORITY — творческий multi-FX для тех, кто меняет идентичность звука, а не просто микширует. CORRUPT добавляет гармоническое разрушение и грязь, MALFORM деформирует характер через фильтрацию, спектральное движение и модуляцию, DOMINION сжимает и уплотняет сигнал, ABYSS утаскивает его в огромное тёмное пространство, а POSSESS подмешивает низкую pitch/formant-тень. Пять макросов можно комбинировать: от едва заметной порчи до полного преображения. В комплекте фабричные пресеты вроде TWISTED CROWN, BLACK GLASS и THE POSSESSED.',
        'MENACE, Unfiltered Audio lo-fi-af, Chakra',
        'Альтернатива / характер',
        'Версия 1.0.1 из комплекта. Начните с одного движка: CORRUPT 15–25% или MALFORM 20–30%. DOMINION добавляйте после баланса, ABYSS — на send или параллельно. POSSESS легко перегружает низ, поэтому проверяйте моно и оставляйте запас.',
        'https://www.audioloom.com/shaneross/dark-authority',
    ),
    card(
        'MENACE', CAT_FX, FAM_DARK_FX,
        'Одна ручка: затемнение, сатурация, дестабилизация, ширина и низкий слой',
        'Мелодии, пиано, колокольчики, гитары, синты, сэмплы, пэды и вокал',
        'MENACE постепенно уводит обычный звук в тёмную территорию. По мере роста ручки сигнал темнеет, насыщается, дестабилизируется, расширяется и опускается вниз; на максимуме появляется глубокий pitch-shifted слой с почти демоническим присутствием. Обработка сгруппирована так, чтобы оставаться музыкальной: 0–25% — тень и вес, 25–50% — гармоническая агрессия, 50–75% — движение и нестабильность, 75–100% — полное преображение. Без меню и страниц параметров.',
        'DARK AUTHORITY, Unfiltered Audio lo-fi-af, Tape MELLO-FI',
        'Быстрый workflow',
        'Версия 1.0.0 из комплекта. Начните с MENACE 15–30% для тени и 50–65% для заметного характера. На вокале следите за разборчивостью, на басу — за моно-совместимостью. Автоматизируйте ручку на переходах.',
        'https://www.audioloom.com/shaneross/menace',
    ),
    card(
        'Emulsion', CAT_SAT, FAM_ANALOG,
        'Эмулятор четырёх конвертеров A/D–D/A с THD и смешиванием окрасок',
        'Отдельные инструменты, шины и мастер',
        'Emulsion воспроизводит характер четырёх классических конвертеров и добавляет цифровой режим DIGITAL, позволяя смешивать окраски так, как это невозможно в железе. Пять моделей — GREEN, GOLD, GREY, OLD PCM и DIGITAL — дают разные степени цвета и плотности; DIGITAL — чистый THD (цифровые гармоники) без окраски преобразования. DRIVE управляет уровнем сигнала, поступающего в трансформатор или pre-conversion цепь: против часовой — ярче и беднее гармониками, по часовой — богаче и темнее. THD добавляет цифровые гармоники, Color Mix смешивает окраски, Output компенсирует уровень.',
        'Sage Velvet, Monarch Tape Machine, Forge, RoundTrip',
        'Альтернатива / характер',
        'Версия 1.0.15 из комплекта. Начните с модели GREEN или GOLD, DRIVE около нуля и малого THD. На мастере не поднимайте Drive выше нейтрального положения. Сравнивайте при одинаковом Output: Emulsion часто выигрывает уже на минимальных настройках.',
        'https://www.audioloom.com/smartaudiosolution/emulsion',
    ),
    card(
        'TIMBRAL BOX', CAT_SAT, FAM_HARM,
        'Параллельный гармонический эквалайзер с компрессией и трансформатором',
        'Шины, барабаны, акустическая гитара, пиано, вокал и мастер',
        'TIMBRAL BOX создаёт присутствие и подчёркивает звук, не превращая его в сплошную компрессию. Bass, Mid и High — три параллельных секции с собственными SAT MODE, Shape, частотными центрами и фазой; High добавляет Sparkle, Mid — 3D-глубину. Секция параллельной компрессии работает в режимах Instruments и Full Mix, с Movement и Release. Трансформатор 1970-х на сумме добавляет плотность, Gain Link связывает вход и выход, Autogain с Analyze выравнивает уровень. VU 0 соответствует −12 dBFS (цифровой шкале уровня).',
        'Chakra, Forge, HarXciter XL, Sage Velvet',
        'Альтернатива / характер',
        'Версия 1.0.6 из комплекта. Начните с Input по VU, Sat Mode A и малых значений Shape. Трансформатор добавляйте после баланса. Для шин используйте Natural/Linear phase осознанно: Linear даёт больше задержки. Autogain Analyze нажимайте после заметных правок.',
        'https://www.audioloom.com/smartaudiosolution/timbral-box',
    ),
    card(
        'Ultimate Cymbals And Rooms', CAT_STRIP, FAM_DRUM_MACRO,
        'Смягчение тарелок, контроль транзиентов и обработка комнат',
        'Тарелки, overheads, комнатные микрофоны и барабанная шина',
        'Ultimate Cymbals And Rooms собирает обработку верха установки и комнат в одном окне. SMOOTH динамически подавляет жёсткие частоты тарелок только тогда, когда они становятся агрессивными, SHINE возвращает блеск и детализацию, TAME смягчает резкие транзиенты. CRUSH сжимает и насыщает комнаты, DIRT добавляет грязь, DARK делает характер мягче, BLOOM создаёт больше пространства вокруг сухих барабанов, TIGHTEN убирает мутную низкую середину. Всё это позволяет получить больший барабанный образ без длинной цепи.',
        'Ultimate Snare, Busboy, Drumformer',
        'Быстрый workflow',
        'Версия 1.0.1 из комплекта. Начните с SMOOTH 20–35% и TAME 10–20%. SHINE добавляйте после Smooth, иначе резкость вернётся. BLOOM — на параллельной шине или небольшим количеством. CRUSH и DIRT держите умеренными, чтобы комнаты не съели микс.',
        'https://www.audioloom.com/the-ultimate-production/ultimate-cymbals-and-rooms',
    ),
    card(
        'Ultimate Kick', CAT_STRIP, FAM_DRUM_MACRO,
        'Пять макросов для веса, атаки, клика, панча и агрессии бочки',
        'Бочка, барабанная шина, лупы и инструментальные стемы',
        'Ultimate Kick — быстрый shaper для бочки, который сохраняет характер исходника. SUB добавляет глубокий низ и размер, не превращая бочку в грязь, IMPACT усиливает удар и физическое ощущение, убирая лишнюю низкую середину, CLICK возвращает атаку и читаемость в плотном миксе, PUNCH выравнивает транзиент и тело, HEAT добавляет сатурацию, плотность и агрессию вплоть до полного разрушения. Пять макросов работают как законченная цепь, а Mix и Output отвечают за баланс; каждый макрос решает отдельную задачу.',
        'Kick Slammer, SubTec, Ultimate Snare',
        'Быстрый workflow',
        'Версия 1.0.0 из комплекта. Начните с SUB 15–25%, IMPACT 20–30%, CLICK 10–20%, PUNCH 15–25%. HEAT включайте после баланса и не выше 20–30% на акустической бочке. Сравнивайте с bypass при одинаковой громкости.',
        'https://www.audioloom.com/the-ultimate-production/ultimate-kick',
    ),
    card(
        'Ultimate Toms', CAT_STRIP, FAM_DRUM_MACRO,
        'Чистка мутности, атака, HEAT, tighten и polish для томов',
        'Томы, перкуссия, барабанная шина и комнатные микрофоны',
        'Ultimate Toms собирает типовую обработку томов в одном окне. FREQUENCY выбирает проблемную низкую середину, CLEAN убирает мутность и резонанс, ATTACK добавляет удар и читаемость, HEAT даёт сатурацию и характер, TIGHTEN убирает коробочность, POLISH сглаживает жёсткий верх. BLEND смешивает обработанный сигнал с исходным, чтобы сохранить естественность. Это не генератор томов, а быстрый способ привести существующую запись к миксу.',
        'Ultimate Kick, Ultimate Snare, Drumformer',
        'Быстрый workflow',
        'Версия 1.0.0 из комплекта. Начните с FREQUENCY по самой мутной ноте, CLEAN 20–30%, ATTACK 15–25%, TIGHTEN 15–25%. HEAT — после баланса, POLISH — по необходимости. BLEND 100% для полной обработки, меньше — для естественности.',
        'https://www.audioloom.com/the-ultimate-production/ultimate-toms',
    ),
]

MMEDIA_FAMILIES = []

MMEDIA_USES = {
    'DUEL XT': [
        ('Mix Bus / Stereo Bus', 'Компрессия / уровень'),
        ('Drum Bus', 'Компрессия / уровень'),
        ('Synth / Keys Bus', 'Сатурация / цвет'),
        ('Instrument Stem', 'Channel strip / macro'),
    ],
    'AirXciter': [
        ('Lead Vocal', 'EQ / тон'),
        ('Overheads', 'EQ / тон'),
        ('Acoustic Guitar', 'EQ / тон'),
        ('Mix Bus / Stereo Bus', 'EQ / тон'),
    ],
    'HarXciter': [
        ('Lead Vocal', 'Channel strip / macro'),
        ('Drum Bus', 'Сатурация / цвет'),
        ('Bass Guitar', 'Сатурация / цвет'),
        ('Mix Bus / Stereo Bus', 'Сатурация / цвет'),
    ],
    'HarXciter XL': [
        ('Lead Vocal', 'Channel strip / macro'),
        ('Drum Bus', 'Сатурация / цвет'),
        ('Bass Guitar', 'Сатурация / цвет'),
        ('Mix Bus / Stereo Bus', 'Сатурация / цвет'),
    ],
    'Flint': [
        ('Drum Bus', 'Компрессия / уровень'),
        ('Lead Vocal', 'Компрессия / уровень'),
        ('Room Microphones', 'Компрессия / уровень'),
        ('Mix Bus / Stereo Bus', 'Компрессия / уровень'),
    ],
    'Super Awesome Drum Gate': [
        ('Бочка / Kick', 'Gate / expander'),
        ('Малый барабан / Snare / Clap', 'Gate / expander'),
        ('Toms', 'Gate / expander'),
        ('Electric Guitar', 'Gate / expander'),
    ],
    'Percussive': [
        ('Drum Bus', 'Channel strip / macro'),
        ('Бочка / Kick', 'Channel strip / macro'),
        ('Малый барабан / Snare / Clap', 'Channel strip / macro'),
        ('Percussion', 'Channel strip / macro'),
    ],
    'Lo-Fi': [
        ('Samples / Loops', 'Creative FX'),
        ('Drum Loop', 'Creative FX'),
        ('Acoustic Guitar', 'Creative FX'),
        ('FX / Transitions / Sound Design', 'Creative FX'),
    ],
    '808 AUTHORITY': [
        ('808 / Sub Bass', 'Низ / фундамент'),
        ('Бочка / Kick', 'Низ / фундамент'),
        ('Bass Guitar', 'Сатурация / цвет'),
        ('Bass Bus', 'Компрессия / уровень'),
    ],
    'DARK AUTHORITY': [
        ('Lead Vocal', 'Channel strip / macro'),
        ('Synth Lead / Pluck / Arp', 'Сатурация / цвет'),
        ('Pads / Textures', 'Сатурация / цвет'),
        ('FX / Transitions / Sound Design', 'Creative FX'),
    ],
    'MENACE': [
        ('Synth Lead / Pluck / Arp', 'Сатурация / цвет'),
        ('Electric Piano / Keys / Organ', 'Сатурация / цвет'),
        ('Pads / Textures', 'Сатурация / цвет'),
        ('FX / Transitions / Sound Design', 'Creative FX'),
    ],
    'Emulsion': [
        ('Mix Bus / Stereo Bus', 'Сатурация / цвет'),
        ('Drum Bus', 'Сатурация / цвет'),
        ('Bass Guitar', 'Сатурация / цвет'),
        ('Lead Vocal', 'Channel strip / macro'),
    ],
    'TIMBRAL BOX': [
        ('Mix Bus / Stereo Bus', 'Сатурация / цвет'),
        ('Drum Bus', 'EQ / тон'),
        ('Vocal Bus', 'Сатурация / цвет'),
        ('Bass Guitar', 'Сатурация / цвет'),
    ],
    'Ultimate Cymbals And Rooms': [
        ('Hi-hat / Cymbals', 'Убрать резкость / de-harsh'),
        ('Room Microphones', 'Компрессия / уровень'),
        ('Overheads', 'Убрать резкость / de-harsh'),
        ('Drum Bus', 'Channel strip / macro'),
    ],
    'Ultimate Kick': [
        ('Бочка / Kick', 'Channel strip / macro'),
        ('Drum Bus', 'Channel strip / macro'),
        ('Drum Loop', 'Транзиенты'),
        ('Instrument Stem', 'Channel strip / macro'),
    ],
    'Ultimate Toms': [
        ('Toms', 'Channel strip / macro'),
        ('Drum Bus', 'Channel strip / macro'),
        ('Room Microphones', 'Компрессия / уровень'),
        ('Percussion', 'Channel strip / macro'),
    ],
}
