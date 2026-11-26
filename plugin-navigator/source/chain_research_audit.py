"""Web-research audit metadata and conservative routing normalization for chains.

The URLs are authoritative educational material from manufacturers and
Sound On Sound. The app embeds the principles and links for offline reference;
settings remain starting points that must be auditioned on the user's audio.
"""
from collections import defaultdict

RESEARCH_SOURCES = [
    {'id':'signal-order','title':'Signal chain: order of operations','publisher':'iZotope','url':'https://www.izotope.com/community/blog/signal-chain-order-of-operations','principle':'Plugin order changes the result. Corrective EQ before compression is conventional, but the best order depends on the source and purpose.'},
    {'id':'eq-compression','title':'Which Comes First: EQ or Compressor?','publisher':'iZotope','url':'https://www.izotope.com/en/learn/eq-before-or-after-compression.html','principle':'Technical cleanup EQ before compression prevents unwanted energy from driving the detector; creative EQ may follow compression.'},
    {'id':'send-return','title':'How To Use Reverb Like A Pro: 1','publisher':'Sound On Sound','url':'https://www.soundonsound.com/techniques/how-use-reverb-pro-1','principle':'Shared reverb/delay normally uses a post-fader send and a 100% wet return.'},
    {'id':'send-routing','title':'Using Aux Sends & Returns','publisher':'Sound On Sound','url':'https://www.soundonsound.com/techniques/using-aux-sends-returns','principle':'Aux returns allow independent filtering and processing; parallel compression blends a heavily processed return with the dry signal.'},
    {'id':'reverb-filter','title':'How To Optimise Your Reverb Treatments','publisher':'Sound On Sound','url':'https://www.soundonsound.com/techniques/how-optimise-your-reverb-treatments','principle':'Filter reverb returns to reduce low/low-mid mud; ducking and de-essing can preserve clarity.'},
    {'id':'compression-controls','title':'Basic compressor controls','publisher':'FabFilter','url':'https://www.fabfilter.com/learn/compression/basic-compressor-controls','principle':'Attack and release must follow the transient and groove; too-fast attack removes impact and too-slow release may not recover.'},
    {'id':'sidechain','title':'Side chain compression','publisher':'FabFilter','url':'https://www.fabfilter.com/learn/compression/side-chain-compression','principle':'Kick-triggered bass ducking is valid; detector filtering improves targeting, while overly fast processing can distort bass-rich signals.'},
    {'id':'kick-bass','title':'How to Mix Kick and Bass to Perfection','publisher':'Waves','url':'https://www.waves.com/how-to-mix-kick-bass-perfection','principle':'Balance and tuning come first; use complementary EQ, restrained sidechain compression, saturation for translation, and low-end referencing.'},
    {'id':'kick-808','title':'Mix 808 and Kick Like a Hip Hop Pro','publisher':'Waves','url':'https://www.waves.com/mix-808-and-kick-like-a-pro','principle':'Assign kick and 808 distinct roles; frequency-selective external sidechain can duck only the conflicting 808 band.'},
    {'id':'drum-compression','title':'Ultimate Drum Compression Guide','publisher':'iZotope','url':'https://www.izotope.com/en/learn/drum-compression.html','principle':'Compression is optional on revealing overheads, room crush is a character choice, and parallel compression can add punch while retaining dry transients.'},
    {'id':'drum-phase','title':'2 Approaches to Mixing Live Drums','publisher':'iZotope','url':'https://izotope.com/en/learn/2-approaches-to-mixing-live-drums','principle':'Check polarity/phase relationships before detailed processing; judge spot mics, overheads and rooms as one kit.'},
    {'id':'parallel','title':'6 parallel compression mistakes in mixing','publisher':'iZotope','url':'https://www.izotope.com/en/learn/parallel-compression-mistakes','principle':'Parallel processing must be level-matched and checked for phase/timing, unwanted frequency reinforcement and groove changes.'},
    {'id':'vocal-chain','title':'Crafting a basic vocal chain','publisher':'iZotope','url':'https://www.izotope.com/en/learn/crafting-a-basic-vocal-chain','principle':'A conservative vocal path uses corrective EQ, compression, de-essing as needed, then delay/reverb; order remains source-dependent.'},
    {'id':'melodyne-workflow','title':'Transferring audio and ARA workflow','publisher':'Celemony','url':'https://helpcenter.celemony.com/M5/doc/melodyneEssential5/en/M5tour_TransferARA?env=live','principle':'Melodyne should receive the cleanest dry signal possible through ARA or Transfer and normally precede EQ, compression, reverb and other insert effects.'},
    {'id':'vocal-reverb','title':'Essential tips for using reverb on vocals','publisher':'iZotope','url':'https://izotope.com/en/learn/essential-tips-for-using-reverb-on-vocals','principle':'Use a 100% wet aux, choose pre-delay/decay for clarity and tempo, and EQ frequencies that mask the dry vocal.'},
    {'id':'backing-vocals','title':'How to produce background vocals that complement a lead','publisher':'iZotope','url':'https://www.izotope.com/en/learn/background-vocals.html','principle':'De-ess stacked vocals, unmask the lead, use panning/depth effects, and compress the background group only as much as its role needs.'},
    {'id':'guitar','title':'Understanding guitar compression: a beginner’s guide','publisher':'iZotope','url':'https://www.izotope.com/en/learn/guitar-compression','principle':'A useful starting order is subtractive EQ, compression, then creative tone shaping; exceptions should be chosen by listening.'},
    {'id':'piano','title':'How to mix piano','publisher':'iZotope','url':'https://izotope.com/en/learn/how-to-mix-piano','principle':'Use broad EQ and as little processing as possible; align multi-mic recordings and compress subtly.'},
    {'id':'acoustic-eq','title':'Choosing the right EQ for your mix','publisher':'iZotope','url':'https://izotope.com/en/learn/choosing-the-right-eq','principle':'Acoustic guitars, pianos and strings expose over-EQ easily, so subtle broad moves are safer than aggressive surgery.'},
    {'id':'pads','title':'5 Tips for Mixing Pads','publisher':'iZotope','url':'https://www.izotope.com/en/learn/5-tips-for-mixing-pads','principle':'Pads often arrive too wide and wet; remove low-end buildup from both source and effects and narrow when clarity requires it.'},
    {'id':'podcast','title':'How to Edit Podcasts','publisher':'iZotope','url':'https://www.izotope.com/community/blog/how-to-edit-podcasts','principle':'Repair noise first, then apply corrective/dynamic EQ, de-essing and compression; final loudness processing follows track cleanup.'},
    {'id':'orchestral','title':'How do I compress my orchestral recordings?','publisher':'Sound On Sound','url':'https://www.soundonsound.com/sound-advice/q-how-do-compress-my-orchestral-recordings','principle':'Preserve orchestral dynamics; use automation or very gentle compression and avoid pumping.'},
    {'id':'orchestral-samples','title':'How should I treat my sample-library orchestral parts?','publisher':'Sound On Sound','url':'https://www.soundonsound.com/sound-advice/q-how-should-treat-my-sample-library-orchestral-parts','principle':'Sample-library parts may need contextual EQ/compression, and filtered shared reverb can reduce clutter.'},
    {'id':'mix-bus','title':'Essential tips for mix bus processing','publisher':'iZotope','url':'https://www.izotope.com/en/learn/tips-for-mix-bus-processing','principle':'EQ, compression and saturation are typical but should be subtle; do not rely on a limiter to repair mix peaks.'},
    {'id':'mix-bus-compression','title':'Mix Bus Compression 101','publisher':'iZotope','url':'https://www.izotope.com/community/blog/mix-bus-compression','principle':'Use conservative ratio and gain reduction, time release to the track, consider sidechain HPF, and always level-match.'},
    {'id':'mastering','title':'What is an ideal mastering signal chain?','publisher':'iZotope','url':'https://www.izotope.com/en/learn/what-is-an-ideal-mastering-signal-chain.html','principle':'Listen and plan first, perform corrective work before sweetening as needed, and use the fewest stages that solve the problem.'},
    {'id':'limiter','title':'Getting to know brickwall limiters','publisher':'iZotope','url':'https://www.izotope.com/community/blog/brickwall-limiters','principle':'A brickwall limiter normally ends mastering processing; True Peak is a delivery-dependent choice and limiting should be judged for transient damage.'},
    {'id':'clipper-limiter','title':'Mastering chain order: clipper, limiter, meters','publisher':'Audiospectra','url':'https://audiospectra.net/mastering-chain-order/','principle':'The clipper shaves peaks before the limiter, and the limiter is always last: only meters may follow it, otherwise peaks leave above the ceiling again.'},
    {'id':'deess-order','title':'What is de-essing? The dos and don’ts of using a de-esser','publisher':'iZotope','url':'https://izotope.com/community/blog/the-dos-and-donts-of-de-essing','principle':'A de-esser before the compressor, after it, at the end of the chain, or as two gentle passes are all valid; the choice depends on what lifts the sibilance.'},
]


