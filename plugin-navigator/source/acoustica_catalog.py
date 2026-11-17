"""Acon Digital Acoustica 8 Ultimate: complete plug-in catalogue layer.

Every entry corresponds to a plug-in that Acon Digital lists in the Acoustica 8
user guide as included with Acoustica 8 Ultimate (plus the ARA2 and Pro Tools
Link integration plug-ins). Product links point to Acon Digital's official
Acoustica 8 help pages. Control names in product_control_maps.py follow those
pages. This module is merged into the workbook-backed catalogue before family
profiles and guides are generated, so these cards receive exactly the same
pipeline and depth as every other card.
"""

CATEGORY_CLEANUP = 'Cleanup и restoration'
CATEGORY_EQ = 'EQ и tone shaping'
CATEGORY_DYN = 'Dynamics'
CATEGORY_REVERB = 'Reverb'
CATEGORY_MOD = 'Modulation и stereo'
CATEGORY_CREATIVE = 'Creative FX и sound design'
CATEGORY_METER = 'Metering и utility'

FAM_NOISE = 'Noise, breath и de-reverb'
FAM_DEESS = 'De-essers'
FAM_DEHARSH = 'De-harsh и spectral repair'
FAM_CLEAN_EQ = 'Чистый parametric и dynamic EQ'
FAM_FILTERS = 'Фильтры и resonators'
FAM_AIR = 'Air, presence и high-frequency tone'
FAM_COMP = 'Чистые и универсальные компрессоры'
FAM_MULTI = 'Multiband и spectral dynamics'
FAM_BRICKWALL = 'Brickwall limiters'
FAM_WORKFLOW = 'Workflow и session utilities'
FAM_ALGO = 'Algorithmic reverbs'
FAM_CONV = 'Convolution, rooms и monitoring spaces'
FAM_CHORUS = 'Chorus, flanger и phaser'
FAM_STEMS = 'Stem separation и drum production'


def card(name, category, family, kind, where, description, analogues, priority, note, link):
    return {
        'id': __import__('re').sub(r'[^a-z0-9]+', '-', name.casefold()).strip('-'),
        'category': category, 'family': family, 'name': name,
        'developer': 'Acon Digital', 'kind': kind, 'where': where,
        'description': description, 'analoguesText': analogues,
        'priority': priority, 'note': note, 'link': link,
    }


