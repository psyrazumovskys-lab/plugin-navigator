"""Zynaptiq ZAP VI Bundle: complete catalogue layer (16 products).

All sixteen plug-ins listed on the official ZAP VI specification page are
included. Facts, control names and practical notes are taken from the official
Zynaptiq product, overview, in-depth and documentation pages linked in each
card. Prices are deliberately omitted.
"""

CAT_CLEAN = 'Cleanup и restoration'
CAT_CREATIVE = 'Creative FX и sound design'
CAT_DYNAMICS = 'Dynamics'
CAT_EQ = 'EQ и tone shaping'
CAT_MOD = 'Modulation и stereo'
CAT_REVERB = 'Reverb'
CAT_SAT = 'Saturation и color'

FAM_DE_REVERB = 'Noise, breath и de-reverb'
FAM_DE_HARSH = 'De-harsh и spectral repair'
FAM_SPECTRAL = 'Spectral, granular и glitch'
FAM_PITCH = 'Vocal pitch, formant и resynthesis'
FAM_STEM = 'Stem separation и drum production'
FAM_TRANSIENT = 'Frequency-dependent transient shaping'
FAM_MULTIBAND = 'Multiband maximizers'
FAM_BROAD = 'Shelving, BAX и broad tone'
FAM_PARAMETRIC = 'Чистый parametric и dynamic EQ'
FAM_HARMONIC = 'Harmonic enhancers'
FAM_WIDEN = 'Doubling и widening'
FAM_ALGO = 'Algorithmic reverbs'


def card(name, category, family, kind, where, description, analogues,
         priority, note, link):
    return {
        'id': __import__('re').sub(r'[^a-z0-9]+', '-', name.casefold()).strip('-'),
        'category': category, 'family': family, 'name': name,
        'developer': 'Zynaptiq', 'kind': kind, 'where': where,
        'description': description, 'analoguesText': analogues,
        'priority': priority, 'note': note, 'link': link,
    }


