# -*- coding: utf-8 -*-
OUT=[]
def C(n,r,h,s,t,p,e='Сверено с официальным руководством'): return dict(name=n,role=r,hear=h,start=s,tooFar=t,place=p,evidence=e)
def emit(n,what,why,hear,diff,flow,struct,ctl,work,quick,mis,url,doc):
    OUT.append((n,dict(controlStatus='Карта по конкретному продукту',sourceUrl=url,
      controlNote='Названия ручек сверены с официальным руководством; в карточке только реальные элементы интерфейса.',
      flow=flow,structure=struct,controls=ctl,workflow=work,quickStart=quick,mistakes=mis),
      dict(what=what,why=why,hear=hear,diff=diff,sources=[url,doc])))
EQ=[C('Low Band Boost','Подъём низа','0–11, до 18 дБ подъёма','2','11 — предел','слева'),
 C('Low Band Atten','Срез низа','0–11, до 18 дБ ослабления','0','11 — низ убран','слева'),
 C('Low Band Frequency','Частота низа','20, 30, 60 или 100 Гц','30 Гц','100 Гц — трогает низ середины','слева'),
 C('Hi Bell Boost','Подъём верха','0–11, до 20 дБ','2','11 — предел','центр'),
 C('Hi Bell Bandwidth (Q)','Ширина верха','0 — остро, 11 — широко','0','11 — широко, размазано','центр'),
 C('Hi Bell Frequency','Частота верха','3, 4, 5, 8, 10, 12 или 16 кГц','8 кГц','16 кГц — только воздух','центр'),
 C('High Shelf Atten','Срез верха','0–11, до 18 дБ','0','11 — верх убран','справа'),
 C('High Shelf Frequency (Atten Sel)','Частота среза верха','5, 10 или 20 кГц','20 кГц','5 кГц — глухо','справа'),
 C('In','Включение','Выключает эквалайзер, оставляя аналоговое моделирование','On','—','справа'),
 C('Mains','Питание','Шум и фон блока питания: Off, 50 или 60 Гц','60 Гц','Off — чисто','справа'),
 C('Gain','Выход','От −18 до +18 дБ','0 дБ','+18 дБ — клип','справа')]
HEQ=[C('Band On/Off','Включение полосы','Семь полос, каждая включается отдельно','On у рабочей','—','слева'),
 C('Type','Тип фильтра','US Vintage, UK Vintage 1 и 2, US Modern, UK Modern, Digital 1 и 2','US Vintage','—','центр'),
 C('Frequency','Частота','16 Гц–21 096 Гц','По проблеме','—','центр'),
 C('Gain','Усиление','±18 дБ на полосу','±3 дБ','±18 дБ — край','центр'),
 C('Q','Ширина','1–100; в Digital 1 меняет наклон, а не ширину','1–2','100 — точечно','центр'),
 C('Input Fader','Вход','От +12 до −30 дБ','0 дБ','−30 дБ — тихо','слева'),
 C('Output Fader','Выход','Уровень после эквалайзера','0 дБ','—','справа'),
 C('MS Mode','Режим Mid/Side','В MS левый фейдер правит Mid, правый — Sides','Stereo','MS без нужды — сложнее','справа')]
AN=[C('Analyzer Show','Анализатор','Включает спектр','Вкл. при настройке','—','справа'),
 C('Analyzer In','Вход анализатора','Жёлтый график входа','По вкусу','—','справа'),
 C('Analyzer Out','Выход анализатора','Синий график выхода','По вкусу','—','справа'),
 C('Analyzer L/M','Левый или Mid','Левый канал в стерео, Mid в M/S','По вкусу','—','справа'),
 C('Analyzer R/S','Правый или Sides','Правый канал в стерео, Sides в M/S','По вкусу','—','справа'),
 C('Freeze','Стоп-кадр','Останавливает график','По вкусу','—','справа')]
