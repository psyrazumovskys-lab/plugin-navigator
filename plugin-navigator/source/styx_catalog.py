"""Styx Audio: five cards missing from the earlier Styx layer.

The user's bundle screenshot lists ten Styx Audio products. BodyLift, Chakra,
Portable Mono Speaker Check, Room Service and SPEAKMIX were already in the
catalogue, so only the five missing products are added here. Facts and controls
come from the official Audioloom product pages linked in each card. Prices are
deliberately omitted.
"""

CAT_DELAY = 'Delay'
CAT_REVERB = 'Reverb'
CAT_METER = 'Metering и utility'
CAT_STRIP = 'Channel strips и macros'

FAM_ALGO = 'Algorithmic reverbs'
FAM_CHAR = 'Универсальные и character delays'
FAM_SPRING = 'Spring reverbs'
FAM_STRIP = 'Современные универсальные strips'
FAM_WORKFLOW = 'Workflow и session utilities'


def card(name, category, family, kind, where, description, analogues,
         priority, note, link):
    return {
        'id': __import__('re').sub(r'[^a-z0-9]+', '-', name.casefold()).strip('-'),
        'category': category, 'family': family, 'name': name,
        'developer': 'Styx Audio', 'kind': kind, 'where': where,
        'description': description, 'analoguesText': analogues,
        'priority': priority, 'note': note, 'link': link,
    }


STYX_PLUGINS = [
    card(
        'Hall of Fame', CAT_REVERB, FAM_ALGO,
        'Mix-ready стерео hall с готовой окраской и ducking',
        'Вокал, гитара, пиано, струнные, барабаны и инструментальные шины',
        'Hall of Fame — стерео hall-реверб, у которого основная работа уже сделана внутри. Разные EQ и сатурация для левого и правого каналов дают широкую, но прозрачную картину; низ фильтруется и остаётся узким, а расширение растёт с частотой, поэтому хвост не превращается в гул. Применён приём Abbey Road: точный EQ перед ревербом, чтобы он реагировал предсказуемо. Встроенный компрессор держит хвост, а sidechain-компрессор приглушает его, пока играет источник, — без внешней маршрутизации. Управление сведено к Space, Drive и SC Comp: это инструмент для микса, а не для соло.',
        'Waves H-Reverb, Soundtoys SuperPlate, FabFilter Pro-R, Ozone 12 suite',
        'Основной',
        'Версия 1.0.2 из комплекта. Начинайте со Space 15–30%, Drive 10–20% и SC Comp в среднем положении. В solo реверб может казаться скромным — оценивайте в полном миксе. Если хвост лезет вперёд, сначала уменьшайте Space, а не EQ.',
        'https://www.audioloom.com/styx-audio/hall-of-fame',
    ),
    card(
        'Satori Channel', CAT_STRIP, FAM_STRIP,
        'Полный канальный strip: фильтры, gate, сатурация, компрессия, EQ и финиш',
        'Вокал, барабаны, бас, гитары, синты, шины и мастер',
        'Satori Channel собирает в одном окне почти всю обработку дорожки: low/high cut, gate, девять аналоговых характеров сатурации, двухступенчатый компрессор с Transient Punch и Slam, консольный EQ с Air, De-Mud и De-Res, de-esser, стерео-инструменты, clipper, limiter и Level Match. У каждого модуля есть собственный Mix, поэтому параллельная обработка не требует копий дорожки. Сатурация предлагает характеры от чистого Ed до агрессивного Joey и диодного Terry. Stereoize создаёт ширину из моно с tape-drift и pitch-вариациями, а Haas Panner двигает источник психоакустически. 500+ пресетов собраны вручную под конкретные инструменты.',
        'Scheps Omni Channel, SSL E-Channel, bx_console SSL 4000 E, CLA MixDown',
        'Основной',
        'Версия 1.0.2 из комплекта. Начинайте с одного-двух модулей: фильтр, компрессор и EQ. Не включайте все секции сразу. Level Match используйте для честного сравнения, а Mix компрессора в центре уже даёт параллельную обработку. Перед limiter оставьте запас.',
        'https://www.audioloom.com/styx-audio/satori-channel',
    ),
    card(
        'Slap Happy', CAT_DELAY, FAM_CHAR,
        'Mix-ready slapback delay с ambience и ducking',
        'Вокал, электрогитара, акустика, саксофон, синты и инструменты',
        'Slap Happy — короткий slapback delay от 60 до 120 мс, у которого сатурация, EQ и контроль резонансов уже встроены в звук. Повтор не спорит с источником: sidechain-компрессор приглушает его, пока играет dry, и открывает в паузах. AMBIENCE добавляет короткие отражения и глубину, а WIDTH ведёт от широкого стереоэффекта до классического моно slap. Это не чистый цифровой delay, а готовый характер старых записей: плотный, немного грязный и сразу сидящий в миксе.',
        'Soundtoys EchoBoy, Waves H-Delay, FabFilter Timeless 3, Soundtoys PrimalTap',
        'Быстрый workflow',
        'Версия 1.0.2 из комплекта. Начните с Delay 80–110 мс, основного количества 15–25% и Width 50–100%. На гитаре можно поднять Ambience, на вокале — уменьшить, чтобы не съесть разборчивость. Для старой школы Width в ноль.',
        'https://www.audioloom.com/styx-audio/slap-happy',
    ),
    card(
        'Spring Time', CAT_REVERB, FAM_SPRING,
        'Характерный стерео spring reverb с tube-сатурацией',
        'Электрогитара, вокал, барабаны, синты, клавиши и характерные пространства',
        'Spring Time построен на двух взаимодополняющих пружинах, поэтому работает и в моно, и в широком стерео. Одна ручка Width ведёт от собранной моно-пружины до большого пространства. Ламповый преамп добавляет характерную сатурацию, короткий фиксированный pre-delay сохраняет атаку источника. Встроенный компрессор реагирует на dry-сигнал, создавая sidechain-движение без дополнительной маршрутизации. Темпо-синхронизированный autopan добавляет движение только wet-сигналу. Низ и верх пружины уже очищены от гула, мутности и чрезмерного «плеска», поэтому reverb быстрее садится в микс.',
        'The Great British Spring, Soundtoys Little Plate, Waves H-Reverb, FabFilter Pro-R',
        'Альтернатива / характер',
        'Версия 1.0.2 из комплекта. Для гитары начните с Width 40–70%, SC Comp 20–40% и малого/среднего количества пружины. На вокале уменьшите Width и SC Comp, иначе эффект начнёт отвлекать. Pan Rate синхронизируйте с темпом, но не включайте autopan на важном центре.',
        'https://www.audioloom.com/styx-audio/spring-time',
    ),
    card(
        'Zen Stage', CAT_METER, FAM_WORKFLOW,
        'Гейн-стейджинг одной кнопкой с safety limiter',
        'Все дорожки и шины перед обработкой, особенно бас, вокал и барабаны',
        'Zen Stage слушает громкий репрезентативный участок дорожки четыре секунды и выставляет фиксированный входной уровень для последующей обработки. Режим SUSTAINED ведёт к −18 dBFS RMS (0 VU) для вокала, баса, гитар, клавиш и групп; PERCUSSIVE — к −25 dBFS RMS для барабанов, перкуссии и лупов, оставляя запас под транзиенты. Это не auto-volume: тихие места остаются тихими, громкие — громкими. Safety limiter ловит пики выше −0.3 dBFS, а красные LED показывают срабатывание. Настройка сохраняется с сессией. Плагин почти не грузит процессор и ставится в начало цепи.',
        'Waves Vocal Rider, Waves Bass Rider, Waves MV2, Ozone 12 suite',
        'Быстрый workflow',
        'Версия 1.0.4 из комплекта. Поставьте Zen Stage первым в цепи, выберите режим и нажмите GAIN STAGE во время громкого участка без длинных пауз. Для барабанов — PERCUSSIVE, для остального — SUSTAINED. После гейн-стейджинга не крутите Input плагинов наугад: от него зависит калибровка аналоговых моделей.',
        'https://www.audioloom.com/styx-audio/zen-stage',
    ),
]

