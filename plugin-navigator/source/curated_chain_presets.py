"""Manually curated quick chains for Plugin Navigator.
These are conservative starting points, not mandatory processing recipes.
Lanes: insert, send, monitor.
"""
import re
PRESETS=[]

def S(task,name,lane='insert',settings='',bus=None):
    step={'task':task,'name':name,'lane':lane,'settings':settings}
    if bus:
        step['bus']=bus
    return step

# Conservative fallbacks for the few manually authored steps that did not yet
# contain a setting note. These principles were cross-checked against the
# research registry in chain_research_audit.py. They remain starting points,
# never fixed prescriptions or claims about a product's factory presets.
def researched_setting(source,goal,step):
    task,name,lane=step['task'],step['name'],step['lane']
    s=(source+' '+goal).casefold()
    if task=='EQ / тон':
        if any(x in s for x in ['master','mix bus','stereo bus','orchestral','оркестр','stem']):
            return 'Только при необходимости: широко ±0.25–1 дБ; корректирующий срез раньше динамики; сравнение A/B на равной громкости.'
        if any(x in s for x in ['piano','strings','brass','woodwind','акустичес']):
            return 'Сначала широкие движения до 1–2 дБ; узкие срезы только для слышимого резонанса; не настраивать эквалайзер по анализатору.'
        if any(x in s for x in ['speech','podcast','dialog','речь']):
            return 'Сначала убрать низкочастотный гул и явную резкость; динамические срезы вместо постоянного затемнения; выход выровнен.'
        if any(x in s for x in ['backing','vocal']):
            return 'Корректирующие срезы до компрессии; освобождать место под лид только при конфликте; яркие подъёмы проверять по шипящим.'
        if any(x in s for x in ['bass','808','sub']):
            return 'Убрать только лишний низкочастотный гул и конфликт с бочкой; не срезать фундамент автоматически; проверить моно.'
        return 'Корректирующие движения обычно 1–3 дБ; срез низа только при слышимой проблеме; слушать в полном миксе.'
    if task=='Компрессия / уровень':
        if any(x in s for x in ['master','mix bus','stereo bus','bus','stem']):
            return 'Осторожная склейка: соотношение 1.5:1–2:1, средняя или медленная атака, восстановление по темпу, снижение 0.5–2 дБ, выровнять громкость.'
        if any(x in s for x in ['orchestral','оркестр','strings','brass','woodwind']):
            return 'Только если нужна стабильность: соотношение 1.1:1–2:1, снижение 0.5–2 дБ; сохранить нарастания и артикуляцию.'
        if any(x in s for x in ['speech','podcast','dialog','vocal','вокал']):
            return 'Соотношение 2:1–4:1, атака и восстановление по фразе, снижение обычно 2–5 дБ; автоматизация громкости снижает нагрузку.'
        return 'Соотношение 2:1–4:1, атака сохраняет нужный переход, восстановление успевает до следующего события, снижение 1–3 дБ.'
    if task=='Очистка / repair':
        return 'Снижение и диапазон минимально достаточные; для де-эссера начать с 2–4 дБ и слушать детектор; остановиться до артефактов и шепелявости.'
    if task=='Gate / expander':
        return 'Начать как экспандер: диапазон 6–15 дБ; атака сохраняет начало, удержание и восстановление — естественный хвост и призрачные ноты.'
    if task=='Фаза / стерео':
        return 'Только при нескольких микрофонах или слоях: полярность → выравнивание по времени → фаза; затем проверка моно и корреляции.'
    if task=='Транзиенты':
        return 'Атака и сустейн: начать с ±10–20%; сравнить при одинаковом пике и выходе, не раздувать проникновение и саб.'
    if task=='Низ / фундамент':
        return 'Сначала фаза и баланс; количество 1–3 дБ или минимально; проверять запас, ноту, моно и маленькие колонки.'
    if task=='Сатурация / цвет':
        return 'Драйв до слышимого изменения, затем немного назад; смешение 10–40% для сильного окраса; выход обязательно выровнен.'
    if task=='Amp / cabinet / pedal':
        return 'Калибровать DI и вход; усиление ниже соло-ожидания; выбрать кабинет/импульс до пост-эквалайзера; чистый низ сохранить при разделении баса.'
    if task=='Модуляция / ширина':
        if lane=='send': return 'Отдельный возврат, 100% обработанного, если плагин позволяет; глубина и смешение малые; сухой центр и проверка моно.'
        return 'Глубину и смешение начать с малого; низ держать устойчивым; проверять корреляцию и моно.'
    if task=='Delay / echo':
        return 'Посыл после фейдера, 100% обработанного; обратную связь начать с 10–30%; срез низа и верха у повторов; время/синхронизация и восстановление по ритму.'
    if task=='Reverb / пространство':
        predelay='20–80 мс для ясности вокала' if any(x in s for x in ['vocal','speech','вокал','речь']) else 'по атаке и перспективе'
        return f'Посыл после фейдера, 100% обработанного; предзадержка {predelay}; затухание по темпу; срез низа и верха на возврате против гула и резкости.'
    if task=='Creative FX':
        return 'Использовать параллельный посыл или записанную копию; количество 10–30% для старта; фильтровать возврат и страховать пики обратной связи.'
    if task=='Limiter / clipper':
        if any(x in s for x in ['master','premaster']):
            return 'Финальная ступень пиков: потолок и истинный пик по требованиям сдачи; начать с 1–2 дБ снижения и слушать переходы и перегрузку кодеков.'
        return 'Только редкие пики: снижение 0.5–2 дБ; передискретизация при экспорте; не заменять этим баланс и выставление уровней.'
    if task=='Контроль / анализ':
        return 'После финального лимитера: громкость LUFS, истинный пик, стерео/моно и референсы на равной громкости; плагины контроля не экспортировать.'
    if task=='Channel strip / macro':
        return 'Сначала вход; включать только нужные модули; широкий эквалайзер и снижение умеренно; выход выровнен по громкости, лимитер только на пиках.'
    return 'Начать с минимального количества, компенсировать выход и проверить результат в контексте.'

def P(pid,source,goal,steps,setup,alternatives='',control=''):
    for step in steps:
        if not step.get('settings','').strip():
            step['settings']=researched_setting(source,goal,step)
    labels={'source':'Источник','insert':'Вставки','send':'Посылы','monitor':'Контроль'}
    parts=[]
    for lane in ['source','insert','send','monitor']:
        names=[x['name'] for x in steps if x['lane']==lane]
        if names: parts.append(labels[lane]+': '+' → '.join(names))
    PRESETS.append({'id':'curated-'+pid,'source':source,'goal':'Curated / ручной стартовый preset · '+goal,'chain':' | '.join(parts),'setup':setup,'alternatives':alternatives,'control':control,'quickPreset':True,'verified':True,'steps':steps})

# 01 Kick
SRC='Бочка / kick'
P('kick-min',SRC,'Минимальный',[
 S('Фаза / стерео','Waves InPhase',settings='Только для слоёв/микрофонов: polarity → delay → phase.'),
 S('EQ / тон','FabFilter Pro-Q 3',settings='Убрать конфликт; обычно 1–3 dB, без лишнего HPF.'),
 S('Компрессия / уровень','FabFilter Pro-C 2',settings='Ratio 2:1–4:1, Attack 10–30 ms, GR 1–3 dB.'),
 S('Limiter / clipper','Newfangled Saturate',settings='Срезать редкие пики примерно на 1–2 dB.')],
 'Прозрачная базовая цепь. InPhase включать только при нескольких слоях или микрофонах.','F6 Dynamic EQ, Smack Attack, Pro-L 2','Проверить с басом и в mono; сохранить punch.')
P('kick-modern',SRC,'Современный punch',[
 S('Фаза / стерео','Waves InPhase',settings='Выровнять слои до dynamics.'),
 S('EQ / тон','FabFilter Pro-Q 3',settings='Dynamic cut в мутной/гудящей зоне.'),
 S('Транзиенты','elysia nvelope',settings='Attack + умеренно; низ и click обрабатывать раздельно.'),
 S('Низ / фундамент','SubTec',settings='Настроить boost/attenuate на фундаменте.'),
 S('Limiter / clipper','Newfangled Saturate',settings='1–3 dB clipping, oversampling при render.')],
 'Для pop, hip-hop и electronic: сначала фаза, затем envelope и фундамент.','Smack Attack, bx_boom, SubMass, Cactus Clipper','Не добавлять sub, если проблема вызвана phase или arrangement.')
P('kick-rock',SRC,'Rock / metal',[
 S('Gate / expander','FabFilter Pro-G',settings='Expander Range 6–12 dB; сохранить естественный хвост.'),
 S('Channel strip / macro','bx_console SSL 4000 E',settings='Filters и broad EQ для body/click.'),
 S('Транзиенты','elysia nvelope',settings='Добавить attack без раздувания sub.'),
 S('Компрессия / уровень','Purple Audio MC77',settings='Attack не самый быстрый; GR 2–5 dB или parallel.'),
 S('Сатурация / цвет','Soundtoys Decapitator',settings='Level-match; Mix/parallel для сохранения атаки.')],
 'Напористая цепь для живой или sample-reinforced бочки.','CLA-76, Lindell 50 Series, Smashburger Compressor','Не делать solo-click слишком ярким; проверять под гитарами.')

# 02 Snare
SRC='Малый барабан / clap'
P('snare-min',SRC,'Минимальный',[
 S('Gate / expander','FabFilter Pro-G',settings='Range 6–15 dB, Hold/Release по хвосту.'),
 S('EQ / тон','FabFilter Pro-Q 3',settings='Убрать ring динамической полосой; сохранить body.'),
 S('Компрессия / уровень','dbx 160',settings='GR 2–4 dB; следить за crack.'),
 S('Reverb / пространство','Soundtoys SuperPlate','send',settings='100% wet, HPF return, decay по темпу.')],
 'Чистая цепь с plate на отдельном send.','Pro-C 2, Room Service, Abbey Road Reverb Plates','Не закрыть ghost notes gate-ом.')
P('snare-pop',SRC,'Pop / trap',[
 S('EQ / тон','Waves F6 Dynamic EQ',settings='Динамически укротить 3–10 kHz при резкости.'),
 S('Транзиенты','Waves Smack Attack',settings='Attack + умеренно, Sustain по длине sample.'),
 S('Сатурация / цвет','FabFilter Saturn 2',settings='Лёгкие harmonics; низ не перегружать.'),
 S('Limiter / clipper','Cactus Clipper',settings='1–2 dB clipping.'),
 S('Reverb / пространство','Soundtoys Little Plate','send',settings='Короткий/средний plate, low cut.')],
 'Для плотного современного snare/clap.','Trans-X, Newfangled Saturate, SuperPlate','Проверить верх в mono и вместе с hi-hat.')
P('snare-rock',SRC,'Rock character',[
 S('Channel strip / macro','Lindell 50 Series',settings='API-style broad EQ и preamp character.'),
 S('Компрессия / уровень','Purple Audio MC77',settings='2–5 dB GR или parallel crush.'),
 S('Сатурация / цвет','Soundtoys Decapitator',settings='Mix 10–40%, output matched.'),
 S('Reverb / пространство','Abbey Road Reverb Plates','send',settings='100% wet; pre-delay отделяет crack.')],
 'Характерная rock-цепь с параллельным plate.','CLA-76, API 550A, Devil-Loc Deluxe','Слушать bleed тарелок после saturation.')

# 03 Toms / percussion
SRC='Томы / перкуссия'
P('toms-min',SRC,'Живые томы',[
 S('Gate / expander','FabFilter Pro-G',settings='Range 6–15 dB; Hold/Release по sustain.'),
 S('EQ / тон','FabFilter Pro-Q 3',settings='Убрать boxiness и лишний rumble.'),
 S('Компрессия / уровень','dbx 160',settings='GR 2–4 dB, сохранить начало.'),
 S('Reverb / пространство','Room Service','send',settings='100% wet, короткий room.')],
 'Естественный контроль томов без жёсткого обрезания хвоста.','C1 Gate/Expander, TrueVerb, Pro-C 2','Проверить phase с overheads.')
P('toms-modern',SRC,'Современный punch',[
 S('Gate / expander','FabFilter Pro-G'),S('EQ / тон','API 550A',settings='Broad body/attack moves.'),
 S('Транзиенты','Waves Trans-X',settings='Attack + умеренно; sustain не раздувать.'),
 S('Компрессия / уровень','FabFilter Pro-C 2',settings='Ratio 3:1, GR 2–4 dB.'),
 S('Reverb / пространство','Waves H-Reverb','send',settings='Короткий room, фильтровать return.')],
 'Для плотных pop/rock томов и percussion.','Smack Attack, SSL E-Channel, Breverb 2','Не делать все томы одинаковыми по длине.')
P('perc-creative',SRC,'Creative percussion',[
 S('Транзиенты','Newfangled Punctuate',settings='Работать только нужными bands.'),
 S('Сатурация / цвет','FabFilter Saturn 2',settings='Multiband color умеренно.'),
 S('Модуляция / ширина','Soundtoys PanMan','send',settings='Tempo-sync, low end не панорамировать.'),
 S('Delay / echo','Soundtoys EchoBoy','send',settings='Filtered rhythmic repeats, 100% wet.')],
 'Ритмическое движение для дополнительной percussion.','Tremolator, ExoDelay, FilterFreak','Главный groove должен оставаться читаемым без FX.')

# 04 Overheads
SRC='Overheads / тарелки / hi-hat'
P('oh-min',SRC,'Чистые и мягкие',[
 S('EQ / тон','FabFilter Pro-Q 3',settings='HPF только по необходимости; broad corrections.'),
 S('Очистка / repair','bx_refinement / V3',settings='Небольшой dynamic de-harsh.'),
 S('Компрессия / уровень','FabFilter Pro-C 2',settings='Ratio 2:1, GR 0.5–2 dB.')],
 'Минимальная обработка с сохранением stereo image.','F6 Dynamic EQ, Pro-DS, GilderComp','Проверить phase со snare/kick close mics.')
P('oh-vintage',SRC,'Vintage',[
 S('Channel strip / macro','bx_console N',settings='Лёгкий preamp color; фильтры по задаче.'),
 S('Сатурация / цвет','Waves Kramer Master Tape',settings='Небольшой drive, wow/flutter минимально.'),
 S('Компрессия / уровень','Waves PuigChild 670',settings='0.5–2 dB GR, time constant по groove.')],
 'Мягкий vintage tone для rock/retro.','J37 Tape, Gem Comp 670, V-Comp','Не потерять transient и центр snare.')
P('oh-bright',SRC,'Bright pop',[
 S('EQ / тон','Waves F6 Dynamic EQ',settings='Только проблемные пики.'),
 S('Очистка / repair','FabFilter Pro-DS',settings='Split-band, 1–3 dB reduction.'),
 S('EQ / тон','Maag EQ4',settings='Air Band после de-essing, очень умеренно.'),
 S('Сатурация / цвет','Overloud Gem Dopamine',settings='Малый Amount для presence.')],
 'Яркий, но контролируемый верх.','Sibilance, 8K, Chakra','Air не должен возвращать harshness.')

# 05 Room microphones
SRC='Room microphones / drum ambience'
P('room-natural',SRC,'Натуральная комната',[
 S('EQ / тон','FabFilter Pro-Q 3',settings='Удалить rumble/резонансы, сохранить характер room.'),
 S('Компрессия / уровень','FabFilter Pro-C 2',settings='Ratio 2:1–4:1, Release по groove, GR 1–4 dB.'),
 S('Сатурация / цвет','FabFilter Saturn 2',settings='Очень лёгкая плотность.')],
 'Сохраняет естественную комнату.','GilderComp, bx_console N','Сверить phase и время с close mics.')
