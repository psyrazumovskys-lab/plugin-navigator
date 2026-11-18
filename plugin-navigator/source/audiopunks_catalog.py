"""Audiopunks Everything Bundle: complete catalogue layer (8 products).

Only the eight installers shown in the user's bundle folder are included:
Buenos, Ecoplate Reverb, Mongrel Rack, SansAmp Rack, Spectra 610 Complimiter,
Tape Eater, Telefunken Echomixer and The Great British Spring. EAR 660 is not in
that folder, so it is deliberately not added here.

Facts, control names and placement notes are taken from the official Audiopunks
product pages and manuals linked in each card. Prices are intentionally omitted.
"""

CATEGORY_CREATIVE = 'Creative FX и sound design'
CATEGORY_REVERB = 'Reverb'
CATEGORY_GUITAR = 'Guitar и bass rigs'
CATEGORY_DYNAMICS = 'Dynamics'
CATEGORY_SATURATION = 'Saturation и color'

FAM_MULTI = 'Modular и multi-FX'
FAM_PLATE = 'Plate и chamber reverbs'
FAM_SPRING = 'Spring reverbs'
FAM_PEDALS = 'Pedals, cabinets и IR'
FAM_VCA = 'VCA и bus-компрессоры'
FAM_CASSETTE = 'Cassette и lo-fi'
FAM_PREAMP = 'Console, preamp и analog path'


def card(name, category, family, kind, where, description, analogues,
         priority, note, link):
    return {
        'id': __import__('re').sub(r'[^a-z0-9]+', '-', name.casefold()).strip('-'),
        'category': category, 'family': family, 'name': name,
        'developer': 'Audiopunks', 'kind': kind, 'where': where,
        'description': description, 'analoguesText': analogues,
        'priority': priority, 'note': note, 'link': link,
    }


