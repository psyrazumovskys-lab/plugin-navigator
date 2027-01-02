# -*- coding: utf-8 -*-
OUT=[]
def C(n,r,h,s,t,p,e='Сверено с официальным руководством'): return dict(name=n,role=r,hear=h,start=s,tooFar=t,place=p,evidence=e)
CTL=[C('Gain','Усиление полосы','От −30 до +30 дБ','±3 дБ','±30 дБ — край','центр'),
 C('Freq','Частота полосы','Центр колокола или середина склона полки','По проблеме','—','центр'),
 C('Q','Ширина','Для колоколов ширина, для полок и срезов крутизна','1,0','Высоко — узко','центр'),
 C('Type','Тип фильтра','Меню доступных типов для полосы','Bell','—','центр'),
 C('On/Off','Включение полосы','Включает и выключает полосу','On у рабочей','—','слева'),
 C('Gain Fader','Общий уровень','Уменьшает уровень всего плагина','0 дБ','—','справа'),
 C('Trim','Трим','Подрезает уровень по запасу до шкалы','По клип-индикатору','—','справа'),
 C('Output Meters','Выходные метры','Уровень левого и правого канала от 0 до −30 дБ','Наблюдение','—','справа'),
 C('Peak Hold','Пиковый удерж','Держит максимум до сброса кликом','Наблюдение','—','справа'),
 C('Design Method','Метод расчёта','Normal, Accurate или Low-Ripple','Normal','Low-Ripple — больше задержка','слева')]
def emit(n,what,why,hear,diff,flow,struct,ctl,work,quick,mis,url,doc):
    OUT.append((n,dict(controlStatus='Карта по конкретному продукту',sourceUrl=url,
      controlNote='Названия ручек сверены с официальным руководством; в карточке только реальные элементы интерфейса.',
      flow=flow,structure=struct,controls=ctl,workflow=work,quickStart=quick,mistakes=mis),
      dict(what=what,why=why,hear=hear,diff=diff,sources=[url,doc])))
for n,kind,ch in [('LinEQ Broadband Mono','broadband','моно'),('LinEQ Broadband Stereo','broadband','стерео'),('LinEQ Lowband Mono','lowband','моно'),('LinEQ Lowband Stereo','lowband','стерео')]:
    if kind=='broadband':
        fr='НЧ-полоса 21–1000 Гц и полосы 1–5 от 258 Гц до 21 964 Гц'; q='НЧ-полоса 0,60–2, полосы 1–5 0,26–6,5'
    else:
        fr='все полосы от 10 до 600 Гц'; q='все полосы 0,26–6,5'
    emit(n, f'{n} — компонент Waves LinEQ, линейно-фазовый эквалайзер на {ch}: {fr}. У каждой полосы свои Gain (−30…+30 дБ), Freq, Q ({q}), Type и On/Off. В общем разделе Gain Fader уменьшает уровень, Trim подрезает запас до шкалы по клип-индикатору, метры показывают выход от 0 до −30 дБ с пиковым удержанием, Design Method выбирает метод расчёта — Normal, Accurate или Low-Ripple.',
      'Править спектр без фазовых искажений на мастере.',
      'Полка +2 дБ на 120 Гц с Q 1,2 и колокол −2 дБ на 3 кГц дают ровный, чистый тон.',
      'Против обычного EQ: линейная фаза, но с задержкой и требовательнее к CPU.',
      ['Вход → полосы → общий уровень → выход.'],
      [{'block':'Полосы','text':'Gain, Freq, Q, Type, On/Off.'},{'block':'Уровень','text':'Gain Fader и Trim.'},{'block':'Контроль','text':'Output Meters и Peak Hold.'},{'block':'Расчёт','text':'Design Method.'}],
      CTL,['Выбрать Design Method.','Включить нужные полосы.','Freq по проблеме.','Gain ±3 дБ.','Q по ширине.','Trim по клип-индикатору.'],
      ['Полка +2 дБ на 120 Гц, Q 1,2.','Trim при загорании клип-индикатора.'],
      [{'text':'Gain Fader вместо Trim','fix':'Уровень уходит в минус без причины.'},{'text':'Q 6,5 на широком гуле','fix':'Узкая дырка вместо коррекции.'}],
      'https://www.waves.com/plugins/lineq','https://assets.wavescdn.com/pdf/plugins/linear-phase-eq.pdf')