P('room-crush',SRC,'Parallel crush',[
 S('Компрессия / уровень','Purple Audio MC77','send',settings='Сильный GR, затем подмешать.'),
 S('Сатурация / цвет','Soundtoys Devil-Loc Deluxe','send',settings='Crush/Crunch по вкусу, Mix через return.'),
 S('EQ / тон','FabFilter Pro-Q 3','send',settings='HPF/LPF на parallel return.')],
 'Отдельный parallel return для энергии, dry room сохраняется.','elysia mpressor, CLA-76, Decapitator','Проверить latency/phase parallel return.')
P('room-tight',SRC,'Tight / modern',[
 S('Creative FX','RESTRUKT',settings='Сначала sustain reduction, tape/shimmer минимально.'),
 S('Транзиенты','elysia nvelope',settings='Уменьшить sustain, сохранить attack.'),
 S('Сатурация / цвет','FabFilter Saturn 2',settings='Лёгкая density после envelope.')],
 'Для слишком длинной или захламлённой комнаты.','Trans-X, Pro-G expansion','Не делать room полностью безжизненным.')

# 06 Drum bus
SRC='Drum bus / группа барабанов'
P('dbus-min',SRC,'Минимальный glue',[
 S('EQ / тон','FabFilter Pro-Q 3',settings='Broad correction до 1–2 dB.'),
 S('Компрессия / уровень','bx_townhouse Buss Compressor',settings='Ratio 2:1/4:1, Attack 10–30 ms, GR 0.5–2 dB.'),
 S('Limiter / clipper','Newfangled Saturate',settings='Срезать редкие пики 0.5–2 dB.')],
 'Классический punch/glue без лишних стадий.','SSL G-Master, Vertigo VSC-2, Pro-C 2','Если kick стал меньше — замедлить Attack или уменьшить GR.')
P('dbus-api',SRC,'API punch',[
 S('Компрессия / уровень','Waves API 2500',settings='Thrust/SC разгружает detector от sub; GR 1–3 dB.'),
 S('Сатурация / цвет','Black Box Analog Design HG-2',settings='Лёгкий parallel saturation.'),
 S('Limiter / clipper','Newfangled Saturate',settings='Только короткие пики.')],
 'Напористая drum-bus цепь.','Lindell SBC, VSM-3, SA2RATE','Проверить stereo link и low-end stability.')
P('dbus-parallel',SRC,'Parallel New York',[
 S('Компрессия / уровень','Waves CLA-76 Black / Blue','send',settings='Сильный GR, fast release; подмешать return.'),
 S('Сатурация / цвет','Soundtoys Decapitator','send',settings='Drive на parallel return, output matched.'),
 S('EQ / тон','FabFilter Pro-Q 3','send',settings='Убрать лишний sub и brittle top.')],
 'Параллельная цепь для density при сохранении dry transients.','MC77, Devil-Loc Deluxe, mpressor','Parallel return не должен фазово уменьшать dry drums.')

# 07 Bass guitar
SRC='Бас-гитара'
P('bass-min',SRC,'Чистый bass',[
 S('EQ / тон','FabFilter Pro-Q 3',settings='Очистить rumble/mud и освободить kick.'),
 S('Компрессия / уровень','Bass Rider',settings='Сначала выровнять ноты без изменения attack.'),
 S('Компрессия / уровень','Waves CLA-2A',settings='Плавное leveling, GR 2–5 dB.'),
 S('Сатурация / цвет','FabFilter Saturn 2',settings='Лёгкие harmonics для маленьких систем.')],
 'Универсальная pop/rock цепь.','Gem Comp LA, Pro-C 2, RBass','Проверить ноты sub и отношение к kick.')
P('bass-rock',SRC,'Rock amp blend',[
 S('Amp / cabinet / pedal','Ampeg SVT-VR Classic',settings='Blend с clean DI; amp даёт midrange.'),
 S('EQ / тон','FabFilter Pro-Q 3',settings='Совместить DI/amp и убрать конфликт kick.'),
 S('Компрессия / уровень','Purple Audio MC77',settings='2–5 dB GR, сохранить pick/finger attack.'),
 S('Limiter / clipper','Newfangled Saturate',settings='Ловить единичные пики.')],
 'Amp tone с контролируемым фундаментом.','V-4B, Darkglass Ultra, Mark Studio 2','Совместить phase DI и amp.')
P('bass-metal',SRC,'Modern metal',[
 S('Amp / cabinet / pedal','Parallax',settings='Clean compressed low, distorted mids/highs.'),
 S('EQ / тон','Waves F6 Dynamic EQ',settings='External sidechain от kick в зоне конфликта.'),
 S('Компрессия / уровень','FabFilter Pro-MB',settings='Только нестабильные bands, 1–3 dB GR.'),
 S('Limiter / clipper','Newfangled Saturate',settings='Контролировать pick peaks.')],
 'Плотный bass для metal/prog.','Darkglass Ultra, C6, F6','Low band держать mono; слушать под гитарами.')

# 08 808 / synth bass
SRC='808 / synth bass / sub bass'
P('808-min',SRC,'Чистый 808',[
 S('EQ / тон','FabFilter Pro-Q 3',settings='Убрать инфраниз и resonant overs.'),
 S('Компрессия / уровень','FabFilter Pro-MB',settings='Стабилизировать только плавающие low bands.'),
 S('Сатурация / цвет','FabFilter Saturn 2',settings='Добавить harmonics, фундамент оставить clean.'),
 S('Limiter / clipper','Newfangled Saturate',settings='Короткие пики 1–2 dB.')],
 'Чистый устойчивый 808 без лишнего stereo.','F6, C6, Low End Focus','Проверить mono и pitch каждой ноты.')
P('808-phone',SRC,'Слышно на телефоне',[
 S('EQ / тон','FabFilter Pro-Q 3'),
 S('Низ / фундамент','Waves RBass / Renaissance Bass',settings='Выбрать fundamental и добавить mid harmonics.'),
 S('Сатурация / цвет','FabFilter Saturn 2',settings='Лёгкая saturation выше sub.'),
 S('Limiter / clipper','FabFilter Pro-L 2',settings='Только peak control, не flatten.')],
 'Гармоники вместо простого увеличения sub.','MaxxBass, Scheps Parallel Particles, BodyLift','Сравнивать на band-limited speaker.')
P('808-kick',SRC,'Sidechain от kick',[
 S('Фаза / стерео','Waves InPhase',settings='Если kick и 808 слоятся — проверить phase.'),
 S('EQ / тон','Waves F6 Dynamic EQ',settings='External SC от kick; dip около kick fundamental.'),
 S('Компрессия / уровень','FabFilter Pro-MB',settings='При необходимости duck только low band.'),
 S('Limiter / clipper','Newfangled Saturate',settings='Финальные пики.')],
 'Частотно-зависимое ducking обычно прозрачнее broadband pump.','C6, Pro-Q dynamic, H-Comp sidechain','Release настроить по groove; ducking не должен быть слышен.')

# 09 Lead vocal
SRC='Lead vocal / основной вокал'
P('vocal-min',SRC,'Базовый vocal',[
 S('Очистка / repair','Celemony Melodyne',settings='Только если tuning нужен: ARA или первый insert/Transfer на чистом dry-сигнале; проверить Algorithm/Note Assignment и исправлять лишь слышимые ошибки.'),
 S('EQ / тон','FabFilter Pro-Q 3',settings='Corrective EQ, убрать rumble/resonances.'),
 S('Компрессия / уровень','FabFilter Pro-C 2',settings='Ratio 2:1–3:1, GR 2–4 dB.'),
 S('Очистка / repair','FabFilter Pro-DS',settings='После brightening/compression, 2–4 dB reduction.'),
 S('Reverb / пространство','FabFilter Pro-R','send',settings='100% wet, pre-delay 30–80 ms, HPF return.')],
 'Минимальная профессиональная vocal chain.','Waves Tune, Waves Tune Real-Time, F6, Sibilance, Room Service','Сначала comping и Clip Gain; Melodyne нужен только при слышимых pitch/timing ошибках и всегда идёт до EQ/dynamics.')
P('vocal-modern',SRC,'Modern pop',[
 S('EQ / тон','FabFilter Pro-Q 3'),
 S('Компрессия / уровень','Purple Audio MC77',settings='Peak catcher, GR 1–3 dB.'),
 S('Компрессия / уровень','Overloud Gem Comp LA',settings='Leveling 2–4 dB.'),
 S('Очистка / repair','FabFilter Pro-DS',settings='Финальный de-ess.'),
 S('Delay / echo','Soundtoys EchoBoy','send',settings='Filtered throw/slap, 100% wet.'),
 S('Reverb / пространство','Soundtoys SuperPlate','send',settings='Ducking/HPF для разборчивости.')],
 'Serial FET + opto и два отдельных send FX.','CLA-76 + CLA-2A, H-Delay, Pro-R','Автоматизация громкости до compression часто лучше дополнительного GR.')
P('vocal-fast',SRC,'Быстрый готовый vocal',[
 S('Очистка / repair','Sssh',settings='Лёгкий pre de-ess при резком исходнике.'),
 S('Channel strip / macro','HVX Chain',settings='Выставить input; включать только нужные stages.'),
 S('Delay / echo','Slapshot','send',settings='Короткий filtered slap.'),
 S('Reverb / пространство','Room Service','send',settings='Ducking и 100% wet.')],
 'Быстрая цепь с одним основным vocal macro.','GilderVox, VxBx, Gem Voice','Не добавлять второй полный channel strip поверх HVX.')

# 10 Backing vocals
SRC='Backing vocals / вокальные слои'
P('bvox-min',SRC,'Плотный stack',[
 S('EQ / тон','FabFilter Pro-Q 3',settings='Убрать лишний low-mid и место под lead.'),
 S('Компрессия / уровень','Renaissance Vox',settings='Плотнее lead, но без лишнего noise.'),
 S('Очистка / repair','FabFilter Pro-DS',settings='Групповой лёгкий de-ess.'),
 S('Модуляция / ширина','Soundtoys MicroShift','send',settings='Dry center не нужен для всех layers; mono-check.'),
 S('Reverb / пространство','FabFilter Pro-R','send',settings='Общий shared space.')],
 'Широкие, но контролируемые backing vocals.','Doubler, Double Dare, S1','Lead vocal должен оставаться впереди и в центре.')
P('bvox-clean',SRC,'Clean pop',[
 S('Очистка / repair','Celemony Melodyne',settings='Опционально до обработки: через ARA/первый insert на чистом dry-сигнале поправить только явно неточные ноты и timing; не выравнивать все backing layers одинаково.'),
 S('EQ / тон','Waves F6 Dynamic EQ'),S('Компрессия / уровень','FabFilter Pro-C 2',settings='GR 3–6 dB для ровного stack.'),
 S('Очистка / repair','Waves Sibilance'),S('Модуляция / ширина','Double Dare','send'),S('Reverb / пространство','Room Service','send')],
 'Быстрый clean stack с отдельными width/room sends.','Waves Tune, MicroShift, Pro-DS, SuperPlate','Melodyne применять только к нужным дублям до групповой обработки; низ backing-группы держать уже и тише lead.')
P('bvox-fast',SRC,'Быстрый macro',[
 S('Channel strip / macro','GilderVox',settings='Input по уровню, умеренный tone.'),
 S('Очистка / repair','FabFilter Pro-DS'),S('Модуляция / ширина','Double Dare','send'),S('Reverb / пространство','Room Service','send')],
 'Минимум окон и готовый backing tone.','HVX Chain, CLA Vocals','Не использовать macro для исправления отдельного резонанса.')

# 11 Speech / dialog
SRC='Речь / podcast / dialog'
P('speech-min',SRC,'Чистая речь',[
 S('Очистка / repair','Waves Clarity Vx',settings='Лёгкое denoise до artifacts.'),
 S('EQ / тон','FabFilter Pro-Q 3',settings='HPF/резонансы по голосу.'),
 S('Компрессия / уровень','FabFilter Pro-C 2',settings='Ratio 2:1–3:1, GR 2–4 dB.'),
 S('Очистка / repair','FabFilter Pro-DS'),S('Limiter / clipper','FabFilter Pro-L 2',settings='Peak control и delivery ceiling.'),
 S('Контроль / анализ','SPL HawkEye','monitor',settings='LUFS/TP после limiter.')],
 'Прозрачная narration chain.','NS1, Vocal Rider, MaxxVolume','Denoise всегда до compression.')
P('speech-fast',SRC,'One-click narration',[
 S('Channel strip / macro','SPEAKMIX',settings='Voice Timber и CLEAN; проверить artifacts.'),
 S('Контроль / анализ','SPL HawkEye','monitor',settings='Проверить итоговый loudness и True Peak.')],
 'Самый быстрый вариант для podcast/YouTube.','VxBx, GilderVox','SPEAKMIX уже содержит несколько stages — не дублировать их автоматически.')
P('speech-room',SRC,'Проблемная комната',[
 S('Очистка / repair','Waves Clarity Vx DeReverb',settings='Оставить немного естественной ambience.'),
 S('EQ / тон','Waves F6 Dynamic EQ'),S('Компрессия / уровень','Renaissance Vox',settings='Умеренно; следить за breaths.'),
 S('Очистка / repair','Waves Sibilance'),S('Limiter / clipper','FabFilter Pro-L 2'),S('Контроль / анализ','SPL HawkEye','monitor')],
 'Для домашней записи с выраженной комнатой.','Clarity Vx, NS1, Pro-DS','Остановиться до watery/phasey artifacts.')

# 12 Electric guitar
SRC='Электрогитара'
P('egtr-clean',SRC,'Clean / funk',[
 S('Amp / cabinet / pedal','Archetype: Cory Wong',settings='Clean/edge tone, умеренная compression.'),
 S('EQ / тон','API 550A',settings='Broad mid/presence moves.'),
 S('Компрессия / уровень','Waves CLA-3A',settings='GR 1–4 dB.'),
 S('Delay / echo','Waves H-Delay','send',settings='Slap/filtered delay.'),S('Reverb / пространство','Room Service','send')],
 'Читаемая clean-гитара с короткими sends.','Tone King Imperial MKII, Buxom Betty','Сохранить pick dynamics.')
P('egtr-rock',SRC,'Rock rhythm',[
 S('Amp / cabinet / pedal','Friedman BE-100',settings='Gain ниже solo-ожидания.'),
 S('EQ / тон','FabFilter Pro-Q 3',settings='HPF/LPF и конфликт с vocal.'),
 S('Очистка / repair','bx_refinement / V3',settings='Только fizz/harshness.'),
 S('Delay / echo','Soundtoys EchoBoy','send',settings='Короткий filtered ambience при необходимости.')],
 'Готовый rock rhythm без избыточного post-processing.','Soldano SLO-100, Friedman JJ-100','Двойные партии лучше реального widener.')
P('egtr-metal',SRC,'Modern metal',[
 S('Gate / expander','FabFilter Pro-G',settings='Сохранить sustain, не обрезать ноты.'),
 S('Amp / cabinet / pedal','bx_greenscreamer',settings='Drive low, Level high для tight low end.'),
 S('Amp / cabinet / pedal','Fortin Nameless Suite',settings='Gain умеренно, cab/IR в контексте.'),
 S('EQ / тон','FabFilter Pro-Q 3'),S('Очистка / repair','bx_refinement / V3',settings='Укротить fizz динамически.')],
 'Tight high-gain цепь.','Diezel VH4, Granophyre, Archetype: Gojira','Не делать две гитары шире phase-widener-ом.')