STYX_FAMILIES = []

STYX_USES = {
    'Hall of Fame': [
        ('Lead Vocal', 'Reverb / пространство'),
        ('Acoustic Guitar', 'Reverb / пространство'),
        ('Acoustic Piano', 'Reverb / пространство'),
        ('Backing Vocals', 'Reverb / пространство'),
    ],
    'Satori Channel': [
        ('Lead Vocal', 'Channel strip / macro'),
        ('Drum Bus', 'Channel strip / macro'),
        ('Bass Guitar', 'Channel strip / macro'),
        ('Mix Bus / Stereo Bus', 'Компрессия / уровень'),
    ],
    'Slap Happy': [
        ('Lead Vocal', 'Delay / echo'),
        ('Electric Guitar', 'Delay / echo'),
        ('Electric Piano / Keys / Organ', 'Delay / echo'),
        ('Synth Lead / Pluck / Arp', 'Delay / echo'),
    ],
    'Spring Time': [
        ('Electric Guitar', 'Reverb / пространство'),
        ('Lead Vocal', 'Reverb / пространство'),
        ('Backing Vocals', 'Reverb / пространство'),
        ('Electric Piano / Keys / Organ', 'Reverb / пространство'),
    ],
    'Zen Stage': [
        ('Lead Vocal', 'Компрессия / уровень'),
        ('Drum Loop', 'Компрессия / уровень'),
        ('Bass Guitar', 'Компрессия / уровень'),
        ('Mix Bus / Stereo Bus', 'Контроль / анализ'),
    ],
}