AUDIOPUNKS_PLUGINS = [
    card(
        'Buenos', CATEGORY_CREATIVE, FAM_MULTI,
        'Early-digital multi-FX со сменными эффект-картами',
        'Синты, пэды, гитары, вокал, барабанные лупы и звуковой дизайн',
        'Buenos — мульти-эффект в духе ранних цифровых машин, собранный Tchad Blake и Audiopunks вокруг сменных «effect cards». Два энкодера управляют параметрами выбранной карточки, отдельные bypass и effect switches позволяют сравнить обработку, а слот карточки меняет сам характер эффекта. В наборе Buenos Notches с качающимися нотчами и стереодвижением, Singularity на алгоритме Spaghettification, Death Flange со swept-reverb, Canyon Reverb с переключателем Gorge и ручкой Flow, а также Micro Pitch Shift с XTalk и Haas. Это окрашивающий творческий инструмент, а не нейтральный корректор.',
        'Soundtoys Effect Rack, Soundtoys Little PrimalTap, Eventide H3000, Waves MetaFlanger',
        'Основной',
        'Начинайте с одной карточки и Mix по вкусу: Buenos быстро становится слишком большим. XTalk и Haas на Micro Pitch Shift проверяйте в mono; Canyon Reverb лучше работает на send, если dry-сигнал должен остаться сухим.',
        'https://audiopunks.com/plugins/buenos-multi-fx/',
    ),
    card(
        'Ecoplate Reverb', CATEGORY_REVERB, FAM_PLATE,
        'Гибридный plate-реверб с непрерывной шириной и фильтрами',
        'Вокал, малый барабан, гитары, струнные, фортепиано и параллельный reverb',
        'Ecoplate Reverb воссоздаёт густой plate-реверб конца шестидесятых по экземпляру Chris Coady. Audiopunks использует гибрид свёртки и алгоритмического реверба: плотный естественный decay сочетается с открытым верхом, а непрерывная Width ведёт от истинного mono до очень широкой стереокартины. Gain-compensated фильтры низких и высоких частот можно ставить до или после эффекта, поэтому тембр меняется без скачка громкости. Есть Mix с режимом LVL, Pre-delay, синхронизация с темпом, входной уровень, аналоговый переключатель и отдельный output gain.',
        'Universal Audio EMT 140, Soundtoys Little Plate, Valhalla Plate, Arturia Rev PLATE-140',
        'Основной',
        'Для вокала начните с Pre-delay 15–30 мс, Mix 15–25% и Width около 100%. Если plate забирает низ, включите high-pass в положении Pre, а не поднимайте Mix. LVL удобен на insert, когда нельзя менять уровень dry-сигнала.',
        'https://audiopunks.com/plugins/ecoplate-reverb/',
    ),
    card(
        'Mongrel Rack', CATEGORY_CREATIVE, FAM_MULTI,
        'Рэковая сборка из восьми процессоров Tchad Blake',
        'Барабаны, бас, вокал, гитары и творческие send-эффекты',
        'Mongrel Rack — собранная Tchad Blake и Audiopunks рэковая цепочка из восьми процессоров с возможностью менять их порядок перетаскиванием. Внутри аналоговые эмуляции Analog Delay 680 на BBD-линии и Vibrato TB Mod по мотивам BOSS VB-2, а также оригинальные Mongrel Mask для характерного EQ, Tremola с переменной формой волны и Pendenza, The Shaft для жёсткого crushed limiting, Mongrelizer для плотности и присутствия, Tesla для стереорасширения и Gator с внутренней sidechain-фильтрацией. Общие Rack Input, Output и Mix позволяют вписать всю сборку в трек или посыл.',
        'Soundtoys Effect Rack, Soundtoys Decapitator, D16 Group Sigmund, Waves Manny Marroquin Distortion',
        'Уникальный / специальный',
        'Сначала соберите 2–3 процессора, а не все восемь. The Shaft и Mongrelizer быстро поднимают уровень: ставьте Rack Output по громкости dry. Gator удобно запускать от бочки или другого источника через sidechain.',
        'https://audiopunks.com/plugins/mongrel-rack/',
    ),
    card(
        'SansAmp Rack', CATEGORY_GUITAR, FAM_PEDALS,
        'Эмуляция SansAmp Classic и PSA-1 со стереорежимами',
        'Бас, электрогитара, бочка и малый через SansAmp, синты и параллельный драйв',
        'SansAmp Rack — совместная работа Audiopunks и Tech 21: в одном плагине воссозданы педаль SansAmp Classic с её character-переключателями и рэковый PSA-1 с полным набором регулировок. Classic даёт выбор LEAD, NORMAL или BASS и формирует верхнюю середину через PRESENCE и AMPLIFIER; PSA-1 добавляет BUZZ, PUNCH и CRUNCH для низкого, среднего и верхнего диапазонов, а также DRIVE, LOW/HIGH и LEVEL. Стереорежимы L/R и M/S, связывание каналов, отдельные insert points, Mix и переключатель фазы позволяют использовать эмуляцию не только на гитаре, но и на барабанах или параллельной шине.',
        'Neural DSP Archetype: Gojira, Line 6 Helix Native, Overloud TH-U, Brainworx bx_rockrack V3',
        'Основной',
        'Для баса начните с Classic NORMAL, умеренного DRIVE и Mix 100%; для бочки Tchad Blake попробуйте короткий параллельный слой с PSA-1 и высоким CRUNCH. В M/S проверьте центр: перегруз только side может развалить бочку.',
        'https://audiopunks.com/plugins/sansamp-rack/',
    ),
    card(
        'Spectra 610 Complimiter', CATEGORY_DYNAMICS, FAM_VCA,
        'Компрессор и пиковый лимитер по схеме Уильяма Диллея',
        'Барабанная шина, вокал, бас, микс-шина и параллельная компрессия',
        'Spectra 610 Complimiter воссоздаёт Model 610 середины шестидесятых по оригинальным схемам и заметкам Уильяма Г. Диллея. Это не последовательная цепочка limiter → compressor: пиковый лимитер и компрессор взаимодействуют в зависимости от материала. Slope непрерывно меняется примерно от 1.1:1 до 100:1, release компрессора — от 50 мс до более 10 секунд, а атака подстраивается автоматически. Режимы Peak Limiting Only, Compression + Limiting и Compression Only дают три разных способа управления; Vintage и Modern меняют гармоники и реакцию, Mism разводит каналы, а Mix и Input Pad помогают вписать прибор в цепь.',
        'Waves PuigChild 670, Waves CLA-76, Purple Audio MC77, UREI 1176',
        'Основной',
        'Для drum bus: Vintage, режим Compression + Limiting, Slope 4:1–8:1, Input до коротких вспышек threshold LED и Mix 70–100%. В Peak Limiting Only держите Slope и Release быстрыми, а вход — только на пиках.',
        'https://audiopunks.com/plugins/spectra610complimiter/',
    ),
    card(
        'Tape Eater', CATEGORY_SATURATION, FAM_CASSETTE,
        'Двухдвижковый кассетный модулятор с Chew-секцией',
        'Гитары, синты, вокал, лупы, пэды и киношные несовершенства',
        'Tape Eater объединяет физически смоделированный кассетный тракт и Chew-движок, который воспроизводит случайности «съеденной» плёнки. Кассетная секция отвечает за глубину, bias, тембр, azimuth drift и естественную компрессию; Chew добавляет органичную нестабильность высоты, warble, dropouts и Magnetosis — случайные падения питча. Advanced Chew Controls дают скорость, randomness, режимы Standard/Mismatched для L/R и амплитудную модуляцию. Встроенный симулятор динамика, входной и выходной drive, EQ, playhead angle и кнопка Play/Stop превращают плагин в игровой инструмент, а не в чистый tape-эмулятор.',
        'Waves Kramer Tape, Softube Tape, Arturia Tape MELLO-FI, Soundtoys EchoBoy',
        'Уникальный / специальный',
        'Начните с Chew 20–30%, Magnetosis 10–20% и Internal Mix 100%; на мелодичных источниках Mismatched даёт более живое движение, но проверяйте mono. Для лупов печатайте удачный случайный вариант в audio: повторить его точно не получится.',
        'https://audiopunks.com/plugins/tape-eater/',
    ),
    card(
        'Telefunken Echomixer', CATEGORY_SATURATION, FAM_PREAMP,
        'Германиевый преамп, distortion и пружинный реверб 1960 года',
        'Вокал, барабаны, бас, гитара, синты и микс-шина',
        'Telefunken Echomixer воссоздаёт модифицированный прибор 1960 года: три германиевых канала и пружинный реверб Hammond IV. Channel A — чистый вариант преампа, B — оригинальная модель, C — более фуззовый характер; каналы можно включать отдельно или соединять в daisy chain для органического германиевого перегруза. Реверб имеет собственный Mix, германиевую окраску, Pre-delay, mono/width, выбор одного из трёх пружинных танков и регулировку длины пружины. Global Tone EQ и общий Mix завершают тракт. Для чистого wet-реверба каналы отключаются, а Reverb Mix ставится в максимум.',
        'Arturia Rev SPRING-636, Soundtoys Decapitator, Universal Audio Galaxy Tape Echo, Waves Abbey Road Saturator',
        'Основной',
        'Держите вход в районе −18…−22 dBFS: оранжевый LED должен мигать, а не гореть постоянно. Для густого окраса соедините A→B→C, но уменьшайте Gain IN; для чистого реверба выключите все каналы и поднимите Reverb Mix.',
        'https://audiopunks.com/plugins/telefunken-echomixer/',
    ),
    card(
        'The Great British Spring', CATEGORY_REVERB, FAM_SPRING,
        'Двухканальный true-stereo пружинный реверб 80-х',
        'Вокал, гитары, барабаны, синты и характерные пространства',
        'The Great British Spring воссоздаёт редкий пружинный реверб Bandive с двумя наборами танков Accutronics, заключёнными в чёрную пластиковую трубу. Два канала дают true stereo, а длинные пружины — плотный хвост с характерными переотражениями. Audiopunks добавил Length для изменения времени пружины, Pre-delay до 200 мс, gain-compensated фильтры низких и высоких частот с bypass по двойному клику и автоматическую компенсацию усиления. Это не нейтральный hall: инструмент добавляет узнаваемый spring-характер и хорошо работает как параллельный send.',
        'Arturia Rev SPRING-636, Universal Audio Bermuda Triangle, Softube Spring Reverb, Valhalla VintageVerb',
        'Альтернатива / характер',
        'На вокале начните с Pre-delay 20–40 мс и Dry/Wet 15–25%; на гитаре можно поднять Mix до 30–40%. Фильтры включайте по двойному клику и не бойтесь срезать низ — пружина быстро замутняет микс.',
        'https://audiopunks.com/plugins/the-great-british-spring/',
    ),
]