# 13 Acoustic guitar
SRC='Акустическая гитара'
P('agtr-min',SRC,'Натуральная',[
 S('EQ / тон','FabFilter Pro-Q 3'),S('Компрессия / уровень','FabFilter Pro-C 2',settings='Ratio 2:1, GR 1–3 dB.'),
 S('Очистка / repair','bx_refinement / V3',settings='Укротить pick harshness.'),S('Reverb / пространство','FabFilter Pro-R','send',settings='Short room, 100% wet.')],
 'Минимальная natural chain.','CLA-3A, Gem Comp LA, Room Service','Не вырезать весь body 100–300 Hz.')
P('agtr-pop',SRC,'Яркая pop',[
 S('Channel strip / macro','Scheps Omni Channel',settings='Filters/EQ/dynamics только по задаче.'),
 S('EQ / тон','Maag EQ4',settings='Air после de-harsh.'),S('Сатурация / цвет','Overloud Gem Dopamine',settings='Малое значение Amount (количество).'),
 S('Модуляция / ширина','Soundtoys MicroShift','send'),S('Reverb / пространство','Soundtoys Little Plate','send')],
 'Pop acoustic с controlled brightness.','Maserati ACG, CLA Unplugged','Следить за конфликтом с vocal 2–6 kHz.')
P('agtr-cinematic',SRC,'Cinematic / felt',[
 S('Creative FX','CINEFELT',settings='Warm/Clean, умеренный Felt amount.'),S('EQ / тон','FabFilter Pro-Q 3'),
 S('Reverb / пространство','Room Service','send',settings='Короткая общая комната.')],
 'Отдельный cinematic layer, а не обязательная обработка dry guitar.','Mixtape, Erebos','При сильном Felt лучше оставить dry-копию отдельно.')

# 14 Piano / keys
SRC='Piano / клавишные'
P('piano-min',SRC,'Натуральное piano',[
 S('EQ / тон','FabFilter Pro-Q 3'),S('Компрессия / уровень','Overloud Gem Comp LA',settings='GR 1–3 dB.'),
 S('Reverb / пространство','FabFilter Pro-R','send',settings='Room/hall по перспективе.')],
 'Минимальная natural chain.','Millennia TCL-2, IR-1','Проверить stereo low end и pedal noise.')
P('piano-pop',SRC,'Pop forward',[
 S('Channel strip / macro','Greg Wells PianoCentric',settings='Начать с малого Amount.'),S('EQ / тон','FabFilter Pro-Q 3'),
 S('Компрессия / уровень','Waves V-Comp',settings='Малый GR для density.'),
 S('Модуляция / ширина','Soundtoys MicroShift','send'),S('Reverb / пространство','Soundtoys SuperPlate','send')],
 'Плотное piano под lead vocal.','JJP Piano, Maag EQ4','Не занимать весь midrange и stereo field.')
P('piano-cinematic',SRC,'Cinematic felt',[
 S('Creative FX','CINEFELT',settings='Felt amount по аранжировке.'),S('Компрессия / уровень','GilderComp',settings='Gentle leveling.'),
 S('Reverb / пространство','Erebos','send',settings='Dark layer отдельно от dry piano.')],
 'Intimate felt/cinematic texture.','Mixtape, Room Service','Long tail фильтровать и автоматизировать.')

# 15 Synths / pads
SRC='Synth / pads / textures'
P('synth-min',SRC,'Чистый synth',[
 S('EQ / тон','FabFilter Pro-Q 3'),S('Компрессия / уровень','FabFilter Pro-C 2',settings='Только если нужна динамическая стабильность.'),
 S('Сатурация / цвет','FabFilter Saturn 2',settings='Лёгкий color.'),S('Reverb / пространство','FabFilter Pro-R','send')],
 'Минимальная обработка готового synth patch.','F6, Pro-MB, Room Service','Сначала исправить сам patch, потом добавлять plugins.')
P('synth-rhythm',SRC,'Rhythmic / sidechain',[
 S('EQ / тон','Soundtoys FilterFreak 2',settings='Tempo-synced filter movement.'),
 S('Компрессия / уровень','UltraPump',settings='External kick trigger, Release по groove.'),
 S('Сатурация / цвет','FabFilter Saturn 2'),S('Модуляция / ширина','Soundtoys PanMan','send',settings='Low end не панорамировать.')],
 'Ритмическая electronic chain.','Volcano 3, Pro-C 2 sidechain, Tremolator','Pump должен поддерживать groove, а не скрывать harmony.')
P('synth-ambient',SRC,'Ambient texture',[
 S('EQ / тон','FabFilter Volcano 3',settings='Медленная modulation.'),
 S('Delay / echo','FabFilter Timeless 3','send',settings='Filtered evolving repeats.'),
 S('Reverb / пространство','Unfiltered Audio SILO','send',settings='Granular tail, low cut.'),
 S('Модуляция / ширина','Ozone Imager',settings='Расширять только нужные bands.')],
 'Отдельные delay/reverb sends для evolving pad.','Erebos, Crystallizer, BYOME','Проверить mono и убрать лишний low-end tail.')

# 16 Strings / orchestral
SRC='Strings / orchestral / acoustic ensemble'
P('strings-min',SRC,'Натуральные strings',[
 S('EQ / тон','FabFilter Pro-Q 3'),S('Компрессия / уровень','Millennia TCL-2',settings='GR 0.5–2 dB.'),
 S('Reverb / пространство','Waves IR-1','send',settings='Realistic hall/room, 100% wet.')],
 'Сохраняет естественную динамику.','AMEK EQ 200, Gem Comp LA, Pro-R','Не выравнивать orchestral dynamics до плоскости.')
P('strings-warm',SRC,'Warm cinematic',[
 S('EQ / тон','AMEK EQ 200',settings='Broad tonal moves.'),S('Компрессия / уровень','Waves PuigChild 670',settings='0.5–2 dB GR.'),
 S('Сатурация / цвет','Overloud Gem Dopamine',settings='Малое значение Amount (количество).'),S('Reverb / пространство','Abbey Road Chambers','send')],
 'Тёплая cinematic цепь.','Gem Comp 670, J37, H-Reverb','Сохранять transient bows и depth секций.')
P('strings-dark',SRC,'Dark / intimate layer',[
 S('Creative FX','CINEFELT',settings='На копии или отдельном layer.'),S('Компрессия / уровень','DUEL LT',settings='Многоступенчатую dynamics использовать умеренно.'),
 S('Reverb / пространство','Erebos','send',settings='Dark spatial return.')],
 'Специальный layer для trailer/ambient, не замена natural strings.','Mixtape, RESTRUKT','Печатать layer отдельно и фильтровать под dry ensemble.')

# 17 FX / transitions
SRC='FX / transitions / sound design'
P('fx-transition',SRC,'Фильтрованный переход',[
 S('EQ / тон','Soundtoys FilterFreak 2',settings='Automation cutoff/resonance.'),
 S('Delay / echo','Soundtoys Crystallizer','send',settings='Pitch/reverse echo.'),S('Модуляция / ширина','Soundtoys PanMan','send'),
 S('Limiter / clipper','Cactus Clipper',settings='Страховка коротких peaks.')],
 'Управляемый riser/fall.','Volcano 3, Timeless 3','Feedback/resonance контролировать limiter-ом.')
P('fx-granular',SRC,'Granular / spectral',[
 S('Creative FX','Unfiltered Audio SpecOps',settings='Freeze/smear умеренно.'),
 S('Reverb / пространство','Unfiltered Audio SILO','send',settings='Granular space.'),S('Limiter / clipper','Prickly Clip',settings='Peak safety.')],
 'Печатать лучшие фрагменты в audio.','BYOME, Erebos, RESTRUKT','Spectral FX могут размыть transients.')
P('fx-random',SRC,'Быстрая генерация идеи',[
 S('Creative FX','Chance',settings='Сохранить удачный seed/preset.'),S('EQ / тон','FabFilter Pro-Q 3',settings='Освободить спектр под mix.'),
 S('Limiter / clipper','Cactus Clipper',settings='Ловить feedback peaks.')],
 'Простой random creative preset.','BYOME, Effect Rack','Не оставлять все random modules на максимуме.')

# 18 Instrument bus / stem
SRC='Instrument bus / stem'
P('stem-min',SRC,'Чистый stem',[
 S('EQ / тон','FabFilter Pro-Q 3',settings='Broad correction 0.5–2 dB.'),S('Компрессия / уровень','FabFilter Pro-C 2',settings='GR 0.5–2 dB.'),
 S('Сатурация / цвет','FabFilter Saturn 2',settings='Лёгкая density.'),S('Limiter / clipper','Newfangled Saturate',settings='Только единичные peaks.')],
 'Прозрачная stem chain.','Pro-MB, Dangerous Compressor','Не дублировать heavy processing отдельных tracks.')
P('stem-analog',SRC,'Analog character',[
 S('EQ / тон','API 550B'),S('Компрессия / уровень','Waves API 2500',settings='GR 1–2 dB.'),
 S('Сатурация / цвет','Black Box Analog Design HG-2',settings='Лёгкий tube density.'),S('Limiter / clipper','Newfangled Saturate')],
 'Характерный stem/bus preset.','Lindell SBC, VSM-3, Forge','Level-match после каждой nonlinear стадии.')
P('stem-fast',SRC,'Быстрый finisher',[
 S('Channel strip / macro','Bus Ride',settings='Drive → compression → broad EQ; limiter только peaks.')],
 'Один all-in-one processor вместо длинной цепи.','Busboy, Epicizer','Не ставить второй bus finisher следом.')

# 19 Mix bus
SRC='Mix bus / стереошина'
P('mixbus-min',SRC,'Минимальный mix bus',[
 S('EQ / тон','FabFilter Pro-Q 3',settings='Broad ±0.5–1 dB.'),S('Компрессия / уровень','bx_townhouse Buss Compressor',settings='GR 0.5–2 dB.'),
 S('Limiter / clipper','Newfangled Saturate',settings='0.5–1.5 dB peak trim.'),S('Контроль / анализ','ADPTR Metric AB','monitor',settings='Level-matched references.')],
 'Минимальный glue и peak control.','SSL G-Master, Pro-C 2','Если будет отдельный mastering — сохранить clean pre-master.')
P('mixbus-clean',SRC,'Чистый и прозрачный',[
 S('EQ / тон','AMEK EQ 200',settings='Очень широкие малые moves.'),S('Компрессия / уровень','Dangerous Compressor',settings='GR 0.5–1.5 dB.'),
 S('Limiter / clipper','Newfangled Saturate',settings='Редкие peaks.'),S('Контроль / анализ','SPL HawkEye','monitor'),S('Контроль / анализ','ADPTR Metric AB','monitor')],
 'Прозрачная mix-bus chain без финального loudness limiting.','FabFilter Pro-Q 3, Vertigo VSC-2','Monitoring plugins не экспортировать.')
P('mixbus-analog',SRC,'Analog color',[
 S('EQ / тон','Dangerous BAX EQ',settings='Broad shelves ≤1 dB.'),S('Компрессия / уровень','SPL Iron',settings='GR 0.5–1.5 dB.'),
 S('Сатурация / цвет','Black Box Analog Design HG-2',settings='Очень мало.'),S('Контроль / анализ','ADPTR Metric AB','monitor')],
 'Один EQ, один compressor и одна color-stage.','elysia museq, Shadow Hills, VSM-3','Не складывать несколько analog emulations без причины.')

# 20 Mastering
SRC='Mastering / финальный мастер'
P('master-min',SRC,'Минимальный master',[
 S('EQ / тон','FabFilter Pro-Q 3',settings='Broad ±0.25–1 dB.'),S('Limiter / clipper','FabFilter Pro-L 2',settings='True Peak по задаче; GR обычно до 1–3 dB.'),
 S('Контроль / анализ','SPL HawkEye','monitor'),S('Контроль / анализ','ADPTR Metric AB','monitor')],
 'EQ при необходимости и limiter в конце processing chain.','Ozone Maximizer, AMEK EQ 200','Сравнивать с референсами при одинаковой громкости.')
P('master-clean',SRC,'Чистый controlled master',[
 S('EQ / тон','FabFilter Pro-Q 3'),S('Компрессия / уровень','Ozone Dynamics',settings='Single-band/малый GR; multiband только по проблеме.'),
 S('Limiter / clipper','Newfangled Saturate',settings='0.5–2 dB clip перед limiter.'),S('Limiter / clipper','Ozone Maximizer',settings='Финальный limiter/True Peak.'),
 S('Контроль / анализ','SPL HawkEye','monitor'),S('Контроль / анализ','Ozone Tonal Balance Control','monitor')],
 'Распределяет peak control между clipper и limiter.','Pro-L 2, Elevate','Не гнаться за LUFS ценой snare/vocal transients.')
P('master-analog',SRC,'Analog-style master',[
 S('EQ / тон','Dangerous BAX EQ',settings='Broad shelves, малые moves.'),S('Компрессия / уровень','SPL Iron',settings='GR 0.5–1.5 dB.'),
 S('Сатурация / цвет','Black Box Analog Design HG-2',settings='Очень лёгкая плотность.'),S('Limiter / clipper','FabFilter Pro-L 2',settings='Финальный ceiling/TP.'),
 S('Контроль / анализ','ADPTR Metric AB','monitor')],
 'Conservative analog color до прозрачного limiter.','elysia museq, Shadow Hills, Sage Velvet','Level-match после каждой стадии и сохранять динамику.')

# Rename the original 20 sources into the grouped taxonomy used by the app.
SOURCE_RENAME={
'Бочка / kick':'Бочка / Kick','Малый барабан / clap':'Малый барабан / Snare / Clap','Томы / перкуссия':'Toms',
'Overheads / тарелки / hi-hat':'Overheads','Room microphones / drum ambience':'Room Microphones','Drum bus / группа барабанов':'Drum Bus',
'Бас-гитара':'Bass Guitar','808 / synth bass / sub bass':'808 / Sub Bass','Lead vocal / основной вокал':'Lead Vocal',
'Backing vocals / вокальные слои':'Backing Vocals','Речь / podcast / dialog':'Speech / Podcast / Dialog','Электрогитара':'Electric Guitar',
'Акустическая гитара':'Acoustic Guitar','Piano / клавишные':'Acoustic Piano','Synth / pads / textures':'Pads / Textures',
'Strings / orchestral / acoustic ensemble':'Strings','FX / transitions / sound design':'FX / Transitions / Sound Design',
'Instrument bus / stem':'Instrument Stem','Mix bus / стереошина':'Mix Bus / Stereo Bus','Mastering / финальный мастер':'Premaster / Mastering'}
for preset in PRESETS:
    preset['source']=SOURCE_RENAME.get(preset['source'],preset['source'])

# Additional sources introduced by the revised hierarchy.
SRC='Hi-hat / Cymbals'
P('hihat-min',SRC,'Чистый hi-hat',[
 S('EQ / тон','FabFilter Pro-Q 3',settings='HPF/динамический cut только по проблеме.'),S('Очистка / repair','FabFilter Pro-DS',settings='1–3 dB split-band control.'),
 S('Компрессия / уровень','FabFilter Pro-C 2',settings='Если нужна стабильность: GR до 1–2 dB.')],
 'Минимальная обработка close hi-hat/cymbal.','F6, Sibilance, bx_refinement','Не делать hat шире и ярче автоматически.')