ACOUSTICA_PLUGINS = [
    card(
        'DeNoise 3', CATEGORY_CLEANUP, FAM_NOISE,
        'AI-шумодав: broadband noise, hiss, wind, buzz',
        'Диалог, вокал, подкаст, шумная локация, архивные и кассетные записи',
        'DeNoise 3 убирает постоянный широкополосный шум: шипение, ветер, гул вентиляции, шум камеры и бытовой фон. В Automatic mode используется обученная модель, которой не нужен снятый профиль шума; Manual mode оставляет профиль, soft knee и reaction time для сложных случаев. M/S mode сохраняет stereo image, Solo Noise позволяет слышать только удаляемое. Входит в Acoustica 8 Ultimate.',
        'iZotope RX Spectral De-noise, Waves Clarity Vx, Waves NS1, Waves W43',
        'Основной',
        'Начните с Automatic; Manual включайте, когда шум нестационарный или модель захватывает полезный сигнал. Повышайте Noise Floor, если слышны watery artifacts.',
        'https://acondigital.com/help/acoustica8/denoise3/',
    ),
    card(
        'DeHum 3', CATEGORY_CLEANUP, FAM_NOISE,
        'AI-удаление гула и buzz с гармониками',
        'Диалог с локации, электрогитара и бас, комнатные микрофоны, архивные записи',
        'DeHum 3 удаляет гул электросети, buzz от плохого заземления, неоновых ламп и моторов. Automatic mode находит и подавляет гул без указания частоты; Precision mode реконструирует основной тон и гармоники, следуя дрейфу частоты; Notch mode работает без задержки и с меньшей нагрузкой CPU, но чаще даёт artifacts. Frequency, Harmonics, Odd harmonics и Adaptivity доступны в точных режимах. Входит в Acoustica 8 Ultimate.',
        'iZotope RX Spectral De-noise, Waves W43, Waves NS1, DeBreath Mono',
        'Альтернатива / характер',
        'Для европейской сети начните с 50 Hz, для американской — с 60 Hz. В Precision держите Adaptivity минимальной, пока гул не перестанет уплывать; Odd harmonics включайте только для характерного buzz.',
        'https://acondigital.com/help/acoustica8/dehum3/',
    ),
    card(
        'DeClick 3', CATEGORY_CLEANUP, FAM_NOISE,
        'Восстановление щелчков, треска, плаозивов и thump',
        'Винил и 78 RPM, архивные перезаписи, цифровые drop-outs, вокал с P/B-хлопками',
        'DeClick 3 объединяет три алгоритма: de-clicker восстанавливает крупные щелчки и pops по окружающему чистому сигналу, de-crackler убирает частый мелкий треск, dethump подавляет низкочастотные хлопки и плаозивы. Отдельные sensitivity для click, crackle и thump, Click expand, Click time skew и Thump cut-off позволяют точно ограничить обработку. Reduction meter показывает, сколько событий удалено за последние десять секунд. Входит в Acoustica 8 Ultimate.',
        'iZotope RX Spectral De-noise, Waves Clarity Vx, Waves NS1, DeBreath Mono',
        'Альтернатива / характер',
        'На виниле сначала настройте crackle, затем click; Thump не включайте без низкочастотных хлопков. Click expand держите минимальным, который ещё накрывает щелчок.',
        'https://acondigital.com/help/acoustica8/declick3/',
    ),
    card(
        'DeClip 3', CATEGORY_CLEANUP, FAM_NOISE,
        'Реконструкция клиппированных пиков',
        'Перегруженные записи, слишком горячий input, архивные и живые дубли, Speech',
        'DeClip 3 восстанавливает форму сигнала, обрезанную аналоговым или цифровым клиппингом, оценивая потерянные пики по неповреждённым участкам волны. Положительный и отрицательный thresholds задаются в dBFS и могут быть связаны для симметричного клиппинга; Detect автоматически находит уровень клиппинга и выставляет Output gain с запасом 12 dB. Input gain, Quality и гистограмма уровня помогают контролировать восстановление. Входит в Acoustica 8 Ultimate.',
        'iZotope RX Spectral De-noise, Ozone 12 Unlimiter, Ozone 12 Vintage Limiter, LIMITER',
        'Уникальный / специальный',
        'Сначала уменьшите Input gain, чтобы вернуть headroom, затем запустите Detect. Не выкручивайте Quality без необходимости: выше качество — больше CPU.',
        'https://acondigital.com/help/acoustica8/declip3/',
    ),
    card(
        'DeVerberate 3', CATEGORY_CLEANUP, FAM_NOISE,
        'AI de-reverb для диалога и ручное разделение dry/reverb',
        'Диалог с локации, ADR и интервью, вокал, инструменты с избыточной комнатой',
        'DeVerberate 3 разделяет прямой сигнал и реверберацию, чтобы независимо управлять их уровнями. В Voice mode глубокое обучение автоматически убирает комнату из речи; в Other mode настраиваются Reverb time и Input reverb level, а Dry level и Reverb level позволяют собрать нужный баланс. Early Reflections Filter оценивает и подавляет ранние отражения, Spectral smoothing маскирует остаточные artifacts, Difference Monitoring слушает удаляемое. Входит только в Ultimate.',
        'iZotope RX Spectral De-noise, Waves Clarity Vx DeReverb, Waves W43, DeBreath Mono',
        'Уникальный / специальный',
        'Для речи начинайте с Voice и Sensitivity 0. Для музыки используйте Other, сначала выставьте Reverb level в минимум и настройте reverb profile по хвосту, затем верните dry.',
        'https://acondigital.com/help/acoustica8/deverberate3/',
    ),
    card(
        'DeFilter', CATEGORY_EQ, FAM_CLEAN_EQ,
        'Автоматическая коррекция тона, резонансов и comb filtering',
        'Диалог из необработанной комнаты, архив и поле, мультимикрофонные сетапы, проблемный EQ',
        'DeFilter анализирует долговременный спектр и строит корректирующий фильтр, который выравнивает тональный баланс, убирает резонансы и comb filtering. Target EQ profile может быть Automatic, Music, Music (dark), Music (less harsh), Speech или Custom по загруженному референсу; Emphasis curve ограничивает коррекцию проблемными областями. Filter length, Signal level threshold, Master Gain и два анализатора дают контроль без ручной хирургии. Входит только в Ultimate.',
        'iZotope RX Spectral De-noise, FabFilter Pro-Q 3, Ozone 12 Match EQ, bx_refinement / V3',
        'Уникальный / специальный',
        'Учите 15–30 секунд «занятого» материала с атаками, а не тишину. После обучения обязательно выключите Learn; Emphasis curve безопаснее полной коррекции всего спектра.',
        'https://acondigital.com/help/acoustica8/defilter/',
    ),
    card(
        'DeEss:Dialogue', CATEGORY_CLEANUP, FAM_DEESS,
        'Частотно-избирательный de-esser для речи',
        'Диалог, подкаст, ведущий вокал, вокальная шина',
        'DeEss:Dialogue снижает резкие «с» и «ш» частотно-избирательной компрессией, не затемняя весь верх. Порог и Reduction задаются прямо по спектроанализатору, Tame выравнивает остаточные резонансы, Channel Linking сохраняет устойчивый стереообраз. Audition слушает результат de-essing. Это диалоговый инструмент, а не универсальный de-esser для тарелок. Входит в Acoustica 8 Ultimate.',
        'FabFilter Pro-DS, SPL De-Esser, Waves DeEsser, Waves RDeEsser, Waves Sibilance',
        'Альтернатива / характер',
        'Настройте диапазон по самым резким S, Reduction 2–4 dB. Channel Linking ниже 100% может сдвинуть центр; на диалоге обычно оставляйте 100%.',
        'https://acondigital.com/help/acoustica8/deessdialogue/',
    ),
    card(
        'DePlosive:Dialogue', CATEGORY_CLEANUP, FAM_NOISE,
        'AI-подавление плаозивов и низкочастотных хлопков',
        'Диалог без pop-filter, подкаст, интервью, ведущий вокал',
        'DePlosive:Dialogue обучен на тысячах голосовых записей и автоматически ослабляет плаозивы, pops и низкочастотный шум от близкого микрофона. Sensitivity curve с low shelf, bell и high shelf ограничивает обработку нужными полосами, Noise Floor задаёт максимальное ослабление, Solo Noise слушает удалённое. Default setting уже работает, а кривая нужна, чтобы не трогать полезный низ голоса. Входит в Acoustica 8 Ultimate.',
        'FabFilter Pro-DS, Waves DeEsser, Waves Clarity Vx, iZotope RX Spectral De-noise',
        'Альтернатива / характер',
        'Сначала проверьте default; если голос стал тонким, поднимите Noise Floor. Low shelf двигайте только в область хлопка, а не всего мужского голоса.',
        'https://acondigital.com/help/acoustica8/deplosivedialogue/',
    ),
    card(
        'DeWind:Dialogue', CATEGORY_CLEANUP, FAM_NOISE,
        'AI-удаление ветра из речевых записей',
        'Диалог на улице, локация, репортаж, подкаст вне студии',
        'DeWind:Dialogue распознаёт ветер в речи и подавляет его, не требуя профиля шума. Sensitivity curve позволяет ослабить обработку в области голоса, Noise Floor ограничивает максимальное attenuation, Solo Noise показывает удаляемый сигнал. Алгоритм рассчитан именно на речь, поэтому для музыкальных записей лучше проверить результат на согласных и дыхании. Входит в Acoustica 8 Ultimate.',
        'Waves Clarity Vx, iZotope RX Spectral De-noise, Waves NS1, DeBreath Mono',
        'Альтернатива / характер',
        'Если после обработки слышны «подводные» согласные, поднимите Noise Floor. Не включайте максимальную чувствительность на тихих фразах.',
        'https://acondigital.com/help/acoustica8/dewinddialogue/',
    ),
    card(
        'DeRustle:Dialogue', CATEGORY_CLEANUP, FAM_NOISE,
        'AI-удаление rustle и трения lavalier-микрофона',
        'Петличка, интервью, документальное кино, подкаст с lav',
        'DeRustle:Dialogue обучен отличать шорох одежды, трение петлички и микрофонные bump-шумы от речи. Основная настройка автоматическая; Sensitivity curve уточняет частотные границы, Noise Floor оставляет немного естественного шума, Solo Noise помогает услышать, что удаляется. Инструмент не заменяет чистку щелчков и ветра — это отдельные диалоговые модули. Входит в Acoustica 8 Ultimate.',
        'Waves Clarity Vx, iZotope RX Spectral De-noise, Waves NS1, DeBreath Mono',
        'Альтернатива / характер',
        'Оставляйте немного rustle, иначе речь звучит стерильно. Если шорох плавает по частоте, добавьте bell в sensitivity curve.',
        'https://acondigital.com/help/acoustica8/derustledialogue/',
    ),
    card(
        'DeBuzz:Dialogue', CATEGORY_CLEANUP, FAM_NOISE,
        'AI-удаление buzz и гула из диалога',
        'Диалог рядом с лампами и техникой, локация, интервью, электрогитара и бас',
        'DeBuzz:Dialogue подавляет характерный buzz от неоновых ламп, AC-гул и похожие тональные помехи в речи. После обучения на тысячах голосов алгоритм работает автоматически, а sensitivity curve и Noise Floor ограничивают обработку диапазоном помехи. Для чистого электрического гула без речи используйте DeHum 3; DeBuzz заточен под диалог. Входит в Acoustica 8 Ultimate.',
        'iZotope RX Spectral De-noise, Waves W43, Waves NS1, DeBreath Mono',
        'Альтернатива / характер',
        'Сначала попробуйте default на нескольких фразах. Если buzz уходит, но голос становится hollow, поднимите Noise Floor и сузьте кривую.',
        'https://acondigital.com/help/acoustica8/debuzzdialogue/',
    ),
    card(
        'DeClick:Dialogue', CATEGORY_CLEANUP, FAM_NOISE,
        'Удаление щелчков рта и lip smacks',
        'Диалог, подкаст, вокал, озвучивание, интервью',
        'DeClick:Dialogue предназначен для щелчков рта и lip smacks, а не для винилового треска. Sensitivity задаёт порог детекции, Click expand расширяет зону интерполяции, Frequency Range с low/high cut ограничивает обработку, Detection Frequency отсекает полезные транзиенты с низким спектральным центром. Solo Noise слушает удаляемое. Входит в Acoustica 8 Ultimate.',
        'iZotope RX Spectral De-noise, Waves Clarity Vx, Waves DeEsser, DeBreath Mono',
        'Альтернатива / характер',
        'Detection Frequency держите выше области «п» и «т», иначе инструмент начнёт есть согласные. Click expand — минимальный, который накрывает щелчок.',
        'https://acondigital.com/help/acoustica8/declickdialogue/',
    ),
    card(
        'DeBird', CATEGORY_CLEANUP, FAM_NOISE,
        'AI-удаление птичьего пения',
        'Уличный диалог, локация, документальные записи, атмосферы и сэмплы',
        'DeBird обучен отделять птичье пение от остального материала и подавлять его автоматически. Sensitivity curve позволяет не трогать область голоса или музыки, Noise Floor задаёт максимальное ослабление, Solo Noise показывает удаляемое. Это узкий реставрационный инструмент для локаций, где птицы мешают речи; на музыкальных записях его лучше не использовать без прослушивания. Входит в Acoustica 8 Ultimate.',
        'iZotope RX Spectral De-noise, Waves Clarity Vx, Waves NS1, DeBreath Mono',
        'Уникальный / специальный',
        'Не пытайтесь убрать всё пение сразу: оставьте дальний фон и уберите только близкие всплески. Noise Floor — главный предохранитель от artifacts.',
        'https://acondigital.com/help/acoustica8/debird/',
    ),
    card(
        'Extract:Dialogue 2', CATEGORY_CLEANUP, FAM_NOISE,
        'AI-разделение диалога, шума и реверберации',
        'Диалог в сложных условиях, интервью, локация, подкаст, ADR',
        'Extract:Dialogue 2 разделяет речь на три компонента — Voice, Noise и Reverb — и даёт отдельные слайдеры и sensitivity для каждого. Можно убрать часть шума и комнаты, оставить естественную основу и отдельно поднять голос; Solo и Mute позволяют слушать каждый компонент. Sensitivity curve и EQ работают раздельно для Voice, Reverb и Noise, а Solo Noise показывает удалённое. Входит в Acoustica 8 Ultimate.',
        'Waves Clarity Vx, iZotope RX Spectral De-noise, Waves Clarity Vx DeReverb, DeBreath Mono',
        'Основной',
        'Сначала выставьте Voice, затем уберите Reverb и Noise до комфортного уровня. Если появляются artifacts, верните немного noise/reverb, а не увеличивайте сенситивность.',
        'https://acondigital.com/help/acoustica8/extractdialogue2/',
    ),
    card(
        'Remix', CATEGORY_CREATIVE, FAM_STEMS,
        'AI-разделение микса на пять стемов',
        'Готовый микс, референс, сэмплы и лупы, инструментальный стем',
        'Remix разделяет готовый микс на Vocals, Piano, Bass, Drums и Other и показывает знакомый микшер с фейдерами, Solo, Mute и Sensitivity для каждого стема. Уровни можно вводить в dB, sensitivity начинается с 0%, где нейросеть работает как обучена. Это не мастеринг-инструмент, а способ получить отдельные слои для ремикса, анализа или обработки. Входит в Acoustica 8 Ultimate.',
        'iZotope RX Spectral De-noise, iZotope Neutron 5 Visual Mixer, Ozone 12 Imager, Waves StudioRack',
        'Уникальный / специальный',
        'Для ремикса начинайте с 0% sensitivity. Поднимайте её только на том стеме, где не хватает естественности, и проверяйте sum на фазовые потери.',
        'https://acondigital.com/help/acoustica8/remix/',
    ),
    card(
        'Remix:Drums', CATEGORY_CREATIVE, FAM_STEMS,
        'AI-разделение барабанов на шесть стемов',
        'Барабанная шина, drum loop, живые барабаны, сэмплы',
        'Remix:Drums разделяет барабанную запись на Kick, Snare, Hi-Hat, Cymbals, Toms и Other. Для каждого стема есть Gain, Pan, Solo, Mute и Sensitivity; в AAX и VST3 доступны отдельные multi-channel outputs для независимой обработки. Sensitivity влияет на сам стем, а Gain, Solo и Mute — только на внутренний микс. Входит в Acoustica 8 Ultimate.',
        'iZotope RX Spectral De-noise, iZotope Neutron 5 Visual Mixer, Waves StudioRack, Ozone 12 Imager',
        'Уникальный / специальный',
        'Для параллельной обработки используйте multi-output, а не только внутренние фейдеры. Sensitivity меняйте по одному стему и проверяйте, не исчезли ghost notes.',
        'https://acondigital.com/help/acoustica8/remixdrums/',
    ),
    card(
        'DeBleed:Drums', CATEGORY_CLEANUP, FAM_NOISE,
        'AI-удаление mic bleed между барабанами',
        'Бочка, малый, томы и оверхэды в живом сетапе',
        'DeBleed:Drums уменьшает проникновение соседних барабанов и тарелок в микрофон выбранного инструмента. Сначала выбирается Drum Type (Kick, Snare, Hi-Hat, Cymbals, Toms), затем Trigger Threshold, Floor и Sensitivity. Lower threshold уменьшает de-bleeding, higher — сильнее чистит, но рискует убрать полезные удары. Серые пики показывают найденные удары, красные — удаляемый spill. Входит в Acoustica 8 Ultimate.',
        'FabFilter Pro-G, Waves C1 Gate/Expander, iZotope RX Spectral De-noise, Waves Clarity Vx',
        'Уникальный / специальный',
        'Начинайте с Sensitivity 0% и Floor −60 dB. Если пропали слабые удары, снизьте Trigger Threshold или приблизьте Floor к 0 dB.',
        'https://acondigital.com/help/acoustica8/debleeddrums/',
    ),
    card(
        'Equalize 2', CATEGORY_EQ, FAM_CLEAN_EQ,
        '12-полосный EQ с переменным slope и mixed phase',
        'Треки, шины, premaster и mastering, проблемные резонансы',
        'Equalize 2 даёт до 12 полос с типами low cut, low shelf, bell, notch, high shelf и high cut. Для каждой полосы независимо доступны Frequency, Band gain, Bandwidth, Resonance, Slope от 3 до 120 dB/oct и Channel Mode (L, R, M, S, both). Phase mode переключается между minimum, linear и mixed; mixed позволяет задать latency 5–120 мс и убрать pre-ringing. Gain-to-bandwidth link, auto gain и анализатор ускоряют работу. Входит в Acoustica 8 Ultimate.',
        'FabFilter Pro-Q 3, FabFilter Pro-Q 4, Ozone 12 Equalizer, bx_digital V3',
        'Основной',
        'Для трекинга начинайте с minimum phase. Linear/mixed включайте на мастере или сложном материале; mixed 5–20 мс обычно маскирует pre-ringing. Не ставьте Slope круче необходимого.',
        'https://acondigital.com/help/acoustica8/equalize2/',
    ),
    card(
        'Dynamics', CATEGORY_DYN, FAM_COMP,
        'Универсальный компрессор с auto-release и look-ahead',
        'Вокал, бас, барабаны, шины, premaster и mastering',
        'Dynamics — универсальный компрессор с Threshold, Ratio, Range, Soft Knee, Attack, Release, Hold и Make-up. Auto-release сокращает восстановление на резких транзиентах, Auto make-up выравнивает уровень, Latency 0–30 мс позволяет заглянуть вперёд и уменьшить distortion низа. Channel Linking сохраняет stereo image, Mix даёт параллельную компрессию. Ratio ниже 1:1 превращает прибор в expander/gate. Входит в Acoustica 8 Ultimate.',
        'FabFilter Pro-C 2, Waves SSL G-Master Buss Compressor, Ozone 12 Dynamics, Purple Audio MC77',
        'Основной',
        'Для мастера держите Channel Linking 70–100% и GR минимальным; Attack 10–40 мс, Release длиннее, чем кажется. Auto-release удобен, но проверяйте groove вручную.',
        'https://acondigital.com/help/acoustica8/dynamics/',
    ),
    card(
        'Multiband Dynamics', CATEGORY_DYN, FAM_MULTI,
        'Четырёхполосная динамика с linear/mixed phase',
        'Шины микса, premaster, барабаны, бас, проблемные полосы',
        'Multiband Dynamics содержит четыре независимых компрессора для Low, Low Mid, High Mid и High Band. Три кроссовера настраиваются по частоте и slope; Phase mode выбирает linear или mixed, а Latency 3–20 мс управляет компромиссом между фазой и pre-ringing. Для каждой полосы есть Input, Threshold, Ratio, Soft Knee, Attack, Release, Auto-Release, Output, Solo и On/Off; глобальные Input/Output и Channel Linking завершают картину. Входит в Acoustica 8 Ultimate.',
        'FabFilter Pro-MB, Ozone 12 Dynamics, Waves F6 Dynamic EQ, bx_digital V3',
        'Альтернатива / характер',
        'Начните со средних slope и mixed phase 5 мс. Солируйте полосу, чтобы услышать, не двигаете ли вы всю спектральную картину из-за одного резонанса.',
        'https://acondigital.com/help/acoustica8/multibanddynamics/',
    ),
    card(
        'Limit', CATEGORY_DYN, FAM_BRICKWALL,
        'Двухступенчатый brickwall limiter',
        'Premaster, mastering, шина микса, барабанная шина, подкаст',
        'Limit состоит из Pre-Compressor и Peak Suppression: первый удерживает число пиков в разумных пределах, второй гарантирует, что nothing passes above 0 dBFS. Input до +32 dB управляет громкостью, Output компенсирует уровень. Attack, Release, Auto-Release, Pre-Compressor и Peak Suppression Channel Linking, Look ahead 0–30 мс и Oversampling off/2x/4x дают контроль над прозрачностью и distortion. Входит в Acoustica 8 Ultimate.',
        'FabFilter Pro-L 2, Ozone 12 Maximizer, Stealth Limiter, bx_limiter True Peak',
        'Основной',
        'Для мастеринга начните с Attack 40 мс, Release 150 мс и GR в минимуме. 4x oversampling помогает на агрессивных пиках, но не заменяет запас до лимитера.',
        'https://acondigital.com/help/acoustica8/limit/',
    ),
    card(
        'Dither', CATEGORY_METER, FAM_WORKFLOW,
        'Dither и noise shaping при смене bit depth',
        'Экспорт и финальный рендер, premaster, архивные копии',
        'Dither добавляет низкоуровневый случайный шум при уменьшении bit depth, чтобы убрать корреляцию ошибок квантования. Target resolution задаёт целевую разрядность, Dither level — амплитуду в процентах от 1 LSB, Enable noise shaping перемещает шум в менее слышимые области. Filter length и Max. noise shaping управляют точностью и концентрацией шума вверху спектра. Входит в Acoustica 8 Ultimate.',
        'Lin Dither, Ozone 12 Maximizer, Ozone 12 Vintage Limiter, ADPTR StreamLiner',
        'Быстрый workflow',
        'Dither ставьте последним в цепочке и только при уменьшении разрядности. Dither level 100% нужен для полной декорреляции; слишком высокий Max. noise shaping может перегрузить ЦАП.',
        'https://acondigital.com/help/acoustica8/dither/',
    ),
    card(
        'Verberate 2', CATEGORY_REVERB, FAM_ALGO,
        'Алгоритмический реверб с Vivid Hall и раздельными ER',
        'Вокал, барабаны, фортепиано, струнные, атмосферы и переходы',
        'Verberate 2 моделирует реальные пространства алгоритмически, без импульсов. Vivid Hall даёт плотный time-variant хвост без металлического звона, Legacy Hall сохраняет характер первой версии. Early reflections и tail обрабатываются раздельно, 15 ER-паттернов, Reverb time, Room size, Pre-delay, Stereo spread, Dispersion, Swirl, Bloom, Decay editor и Output EQ дают полный контроль. Входит в Acoustica 8 Ultimate.',
        'FabFilter Pro-R, Overloud Breverb 2, Waves H-Reverb, ValhallaVintageVerb',
        'Основной',
        'Ставьте на send 100% wet и добавляйте ER boost для близости. Room size должен соответствовать ER-паттерну; для музыки часто лучше Wide ER и Spread выше 100%.',
        'https://acondigital.com/help/acoustica8/verberate2/',
    ),
    card(
        'Verberate Immersive 2', CATEGORY_REVERB, FAM_ALGO,
        'Immersive-реверб до 7.1.6 и 9.1.6 с 3D-паннерами',
        'Dolby Atmos, surround, 7.1.6/9.1.6, кинопост, музыка в immersive',
        'Verberate Immersive 2 — surround/3D-версия Verberate 2 с теми же Vivid Hall и Legacy Hall, раздельными ER и tail, Decay editor и Input/Output EQ. Отдельные 3D-паннеры для dry, ER и reverb позволяют размещать сигналы по ширине и высоте, а центральный квадрат двигает всю картину. Поддерживает multi-channel до 7.1.6/9.1.6, EUCON и sample rates до 192 kHz. Входит только в Ultimate.',
        'FabFilter Pro-R, Overloud Breverb 2, Waves H-Reverb, ValhallaVintageVerb',
        'Уникальный / специальный',
        'Сначала расставьте dry и ER, затем tail. Не расширяйте низ: проверяйте mono/Atmos fold-down, иначе центр развалится.',
        'https://acondigital.com/help/acoustica8/verberate2-immersive/',
    ),
    card(
        'Convolve', CATEGORY_REVERB, FAM_CONV,
        'Конволюционный реверб с true-stereo IR',
        'Комнаты, залы, атмосферы, пост, сэмплы и импульсы',
        'Convolve применяет записанные импульсные отклики реальных пространств. Dry и Reverb level, Pre-delay 0–1000 мс и Topology определяют routing: Mono input, Parallel channels или Matrix processing. Matrix — единственный true-stereo режим, где панорама источника сохраняется в ревербе; для него нужны два IR-файла. Характер пространства полностью зависит от импульса, а не от ручек decay/room size. Входит в Acoustica 8 Ultimate.',
        'Waves IR-1, Waves TrueVerb, Altiverb, Reverberate',
        'Альтернатива / характер',
        'Для реалистичной панорамы используйте Matrix и два IR. Проверяйте уровень импульса: тихий IR легко обманывает громкостью, а длинный — маскирует dry.',
        'https://acondigital.com/help/acoustica8/convolve/',
    ),
    card(
        'Multiply 2', CATEGORY_MOD, FAM_CHORUS,
        'Хорус до шести голосов с phase-randomizing фильтром',
        'Вокал, бэк-вокал, гитары, пэды, widening и sound design',
        'Multiply 2 — хорус, в котором каждый синтезированный голос проходит через phase-randomizing фильтр, поэтому эффект меньше страдает от comb filtering. До шести дополнительных голосов, независимая frequency и amplitude modulation (rate/depth), Voice count, Stereo spread и Pre-delay. Встроенный EQ с low cut, low shelf, bell, high shelf и high cut формирует только эффект-сигнал. Входит в Acoustica 8 Ultimate.',
        'Soundtoys MicroShift, Waves Doubler, Waves PS22 Stereo Maker, Soundtoys PhaseMistress',
        'Альтернатива / характер',
        'Для натурального doubling начните с 2–3 голосов, малой modulation depth и Pre-delay 10–30 мс. На вокале держите dry в центре, эффект — на send.',
        'https://acondigital.com/help/acoustica8/multiply2/',
    ),
    card(
        'Vitalize', CATEGORY_EQ, FAM_AIR,
        'Гармонический enhancer presence и sparkle',
        'Вокал, акустическая гитара, фортепиано, шина микса',
        'Vitalize добавляет presence и sparkle не подъёмом EQ, а синтезом гармоник, поэтому не усиливает одновременно шум и сибилянты. Dry level и Vitalize level смешивают обработанный сигнал с исходным; для естественного результата Vitalize держат ниже Dry, например −6 dB при Dry 0 dB. Output EQ с low cut, low shelf, high shelf и high cut формирует добавку. Входит в Acoustica 8 Ultimate.',
        'SPL Vitalizer, SPL Vitalizer MK2-T, Waves OneKnob Brighter, Maag EQ4',
        'Альтернатива / характер',
        'Vitalize level всегда ниже Dry. Если появляется harshness, срежьте high shelf, а не поднимайте Dry: это тот же loudness bias.',
        'https://acondigital.com/help/acoustica8/vitalize/',
    ),
    card(
        'Phono Filter', CATEGORY_EQ, FAM_FILTERS,
        'RIAA и PCM emphasis/de-emphasis',
        'Оцифровка винила, архивные перезаписи, подготовка LP-мастера, DAT и ранние CD',
        'Phono Filter воспроизводит аналоговую кривую phono-преампа: de-emphasis для записи с винила без корректора и emphasis для подготовки LP-мастера. Также доступны PCM emphasis/de-emphasis, как на DAT и ранних CD. Time constants T1, T2 и T3 позволяют настроить нестандартные vintage-кривые, Output level компенсирует изменение громкости. Фильтр минимально-фазовый, чтобы точнее повторять аналог. Входит в Acoustica 8 Ultimate.',
        'iZotope RX Spectral De-noise, FabFilter Pro-Q 3, Ozone 12 Equalizer, Waves Q10 / Q2 / Q1',
        'Уникальный / специальный',
        'Для RIAA используйте стандартные константы, для старых лейблов проверьте T1/T2/T3 по документации. Не путайте de-emphasis с обычным EQ: кривая не симметрична.',
        'https://acondigital.com/help/acoustica8/phonofilter/',
    ),
    card(
        'Acoustica ARA2', CATEGORY_METER, FAM_WORKFLOW,
        'ARA2-плагин: полный clip editor внутри DAW',
        'Reaper, Cubase/Nuendo, Studio One, Logic, Luna, Fender Studio Pro',
        'Acoustica ARA2 встраивает полноценный clip editor Acoustica в ARA2-совместимую DAW. Плагин ставится первым insert на дорожку (в Luna — как Warp/ARA, в Fender Studio Pro — как Event FX); правки синхронизируются с сессией и сохраняются вместе с ней. Это не обработка звука, а workflow-интеграция: после завершения правок изменения лучше зарендерить в DAW. Входит во все редакции Acoustica 8, включая Ultimate.',
        'Celemony Melodyne, Waves StudioRack, Session Inspector, ADPTR Metric AB',
        'Быстрый workflow',
        'ARA должен быть первым плагином в цепочке дорожки. В Logic на Apple Silicon ARA требует Rosetta; в Luna нельзя совмещать с собственным warp и Clip Pitch.',
        'https://acondigital.com/help/acoustica8/the-acoustica-ara-plug-in/',
    ),
    card(
        'Link', CATEGORY_METER, FAM_WORKFLOW,
        'Pro Tools AAX-мост между Pro Tools и Acoustica',
        'Pro Tools, AudioSuite, передача клипов в Acoustica и обратно',
        'Link — AAX-плагин для Pro Tools, который упрощает передачу аудио в Acoustica и возврат после обработки. В Pro Tools выбирается AudioSuite > Other > Acoustica 8 Link, клип открывается в Acoustica, после правок отправляется обратно и рендерится кнопкой Render. Можно менять длину аудио, например применять Reverse. Это не insert-обработка, а transfer workflow. Входит в Acoustica 8 Ultimate.',
        'Celemony Melodyne, Waves StudioRack, Session Inspector, ADPTR Metric AB',
        'Быстрый workflow',
        'Link работает через AudioSuite, а не как обычный insert. Перед Render проверьте длину клипа: изменение duration может потребовать подгонки в Pro Tools.',
        'https://acondigital.com/help/acoustica8/the-pro-tools-link-tool/',
    ),
]

