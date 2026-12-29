# -*- coding: utf-8 -*-
OUT=[]
def C(n,r,h,s,t,p,e='Сверено с официальным руководством'): return dict(name=n,role=r,hear=h,start=s,tooFar=t,place=p,evidence=e)
def card(name, what, why, hear, diff, flow, structure, controls, workflow, quick, mistakes, src, src2):
    g=dict(controlStatus='Карта по конкретному продукту', sourceUrl=src,
           controlNote='Названия ручек сверены с официальным руководством; в карточке только реальные элементы интерфейса.',
           flow=flow, structure=structure, controls=controls, workflow=workflow, quickStart=quick, mistakes=mistakes)
    T=dict(what=what, why=why, hear=hear, diff=diff, sources=[src, src2])
    OUT.append((name,g,T))

def deesser(name, mono):
    ch = 'моно-дорожку' if mono else 'стерео-дорожку или шину'
    ch2 = 'моно-версия' if mono else 'стерео-версия'
    return card(name,
     f'{name} — {ch2} классического де-эссера Waves. Это компрессор, у которого детектор работает не по всему спектру, а по сайдчейну: Freq задаёт частоту фильтра сайдчейна, SideChain переключает его между HighPass и BandPass, Thresh определяет уровень, выше которого начинается ослабление, а Audio выбирает, куда это ослабление применяется — на весь диапазон (Wideband) или только на верх (Split). Monitor переключает прослушивание на сайдчейн, чтобы точно поймать шипящую частоту.',
     f'Убрать резкие «с», «ш» и «ч» на {ch}.',
     'При Freq 5506 Гц, Thresh −22 дБ и режиме Split ослабление доходит до 6 дБ на шипящих, не глуша голос.',
     'Против обычного компрессора: детектор смотрит только на верх, поэтому голос не проваливается.',
     'Вход → фильтр сайдчейна → энергетический детектор → ослабление → выход.',
     [{'block':'Детекция','text':'Freq и SideChain.'},{'block':'Порог','text':'Thresh.'},{'block':'Применение','text':'Audio: Wideband или Split.'},{'block':'Проверка','text':'Monitor.'}],
     [C('Freq','Частота сайдчейна','Частота фильтра, по которой ловится шипящее','5506 Гц','12 кГц — ловит воздух, а не «с»','центр'),
      C('SideChain','Фильтр сайдчейна','HighPass смотрит выше частоты, BandPass — узкую полосу','HighPass','BandPass не по той частоте — эффекта нет','центр'),
      C('Thresh','Порог','Уровень сайдчейна, выше которого идёт ослабление','−22 дБ','Слишком низко — голос становится глухим','слева'),
      C('Audio','Режим ослабления','Wideband глушит весь диапазон, Split — только верх','Split','Wideband на миксе — провалы','справа'),
      C('Monitor','Прослушивание','Переключает на сайдчейн для настройки','SideChain при поиске частоты','Audio при обычной работе','справа')],
     ['Вставить на дорожку.','Monitor в SideChain.','Freq до слышимого «с».','SideChain HighPass.','Monitor обратно в Audio.','Thresh до нужного ослабления.'],
     ['Freq 5506 Гц, Thresh −22 дБ, Split.','Monitor в SideChain для поиска частоты.'],
     [{'text':'Thresh слишком низко','fix':'Голос звучит глухо, теряется воздух.'},{'text':'Audio в Wideband на миксе','fix':'Проваливается весь трек на шипящих.'}],
     'https://www.waves.com/plugins/deesser','https://assets.wavescdn.com/pdf/plugins/deesser.pdf')

OUT_cards = [deesser('DeEsser Mono', True), deesser('DeEsser Stereo', False)]