ZYNAPTIQ_PLUGINS = [
    card(
        'LOUD', CAT_DYNAMICS, FAM_MULTIBAND,
        'Трек-, шинный и мастер-процессор громкости и плотности',
        'Отдельные дорожки, шины, мастер, location sound и sound design',
        'LOUD сводит движки INTENSITY 2, PUNCH и BALANCE в один проход: вытаскивает детали, сохраняет атаку, адаптивно выравнивает тон и добавляет мягкую сатурацию. Новый feedback-лимитер работает многополосно, поэтому плотность растёт без резкого «залипания» пиков. Вместо длинной цепочки из трёх плагинов — один низколатентный процессор с несколькими ручками. Режимы CLEAN и WARM меняют характер, TONE подталкивает спектр к кривой равной громкости, DRIVE задаёт силу обработки, AGC позволяет сравнивать на одной громкости. Поддерживает до 16 каналов.',
        'FabFilter Pro-L 2, bx_masterdesk / Classic, Ozone 12 suite, Busboy',
        'Основной',
        'На треках начинайте с DRIVE 20–40% и сравнивайте через AGC. На мастере оставляйте запас: LOUD — не замена финальному limiter, а способ получить плотность и тон до него. WARM добавляет окраску, CLEAN безопаснее для классики и акустики.',
        'https://www.zynaptiq.com/loud/',
    ),
    card(
        'WIDE', CAT_MOD, FAM_WIDEN,
        'Спектральное расширение стерео и mono-to-stereo upmixing',
        'Микс-шина, мастер, пэды, гитары, синты, FX и локации',
        'WIDE не использует M/S, модуляцию или задержку между каналами. Запатентованный спектральный анализ вытаскивает из сигнала компоненты, пригодные для расширения, и синтезирует похожие, распределяя их по стереополю. Исходный звук при этом остаётся нетронутым, а результат по умолчанию не исчезает в моно. WIDTH может уходить в минус и сужать сигнал вплоть до моно. Четыре алгоритма: три stereo-to-stereo и один mono-to-stereo. BIAS делает расширение частотно-зависимым, DECORRELATE добавляет движение, а кнопка MONO быстро проверяет fold-down.',
        'Waves S1 Stereo Imager, Soundtoys MicroShift, bx_solo, Ozone 12 suite',
        'Уникальный / специальный',
        'Сначала выставьте WIDTH и проверьте MONO. Для mono-to-stereo используйте специальную версию плагина. На мастере избегайте широкой обработки низа: BIAS Curve с моно-басом безопаснее. DECORRELATE — не хорус, а мера синтеза новых компонент; большие значения могут сделать центр зыбким.',
        'https://www.zynaptiq.com/wide/',
    ),
    card(
        'INTENSITY 2', CAT_SAT, FAM_HARMONIC,
        'Детализация, плотность и воспринимаемая громкость',
        'Вокал, барабаны, гитары, синты, шины и мастер',
        'INTENSITY 2 разделяет сигнал на общие очертания и детали, усиливая вторые без простого подъёма верха. Маскировка уменьшается, плотность и воспринимаемая громкость растут, а основа звука остаётся на месте. BIAS управляет обработкой по частоте, 22 готовые кривые и ручной редактор помогают убрать лишнюю яркость или защитить низ. В версии 2 добавлены алгоритмы CRYSTAL и BRONZE с минимально-фазовым банком фильтров, а старый режим называется SMOOTH. SATURATE включает мягкий сатурирующий лимитер на выходе; AGC выравнивает громкость для честного сравнения.',
        'Soundtoys Decapitator, FabFilter Saturn 2, Waves Vitamin, Manny Marroquin Tone Shaper',
        'Основной',
        'Начните с INTENSITY 30–50%, SATURATE выключен, AGC включён. Если верх становится слишком ярким, не уменьшайте общую ручку сразу: попробуйте BIAS Curve с наклоном вниз или поднимите низ. CRYSTAL даёт больше атаки, SMOOTH мягче, BRONZE — плотнее и агрессивнее.',
        'https://www.zynaptiq.com/intensity/',
    ),
    card(
        'BALANCE', CAT_EQ, FAM_BROAD,
        'Адаптивный балансирующий эквалайзер с целевой кривой',
        'Треки, шины, мастер, стемы, подкасты и локации',
        'BALANCE работает как match EQ по результату и как tilt EQ по простоте: вы задаёте желаемую форму спектра, а плагин сам подгоняет под неё материал. SLOPE задаёт общий наклон от тонкого и яркого к плотному и тёмному, WEIGHTING — психоакустический вес, BASS и AIR — края диапазона. Глобальный EQ AMOUNT определяет силу вмешательства, WET GAIN компенсирует громкость. Фильтры low-cut и high-cut убирают крайние полосы. Минимально-фазовые фильтры дают всего три сэмпла задержки и почти не грузят процессор, поэтому BALANCE можно ставить на многие дорожки сразу.',
        'FabFilter Pro-Q 3, bx_digital V3, Waves Linear Phase EQ, Ozone 12 suite',
        'Основной',
        'Старт: SLOPE около 3 dB/oct, EQ AMOUNT 20–40%, фильтры выключены. На master сначала послушайте с AMOUNT 0 и включайте постепенно. BALANCE не лечит узкие резонансы — для них нужен обычный parametric EQ. Сравнивайте при одинаковой громкости через WET GAIN.',
        'https://www.zynaptiq.com/balance/',
    ),
    card(
        'PUNCH', CAT_DYNAMICS, FAM_TRANSIENT,
        'Интеллектуальное формирование атаки и контура динамики',
        'Бочка, малый, перкуссия, drum loop, бас и целый микс',
        'PUNCH — не обычный transient shaper. Он анализирует сигнал статистически и обрабатывает звуковые компоненты отдельно, поэтому возвращает удар даже там, где компрессия уже сгладила атаку. RELEASE ведёт от короткого щелчка через средний «impact» до плавного расширения динамики. BIAS и BIAS CURVE делают обработку частотно-зависимой: можно добавить воздух тарелкам, а низ оставить в покое. Алгоритмы CRYSTAL и SMOOTH используют 10 или более 100 минимально-фазовых полос. Выходной clipper бывает oversampled или многополосным, а MIX позволяет работать параллельно.',
        'Waves Smack Attack, Waves Trans-X, Soundtoys Devil-Loc, SPL Transient Designer Plus',
        'Основной',
        'На drum bus начните с PUNCH 30–50%, RELEASE коротким/средним, BIAS по центру. Если бочка стала «щёлкать», уменьшите PUNCH или сдвиньте BIAS вниз. Clipper ставьте только после того, как атака уже нравится: он меняет ощущение пиков. На мастере обрабатывайте только проблемные участки автоматизацией.',
        'https://www.zynaptiq.com/punch/',
    ),
    card(
        'PITCHSHIFT PRO', CAT_CREATIVE, FAM_PITCH,
        'Шесть алгоритмов питч-шифтинга, форманты и 16 каналов',
        'Вокал, бэки, гитары, лупы, FX, посты и иммерсивные миксы',
        'PITCHSHIFT PRO объединяет шесть разных подходов к сдвигу высоты: HYBRID, RESYNTHESIS, STRETCH, CONFORM, GRANULAR и LPC. У каждого свой характер артефактов и своя область применения — от естественной коррекции вокала до грубого creative-эффекта. Основной диапазон ±12 полутонов с шагом в цент, форманты сдвигаются отдельно или привязываются к питчу. Для HYBRID доступны оптимизации SFX, DRUMS, MIXED и SMOOTH, overlap, окно и сила формант; DISPERSION разводит фазу по частоте и каналам, JITTER добавляет случайную модуляцию в RESYNTHESIS. Фильтры LP/HP очищают wet-путь, MIX смешивает с dry, а в PRO-версии до 16 каналов обрабатываются фазосинхронно.',
        'Soundtoys Little AlterBoy, Waves SoundShifter, Waves UltraPitch, Celemony Melodyne',
        'Уникальный / специальный',
        'Для естественного сдвига вокала начните с CONFORM или HYBRID, FORMANT LINK включён, TRANSIENT средний. Для грубого эффекта берите GRANULAR или LPC и уменьшайте MIX. На гитарах и лупах проверяйте DISPERSION в моно. Перед печатью сложного сдвига сохраните исходник отдельно.',
        'https://www.zynaptiq.com/pitchshift/',
    ),
    card(
        'MORPH 3 PRO', CAT_CREATIVE, FAM_SPECTRAL,
        'Структурный морфинг двух сигналов и style transfer',
        'Вокал, инструменты, пэды, FX, переходы и киношный звук',
        'MORPH 3 PRO берёт два входа A и B и создаёт звук, который одновременно принадлежит обоим. Один X/Y-контрол управляет двумя встречными переходами и кроссфейдом между ними. 11 алгоритмов дают разный характер гибридизации; два из них работают без задержки. FORMANT сдвигает форманты до ±24 полутонов, COMPLEXITY и AMP SENSE настраивают анализ. TRANSIENT BYPASS вынимает атаки до морфинга и возвращает их после, DETAIL в PRO-версии лучше работает на сложных сигналах. MODELER загружает файл и пересобирает вход из его фрагментов — это и есть style transfer. Есть reverb, выходной микшер и solo/bypass для A/B.',
        'Unfiltered Audio BYOME, Waves Morphoder, Soundtoys Effect Rack, Waves MetaFlanger',
        'Уникальный / специальный',
        'Начните с двух контрастных источников и положения X/Y в центре. TRANSIENT BYPASS 50–100% сохранит удар. Для style transfer используйте MODELER в LOOP и подберите метрики анализа. Не ставьте MORPH на мастер без автоматизации: эффект быстро становится слишком большим.',
        'https://www.zynaptiq.com/morph/',
    ),
    card(
        'WORMHOLE', CAT_CREATIVE, FAM_SPECTRAL,
        'Спектральный warp, питч/частотный сдвиг, два реверба и FX BLEND',
        'Вокал, гитары, синты, пэды, FX, creature voices и эмбиент',
        'WORMHOLE состоит из пяти модулей: WARP, SHIFT, двух случайно модулированных hall-ревербов, DELAY и FX BLEND. WARP выполняет локальное спектральное искажение — нечто между ring modulation и formant shifting, но с собственным характером. SHIFT соединяет pitch-shift до ±4 октав с frequency-shift до ±4 кГц и четырьмя режимами: SMOOTH, TIGHT, DETUNE A и DETUNE B. DECAY TIME укорачивает компоненты и убирает ringing. DELAY умеет задерживать эффект, dry или оба в противоположных направлениях, создавая широкий, но центрированный звук. FX BLEND — не обычный dry/wet: он структурно смешивает вход и эффект. Всё это работает без алиасинга.',
        'Soundtoys Crystallizer, Waves MetaFlanger, Unfiltered Audio BYOME, Waves Morphoder',
        'Уникальный / специальный',
        'Для мягкого shimmer начните с DETUNE A/B, небольшим PITCH и REVERB MIX 20–35%. Для creature voices используйте WARP и FX BLEND Morph, а не просто dry/wet. DELAY в противоположных направлениях проверяйте в моно. Большой WARP легко создаёт металл — уменьшайте AMOUNT или TILT.',
        'https://www.zynaptiq.com/wormhole/',
    ),
    card(
        'UNMIX::DRUMS', CAT_CREATIVE, FAM_STEM,
        'Разделение и управление уровнем барабанов в готовом миксе',
        'Готовый микс, drum bus, лупы, семплы и remix-материал',
        'UNMIX::DRUMS в реальном времени отделяет барабаны от остального микса и позволяет поднимать их до +18 dB или почти полностью убирать. DRUM LEVEL и THRESHOLD — основные ручки; BOOST MODE SMOOTH даёт естественное усиление, PUNCHY — более резкое и собранное. Частотно-зависимая кривая CURVES превращает плагин в «impact EQ»: можно усилить только атаку или только хвост реверба. BASS SYNTH добавляет сэмпл-точный суб-бас без ложных триггеров и фазовых проблем. Есть M/S-режим, компенсация уровня, жёсткий выходной limiter и macro-кнопки уровня.',
        'iZotope RX Spectral De-noise, Waves Clarity Vx DeReverb, Waves Torque, Ozone 12 suite',
        'Уникальный / специальный',
        'На готовом миксе начните с DRUM LEVEL 0 dB и THRESHOLD по центру, затем двигайте LEVEL небольшими шагами. SMOOTH для органики, PUNCHY для клубного звука. BASS SYNTH включайте только после настройки уровня: он добавляет реальный низ. На drum bus используйте CURVES для формы атаки, а не для громкости.',
        'https://www.zynaptiq.com/unmixdrums/',
    ),
    card(
        'ADAPTIVERB', CAT_REVERB, FAM_ALGO,
        'Адаптивный реверб с гармоническим контуром и freeze',
        'Вокал, гитары, пиано, струнные, синты, FX и полный микс',
        'ADAPTIVERB синтезирует хвост из гармонических компонент входа, а не повторяет комнату. Bionic Sustain Resynthesis создаёт плотный, но чистый tail без зернистости и шума. Harmonic Contour Filter убирает из реверба ноты, конфликтующие с источником, либо подстраивает хвост под заданный аккорд через экранную клавиатуру. RAY TRACING даёт очень плотную диффузию, ALLPASS — более традиционный характер. SIMPLIFY уменьшает число осцилляторов до почти аддитивного тембра, RICHNESS добавляет октаву, квинту или унисон, PITCH RANDOMIZE — ансамблевый шиммер. FREEZE захватывает вход и превращает плагин в дрон-синтезатор.',
        'Soundtoys SuperPlate, Waves H-Reverb, FabFilter Pro-R, Ozone 12 suite',
        'Основной',
        'Для вокала: REVERB MIX 15–30%, HCF AMOUNT 40–60%, SIZE/ DECAY по темпу. На гармонически сложном материале включайте HCF, иначе хвост спорит с аккордами. FREEZE ставьте на send и автоматизируйте. SIMPLIFY выше 50% заметно меняет тембр — это creative-инструмент, не «ещё один reverb».',
        'https://www.zynaptiq.com/adaptiverb/',
    ),
    card(
        'PITCHMAP', CAT_CREATIVE, FAM_PITCH,
        'Полифонический pitch mapping готового микса',
        'Готовый микс, семплы, лупы, вокал, гитары и ремиксы',
        'PITCHMAP разделяет смешанный сигнал на отдельные звуки по высоте и переназначает их на другую сетку нот. Можно играть новые аккорды с MIDI-клавиатуры, построить карту вручную или воспользоваться макросами KEY TRANSFORM. THRESHOLD определяет, насколько расстроенной должна быть нота, чтобы попасть в обработку; FEEL сохраняет вибрато, PURIFY управляет шумовой компонентой, GLIDE добавляет полифоническое портаменто, ELECTRIFY — синтетическую окраску. MUTE-фильтры убирают или изолируют элементы по их высоте. Есть режимы LINEAR, MEDIUM и NATURAL, низко/высокочастотные срезы и снапшоты.',
        'Celemony Melodyne, Waves Tune Real-Time, Soundtoys Little AlterBoy, Waves UltraPitch',
        'Уникальный / специальный',
        'Для коррекции: THRESHOLD в максимум, FEEL/PURIFY/ELECTRIFY 50%, GLIDE 0, NATURAL; затем slowly опускайте THRESHOLD. Для смены тональности начните с KEY TRANSFORM и проверьте бас/бочку через low-cut. PURIFY выше 60% даёт резонансный синтетический характер. Всегда сохраняйте dry-копию.',
        'https://www.zynaptiq.com/pitchmap/',
    ),
    card(
        'PITCHMAP::COLORS', CAT_CREATIVE, FAM_SPECTRAL,
        'Электронный pitch mapping с тремя характерами',
        'Семплы, синты, луп-материал, вокал, FX и электронная музыка',
        'PITCHMAP::COLORS — creative-ветка PITCHMAP. Она также раскладывает вход по нотам и переназначает их на сетку, но делает это с электронным характером. Три режима — SICK, NSANE и WTF — меняют степень резонанса и агрессии. SCALE SHIFT сдвигает всю сетку, FORMANT SHIFT меняет воспринимаемый размер звука, FORMANT GAMMA подчёркивает пики и провалы формант, добавляя самодвижущуюся мутацию. TRANSIENT BYPASS сохраняет атаки, а TRANSIENT BOOST может усилить их сверх исходного уровня. HP/LP-фильтры и MIX помогают вписать эффект в трек.',
        'Waves OVox, Soundtoys Little AlterBoy, Waves Morphoder, Unfiltered Audio BYOME',
        'Уникальный / специальный',
        'Начните с SICK и MIX 50–100%, затем попробуйте NSANE/WTF. SCALE SHIFT двигайте малыми шагами и слушайте в контексте. FORMANT GAMMA легко делает звук нестабильным — держите ниже 30%. TRANSIENT BYPASS обязателен на барабанах и перкуссии.',
        'https://www.zynaptiq.com/pitchmapcolors/',
    ),
    card(
        'ORANGE VOCODER IV', CAT_CREATIVE, FAM_PITCH,
        '24 режима вокодера, синтезатор и pitch quantizer',
        'Вокал, речь, синты, пэды, роботы, harmonizer и sound design',
        'ORANGE VOCODER IV содержит 24 алгоритма вокодинга и кросс-синтеза — от тёплых LPC-режимов до агрессивных GABOR и WAVELET X-MELT. Модулятор задаёт артикуляцию, носитель (встроенный синтезатор или внешний AUX/ side-chain) — тембр. Есть 64-голосный синтезатор с двумя осцилляторами, ring-mod, hard-sync, FM, семью типами distortion и фильтром 6–24 dB. PITCH QUANTIZER в пяти режимах (QUANTIZE, SCALE, NOTE, ENFORCE, POLYFORCE) настраивается на те же ноты, что и синт. TRACES добавляет хвост фильтровому банку, HF UV возвращает согласные, EXPAND управляет экспандером. FREEZER удерживает тембр, DICE и ZYNTH генерируют полезные патчи. Три канала микшера — вход/PQ, вокодер и синт — можно соло и mute.',
        'Waves Morphoder, Waves OVox, Soundtoys Little AlterBoy, Waves UltraPitch',
        'Уникальный / специальный',
        'Для разборчивого вокодера начните с алгоритма SPEECH MODEL DETAILED, FORMANT по центру, HF UV 20–40%. Встроенный синт должен быть ярче и стабильнее голоса. Внешний носитель подключайте через SC-версию. PITCH QUANTIZER ставьте после вокодера только если нужен эффект, а не коррекция.',
        'https://www.zynaptiq.com/orangevocoder/',
    ),
    card(
        'UNVEIL', CAT_CLEAN, FAM_DE_REVERB,
        'De-reverberation и фокусировка сигнала в реальном времени',
        'Речь, диалоги, вокал, drum loops, локации и готовый микс',
        'UNVEIL отделяет реверб и «муть» от прямого сигнала, не меняя динамику входа. FOCUS — это кроссфейд между ревербом/фоном и прямым звуком: выше — суше и ближе, ниже — больше пространства, по центру сигнал не меняется. FOCUS BIAS из десяти полос делает то же по частотам. t/f LOCALIZE сужает область анализа, t/f REFRACT задаёт время реакции, t/f ADAPTATION подстраивается под скорость затухания реверба. PRESENCE возвращает потерянный верх, TRANSIENT THRESH сохраняет атаки, I/O DIFF даёт услышать, что именно удаляется. Работает от моно до любого surround-формата.',
        'Waves Clarity Vx DeReverb, iZotope RX Spectral De-noise, Waves NS1, Waves W43',
        'Основной',
        'Для диалога: FOCUS 60–80%, TRANSIENT THRESH по атакам, PRESENCE 20–40%. Если слышно «пузырение», поднимите REFRACT или уменьшите LOCALIZE. На музыке начните с FOCUS 55–65% и проверяйте I/O DIFF. Не ставьте FOCUS 100% без нужды: 99% часто звучит естественнее.',
        'https://www.zynaptiq.com/unveil/',
    ),
    card(
        'UNFILTER', CAT_EQ, FAM_PARAMETRIC,
        'Адаптивная линеаризация АЧХ и ручной EQ',
        'Речь, диалоги, музыка, мастеринг, реставрация и forensics',
        'UNFILTER выполняет blind de-convolution в реальном времени: оценивает, что случилось с АЧХ записи, и строит обратный фильтр. INTENSITY — главная ручка, которая убирает резонансы, последствия эквализации, comb- и bandpass-фильтрации. BIAS и BIAS CURVE позволяют работать только в нужных частотах, не трогая остальное. Плагин также умеет применять измеренную кривую к другому сигналу, экспортировать её в impulse response и работать как free-form или 7-полосный графический EQ. Есть очень крутой shelving high-pass 96 dB/oct и выходной limiter для пакетной обработки.',
        'FabFilter Pro-Q 3, Waves Q-Clone, bx_digital V3, Ozone 12 suite',
        'Основной',
        'Начните с INTENSITY 30–50% и слушайте I/O разницу. Если появляется чрезмерный верх, сдвиньте BIAS или включите INTENSITY BIAS-кривую. Для резонансов используйте узкие отрицательные движения, для общего тона — широкие. Не лечите UNFILTER всё сразу: одна задача на экземпляр.',
        'https://www.zynaptiq.com/unfilter/',
    ),
    card(
        'UNCHIRP', CAT_CLEAN, FAM_DE_HARSH,
        'Удаление codec-артефактов и восстановление атак',
        'MP3/AAC-материал, речь, диалоги, архивные записи и готовый микс',
        'UNCHIRP убирает последствия lossy-кодирования и FFT-обработки: musical noise, chirping, смазанные атаки и потерянный верх. MUSICAL NOISE REDUCTION с окном WINDOW чистит низ и середину, DECHIRPING — верх. TRANSIENTS синтезирует новые атаки и балансирует исходные через THRESHOLD, ORIG и SYNTH. SYNC привязывает обработку к переходным процессам, WARMTH добавляет случайную модуляцию против металлического призвука. TREBLE BOOST работает в режимах ENHANCE и EXCITE: первый психоакустически подсказывает пропавший верх, второй синтезирует гармоники. I/O DIFF и LIMIT завершают набор.',
        'iZotope RX Spectral De-noise, Waves W43, Waves Clarity Vx, Waves Clarity Vx DeReverb',
        'Альтернатива / характер',
        'Для MP3 начните с DECHIRPING 30–50%, MUSICAL NOISE 20–40% и TRANSIENTS 20–30%. SYNC 20–40% обычно достаточно; выше — риск потерять шейкеры и верх. TREBLE BOOST включайте после очистки, а не до. На мастере используйте HD-режим офлайн и проверяйте I/O DIFF.',
        'https://www.zynaptiq.com/unchirp/',
    ),
    card(
        'SUBSPACE', CAT_REVERB, FAM_ALGO,
        'Минималистичный lush-реверб на allpass-модуле MORPH 2 / WORMHOLE / ADAPTIVERB',
        'Вокал, пэды, гитара, синты, ударные и звуковой дизайн',
        'SUBSPACE — намеренно простой реверб: всего две ручки, переключатель четырёх пресетов A, B, C и Z и dry/wet. Он построен на allpass-реверб-модуле из MORPH 2, WORMHOLE и ADAPTIVERB, поэтому даёт густой, мягкий хвост без десятков параметров. Пресеты дают четыре разных характера хвоста, а не просто четыре длины, поэтому A/B/C/Z — это не четыре комнаты. Плагин бесплатный для подписчиков новостной рассылки Zynaptiq, требует iLok-аккаунт и работает в VST 2.4, VST 3, AU и AAX Native. В версии 1.2.1 добавлена нативная поддержка Apple Silicon и исправлена совместимость VST3 с Ableton Live 11.',
        'Valhalla VintageVerb, Waves H-Reverb, Eventide Blackhole, Zynaptiq ADAPTIVERB',
        'Быстрый workflow',
        'Это не универсальный reverb с EQ и modulation: здесь всего два контрола. Начните с пресета A и dry/wet 15–25% на send. Для другого характера попробуйте B, C или Z. Не ждите от SUBSPACE управления ранними отражениями: его сила в характере хвоста, а не в моделировании комнаты.',
        'https://www.zynaptiq.com/subspace/',
    ),
    card(
        'ORANGE VOCODER NANO', CAT_CREATIVE, FAM_PITCH,
        'Облегчённый вокодер: четыре алгоритма ORANGE VOCODER IV и моно-синт',
        'Вокал, бэк-вокал, синты, сэмплы, FX и звуковой дизайн',
        'ORANGE VOCODER NANO — упрощённая версия ORANGE VOCODER IV. Внутри четыре алгоритма ORANGE VOCODER IV: Advanced LPC-35 Medium, Online ICA Butter, Speech Model Detailed и zero-latency Analog Model Live Tight. Formant shifter двигает форманты в пределах ±12 полутонов, а монофонический saw-синтезатор с 24 dB low-pass, legato glide и vibrato от mod wheel работает как источник тона (carrier). Трёхсторонний микшер балансирует вход, вокодер и синтезатор, а мягкий chorus окрашивает звук. Играть можно с MIDI-клавиатуры или экранной клавиатуры; всё работает в AU, AAX Native, VST 2.4 и VST 3. Есть 30-дневный триал и апгрейд до ORANGE VOCODER IV.',
        'ORANGE VOCODER IV, Waves Morphoder, Vocodex, Zynaptiq WORMHOLE',
        'Быстрый workflow',
        'Начните с алгоритма Advanced LPC-35 Medium и трёхстороннего микса 100/100/0. Formant 0, synth cutoff около 2–4 kHz, glide 50–100 ms. Для робота добавьте chorus и поднимите synth-уровень; для разборчивого вокала оставьте больше input. Nano не умеет polyphonic vocoding и external carrier — это задачи ORANGE VOCODER IV.',
        'https://www.zynaptiq.com/orange-vocoder-nano/',
    ),
]