P('hihat-soft',SRC,'Мягкий верх',[
 S('EQ / тон','Waves F6 Dynamic EQ',settings='Укротить отдельные 6–12 kHz peaks.'),S('Очистка / repair','bx_refinement / V3',settings='Небольшой de-harsh.'),
 S('Сатурация / цвет','Waves J37 Tape',settings='Лёгкий smoothing, wow/flutter минимально.')],
 'Смягчает цифровой/колкий верх.','Pro-DS, Kramer Master Tape','Сравнивать при одинаковой громкости.')
P('hihat-character',SRC,'Character cymbals',[
 S('EQ / тон','Maag EQ4',settings='Air очень умеренно после de-harsh.'),S('Сатурация / цвет','Overloud Gem Dopamine',settings='Малое значение Amount (количество).'),
 S('Фаза / стерео','bx_control V2',settings='Проверить width/mono, не расширять без причины.')],
 'Для controlled brightness и stereo check.','8K, Chakra','Следить за sibilance вокала в той же зоне.')

SRC='Percussion'
P('perc-min',SRC,'Натуральная percussion',[
 S('EQ / тон','FabFilter Pro-Q 3'),S('Транзиенты','Waves Smack Attack',settings='Attack/Sustain умеренно.'),S('Компрессия / уровень','FabFilter Pro-C 2',settings='GR 1–3 dB.')],
 'Чистая цепь для congas, shakers и дополнительной percussion.','Trans-X, API 550A','Сохранять groove и различия ударов.')
P('perc-move',SRC,'Ритмическое движение',[
 S('EQ / тон','Soundtoys FilterFreak 2',settings='Tempo-synced movement.'),S('Модуляция / ширина','Soundtoys PanMan','send',settings='Low percussion не панорамировать слишком широко.'),
 S('Delay / echo','Soundtoys EchoBoy','send',settings='Filtered rhythmic repeats.')],
 'Для второстепенных percussion layers.','Tremolator, ExoDelay','Эффект не должен менять основной groove.')
P('perc-character',SRC,'Character percussion',[
 S('EQ / тон','API 560'),S('Сатурация / цвет','Soundtoys Decapitator',settings='Mix/parallel.'),S('Reverb / пространство','Room Service','send',settings='Короткий shared room.')],
 'Более плотная и выразительная percussion.','Radiator, Saturn 2','Контролировать brittle top после drive.')

SRC='Drum Loop'
P('loop-min',SRC,'Чистый loop',[
 S('EQ / тон','FabFilter Pro-Q 3'),S('Компрессия / уровень','FabFilter Pro-C 2',settings='GR 1–3 dB, release по groove.'),S('Limiter / clipper','Newfangled Saturate',settings='Только peaks.')],
 'Минимальная обработка готового drum loop.','Pro-MB, C6','Не разрушать исходный groove.')
P('loop-tight',SRC,'Tight loop',[
 S('Creative FX','RESTRUKT',settings='Sustain reduction сначала.'),S('Транзиенты','Waves Trans-X',settings='Подстроить attack/sustain по groove.'),S('Сатурация / цвет','Mixtape',settings='Лёгкий color без лишнего drift/noise.')],
 'Для слишком room-heavy или размытого loop.','nvelope, Pro-G expansion','Не убирать весь ambience.')
P('loop-crush',SRC,'Parallel crush',[
 S('Компрессия / уровень','Soundtoys Devil-Loc Deluxe','send',settings='Сильный crush, подмешать return.'),S('Сатурация / цвет','Soundtoys Decapitator','send'),S('EQ / тон','FabFilter Pro-Q 3','send',settings='Фильтровать parallel return.')],
 'Параллельная агрессивная обработка.','MC77, mpressor','Проверить phase/latency параллельной ветки.')

SRC='Synth Bass'
P('sbass-min',SRC,'Чистый synth bass',[
 S('EQ / тон','FabFilter Pro-Q 3'),S('Компрессия / уровень','bx_opto',settings='Gentle leveling 1–3 dB GR; сохранить envelope.'),S('Сатурация / цвет','FabFilter Saturn 2',settings='Harmonics выше sub.')],
 'Для обычного synth bass, не обязательно 808.','Pro-MB, F6','Низ держать mono и проверять с kick.')
P('sbass-sidechain',SRC,'Sidechain от kick',[
 S('EQ / тон','Waves F6 Dynamic EQ',settings='External SC, dip только в зоне kick.'),S('Компрессия / уровень','FabFilter Pro-C 2',settings='Broadband duck только если нужен pump.'),S('Сатурация / цвет','FabFilter Saturn 2')],
 'Частотно-зависимое и broadband ducking по задаче.','C6, Pro-MB','Release настраивать по groove.')
P('sbass-character',SRC,'Distorted synth bass',[
 S('EQ / тон','FabFilter Pro-Q 3'),S('Сатурация / цвет','Soundtoys Decapitator',settings='Parallel; clean sub сохранить.'),S('Limiter / clipper','Newfangled Saturate')],
 'Для midrange grit без разрушения sub.','Violet Fuzz, Honeycomb Bass OD','Distorted ветку полезно high-pass.')

SRC='Bass Bus'
P('bbus-min',SRC,'Чистый bass bus',[
 S('EQ / тон','FabFilter Pro-Q 3'),S('Компрессия / уровень','bx_opto',settings='Gentle leveling 1–3 dB GR, low end не раскачивать.'),S('Limiter / clipper','Newfangled Saturate',settings='Только peaks.')],
 'Собирает несколько bass layers.','Pro-MB, Dangerous Compressor','Проверить phase всех low layers.')
P('bbus-punch',SRC,'Punch / glue',[
 S('EQ / тон','API 550B'),S('Компрессия / уровень','Waves API 2500',settings='GR 1–2 dB.'),S('Сатурация / цвет','Black Box Analog Design HG-2',settings='Очень мало.')],
 'Character bus для rock/electronic low end.','Lindell SBC, VSM-3','Не раздувать low-mid.')
P('bbus-fast',SRC,'Быстрый finisher',[
 S('Channel strip / macro','Busboy',settings='Input → broad EQ → gentle compression; limiter только редкие peaks.')],
 'Один bus processor вместо длинной chain.','Busboy','Не добавлять второй finisher подряд.')

SRC='Vocal Bus'
P('vbus-min',SRC,'Чистый vocal bus',[
 S('EQ / тон','FabFilter Pro-Q 3'),S('Компрессия / уровень','FabFilter Pro-C 2',settings='GR 0.5–2 dB.'),S('Очистка / repair','FabFilter Pro-DS',settings='Только общие S-peaks.')],
 'Лёгкий glue для lead/backing group.','F6, GilderComp','Не исправлять bus-ом проблему одной дорожки.')
P('vbus-character',SRC,'Character vocal bus',[
 S('EQ / тон','Maag EQ4',settings='Air после de-essing.'),S('Компрессия / уровень','The Josie TD3',settings='Gentle opto glue.'),S('Сатурация / цвет','Black Box Analog Design HG-2',settings='Минимальный drive.')],
 'Плотный polished vocal group.','bx_opto, Forge','Level-match и следить за sibilance.')
P('vbus-fast',SRC,'Быстрый bus',[
 S('Channel strip / macro','GilderVox',settings='Input по уровню; tone/compression умеренно, встроенные effects только по роли vocal bus.')],
 'All-in-one vocal-group finishing.','Busboy, Bus Ride','Не дублировать individual vocal chains.')

SRC='Guitar Bus'
P('gbus-min',SRC,'Чистый guitar bus',[
 S('EQ / тон','FabFilter Pro-Q 3'),S('Компрессия / уровень','Vertigo VSC-2',settings='Bus glue 0.5–2 dB GR, Attack сохраняет pick.'),S('Сатурация / цвет','Forge',settings='Минимальный transformer/tube color, Output matched.')],
 'Glue для нескольких guitar tracks.','Vertigo VSC-2, Forge','Не исправлять общий fizz только bus EQ.')
P('gbus-rock',SRC,'Rock glue',[
 S('EQ / тон','API 550B'),S('Компрессия / уровень','Vertigo VSC-2',settings='GR 1–2 dB, medium Attack, Release по groove.'),S('Сатурация / цвет','Black Box Analog Design HG-2')],
 'Плотная rock-группа.','bx_townhouse, VSM-3','Слушать midrange под вокалом.')
P('gbus-fast',SRC,'Быстрый finisher',[
 S('Channel strip / macro','Maserati GRP',settings='Начать с neutral tone; compression/FX добавлять только по задаче guitar group.')],
 'Один processor для tone и glue.','Bus Ride, Busboy','Сохранить clean bus version.')

SRC='Electric Piano / Keys / Organ'
P('keys-min',SRC,'Чистые keys',[
 S('EQ / тон','FabFilter Pro-Q 3'),S('Компрессия / уровень','Overloud Gem Comp LA',settings='GR 1–3 dB.'),S('Reverb / пространство','Room Service','send')],
 'Для Rhodes, Wurlitzer и organ.','CLA-3A, Pro-R','Не убирать характерные low-mids целиком.')
P('keys-vintage',SRC,'Vintage keys',[
 S('EQ / тон','Scheps 73'),S('Сатурация / цвет','Waves J37 Tape'),S('Модуляция / ширина','Soundtoys PhaseMistress','send',settings='Малый Mix.')],
 'Vintage color и движение.','Radiator, Mixtape, Tremolator','Mono-check при modulation.')
P('keys-pop',SRC,'Pop keys',[
 S('Channel strip / macro','Greg Wells PianoCentric'),S('EQ / тон','FabFilter Pro-Q 3'),S('Delay / echo','Waves H-Delay','send'),S('Reverb / пространство','Soundtoys SuperPlate','send')],
 'Быстрый polished keys sound.','JJP Piano, EchoBoy','Освободить место lead vocal.')

SRC='Synth Lead / Pluck / Arp'
P('slead-min',SRC,'Чистый lead/pluck',[
 S('EQ / тон','FabFilter Pro-Q 3'),S('Компрессия / уровень','FabFilter Pro-C 2',settings='Если envelope нестабильна.'),S('Delay / echo','FabFilter Timeless 3','send')],
 'Фокусированный synth lead.','F6, EchoBoy','Низ и stereo не должны мешать vocal.')
P('slead-rhythm',SRC,'Rhythmic arp',[
 S('EQ / тон','Soundtoys FilterFreak 2'),S('Компрессия / уровень','UltraPump',settings='Kick sidechain по groove.'),S('Delay / echo','Soundtoys EchoBoy','send')],
 'Движение и pump для arp/pluck.','Volcano 3, H-Delay','Не размывать атаку длинным delay.')
P('slead-character',SRC,'Character lead',[
 S('Сатурация / цвет','FabFilter Saturn 2'),S('Модуляция / ширина','Soundtoys MicroShift','send'),S('Reverb / пространство','Soundtoys SuperPlate','send')],
 'Плотный широкий lead с dry center.','Decapitator, Double Dare','Проверить mono и сохранить центр.')

SRC='Synth / Keys Bus'
P('synthbus-min',SRC,'Чистый synth bus',[
 S('EQ / тон','FabFilter Pro-Q 3'),S('Компрессия / уровень','Dangerous Compressor',settings='Transparent glue 0.5–2 dB GR; sidechain HPF при pumping.'),S('Сатурация / цвет','Waves J37 Tape',settings='Лёгкий tape density; wow/flutter почти zero, Output matched.')],
 'Glue для layers/keys.','Pro-MB, Vertigo VSC-2','Не выравнивать все layers до плоскости.')
P('synthbus-sidechain',SRC,'Kick-controlled bus',[
 S('EQ / тон','Waves F6 Dynamic EQ',settings='Частотный SC от kick.'),S('Компрессия / уровень','UltraPump',settings='Broad pump только по стилю.'),S('Фаза / стерео','bx_control V2',settings='Low end mono/width check.')],
 'Для electronic synth group.','Pro-C 2, C6','Сохранять groove и mono compatibility.')
P('synthbus-fast',SRC,'Быстрый finisher',[
 S('Channel strip / macro','CLA MixDown',settings='Использовать как быстрый preview/finisher: tone и glue малыми движениями, без loudness bias.')],
 'All-in-one finishing.','Busboy, Bus Ride','Не добавлять лишний limiter до mastering.')

SRC='Brass / Woodwinds'
P('brass-min',SRC,'Натуральный ensemble',[
 S('EQ / тон','AMEK EQ 200',settings='Broad tonal correction до 1 dB; harshness 1–5 kHz только по слуху.'),S('Компрессия / уровень','Overloud Gem Comp LA',settings='Gentle leveling 0.5–2 dB GR, сохранить breath и attack.'),S('Reverb / пространство','Abbey Road Chambers','send',settings='Natural chamber/hall, 100% wet, pre-delay по перспективе.')],
 'Сохраняет естественную динамику.','AMEK EQ 200, Pro-R','Не убирать breath/attack полностью.')
P('brass-cinematic',SRC,'Cinematic brass',[
 S('EQ / тон','AMEK EQ 200'),S('Компрессия / уровень','DUEL LT',settings='Multi-stage dynamics умеренно.'),S('Reverb / пространство','Waves H-Reverb','send')],
 'Плотный trailer/cinematic brass.','Ozone Dynamics, Erebos','Не делать brass постоянной стеной.')
P('woodwind-warm',SRC,'Warm woodwinds',[
 S('EQ / тон','Dangerous BAX EQ'),S('Компрессия / уровень','Overloud Gem Comp LA'),S('Сатурация / цвет','Overloud Gem Dopamine'),S('Reverb / пространство','Abbey Road Chambers','send')],
 'Мягкая intimate обработка.','GilderComp, Room Service','Сохранять articulation.')

SRC='Full Orchestral Ensemble'
P('orch-min',SRC,'Минимальный orchestral',[
 S('EQ / тон','AMEK EQ 200',settings='Broad ≤1 dB.'),S('Компрессия / уровень','Millennia TCL-2',settings='GR до 1 dB.'),S('Reverb / пространство','Waves IR-1','send')],
 'Минимальная обработка полного ensemble.','SPL Passeq, Pro-R','Не исправлять master-цепью проблемы секций.')
P('orch-cinematic',SRC,'Cinematic glue',[
 S('EQ / тон','Dangerous BAX EQ'),S('Компрессия / уровень','SPL Iron',settings='GR 0.5–1.5 dB.'),S('Сатурация / цвет','Sage Velvet',settings='Очень мало.'),S('Reverb / пространство','Waves H-Reverb','send')],
 'Осторожный cinematic finishing.','Shadow Hills, HG-2','Сохранять crest factor и depth.')
P('orch-dark',SRC,'Dark trailer layer',[
 S('Компрессия / уровень','DUEL LT'),S('Creative FX','Erebos','send')],
 'Специальный layer, не универсальный orchestral preset.','RESTRUKT, CINEFELT','Использовать параллельно с clean ensemble.')

SRC='Samples / Loops'
P('sample-min',SRC,'Чистый sample/loop',[
 S('EQ / тон','FabFilter Pro-Q 3'),S('Компрессия / уровень','Waves MaxxVolume',settings='Только если sample нестабилен: low-level/peak control умеренно, noise не поднимать.'),S('Limiter / clipper','Cactus Clipper',settings='Редкие peaks 0.5–2 dB, oversampling при render.')],
 'Минимальная подготовка sample.','F6, Pro-MB','Сначала проверить tempo, pitch и phase.')