def _source_keys(source):
    s=source.casefold()
    keys=[]
    if any(x in s for x in ['kick','bass','808','sub']): keys += ['kick-bass','sidechain']
    if '808' in s or 'sub bass' in s: keys += ['kick-808']
    if any(x in s for x in ['kick','snare','tom','drum','overhead','room microphone','hi-hat','cymbal','percussion']): keys += ['drum-phase','drum-compression']
    if 'lead vocal' in s: keys += ['melodyne-workflow','vocal-chain','vocal-reverb']
    if 'backing' in s: keys += ['melodyne-workflow','backing-vocals','vocal-chain']
    elif 'vocal bus' in s: keys += ['backing-vocals','vocal-chain']
    if any(x in s for x in ['speech','podcast','dialog']): keys += ['podcast']
    if 'guitar' in s: keys += ['guitar']
    if 'piano' in s: keys += ['piano','acoustic-eq']
    if any(x in s for x in ['strings','brass','woodwind','orchestral']): keys += ['orchestral','orchestral-samples','acoustic-eq']
    if any(x in s for x in ['pad','synth','keys']): keys += ['pads']
    if any(x in s for x in ['bus','stem']): keys += ['mix-bus','mix-bus-compression']
    if any(x in s for x in ['premaster','mastering']): keys += ['mastering','limiter']
    return keys


