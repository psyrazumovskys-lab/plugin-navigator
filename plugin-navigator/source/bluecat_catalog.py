"""Blue Cat Audio: 28 catalogue cards missing from Plugin Navigator 3.23.3.

The layer covers the 26 Blue Cat product names reported as missing plus the
instrument variants PatchWork Synth and Plug'n Script Synth, which are separate
plug-ins shipped with their effect counterparts. Facts, feature names and
signal-flow descriptions come from the official Blue Cat Audio product and
manual pages linked in each card. Prices are deliberately omitted.

Blue Cat names its products without a version, while the REAPER report lists the
installed major version. The card names keep that familiar version suffix so
users can match what is installed; the link always points to the official
product page, which serves the current version.
"""

CAT_DYN = 'Dynamics'
CAT_EQ = 'EQ и tone shaping'
CAT_STRIP = 'Channel strips и macros'
CAT_METER = 'Metering и utility'
CAT_DELAY = 'Delay'
CAT_SAT = 'Saturation и color'
CAT_MOD = 'Modulation и stereo'
CAT_GUITAR = 'Guitar и bass rigs'
CAT_FX = 'Creative FX и sound design'

FAM_CLEAN_COMP = 'Чистые и универсальные компрессоры'
FAM_MULTIBAND = 'Multiband и spectral dynamics'
FAM_LIMITER = 'Brickwall limiters'
FAM_LINEAR = 'Linear-phase и mastering EQ'
FAM_BUS = 'Bus и mastering finishers'
FAM_REFERENCE = 'Reference, loudness и spectrum'
FAM_MONITOR = 'Monitoring и translation'
FAM_DIAG = 'Educational и diagnostic utilities'
FAM_WORKFLOW = 'Workflow и session utilities'
FAM_DELAY = 'Универсальные и character delays'
FAM_DRIVE = 'Overdrive, distortion и fuzz'
FAM_PEDALS = 'Pedals, cabinets и IR'
FAM_AMPS = 'Clean, crunch и boutique guitar amps'
FAM_MOD = 'Chorus, flanger и phaser'


def card(name, category, family, kind, where, description, analogues,
         priority, note, link):
    return {
        'id': __import__('re').sub(r'[^a-z0-9]+', '-', name.casefold()).strip('-'),
        'category': category, 'family': family, 'name': name,
        'developer': 'Blue Cat Audio', 'kind': kind, 'where': where,
        'description': description, 'analoguesText': analogues,
        'priority': priority, 'note': note, 'link': link,
    }