P('sample-lofi',SRC,'Lo-fi sample',[
 S('Сатурация / цвет','Mixtape',settings='Quality/drift/noise умеренно.'),S('EQ / тон','Soundtoys FilterFreak 1'),S('Reverb / пространство','Room Service','send')],
 'Cassette/filtered texture.','J37, CINEFELT','Оставлять возможность вернуть dry sample.')
P('sample-chop',SRC,'Creative chop',[
 S('Creative FX','Unfiltered Audio SpecOps'),S('Delay / echo','Soundtoys PrimalTap','send'),S('Limiter / clipper','Cactus Clipper')],
 'Для resampling и transitions.','BYOME, Crystallizer','Печатать лучшие фрагменты в audio.')


# ---------------------------------------------------------------------------
# 3.28.0: seven practical chains built around the newly installed effects.
# They answer questions the older 99 chains did not cover: multi-tap delay,
# vocal pitch/formant, passive EQ, console/preamp colour, translation checks,
# drum-bus macros and bus/mastering finishers.
# ---------------------------------------------------------------------------

P('fx-multitap', 'FX / Transitions / Sound Design', 'Многоголовочный delay', [
 S('Delay / echo', 'Manta', 'send', settings='Посыл после фейдера, 100% обработанного; движок Tape; время 1/8; обратная связь 25–35%; спектральный подавитель включён.'),
 S('Delay / echo', 'Warm Repeats', 'send', settings='Посыл после фейдера, 100%; головки Short; интенсивность 20–30%; срез низа 250 Гц, среза верха 8 кГц.'),
 S('Delay / echo', 'FabFilter Timeless 3', 'send', settings='Посыл после фейдера, 100%; фильтрованные повторы; обратная связь ниже самовозбуждения.'),
 S('EQ / тон', 'FabFilter Pro-Q 4', 'send', settings='На возврате Send A: убрать низ и лишний верх у повторов Manta; сухой сигнал не трогать.', bus='Send A'),
 S('Reverb / пространство', 'FabFilter Pro-R', 'send', settings='Посыл после фейдера, 100%; короткий хвост, срез низа.'),
], 'Три разных типа повторов: Manta даёт движок, Warm Repeats — ленту, Timeless — фильтрованный повтор; на возврате Manta стоит эквалайзер. Начинайте с одного, остальные добавляйте по задаче.',
 'EchoBoy, Valhalla Delay, H-Delay', 'Проверить моно и убрать лишний низ из повторов.')

P('vocal-pitch', 'Lead Vocal', 'Питч и форманты', [
 S('Тюнинг / pitch', 'Graillon 3', settings='Коррекция 40–60%; форманты 0; Hard Tune выключен для правки.'),
 S('Тюнинг / pitch', 'VocalSynth 2', 'send', settings='Один движок, смешение 30–50%; следить за разборчивостью.'),
 S('Убрать резкость / de-harsh', 'Dagon', settings='Amount 20–35%; режим Smart; смешение 100%.'),
 S('Channel strip / macro', 'Ablaze Screamer', settings='Control 2–3 дБ снижения; Thicken 20–30%; Flavor 10–20%.'),
 S('EQ / тон', 'FabFilter Pro-Q 4', settings='Корректирующий эквалайзер после тюна; ±1–3 дБ.'),
], 'Сначала тюн, потом чистка и характер, эффект — в посыл. Не ставьте два питч-процессора на 100% одновременно.',
 'Melodyne, Auto-Tune, Little AlterBoy', 'Сравнить с чистым вокалом: эффект не должен съедать согласные.')

P('eq-passive', 'Mix Bus / Stereo Bus', 'Pultec / passive EQ', [
 S('EQ / тон', 'PuigTec EQP-1A', settings='Малые шаги подъёма низа и среза верха; выход выровнен.'),
 S('EQ / тон', 'PuigTec MEQ-5', settings='Узкие движения в середине 1–2 дБ; сначала вычитание.'),
 S('Компрессия / уровень', 'Waves PuigChild 670', settings='Снижение 0.5–2 дБ; медленная атака.'),
 S('Limiter / clipper', 'Volume Dealer', settings='Потолок −1 dBTP; срез пиков необязателен; сохранить чистый премастер.'),
], 'Пассивный эквалайзер даёт музыкальный тон, но не хирургию. Сначала широкие движения, потом компрессия и финиш.',
 'bx_pultec, Waves PuigTec, Pro-Q 4', 'Проверить моно и выровнять громкость после каждого шага.')

P('console-preamp', 'Drum Bus', 'Console / preamp', [
 S('Channel strip / macro', 'bx_console SSL 4000 E', settings='Фильтры и широкий эквалайзер; динамика только по задаче.'),
 S('Channel strip / macro', 'NCAR', settings='Drive 20–30%; сначала выровнять уровни каналов, потом окрас.'),
 S('Сатурация / цвет', 'Fifth Order', settings='Input 1–3 дБ; Bass/Treble ±1 дБ; Auto-Level включён.'),
 S('Limiter / clipper', 'KClip 3', settings='Drive 1–3 дБ; Soft Clip; передискретизация 4x.'),
], 'Консольный тон, суммирование и лампа дают склейку, но легко перегрузить середину. Начинайте с одного характера.',
 'bx_console Focusrite, API 2500, HG-2', 'Сравнить с обходом на равной громкости и проверить низ.')

P('monitor-translate', 'Mix Bus / Stereo Bus', 'Проверка перевода', [
 S('Контроль / анализ', 'ADPTR Metric AB', 'monitor', settings='Сравнение A/B на равной громкости с двумя референсами; не экспорт.'),
 S('Контроль / анализ', 'bx_solo', 'monitor', settings='Моно, середина/стороны и отдельные полосы; не экспорт.'),
 S('Контроль / анализ', 'Scepter', 'monitor', settings='Спектр 1/3 октавы, контроль низа, громкость LUFS; не экспорт.'),
 S('Limiter / clipper', 'Volume Dealer', settings='Потолок −1 dBTP; Set Level после стабилизации громкости; срез пиков необязателен; сохранить чистый премастер.'),
], 'Сначала сравнение с референсом, потом моно и маленькие колонки, и только затем громкость. Плагины контроля не экспортируются.',
 'Metric AB, SPAN, Youlean Loudness Meter', 'Не подгонять каждый пик под референс; слушать общий баланс.')

P('drums-macro', 'Drum Bus', 'Drum bus macro', [
 S('EQ / тон', 'FabFilter Pro-Q 4', settings='Широкая чистка 0.5–2 дБ; убрать конфликт с басом.'),
 S('Channel strip / macro', 'Orion', settings='Drive 20–30%; компрессия 1–2 дБ снижения; Lift 10–20%.'),
 S('Компрессия / уровень', 'Magic Buss', settings='FET/VCA/Vari-Mu по 1–2 дБ снижения; смешение 30–50%.'),
 S('Limiter / clipper', 'KClip 3', settings='Drive 1–3 дБ; только пики.'),
], 'Сначала чистим и выравниваем, потом добавляем вес и плотность. Два компрессора подряд — только с малым снижением.',
 'bx_townhouse, SSL G-Master, Pro-C 2', 'Проверить, не пропала ли атака бочки и малого барабана.')

P('master-finish', 'Premaster / Mastering', 'Bus / mastering finisher', [
 S('EQ / тон', 'FabFilter Pro-Q 4', settings='Только вычитание; широкие движения ±0.5–1 дБ.'),
 S('Компрессия / уровень', 'Magic Buss', settings='Склейка 0.5–2 дБ снижения; смешение 50–100%.'),
 S('Сатурация / цвет', 'Black Box Analog Design HG-2', settings='Малый Amount; выровнять громкость.'),
 S('Компрессия / уровень', 'The God Particle', settings='Amount 10–20%; сравнить с обходом на равной громкости.'),
 S('Limiter / clipper', 'KClip 3', settings='Drive 0.5–2 дБ; снять только пики.'),
 S('Контроль / анализ', 'Scepter', 'monitor', settings='Громкость LUFS, истинный пик, стерео и референсы; не экспорт.'),
], 'Финальная цепь идёт от вычитающего эквалайзера к склейке, окраске, клипперу и лимитеру. The God Particle — характер, а не обязательный шаг.',
 'bx_masterdesk, Ozone, Pro-L 2', 'Проверить на нескольких системах и не гнаться за громкостью.')

# ---------------------------------------------------------------------------
# 3.28.0: покрытие семейств, у которых не было готовой цепочки.
# Это не «ещё один пресет на каждый плагин», а осмысленные сценарии:
# макрос бочки, классический multi-tap, максимизатор, консольный характер,
# точная мастер-компрессия, мониторинг, разделение стема и пружинный реверб.
# ---------------------------------------------------------------------------

P('kick-macro', 'Бочка / Kick', 'Macro для бочки', [
 S('Channel strip / macro', 'Kick Slammer', settings='Один макрос: сначала подобрать характер, затем выровнять выход по громкости; не добавлять второй такой же макрос.'),
 S('EQ / тон', 'FabFilter Pro-Q 4', settings='Точечно убрать конфликт с басом; широкие движения 0.5–2 дБ; сначала вычитание.'),
 S('Limiter / clipper', 'KClip 3', settings='Только редкие пики 1–2 дБ; не заменять клиппером баланс и атаку бочки.'),
], 'Один макрос для бочки, затем точечная чистка и контроль пиков. Не лечить макросом проблемы записи.',
 'Kick 2, bx_boom, Pro-C 2', 'Сравнить с обходом на равной громкости и проверить низ в моно.')

P('multitap-classic', 'FX / Transitions / Sound Design', 'Классический multi-tap', [
 S('Delay / echo', 'ExoDelay', 'send', settings='Посыл после фейдера, 100% обработанного; 3–4 головки, обратная связь ниже самовозбуждения; срез низа 250 Гц.'),
 S('Delay / echo', 'Threepeat', 'send', settings='Посыл после фейдера, 100% обработанного; второй рисунок повторов, короткое время; не дублировать тот же ритм.'),
 S('EQ / тон', 'FabFilter Pro-Q 4', 'send', settings='На возврате Send A: убрать низ и лишний верх, чтобы повторы не забивали сухой сигнал.', bus='Send A'),
], 'Два разных рисунка повторов и общий возврат с чисткой. Начинайте с одного посыла, второй добавляйте по задаче.',
 'EchoBoy, H-Delay, Valhalla Delay', 'Проверить моно и убрать лишний низ из повторов.')

P('master-max', 'Premaster / Mastering', 'Многополосный максимизатор', [
 S('EQ / тон', 'FabFilter Pro-Q 4', settings='Широкие движения ±0.5–1 дБ; сначала вычитание; не пытаться максимизатором исправить баланс.'),
 S('Limiter / clipper', 'Newfangled Elevate', settings='Многополосное ограничение 1–2 дБ; медленная атака; выход выровнен по громкости.'),
 S('Контроль / анализ', 'Scepter', 'monitor', settings='Громкость LUFS и истинный пик после лимитера; сравнение с референсом; не экспорт.'),
], 'Многополосный максимизатор работает после баланса и тона. Сравнивайте на равной громкости.',
 'Ozone Maximizer, Pro-L 2, L3-16', 'Не гнаться за LUFS; проверить атаки и низ в моно.')

P('console-color', 'Drum Bus', 'Console / analog color', [
 S('Channel strip / macro', 'SA1064', settings='Один консольный характер: вход по уровню, эквалайзер широко, без тяжёлой компрессии.'),
 S('Сатурация / цвет', 'RoundTrip', settings='Лёгкая аналоговая окраска; выход выровнен, чтобы характер не обманывал громкостью.'),
 S('EQ / тон', 'FabFilter Pro-Q 4', settings='Убрать накопленную середину и конфликт с басом; широкие движения 0.5–2 дБ.'),
 S('Limiter / clipper', 'KClip 3', settings='Только пики 1–2 дБ; не использовать клиппер как компрессор шины.'),
], 'Консольный характер и лёгкая окраска, затем чистка и контроль пиков. Не складывать несколько эмуляций без причины.',
 'bx_console SSL 4000 E, NCAR, Fifth Order', 'Сравнить с обходом на равной громкости и проверить низ.')

P('master-comp', 'Premaster / Mastering', 'Точная мастер-компрессия', [
 S('EQ / тон', 'FabFilter Pro-Q 4', settings='Только вычитание; широкие движения ±0.5–1 дБ; оставить запас для компрессора.'),
 S('Компрессия / уровень', 'elysia alpha compressor', settings='Снижение 0.5–1.5 дБ; медленная атака и автоматическое восстановление; сравнить с обходом.'),
 S('Limiter / clipper', 'KClip 3', settings='Снять только редкие пики 0.5–1 дБ; не заменять лимитер компрессором.'),
 S('Контроль / анализ', 'Scepter', 'monitor', settings='Громкость LUFS, истинный пик и сравнение с референсом; не экспорт.'),
], 'Точная компрессия для мастера: сначала баланс, потом малые движения. Один компрессор, без последовательной цепочки.',
 'Shadow Hills, API 2500, Pro-C 2', 'Сохранить динамику и проверить на нескольких системах.')

P('monitor-check', 'Mix Bus / Stereo Bus', 'Мониторинг и перевод', [
 S('Контроль / анализ', 'Portable Mono Speaker Check', 'monitor', settings='Проверка на маленьком моно-динамике; не экспорт, только контроль баланса.'),
 S('Контроль / анализ', 'Abbey Road Studio 3', 'monitor', settings='Проверка в наушниках и на разных системах; не экспорт, сравнение на равной громкости.'),
 S('Контроль / анализ', 'Scepter', 'monitor', settings='Спектр, низ и громкость LUFS; не экспорт, только решения по балансу.'),
 S('Limiter / clipper', 'Volume Dealer', settings='Потолок −1 dBTP; срез пиков необязателен; сохранить чистый премастер.'),
], 'Сначала моно и маленькие системы, потом громкость. Плагины контроля не экспортируются.',
 'Metric AB, SPAN, Youlean Loudness Meter', 'Не подгонять каждый пик под референс; слушать общий баланс.')

P('stem-split', 'FX / Transitions / Sound Design', 'Разделение стема', [
 S('Creative FX', 'Remix', settings='Разделить стем на части и напечатать результат; не строить на этом постоянную обработку.'),
 S('EQ / тон', 'FabFilter Pro-Q 4', settings='Убрать конфликт выделенной части с остальным миксом; широкие движения 0.5–2 дБ.'),
 S('Limiter / clipper', 'KClip 3', settings='Только пики 1–2 дБ после печати; не поднимать громкость стема.'),
], 'Разделение и печать частей, затем чистка и контроль пиков. Это творческий инструмент, а не замена ручному балансу.',
 'UNMIX::DRUMS, RX, SplitEQ', 'Проверить фазу и не потерять низ после разделения.')

P('spring-return', 'FX / Transitions / Sound Design', 'Пружинный ревербератор', [
 S('Reverb / пространство', 'RO-SPR', 'send', settings='Посыл после фейдера, 100% обработанного; короткий хвост, срез низа 250 Гц; сухой сигнал не трогать.'),
 S('EQ / тон', 'FabFilter Pro-Q 4', 'send', settings='На возврате Send A: убрать низ и лишний верх, чтобы пружина не гудела.', bus='Send A'),
], 'Пружина на отдельном возврате: сначала короткий хвост, потом чистка. Не ставить на весь микс без нужды.',
 'The Great British Spring, Spring Time, ValhallaRoom', 'Проверить моно и убрать лишний низ из возврата.')

assert len(PRESETS)==114, len(PRESETS)

