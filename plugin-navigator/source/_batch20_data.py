# -*- coding: utf-8 -*-
OUT=[]
def C(n,r,h,s,t,p,e='Сверено с официальным руководством'): return dict(name=n,role=r,hear=h,start=s,tooFar=t,place=p,evidence=e)
def card(name, what, why, hear, diff, flow, structure, controls, workflow, quick, mistakes, src, src2):
    g=dict(controlStatus='Карта по конкретному продукту', sourceUrl=src,
           controlNote='Названия ручек сверены с официальным руководством; в карточке только реальные элементы интерфейса.',
           flow=flow, structure=structure, controls=controls, workflow=workflow, quickStart=quick, mistakes=mistakes)
    T=dict(what=what, why=why, hear=hear, diff=diff, sources=[src, src2])
    OUT.append((name,g,T))

card('Link',
 'Link — мост между Pro Tools и Acoustica 8 у Acon Digital. Это не обработка звука, а набор команд AudioSuite: пункт AudioSuite > Other > Acoustica 8 Link, Send to Acoustica передаёт выделенный клип в редактор, Edit in Acoustica открывает его для правки, Send Back возвращает результат, Render применяет изменения к клипу, а Duration / Reverse подгоняет длину и разворачивает материал, чтобы клип совпал по таймингу.',
 'Править клип в Acoustica, не покидая сессию Pro Tools.',
 'Send to Acoustica открывает клип в редакторе, Render возвращает его без сдвига по таймлайну.',
 'Против экспорта вручную: клип возвращается в ту же позицию.',
 'Клип → Send to Acoustica → правка → Send Back → Render.',
 [{'block':'Передача','text':'Send to Acoustica.'},{'block':'Правка','text':'Edit in Acoustica.'},{'block':'Возврат','text':'Send Back и Render.'},{'block':'Тайминг','text':'Duration / Reverse.'}],
 [C('AudioSuite > Other > Acoustica 8 Link','Пункт меню','Откуда запускается мост','Other > Acoustica 8 Link','—','слева'),
  C('Send to Acoustica','Передать клип','Отправляет выделение в редактор','Передать клип','—','центр'),
  C('Edit in Acoustica','Правка в Acoustica','Открывает клип в редакторе','Правка в Acoustica','—','центр'),
  C('Send Back','Вернуть','Возвращает материал из редактора','—','—','справа'),
  C('Render','Рендер','Применяет результат к клипу','Вернуть в Pro Tools','—','справа'),
  C('Duration / Reverse','Длина и реверс','Подгоняет длину и разворачивает материал','По таймингу','—','справа')],
 ['Выделить клип в Pro Tools.','Открыть AudioSuite > Other > Acoustica 8 Link.','Send to Acoustica.','Править в редакторе.','Send Back.','Render.'],
 ['Send to Acoustica, затем Render.','Проверить позицию на таймлайне.'],
 [{'text':'Render без Send Back','fix':'В клип вернётся старая версия.'},{'text':'Reverse без проверки длины','fix':'Клип не совпадёт по таймингу.'}],
 'https://acondigital.com/products/acoustica/','https://acondigital.com/help/acoustica8/link/')

