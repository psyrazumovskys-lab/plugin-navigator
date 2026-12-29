# -*- coding: utf-8 -*-
OUT=[]
def C(n,r,h,s,t,p,e='Сверено с официальным руководством'): return dict(name=n,role=r,hear=h,start=s,tooFar=t,place=p,evidence=e)
def card(name, what, why, hear, diff, flow, structure, controls, workflow, quick, mistakes, src, src2):
    g=dict(controlStatus='Карта по конкретному продукту', sourceUrl=src,
           controlNote='Названия ручек сверены с официальным руководством; в карточке только реальные элементы интерфейса.',
           flow=flow, structure=structure, controls=controls, workflow=workflow, quickStart=quick, mistakes=mistakes)
    T=dict(what=what, why=why, hear=hear, diff=diff, sources=[src, src2])
    OUT.append((name,g,T))

card('Dangerous BAX EQ',
 'Dangerous BAX EQ — эмуляция мастерингового эквалайзера Dangerous Music с кривыми Баскандалла: две очень широкие полки и два фильтра среза. Low Cut убирает инфразвук от 12 до 54 Гц, Low Shelf с шагом 0,5 дБ добавляет вес без мутности, High Shelf даёт воздух без резкости, а High Cut снимает ультразвук вплоть до 70 кГц и освобождает запас. Output компенсирует уровень; в мастер-версии доступен режим Mid/Side.',
 'Мягко поправить тон мастера широкими полками.',
 'Low Shelf +1,5 дБ на 116 Гц и High Shelf +1 дБ на 12 кГц дают вес и воздух без мутности.',
 'Против обычного EQ: всего две полки и два среза, зато предельно музыкальные.',
 'Вход → Low Cut → Low Shelf → High Shelf → High Cut → Output.',
 [{'block':'Срезы','text':'Low Cut и High Cut.'},{'block':'Полки','text':'Low Shelf и High Shelf.'},{'block':'Частоты','text':'8 позиций у каждой полки.'},{'block':'Выход','text':'Output и M/S в мастер-версии.'}],
 [C('Low Cut','Срез низа','7 частот от 12 до 54 Гц и Off','Off или 24 Гц','54 Гц — теряется низ','слева'),
  C('Low Shelf','Полка низа','Подъём или срез широкой полкой','0 дБ','±5 дБ — предел','слева'),
  C('Low Shelf Frequency','Частота полки низа','74, 84, 98, 116, 131, 166, 230, 361 Гц','116 Гц','361 Гц — трогает середину','центр'),
  C('High Shelf','Полка верха','Воздух без резкости','0 дБ','+5 дБ — ярко','центр'),
  C('High Shelf Frequency','Частота полки верха','1,6; 1,8; 2,1; 2,5; 3,4; 4,8; 7,1; 18 кГц','12 кГц','1,6 кГц — трогает середину','справа'),
  C('High Cut','Срез верха','7 частот от 7,5 до 70 кГц и Off','Off или 70 кГц','7,5 кГц — глухо','справа'),
  C('Output','Выход','Компенсация уровня','0 дБ','±5 дБ — клип или тишина','справа')],
 ['Вставить на мастер.','Low Cut 24 Гц.','Low Shelf +1,5 дБ.','High Shelf +1 дБ.','Output по уровню.','Сравнить с bypass.'],
 ['Low Shelf +1,5 дБ на 116 Гц.','High Shelf +1 дБ на 12 кГц.'],
 [{'text':'High Cut 7,5 кГц','fix':'Мастер становится глухим.'},{'text':'Low Shelf −5 дБ','fix':'Пропадает фундамент.'}],
 'https://www.dangerousmusic.com/product/bax-eq-plugin','https://www.plugin-alliance.com/en/products/dangerous_bax_eq.html')

card('Dangerous Compressor',
 'Dangerous Compressor — эмуляция двухканального VCA-компрессора Dangerous Music с независимыми детекторами каналов. Threshold, Ratio, Attack и Release правят сжатие, Gain работает как ослабление и компенсация в пределах ±10 дБ. Кнопка Smart Dyn включает двухступенчатый детектор, Soft Knee смягчает вход в сжатие, Manual Att/Rel включает ручные ручки времени, а Bass Cut, Sibilance Boost и внешний сайдчейн меняют то, на что реагирует компрессор.',
 'Прозрачное сжатие мастера и шин.',
 'Ratio 2:1, Soft Knee и Smart Dyn дают 2 дБ сжатия почти без слышимых артефактов.',
 'Против обычного VCA: два детектора и встроенные сайдчейн-фильтры.',
 'Вход → сайдчейн → детектор → VCA → Gain → выход.',
 [{'block':'Сжатие','text':'Threshold, Ratio, Attack, Release.'},{'block':'Уровень','text':'Gain.'},{'block':'Сайдчейн','text':'Bass Cut, Sibilance Boost, External.'},{'block':'Режимы','text':'Smart Dyn, Soft Knee, Manual Att/Rel.'}],
 [C('Threshold','Порог','От −20 до +20 дБ','По нужному снижению','Низко — постоянно сжимает','слева'),
  C('Ratio','Степень','1; 1,4; 1,7; 2; 3; 4; 6; 20:1','2:1–4:1','20:1 — лимитирование','слева'),
  C('Attack','Атака','1–100 мс в ручном режиме','30 мс','100 мс — пики проходят','центр'),
  C('Release','Восстановление','10–500 мс в ручном режиме','100 мс','500 мс — качает','центр'),
  C('Gain','Усиление','Ослабление и компенсация, ±10 дБ','По уровню bypass','+10 дБ — клип','центр'),
  C('Smart Dyn','Умный детектор','Раздельно ловит пики и средний уровень','Вкл.','Выкл. — пики продавливают','справа'),
  C('Soft Knee','Мягкое колено','Плавный вход в сжатие','Вкл.','Выкл. — резче','справа'),
  C('Manual Att/Rel','Ручное время','Включает ручки Attack и Release','Выкл. для быстрой работы','Вкл. — полный контроль','справа'),
  C('Bass Cut','Срез низа в сайдчейне','Ниже 60 Гц не триггерит компрессор','Вкл. на басу','—','справа'),
  C('Sibilance Boost','Акцент шипящих','Полка выше 1 кГц в детекторе','По материалу','—','справа'),
  C('Sidechain Monitor','Мониторинг сайдчейна','Слушать, что триггерит','Вкл. при настройке','—','справа'),
  C('Stereo','Стерео','Связывает каналы','Вкл. на шине','Выкл. — dual mono','справа')],
 ['Вставить на шину.','Ratio 2:1.','Soft Knee вкл.','Smart Dyn вкл.','Threshold до 2 дБ снижения.','Gain по уровню bypass.'],
 ['Ratio 2:1, Soft Knee и Smart Dyn вкл.','Gain по уровню.'],
 [{'text':'Threshold слишком низко','fix':'Шина раздавлена.'},{'text':'Release 500 мс на барабанах','fix':'Появляется качание.'}],
 'https://www.dangerousmusic.com/product/compressor','https://www.plugin-alliance.com/en/products/dangerous_compressor.html')