AUDIOPUNKS_FAMILIES = [
    {
        'key': CATEGORY_REVERB + '||' + FAM_SPRING,
        'category': CATEGORY_REVERB, 'name': FAM_SPRING,
        'main': '',
        'unites': 'Пружинные ревербы с настоящей stereo-пружиной и характерным металлическим хвостом.',
        'choose': 'The Great British Spring — единственный spring в наборе; для plate берите Ecoplate, для алгоритмического пространства — другие семейства Reverb.',
        'use': 'Вокал, гитара, барабаны и синты, где нужен узнаваемый пружинный характер, а не нейтральная комната.',
        'position': 'На send/return или параллельно; Dry/Wet оставляйте низким, если пружина должна только добавлять характер.',
        'count': 1,
    },
]

# Source/task placements. Existing curated stages are reused, so the new cards
# appear in the same 22-stage builder as every other product.
AUDIOPUNKS_USES = {
    'Buenos': [
        ('Pads / Textures', 'Модуляция / ширина'),
        ('Lead Vocal', 'Delay / echo'),
        ('Electric Guitar', 'Delay / echo'),
        ('FX / Transitions / Sound Design', 'Creative FX'),
    ],
    'Ecoplate Reverb': [
        ('Lead Vocal', 'Reverb / пространство'),
        ('Acoustic Piano', 'Reverb / пространство'),
        ('Strings', 'Reverb / пространство'),
        ('Percussion', 'Reverb / пространство'),
    ],
    'Mongrel Rack': [
        ('Drum Bus', 'Сатурация / цвет'),
        ('Bass Guitar', 'Сатурация / цвет'),
        ('Lead Vocal', 'Delay / echo'),
        ('FX / Transitions / Sound Design', 'Creative FX'),
    ],
    'SansAmp Rack': [
        ('Bass Guitar', 'Amp / cabinet / pedal'),
        ('Electric Guitar', 'Amp / cabinet / pedal'),
        ('Drum Bus', 'Сатурация / цвет'),
        ('Room Microphones', 'Сатурация / цвет'),
    ],
    'Spectra 610 Complimiter': [
        ('Drum Bus', 'Компрессия / уровень'),
        ('Mix Bus / Stereo Bus', 'Компрессия / уровень'),
        ('Lead Vocal', 'Компрессия / уровень'),
        ('Bass Guitar', 'Компрессия / уровень'),
    ],
    'Tape Eater': [
        ('Electric Guitar', 'Delay / echo'),
        ('Lead Vocal', 'Delay / echo'),
        ('Pads / Textures', 'Модуляция / ширина'),
        ('Drum Loop', 'Сатурация / цвет'),
    ],
    'Telefunken Echomixer': [
        ('Lead Vocal', 'Reverb / пространство'),
        ('Drum Bus', 'Сатурация / цвет'),
        ('Electric Guitar', 'Amp / cabinet / pedal'),
        ('Mix Bus / Stereo Bus', 'Сатурация / цвет'),
    ],
    'The Great British Spring': [
        ('Lead Vocal', 'Reverb / пространство'),
        ('Electric Guitar', 'Reverb / пространство'),
        ('Acoustic Guitar', 'Reverb / пространство'),
        ('Percussion', 'Reverb / пространство'),
    ],
}