card('DeBreath Mono',
 'DeBreath Mono — моно-компонент Waves, который отделяет вдохи певца от вокала и снижает их уровень. Работают два порога: Breath Threshold оценивает, насколько фрагмент похож на вдох по внутренней библиотеке шаблонов, Energy Threshold задаёт уровень энергии, ниже которого фрагмент считается вдохом. Reduction задаёт глубину снижения, Fade In и Fade Out сглаживают края, Room Tone заполняет паузы тихим фоном.',
 'Убрать вдохи из вокальной дорожки.',
 'Breath 60 и Energy 40 убирают вдохи на 12 дБ, Room Tone 20 % не оставляет провалов.',
 'Против гейта: вдох находится по шаблону, а не по уровню.',
 'Вход → детекция вдохов → снижение → фейды → выход.',
 [{'block':'Детекция','text':'Breath и Energy Threshold.'},{'block':'Глубина','text':'Reduction.'},{'block':'Края','text':'Fade In и Fade Out.'},{'block':'Фон','text':'Room Tone.'}],
 [C('Breath Threshold','Порог вдоха','Похожесть фрагмента на шаблон вдоха','60','Высоко — вдохи остаются','центр'),
  C('Energy Threshold','Порог энергии','Ниже него фрагмент считается вдохом','40','Низко — режет тихие слова','центр'),
  C('Reduction','Глубина','Насколько снижается вдох','−12 дБ','−48 дБ — вдохов нет','справа'),
  C('Fade In','Фейд входа','Скорость появления вдоха, 0,1–200 мс','20 мс','200 мс — размазано','справа'),
  C('Fade Out','Фейд выхода','Скорость ухода вдоха','20 мс','200 мс — размазано','справа'),
  C('Room Tone','Тон комнаты','Тихий фон в месте вдоха','20 %','Много — шипит','справа'),
  C('Breath','Мониторинг','Слушать только вдохи','Вкл. при настройке','—','слева')],
 ['Вставить на вокал.','Breath 60.','Energy 40.','Reduction −12 дБ.','Room Tone 20 %.','Сравнить с bypass.'],
 ['Breath 60, Energy 40, Reduction −12 дБ.','Room Tone 20 %.'],
 [{'text':'Energy слишком низко','fix':'Режутся тихие слова.'},{'text':'Reduction −48 дБ','fix':'Вдохи исчезают полностью, звук неестественный.'}],
 'https://www.waves.com/plugins/debreath','https://www.waves.com/plugins/debreath')

card('Waves DeBreath',
 'Waves DeBreath — стерео-версия процессора вдохов: он отделяет дыхание от вокала по двум признакам и снижает его уровень, не трогая остальное. Breath Threshold сравнивает фрагмент с библиотекой шаблонов вдоха, Energy Threshold отмечает тихие участки, Reduction задаёт глубину, Fade In и Fade Out сглаживают края, а Room Tone заполняет освободившееся место ровным фоном.',
 'Убрать вдохи в стерео-вокальной шине.',
 'Breath 60 и Energy 40 убирают вдохи на 10–12 дБ, не задевая тихие окончания слов.',
 'Против моно-версии: обработка стерео-материала.',
 'Вход → детекция → снижение → фейды → выход.',
 [{'block':'Детекция','text':'Breath и Energy Threshold.'},{'block':'Глубина','text':'Reduction.'},{'block':'Края','text':'Fade In и Fade Out.'},{'block':'Фон','text':'Room Tone.'}],
 [C('Breath Threshold','Порог вдоха','Похожесть на шаблон вдоха','60','Высоко — вдохи остаются','центр'),
  C('Energy Threshold','Порог энергии','Ниже него — вдох','40','Низко — режет тихие слова','центр'),
  C('Reduction','Глубина','Сколько снимается','−10 дБ','−48 дБ — полное удаление','справа'),
  C('Fade In','Фейд входа','0,1–200 мс','20 мс','200 мс — размазано','справа'),
  C('Fade Out','Фейд выхода','0,1–200 мс','20 мс','200 мс — размазано','справа'),
  C('Room Tone','Тон комнаты','Фон на месте вдоха','20 %','Много — шипит','справа'),
  C('Breath','Мониторинг','Слушать только вдохи','Вкл. при настройке','—','слева')],
 ['Вставить на шину.','Breath 60.','Energy 40.','Reduction −10 дБ.','Room Tone 20 %.','Сравнить с bypass.'],
 ['Breath 60, Energy 40.','Room Tone 20 %.'],
 [{'text':'Breath 90','fix':'Вдохи не находятся.'},{'text':'Fade 200 мс','fix':'Переходы размазаны.'}],
 'https://www.waves.com/plugins/debreath','https://www.waves.com/plugins/debreath')