for n,ch in [('PuigTec EQP-1A','моно и стерео'),('PuigTec EQP1A Mono','моно'),('PuigTec EQP1A Stereo','стерео')]:
    emit(n, f'{n} — компонент Waves PuigTec EQs, пассивный ламповый эквалайзер EQP-1A на {ch}: низ и верх с отдельными подъёмом и срезом. Low Band Boost и Low Band Atten работают на одной из четырёх частот (20, 30, 60, 100 Гц) и дают тот самый резонансный низ при одновременном подъёме и срезе. Hi Bell Boost с шириной и частотой отвечает за верх, High Shelf Atten с выбором 5, 10 или 20 кГц — за срез, In выключает обработку, Mains добавляет фон питания, Gain правит выход.',
      'Тёплый низ и гладкий верх в стиле лампового пассивного эквалайзера.',
      'Low Band Boost 3 и Low Band Atten 3 на 60 Гц дают плотный низ без гула, Hi Bell Boost 2 на 8 кГц — воздух.',
      'Против обычного EQ: подъём и срез одной частоты работают одновременно, давая резонансную полку.',
      ['Вход → низ → верх → выход.'], [{'block':'Низ','text':'Low Band Boost, Atten, Frequency.'},{'block':'Верх','text':'Hi Bell Boost, Bandwidth, Frequency.'},{'block':'Срез','text':'High Shelf Atten и Frequency.'},{'block':'Прочее','text':'In, Mains, Gain.'}],
      EQ, ['Поставить In On.','Low Band Frequency 60 Гц.','Low Band Boost 3.','Low Band Atten 3.','Hi Bell Frequency 8 кГц.','Gain по уровню.'],
      ['Low Band Boost и Atten по 3 на 60 Гц.','Hi Bell Boost 2 на 8 кГц.'],
      [{'text':'Подъём без среза на низе','fix':'Низ гудит вместо плотности.'},{'text':'Mains 60 Гц в чистом миксе','fix':'Появляется фон.'}],
      'https://www.waves.com/plugins/puigtec-eqs','https://midimanuals.com/manuals/waves_audio/puigtec_eqp-1a/user_manual/puigtec-eqp-1a.pdf')
for n,ch,an in [('H-EQ Mono','моно',[]),('H-EQ Stereo','стерео',AN),('H-EQ-Light Mono','моно без анализатора и аналоговой секции',[]),('H-EQ-Light Stereo','стерео без анализатора и аналоговой секции',AN[:0])]:
    emit(n, f'{n} — компонент Waves H-EQ, гибридный эквалайзер на семь полос: {ch}. У каждой полосы свои Type, Frequency, Gain, Q и кнопка включения; типы фильтра — US Vintage, UK Vintage 1 и 2, US Modern, UK Modern, Digital 1 и 2. Частоты от 16 Гц до 21 096 Гц, усиление ±18 дБ, Q от 1 до 100, причём в Digital 1 Q меняет наклон, а не ширину. Input Fader и Output Fader правят уровни, MS Mode переключает стерео на Mid/Side{" , анализатор показывает вход, выход и каналы" if an else ""}.',
      'Гибридная окраска: несколько характеров фильтра в одном эквалайзере.',
      'UK Vintage 2 на 2,5 кГц с Q 1 и срезом −3 дБ убирает резкость, оставляя характер.',
      'Против обычного EQ: семь типов фильтра на выбор в каждой полосе.',
      ['Вход → полосы → выход.'], [{'block':'Полосы','text':'Type, Frequency, Gain, Q.'},{'block':'Уровни','text':'Input Fader и Output Fader.'},{'block':'Каналы','text':'MS Mode.'},{'block':'Анализ','text':'Analyzer Show и графики.' if an else 'Анализатора нет.'}],
      HEQ+an, ['Выбрать тип фильтра.','Frequency по проблеме.','Gain ±3 дБ.','Q 1–2.','Input Fader 0 дБ.','Output Fader по уровню.'],
      ['Type UK Vintage 2, Frequency 2,5 кГц, Gain −3 дБ.','Q 1 на широкой проблеме.'],
      [{'text':'Q 100 на широком гуле','fix':'Узкая дырка вместо коррекции.'},{'text':'Digital 1 с ожиданием узкой полосы','fix':'Q меняет наклон, а не ширину.'}],
      'https://www.waves.com/plugins/h-eq','https://assets.wavescdn.com/pdf/plugins/h-eq-hybrid-equalizer.pdf')