ACOUSTICA_FAMILIES = [
    {
        'key': CATEGORY_CREATIVE + '||' + FAM_STEMS,
        'category': CATEGORY_CREATIVE, 'name': FAM_STEMS,
        'main': '', 'unites': 'AI-разделение микса и барабанов, удаление mic bleed.',
        'choose': 'Remix — пять стемов микса; Remix:Drums — шесть барабанных стемов; DeBleed:Drums — чистка bleed в одном микрофоне.',
        'use': 'Ремиксы, анализ, параллельная обработка стемов, живой drum kit.',
        'position': 'После записи и чистки, до обработки отдельных стемов.',
        'count': 2,
    },
]

# Source/task placements. They are alternatives inside existing curated stages,
# not new stages and not primary recommendations.
ACOUSTICA_USES = {
    'DeNoise 3': [('Speech / Podcast / Dialog', 'Шумодав / denoise'), ('Lead Vocal', 'Шумодав / denoise'), ('Room Microphones', 'Шумодав / denoise'), ('Samples / Loops', 'Шумодав / denoise')],
    'DeHum 3': [('Speech / Podcast / Dialog', 'Шумодав / denoise'), ('Electric Guitar', 'Убрать резкость / de-harsh'), ('Room Microphones', 'Шумодав / denoise'), ('Samples / Loops', 'Шумодав / denoise')],
    'DeClick 3': [('Speech / Podcast / Dialog', 'Шумодав / denoise'), ('Lead Vocal', 'Шумодав / denoise'), ('Samples / Loops', 'Шумодав / denoise')],
    'DeClip 3': [('Speech / Podcast / Dialog', 'Шумодав / denoise'), ('Lead Vocal', 'Шумодав / denoise'), ('Drum Loop', 'Шумодав / denoise'), ('Mix Bus / Stereo Bus', 'Убрать резкость / de-harsh'), ('Premaster / Mastering', 'Убрать резкость / de-harsh')],
    'DeVerberate 3': [('Speech / Podcast / Dialog', 'Шумодав / denoise'), ('Lead Vocal', 'Шумодав / denoise'), ('Instrument Stem', 'Шумодав / denoise')],
    'DeFilter': [('Speech / Podcast / Dialog', 'Убрать резкость / de-harsh'), ('Lead Vocal', 'Убрать резкость / de-harsh'), ('Acoustic Guitar', 'EQ / тон'), ('Bass Guitar', 'EQ / тон'), ('Instrument Stem', 'EQ / тон')],
    'DeEss:Dialogue': [('Speech / Podcast / Dialog', 'Де-эссер / sibilance'), ('Lead Vocal', 'Де-эссер / sibilance'), ('Backing Vocals', 'Де-эссер / sibilance'), ('Vocal Bus', 'Де-эссер / sibilance')],
    'DePlosive:Dialogue': [('Speech / Podcast / Dialog', 'Шумодав / denoise'), ('Lead Vocal', 'Шумодав / denoise')],
    'DeWind:Dialogue': [('Speech / Podcast / Dialog', 'Шумодав / denoise'), ('Lead Vocal', 'Шумодав / denoise'), ('Instrument Stem', 'Шумодав / denoise')],
    'DeRustle:Dialogue': [('Speech / Podcast / Dialog', 'Шумодав / denoise'), ('Lead Vocal', 'Шумодав / denoise')],
    'DeBuzz:Dialogue': [('Speech / Podcast / Dialog', 'Шумодав / denoise'), ('Electric Guitar', 'Убрать резкость / de-harsh'), ('Room Microphones', 'Шумодав / denoise')],
    'DeClick:Dialogue': [('Speech / Podcast / Dialog', 'Шумодав / denoise'), ('Lead Vocal', 'Шумодав / denoise')],
    'DeBird': [('Speech / Podcast / Dialog', 'Шумодав / denoise'), ('Room Microphones', 'Шумодав / denoise'), ('Samples / Loops', 'Шумодав / denoise'), ('FX / Transitions / Sound Design', 'Шумодав / denoise')],
    'Extract:Dialogue 2': [('Speech / Podcast / Dialog', 'Шумодав / denoise'), ('Lead Vocal', 'Шумодав / denoise'), ('Room Microphones', 'Шумодав / denoise')],
    'Remix': [('Instrument Stem', 'Channel strip / macro'), ('Samples / Loops', 'Creative FX'), ('Mix Bus / Stereo Bus', 'Контроль / анализ')],
    'Remix:Drums': [('Drum Bus', 'Channel strip / macro'), ('Drum Loop', 'Creative FX'), ('Instrument Stem', 'Channel strip / macro')],
    'DeBleed:Drums': [('Бочка / Kick', 'Gate / expander'), ('Малый барабан / Snare / Clap', 'Gate / expander'), ('Toms', 'Gate / expander'), ('Overheads', 'Убрать резкость / de-harsh')],
    'Equalize 2': [('Lead Vocal', 'EQ / тон'), ('Drum Bus', 'EQ / тон'), ('Electric Guitar', 'EQ / тон'), ('Acoustic Guitar', 'EQ / тон'), ('Mix Bus / Stereo Bus', 'EQ / тон'), ('Premaster / Mastering', 'EQ / тон')],
    'Dynamics': [('Lead Vocal', 'Компрессия / уровень'), ('Bass Guitar', 'Компрессия / уровень'), ('Drum Bus', 'Компрессия / уровень'), ('Mix Bus / Stereo Bus', 'Компрессия / уровень'), ('Premaster / Mastering', 'Компрессия / уровень')],
    'Multiband Dynamics': [('Drum Bus', 'Компрессия / уровень'), ('Bass Bus', 'Компрессия / уровень'), ('Mix Bus / Stereo Bus', 'Компрессия / уровень'), ('Premaster / Mastering', 'Компрессия / уровень')],
    'Limit': [('Premaster / Mastering', 'Limiter / clipper'), ('Mix Bus / Stereo Bus', 'Limiter / clipper'), ('Drum Bus', 'Limiter / clipper'), ('Speech / Podcast / Dialog', 'Limiter / clipper')],
    'Dither': [('Premaster / Mastering', 'Контроль / анализ')],
    'Verberate 2': [('Lead Vocal', 'Reverb / пространство'), ('Acoustic Piano', 'Reverb / пространство'), ('Strings', 'Reverb / пространство'), ('FX / Transitions / Sound Design', 'Reverb / пространство')],
    'Verberate Immersive 2': [('Pads / Textures', 'Reverb / пространство'), ('Strings', 'Reverb / пространство'), ('FX / Transitions / Sound Design', 'Reverb / пространство')],
    'Convolve': [('Acoustic Piano', 'Reverb / пространство'), ('Strings', 'Reverb / пространство'), ('Samples / Loops', 'Reverb / пространство'), ('FX / Transitions / Sound Design', 'Reverb / пространство')],
    'Multiply 2': [('Backing Vocals', 'Модуляция / ширина'), ('Acoustic Guitar', 'Модуляция / ширина'), ('Pads / Textures', 'Модуляция / ширина')],
    'Vitalize': [('Lead Vocal', 'EQ / тон'), ('Acoustic Guitar', 'EQ / тон'), ('Acoustic Piano', 'EQ / тон'), ('Mix Bus / Stereo Bus', 'EQ / тон')],
    'Phono Filter': [('Samples / Loops', 'EQ / тон'), ('Drum Loop', 'EQ / тон'), ('Instrument Stem', 'EQ / тон'), ('FX / Transitions / Sound Design', 'EQ / тон')],
    'Acoustica ARA2': [('Speech / Podcast / Dialog', 'Контроль / анализ'), ('Mix Bus / Stereo Bus', 'Контроль / анализ'), ('Premaster / Mastering', 'Контроль / анализ')],
    'Link': [('Speech / Podcast / Dialog', 'Контроль / анализ'), ('Mix Bus / Stereo Bus', 'Контроль / анализ'), ('Premaster / Mastering', 'Контроль / анализ')],
}