ZYNAPTIQ_FAMILIES = []

ZYNAPTIQ_USES = {
    'LOUD': [
        ('Mix Bus / Stereo Bus', 'Компрессия / уровень'),
        ('Drum Bus', 'Сатурация / цвет'),
        ('Bass Guitar', 'Компрессия / уровень'),
        ('Premaster / Mastering', 'Limiter / clipper'),
    ],
    'WIDE': [
        ('Pads / Textures', 'Модуляция / ширина'),
        ('Acoustic Piano', 'Модуляция / ширина'),
        ('Acoustic Guitar', 'Модуляция / ширина'),
        ('FX / Transitions / Sound Design', 'Creative FX'),
    ],
    'INTENSITY 2': [
        ('Drum Bus', 'Сатурация / цвет'),
        ('Lead Vocal', 'EQ / тон'),
        ('Bass Guitar', 'Сатурация / цвет'),
        ('Mix Bus / Stereo Bus', 'EQ / тон'),
    ],
    'BALANCE': [
        ('Mix Bus / Stereo Bus', 'EQ / тон'),
        ('Premaster / Mastering', 'EQ / тон'),
        ('Lead Vocal', 'EQ / тон'),
        ('Acoustic Piano', 'EQ / тон'),
    ],
    'PUNCH': [
        ('Бочка / Kick', 'Транзиенты'),
        ('Малый барабан / Snare / Clap', 'Транзиенты'),
        ('Drum Loop', 'Транзиенты'),
        ('Mix Bus / Stereo Bus', 'Компрессия / уровень'),
    ],
    'PITCHSHIFT PRO': [
        ('Lead Vocal', 'Тюнинг / pitch'),
        ('Backing Vocals', 'Модуляция / ширина'),
        ('Backing Vocals', 'Тюнинг / pitch'),
        ('FX / Transitions / Sound Design', 'Creative FX'),
    ],
    'MORPH 3 PRO': [
        ('FX / Transitions / Sound Design', 'Creative FX'),
        ('Acoustic Piano', 'Creative FX'),
        ('Strings', 'Creative FX'),
        ('Samples / Loops', 'Creative FX'),
    ],
    'WORMHOLE': [
        ('FX / Transitions / Sound Design', 'Creative FX'),
        ('Electric Guitar', 'Reverb / пространство'),
        ('Pads / Textures', 'Delay / echo'),
        ('Lead Vocal', 'Reverb / пространство'),
    ],
    'UNMIX::DRUMS': [
        ('Drum Loop', 'Creative FX'),
        ('Samples / Loops', 'Creative FX'),
        ('Mix Bus / Stereo Bus', 'Компрессия / уровень'),
        ('Drum Bus', 'Компрессия / уровень'),
    ],
    'ADAPTIVERB': [
        ('Lead Vocal', 'Reverb / пространство'),
        ('Pads / Textures', 'Reverb / пространство'),
        ('Acoustic Piano', 'Reverb / пространство'),
        ('Strings', 'Reverb / пространство'),
    ],
    'PITCHMAP': [
        ('Lead Vocal', 'Тюнинг / pitch'),
        ('Samples / Loops', 'Creative FX'),
        ('Backing Vocals', 'Тюнинг / pitch'),
        ('Strings', 'Creative FX'),
    ],
    'PITCHMAP::COLORS': [
        ('Samples / Loops', 'Creative FX'),
        ('Synth Lead / Pluck / Arp', 'Delay / echo'),
        ('Drum Loop', 'Creative FX'),
        ('FX / Transitions / Sound Design', 'Creative FX'),
    ],
    'ORANGE VOCODER IV': [
        ('Lead Vocal', 'Тюнинг / pitch'),
        ('Samples / Loops', 'Creative FX'),
        ('Synth Lead / Pluck / Arp', 'Модуляция / ширина'),
        ('Pads / Textures', 'Reverb / пространство'),
    ],
    'UNVEIL': [
        ('Speech / Podcast / Dialog', 'Шумодав / denoise'),
        ('Lead Vocal', 'Шумодав / denoise'),
        ('Drum Loop', 'Шумодав / denoise'),
        ('Room Microphones', 'Шумодав / denoise'),
    ],
    'UNFILTER': [
        ('Speech / Podcast / Dialog', 'Убрать резкость / de-harsh'),
        ('Lead Vocal', 'EQ / тон'),
        ('Mix Bus / Stereo Bus', 'EQ / тон'),
        ('Samples / Loops', 'EQ / тон'),
    ],
    'UNCHIRP': [
        ('Speech / Podcast / Dialog', 'Шумодав / denoise'),
        ('Lead Vocal', 'Убрать резкость / de-harsh'),
        ('Samples / Loops', 'Шумодав / denoise'),
        ('Mix Bus / Stereo Bus', 'Убрать резкость / de-harsh'),
    ],
    'SUBSPACE': [
        ('Lead Vocal', 'Reverb / пространство'),
        ('Pads / Textures', 'Reverb / пространство'),
        ('Electric Guitar', 'Reverb / пространство'),
        ('FX / Transitions / Sound Design', 'Creative FX'),
    ],
    'ORANGE VOCODER NANO': [
        ('Lead Vocal', 'Тюнинг / pitch'),
        ('Backing Vocals', 'Тюнинг / pitch'),
        ('Samples / Loops', 'Creative FX'),
        ('FX / Transitions / Sound Design', 'Creative FX'),
    ],
}