STEP_GUIDANCE = {
    'Шумодав / denoise': ('Убирает шум, комнату, дыхание и гул до того, как компрессия поднимет их вместе с сигналом.', 'Шум слышен в паузах или мешает следующей динамической обработке.', 'Исходник уже чистый либо появляются водянистые и металлические призвуки.', 'Паузы, хвосты, согласные и естественность тишины.'),
    'Де-эссер / sibilance': ('Ослабляет шипящие «с», «ш» и «ц», которые вылезают после подъёма верха.', 'Шипящие громче остальных звуков или мешают слушать на ярких системах.', 'Согласные пропали либо появилась шепелявость.', 'Слова целиком, согласные и естественность речи.'),
    'Убрать резкость / de-harsh': ('Успокаивает жёсткую середину и «песок» примерно на 2–6 кГц.', 'Вокал, гитары или тарелки режут слух при в целом верном балансе.', 'Звук стал глухим и потерял характер.', 'Атака, согласные и разборчивость в полном миксе.'),
    'Тюнинг / pitch': ('Правит высоту и время отдельных нот, сохраняя удачные части исполнения.', 'Слышны конкретные неточные ноты или сбитое время.', 'Коррекция стирает вибрато и естественные переходы.', 'Интонация, вибрато, согласные и окончания нот.'),
    'Фаза / стерео': ('Согласует полярность, время и фазу нескольких микрофонов или слоёв и проверяет устойчивость стерео.', 'Есть несколько микрофонов или слоёв одного события либо слышно вычитание.', 'Один чистый моно-источник или изменение не улучшает тело и атаку в моно.', 'Низ, центр, атака и совместимость с моно.'),
    'Gate / expander': ('Ослабляет пролезание соседних инструментов, шум и слишком длинный хвост между полезными событиями.', 'Ближний микрофон ловит лишнее или хвост мешает груву.', 'Чистый сэмпл, полезная атмосфера комнаты или пропадают тихие удары.', 'Начало удара, тихие события, сустейн и дребезг на закрытии.'),
    'EQ / тон': ('Исправляет слышимый частотный конфликт или задаёт аккуратный тональный баланс.', 'Есть гул, резонанс, маскировка или осознанная задача по тону.', 'Правка основана только на анализаторе либо источник уже занимает нужное место.', 'Тон в полном миксе, запас громкости и реакция следующего компрессора.'),
    'Channel strip / macro': ('Объединяет несколько базовых этапов для быстрого связного результата.', 'Нужен быстрый рабочий ход и понятна задача каждого включённого модуля.', 'Отдельные проблемы требуют точной починки либо макрос дублирует уже работающие этапы.', 'Вход, вклад каждого модуля и выход при сравнении с одинаковой громкостью.'),
    'Компрессия / уровень': ('Управляет огибающей и уровнем либо добавляет удар, плотность или склейку.', 'Динамика нестабильна или нужен определённый характер огибающей.', 'Уровень уже стабилен либо компрессия съедает удар, грув и естественную динамику.', 'Степень сжатия, атака, восстановление до следующего события, дыхание и шум.'),
    'Транзиенты': ('Меняет соотношение атаки и сустейна без обязательной компрессии всего диапазона.', 'Нужно больше или меньше атаки, тела, комнаты или длины хвоста.', 'Огибающая уже правильная либо усиливаются щелчки, пролезание и низ.', 'Пиковый уровень, атака, тело и хвост в полном миксе.'),
    'Низ / фундамент': ('Собирает основной тон или добавляет слышимые гармоники, чтобы низ читался.', 'Низу не хватает определённости после баланса и проверки фазы.', 'Проблема от аранжировки или фазы либо растёт грязь и расход запаса громкости.', 'Нота, разделение бочки и баса, моно и маленькие колонки.'),
    'Сатурация / цвет': ('Добавляет гармоники, плотность, мягкое округление пиков или выраженный характер.', 'Нужны цвет, присутствие или читаемость на небольших системах.', 'Источник уже достаточно плотный либо накапливаются жёсткость и грязь в нижней середине.', 'Тон при сравнении с одинаковой громкостью, атака, шипящие и низ.'),
    'Amp / cabinet / pedal': ('Формирует тон усилителя, кабинета и педалей и основную артикуляцию DI-сигнала.', 'Исходник идёт как DI или нужен намеренный характер усилителя.', 'Уже записан готовый тон усилителя либо этап дублирует другой тракт.', 'Согласование входа, гейн, кабинет и импульс, шипение и конфликт с басом и вокалом.'),
    'Модуляция / ширина': ('Добавляет движение, удвоение или стерео-ширину за счёт разницы по времени, высоте и уровню.', 'Нужна ширина или движение, а центр без эффекта остаётся устойчивым.', 'В моно теряется источник, ухудшается корреляция или нестабилен низ.', 'Центр, совместимость с моно, нижний диапазон и воспринимаемая громкость.'),
    'Delay / echo': ('Создаёт короткое эхо, ритмичные повторы, глубину или автоматизированные вбросы.', 'Аранжировке нужны повторы или глубина, которые не закрывают новые события.', 'Задержка размывает грув и дикцию или заполняет ненужные паузы.', 'Пики обратной связи, темп, фильтрация возврата и окончания фраз.'),
    'Reverb / пространство': ('Создаёт перспективу, общее помещение или характерный хвост на отдельном возврате.', 'Источнику нужна глубина и связь с пространством.', 'Запись уже содержит нужную атмосферу либо теряется разборчивость.', 'Предзадержка, затухание, грязь, дикция и смена аккордов.'),
    'Creative FX': ('Создаёт отдельное слышимое превращение, фактуру или переход.', 'Творческий результат — часть аранжировки, а сухой источник сохранён.', 'Эффект отвлекает, непредсказуем по уровню или не выживает в моно и на рендере.', 'Обратная связь, пики, повторяемость и место эффекта в аранжировке.'),
    'Limiter / clipper': ('Срезает редкие пики или задаёт финальный потолок громкости для сдачи.', 'Пики мешают запасу громкости либо это последний этап мастеринга.', 'Используется вместо правки баланса и динамики или заметно портит атаку.', 'Снятый сигнал (разница), тарелки, согласные, малый барабан и истинный пик.'),
    'Контроль / анализ': ('Проверяет громкость, пики, спектр, стерео и референсы, не меняя экспорт.', 'Нужна техническая или сравнительная проверка.', 'Финальную проверку не пропускать; приборы контроля не печатать в экспорт.', 'Громкость по LUFS, истинный пик, моно, корреляция и референсы с выровненной громкостью.'),
}