BLUECAT_PLUGINS = [
    card(
        'Dynamics 4', CAT_DYN, FAM_CLEAN_COMP,
        'Универсальный компрессор, экспандер и гейт с продвинутым side-chain',
        'Вокал, бас, барабаны, гитары, шины и мастер',
        'Dynamics 4 — самый гибкий динамический процессор Blue Cat: один движок работает как компрессор, limiter, гейт, экспандер и waveshaper. Есть раздельные пороги и ratio для верхнего и нижнего направления, soft/hard knee, attack, release, hold и auto-release. Детектор плавно переключается между peak и RMS и между VCA и Opto, а каналы можно связывать по стерео или M/S. Встроенный side-chain с фильтром и внешним входом позволяет строить ducking и frequency-dependent compression. Look-ahead убирает первый щелчок transition-а ценой задержки, dry/wet даёт параллельную компрессию, а post brickwall limiter защищает выход. Есть 4x oversampling; все параметры автоматизируются, а огибающая может уходить наружу как MIDI CC.',
        'FabFilter Pro-C 2, Waves C1 Compressor/Gate, bx_comp, TDR Kotelnikov GE',
        'Основной',
        'Начните с ratio 2:1–4:1, attack 10–30 ms и release 100–250 ms. Auto-release включайте на вокале и басу, hold — когда боитесь distortion на низких. Side-chain фильтр ставьте 80–150 Hz, если бочка не должна открывать бас. Look-ahead только на шинах, где задержка не мешает записи.',
        'https://www.bluecataudio.com/Products/Product_Dynamics/',
    ),
    card(
        'Protector 2', CAT_DYN, FAM_LIMITER,
        'Brickwall limiter с look-ahead, мягким knee и режимом distortion',
        'Мастер, премастер, барабанная шина, вокал и защита тракта',
        'Protector 2 — простой, но очень честный brickwall limiter с фиксированным порогом 0 dB. Pre-Gain загоняет сигнал в лимитер, Post-Gain снижает выход после него, а knee от 0 до 30 dB меняет характер от жёсткого клиппера до мягкой аналоговой сатурации. Look-ahead до 100 ms позволяет ловить пики заранее, release и hold управляют восстановлением, stereo link держит центр. DC-фильтр убирает смещение, history-график показывает распределение gain reduction, а RMS Boost — реальную прибавку громкости. При release ниже 10 ms плагин осознанно превращается в waveshaper.',
        'FabFilter Pro-L 2, bx_limiter, Waves L2 Ultramaximizer, Stealth Limiter',
        'Основной',
        'Для прозрачного мастеринга: knee 0–6 dB, look-ahead 5–10 ms, release 100–300 ms, ceiling −0.3 dBFS. Для агрессивного drum bus: knee 12–20 dB и короткий release, но следите за distortion. Не ставьте look-ahead на дорожку, которую играют вживую: плагин добавит задержку.',
        'https://www.bluecataudio.com/Products/Product_Protector/',
    ),
    card(
        'MB-5 Dynamix 2', CAT_DYN, FAM_MULTIBAND,
        'Пятиполосный компрессор/экспандер с независимыми кроссоверами',
        'Барабанная шина, мастер, бас, вокал и проблемные инструменты',
        'MB-5 Dynamix делит сигнал на одну–пять полос с кроссоверами от 12 до 120 dB/oct. В каждой полосе свой компрессор и экспандер: нижний и верхний пороги, ratio, attack, release, makeup. Side-chain source можно взять из другой полосы, основного входа или внешнего key — поэтому одна полоса способна управлять другой. Стерео-версия умеет left/right и mid/side, а каналы связываются или обрабатываются независимо. Есть dry/wet для параллельной компрессии и выходной limiter. График показывает реальную АЧХ кроссоверов и огибающую каждой полосы.',
        'FabFilter Pro-MB, Waves C4/C6, bx_digital V3, Ozone 12 suite',
        'Основной',
        'Для старта возьмите 3 полосы: низ 20–120 Hz, середина 120–2 kHz, верх 2–16 kHz. На бочке и басе сначала настройте только низ, затем добавьте середину. Side-chain от бочки к басу делайте через внешний key, а не через полосу, если нужен точный ducking. Следите за фазой на кроссоверах 48–96 dB/oct.',
        'https://www.bluecataudio.com/Products/Product_MB5Dynamix/',
    ),
    card(
        'MB-7 Mixer 2', CAT_STRIP, FAM_BUS,
        'Семиполосный микшер-хост: эквалайзер, dynamics и сторонние плагины по полосам',
        'Шины, стемы, мастер, саунд-дизайн и параллельные цепи',
        'MB-7 Mixer превращает шину в семиполосный микшер. Кроссоверы от 12 до 192 dB/oct делят сигнал, а каждая полоса получает gain, pan, spread, mute/solo и собственные слоты для VST, VST3 или AU. В слоты можно ставить сторонние компрессоры, сатураторы и эффекты, а встроенные 30 эффектов доступны без внешних плагинов. Полосы группируются и линкуются, master-секция управляет выходом и mono/mid-side проверкой. Инстансы могут связываться между собой, а multicore-движок распределяет нагрузку. Есть график спектра, workload-метр и менеджер пресетов.',
        'FabFilter Pro-MB, bx_digital V3, Waves C6, iZotope Neutron',
        'Основной',
        'Сначала выберите 3–4 полосы и выставьте кроссоверы, потом добавляйте плагины. Не грузите тяжёлые цепи в каждую полосу без необходимости: multicore помогает, но CPU всё равно растёт. Для mastering-а держите начальный уровень −6 dBFS и проверяйте mono. Группы удобны для парных полос, но reverse link легко сбивает баланс.',
        'https://www.bluecataudio.com/Products/Product_MB7Mixer/',
    ),
    card(
        'Liny EQ 5', CAT_EQ, FAM_LINEAR,
        'Линейно-фазовый 8-полосный EQ с задержкой меньше 3 мс',
        'Мастер, премастер, шины, вокал и стемы',
        'Liny EQ 5 даёт линейно-фазовое поведение без обычной для таких эквалайзеров огромной задержки: около 128 сэмплов на 44.1 kHz, то есть меньше 3 мс. Восемь полос перекрывают диапазон от низа до верха, boost/cut — до ±40 dB. Четыре формы кривых (Normal/Notch × Smooth/Sharp) меняют ширину и характер переходов, поэтому один и тот же буст может быть музыкальным или хирургическим. Есть auto-gain, dry/wet, выбор диапазона 10/20/40 dB, спектр и спектрограмма. Dual-версия работает как dual mono или mid/side с независимыми кривыми и линковкой.',
        'FabFilter Pro-Q 3, Waves Linear Phase EQ, bx_digital V3, MAAT thEQblue',
        'Основной',
        'На мастере начните с диапазона 10 dB и mix 100%. Auto-gain включайте, чтобы слышать форму, а не громкость. Linear-phase удобен для широких полок и mastering, но на ударных с резкими транзиентами проверьте pre-ringing. Для узких резонансов лучше обычный minimum-phase EQ.',
        'https://www.bluecataudio.com/Products/Product_LinyEQ/',
    ),
    card(
        'DP Meter Pro 4', CAT_METER, FAM_REFERENCE,
        'Измеритель peak/RMS/crest с гистограммами, K-System и MIDI-огибающей',
        'Мастер, шины, подкасты, отдельные дорожки и side-chain',
        'DP Meter Pro 4 показывает peak, RMS и crest factor в реальном времени, а также max/average за выбранное время. Гистограммы до 1000 секунд объясняют, как распределена громкость: ровный график выдаёт пережатую музыку, широкий — живую динамику. Шкалы K-12, K-14 и K-20 помогают ориентироваться в mastering-стандартах, цвета порогов настраиваются. Версия поддерживает до 16 каналов и режимы mono/stereo/surround. Любой измеренный параметр можно отправить как automation или MIDI CC, поэтому плагин работает ещё и как side-chain генератор: бочка управляет компрессором баса без внешней шины.',
        'iZotope Insight 2, Waves Dorrough, Klanghelm VUMT, TBProAudio dpMeter 5',
        'Основной',
        'Для мастеринга включите K-14 и смотрите одновременно peak, RMS и crest. Histogram time ставьте 30–120 s, чтобы увидеть картину трека, а не одного такта. Для side-chain назначьте Peak или RMS на MIDI CC и принимайте его в компрессоре. Не путайте crest factor с dynamic range: это разные вещи.',
        'https://www.bluecataudio.com/Products/Product_DPeakMeterPro/',
    ),
    card(
        'FreqAnalyst Pro 2', CAT_METER, FAM_REFERENCE,
        'Спектральный анализатор с памятью, 3D-водопадом и автоматизацией',
        'Мастер, шины, вокал, инструменты и поиск резонансов',
        'FreqAnalyst Pro 2 показывает instant, peak и average спектр, а четыре слота памяти позволяют сравнивать кривые до/после или разные источники. Spectrogram и 3D waterfall показывают развитие звука во времени, что удобно для поиска плавающих резонансов и шумов. Минимальная, максимальная и центральная частоты считываются как параметры, поэтому их можно записать в automation или отправить MIDI CC. Есть настраиваемый slope, freeze и выбор каналов. Плагин не лечит звук, а даёт точную карту того, что происходит в спектре.',
        'iZotope Insight 2, Voxengo SPAN, FabFilter Pro-Q 3, MAAT gKemper',
        'Основной',
        'Для поиска резонанса включите peak-режим и высокое разрешение, затем сравните с average. Для контроля микса используйте наклон −4.5 dB/oct и смотрите общий баланс, а не отдельные пики. Memory slots удобны для сравнения дублей. Не делайте выводов по одному мгновенному кадру.',
        'https://www.bluecataudio.com/Products/Product_FreqAnalystPro/',
    ),
    card(
        'FreqAnalyst Multi 2', CAT_METER, FAM_REFERENCE,
        'До 16 спектральных кривых и Diff-режим для EQ matching',
        'Мастер, стемы, сравнение дублей, гитарные IR и акустика',
        'FreqAnalyst Multi 2 — многоканальная версия анализатора: до 16 кривых одновременно, каждая со своим цветом и памятью. Diff-режим вычитает одну кривую из другой и показывает разницу, поэтому им удобно сравнивать обработанный и исходный сигнал, два микрофона или гитарный кабинет с целевым IR. Spectrogram и 3D waterfall доступны для каждого входа. Кривые можно сохранять и загружать как reference, а параметры анализа — автоматизировать. Это инструмент для точной настройки, а не для украшения интерфейса.',
        'iZotope Insight 2, Voxengo SPAN, MAAT gKemper, Blue Cat FreqAnalyst Pro 2',
        'Основной',
        'Для EQ matching поставьте исходник в канал A, обработку в B и включите Diff. Сглаживайте кривые, иначе разница будет выглядеть страшнее, чем слышна. Для гитарных IR сравнивайте 1/3-октавные тренды, а не узкие пики. Не пытайтесь повторить чужой микс один-в-один: кривая — только ориентир.',
        'https://www.bluecataudio.com/Products/Product_FreqAnalystMulti/',
    ),
    card(
        'StereoScope Pro 2', CAT_METER, FAM_MONITOR,
        'Стереоанализатор с 3D-водопадом, корреляцией и шириной',
        'Мастер, шины, синты, гитары и проверка mono-совместимости',
        'StereoScope Pro 2 показывает стереополе как 3D-водопад: видно, где сосредоточена энергия, как меняется ширина во времени и не уходит ли центр в сторону. Correlation-метр ловит фазовые проблемы, width — реальную ширину, level-метры — баланс каналов. Есть увеличение, freeze и режимы left/right или mid/side. Плагин не расширяет и не сужает звук, а даёт объективную картину до и после обработки. Особенно полезен на синтах, пэдах, гитарных даблах и мастере.',
        'iZotope Insight 2, Waves PAZ Analyzer, Voxengo Stereo Touch, bx_solo',
        'Основной',
        'Смотрите не только correlation, но и распределение энергии: узкий, но стабильный центр лучше широкого хаоса. После любого widener проверьте моно и сравните 3D-картинку. На мастере держите низ ближе к центру. Freeze помогает рассмотреть проблемный момент, не гоняя трек.',
        'https://www.bluecataudio.com/Products/Product_StereoScopePro/',
    ),
    card(
        'StereoScope Multi 2', CAT_METER, FAM_MONITOR,
        'До 16 стереокривых и Diff-режим для сравнения источников',
        'Мастер, стемы, микрофонные пары, синты и проверка обработки',
        'StereoScope Multi 2 расширяет StereoScope Pro до 16 одновременных стереокривых. Можно сравнивать несколько источников, дублей или до/после обработки, а Diff-режим показывает разницу между двумя сигналами. 3D-водопад, correlation и width доступны для каждого канала, цвета настраиваются. Это удобно при сведении больших сессий: сразу видно, какие источники перекрывают центр, а какие разваливают моно. Как и Pro, плагин только измеряет, не меняя звук.',
        'iZotope Insight 2, Waves PAZ Analyzer, Voxengo SPAN, Blue Cat StereoScope Pro 2',
        'Основной',
        'Для микрофонной пары выведите оба канала и смотрите Diff: совпадение по фазе даёт узкую линию, проблемы — размытую картинку. На синтах сравнивайте ширину до и после chorus. Не держите 16 кривых включёнными постоянно: интерфейс становится шумным, а выводы — поспешными.',
        'https://www.bluecataudio.com/Products/Product_StereoScopeMulti/',
    ),
    card(
        'Oscilloscope Multi 2', CAT_METER, FAM_DIAG,
        'Многоканальный осциллограф с trigger, XY-режимом и гистограммами',
        'Барабаны, бас, синты, проверка фазы, клиппинга и динамики',
        'Oscilloscope Multi 2 показывает форму волны в режимах loop, flow и trigger. Trigger стабилизирует картинку на периодическом материале, flow показывает развитие во времени, loop удобен для точного сравнения периодов. XY/Lissajous-режим превращает два канала в фигуру и помогает увидеть фазовые соотношения, а гистограммы показывают распределение уровней. Есть компенсация задержки, freeze и до 16 каналов. Это диагностический инструмент: он не улучшает звук, но объясняет, почему он звучит так, как звучит.',
        'iZotope Insight 2, Voxengo SPAN, Waves PAZ Analyzer, Smexoscope',
        'Основной',
        'На бочке включите trigger по атаке и посмотрите, нет ли перекоса или клиппинга. На басу XY-режим покажет фазовые проблемы между DI и микрофоном. Flow-режим удобен для проверки огибающей компрессора. Не пытайтесь «увидеть» музыкальность: осциллограф отвечает на конкретные технические вопросы.',
        'https://www.bluecataudio.com/Products/Product_OscilloscopeMulti/',
    ),
    card(
        'Remote Control 3', CAT_METER, FAM_WORKFLOW,
        'Виртуальная MIDI-панель с настраиваемой сеткой контролов',
        'Живое выступление, синты, внешние приборы, автоматизация и студия',
        'Remote Control 3 превращает DAW в виртуальную control surface. Сетка настраивается по строкам и столбцам, а каждый виджет может быть knob, fader, button, pad, meter, curve или joystick. Движения контролов отправляются как MIDI CC или automation, а входящие MIDI и automation можно отображать на метрах и графиках. Есть MIDI thru, переименование контролов, 30 скинов и KUIML для собственного интерфейса. Standalone-версия синхронизирует устройства по MIDI Beat Clock и MTC, а через Connector работает по сети. Tone maps позволяют морфить между пресетами внешнего синтезатора.',
        'TouchOSC, Lemur, Native Instruments Reaktor, MIDI Designer Pro',
        'Быстрый workflow',
        'Начните с сетки 4×4 и назначьте четыре самых нужных параметра синтезатора. Используйте относительные CC, если прибор поддерживает, иначе будут скачки. MIDI thru включайте только когда нужно каскадировать сообщения. Для живого сета сохраняйте отдельный preset на песню.',
        'https://www.bluecataudio.com/Products/Product_RemoteControl/',
    ),
    card(
        'PatchWork', CAT_STRIP, FAM_BUS,
        'Виртуальный patchbay: до 64 плагинов в восьми параллельных цепях',
        'Шины, мастер, гитарные риги, живые сеты и сравнение цепей',
        'PatchWork — хост внутри хоста: до 64 плагинов VST, VST3 или AU в восьми параллельных цепях с независимыми уровнями. Можно строить последовательные и параллельные комбинации, сохранять всю цепь как один пресет и переносить между DAW. Восемь pre и восемь post слотов, 30 встроенных эффектов, oversampling и внешний side-chain расширяют маршрутизацию. Standalone-версия работает как живой риг, а сетевой сервер принимает подключения Connector. Есть менеджер пресетов, copy/paste состояния и полная автоматизация.',
        'Waves StudioRack, DDMF MetaPlugin, Blue Cat MB-7 Mixer 2, Unfiltered Audio BYOME',
        'Основной',
        'Не начинайте с 64 слотов: постройте одну последовательную цепь и один параллельный слой. Сохраните её как preset до добавления экзотики. Для параллели выровняйте уровни до включения, иначе громкий слой покажется «лучше». Внешний side-chain включайте только если хост не даёт нужную шину.',
        'https://www.bluecataudio.com/Products/Product_PatchWork/',
    ),
    card(
        'PatchWork Synth', CAT_STRIP, FAM_BUS,
        'Instrument-версия PatchWork с auxiliary-выходами для синтов',
        'Мульти-инструменты, живые сеты, стемы из одного синта и гибридные риги',
        'PatchWork Synth — отдельный плагин, который хост видит как виртуальный инструмент, а не как эффект. Внутри те же восемь параллельных цепей и до 64 слотов, но главное отличие — auxiliary-выходы: многоканальный синтезатор можно разложить на несколько дорожек DAW. Это важно в Pro Tools и других хостах, где effect-версия не получает MIDI или замолкает на тишине. Можно смешивать инструменты и эффекты, играть всеми одновременно с одной клавиатуры и сохранять гибридный риг как пресет. Есть 30 встроенных эффектов, oversampling и standalone-режим.',
        'Blue Cat PatchWork, Waves StudioRack, DDMF MetaPlugin, Native Instruments Kore',
        'Уникальный / специальный',
        'Используйте Synth-версию, если внутри есть виртуальные инструменты. Для мульти-аут синта включите auxiliary-выходы и разведите их по дорожкам. Не грузите instrument и effect в одну цепь без понимания задержки: инструменты часто добавляют latency. Сохраняйте риг до подключения внешних контроллеров.',
        'https://www.bluecataudio.com/Products/Product_PatchWork/',
    ),
    card(
        'Connector', CAT_METER, FAM_WORKFLOW,
        'Виртуальный аудио/MIDI-кабель между приложениями и машинами',
        'DAW-to-DAW, внешние приборы, сетевые сеты и стем-сессии',
        'Connector передаёт аудио и MIDI между экземплярами плагина в одном приложении, на одной машине или по сети. Режимы APP, LOCAL HOST и NETWORK выбираются в интерфейсе, порт и hostname/IP задают адрес. Можно отправлять только audio, только MIDI или оба потока, менять packet size и включать lossless/lossy compression. Send Clock синхронизирует транспорт по MIDI Clock и MTC в режимах Off/Unaltered/Ahead/Roundtrip, а latency compensation сообщает задержку хосту. Поддерживается до 32 каналов, offline render и ASIO-драйвер на Windows.',
        'Vienna Ensemble Pro, Source-Connect, Jack Audio, Audiomovers Listento',
        'Основной',
        'Для двух DAW на одной машине начните с APP-режима и auto packet size. Для сети используйте проводной Ethernet и фиксированный packet size, затем включите latency compensation. Не включайте одновременно Send Clock Ahead и latency compensation: получите двойную компенсацию. Firewall должен разрешать выбранный порт.',
        'https://www.bluecataudio.com/Products/Product_Connector/',
    ),
    card(
        'Fader Hub', CAT_METER, FAM_WORKFLOW,
        'Сетевая микшерная консоль для совместной игры и записи',
        'Репетиции по сети, удалённые сессии, подкасты и многодорожечная запись',
        'Fader Hub — peer-to-peer микшер на технологии LLAN: до восьми музыкантов и 128 каналов, локальные входы, сетевые стримы и master/aux-шины. Каждый участник слышит свой микс, а на мастер можно записывать общий микс и отдельные стемы. Multichannel-режим передаёт индивидуальные входы, а не только стерео-микс, поэтому удалённая сессия превращается в многодорожечную. Есть встроенные компрессор, EQ, gate и reverb, слоты для сторонних плагинов, 40 назначаемых контролов, multicore и компенсация сетевой задержки. Standalone-приложение работает без DAW.',
        'Audiomovers Listento, Source-Connect, Vienna Ensemble Pro, Jamulus',
        'Уникальный / специальный',
        'Для живой игры отключите latency compensation на машинах музыкантов и держите буфер небольшим. Для записи включайте её на машине, которая только принимает. Начните с одного локального входа и одного сетевого стрима, проверьте задержку, затем добавляйте остальных. Записывайте стемы, а не только мастер.',
        'https://www.bluecataudio.com/Products/Product_FaderHub/',
    ),
    card(
        "Plug'n Script", CAT_METER, FAM_WORKFLOW,
        'Скриптовый аудио/MIDI-процессор и конструктор плагинов',
        'Прототипирование, собственные эффекты, MIDI-утилиты и обучение DSP',
        "Plug'n Script — среда для создания собственных аудио- и MIDI-эффектов прямо в DAW. Скрипты пишутся на AngelScript (синтаксис близок к C++/Java/C#) или на нативном C/C++, а JIT-компилятор выполняет их как машинный код. До 48 входных параметров и 32 выходов, полный MIDI и automation, side-chain и auxiliary-выходы. В комплекте десятки готовых скриптов и сотни пресетов: компрессоры, фильтры, генераторы, синтезаторы, MIDI-фильтры. Интерфейс строится автоматически по параметрам скрипта или вручную на KUIML. Готовый результат экспортируется как VST, VST3, AU, AAX или standalone-приложение.",
        'Reaktor, Max/MSP, SuperCollider, Blue Cat Plug\'n Script Synth',
        'Уникальный / специальный',
        'Начните с готового скрипта и меняйте один параметр, а не пишите с нуля. Для первого эксперимента используйте sin synth или простой gain. JIT включайте для тяжёлых алгоритмов, но проверяйте CPU. Экспортированный плагин не содержит редактор скрипта: сохраните исходник отдельно.',
        'https://www.bluecataudio.com/Products/Product_PlugNScript/',
    ),
    card(
        "Plug'n Script Synth", CAT_METER, FAM_WORKFLOW,
        'Instrument-версия Plug\'n Script для синтеза и MIDI-генерации',
        'Собственные синтезаторы, MIDI-инструменты, генераторы и прототипы',
        "Plug'n Script Synth — отдельная instrument-версия того же скриптового движка. Хост видит её как виртуальный инструмент, поэтому она корректно получает MIDI и звучит в хостах, которые не обрабатывают effect-плагин без аудиовхода. Внутри AngelScript и нативный C/C++, JIT, до 48 параметров и 32 выходов, MIDI-вход и automation. Можно писать синтезаторы, генераторы, MIDI-процессоры и гибридные инструменты, а интерфейс строить автоматически или на KUIML. Готовый инструмент экспортируется как VST, VST3, AU, AAX или standalone.",
        "Blue Cat Plug'n Script, Reaktor, Max/MSP, SuperCollider",
        'Уникальный / специальный',
        'Выбирайте Synth-версию, если скрипт генерирует звук по MIDI. Начните с готового sin synth и добавьте один параметр. Для MIDI-эффектов без аудио используйте instrument-версию, чтобы хост не отключал обработку. Сохраняйте исходник и экспортированный плагин отдельно.',
        'https://www.bluecataudio.com/Products/Product_PlugNScript/',
    ),
    card(
        'Late Replies', CAT_DELAY, FAM_DELAY,
        'Творческая delay/reverb-станция: 8 тапов, две петли и эффекты внутри',
        'Вокал, гитара, синты, перкуссия, эмбиент и саунд-дизайн',
        'Late Replies — не обычный delay, а рабочая станция из трёх модулей. Восемь тапов (replies) задают ритмический рисунок, два параллельных feedback-цикла с cross-feed формируют хвост, а внутри каждого тапа и петли можно ставить встроенные или сторонние плагины. Есть 29–30 встроенных эффектов, фильтры, модуляция, ducker с side-chain и brickwall limiter. Base delay синхронизируется с хостом или задаётся в мс, inertia добавляет tape-flutter при смене времени. Easy-режим прячет глубину, full-режим открывает таймлайн, уровни, панораму и фазу каждого тапа. Сотни пресетов и tone maps ускоряют поиск.',
        'Soundtoys EchoBoy, FabFilter Timeless 3, Valhalla Delay, Waves H-Delay',
        'Основной',
        'Начните с easy-режима и одного тапа, затем добавьте второй. Для чистого эха ставьте limiter до экспериментов с feedback. Ducker с side-chain от сухого вокала не даёт хвосту забивать фразу. Inertia не равна времени delay: это скорость перехода, не сам темп.',
        'https://www.bluecataudio.com/Products/Product_LateReplies/',
    ),
    card(
        'Destructor', CAT_SAT, FAM_DRIVE,
        'Модульный distortion и amp-sim с tone maps и IR',
        'Гитара, бас, барабаны, синты, вокал и саунд-дизайн',
        'Destructor — конструктор перегруза из трёх модулей: pre-filter, destruction и post-filter. Shaper-кривая редактируется по точкам, а Smooth, Rectify, Bit Depth, Shape Mix и decimation меняют характер от лампового клиппинга до цифрового разрушения. Gate и компрессор на входе управляют динамикой, два фильтра с IR-загрузкой формируют тон до и после. Tone maps раскладывают сотни пресетов по двум осям и позволяют морфить между ними, не трогая drive. Есть oversampling, side-chain, выходной brickwall limiter и огромная библиотека стилей интерфейса. Это не только гитарный amp-sim: на барабанах и синтах он работает как полноценный sound-design инструмент.',
        'FabFilter Saturn 2, Soundtoys Decapitator, Trash 2, Waves Berzerk',
        'Основной',
        'Для гитары начните с пресета amp и правьте pre/post фильтры, а не drive. Для барабанов ставьте mix 20–40% и включайте oversampling. Tone map не меняет drive: громкость и степень искажения контролируйте отдельно. Всегда ставьте limiter после экспериментальных настроек.',
        'https://www.bluecataudio.com/Products/Product_Destructor/',
    ),
    card(
        'Axiom', CAT_GUITAR, FAM_AMPS,
        'Гитарный rig: два amp-канала, сто эффектов, лупер и хостинг плагинов',
        'Гитара, бас, живые выступления, запись и реампинг',
        'Axiom собирает полный гитарный риг в одном окне: два независимых amp-канала A/B с переключением A, B и A+B, pre/post FX, master-секция и три слота для виртуальных инструментов. Внутри более сотни эффектов, включая Re-Guitar, Destructor, Late Replies и Miaow Wah, тюнер и лупер. Amp-симулятор редактируется в интерфейсе Destructor, поэтому можно строить собственные усилители, а не только выбирать пресеты. Можно хостить сторонние VST/VST3/AU в слотах, играть через standalone-приложение и записывать результат. Brickwall limiter защищает выход, stereo spread управляет шириной, а tone maps помогают искать характер.',
        'Neural DSP Archetype, Line 6 Helix Native, Positive Grid BIAS FX 2, Overloud TH-U',
        'Основной',
        'Начните с одного amp-канала и чистого пресета, затем добавьте pre-FX. Не включайте A+B без проверки фазы и уровня. Сторонние плагины в слотах увеличивают задержку: ставьте их до amp, если играете вживую. Записывайте DI параллельно, чтобы потом переампить.',
        'https://www.bluecataudio.com/Products/Product_Axiom/',
    ),
    card(
        'AcouFiend', CAT_GUITAR, FAM_PEDALS,
        'Симулятор акустического фидбэка и sustainer для гитары',
        'Гитара, бас, синты, эмбиент, дроны и саунд-дизайн',
        'AcouFiend воспроизводит акустический фидбэк электрогитары без громкого усилителя. Плагин слушает высоту и атаку нот, а затем генерирует выбранную гармонику, которая плавно появляется и исчезает. Dry/wet, harmonic, trigger, fade in/out, threshold и чувствительность к атаке и питчу дают полный контроль. Транспозиция от −1 до +1 октавы, выбор интервала или тональности и fine tune позволяют строить гармонии и дроны. Режим sustainer поднимает длительность нот, а virtual bow с dry=0 имитирует e-bow. Ставьте плагин первым в цепи, до amp-симулятора.',
        'EBow, Sustainer pickup, Waves Morphoder, Soundtoys Crystallizer',
        'Уникальный / специальный',
        'Для натурального фидбэка ставьте AcouFiend до усилителя и добавляйте reverb после. Начните с harmonic 1–3, fade in 200–500 ms и threshold ниже уровня тихих нот. Если фидбэк дёргается на бендах, уменьшите pitch sensitivity. Для дрона включите trigger вручную.',
        'https://www.bluecataudio.com/Products/Product_AcouFiend/',
    ),
    card(
        'Re-Guitar', CAT_GUITAR, FAM_PEDALS,
        'Симулятор звукоснимателей, акустики и полого корпуса',
        'Гитара, бас, DI-запись, реампинг и гибридные инструменты',
        'Re-Guitar меняет характер гитары до усилителя: 9 моделей single-coil, 9 humbucker, акустические и piezo-симуляции, а также настраиваемый E-Custom/AC-Custom. Можно выбрать исходный тип звукоснимателя, целевой и подмешать dry ручкой pickup mix. Hollow-body-секция с thickness и amount добавляет резонанс полого корпуса, brightness и gain калибруют уровень. Виртуальные volume/tone pots повторяют поведение гитары. Плагин ставится первым в цепи, до педалей и amp-sim; для точной работы рекомендуется калибровка по реальному инструменту. Это не IR-загрузчик кабинетов, а симулятор самого инструмента.',
        'Positive Grid BIAS Guitar, Waves GTR, Line 6 Helix Native, Neural DSP Archetype',
        'Основной',
        'Сначала откалибруйте: выберите исходный и ближайший целевой звукосниматель, выставьте gain/brightness до совпадения с bypass. Затем добавляйте hollow body. Не ставьте Re-Guitar после distortion: он должен видеть чистый DI. Для акустики используйте piezo как источник и AC-модель как цель.',
        'https://www.bluecataudio.com/Products/Product_ReGuitar/',
    ),
    card(
        'Re-Head', CAT_METER, FAM_MONITOR,
        'Head-response и кроссфид для наушников',
        'Микширование в наушниках, гитарные риги, подкасты и проверка перевода',
        'Re-Head моделирует влияние головы и ушей на звук, чтобы наушники звучали ближе к мониторам. Head response управляет силой эффекта, amount позволяет ослабить или отключить его, binaural сохраняет естественную стереокартину. Width управляет кроссфидом: 100% — полная изоляция ушей, 0% — моно; 70% — типичный старт для стереомикса. ITD/Haas добавляет межушную задержку, head width подстраивает размер головы, flip ears меняет каналы. Есть brightness, встроенный EQ, загрузка компенсационных IR для конкретных наушников и стереовизуализатор из StereoScope Pro. Плагин стоит последним в цепочке прослушивания, а не в миксе.',
        'Waves Nx, Sonarworks SoundID Reference, Goodhertz CanOpener Studio, dSONIQ Realphones',
        'Основной',
        'Начните с width 70%, head response 100%, binaural on. Если звук стал слишком тонким, уменьшите amount, а не крутите EQ. Загружайте IR только для своей модели наушников. Перед экспортом проверьте микс на мониторах: Re-Head меняет только восприятие, не сам файл.',
        'https://www.bluecataudio.com/Products/Product_ReHead/',
    ),
    card(
        'Hot Tuna', CAT_METER, FAM_WORKFLOW,
        'Хроматический тюнер с диапазоном 430–450 Гц и dim/mute',
        'Гитара, бас, акустика, живые выступления и студийная настройка',
        'Hot Tuna — простой хроматический тюнер в формате плагина. Основной дисплей показывает ноту и отклонение, стрелки помогают попасть в строй, а reference frequency регулируется от 430 до 450 Гц для нестандартной калибровки. Dim ослабляет сигнал при включённом тюнере, а на 100% полностью глушит выход — удобно для сцены. Есть отдельный bypass тюнера и настраиваемый интерфейс. Плагин не меняет звук, поэтому его можно держать последним в цепи или на отдельной шине. Для гитары и баса это быстрый способ проверить строй без отдельного hardware-тюнера.',
        'Waves Tune, GSnap, Peterson StroboSoft, TC Electronic Polytune',
        'Быстрый workflow',
        'Поставьте reference 440 Hz, если нет причины для другого. На сцене назначьте dim на педаль или MIDI CC. Для настройки в тишине ставьте dim 100%, но не забывайте выключить тюнер перед записью. Плагин хроматический: для drop-строёв просто играйте нужную ноту.',
        'https://www.bluecataudio.com/Products/Product_HotTuna/',
    ),
    card(
        'Miaow Wah', CAT_MOD, FAM_MOD,
        'Виртуальный wah с 29 моделями, auto/LFO и редактором фильтров',
        'Гитара, бас, клавишные, синты, фанк и саунд-дизайн',
        'Miaow Wah содержит 29 моделей классических гитарных и басовых wah, а также flanger, univibe, phaser и filtered tremolo. Pedal position управляется вручную, автоматизацией или MIDI-педалью. Auto Wah реагирует на атаку: depth, sensitivity, attack и release настраивают движение; LFO-режим даёт rate, depth, swing, sync и phase. Wah editor позволяет рисовать собственные кривые для нижнего и верхнего положения педали и загружать reference-кривые из FreqAnalyst Multi. Есть mix, tone maps и сотни пресетов. Плагин ставится до distortion для классического wah или после amp для синтезаторных фильтров.',
        'Waves Wah, Overloud Wah, Positive Grid BIAS FX 2, Soundtoys FilterFreak',
        'Основной',
        'Для классики начните с модели Cry Baby и manual-режима, position 50%. Для auto wah поставьте sensitivity по атаке, depth 40–60%, release 150–300 ms. LFO-режим синхронизируйте с хостом только для ритмичных эффектов. Редактор кривых — не EQ: он меняет диапазон движения фильтра.',
        'https://www.bluecataudio.com/Products/Product_MiaowWah/',
    ),
    card(
        'PolyVibe', CAT_MOD, FAM_MOD,
        'Vintage vibe с тремя режимами фильтров, swing и стерео',
        'Гитара, клавишные, синты, пэды и гитарная шина',
        'PolyVibe воспроизводит легендарный Uni-Vibe, но добавляет три режима: classic с мягкими notch, reverse с пиками и phase с глубоким фазовым сдвигом. Intensity управляет силой, Freq смещает диапазон, Bandwidth и Separation задают форму и расстояние между фильтрами. Motion переключает движение фильтров на противоположное, а Swing делает LFO-циклы асимметричными. Depth, rate, stereo width, sync и dephase завершают картину. На 200% intensity phase-режим даёт плоский спектр, но глубокий фазовый сдвиг. Плагин работает и как pedal перед amp, и как стерео-модуляция после.',
        'Uni-Vibe, Waves J37, Soundtoys Phaser, Eventide ModFactor',
        'Основной',
        'Для Hendrix-характера: classic, intensity 100%, depth 60–80%, rate 0.8–1.5 Hz. Для стерео-пэдов: phase, stereo 40–60%, rate sync 1/4. Swing не равен rate: он меняет форму цикла. Не ставьте слишком высокий intensity после distortion — фильтр начнёт кричать.',
        'https://www.bluecataudio.com/Products/Product_PolyVibe/',
    ),
    card(
        'Spinal Vibe', CAT_MOD, FAM_MOD,
        'Ротационный спикер с одним–тремя динамиками и Doppler',
        'Гитара, клавишные, орган, пэды и стерео-эффекты',
        'Spinal Vibe моделирует вращающиеся динамики: до трёх спикеров, каждый со своей скоростью, фазой и уровнем. Crossover делит сигнал на полосы, а Tremolo, Doppler и Hi Cut управляют амплитудной модуляцией, доплеровским сдвигом и затуханием верха. Speed переключается между slow и fast, brake мгновенно останавливает вращение, sync привязывает скорость к темпу. Stereo width и phase создают ширину, а advanced-секция настраивает acceleration, deceleration, warp и направление вращения. Плагин ставится после amp или на клавишную шину; для гитары часто нужен mix, чтобы сохранить прямой звук.',
        'Leslie 122, Eventide Rotary Mod, Waves MondoMod, Line 6 Helix Native',
        'Основной',
        'Начните с одного спикера, slow 0.6–1 Hz, fast 6–7 Hz, crossover 800 Hz. Для гитары mix 60–80%, для органа — 100%. Brake удобен в конце фразы, но не заменяет bypass. Stereo width выше 50% легко разваливает центр: проверьте моно.',
        'https://www.bluecataudio.com/Products/Product_SpinalVibe/',
    ),
]