# Разделение этапа «Очистка» на понятные шаги: шумодав, де-эссер,
# убрать резкость и тюнинг. Названия плагинов однозначно говорят,
# какая это задача, поэтому переводим их без догадок.
_CLEANUP_STAGE = {
    'FabFilter Pro-DS': 'Де-эссер / sibilance',
    'Waves Sibilance': 'Де-эссер / sibilance',
    'Sssh': 'Де-эссер / sibilance',
    'bx_refinement / V3': 'Убрать резкость / de-harsh',
    'Celemony Melodyne': 'Тюнинг / pitch',
    'Waves Clarity Vx': 'Шумодав / denoise',
    'Waves Clarity Vx DeReverb': 'Шумодав / denoise',
}
for _preset in PRESETS:
    for _step in _preset['steps']:
        if _step['task'] == 'Очистка / repair':
            _step['task'] = _CLEANUP_STAGE.get(_step['name'], 'Шумодав / denoise')

# ---------------------------------------------------------------------------
# 3.28.0 upgrade pass: bring the new installed effects into the older chains.
# Step count stays unchanged; only the product and its starting note change.
# This keeps every established chain comparable with 3.27.1.
# ---------------------------------------------------------------------------
_GLOBAL_UPGRADES = {
    'FabFilter Pro-Q 3': ('FabFilter Pro-Q 4', None),
    'Newfangled Saturate': ('KClip 3', 'Drive 1–3 дБ; Soft Clip; передискретизация 4x; срезать только редкие пики; сравнить с обходом на равной громкости.'),
}
_CHAIN_UPGRADES = {
    ('curated-dbus-min', 'bx_townhouse Buss Compressor'): ('Magic Buss', 'FET/VCA/Vari-Mu по 1–2 дБ снижения; смешение 30–50%; выход выровнен; проверить атаку бочки и малого барабана.'),
    ('curated-mixbus-min', 'bx_townhouse Buss Compressor'): ('Magic Buss', 'FET/VCA/Vari-Mu по 1–2 дБ снижения; смешение 30–50%; выход выровнен; сравнить с обходом на равной громкости.'),
    ('curated-stem-analog', 'Waves API 2500'): ('Vanguard', 'Снижение 1–3 дБ; смешение 50–100%; Tube/RSX умеренно; сравнить три характера на одном уровне.'),
    ('curated-bbus-punch', 'Waves API 2500'): ('Vanguard', 'Снижение 1–3 дБ; смешение 50–100%; Tube/RSX умеренно; сохранить удар и проверить низ в моно.'),
    ('curated-fx-transition', 'Soundtoys Crystallizer'): ('Manta', 'Посыл после фейдера, 100% обработанного; движок Tape; время 1/8; обратная связь 25–35%; спектральный подавитель включён; смешение 20–35%.'),
    ('curated-synth-ambient', 'FabFilter Timeless 3'): ('Manta', 'Посыл после фейдера, 100% обработанного; движок Tape; время 1/8; обратная связь 30%; спектральный подавитель включён; смешение 25%.'),
    ('curated-slead-min', 'FabFilter Timeless 3'): ('Warm Repeats', 'Посыл после фейдера, 100%; головки Short; интенсивность 20–30%; срез низа 250 Гц, среза верха 8 кГц.'),
    ('curated-sample-chop', 'Soundtoys PrimalTap'): ('Warm Repeats', 'Посыл после фейдера, 100%; головки Short; интенсивность 20–30%; срез низа 250 Гц, среза верха 8 кГц.'),
    ('curated-synth-min', 'FabFilter Pro-R'): ('Vast', 'Посыл после фейдера, 100%; срез низа 250 Гц; смешение 10–25%; проверить моно и не размывать сухой сигнал.'),
    ('curated-fx-multitap', 'FabFilter Pro-R'): ('Vast', 'Посыл после фейдера, 100%; срез низа 250 Гц; смешение 10–25%; короткий хвост, проверить моно.'),
    ('curated-kick-modern', 'SubTec'): ('Speaker Breaker', 'Контур Neutral; Blend 50%; выход выровнен; короткие вспышки индикатора — норма; проверить низ в моно.'),
    ('curated-bass-metal', 'Waves F6 Dynamic EQ'): ('Speaker Breaker', 'Контур Neutral; Blend 50%; выход выровнен; проверить низ в моно и на маленьких колонках.'),
    ('curated-oh-bright', 'Waves F6 Dynamic EQ'): ('Velvet Crush', 'Контур Silk; Blend 50%; выход выровнен; следить за тарелками и шипящими.'),
    ('curated-agtr-min', 'bx_refinement / V3'): ('Velvet Crush', 'Контур Silk; Blend 50%; выход выровнен; убрать резкость, не делая звук тусклым.'),
    ('curated-hihat-soft', 'bx_refinement / V3'): ('Velvet Crush', 'Контур Silk; Blend 50%; выход выровнен; проверить хэт и тарелки в контексте.'),
    ('curated-master-min', 'FabFilter Pro-L 2'): ('Volume Dealer', 'Потолок −1 dBTP; срез пиков необязателен; сохранить чистый премастер; сравнить с обходом.'),
    ('curated-master-analog', 'FabFilter Pro-L 2'): ('Volume Dealer', 'Потолок −1 dBTP; срез пиков необязателен; сохранить чистый премастер; проверить на нескольких системах.'),
}
for _preset in PRESETS:
    for _step in _preset['steps']:
        _old = _step['name']
        _new, _note = _GLOBAL_UPGRADES.get(_old, (None, None))
        if _new is None:
            _new, _note = _CHAIN_UPGRADES.get((_preset['id'], _old), (None, None))
        if _new is None:
            continue
        _step['name'] = _new
        if _note:
            _step['settings'] = _note
        for _field in ('chain', 'alternatives'):
            if _old in _preset.get(_field, ''):
                _preset[_field] = _preset[_field].replace(_old, _new)
    # The chain summary was built before the upgrade pass; rebuild it.
    _parts = []
    for _lane, _label in (('source', 'Источник'), ('insert', 'Вставки'), ('send', 'Посылы'), ('monitor', 'Контроль')):
        _names = [x['name'] for x in _preset['steps'] if x['lane'] == _lane]
        if _names:
            _parts.append(_label + ': ' + ' → '.join(_names))
    _preset['chain'] = ' | '.join(_parts)

# Приводим единицы и самые частые англоязычные сокращения к русскому виду.
# Названия ручек на плагинах остаются как в интерфейсе, но пояснения — по-русски.
_SETTING_PHRASES = [
    ('Post-fader send, 100% wet', 'Посыл после фейдера, 100% обработанного'),
    ('100% wet', '100% обработанного'),
    ('Pre-delay', 'Предзадержка'),
    ('pre-delay', 'предзадержка'),
    ('HPF/LPF', 'срез низа и верха'),
    ('HPF', 'срез низа'),
    ('LPF', 'срез верха'),
    ('true-peak', 'истинный пик'),
    ('True Peak', 'истинный пик'),
    ('level-matched', 'на равной громкости'),
    ('Level-matched', 'На равной громкости'),
    ('level-match', 'выровнять громкость'),
    ('output matched', 'выход выровнен'),
    ('Output matched', 'выход выровнен'),
    ('with bypass', 'с обходом'),
    ('с bypass', 'с обходом'),
    ('bypass', 'обход'),
    ('sidechain', 'боковая цепь'),
    ('low cut', 'срез низа'),
    ('high cut', 'срез верха'),
]
for _preset in PRESETS:
    for _step in _preset['steps']:
        _v = _step.get('settings', '')
        if not _v:
            continue
        _v = re.sub(r'(\d+(?:[.,]\d+)?(?:\s*[–-]\s*\d+(?:[.,]\d+)?)?)\s*dB\s+GR', r'\1 дБ снижения', _v)
        _v = re.sub(r'\bGR\s+(\d+(?:[.,]\d+)?(?:\s*[–-]\s*\d+(?:[.,]\d+)?)?)\s*dB', r'снижение \1 дБ', _v)
        _v = re.sub(r'\bGR\b', 'снижение', _v)
        for _a, _b in _SETTING_PHRASES:
            _v = _v.replace(_a, _b)
        _v = re.sub(r'(?<![A-Za-zА-Яа-я])dB(?![A-Za-zА-Яа-я])', 'дБ', _v)
        _v = re.sub(r'(?<![A-Za-zА-Яа-я])ms(?![A-Za-zА-Яа-я])', 'мс', _v)
        _v = re.sub(r'(?<![A-Za-zА-Яа-я])kHz(?![A-Za-zА-Яа-я])', 'кГц', _v)
        _step['settings'] = _v

_SETTINGS_RU = {'Только если tuning нужен: ARA или первый insert/Transfer на чистом dry-сигнале; проверить Algorithm/Note Assignment и исправлять лишь слышимые ошибки.': 'Только если нужен тюнинг: ARA или первая вставка/перенос на чистом сухом сигнале; проверить алгоритм и назначение нот, исправлять только слышимые ошибки.', 'Опционально до обработки: через ARA/первый insert на чистом dry-сигнале поправить только явно неточные ноты и timing; не выравнивать все backing layers одинаково.': 'По желанию до обработки: через ARA или первую вставку на чистом сухом сигнале поправить только явно неточные ноты и ритм; не выравнивать все бэки одинаково.', 'External SC от kick; dip около kick fundamental.': 'Внешняя боковая цепь от бочки; провал около основной частоты бочки.', 'Начать с neutral tone; compression/FX добавлять только по задаче guitar group.': 'Начать с нейтрального тона; компрессию и эффекты добавлять только по задаче группы гитар.', 'Использовать как быстрый preview/finisher: tone и glue малыми движениями, без loudness bias.': 'Использовать как быстрое прослушивание и финишер: тон и склейка малыми движениями, без обмана громкостью.', 'Input → broad EQ → gentle compression; limiter только редкие peaks.': 'Вход → широкий эквалайзер → мягкая компрессия; лимитер только на редких пиках.', 'Drive low, Level high для tight low end.': 'Драйв низко, уровень высоко для собранного низа.', 'Clean compressed low, distorted mids/highs.': 'Чистый сжатый низ, искажённая середина и верх.', 'Только если sample нестабилен: low-level/peak control умеренно, noise не поднимать.': 'Только если сэмпл нестабилен: контроль низкого уровня и пиков умеренно, шум не поднимать.', 'Лёгкий tape density; wow/flutter почти zero, выход выровнен.': 'Лёгкая плотность ленты; детонация почти нулевая, выход выровнен.', 'Voice Timber и CLEAN; проверить artifacts.': 'Voice Timber и CLEAN; проверить артефакты.', 'Low end mono/width check.': 'Проверка моно и ширины низа.', 'Input по уровню; tone/compression умеренно, встроенные effects только по роли vocal bus.': 'Вход по уровню; тон и компрессия умеренно, встроенные эффекты только по роли вокальной шины.', 'Gentle leveling 1–3 дБ снижения, low end не раскачивать.': 'Мягкое выравнивание 1–3 дБ снижения, низ не раскачивать.', 'Gentle leveling 0.5–2 дБ снижения, сохранить breath и attack.': 'Мягкое выравнивание 0.5–2 дБ снижения, сохранить дыхание и атаку.', 'External kick trigger, Release по groove.': 'Внешний триггер от бочки, восстановление по ритму.', 'External SC, dip только в зоне kick.': 'Внешняя боковая цепь, провал только в зоне бочки.', 'Dry center не нужен для всех layers; mono-check.': 'Сухой центр не нужен для всех слоёв; проверка моно.', 'Drive → compression → broad EQ; limiter только peaks.': 'Драйв → компрессия → широкий эквалайзер; лимитер только на пиках.', 'Dark layer отдельно от dry piano.': 'Тёмный слой отдельно от сухого фортепиано.', 'Broad tonal correction до 1 дБ; harshness 1–5 кГц только по слуху.': 'Широкая коррекция тона до 1 дБ; резкость 1–5 кГц только по слуху.', 'API-style broad EQ и preamp character.': 'Широкий эквалайзер в духе API и характер предусилителя.', 'Убрать лишний sub и brittle top.': 'Убрать лишний саб и хрупкий верх.', 'Только для слоёв/микрофонов: polarity → delay → phase.': 'Только для слоёв и микрофонов: полярность → задержка → фаза.', 'Только peak control, не flatten.': 'Только контроль пиков, не выравнивать в плоскость.', 'Сначала sustain reduction, tape/shimmer минимально.': 'Сначала снижение сустейна, лента и шиммер минимально.', 'Сильный снижение, fast release; подмешать return.': 'Сильное снижение, быстрое восстановление; подмешать возврат.', 'Редкие peaks 0.5–2 дБ, oversampling при render.': 'Редкие пики 0.5–2 дБ, передискретизация при экспорте.', 'При необходимости duck только low band.': 'При необходимости подавлять только низкую полосу.', 'Выбрать fundamental и добавить mid harmonics.': 'Выбрать основную частоту и добавить гармоники середины.', 'Warm/Clean, умеренный Felt amount.': 'Тёплый/чистый, умеренное количество Felt.', 'Transparent glue 0.5–2 дБ снижения; боковая цепь срез низа при pumping.': 'Прозрачная склейка 0.5–2 дБ снижения; срез низа в боковой цепи при покачивании.', 'Thrust/SC разгружает detector от sub; снижение 1–3 дБ.': 'Thrust/боковая цепь разгружает детектор от саба; снижение 1–3 дБ.', 'Tempo-synced filter movement.': 'Движение фильтра в темпе.', 'Tempo-sync, low end не панорамировать.': 'Синхронизация с темпом, низ не панорамировать.', 'Range 6–15 дБ; Hold/Release по sustain.': 'Диапазон 6–15 дБ; удержание и восстановление по сустейну.', 'Peak control и delivery ceiling.': 'Контроль пиков и потолок при сдаче.', 'Parallel; clean sub сохранить.': 'Параллельно; чистый саб сохранить.', 'Gentle opto glue.': 'Мягкая оптическая склейка.', 'Gentle leveling 1–3 дБ снижения; сохранить envelope.': 'Мягкое выравнивание 1–3 дБ снижения; сохранить огибающую.', 'Filters и broad EQ для body/click.': 'Фильтры и широкий эквалайзер для тела и щелчка.', 'Filtered rhythmic repeats.': 'Фильтрованные ритмические повторы.', 'Filtered rhythmic repeats, 100% обработанного.': 'Фильтрованные ритмические повторы, 100% обработанного.', 'Dark spatial return.': 'Тёмный пространственный возврат.', 'Clean/edge tone, умеренная compression.': 'Чистый тон с гранью, умеренная компрессия.', 'Bus glue 0.5–2 дБ снижения, Attack сохраняет pick.': 'Склейка на шине 0.5–2 дБ снижения, атака сохраняет медиатор.', 'Broadband duck только если нужен pump.': 'Широкополосное подавление, только если нужно покачивание.', 'Broad tonal moves.': 'Широкие движения тона.', 'Broad shelves, малые moves.': 'Широкие полки, малые движения.', 'Broad mid/presence moves.': 'Широкие движения середины и присутствия.', 'Broad body/attack moves.': 'Широкие движения тела и атаки.', 'Air Band после de-essing, очень умеренно.': 'Air Band после де-эссинга, очень умеренно.', '0.5–2 дБ снижения, time constant по groove.': 'Снижение 0.5–2 дБ, постоянная времени по ритму.', 'срез низа только по необходимости; broad corrections.': 'Срез низа только по необходимости; широкие коррекции.', 'срез низа и верха на parallel return.': 'Срез низа и верха на параллельном возврате.', 'снижение 1–3 дБ, release по groove.': 'Снижение 1–3 дБ, восстановление по ритму.', 'снижение 1–2 дБ, medium Attack, Release по groove.': 'Снижение 1–2 дБ, средняя атака, восстановление по ритму.', 'Частотный SC от kick.': 'Частотная боковая цепь от бочки.', 'Фильтровать parallel return.': 'Фильтровать параллельный возврат.', 'Уменьшить sustain, сохранить attack.': 'Уменьшить сустейн, сохранить атаку.', 'Удалить rumble/резонансы, сохранить характер room.': 'Удалить низкочастотный гул и резонансы, сохранить характер комнаты.', 'Убрать лишний low-mid и место под lead.': 'Убрать лишнюю нижнюю середину и освободить место под лид.', 'Убрать инфраниз и resonant overs.': 'Убрать инфраниз и резонансные пики.', 'Убрать ring динамической полосой; сохранить body.': 'Убрать звон динамической полосой; сохранить тело.', 'Убрать boxiness и лишний rumble.': 'Убрать «коробку» и лишний низкочастотный гул.', 'Стабилизировать только плавающие low bands.': 'Стабилизировать только плавающие низкие полосы.', 'Совместить DI/amp и убрать конфликт kick.': 'Совместить DI и усилитель, убрать конфликт с бочкой.', 'Сильный crush, подмешать return.': 'Сильное разрушение, подмешать возврат.', 'После brightening/compression, 2–4 дБ reduction.': 'После осветления и компрессии снижение 2–4 дБ.', 'Подстроить attack/sustain по groove.': 'Подстроить атаку и сустейн по ритму.', 'Плотнее lead, но без лишнего noise.': 'Плотнее лид, но без лишнего шума.', 'Очистить rumble/mud и освободить kick.': 'Очистить низкочастотный гул и освободить бочку.', 'Общий shared space.': 'Общее пространство.', 'Небольшой dynamic de-harsh.': 'Небольшое динамическое снятие резкости.', 'Небольшой drive, wow/flutter минимально.': 'Небольшой драйв, детонация минимальна.', 'Минимальный transformer/tube color, выход выровнен.': 'Минимальный окрас трансформатора и лампы, выход выровнен.', 'Лёгкое denoise до artifacts.': 'Лёгкое шумоподавление до артефактов.', 'Лёгкий tube density.': 'Лёгкая ламповая плотность.', 'Лёгкий smoothing, wow/flutter минимально.': 'Лёгкое сглаживание, детонация минимальна.', 'Лёгкий preamp color; фильтры по задаче.': 'Лёгкий окрас предусилителя; фильтры по задаче.', 'Лёгкий pre de-ess при резком исходнике.': 'Лёгкий предварительный де-эссер при резком исходнике.', 'Лёгкий parallel saturation.': 'Лёгкая параллельная сатурация.', 'Лёгкий color без лишнего drift/noise.': 'Лёгкий окрас без лишнего дрейфа и шума.', 'Лёгкая saturation выше sub.': 'Лёгкая сатурация выше саба.', 'Лёгкая density после envelope.': 'Лёгкая плотность после огибающей.', 'Ловить feedback peaks.': 'Ловить пики обратной связи.', 'Короткий shared room.': 'Короткая общая комната.', 'Короткий room, фильтровать return.': 'Короткая комната, фильтровать возврат.', 'Короткий filtered slap.': 'Короткий фильтрованный отскок.', 'Короткий filtered ambience при необходимости.': 'Короткая фильтрованная атмосфера при необходимости.', 'Если kick и 808 слоятся — проверить phase.': 'Если бочка и 808 слоятся — проверить фазу.', 'Добавить harmonics, фундамент оставить clean.': 'Добавить гармоники, фундамент оставить чистым.', 'Добавить attack без раздувания sub.': 'Добавить атаку без раздувания саба.', 'Выставить input; включать только нужные stages.': 'Выставить вход; включать только нужные ступени.', 'Tempo-synced movement.': 'Движение в темпе.', 'Sustain reduction сначала.': 'Сначала снижение сустейна.', 'Split-band, 1–3 дБ reduction.': 'Многополосный режим, снижение 1–3 дБ.', 'Slap/filtered delay.': 'Короткий отскок/фильтрованная задержка.', 'Single-band/малый снижение; multiband только по проблеме.': 'Одна полоса/малое снижение; многополосный режим только по проблеме.', 'Short room, 100% обработанного.': 'Короткая комната, 100% обработанного.', 'Automation cutoff/resonance.': 'Автоматизация среза и резонанса.', 'Gentle leveling.': 'Мягкое выравнивание.', 'Granular space.': 'Гранулярное пространство.', 'Mix/parallel.': 'Смешение/параллельно.', 'Peak safety.': 'Защита от пиков.'}
for _preset in PRESETS:
    for _step in _preset['steps']:
        _v = _step.get('settings', '')
        if _v in _SETTINGS_RU:
            _step['settings'] = _SETTINGS_RU[_v]