def _step_meta(chain, step):
    purpose,condition,skip,listen=STEP_GUIDANCE.get(step['task'],('Выполняет указанную задачу обработки.','Есть слышимая задача.','Этап не улучшает материал.','Сравнение в контексте. Задача слышна? Обработка не портит звук?'))
    goal=(chain.get('style','')+' '+chain.get('goal','')).casefold()
    creative_chain=any(x in goal for x in ['creative','character','dark','lo-fi','ambient','crush','cinematic'])
    conditional_tasks={'Шумодав / denoise','Де-эссер / sibilance','Убрать резкость / de-harsh','Тюнинг / pitch','Фаза / стерео','Gate / expander','Транзиенты','Низ / фундамент','Модуляция / ширина','Delay / echo','Reverb / пространство','Creative FX'}
    if step['lane']=='monitor': necessity,label='monitor','КОНТРОЛЬ — НЕ В ЭКСПОРТ'
    elif creative_chain and step['task'] in {'Сатурация / цвет','Модуляция / ширина','Delay / echo','Reverb / пространство','Creative FX'}: necessity,label='creative','CREATIVE — ПРОСЛУШАТЬ'
    elif step['task'] in conditional_tasks or (step['task']=='Limiter / clipper' and chain['source']!='Premaster / Mastering'):
        necessity,label='conditional','ЕСЛИ ТРЕБУЕТСЯ'
    else: necessity,label='start','БАЗОВЫЙ СТАРТ — НЕ ОБЯЗАТЕЛЬНО'
    if step['task']=='Limiter / clipper' and chain['source']=='Premaster / Mastering':
        audible=[x for x in chain['steps'] if x['lane']!='monitor']
        if audible and step is audible[-1]: necessity,label='start','ФИНАЛЬНЫЙ ЛИМИТЕР'
        else: necessity,label='conditional','ЕСЛИ ТРЕБУЕТСЯ — РАБОТА С ПИКАМИ'
    if step['name']=='Celemony Melodyne':
        necessity,label='conditional','ЕСЛИ НУЖНА ПРАВКА ВЫСОТЫ'
        purpose='Правит высоту и время отдельных нот до основной обработки, сохраняя удачные части исполнения.'
        condition='После склейки дублей слышны конкретные неточные ноты, сбитое время или неровные переходы.'
        skip='Исполнение уже музыкально точное либо коррекция начинает стирать фразировку, вибрато и естественные переходы.'
        listen='Интонация, время, согласные, вибрато и окончания нот без роботизированных и фазовых призвуков.'
    return {'necessity':necessity,'necessityLabel':label,'purpose':purpose,'condition':condition,'skipWhen':skip,'listenFor':listen,'how':step.get('settings','')}