# The two Zynaptiq products are kept in zynaptiq_catalog.py so the vendor layer
# stays in one place. BLUECAT_USES is consumed by build_plugin_navigator.py.
BLUECAT_USES = {
    'Dynamics 4': [
        ('Lead Vocal', 'Компрессия / уровень'),
        ('Bass Guitar', 'Компрессия / уровень'),
        ('Drum Bus', 'Компрессия / уровень'),
        ('Mix Bus / Stereo Bus', 'Компрессия / уровень'),
    ],
    'Protector 2': [
        ('Mix Bus / Stereo Bus', 'Limiter / clipper'),
        ('Premaster / Mastering', 'Limiter / clipper'),
        ('Drum Bus', 'Limiter / clipper'),
        ('Speech / Podcast / Dialog', 'Limiter / clipper'),
    ],
    'MB-5 Dynamix 2': [
        ('Drum Bus', 'Компрессия / уровень'),
        ('Mix Bus / Stereo Bus', 'Компрессия / уровень'),
        ('Bass Guitar', 'Компрессия / уровень'),
        ('Premaster / Mastering', 'Компрессия / уровень'),
    ],
    'MB-7 Mixer 2': [
        ('Drum Bus', 'Channel strip / macro'),
        ('Instrument Stem', 'Channel strip / macro'),
        ('Bass Guitar', 'Channel strip / macro'),
        ('Lead Vocal', 'Channel strip / macro'),
    ],
    'Liny EQ 5': [
        ('Mix Bus / Stereo Bus', 'EQ / тон'),
        ('Premaster / Mastering', 'EQ / тон'),
        ('Lead Vocal', 'EQ / тон'),
        ('Instrument Stem', 'EQ / тон'),
    ],
    'DP Meter Pro 4': [
        ('Mix Bus / Stereo Bus', 'Контроль / анализ'),
        ('Premaster / Mastering', 'Контроль / анализ'),
        ('Speech / Podcast / Dialog', 'Контроль / анализ'),
        ('Lead Vocal', 'Компрессия / уровень'),
    ],
    'FreqAnalyst Pro 2': [
        ('Mix Bus / Stereo Bus', 'Контроль / анализ'),
        ('Premaster / Mastering', 'Контроль / анализ'),
        ('Speech / Podcast / Dialog', 'Контроль / анализ'),
        ('Instrument Stem', 'EQ / тон'),
    ],
    'FreqAnalyst Multi 2': [
        ('Mix Bus / Stereo Bus', 'Контроль / анализ'),
        ('Premaster / Mastering', 'Контроль / анализ'),
        ('Drum Bus', 'EQ / тон'),
        ('Instrument Stem', 'EQ / тон'),
    ],
    'StereoScope Pro 2': [
        ('Mix Bus / Stereo Bus', 'Контроль / анализ'),
        ('Premaster / Mastering', 'Контроль / анализ'),
        ('Synth / Keys Bus', 'Фаза / стерео'),
        ('Speech / Podcast / Dialog', 'Контроль / анализ'),
    ],
    'StereoScope Multi 2': [
        ('Mix Bus / Stereo Bus', 'Контроль / анализ'),
        ('Premaster / Mastering', 'Контроль / анализ'),
        ('Synth / Keys Bus', 'Фаза / стерео'),
        ('Pads / Textures', 'Модуляция / ширина'),
    ],
    'Oscilloscope Multi 2': [
        ('Mix Bus / Stereo Bus', 'Контроль / анализ'),
        ('Premaster / Mastering', 'Контроль / анализ'),
        ('Бочка / Kick', 'Транзиенты'),
        ('Synth Lead / Pluck / Arp', 'Сатурация / цвет'),
    ],
    'Remote Control 3': [
        ('Lead Vocal', 'Channel strip / macro'),
        ('Guitar Bus', 'Channel strip / macro'),
        ('Synth Lead / Pluck / Arp', 'Модуляция / ширина'),
        ('FX / Transitions / Sound Design', 'Creative FX'),
    ],
    'PatchWork': [
        ('Mix Bus / Stereo Bus', 'Контроль / анализ'),
        ('Lead Vocal', 'Channel strip / macro'),
        ('Electric Guitar', 'Amp / cabinet / pedal'),
        ('FX / Transitions / Sound Design', 'Creative FX'),
    ],
    'PatchWork Synth': [
        ('Synth Lead / Pluck / Arp', 'Модуляция / ширина'),
        ('Pads / Textures', 'Модуляция / ширина'),
        ('Samples / Loops', 'Channel strip / macro'),
        ('FX / Transitions / Sound Design', 'Creative FX'),
    ],
    'Connector': [
        ('Mix Bus / Stereo Bus', 'Контроль / анализ'),
        ('Instrument Stem', 'Channel strip / macro'),
        ('FX / Transitions / Sound Design', 'Creative FX'),
        ('Speech / Podcast / Dialog', 'Контроль / анализ'),
    ],
    'Fader Hub': [
        ('Lead Vocal', 'Channel strip / macro'),
        ('Electric Guitar', 'Amp / cabinet / pedal'),
        ('Mix Bus / Stereo Bus', 'Контроль / анализ'),
        ('Speech / Podcast / Dialog', 'Контроль / анализ'),
    ],
    "Plug'n Script": [
        ('FX / Transitions / Sound Design', 'Creative FX'),
        ('Mix Bus / Stereo Bus', 'Контроль / анализ'),
        ('Drum Bus', 'Сатурация / цвет'),
        ('Synth Lead / Pluck / Arp', 'Модуляция / ширина'),
    ],
    "Plug'n Script Synth": [
        ('Synth Lead / Pluck / Arp', 'Модуляция / ширина'),
        ('Pads / Textures', 'Модуляция / ширина'),
        ('Samples / Loops', 'Channel strip / macro'),
        ('FX / Transitions / Sound Design', 'Creative FX'),
    ],
    'Late Replies': [
        ('Lead Vocal', 'Delay / echo'),
        ('Electric Guitar', 'Delay / echo'),
        ('Synth Lead / Pluck / Arp', 'Delay / echo'),
        ('FX / Transitions / Sound Design', 'Creative FX'),
    ],
    'Destructor': [
        ('Bass Guitar', 'Сатурация / цвет'),
        ('Drum Bus', 'Сатурация / цвет'),
        ('Electric Guitar', 'Amp / cabinet / pedal'),
        ('Synth Bass', 'Сатурация / цвет'),
    ],
    'Axiom': [
        ('Electric Guitar', 'Amp / cabinet / pedal'),
        ('Bass Guitar', 'Amp / cabinet / pedal'),
        ('Acoustic Guitar', 'Creative FX'),
        ('Guitar Bus', 'Channel strip / macro'),
    ],
    'AcouFiend': [
        ('Electric Guitar', 'Amp / cabinet / pedal'),
        ('Acoustic Guitar', 'Creative FX'),
        ('Synth Lead / Pluck / Arp', 'Модуляция / ширина'),
        ('FX / Transitions / Sound Design', 'Creative FX'),
    ],
    'Re-Guitar': [
        ('Electric Guitar', 'Amp / cabinet / pedal'),
        ('Bass Guitar', 'Amp / cabinet / pedal'),
        ('Guitar Bus', 'EQ / тон'),
        ('Acoustic Guitar', 'EQ / тон'),
    ],
    'Re-Head': [
        ('Mix Bus / Stereo Bus', 'Контроль / анализ'),
        ('Premaster / Mastering', 'Контроль / анализ'),
        ('Speech / Podcast / Dialog', 'Контроль / анализ'),
        ('Electric Guitar', 'Amp / cabinet / pedal'),
    ],
    'Hot Tuna': [
        ('Electric Guitar', 'Amp / cabinet / pedal'),
        ('Bass Guitar', 'Amp / cabinet / pedal'),
        ('Acoustic Guitar', 'EQ / тон'),
        ('Lead Vocal', 'Тюнинг / pitch'),
    ],
    'Miaow Wah': [
        ('Electric Guitar', 'Amp / cabinet / pedal'),
        ('Bass Guitar', 'Amp / cabinet / pedal'),
        ('Electric Piano / Keys / Organ', 'Модуляция / ширина'),
        ('Synth Lead / Pluck / Arp', 'Модуляция / ширина'),
    ],
    'PolyVibe': [
        ('Electric Guitar', 'Amp / cabinet / pedal'),
        ('Electric Piano / Keys / Organ', 'Модуляция / ширина'),
        ('Synth Lead / Pluck / Arp', 'Модуляция / ширина'),
        ('Guitar Bus', 'Сатурация / цвет'),
    ],
    'Spinal Vibe': [
        ('Electric Guitar', 'Amp / cabinet / pedal'),
        ('Electric Piano / Keys / Organ', 'Модуляция / ширина'),
        ('Pads / Textures', 'Модуляция / ширина'),
        ('Acoustic Guitar', 'Модуляция / ширина'),
    ],
}