_SETTINGS_RU.update({'100% обработанного, короткий room.': '100% обработанного, короткая комната.', '100% обработанного, предзадержка 30–80 мс, срез низа return.': '100% обработанного, предзадержка 30–80 мс, срез низа на возврате.', '100% обработанного, срез низа return, decay по темпу.': '100% обработанного, срез низа на возврате, затухание по темпу.', '100% обработанного; предзадержка отделяет crack.': '100% обработанного; предзадержка отделяет треск.', '1–2 дБ clipping.': 'Клиппинг 1–2 дБ.', '1–3 дБ split-band control.': 'Многополосное управление 1–3 дБ.', '2–5 дБ снижения или parallel crush.': 'Снижение 2–5 дБ или параллельное разрушение.', '2–5 дБ снижения, сохранить pick/finger attack.': 'Снижение 2–5 дБ, сохранить атаку медиатора и пальцев.', 'Air очень умеренно после de-harsh.': 'Воздух очень умеренно после снятия резкости.', 'Air после de-essing.': 'Воздух после де-эссинга.', 'Air после de-harsh.': 'Воздух после снятия резкости.', 'Attack + умеренно, Sustain по длине sample.': 'Атака + умеренно, сустейн по длине сэмпла.', 'Attack + умеренно; sustain не раздувать.': 'Атака + умеренно; сустейн не раздувать.', 'Attack + умеренно; низ и click обрабатывать раздельно.': 'Атака + умеренно; низ и щелчок обрабатывать раздельно.', 'Attack не самый быстрый; снижение 2–5 дБ или parallel.': 'Атака не самая быстрая; снижение 2–5 дБ или параллельно.', 'Attack/Sustain умеренно.': 'Атака/сустейн умеренно.', 'Blend с clean DI; amp даёт midrange.': 'Смешение с чистым DI; усилитель даёт середину.', 'Broad correction 0.5–2 дБ.': 'Широкая коррекция 0.5–2 дБ.', 'Broad correction до 1–2 дБ.': 'Широкая коррекция до 1–2 дБ.', 'Broad pump только по стилю.': 'Широкое покачивание только по стилю.', 'Broad shelves ≤1 дБ.': 'Широкие полки ≤1 дБ.', 'Broad ±0.25–1 дБ.': 'Широко ±0.25–1 дБ.', 'Broad ±0.5–1 дБ.': 'Широко ±0.5–1 дБ.', 'Broad ≤1 дБ.': 'Широко ≤1 дБ.', 'Corrective EQ, убрать rumble/resonances.': 'Корректирующий эквалайзер, убрать низкочастотный гул и резонансы.', 'Crush/Crunch по вкусу, Mix через return.': 'Разрушение/хруст по вкусу, смешение через возврат.', 'Drive 0.5–2 дБ; снять только пики.': 'Драйв 0.5–2 дБ; снять только пики.', 'Drive 1–3 дБ; Soft Clip; передискретизация 4x.': 'Драйв 1–3 дБ; мягкий клип; передискретизация 4x.', 'Drive 1–3 дБ; только пики.': 'Драйв 1–3 дБ; только пики.', 'Drive 20–30%; компрессия 1–2 дБ снижения; Lift 10–20%.': 'Драйв 20–30%; компрессия 1–2 дБ снижения; Lift 10–20%.', 'Drive 20–30%; сначала выровнять уровни каналов, потом окрас.': 'Драйв 20–30%; сначала выровнять уровни каналов, потом окрас.', 'Drive на parallel return, выход выровнен.': 'Драйв на параллельный возврат, выход выровнен.', 'Ducking и 100% обработанного.': 'Подавление и 100% обработанного.', 'Ducking/срез низа для разборчивости.': 'Подавление/срез низа для разборчивости.', 'Dynamic cut в мутной/гудящей зоне.': 'Динамический срез в мутной или гудящей зоне.', 'Expander Range 6–12 дБ; сохранить естественный хвост.': 'Экспандер: диапазон 6–12 дБ; сохранить естественный хвост.', 'Felt amount по аранжировке.': 'Количество Felt по аранжировке.', 'Filtered throw/slap, 100% обработанного.': 'Фильтрованный бросок/короткий отскок, 100% обработанного.', 'Filters/EQ/dynamics только по задаче.': 'Фильтры/эквалайзер/динамика только по задаче.', 'Freeze/smear умеренно.': 'Заморозка/размазывание умеренно.', 'Gain ниже solo-ожидания.': 'Усиление ниже соло-ожидания.', 'Gain умеренно, cab/IR в контексте.': 'Усиление умеренно, кабинет/импульс в контексте.', 'Granular tail, срез низа.': 'Гранулярный хвост, срез низа.', 'Harmonics выше sub.': 'Гармоники выше саба.', 'Input 1–3 дБ; Bass/Treble ±1 дБ; Auto-Level включён.': 'Вход 1–3 дБ; Bass/Treble ±1 дБ; Auto-Level включён.', 'Input по уровню, умеренный tone.': 'Вход по уровню, умеренный тон.', 'Kick боковая цепь по groove.': 'Боковая цепь от бочки по ритму.', 'LUFS/TP после limiter.': 'Громкость LUFS и истинный пик после лимитера.', 'Level-match; Mix/parallel для сохранения атаки.': 'Выровнять громкость; смешение/параллельно для сохранения атаки.', 'Leveling 2–4 дБ.': 'Выравнивание 2–4 дБ.', 'Low end не панорамировать.': 'Низ не панорамировать.', 'Low percussion не панорамировать слишком широко.': 'Низкую перкуссию не панорамировать слишком широко.', 'Mix 10–40%, выход выровнен.': 'Смешение 10–40%, выход выровнен.', 'Multi-stage dynamics умеренно.': 'Многоступенчатую динамику умеренно.', 'Multiband color умеренно.': 'Многополосный окрас умеренно.', 'Natural chamber/hall, 100% обработанного, предзадержка по перспективе.': 'Естественная камера/зал, 100% обработанного, предзадержка по перспективе.', 'Peak catcher, снижение 1–3 дБ.': 'Ловушка пиков, снижение 1–3 дБ.', 'Quality/drift/noise умеренно.': 'Качество/дрейф/шум умеренно.', 'Range 6–15 дБ, Hold/Release по хвосту.': 'Диапазон 6–15 дБ, удержание/восстановление по хвосту.', 'Ratio 2:1, снижение 0.5–2 дБ.': 'Соотношение 2:1, снижение 0.5–2 дБ.', 'Ratio 2:1, снижение 1–3 дБ.': 'Соотношение 2:1, снижение 1–3 дБ.', 'Ratio 2:1–4:1, Attack 10–30 мс, снижение 1–3 дБ.': 'Соотношение 2:1–4:1, атака 10–30 мс, снижение 1–3 дБ.', 'Ratio 2:1–4:1, Release по groove, снижение 1–4 дБ.': 'Соотношение 2:1–4:1, восстановление по ритму, снижение 1–4 дБ.', 'Ratio 3:1, снижение 2–4 дБ.': 'Соотношение 3:1, снижение 2–4 дБ.', 'Realistic hall/room, 100% обработанного.': 'Реалистичный зал/комната, 100% обработанного.', 'Room/hall по перспективе.': 'Комната/зал по перспективе.', 'Thrust/боковая цепь разгружает детектор от саба; снижение 1–3 дБ.': 'Thrust/боковая цепь разгружает детектор от саба; снижение 1–3 дБ.', 'Voice Timber и CLEAN; проверить артефакты.': 'Voice Timber и CLEAN; проверить артефакты.', 'Выровнять слои до dynamics.': 'Выровнять слои до динамики.', 'Громкость LUFS, истинный пик, стерео и референсы; не экспорт.': 'Громкость LUFS, истинный пик, стерео и референсы; не экспортировать.', 'Групповой лёгкий de-ess.': 'Групповой лёгкий де-эссер.', 'Если envelope нестабильна.': 'Если огибающая нестабильна.', 'Короткий/средний plate, срез низа.': 'Короткая/средняя пластина, срез низа.', 'Лёгкая density.': 'Лёгкая плотность.', 'Лёгкие harmonics для маленьких систем.': 'Лёгкие гармоники для маленьких систем.', 'Лёгкие harmonics; низ не перегружать.': 'Лёгкие гармоники; низ не перегружать.', 'Лёгкий color.': 'Лёгкий окрас.', 'Малый Amount для presence.': 'Малое количество Amount для присутствия.', 'Малый Amount; выровнять громкость.': 'Малое количество Amount; выровнять громкость.', 'Малый Mix.': 'Малое смешение.', 'Малый снижение для density.': 'Малое снижение для плотности.', 'Медленная modulation.': 'Медленная модуляция.', 'Минимальный drive.': 'Минимальный драйв.', 'Многоступенчатую dynamics использовать умеренно.': 'Многоступенчатую динамику использовать умеренно.', 'На копии или отдельном layer.': 'На копии или отдельном слое.', 'На равной громкости references.': 'Референсы на равной громкости.', 'Начать с малого Amount.': 'Начать с малого значения Amount.', 'Освободить спектр под mix.': 'Освободить спектр под микс.', 'Оставить немного естественной ambience.': 'Оставить немного естественной атмосферы.', 'Очень широкие малые moves.': 'Очень широкие малые движения.', 'Плавное leveling, снижение 2–5 дБ.': 'Плавное выравнивание, снижение 2–5 дБ.', 'Проверить width/mono, не расширять без причины.': 'Проверить ширину и моно, не расширять без причины.', 'Проверить итоговый loudness и истинный пик.': 'Проверить итоговую громкость и истинный пик.', 'Работать только нужными bands.': 'Работать только нужными полосами.', 'Расширять только нужные bands.': 'Расширять только нужные полосы.', 'Сначала выровнять ноты без изменения attack.': 'Сначала выровнять ноты без изменения атаки.', 'Сохранить sustain, не обрезать ноты.': 'Сохранить сустейн, не обрезать ноты.', 'Сохранить удачный seed/preset.': 'Сохранить удачное зерно/пресет.', 'Спектр 1/3 октавы, контроль низа, громкость LUFS; не экспорт.': 'Спектр 1/3 октавы, контроль низа, громкость LUFS; не экспортировать.', 'Сравнение A/B на равной громкости с двумя референсами; не экспорт.': 'Сравнение A/B на равной громкости с двумя референсами; не экспортировать.', 'Страховка коротких peaks.': 'Страховка коротких пиков.', 'Только fizz/harshness.': 'Только шипение и резкость.', 'Только нестабильные bands, 1–3 дБ снижения.': 'Только нестабильные полосы, 1–3 дБ снижения.', 'Только общие S-peaks.': 'Только общие пики шипящих.', 'Укротить fizz динамически.': 'Укротить шипение динамически.', 'Укротить отдельные 6–12 кГц peaks.': 'Укротить отдельные пики 6–12 кГц.', 'Умеренно; следить за breaths.': 'Умеренно; следить за дыханием.', 'Финальный de-ess.': 'Финальный де-эссер.', 'Финальный limiter/истинный пик.': 'Финальный лимитер/истинный пик.', 'снижение 2–4 дБ; следить за crack.': 'Снижение 2–4 дБ; следить за треском.', 'снижение 3–6 дБ для ровного stack.': 'Снижение 3–6 дБ для ровного стека.', 'срез низа и верха и конфликт с vocal.': 'Срез низа и верха, проверить конфликт с вокалом.', 'срез низа/динамический cut только по проблеме.': 'Срез низа и динамический срез только по проблеме.'})
for _preset in PRESETS:
    for _step in _preset['steps']:
        _v = _step.get('settings', '')
        if _v in _SETTINGS_RU:
            _step['settings'] = _SETTINGS_RU[_v]