def _preflight(chain):
    s=chain['source'].casefold();items=['Сначала выставить баланс и уровень входа и сформулировать одну слышимую задачу для каждого этапа.']
    if any(x in s for x in ['kick','snare','tom','overhead','room microphone','drum']):
        items.append('Если микрофонов или слоёв несколько — проверить полярность, совмещение по времени и моно до гейта, эквалайзера и компрессии.')
    if any(x in s for x in ['bass','808','sub']): items.append('Проверить роль бочки и баса, настройку, фазу и запас громкости до сайдчейна или усиления низа.')
    if any(x in s for x in ['vocal','speech','podcast','dialog']): items.append('Выровнять громкость клипов и убрать явные щелчки и шум до динамики; дыхание оставить естественным — по задаче.')
    if 'vocal' in s: items.append('Завершить склейку дублей; если нужна правка высоты, Melodyne через ARA получает чистый сухой сигнал и идёт до эквалайзера, компрессии, де-эссинга и эффектов времени.')
    if any(x in s for x in ['piano','acoustic','strings','brass','woodwind','orchestral']): items.append('Сначала оценить естественную динамику и глубину; широкие и мягкие движения предпочтительнее правок по анализатору.')
    if chain['source']=='Mix Bus / Stereo Bus': items.append('Собрать статический баланс и запас громкости до обработки шин; сохранить чистый премастер без среза пиков.')
    if chain['source']=='Premaster / Mastering': items.append('Сначала прослушать весь микс, записать замечания и определить формат сдачи; лимитер оставить последним слышимым этапом.')
    return items


