# -*- coding: utf-8 -*-
OUT=[]
def C(n,r,h,s,t,p,e='Сверено с официальным руководством'): return dict(name=n,role=r,hear=h,start=s,tooFar=t,place=p,evidence=e)
CTL=[
 C('Band Select','Выбор полосы','Активная полоса для ручек','Полоса по проблеме','—','слева'),
 C('Band On/Off','Включение полосы','Выключает полосу целиком','On у рабочей','—','слева'),
 C('Filter Type','Тип фильтра','Cut, shelf или bell в зависимости от полосы','Bell','—','центр'),
 C('Frequency','Частота','16 Гц–21 357 Гц, шаг в одну шестнадцатую тона','По проблеме','—','центр'),
 C('Gain','Усиление','От −18 до +18 дБ шагом 0,1 дБ','±3 дБ','±18 дБ — край','центр'),
 C('Q','Ширина','Bell 0,26–6,5; shelf и cut 0,71–1,41','Bell 1,0','6,5 — очень узко','центр'),
 C('Output Gain','Выход','Уровень после эквалайзера','0 дБ','+12 дБ — клип','справа'),
 C('Auto Trim','Автотрим','Подгоняет уровень по пиковым показаниям метров','Вкл. по вкусу','—','справа'),
 C('Control Mode','Каналы','Stereo linked или dual mono','Linked на стерео','Dual mono без нужды — развал','справа'),
]
def card(name,what,why,hear,diff,flow,structure,controls,workflow,quick,mistakes):
    OUT.append((name,dict(controlStatus='Карта по конкретному продукту',sourceUrl='https://www.waves.com/plugins/renaissance-equalizer',
      controlNote='Названия ручек сверены с официальным руководством; в карточке только реальные элементы интерфейса.',
      flow=flow,structure=structure,controls=controls,workflow=workflow,quickStart=quick,mistakes=mistakes),
      dict(what=what,why=why,hear=hear,diff=diff,sources=['https://www.waves.com/plugins/renaissance-equalizer','https://assets.wavescdn.com/pdf/plugins/renaissance-equalizer.pdf'])))
S=[{'block':'Полосы','text':'Band Select, Band On/Off, Filter Type.'},{'block':'Форма','text':'Frequency, Gain, Q.'},{'block':'Уровень','text':'Output Gain и Auto Trim.'},{'block':'Каналы','text':'Control Mode.'}]
W=['Выбрать полосу.','Filter Type по задаче.','Frequency по проблеме.','Gain ±3 дБ.','Q по ширине.','Output Gain по уровню.']
M=[{'text':'Q 6,5 на широком гуле','fix':'Вырезается узкая дырка.'},{'text':'Gain +18 дБ','fix':'Клип и резонанс.'}]
for n,b,ch in [('REQ 2 Mono','две','моно'),('REQ 2 Stereo','две','стерео'),('REQ 4 Mono','четыре','моно'),('REQ 4 Stereo','четыре','стерео'),('REQ 6 Mono','шесть','моно'),('REQ 6 Stereo','шесть','стерео')]:
    card(n, f'{n} — компонент Waves Renaissance EQ на {b} полосы: параметрический эквалайзер с мягким аналоговым характером. У каждой полосы свои Frequency (16 Гц–21 357 Гц), Gain (−18…+18 дБ шагом 0,1 дБ), Q и Filter Type, полосы переключаются кнопкой Band On/Off. Крайние полосы умеют срезы, полки и колокол, средние — полки и колокол. На выходе Output Gain и Auto Trim, режим Control Mode переключает {ch}-работу между связанными каналами и раздельными.',
      'Мягкая коррекция тона с музыкальными полками и срезами.',
      'Полка +2 дБ на 120 Гц и срез −3 дБ на 5 кГц с Q 1,0 дают вес и убирают резкость.',
      'Против Q10: меньше полос, но полки и срезы с характерным подъёмом на сгибе.',
      ['Вход → полосы → выход.'], S, CTL, W,
      ['Frequency 120 Гц, Gain +2 дБ.','Срез 5 кГц, Q 1,0.'],
      M)