_SETUP_CONTROL_RU = {
 'curated-kick-min': ('Прозрачная базовая цепь. InPhase включать только при нескольких слоях или микрофонах.', 'Проверить с басом и в моно; сохранить удар.'),
 'curated-kick-modern': ('Для поп-, хип-хоп- и электронной музыки: сначала фаза, затем огибающая и фундамент.', 'Не добавлять саб, если проблема вызвана фазой или аранжировкой.'),
 'curated-kick-rock': ('Напористая цепь для живой бочки или бочки с добавленным сэмплом.', 'Не делать щелчок в соло слишком ярким; проверять под гитарами.'),
 'curated-snare-min': ('Чистая цепь с пластинчатым ревербератором в отдельном посыле.', 'Не заглушить тихие удары (ghost notes) гейтом.'),
 'curated-snare-pop': ('Для плотного современного малого барабана и хлопка.', 'Проверить верх в моно и вместе с хай-хэтом.'),
 'curated-snare-rock': ('Характерная рок-цепь с параллельным пластинчатым ревербератором.', 'Слушать, как после сатурации в микрофон малого попадают тарелки.'),
 'curated-toms-min': ('Естественный контроль том-томов без жёсткого обрезания хвоста.', 'Проверить фазу с оверхедами.'),
 'curated-toms-modern': ('Для плотных том-томов в поп- и рок-музыке и перкуссии.', 'Не делать все том-томы одинаковыми по длине.'),
 'curated-perc-creative': ('Ритмическое движение для дополнительной перкуссии.', 'Основной грув должен оставаться читаемым без эффектов.'),
 'curated-oh-min': ('Минимальная обработка с сохранением стереокартины.', 'Проверить фазу с близкими микрофонами малого и бочки.'),
 'curated-oh-vintage': ('Мягкий винтажный тон для рока и ретро.', 'Не потерять атаку и центр малого барабана.'),
 'curated-oh-bright': ('Яркий, но контролируемый верх.', 'Воздух не должен возвращать резкость.'),
 'curated-room-natural': ('Сохраняет естественную комнату.', 'Сверить фазу и время с близкими микрофонами.'),
 'curated-room-crush': ('Отдельный параллельный возврат для энергии; сухая комната сохраняется.', 'Проверить задержку и фазу параллельного возврата.'),
 'curated-room-tight': ('Для слишком длинной или захламлённой комнаты.', 'Не делать комнату полностью безжизненной.'),
 'curated-dbus-min': ('Классический удар и склейка без лишних ступеней.', 'Если бочка стала меньше — замедлить атаку или уменьшить снижение.'),
 'curated-dbus-api': ('Напористая цепь для шины барабанов.', 'Проверить стереосвязь и устойчивость низа.'),
 'curated-dbus-parallel': ('Параллельная цепь для плотности при сохранении сухих атак.', 'Параллельный возврат не должен фазово ослаблять сухие барабаны.'),
 'curated-bass-min': ('Универсальная цепь для поп- и рок-музыки.', 'Проверить сабовые ноты и соотношение с бочкой.'),
 'curated-bass-rock': ('Тон усилителя с контролируемым фундаментом.', 'Совместить фазу DI и усилителя.'),
 'curated-bass-metal': ('Плотный бас для метала и прогрессива.', 'Низ держать в моно; слушать под гитарами.'),
 'curated-808-min': ('Чистый устойчивый 808 без лишней стереоширины.', 'Проверить моно и высоту каждой ноты.'),
 'curated-808-phone': ('Гармоники вместо простого увеличения саба.', 'Сравнивать на колонке с ограниченной полосой.'),
 'curated-808-kick': ('Частотно-зависимое подавление обычно прозрачнее общего сжатия.', 'Восстановление настроить по груву; подавление не должно быть слышно.'),
 'curated-vocal-min': ('Минимальная профессиональная вокальная цепь.', 'Сначала склейка дублей и усиление фрагментов (Clip Gain); Melodyne нужен только при слышимых ошибках высоты и ритма и всегда идёт до эквалайзера и динамики.'),
 'curated-vocal-modern': ('Последовательные FET и оптический компрессоры плюс два отдельных эффекта в посылах.', 'Автоматизация громкости до компрессии часто лучше дополнительного снижения.'),
 'curated-vocal-fast': ('Быстрая цепь с одним основным вокальным макросом.', 'Не добавлять вторую полную канальную линейку поверх HVX.'),
 'curated-bvox-min': ('Широкие, но контролируемые бэк-вокалы.', 'Ведущий вокал должен оставаться впереди и в центре.'),
 'curated-bvox-clean': ('Быстрый чистый стек с отдельными посылами ширины и комнаты.', 'Melodyne применять только к нужным дублям до групповой обработки; низ бэк-группы держать уже и тише ведущего.'),
 'curated-bvox-fast': ('Минимум окон и готовый тон бэк-вокала.', 'Не использовать макрос для исправления отдельного резонанса.'),
 'curated-speech-min': ('Прозрачная цепь для начитки.', 'Шумоподавление всегда до компрессии.'),
 'curated-speech-fast': ('Самый быстрый вариант для подкаста и YouTube.', 'SPEAKMIX уже содержит несколько ступеней — не дублировать их автоматически.'),
 'curated-speech-room': ('Для домашней записи с выраженной комнатой.', 'Остановиться до появления водянистых и фазовых артефактов.'),
 'curated-egtr-clean': ('Читаемая чистая гитара с короткими посылами.', 'Сохранить динамику медиатора.'),
 'curated-egtr-rock': ('Готовый рок-ритм без лишней постобработки.', 'Двойные партии лучше реального расширителя.'),
 'curated-egtr-metal': ('Собранная цепь для сильного перегруза.', 'Не делать две гитары шире фазовым расширителем.'),
 'curated-agtr-min': ('Минимальная естественная цепь.', 'Не вырезать всё тело на 100–300 Гц.'),
 'curated-agtr-pop': ('Поп-акустика с контролируемой яркостью.', 'Следить за конфликтом с вокалом на 2–6 кГц.'),
 'curated-agtr-cinematic': ('Отдельный кинематографичный слой, а не обязательная обработка сухой гитары.', 'При сильном Felt лучше оставить сухую копию отдельно.'),
 'curated-piano-min': ('Минимальная естественная цепь.', 'Проверить стереониз и шум педали.'),
 'curated-piano-pop': ('Плотное фортепиано под ведущим вокалом.', 'Не занимать всю середину и всё стереополе.'),
 'curated-piano-cinematic': ('Интимная фактура Felt и кинематографичный слой.', 'Длинный хвост фильтровать и автоматизировать.'),
 'curated-synth-min': ('Минимальная обработка готового синтового пресета.', 'Сначала исправить сам пресет, потом добавлять плагины.'),
 'curated-synth-rhythm': ('Ритмическая электронная цепь.', 'Пульсация должна поддерживать грув, а не скрывать гармонию.'),
 'curated-synth-ambient': ('Отдельные посылы задержки и реверберации для развивающейся подложки.', 'Проверить моно и убрать лишний низкий хвост.'),
 'curated-strings-min': ('Сохраняет естественную динамику.', 'Не выравнивать оркестровую динамику до плоскости.'),
 'curated-strings-warm': ('Тёплая кинематографичная цепь.', 'Сохранять атаку смычков и глубину секций.'),
 'curated-strings-dark': ('Специальный слой для трейлеров и эмбиента, не замена естественным струнным.', 'Печатать слой отдельно и фильтровать под сухой ансамбль.'),
 'curated-fx-transition': ('Управляемый подъём и спад.', 'Обратную связь и резонанс контролировать лимитером.'),
 'curated-fx-granular': ('Записывать лучшие фрагменты в аудио.', 'Спектральные эффекты могут размыть атаки.'),
 'curated-fx-random': ('Простой творческий пресет со случайностью.', 'Не оставлять все случайные модули на максимуме.'),
 'curated-stem-min': ('Прозрачная цепь для стемов.', 'Не дублировать тяжёлую обработку отдельных дорожек.'),
 'curated-stem-analog': ('Характерный пресет для стема или шины.', 'Выравнивать громкость после каждой нелинейной ступени.'),
 'curated-stem-fast': ('Один универсальный процессор вместо длинной цепи.', 'Не ставить второй финишер шины следом.'),
 'curated-mixbus-min': ('Минимальная склейка и контроль пиков.', 'Если будет отдельный мастеринг — сохранить чистый премастер.'),
 'curated-mixbus-clean': ('Прозрачная цепь микс-шины без финального ограничения громкости.', 'Плагины контроля не экспортировать.'),
 'curated-mixbus-analog': ('Один эквалайзер, один компрессор и одна ступень окраски.', 'Не складывать несколько аналоговых эмуляций без причины.'),
 'curated-master-min': ('Эквалайзер при необходимости и лимитер в конце цепи обработки.', 'Сравнивать с референсами на одинаковой громкости.'),
 'curated-master-clean': ('Распределяет контроль пиков между клиппером и лимитером.', 'Не гнаться за LUFS ценой атак малого барабана и вокала.'),
 'curated-master-analog': ('Осторожная аналоговая окраска до прозрачного лимитера.', 'Выравнивать громкость после каждой ступени и сохранять динамику.'),
 'curated-hihat-min': ('Минимальная обработка близкого хай-хэта и тарелок.', 'Не делать хай-хэт шире и ярче автоматически.'),
 'curated-hihat-soft': ('Смягчает цифровой и колкий верх.', 'Сравнивать на одинаковой громкости.'),
 'curated-hihat-character': ('Для контролируемой яркости и проверки стерео.', 'Следить за шипящими вокала в той же зоне.'),
 'curated-perc-min': ('Чистая цепь для конг, шейкеров и дополнительной перкуссии.', 'Сохранять грув и различия ударов.'),
 'curated-perc-move': ('Для второстепенных перкуссионных слоёв.', 'Эффект не должен менять основной грув.'),
 'curated-perc-character': ('Более плотная и выразительная перкуссия.', 'Контролировать хрупкий верх после драйва.'),
 'curated-loop-min': ('Минимальная обработка готового барабанного лупа.', 'Не разрушать исходный грув.'),
 'curated-loop-tight': ('Для слишком гулкого или размытого лупа.', 'Не убирать всю атмосферу помещения.'),
 'curated-loop-crush': ('Параллельная агрессивная обработка.', 'Проверить фазу и задержку параллельной ветки.'),
 'curated-sbass-min': ('Для обычного синтезаторного баса, не обязательно 808.', 'Низ держать в моно и проверять с бочкой.'),
 'curated-sbass-sidechain': ('Частотно-зависимое или общее подавление — по задаче.', 'Восстановление настраивать по груву.'),
 'curated-sbass-character': ('Для зернистой середины без разрушения саба.', 'Искажённую ветку полезно обрезать снизу.'),
 'curated-bbus-min': ('Собирает несколько басовых слоёв.', 'Проверить фазу всех низких слоёв.'),
 'curated-bbus-punch': ('Характерная шина для низа в рок- и электронной музыке.', 'Не раздувать нижнюю середину.'),
 'curated-bbus-fast': ('Один процессор шины вместо длинной цепи.', 'Не добавлять второй финишер подряд.'),
 'curated-vbus-min': ('Лёгкая склейка для группы ведущего и бэк-вокала.', 'Не исправлять шиной проблему одной дорожки.'),
 'curated-vbus-character': ('Плотная отполированная вокальная группа.', 'Выравнивать громкость и следить за шипящими.'),
 'curated-vbus-fast': ('Универсальный финишер вокальной группы.', 'Не дублировать индивидуальные вокальные цепи.'),
 'curated-gbus-min': ('Склейка для нескольких гитарных дорожек.', 'Не исправлять общий шипящий верх только эквалайзером шины.'),
 'curated-gbus-rock': ('Плотная рок-группа.', 'Слушать середину под вокалом.'),
 'curated-gbus-fast': ('Один процессор для тона и склейки.', 'Сохранить чистую версию шины.'),
 'curated-keys-min': ('Для Rhodes, Wurlitzer и органа.', 'Не убирать характерную нижнюю середину целиком.'),
 'curated-keys-vintage': ('Винтажная окраска и движение.', 'Проверка моно при модуляции.'),
 'curated-keys-pop': ('Быстрый отполированный звук клавиш.', 'Освободить место для ведущего вокала.'),
 'curated-slead-min': ('Сфокусированный синтовый лид.', 'Низ и стерео не должны мешать вокалу.'),
 'curated-slead-rhythm': ('Движение и пульсация для арпеджио и щипковых.', 'Не размывать атаку длинной задержкой.'),
 'curated-slead-character': ('Плотный широкий лид с сухим центром.', 'Проверить моно и сохранить центр.'),
 'curated-synthbus-min': ('Склейка для слоёв и клавиш.', 'Не выравнивать все слои до плоскости.'),
 'curated-synthbus-sidechain': ('Для группы электронных синтов.', 'Сохранять грув и совместимость с моно.'),
 'curated-synthbus-fast': ('Универсальный финишер.', 'Не добавлять лишний лимитер до мастеринга.'),
 'curated-brass-min': ('Сохраняет естественную динамику.', 'Не убирать дыхание и атаку полностью.'),
 'curated-brass-cinematic': ('Плотные медные для трейлера и кино.', 'Не делать медные постоянной стеной.'),
 'curated-woodwind-warm': ('Мягкая интимная обработка.', 'Сохранять артикуляцию.'),
 'curated-orch-min': ('Минимальная обработка полного ансамбля.', 'Не исправлять мастер-цепью проблемы отдельных секций.'),
 'curated-orch-cinematic': ('Осторожный кинематографичный финиш.', 'Сохранять пик-фактор и глубину.'),
 'curated-orch-dark': ('Специальный слой, не универсальный оркестровый пресет.', 'Использовать параллельно с чистым ансамблем.'),
 'curated-sample-min': ('Минимальная подготовка сэмпла.', 'Сначала проверить темп, высоту и фазу.'),
 'curated-sample-lofi': ('Фактура кассеты и фильтрованной записи.', 'Оставлять возможность вернуть сухой сэмпл.'),
 'curated-sample-chop': ('Для ресэмплинга и переходов.', 'Записывать лучшие фрагменты в аудио.'),
}
for _preset in PRESETS:
    _pair = _SETUP_CONTROL_RU.get(_preset['id'])
    if _pair:
        _preset['setup'], _preset['control'] = _pair