def _rebuild_route(chain):
    parts=[]
    source_steps=[s['name'] for s in chain['steps'] if s['lane']=='source']
    inserts=[s['name'] for s in chain['steps'] if s['lane']=='insert']
    monitors=[s['name'] for s in chain['steps'] if s['lane']=='monitor']
    if source_steps: parts.append('Source: '+' → '.join(source_steps))
    if inserts: parts.append('Inserts: '+' → '.join(inserts))
    buses=defaultdict(list)
    order=[]
    for step in chain['steps']:
        if step['lane']!='send': continue
        bus=step.get('bus') or 'Send A'
        if bus not in buses: order.append(bus)
        buses[bus].append(step['name'])
    for bus in order: parts.append(bus+': '+' → '.join(buses[bus]))
    if monitors: parts.append('Monitoring: '+' → '.join(monitors))
    chain['chain']=' | '.join(parts)


def audit_chains(chains):
    source_ids={x['id'] for x in RESEARCH_SOURCES}
    for chain in chains:
        changes=[]
        goal=(chain.get('style','')+' '+chain.get('goal','')).casefold()
        sends=[s for s in chain['steps'] if s['lane']=='send']
        parallel='parallel' in goal
        if parallel and sends:
            for step in sends:
                if step.get('bus')!='Parallel A': changes.append('Параллельные обработчики сведены в один последовательный возврат.')
                step['bus']='Parallel A'
                if 'parallel return' not in step.get('settings','').casefold():
                    step['settings']=(step.get('settings','').rstrip(' .')+'; последовательно на том же возврате Parallel A.').strip('; ')
        else:
            send_n=0
            for step in sends:
                _bus=step.get('bus') or ''
                if _bus.startswith('Send ') and len(_bus)==6:
                    send_n=max(send_n, ord(_bus[-1])-64)
                else:
                    send_n+=1;step['bus']=f'Send {chr(64+send_n)}'

        for step in chain['steps']:
            text=step.get('settings','')
            low=text.casefold()
            if step['lane']=='send' and step['task'] in {'Delay / echo','Reverb / пространство'}:
                additions=[]
                if '100% wet' not in low and '100% обработанного' not in low: additions.append('возврат 100% обработанного')
                if 'post-fader' not in low and 'посыл после фейдера' not in low and 'после фейдера' not in low:
                    additions.append('обычно посыл после фейдера')
                if additions:
                    step['settings']=text.rstrip(' .')+'; '+', '.join(additions)+'.';changes.append('Маршрут эффектов времени приведён к посылу после фейдера и 100% эффекта.')
            if step['lane']=='monitor' and 'не экспорт' not in low:
                step['settings']=text.rstrip(' .')+'; не экспорт — контроль после финальной обработки.';changes.append('Исключение контроля из экспорта прописано в стартовых настройках.')
            if step['task']=='Фаза / стерео' and 'только' not in low and 'несколь' not in low:
                step['settings']=text.rstrip(' .')+'; применять только при нескольких микрофонах или слоях и подтвердить в моно.';changes.append('Этап фазы помечен как условный.')
        if chain['source']=='Mix Bus / Stereo Bus':
            for step in chain['steps']:
                if step['task']=='Limiter / clipper' and 'optional' not in step['settings'].casefold() and 'не замен' not in step['settings'].casefold():
                    step['settings']=step['settings'].rstrip(' .')+'; срез пиков необязателен, сохранить чистый премастер с запасом громкости.';changes.append('Срез пиков на шине микса помечен как необязательный.')

        keys=['signal-order','eq-compression','compression-controls']+_source_keys(chain['source'])
        if sends: keys += ['send-return','send-routing','reverb-filter']
        if parallel: keys += ['parallel']
        if any('sidechain' in s.get('settings','').casefold() or s.get('sidechain') for s in chain['steps']): keys += ['sidechain']
        if chain['source'] in {'Premaster / Mastering','Mix Bus / Stereo Bus'}: keys += ['clipper-limiter']
        if any(x in chain['source'].casefold() for x in ['vocal','speech','podcast','dialog']): keys += ['deess-order']
        keys=list(dict.fromkeys(k for k in keys if k in source_ids))

        checks=['Удалить любой этап, который не решает слышимую задачу; сравнивать при одинаковой громкости.']
        if sends: checks.append('Проверить возврат эффекта отдельно: фильтры, пиковый уровень, работу после фейдера и режим «только эффект» у задержки и реверберации.')
        if parallel: checks.append('Проверить компенсацию задержки и фазу и не принимать прибавку громкости за улучшение.')
        if any(x in chain['source'].casefold() for x in ['kick','bass','808','sub']): checks.append('Сначала баланс, настройка и фаза, затем эквалайзер или сайдчейн; проверить низ в моно и на маленькой системе.')
        if any(x in chain['source'].casefold() for x in ['vocal','speech','podcast','dialog']): checks.append('Проверить дыхание, шипящие и разборчивость после компрессии и яркого эквалайзера.')
        if any(x in chain['source'].casefold() for x in ['orchestral','strings','brass','woodwind','piano','acoustic']): checks.append('Сохранить естественную динамику и тембр; широкие и мягкие правки предпочтительнее обработки по анализатору.')
        if chain['source']=='Mix Bus / Stereo Bus': checks.append('Не использовать клиппер и лимитер как замену правке пиков внутри микса; сохранить чистый премастер.')
        if chain['source']=='Premaster / Mastering': checks.append('Лимитер должен завершать слышимую цепочку обработки; измерители и референсы стоят только после него, в контроле.')

        chain['preflight']=_preflight(chain)
        for step in chain['steps']:
            meta=_step_meta(chain,step)
            if len(step.get('settings','').strip())<70:
                base=step.get('settings','').rstrip(' .')
                step['settings']=f"{base}. Контроль: {meta['listenFor']} Пропустить/ослабить, если: {meta['skipWhen']}"
                meta['how']=step['settings']
            step.update(meta)
        creative=any(x in goal for x in ['creative','character','dark','lo-fi','ambient','crush','cinematic'])
        chain['webAudit']={
            'status':'WEB-RESEARCH AUDITED · 12.08.2026',
            'risk':'Creative / audition essential' if creative else 'Conservative starting point',
            'summary':'Порядок, routing и стартовые диапазоны сверены с рекомендациями iZotope, FabFilter, Waves и Sound On Sound.',
            'sourceKeys':keys,
            'checks':checks,
            'normalizations':list(dict.fromkeys(changes)),
        }
        _rebuild_route(chain)

    # Hard validation after normalization.
    for chain in chains:
        assert chain.get('webAudit') and chain['webAudit']['sourceKeys'], chain['id']
        assert all(s.get('settings','').strip() for s in chain['steps']), (chain['id'],'empty settings')
        assert chain.get('preflight')
        assert all(all(s.get(k) for k in ('necessity','necessityLabel','purpose','condition','skipWhen','listenFor','how')) for s in chain['steps']), chain['id']
        melodyne_steps=[(i,s) for i,s in enumerate(chain['steps']) if s['name']=='Celemony Melodyne']
        for index,melodyne in melodyne_steps:
            first_insert=next(i for i,s in enumerate(chain['steps']) if s['lane']=='insert')
            assert index==first_insert, (chain['id'],'Melodyne must precede processing')
            assert 'ara' in melodyne['settings'].casefold() and ('dry' in melodyne['settings'].casefold() or 'сух' in melodyne['settings'].casefold()), (chain['id'],'Melodyne workflow')
            assert melodyne['necessity']=='conditional', (chain['id'],'Melodyne must remain optional')
        for step in chain['steps']:
            if step['lane']=='send' and step['task'] in {'Delay / echo','Reverb / пространство'}:
                assert '100% wet' in step['settings'] or '100% обработанного' in step['settings'], (chain['id'],step['name'])
            if step['lane']=='monitor':
                assert 'не экспорт' in step['settings'].casefold(), (chain['id'],step['name'])
        if chain['source']=='Premaster / Mastering':
            audible=[s for s in chain['steps'] if s['lane']!='monitor']
            assert audible[-1]['task']=='Limiter / clipper', chain['id']
    return chains
