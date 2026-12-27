from pathlib import Path
from collections import defaultdict
from openpyxl import load_workbook
from openpyxl.utils.cell import range_boundaries
import json, re, html
from guide_content import GUIDES as GUIDE_DATA
from acoustica_catalog import ACOUSTICA_PLUGINS, ACOUSTICA_FAMILIES, ACOUSTICA_USES
from audiopunks_catalog import AUDIOPUNKS_PLUGINS, AUDIOPUNKS_FAMILIES, AUDIOPUNKS_USES
from zynaptiq_catalog import ZYNAPTIQ_PLUGINS, ZYNAPTIQ_FAMILIES, ZYNAPTIQ_USES
from styx_catalog import STYX_PLUGINS, STYX_FAMILIES, STYX_USES
from mmedia_catalog import MMEDIA_PLUGINS, MMEDIA_FAMILIES, MMEDIA_USES
from bluecat_catalog import BLUECAT_PLUGINS, BLUECAT_USES
from vendor_expansion_data import VENDOR_PLUGINS, VENDOR_PRODUCT_CONTROLS, VENDOR_STARTERS
from black_rooster_catalog import BLACK_ROOSTER_PLUGINS, BLACK_ROOSTER_USES, BLACK_ROOSTER_STARTERS
from black_salt_catalog import BLACK_SALT_PLUGINS, BLACK_SALT_USES, BLACK_SALT_STARTERS
from installed_2026_catalog import INSTALLED_PLUGINS, INSTALLED_STARTERS, INSTALLED_USES
from new_effects_catalog import (NEW_EFFECTS_PLUGINS, NEW_EFFECTS_FAMILIES, NEW_EFFECTS_USES,
                                 NEW_EFFECTS_STARTERS)
from favorites_2026_catalog import (FAVORITES_PLUGINS, FAVORITES_STARTERS,
                                     FAVORITES_USES)
from mix_order import attach_mix_order, MIX_ORDER_GUIDE
from vendor_uses import VENDOR_USES
from card_copy_overrides import CARD_COPY_OVERRIDES, GUIDE_COPY_OVERRIDES

ROOT=Path(__file__).resolve().parent
APP_VERSION='3.36.0'
SOURCE=ROOT/'plugin_usage_semantic_hybrid_corrected.xlsx'
DIST=ROOT.parent/'current'  # готовые файлы собираются в plugin-navigator/current
OUTPUT=DIST/'Plugin_Navigator_Full.html'
SOURCE_HTML=ROOT/'Plugin_Navigator_Full.html'  # копия для js-тестов, всегда совпадает с релизом
DATA_OUT=ROOT/'plugin_navigator_database.json'
SECONDARY_SRC=ROOT/'secondary_placements.json'
EXPLAIN_SRC=ROOT/'family_explanations_ru.json'
SHELF_MAP_SRC=ROOT/'waves_shelf_map.json'
SHELF_MAPS=[ROOT/'waves_shelf_map.json', ROOT/'pa_shelf_map.json', ROOT/'steinberg_shelf_map.json',
           ROOT/'voxengo_shelf_map.json', ROOT/'arturia_shelf_map.json', ROOT/'izotope_shelf_map.json',
           ROOT/'tbproaudio_shelf_map.json', ROOT/'bogren_shelf_map.json', ROOT/'neuraldsp_shelf_map.json',
           ROOT/'last_shelves_map.json']
WIN_HTML=ROOT/'Plugin_Navigator_Windows_Source'/'resources'/'index.html'
VALUES_RU=json.loads((ROOT/'values_ru.json').read_text(encoding='utf-8'))
SKELETONS=json.loads((ROOT/'chain_skeletons.json').read_text(encoding='utf-8'))
def _ru_display(p):
    """Переводит короткие поля карточки и сохраняет английский оригинал для поиска."""
    en=' '.join(str(p.get(k) or '') for k in ('kind','where','description')).strip()
    if en: p['_en']=en
    for k in ('kind','where','description'):
        v=p.get(k)
        if isinstance(v,str) and v in VALUES_RU.get(k,{}): p[k]=VALUES_RU[k][v]

wb=load_workbook(SOURCE,data_only=True,read_only=False)

# ---------- Read semantic catalog ----------
plugins=[]
for row in wb['Полный каталог'].iter_rows(min_row=5,values_only=True):
    if not row[2]: continue
    plugins.append({
        'id': re.sub(r'[^a-z0-9]+','-',str(row[2]).casefold()).strip('-'),
        'category':str(row[0] or ''),'family':str(row[1] or ''),'name':str(row[2]),
        'developer':str(row[3] or ''),'kind':str(row[4] or ''),'where':str(row[5] or ''),
        'description':str(row[6] or ''),'analoguesText':str(row[7] or ''),'priority':str(row[8] or ''),
        'note':str(row[9] or ''),'link':str(row[10] or '')
    })
plugin_names={p['name'] for p in plugins}
plugin_by_name={p['name']:p for p in plugins}
assert 'FabFilter Pro-Q 3' in plugin_by_name and 'FabFilter Pro-Q 4' not in plugin_by_name
_q3=plugin_by_name['FabFilter Pro-Q 3']
plugins.append({
    'id':'fabfilter-pro-q-4','category':_q3['category'],'family':_q3['family'],
    'name':'FabFilter Pro-Q 4','developer':_q3['developer'],
    'kind':'Precision EQ with dynamic, spectral and EQ Sketch',
    'where':_q3['where'],
    'description':'Следующее поколение Pro-Q: dynamic и spectral bands, EQ Sketch, Instance List. Тот же прозрачный EQ, плюс режимы только Q4.',
    'analoguesText':_q3.get('analoguesText') or '',
    'priority':'Основной',
    'note':'Новее Pro-Q 3. Spectral Dynamics и EQ Sketch — в Q4. Если сессия на Q3, это другой экземпляр.',
    'link':'https://www.fabfilter.com/products/pro-q-4-equalizer-plug-in',
})
plugin_names.add('FabFilter Pro-Q 4')
plugin_by_name['FabFilter Pro-Q 4']=plugins[-1]

# Acon Digital Acoustica 8 Ultimate: complete plug-in layer. The cards use the
# same fields and pipeline as the workbook rows; controls and official links are
# kept in acoustica_catalog.py / acoustica_controls.py.
for _acon in ACOUSTICA_PLUGINS:
    if _acon['name'] in plugin_by_name:
        continue
    plugins.append(dict(_acon))
    plugin_names.add(_acon['name'])
    plugin_by_name[_acon['name']]=plugins[-1]

# Audiopunks Everything Bundle: the eight installers in the user's folder.
# Same fields and pipeline as the workbook rows; EAR 660 is intentionally absent.
for _ap in AUDIOPUNKS_PLUGINS:
    if _ap['name'] in plugin_by_name:
        continue
    plugins.append(dict(_ap))
    plugin_names.add(_ap['name'])
    plugin_by_name[_ap['name']]=plugins[-1]

# Zynaptiq ZAP VI and the five missing Styx Audio products.
for _zp in ZYNAPTIQ_PLUGINS:
    if _zp['name'] in plugin_by_name:
        continue
    plugins.append(dict(_zp))
    plugin_names.add(_zp['name'])
    plugin_by_name[_zp['name']]=plugins[-1]

for _sx in STYX_PLUGINS:
    if _sx['name'] in plugin_by_name:
        continue
    plugins.append(dict(_sx))
    plugin_names.add(_sx['name'])
    plugin_by_name[_sx['name']]=plugins[-1]

# M Media Bundle 26.10: sixteen missing Audioloom products. Box Of Color is
# already present as the official "Box Of Color 1", so it is not duplicated.
for _mm in MMEDIA_PLUGINS:
    if _mm['name'] in plugin_by_name:
        continue
    plugins.append(dict(_mm))
    plugin_names.add(_mm['name'])
    plugin_by_name[_mm['name']]=plugins[-1]

# Blue Cat Audio: 28 cards added in 3.24.0.
for _bc in BLUECAT_PLUGINS:
    if _bc['name'] in plugin_by_name:
        continue
    plugins.append(dict(_bc))
    plugin_names.add(_bc['name'])
    plugin_by_name[_bc['name']]=plugins[-1]

# Kilohearts (44) and Analog Obsession (81): installed products added in 3.25.0.
for _ve in VENDOR_PLUGINS:
    if _ve['name'] in plugin_by_name:
        continue
    plugins.append(dict(_ve))
    plugin_names.add(_ve['name'])
    plugin_by_name[_ve['name']]=plugins[-1]

# Black Rooster Audio: 27 installed effects missing from 3.25.1, added in 3.26.0.
for _br in BLACK_ROOSTER_PLUGINS:
    if _br['name'] in plugin_by_name:
        continue
    plugins.append(dict(_br))
    plugin_names.add(_br['name'])
    plugin_by_name[_br['name']]=plugins[-1]

# Black Salt Audio: 15 installed products added in 3.27.0.
for _bs in BLACK_SALT_PLUGINS:
    if _bs['name'] in plugin_by_name:
        continue
    plugins.append(dict(_bs))
    plugin_names.add(_bs['name'])
    plugin_by_name[_bs['name']]=plugins[-1]

# Installed products missing from 3.29.0: 24 cards added in 3.30.0.
for _inst in INSTALLED_PLUGINS:
    if _inst['name'] in plugin_by_name:
        continue
    plugins.append(dict(_inst))
    plugin_names.add(_inst['name'])
    plugin_by_name[_inst['name']]=plugins[-1]

# Installed effects missing from 3.27.1: M Media Audio, Mercurial Tones,
# Cradle, Dada Life, iZotope, Heavyocity, Analog Obsession and singles.
for _ne in NEW_EFFECTS_PLUGINS:
    if _ne['name'] in plugin_by_name:
        continue
    plugins.append(dict(_ne))
    plugin_names.add(_ne['name'])
    plugin_by_name[_ne['name']]=plugins[-1]

# The user's 151-name favourites list, 3.36.0: 28 effects that had no card.
for _fav in FAVORITES_PLUGINS:
    if _fav['name'] in plugin_by_name:
        continue
    plugins.append(dict(_fav))
    plugin_names.add(_fav['name'])
    plugin_by_name[_fav['name']]=plugins[-1]

# ---------- Read family overview ----------
families=[]
family_base={}
for row in wb['Семейства плагинов'].iter_rows(min_row=5,values_only=True):
    if not row[0] or not row[1]: continue
    key=str(row[0])+'||'+str(row[1])
    names=[n for n in plugin_names if plugin_by_name[n]['category']==str(row[0]) and plugin_by_name[n]['family']==str(row[1])]
    f={'key':key,'category':str(row[0]),'name':str(row[1]),'main':str(row[2] or ''),'plugins':sorted(names,key=str.casefold),
       'unites':str(row[4] or ''),'choose':str(row[5] or ''),'use':str(row[6] or ''),'position':str(row[7] or ''),'count':int(row[8] or len(names))}
    families.append(f); family_base[key]=f
for _af in ACOUSTICA_FAMILIES:
    _akey=str(_af['category'])+'||'+str(_af['name'])
    if _akey in family_base:
        continue
    _anames=sorted([n for n in plugin_names if plugin_by_name[n]['category']==_af['category'] and plugin_by_name[n]['family']==_af['name']],key=str.casefold)
    _new={'key':_akey,'category':_af['category'],'name':_af['name'],'main':_af.get('main',''),
          'plugins':_anames,'unites':_af.get('unites',''),'choose':_af.get('choose',''),
          'use':_af.get('use',''),'position':_af.get('position',''),'count':len(_anames)}
    families.append(_new); family_base[_akey]=_new
for _af in AUDIOPUNKS_FAMILIES:
    _akey=str(_af['category'])+'||'+str(_af['name'])
    if _akey in family_base:
        continue
    _anames=sorted([n for n in plugin_names if plugin_by_name[n]['category']==_af['category'] and plugin_by_name[n]['family']==_af['name']],key=str.casefold)
    _new={'key':_akey,'category':_af['category'],'name':_af['name'],'main':_af.get('main',''),
          'plugins':_anames,'unites':_af.get('unites',''),'choose':_af.get('choose',''),
          'use':_af.get('use',''),'position':_af.get('position',''),'count':len(_anames)}
    families.append(_new); family_base[_akey]=_new

for _layer_families in (ZYNAPTIQ_FAMILIES, STYX_FAMILIES, MMEDIA_FAMILIES, NEW_EFFECTS_FAMILIES):
    for _af in _layer_families:
        _akey=str(_af['category'])+'||'+str(_af['name'])
        if _akey in family_base:
            continue
        _anames=sorted([n for n in plugin_names if plugin_by_name[n]['category']==_af['category'] and plugin_by_name[n]['family']==_af['name']],key=str.casefold)
        _new={'key':_akey,'category':_af['category'],'name':_af['name'],'main':_af.get('main',''),
              'plugins':_anames,'unites':_af.get('unites',''),'choose':_af.get('choose',''),
              'use':_af.get('use',''),'position':_af.get('position',''),'count':len(_anames)}
        families.append(_new); family_base[_akey]=_new
for f in families:
    names=[n for n in plugin_names if plugin_by_name[n]['category']==f['category'] and plugin_by_name[n]['family']==f['name']]
    f['plugins']=sorted(names,key=str.casefold); f['count']=len(names)

# ---------- Common control/recipe profiles ----------
def C(name,role,hear,start): return {'name':name,'role':role,'hear':hear,'start':start}
def R(title,source,values,why): return {'title':title,'source':source,'values':[{'control':a,'value':b} for a,b in values],'why':why}

PROFILE_POS_RU={
 'Creative insert/send.':'Творческий insert или send.',
 'Character dynamics stage.':'Ступень характера и динамики.',
 'DI/drive split → amp/cab → bus.':'Разделение DI и перегруза → усилитель и кабинет → шина.',
 'Pedal → amp → cab → post-EQ.':'Педаль → усилитель → кабинет → EQ после.',
 'Pedal → amp → cab/IR → post-EQ.':'Педаль → усилитель → кабинет/IR → EQ после.',
 'DI/drive split → amp/cab → bus.':'Разделение DI и перегруза → усилитель и кабинет → шина.',
 'Gate/pedal → amp → cab/IR → EQ/de-harsh.':'Gate или педаль → усилитель → кабинет/IR → EQ и de-harsh.',
 'Creative send/printed layer.':'Творческий send или записанный слой.',
}

def profile(category,family):
    s=(category+' '+family).casefold()
    controls=[]; recipes=[]; techniques=[]; warnings=[]; status='Практический профиль семейства'
    if 'de-essers' in s:
        controls=[C('Frequency / Detection','Выбирает область сибилянтов','Ниже — больше «ш/ч», выше — больше «с/ц»','Обычно 4–10 kHz'),C('Threshold','Определяет момент срабатывания','Ниже — чаще и сильнее reduction','Настроить на самые резкие S'),C('Range / Reduction','Ограничивает максимальное подавление','Больше — мягче согласные, но выше риск lisp','Начать 2–4 dB'),C('Wide / Split Band','Выбирает весь сигнал или только верх','Split прозрачнее, Wide естественнее при редких S','Сравнить оба'),C('Listen / Audition','Слушает удаляемую часть','Помогает не удалять полезный vocal tone','Включать при настройке')]
        recipes=[R('Lead vocal — естественно','Lead Vocal',[('Mode','Split Band'),('Frequency','5–8 kHz'),('Range','2–4 dB'),('Reduction','Только явные S')],'Сохраняет яркость и разборчивость.'),R('Яркий pop vocal','Lead Vocal',[('Frequency','6–10 kHz'),('Range','3–6 dB'),('Placement','После bright EQ')],'Ловит сибилянты, усиленные Air/Presence.'),R('Overheads — мягче','Overheads',[('Mode','Split Band'),('Frequency','7–12 kHz'),('Range','1–3 dB')],'Смягчает отдельные всплески тарелок.')]
        techniques=['Два лёгких de-esser этапа часто прозрачнее одного сильного.','Автоматизируйте самые проблемные слоги вместо чрезмерного глобального reduction.','После saturation проверьте, не появились ли новые высокочастотные пики.']; warnings=['Не удаляйте согласные полностью.','Слишком низкая Frequency делает вокал тусклым.','Сильный Wide Band reduction создаёт слышимые провалы всей фразы.']
    elif 'de-harsh' in s or 'spectral repair' in s:
        controls=[C('Frequency / Focus','Выбирает harsh-область','Сдвигает центр сглаживания','Обычно 2–8 kHz'),C('Amount / Damping','Сила сглаживания','Больше — темнее и мягче','Начать 1–3 dB/малый Amount'),C('Dynamics / Sensitivity','Реакция на пики','Выше — обработка чаще','Только на резких моментах'),C('Range','Максимальное изменение','Ограничивает потерю деталей','2–4 dB'),C('Mix','Параллельное сглаживание','Возвращает исходную атаку/air','50–100% по задаче')]
        recipes=[R('Harsh vocal','Vocal',[('Focus','2.5–5 kHz'),('Amount','Малый'),('Range','2–4 dB')],'Убирает резкость без полного затемнения.'),R('Cymbals','Overheads',[('Focus','5–10 kHz'),('Dynamics','Peak dependent'),('Range','1–3 dB')],'Сглаживает только агрессивные удары.'),R('Master — очень мягко','Master',[('Mode','Stereo/M-S по необходимости'),('Amount','Минимальный'),('A/B','Level matched')],'Только для общей digital harshness.')]
        techniques=['Сначала устраните 1–2 конкретных резонанса dynamic EQ.','Используйте parallel Mix для сохранения air.','На master сравнивайте короткими loudness-matched циклами.']; warnings=['Большой Amount стирает транзиенты.','Обработка всей верхней середины может спрятать вокал.','Не исправляйте de-harsh процессором плохой tonal balance.']
    elif any(x in s for x in ['noise, breath','pitch correction']):
        if 'pitch' in s:
            controls=[C('Key / Scale','Задаёт допустимые ноты','Неверная тональность создаёт ошибки','Указать до коррекции'),C('Retune Speed','Скорость движения к ноте','Быстро — robotic, медленно — natural','20–80 ms natural'),C('Transition','Плавность перехода','Больше — мягче портаменто','Среднее значение'),C('Formant','Сохраняет/меняет тембр','Отключение может менять пол/размер голоса','Preserve для natural'),C('Note/Graph Edit','Ручная коррекция','Точнее автоматического режима','Исправлять только ошибки')]
            recipes=[R('Натуральный вокал','Lead Vocal',[('Key/Scale','Тональность песни'),('Retune','Медленно/средне'),('Formant','Preserve')],'Сохраняет vibrato и переходы.'),R('Modern effect','Lead Vocal',[('Retune','Быстро'),('Transition','Коротко'),('Scale','Строго')],'Явный tuned character.'),R('Ручная правка','Vocal',[('Mode','Graphical'),('Notes','Только проблемные'),('Timing','Не квантизировать всё')],'Минимально меняет исполнение.')]
            techniques=['Корректируйте clip gain и timing до pitch.','Оставляйте естественные scoops и vibrato, если они музыкальны.','Для doubles допустима более сильная коррекция.']; warnings=['Неверная scale вызывает неестественные ноты.','Слишком быстрый retune стирает фразировку.','Formant shift быстро создаёт искусственный тембр.']
        else:
            controls=[C('Reduction / Clean','Сила очистки','Больше — меньше шума, больше artifacts','Начать 10–30%'),C('Sensitivity','Что считается шумом','Выше — захватывает больше сигнала','Настроить на паузах'),C('Range','Максимальное подавление','Ограничивает pumping','6–15 dB'),C('Learn / Profile','Обучает шумовой профиль','Точнее для постоянного шума','Участок без полезного сигнала'),C('Mix','Возвращает dry','Скрывает artifacts','70–100%')]
            recipes=[R('Домашний вокал','Vocal',[('Reduction','Лёгкое'),('Range','6–12 dB'),('Order','До compression')],'Не поднимает шум последующим compressor.'),R('Dialog','Speech',[('Learn','Room/noise sample'),('Reduction','До исчезновения отвлечения'),('Limiter','После всей chain')],'Сохраняет естественность речи.'),R('De-reverb','Vocal',[('Amount','Малый/средний'),('Ambience','Оставить немного'),('A/B','На согласных')],'Полностью сухой результат часто звучит искусственно.')]
            techniques=['Два лёгких этапа могут звучать лучше одного сильного.','Редактируйте шумные паузы clip gain вручную.','Ставьте repair до upward compression.']; warnings=['Watery artifacts означают чрезмерное reduction.','Не удаляйте все breaths.','Gate не заменяет broadband denoise.']
    elif 'eq и tone' in s:
        if 'low-end' in s:
            controls=[C('Frequency / Tune','Выбирает фундамент','Сдвигает вес по нотам','Kick 45–100 Hz'),C('Boost / Amount','Добавляет массу','Больше — выше headroom demand','Начать 1–3 dB'),C('Attenuate / HPF','Убирает инфраниз/муть','Собирает хвост','Подстроить под boost'),C('Q / Resonance','Ширина фокуса','Уже — более тональный низ','Умеренно'),C('Output / Mix','Компенсация','Нужен честный A/B','Level match')]
            recipes=[R('Kick fundamental','Kick',[('Frequency','45–80 Hz'),('Boost','1–3 dB'),('Attenuate/HPF','До собранного хвоста')],'Добавляет вес без лишнего инфраниза.'),R('Bass focus','Bass',[('Frequency','Нота/область баса'),('Q','Широко'),('Output','Level matched')],'Стабилизирует фундамент.'),R('Mix bus','Bus',[('Amount','Очень мало'),('Mono check','Обязательно'),('Headroom','Контролировать')],'Только broad low-end finishing.')]
        elif any(x in s for x in ['filters','resonators']):
            controls=[C('Cutoff / Frequency','Центр фильтра/резонанса','Меняет тембр и движение','Искать в контексте'),C('Resonance / Q','Подчёркивает cutoff','Больше — свист/формант','Начать низко'),C('Mode / Slope','Тип и крутизна','LP/HP/BP дают разные роли','Выбрать до modulation'),C('Drive','Насыщение фильтра','Добавляет harmonics','Малый Amount'),C('LFO / Envelope','Движение cutoff','Создаёт rhythm/animation','Sync по groove')]
            recipes=[R('Rhythmic synth','Synth',[('Mode','LP/BP'),('LFO','Tempo sync'),('Resonance','Умеренно')],'Освобождает место и добавляет движение.'),R('Vocal formant FX','Vocal FX',[('Mode','Resonator/BP'),('Frequency','Автоматизировать'),('Mix','Parallel')],'Создаёт vowel-like характер.'),R('Transition','FX',[('Cutoff','Automation sweep'),('Resonance','Контролировать пики'),('Limiter','После')],'Безопасный фильтрованный переход.')]
        else:
            controls=[C('Frequency','Выбирает область','Определяет, что изменяется','Искать в контексте'),C('Gain','Boost/cut','Меняет tonal balance','Обычно ±0.5–3 dB'),C('Q / Bandwidth','Ширина полосы','Уже — хирургично, шире — музыкально','Q 0.7–4 типично'),C('Filter Type / Slope','Bell/shelf/cut','Определяет форму','HPF только по необходимости'),C('Dynamic Range / Threshold','Динамический EQ','Работает только при проблеме','Range 1–4 dB'),C('M/S / Stereo','Канал обработки','Разделяет center/sides','Только по диагнозу'),C('Output / Auto Gain','Компенсация','Нужен честный A/B','Level match')]
            recipes=[R('Track cleanup','Any Track',[('Cuts','1–4 dB'),('Q','1.5–6'),('HPF','Только лишний rumble')],'Минимальная техническая коррекция.'),R('Character tone','Track/Bus',[('Bands','1–3 широких'),('Gain','±0.5–2 dB'),('Drive','По вкусу')],'Формирует музыкальный тон.'),R('Master','Master',[('Gain','±0.25–1 dB'),('Q','Широко'),('M/S','Только по проблеме')],'Сохраняет баланс и динамику.')]
        techniques=['Сначала ищите проблему в полном миксе.','Dynamic EQ полезен, когда проблема возникает не постоянно.','Broad cut часто естественнее узкого большого notch.']; warnings=['Не исправляйте каждый пик анализатора.','Linear phase может давать pre-ringing.','Большой high boost усиливает sibilance и noise.']
    elif 'dynamics' in s:
        if 'gate' in s:
            controls=[C('Threshold','Порог открытия','Ниже — больше bleed','Поймать тихие полезные удары'),C('Range','Глубина закрытия','Полный mute жёстче','6–15 dB естественно'),C('Attack','Скорость открытия','Медленно срезает transient','0–5 ms drums'),C('Hold','Минимальное открытие','Сохраняет тело','По длине удара'),C('Release','Закрытие','Определяет хвост','В темп/по sustain'),C('Sidechain Filter','Что детектируется','Изолирует нужный барабан','Настроить в Listen')]
            recipes=[R('Snare bleed','Snare',[('Range','8–15 dB'),('Attack','0–2 ms'),('Hold','20–80 ms'),('Release','80–250 ms')],'Сохраняет ghost notes и хвост.'),R('Kick tight','Kick',[('Range','6–12 dB'),('Hold','По телу'),('Release','До следующего удара')],'Убирает bleed без click.'),R('Guitar noise','Guitar',[('Range','10–30 dB'),('Release','100–300 ms'),('Hysteresis','Если доступно')],'Не обрывает sustain.')]
        elif 'transient' in s:
            controls=[C('Attack','Усиление/ослабление начала','Больше — punch/click','Начать ±10–20%'),C('Sustain','Длина хвоста','Больше — room/body','Начать ±10–20%'),C('Sensitivity','Что считается transient','Выше — реагирует чаще','Настроить по ударам'),C('Frequency / Bands','Область обработки','Отделяет click от sub/body','По задаче'),C('Mix / Output','Параллель/уровень','Сохраняет natural envelope','Level match')]
            recipes=[R('Kick punch','Kick',[('Attack','+10–30%'),('Sustain','0/слегка вниз'),('Band','2–5 kHz при multiband')],'Добавляет атаку без лишнего sub.'),R('Snare body','Snare',[('Attack','+5–20%'),('Sustain','+5–15%'),('Output','Level matched')],'Увеличивает размер.'),R('Room shorter','Drums/Room',[('Attack','0/вниз'),('Sustain','-10–40%'),('Mix','70–100%')],'Уменьшает акустический clutter.')]
        elif 'clipper' in s or 'limiter' in s or 'maximizer' in s:
            controls=[C('Input / Drive','Посылает сигнал в clipping','Больше — громче и плотнее','1–3 dB reduction'),C('Threshold / Ceiling','Порог/максимум','Определяет peak level','Master ceiling по задаче'),C('Knee / Shape','Мягкость clipping','Soft теплее, hard агрессивнее','Сравнить на transients'),C('Release / Lookahead','Поведение limiter','Lookahead чище, но мягче attack','Минимально нужный'),C('Oversampling','Снижает aliasing','Чище верх, выше CPU','4x–16x offline'),C('True Peak / ISP','Контроль межсемпловых пиков','Безопаснее для delivery','Включить на master'),C('Mix / Output','Параллель/компенсация','Честный A/B','Level match')]
            recipes=[R('Drum clipping','Drum Bus',[('Reduction','1–3 dB'),('Knee','Medium/Hard'),('Oversampling','4x+')],'Снижает crest factor, сохраняя punch.'),R('Clean master','Master',[('Clipper','0.5–2 dB'),('Limiter','1–3 dB'),('True Peak','On')],'Распределяет loudness между стадиями.'),R('Aggressive electronic','Master/Bus',[('Dual stage','Разделить clipping'),('Oversampling','Высокое'),('Monitor','Cymbals/vocal')],'Больше loudness с контролем artifacts.')]
        elif 'multiband' in s or 'spectral' in s:
            controls=[C('Bands / Crossovers','Делит спектр','Больше bands — больше контроля и риска','Начать 1 band'),C('Threshold / Ratio','Сила по band','Меняет динамику области','1–3 dB GR'),C('Attack / Release','Timing band','Влияет на punch/tonal movement','По материалу'),C('Range','Максимальный GR','Предотвращает overprocessing','1–4 dB'),C('M/S / Stereo Link','Stereo behavior','Раздельный center/sides','Только по диагнозу'),C('Mix / Output','Параллель/уровень','Возвращает microdynamics','Level match')]
            recipes=[R('Low-end control','Bass/Bus',[('Band','30–120 Hz'),('GR','1–3 dB'),('Attack','Сохраняет punch')],'Стабилизирует низ.'),R('Harsh band','Vocal/Bus',[('Band','2–8 kHz'),('Range','1–3 dB'),('Release','Быстро/средне')],'Только на резких моментах.'),R('Master','Master',[('Bands','1–3 максимум'),('GR','<2 dB'),('A/B','Level matched')],'Тонкая стабилизация без flattening.')]
        else:
            controls=[C('Threshold / Input','Порог или уровень в detector','Ниже/выше input — больше GR','Целиться в нужный GR'),C('Ratio','Сила compression','Выше — плотнее и жёстче','2:1–4:1 типично'),C('Attack','Скорость реакции','Быстро срезает transient, медленно пропускает','Vocal 5–30 ms; bus 10–40 ms'),C('Release / Recovery','Возврат gain','Коротко — movement, длинно — smooth','В темп/Auto'),C('Knee / Curve','Плавность входа','Soft незаметнее','Soft для leveling'),C('Sidechain HPF','Убирает низ из detector','Меньше pumping от kick/bass','60–150 Hz'),C('Mix','Parallel compression','Возвращает dry attack','20–80% creative'),C('Makeup / Output','Компенсация','Громкость не должна обманывать','Level match')]
            recipes=[R('Vocal control','Lead Vocal',[('Ratio','2:1–4:1'),('Attack','5–30 ms'),('Release','60–150 ms/Auto'),('GR','2–5 dB')],'Стабилизирует фразу.'),R('Drum punch','Drums',[('Ratio','3:1–6:1'),('Attack','10–30 ms'),('Release','50–150 ms'),('GR','2–5 dB')],'Сохраняет атаку и добавляет плотность.'),R('Bus glue','Bus',[('Ratio','2:1'),('Attack','10–40 ms'),('Release','Auto/tempo'),('GR','0.5–2 dB')],'Склеивает без flattening.'),R('Bass leveling','Bass',[('Ratio','3:1–4:1'),('Attack','20–50 ms'),('Release','80–200 ms'),('GR','3–6 dB')],'Выравнивает ноты, сохраняя articulation.')]
        techniques=['Настраивайте Attack/Release по groove, не по цифрам.','Serial compression часто прозрачнее одной тяжёлой стадии.','Sidechain HPF предотвращает управление всей цепью сабом.']; warnings=['Auto Gain мешает честному A/B.','Слишком быстрый Attack уменьшает punch.','Длинный Release может не успевать восстановиться до следующего события.']
    elif 'low-end processing' in s:
        controls=[C('Frequency / Tune','Выбирает фундамент','Сдвигает центр веса','Kick 45–100 Hz'),C('Amount / Drive','Сила эффекта','Больше — выше headroom demand','Начать мало'),C('Sub / Harmonics','Истинный sub или слышимые harmonics','Harmonics лучше для phones','Выбирать по системе'),C('Decay / Sustain','Длина низа','Дольше — больше overlap с bass','По groove'),C('Phase / Polarity','Совмещение с исходником','Неверно может уменьшить низ','Проверить mono'),C('Mix / Output','Параллель/уровень','Сохраняет исходную атаку','Level match')]
        recipes=[R('Kick weight','Kick',[('Tune','Фундамент kick'),('Amount','Малый'),('Decay','До следующего удара')],'Добавляет опору без гула.'),R('Bass phone translation','Bass',[('Harmonics','Средние'),('Sub','Не увеличивать'),('Mix','По маленькой системе')],'Создаёт слышимый верх баса.'),R('808 focus','808',[('HPF/Resonance','На фундаменте'),('Phase','Mono check'),('Clipper','После')],'Tight low end с контролем headroom.')]
        techniques=['Сначала выровняйте phase kick/bass.','Harmonics часто полезнее дополнительного sub.','Автоматизируйте Amount между секциями.']; warnings=['Sub может не быть слышен на вашей системе.','Неправильная phase уменьшает фундамент.','Длинный decay съедает headroom и groove.']
    elif 'saturation' in s:
        controls=[C('Input / Drive','Уровень в nonlinear stage','Больше — плотнее/грязнее','Начать до слышимого изменения'),C('Mode / Character','Тип harmonics','Tube/transformer/tape/fuzz звучат различно','Выбрать один характер'),C('Tone / Emphasis','Спектр до/после drive','Меняет, что насыщается сильнее','Убрать лишний low drive'),C('Bias / Flux / Speed','Tape-поведение','Меняет compression/верх/низ','По модели'),C('Mix','Параллельная сатурация','Возвращает dry transient','10–50% на aggressive'),C('Oversampling','Снижает aliasing','Чище верх','Высокое offline'),C('Output','Компенсация','Нужен честный A/B','Level match')]
        recipes=[R('Vocal density','Vocal',[('Drive','Лёгкий'),('Tone','Без лишней sibilance'),('Mix','50–100%')],'Делает вокал ближе.'),R('Drum bus color','Drum Bus',[('Drive','Средний'),('Mix','10–40%'),('Output','Level matched')],'Плотность без потери attack.'),R('Bass harmonics','Bass',[('Mode','Tube/drive'),('Low clean','Сохранить'),('Mix','По phones')],'Улучшает переводимость.'),R('Master color','Master',[('Drive','Минимальный'),('Oversampling','Высокое'),('A/B','Loudness matched')],'Только subtle density.')]
        techniques=['Pre-emphasis/de-emphasis позволяет насыщать выбранную область.','Parallel saturation сохраняет dry low end и transients.','Сатурация до compressor меняет его detector behavior.']; warnings=['Громче почти всегда кажется лучше — компенсируйте Output.','Low-end distortion быстро съедает headroom.','Несколько analog stages могут накопить мутную середину.']
    elif 'channel strips' in s:
        controls=[C('Input / Preamp','Gain staging и color','Больше — harmonics/компрессия','Оставить headroom'),C('HPF / LPF','Удаляет ненужные края','Очищает detector и mix','Только по задаче'),C('EQ','Формирует тон','Broad moves быстрее размещают source','±1–4 dB'),C('Dynamics','Compression/gate/de-ess','Стабилизирует source','1–4 dB GR'),C('Saturation / Character','Добавляет color','Делает ближе/плотнее','Малый Amount'),C('Mix / Modules','Включает стадии','Не все нужны одновременно','Bypass по модулю'),C('Output','Финальный level','Нужен честный A/B','Level match')]
        recipes=[R('Vocal strip','Vocal',[('Input','Без clipping'),('HPF','По rumble'),('Compression','2–4 dB'),('De-ess','Только S')],'Быстрый рабочий вокал.'),R('Drum channel','Drums',[('Gate','Мягко'),('EQ','Body/attack'),('Compression','1–4 dB')],'Формирует punch.'),R('Bus finisher','Bus',[('Drive','Лёгкий'),('EQ','Broad'),('Compression','0.5–2 dB'),('Limiter','Пики')],'Быстрый polished stem.')]
        techniques=['Отключайте неиспользуемые модули.','Настройте input до выбора preset.','Macro-процессор не заменяет точный repair.']; warnings=['Несколько включённых stages легко дают лишнюю громкость.','Broad macro может исправлять один раздел песни и портить другой.','Сохраняйте clean pre-master без finisher.']
    elif 'delay' in s:
        controls=[C('Time / Sync','Время повторов','Определяет rhythm/slap','1/4, 1/8, dotted или ms'),C('Feedback','Количество повторов','Больше — длиннее/опаснее','Начать 10–30%'),C('Low/High Cut','Тон repeats','Освобождает место dry source','HPF 150–500 Hz, LPF 3–10 kHz'),C('Modulation','Движение pitch/time','Добавляет width/vintage','Малый Depth'),C('Stereo / Ping-Pong','Расположение repeats','Шире, но менее mono-stable','Проверить mono'),C('Drive / Character','Насыщение repeats','Делает их менее конкурирующими','По вкусу'),C('Mix','Dry/Wet','На send обычно 100% wet','100% send')]
        recipes=[R('Vocal slap','Vocal',[('Time','70–140 ms'),('Feedback','0–15%'),('Filters','HPF/LPF'),('Mix','Send')],'Добавляет глубину без длинного reverb.'),R('Tempo throw','Vocal/FX',[('Sync','1/4 или dotted 1/8'),('Feedback','20–45%'),('Automation','Конец фразы')],'Не мешает новой фразе.'),R('Wide guitar','Guitar',[('Stereo','L/R times различны'),('Feedback','10–25%'),('LPF','Мягкий верх')],'Создаёт глубину и ширину.'),R('Creative feedback','FX',[('Feedback','Автоматизация'),('Limiter','На return'),('Render','После удачного take')],'Безопасный sound design.')]
        techniques=['Фильтруйте repeats сильнее, чем кажется в solo.','Автоматизируйте throws вместо постоянного delay.','Sidechain ducking освобождает место новой фразе.']; warnings=['Feedback может разогнать уровень.','Несинхронный delay может размыть groove.','Stereo delay проверяйте в mono.']
    elif 'reverb' in s:
        controls=[C('Pre-delay','Пауза до хвоста','Больше — source ближе и яснее','Vocal 20–80 ms'),C('Decay / RT60','Длина хвоста','Дольше — больше depth/mud','По темпу и аранжировке'),C('Size / Room','Размер пространства','Меняет density и early reflections','Сначала выбрать тип'),C('Damping / Brightness','Поглощение верха','Темнее — дальше/мягче','Под source'),C('Low / High Cut','Фильтры return','Убирает mud и hiss','HPF 120–500 Hz'),C('Modulation','Движение хвоста','Сглаживает metallic ringing','Немного'),C('Ducking','Ослабляет reverb под dry','Сохраняет разборчивость','1–6 dB'),C('Mix','Dry/Wet','На send 100% wet','100% send')]
        recipes=[R('Lead vocal plate','Vocal',[('Pre-delay','30–80 ms'),('Decay','1.2–2.5 s'),('HPF','150–300 Hz'),('Ducking','2–5 dB')],'Плотный хвост без маскировки.'),R('Snare plate/room','Snare',[('Pre-delay','0–30 ms'),('Decay','0.6–1.8 s'),('LPF','По brightness')],'Добавляет размер.'),R('Short room','Drums/Instrument',[('Decay','0.3–0.9 s'),('Early Reflections','Выше'),('HPF','120–250 Hz')],'Склеивает сухие sources.'),R('Ambient','Synth/FX',[('Decay','5 s+'),('Filters','Сильно'),('Automation','Mix/feedback')],'Отдельный cinematic layer.')]
        techniques=['Один общий room помогает связать инструменты.','Ducking часто полезнее уменьшения wet.','EQ reverb return как отдельный source.']; warnings=['Низ reverb быстро создаёт mud.','Длинный tail перекрывает следующую гармонию.','Insert mix сложнее контролировать, чем send.']
    elif 'modulation' in s:
        controls=[C('Rate','Скорость движения','Определяет rhythm/chorus motion','Sync или медленно'),C('Depth','Глубина модуляции','Больше — явнее pitch/phase','Начать мало'),C('Delay / Detune','Разница копий','Создаёт width/doubling','5–30 ms, ±3–12 cents'),C('Feedback','Возврат эффекта','Усиливает flange/phase','Осторожно'),C('Stereo / Phase','Разница L/R','Расширяет, может портить mono','Проверить correlation'),C('Mix','Количество эффекта','Сохраняет center/dry','10–40% или send')]
        recipes=[R('Vocal widen','Vocal',[('Delay','10–25 ms'),('Detune','±4–9 cents'),('Mix','Send/10–30%')],'Dry остаётся в центре.'),R('Guitar chorus','Guitar',[('Rate','0.2–1 Hz'),('Depth','Малый/средний'),('Mix','10–35%')],'Добавляет движение.'),R('Rhythmic pan','Synth/Percussion',[('Rate','Tempo sync'),('Depth','По роли'),('Low band','Не панорамировать sub')],'Движение без нестабильного низа.')]
        techniques=['Используйте effect на send для устойчивого центра.','Разделяйте width по частотам.','Автоматизация часто точнее постоянного LFO.']; warnings=['Mono cancellation может убрать source.','Слишком широкий lead теряет фокус.','Не расширяйте sub без осознанной причины.']
    elif 'guitar и bass rigs' in s:
        controls=[C('Input / Gate','Уровень и шум','Слишком высокий input меняет gain structure','Калибровать DI'),C('Gain / Drive','Перегруз preamp','Больше — меньше articulation','Меньше, чем solo-ожидание'),C('Bass / Mid / Treble','Amp tone stack','Сильно взаимодействует','Настраивать с cab'),C('Presence / Resonance','Power-amp верх/низ','Меняет bite/weight','Осторожно'),C('Master','Power-amp behavior','Меняет saturation/dynamics','По модели'),C('Cab / IR','Кабинет и микрофон','Самое большое tonal изменение','Выбрать до post-EQ'),C('Mic / Position','Bright/dark и proximity','Center ярче, edge мягче','Двигать до EQ'),C('Output','Уровень','Нужен headroom','Без clipping')]
        recipes=[R('Modern metal rhythm','Electric Guitar',[('Gate','Точно'),('Gain','Ниже среднего'),('Bass','Умеренно'),('Cab','В контексте'),('Post HPF/LPF','По миксу')],'Tight и articulate double tracks.'),R('Clean/funk','Electric Guitar',[('Gain','Clean/edge'),('Compression','Перед amp'),('Mid','По атаке'),('Room','Короткий')],'Сохраняет pick dynamics.'),R('Bass split','Bass',[('Low','Clean compressed'),('Mids/Highs','Driven'),('Phase','Проверить'),('Bus','Общий EQ')],'Стабильный sub и читаемый grit.')]
        techniques=['Cab/IR выбирайте до радикального post-EQ.','Две реальные performance шире одного widener.','Clean-low/distorted-high bass split лучше переводится.']; warnings=['Слишком много gain уменьшает тяжесть и articulation.','Низ guitar amps конфликтует с bass.','Смешивание IR требует phase check.']
    elif 'creative fx' in s:
        controls=[C('Amount / Macro','Общая интенсивность','Больше — сильнее transformation','Начать 10–30%'),C('Mode / Algorithm','Тип эффекта','Меняет всю эстетику','Выбрать до тонкой настройки'),C('Time / Grain / FFT','Временная/спектральная структура','Меняет texture и latency','По материалу'),C('Feedback / Freeze','Накопление/удержание','Создаёт drones и peaks','Limiter после'),C('Modulation / Random','Движение/случайность','Генерирует вариации','Сохранить seed/preset'),C('Tone / Filters','Освобождает спектр','Помогает layer сесть в mix','HPF/LPF'),C('Mix / Output','Dry/wet и уровень','Parallel безопаснее','Send/printed layer')]
        recipes=[R('Vocal effect layer','Vocal FX',[('Mix','100% на копии'),('Filters','Сильно'),('Automation','Отдельные слова')],'Dry vocal сохраняет фокус.'),R('Cinematic texture','Piano/Synth',[('Amount','20–60%'),('Space','Long/dark'),('Render','В audio')],'Управляемый атмосферный layer.'),R('Transition','FX',[('Feedback/Freeze','Автоматизировать'),('Tone','Sweep'),('Limiter','После')],'Создаёт безопасный riser/fall.'),R('Glitch drums','Drums',[('Mode','Spectral/granular'),('Mix','10–40%'),('Resample','Лучшие фрагменты')],'Добавляет вариации без потери groove.')]
        techniques=['Печатайте удачные случайные результаты в audio.','Оставляйте dry source отдельно.','Фильтры и automation важнее максимального Amount.']; warnings=['Feedback может резко увеличить уровень.','Spectral FX размывают transients.','Постоянный creative effect быстро утомляет.']
    elif 'instruments' in s:
        controls=[C('Oscillator / Generator','Источник тембра','Определяет спектр','Выбрать форму до FX'),C('Filter','Tonal contour','Cutoff/resonance формируют яркость','Автоматизировать'),C('Amp Envelope','Громкостная огибающая','Attack/Decay/Sustain/Release задают форму','Под роль'),C('Modulation','LFO/envelopes/step','Добавляет движение','Начать с одной связи'),C('Unison / Voices','Плотность/ширина','Больше — шире и тяжелее CPU','Проверить mono'),C('Effects','Встроенные delay/reverb/color','Готовый tone, но меньше mix control','При необходимости печатать dry'),C('Output','Headroom','Предотвращает overload следующей chain','Оставить пики')]
        recipes=[R('Bass patch','Bass',[('Oscillator','Простой/богатый'),('Filter','Закрытый'),('Envelope','Короткий/средний'),('Stereo low','Mono')],'Стабильный фундамент.'),R('Lead','Synth Lead',[('Filter','Automation'),('Envelope','Быстрый attack'),('Delay','Send/filtered')],'Читаемый центр.'),R('Pad','Pad',[('Attack/Release','Длиннее'),('Modulation','Медленная'),('Low cut','Под arrangement')],'Не заполняет весь спектр.')]
        techniques=['Создавайте тембр под аранжировку, а не исправляйте его десятью plugins.','Ресемплируйте сложные evolving patches.','Отключайте встроенный reverb, если нужен общий mix space.']; warnings=['Unison может разрушить mono.','Слишком длинный release создаёт overlap.','Preset sub часто занимает лишний headroom.']
    elif 'metering' in s:
        controls=[C('Reference Level / Gain Match','Выравнивает громкость','Убирает bias «громче лучше»','Всегда level-match'),C('Mode / View','Выбирает meter/monitor','LUFS, TP, spectrum, stereo','По задаче'),C('Integration / Time','Окно измерения','Short-term vs integrated','Сброс перед измерением'),C('Target / Range','Ориентир','Не является обязательной целью','По delivery/жанру'),C('Mono / Speaker / Codec','Translation check','Показывает слабые места','Monitor only'),C('Bypass','Исключает из export','Предотвращает печать monitor FX','Проверить перед render')]
        recipes=[R('Reference A/B','Mix/Master',[('Gain Match','On'),('References','2–3 релевантных'),('Sections','Одинаковые')],'Честное tonal/dynamic сравнение.'),R('Final meter','Master',[('True Peak','On'),('LUFS','Integrated + Short-term'),('Stereo','Correlation/mono')],'Контроль delivery без chasing numbers.'),R('Small speaker','Mix',[('Mono','On'),('Level','Тихо'),('Focus','Vocal/kick/bass/hook')],'Быстро выявляет balance problems.')]
        techniques=['Проверяйте тихую громкость и mono.','Сравнивайте одинаковые секции с референсом.','Метры подтверждают решение, но не принимают его.']; warnings=['Не печатайте monitoring plugins.','Не копируйте reference spectrum буквально.','Одна LUFS-цель не подходит всей музыке.']
    else:
        controls=[C('Input','Входной уровень','Определяет реакцию processing','Оставить headroom'),C('Amount','Сила эффекта','Больше — заметнее','Начать мало'),C('Tone','Спектральный характер','Ярче/темнее','В контексте'),C('Mix','Dry/Wet','Параллельный контроль','По задаче'),C('Output','Компенсация уровня','Честный A/B','Level match')]
        recipes=[R('Track','Any Track',[('Amount','Малый'),('Mix','По задаче'),('Output','Level matched')],'Универсальная стартовая точка.'),R('Bus','Bus',[('Amount','Очень малый'),('A/B','Loudness matched')],'Сохраняет общую динамику.'),R('Creative','FX',[('Mix','Parallel'),('Automation','On')],'Безопасный характерный эффект.')]
        techniques=['Одна стадия — одна задача.','Настраивайте в контексте.','Сравнивайте при одинаковой громкости.']; warnings=['Не включайте модуль только из-за preset.','Избегайте лишнего gain.','Проверяйте mono и transients.']
    return {'controls':controls,'recipes':recipes,'techniques':techniques,'warnings':warnings,'status':status}

profiles={}
for f in families:
    profiles[f['key']]={**profile(f['category'],f['name']),**{k:f[k] for k in ['unites','choose','use','position']}}
    if profiles[f['key']]['position'] in PROFILE_POS_RU:
        profiles[f['key']]['position']=PROFILE_POS_RU[profiles[f['key']]['position']]

# ---------- Source maps ----------
source_records=[]; use_map=defaultdict(list); unknown=[]
source_sheets=[s for s in wb.sheetnames if re.match(r'^\d\d ',s)]
for sh in source_sheets:
    ws=wb[sh]; source_name=str(ws['A1'].value or sh)
    hdr=next(r for r in range(1,ws.max_row+1) if ws.cell(r,1).value=='Этап / задача')
    table=next(ws.tables[n] for n in ws.tables if range_boundaries(ws.tables[n].ref)[1]==hdr)
    _,minr,_,maxr=range_boundaries(table.ref)
    task_rows=[]
    for rr in range(minr+1,maxr+1):
        task=str(ws.cell(rr,1).value or '')
        main_txt=str(ws.cell(rr,2).value or '')
        mains=[]
        for line in main_txt.splitlines():
            payload=line[2:] if line.startswith('★ ') else line
            match=None
            for n in sorted(plugin_names,key=len,reverse=True):
                if payload==n or payload.startswith(n+' —'):
                    match=n; break
            if match: mains.append(match)
            elif payload: unknown.append((source_name,task,payload))
        other_txt=str(ws.cell(rr,3).value or '')
        others=[] if other_txt=='—' else [x.strip() for x in other_txt.split(', ') if x.strip()]
        for n in others:
            if n not in plugin_names: unknown.append((source_name,task,n))
        all_names=[]
        for n in mains+others:
            if n in plugin_names and n not in all_names: all_names.append(n)
        for n in all_names: use_map[n].append({'source':source_name,'task':task,'primary':n in mains})
        task_rows.append({'task':task,'main':mains,'others':others,'choose':str(ws.cell(rr,4).value or ''),'how':str(ws.cell(rr,5).value or ''),'position':str(ws.cell(rr,6).value or ''),'count':int(ws.cell(rr,7).value or 0)})
    source_records.append({'name':source_name,'sheet':sh,'tasks':task_rows,'count':sum(x['count'] for x in task_rows)})

# Replace the original flat list with a grouped, more precise source taxonomy.
import copy
base_sources={s['name']:s for s in source_records}
source_specs=[
('Барабаны и перкуссия','Бочка / Kick','Бочка / kick'),
('Барабаны и перкуссия','Малый барабан / Snare / Clap','Малый барабан / clap'),
('Барабаны и перкуссия','Toms','Томы / перкуссия'),
('Барабаны и перкуссия','Hi-hat / Cymbals','Overheads / тарелки / hi-hat'),
('Барабаны и перкуссия','Percussion','Томы / перкуссия'),
('Барабаны и перкуссия','Overheads','Overheads / тарелки / hi-hat'),
('Барабаны и перкуссия','Room Microphones','Room microphones / drum ambience'),
('Барабаны и перкуссия','Drum Loop','Room microphones / drum ambience'),
('Барабаны и перкуссия','Drum Bus','Drum bus / группа барабанов'),
('Низ','Bass Guitar','Бас-гитара'),
('Низ','Synth Bass','808 / synth bass / sub bass'),
('Низ','808 / Sub Bass','808 / synth bass / sub bass'),
('Низ','Bass Bus','Instrument bus / stem'),
('Вокал и речь','Lead Vocal','Lead vocal / основной вокал'),
('Вокал и речь','Backing Vocals','Backing vocals / вокальные слои'),
('Вокал и речь','Vocal Bus','Instrument bus / stem'),
('Вокал и речь','Speech / Podcast / Dialog','Речь / podcast / dialog'),
('Гитары','Electric Guitar','Электрогитара'),
('Гитары','Acoustic Guitar','Акустическая гитара'),
('Гитары','Guitar Bus','Instrument bus / stem'),
('Piano, Keys и Synth','Acoustic Piano','Piano / клавишные'),
('Piano, Keys и Synth','Electric Piano / Keys / Organ','Piano / клавишные'),
('Piano, Keys и Synth','Synth Lead / Pluck / Arp','Synth / pads / textures'),
('Piano, Keys и Synth','Pads / Textures','Synth / pads / textures'),
('Piano, Keys и Synth','Synth / Keys Bus','Instrument bus / stem'),
('Оркестровые источники','Strings','Strings / orchestral / acoustic ensemble'),
('Оркестровые источники','Brass / Woodwinds','Strings / orchestral / acoustic ensemble'),
('Оркестровые источники','Full Orchestral Ensemble','Strings / orchestral / acoustic ensemble'),
('Samples и FX','Samples / Loops','FX / transitions / sound design'),
('Samples и FX','FX / Transitions / Sound Design','FX / transitions / sound design'),
('Groups, stems и output','Instrument Stem','Instrument bus / stem'),
('Groups, stems и output','Mix Bus / Stereo Bus','Mix bus / стереошина'),
('Groups, stems и output','Premaster / Mastering','Mastering / финальный мастер'),
]
new_sources=[]
for group,new_name,base_name in source_specs:
    src=copy.deepcopy(base_sources[base_name]);src['name']=new_name;src['group']=group;src['sheet']=re.sub(r'[^a-z0-9]+','-',new_name.casefold()).strip('-');new_sources.append(src)
source_records=new_sources
# Rebuild source usage tags against the new taxonomy.
use_map=defaultdict(list)
for src in source_records:
    for task in src['tasks']:
        for n in task['main']+task['others']:
            if n in plugin_names: use_map[n].append({'source':src['name'],'task':task['task'],'primary':n in task['main']})

if unknown:
    print('WARNING unknown source plugin refs',len(unknown),unknown[:15])
for p in plugins:
    p['familyKey']=p['category']+'||'+p['family']
    p['uses']=use_map.get(p['name'],[])
    p['analogues']=sorted([n for n in plugin_names if plugin_by_name[n]['category']==p['category'] and plugin_by_name[n]['family']==p['family'] and n!=p['name']],key=str.casefold)[:12]
    p['search']=' '.join([p['name'],p['developer'],p['category'],p['family'],p['kind'],p['where'],p['description'],p['priority']]+[u['source']+' '+u['task'] for u in p['uses']]).casefold()

# ---------- Chains and one-click quick presets ----------
chains=[]
for ci,row in enumerate(wb['Все цепочки'].iter_rows(min_row=5,values_only=True),1):
    if row[0] and row[2]: chains.append({'id':f'legacy-{ci:03d}','source':str(row[0]),'goal':str(row[1] or ''),'chain':str(row[2]),'setup':str(row[3] or ''),'alternatives':str(row[4] or ''),'control':str(row[5] or ''),'quickPreset':False,'steps':[]})

def task_plan(source,available):
    s=source.casefold()
    if 'бочка' in s or 'kick' in s: wanted=['Фаза / стерео','EQ / тон','Транзиенты','Низ / фундамент','Limiter / clipper']
    elif 'snare' in s or 'малый' in s: wanted=['Gate / expander','EQ / тон','Транзиенты','Компрессия / уровень','Reverb / пространство']
    elif 'том' in s or 'перкус' in s: wanted=['Gate / expander','EQ / тон','Транзиенты','Компрессия / уровень','Reverb / пространство']
    elif 'overhead' in s: wanted=['Очистка / repair','EQ / тон','Компрессия / уровень','Сатурация / цвет','Фаза / стерео']
    elif 'drum ambience' in s or 'room microphone' in s: wanted=['EQ / тон','Компрессия / уровень','Транзиенты','Сатурация / цвет','Creative FX']
    elif 'drum bus' in s: wanted=['EQ / тон','Компрессия / уровень','Транзиенты','Сатурация / цвет','Limiter / clipper']
    elif 'бас-гитара' in s: wanted=['Фаза / стерео','EQ / тон','Компрессия / уровень','Amp / cabinet / pedal','Сатурация / цвет']
    elif '808' in s or 'synth bass' in s: wanted=['Фаза / стерео','EQ / тон','Компрессия / уровень','Низ / фундамент','Limiter / clipper']
    elif 'lead vocal' in s or 'основной вокал' in s: wanted=['Очистка / repair','EQ / тон','Компрессия / уровень','Сатурация / цвет','Reverb / пространство']
    elif 'backing vocal' in s: wanted=['EQ / тон','Компрессия / уровень','Очистка / repair','Модуляция / ширина','Reverb / пространство']
    elif 'речь' in s or 'podcast' in s or 'dialog' in s: wanted=['Очистка / repair','Channel strip / macro','Компрессия / уровень','Limiter / clipper','Контроль / анализ']
    elif 'акустичес' in s: wanted=['Очистка / repair','EQ / тон','Компрессия / уровень','Сатурация / цвет','Reverb / пространство']
    elif 'электрогитар' in s: wanted=['Gate / expander','Amp / cabinet / pedal','EQ / тон','Компрессия / уровень','Delay / echo','Reverb / пространство']
    elif 'piano' in s or 'strings' in s or 'orchestral' in s: wanted=['EQ / тон','Компрессия / уровень','Сатурация / цвет','Модуляция / ширина','Reverb / пространство']
    elif 'synth / pads' in s: wanted=['EQ / тон','Компрессия / уровень','Сатурация / цвет','Delay / echo','Reverb / пространство']
    elif 'fx / transitions' in s: wanted=['Creative FX','EQ / тон','Delay / echo','Reverb / пространство','Limiter / clipper']
    elif 'instrument bus' in s: wanted=['EQ / тон','Компрессия / уровень','Сатурация / цвет','Фаза / стерео','Limiter / clipper']
    elif 'mix bus' in s or 'mastering' in s: wanted=['EQ / тон','Компрессия / уровень','Сатурация / цвет','Limiter / clipper','Контроль / анализ']
    else: wanted=['EQ / тон','Компрессия / уровень','Сатурация / цвет','Reverb / пространство']
    return [x for x in wanted if x in available]

def style_score(p,style,rank,is_main):
    text=' '.join([p['name'],p['developer'],p['category'],p['family'],p['kind'],p['description'],p['priority']]).casefold()
    score=rank+(0 if is_main else 18)
    if style=='clean':
        if any(x in text for x in ['чист','прозрач','clean','transparent','precision','точн']): score-=35
        if any(x in text for x in ['creative','fuzz','distortion','lo-fi','агрессив']): score+=25
        if p['priority']=='Основной': score-=18
    elif style=='character':
        if any(x in text for x in ['характер','analog','vintage','tube','tape','transformer','warm','color','агрессив','fet']): score-=38
        if 'чист' in text or 'transparent' in text: score+=12
    elif style=='fast':
        if p['priority']=='Быстрый workflow': score-=60
        if any(x in p['family'].casefold() for x in ['macro','chain','strip','finisher']): score-=35
        if p['priority']=='Основной': score-=10
    elif style=='creative':
        if p['priority']=='Уникальный / специальный': score-=60
        if 'creative' in p['category'].casefold(): score-=45
        if any(x in text for x in ['granular','lo-fi','fuzz','cinematic','random','spectral','pitch','dark']): score-=30
        if is_main: score+=8
    else:
        if is_main: score-=30
        if p['priority']=='Основной': score-=20
    return score

def choose_for(taskrow,style):
    names=[n for n in taskrow['main']+taskrow['others'] if n in plugin_by_name]
    ranked=sorted(names,key=lambda n:style_score(plugin_by_name[n],style,names.index(n),n in taskrow['main']))
    return ranked[0] if ranked else None, ranked[1] if len(ranked)>1 else None

style_meta={
    'minimal':('Минимальная','Только необходимые стадии; хороший старт без лишней обработки.','Уберите любой stage, разница от которого не нужна.'),
    'clean':('Чистая','Максимально прозрачные инструменты и умеренные настройки.','Делайте level-matched A/B после каждой стадии.'),
    'character':('Характерная','Больше analog color, плотности и выраженного почерка.','Следите за накоплением saturation и low-mid.'),
    'fast':('Быстрая macro','Минимум окон и быстрый mix-ready результат.','Macro не должен скрывать отдельную проблему исходника.'),
    'creative':('Creative','Необычные варианты для слоёв, переходов и слышимого эффекта.','Лучше parallel/send или отдельный printed layer.'),
}
quick=[]
for source in source_records:
    taskmap={t['task']:t for t in source['tasks']}; base=task_plan(source['name'],set(taskmap))
    seen=set()
    for style,(label,setup,control) in style_meta.items():
        plan=base[:3] if style=='minimal' else list(base)
        if style=='fast' and 'Channel strip / macro' in taskmap and 'Channel strip / macro' not in plan: plan=['Channel strip / macro']+plan[:3]
        if style=='creative' and 'Creative FX' in taskmap and 'Creative FX' not in plan: plan=['Creative FX']+plan[:4]
        steps=[]; alts=[]
        for task in plan[:6]:
            name,alt=choose_for(taskmap[task],style)
            if name and name not in [x['name'] for x in steps]: steps.append({'task':task,'name':name})
            if alt: alts.append(alt)
        signature=tuple(x['name'] for x in steps)
        if len(steps)<2 or signature in seen: continue
        seen.add(signature)
        slug=re.sub(r'[^a-z0-9]+','-',source['sheet'].casefold()).strip('-')
        quick.append({'id':f'quick-{slug}-{style}','source':source['name'],'goal':f'Быстрый пресет · {label}','chain':' → '.join(x['name'] for x in steps),'setup':setup,'alternatives':', '.join(dict.fromkeys(alts)),'control':control,'quickPreset':True,'steps':steps})
# Replace algorithmic/legacy chains with manually curated, conservative presets.
from curated_chain_presets import PRESETS
quick=PRESETS
chains=[]
source_task_map={s['name']:{t['task'] for t in s['tasks']} for s in source_records}
source_by_name={s['name']:s for s in source_records}
curated_by_task=defaultdict(list)
used_tasks=defaultdict(set)
NEW_STAGES={'Gain staging / уровни','Тюнинг / pitch','Шумодав / denoise','Убрать резкость / de-harsh','Де-эссер / sibilance','Параллельная компрессия / parallel','Dither / экспорт'}
for preset in quick:
    assert preset['source'] in source_task_map, preset['source']
    preset['style']=preset['goal'].split('·',1)[-1].strip()
    send_n=parallel_n=0
    for step in preset['steps']:
        assert step['name'] in plugin_by_name, (preset['id'],step['name'])
        assert step['task'] in source_task_map[preset['source']] or step['task'] in NEW_STAGES, (preset['id'],step['task'])
        assert step['lane'] in {'insert','send','monitor','source'}, (preset['id'],step['lane'])
        used_tasks[preset['source']].add(step['task'])
        if step['name'] not in curated_by_task[(preset['source'],step['task'])]:
            curated_by_task[(preset['source'],step['task'])].append(step['name'])
        taskrow=next((t for t in source_by_name[preset['source']]['tasks'] if t['task']==step['task']),None)
        if taskrow and step['name'] not in taskrow['main']+taskrow['others']:
            taskrow['main'].append(step['name'])
        if step['lane']=='send':
            _bus=step.get('bus') or ''
            if _bus.startswith('Send ') and len(_bus)==6:
                send_n=max(send_n, ord(_bus[-1])-64)
            elif _bus.startswith('Parallel ') and len(_bus)==10:
                parallel_n=max(parallel_n, ord(_bus[-1])-64)
            elif step['task'] in {'Компрессия / уровень','Сатурация / цвет','Creative FX'} and step['task'] not in {'Delay / echo','Reverb / пространство'}:
                parallel_n+=1;step['bus']=f'Parallel {chr(64+parallel_n)}'
            else:
                send_n+=1;step['bus']=f'Send {chr(64+send_n)}'
        elif step['lane']=='monitor': step['bus']='Monitoring'
        elif step['lane']=='source': step['bus']='Source / Instrument'
        else: step['bus']='Main Inserts'
        low=(step.get('settings') or '').casefold()
        if 'sidechain' in low or 'external sc' in low or 'external kick' in low:
            step['sidechain']={'source':'Бочка / Kick','target':preset['source'],'keyInput':'External Sidechain','frequencyRange':'Broadband; для low-end конфликта начать с 40–120 Hz','note':'Настроить Attack/Release или dynamic range по groove.'}
    # Rebuild the human-readable chain with explicit routing lanes.
    lane_parts=[]
    inserts=[s['name'] for s in preset['steps'] if s['lane']=='insert']
    if inserts: lane_parts.append('Inserts: '+' → '.join(inserts))
    for step in [s for s in preset['steps'] if s['lane']=='send']:
        lane_parts.append(f"{step['bus']}: {step['name']}")
    monitors=[s['name'] for s in preset['steps'] if s['lane']=='monitor']
    if monitors: lane_parts.append('Monitoring: '+' → '.join(monitors))
    preset['chain']=' | '.join(lane_parts)

# Reduce each source to stages that are actually used by its curated presets,
# and prepare small recommendation tiers for simple mode.
def recommendation_bucket(p):
    text=' '.join([p['name'],p['category'],p['family'],p['kind'],p['description'],p['priority']]).casefold()
    if p['priority']=='Быстрый workflow' or any(x in p['family'].casefold() for x in ['macro','chain','strip','finisher']): return 'fast'
    if any(x in text for x in ['analog','vintage','tube','tape','transformer','характер','color','fuzz','distortion','warm']): return 'character'
    if p['priority']=='Основной' or any(x in text for x in ['чист','clean','transparent','precision','прозрач']): return 'clean'
    return 'other'

STAGE_ROW_DEFAULTS={
 'Gain staging / уровни':('Gain/trim или meter с регулировкой уровня','Выставить пики примерно −6…−3 dBFS и одинаковую громкость между дублями.','Первым в цепочке, до обработки.'),
 'Тюнинг / pitch':('Melodyne, Auto-Tune или встроенный тюнинг DAW','ARA или первый insert на сухом сигнале; править отдельные ноты, сохраняя вибрато.','До EQ и компрессии.'),
 'Шумодав / denoise':('RX, Clarity Vx или другой шумодав','Минимальное снижение, при котором шум уходит; следить за «водой» и согласными.','До компрессии, которая поднимет шум.'),
 'Убрать резкость / de-harsh':('bx_refinement, Soothe или динамический EQ','Динамический срез 2–6 кГц только по слышимой жёсткости; сравнивать на равной громкости.','До компрессии или сразу после неё.'),
 'Де-эссер / sibilance':('FabFilter Pro-DS, Waves Sibilance или аналогичный де-эссер','Снижение 2–4 дБ на 5–9 кГц; проверить, что согласные не пропали.','После компрессии и подъёма верха.'),
 'Параллельная компрессия / parallel':('Компрессор с быстрой атакой и высоким ratio','Send 100% wet, сильное сжатие; смешать с сухим сигналом и проверить фазу.','На отдельной send-ветке рядом с основной цепочкой.'),
}

# Разделяем старую строку «Очистка» по семьям плагинов. Иначе редкие
# де-эссеры, шумодавы и реставрация потеряли бы свои привязки к источникам.
_NATURAL_STAGE={'Channel strips и macros':'Channel strip / macro','Guitar и bass rigs':'Amp / cabinet / pedal','EQ и tone shaping':'EQ / тон','Dynamics':'Компрессия / уровень','Saturation и color':'Сатурация / цвет','Modulation и stereo':'Модуляция / ширина','Delay':'Delay / echo','Reverb':'Reverb / пространство','Creative FX и sound design':'Creative FX','Low-end processing':'Низ / фундамент'}
def _split_cleanup_stage(name):
    p=plugin_by_name.get(name) or {}
    fam=p.get('family','');cat=p.get('category','')
    if fam=='De-essers': return 'Де-эссер / sibilance'
    if fam=='Pitch correction': return 'Тюнинг / pitch'
    if fam=='De-harsh и spectral repair': return 'Убрать резкость / de-harsh'
    if fam=='Noise, breath и de-reverb' or cat=='Cleanup и restoration': return 'Шумодав / denoise'
    return _NATURAL_STAGE.get(cat,'Шумодав / denoise')
for src in source_records:
    moved={}
    kept=[]
    for row in src['tasks']:
        if row['task']!='Очистка / repair':
            kept.append(row);continue
        for n in row['main']+row['others']:
            moved.setdefault(_split_cleanup_stage(n),[]).append(n)
    if not moved: continue
    src['tasks']=kept
    for stage,names in moved.items():
        used_tasks[src['name']].add(stage)
        row=next((t for t in src['tasks'] if t['task']==stage),None)
        if not row:
            choose,how,position=STAGE_ROW_DEFAULTS.get(stage,('Подходящий плагин для этого этапа','Начать с малого и сравнить на равной громкости.','По месту в цепочке.'))
            row={'task':stage,'main':[],'others':[],'choose':choose,'how':how,'position':position,'count':0,'recommended':[],'clean':[],'character':[],'fast':[],'extra':[]}
            src['tasks'].append(row)
        for n in names:
            if n not in row['main']+row['others']: row['main'].append(n)

# Новые этапы, появившиеся после разделения «Очистки», получают строку
# в карте источника: иначе список кандидатов и подсказки остались бы пустыми.
for src in source_records:
    have={t['task'] for t in src['tasks']}
    for task_name in sorted(used_tasks[src['name']]):
        if task_name in have: continue
        choose,how,position=STAGE_ROW_DEFAULTS.get(task_name,('Подходящий плагин для этого этапа','Начать с малого и сравнить на равной громкости.','По месту в цепочке.'))
        src['tasks'].append({'task':task_name,'main':[],'others':[],'choose':choose,'how':how,'position':position,'count':0,'recommended':[],'clean':[],'character':[],'fast':[],'extra':[]})
    src['tasks']=[t for t in src['tasks'] if t['task'] in used_tasks[src['name']]]
    for task in src['tasks']:
        all_names=list(dict.fromkeys(task['main']+task['others']))
        recommended=curated_by_task[(src['name'],task['task'])]
        remaining=[n for n in all_names if n not in recommended and n in plugin_by_name]
        buckets={'clean':[],'character':[],'fast':[],'other':[]}
        for n in remaining: buckets[recommendation_bucket(plugin_by_name[n])].append(n)
        task['recommended']=recommended[:6]
        task['clean']=buckets['clean'][:3]
        task['character']=buckets['character'][:3]
        task['fast']=buckets['fast'][:3]
        used=set(task['recommended']+task['clean']+task['character']+task['fast'])
        task['extra']=[n for n in all_names if n not in used and n in plugin_by_name]
        task['main']=task['recommended']
        task['others']=task['clean']+task['character']+task['fast']+task['extra']
        task['count']=len(set(task['main']+task['others']))
    src['count']=sum(t['count'] for t in src['tasks'])
    src['goals']=[p['style'] for p in quick if p['source']==src['name']]

# Explicitly place the 22 catalog entries that were previously visible only in
# the global catalog. These mappings are conservative alternatives, not primary
# recommendations; each target Stage already exists in the curated taxonomy.
EXTRA_PLUGIN_USES={
'Celemony Melodyne':[('Lead Vocal','Тюнинг / pitch'),('Backing Vocals','Тюнинг / pitch')],
'CLA MixDown':[('Mix Bus / Stereo Bus','Сатурация / цвет')],
'Maserati GRP':[('Instrument Stem','Channel strip / macro'),('Vocal Bus','Channel strip / macro')],
'JJP Percussion':[('Percussion','Компрессия / уровень')],
'Maserati ACG':[('Acoustic Guitar','Channel strip / macro')],
'C1 Compressor/Gate':[('Бочка / Kick','Gate / expander'),('Малый барабан / Snare / Clap','Gate / expander'),('Electric Guitar','Gate / expander')],
'Waves MaxxVolume':[('Speech / Podcast / Dialog','Компрессия / уровень'),('Lead Vocal','Компрессия / уровень')],
'Waves OneKnob Louder':[('Samples / Loops','Компрессия / уровень'),('Instrument Stem','Компрессия / уровень')],
'bx_opto':[('Lead Vocal','Компрессия / уровень'),('Bass Guitar','Компрессия / уровень')],
'Vertigo VSC-2':[('Drum Bus','Компрессия / уровень'),('Guitar Bus','Компрессия / уровень'),('Mix Bus / Stereo Bus','Компрессия / уровень')],
'Waves PuigChild 660':[('Lead Vocal','Компрессия / уровень'),('Bass Guitar','Компрессия / уровень'),('Room Microphones','Компрессия / уровень')],
'bx_digital V3':[('Mix Bus / Stereo Bus','EQ / тон'),('Premaster / Mastering','EQ / тон')],
'Waves Q-Clone':[('Instrument Stem','EQ / тон'),('Mix Bus / Stereo Bus','EQ / тон')],
'Waves Q10 / Q2 / Q1':[('Бочка / Kick','EQ / тон'),('Lead Vocal','EQ / тон'),('Electric Guitar','EQ / тон')],
'Friedman Buxom Betty':[('Electric Guitar','Amp / cabinet / pedal')],
'Tone King Imperial MKII':[('Electric Guitar','Amp / cabinet / pedal')],
'ENGL E765 Retro Tube':[('Electric Guitar','Amp / cabinet / pedal')],
'Suhr Koji Comp':[('Electric Guitar','Компрессия / уровень')],
'Abbey Road Studio 3':[('Mix Bus / Stereo Bus','Контроль / анализ'),('Premaster / Mastering','Контроль / анализ')],
'Waves PS22 Stereo Maker':[('Electric Piano / Keys / Organ','Модуляция / ширина'),('Acoustic Guitar','Модуляция / ширина')],
'bx_solo':[('Mix Bus / Stereo Bus','Контроль / анализ'),('Premaster / Mastering','Контроль / анализ')],
'Manny Marroquin Tone Shaper':[('Vocal Bus','Сатурация / цвет'),('Drum Loop','Сатурация / цвет')],
}
EXTRA_PLUGIN_USES.update(ACOUSTICA_USES)
EXTRA_PLUGIN_USES.update(AUDIOPUNKS_USES)
EXTRA_PLUGIN_USES.update(ZYNAPTIQ_USES)
EXTRA_PLUGIN_USES.update(STYX_USES)
EXTRA_PLUGIN_USES.update(MMEDIA_USES)
EXTRA_PLUGIN_USES.update(BLUECAT_USES)

EXTRA_PLUGIN_USES.update(VENDOR_USES)
EXTRA_PLUGIN_USES.update(BLACK_ROOSTER_USES)
EXTRA_PLUGIN_USES.update(BLACK_SALT_USES)
EXTRA_PLUGIN_USES.update(INSTALLED_USES)
EXTRA_PLUGIN_USES.update(NEW_EFFECTS_USES)
EXTRA_PLUGIN_USES.update(FAVORITES_USES)
for name,uses in EXTRA_PLUGIN_USES.items():
    assert name in plugin_by_name,name
    for source,task_name in uses:
        src=next(s for s in source_records if s['name']==source)
        task=next((t for t in src['tasks'] if t['task']==task_name or t['task'].strip("'\"")==task_name),None)
        if not task:
            print('SKIP EXTRA USE (no task row):',name,'|',source,'|',task_name)
            continue
        if name not in task['main']+task['others']:
            task['others'].append(name);task['extra'].append(name);task['count']+=1
for src in source_records: src['count']=sum(t['count'] for t in src['tasks'])

# Pro-Q 4 occupies the same EQ / тон slots as Pro-Q 3; it is an analogue, not a chain replacement.
for src in source_records:
    for task in src['tasks']:
        names=task['main']+task['others']
        if 'FabFilter Pro-Q 3' in names and 'FabFilter Pro-Q 4' not in names:
            task['others'].append('FabFilter Pro-Q 4')
            if 'extra' in task: task['extra'].append('FabFilter Pro-Q 4')
            task['count']=len(set(task['main']+task['others']))
for src in source_records: src['count']=sum(t['count'] for t in src['tasks'])

# Rebuild plugin-use tags only from the refined 33-source taxonomy.
for p in plugins: p['uses']=[]
for src in source_records:
    for task in src['tasks']:
        for n in task['main']+task['others']:
            if n not in plugin_by_name: continue
            use={'source':src['name'],'task':task['task'],'primary':n in task['recommended']}
            if not any(u['source']==use['source'] and u['task']==use['task'] for u in plugin_by_name[n]['uses']):
                plugin_by_name[n]['uses'].append(use)
# Рукописные правки карточек (полнота описаний Styx Audio и опечатки).
for _name, _patch in CARD_COPY_OVERRIDES.items():
    _p = plugin_by_name.get(_name)
    if _p:
        _p.update(_patch)
for p in plugins:
    for _field in ('kind', 'where', 'description'):
        if isinstance(p.get(_field), str) and 'шинаes' in p[_field]:
            p[_field] = p[_field].replace('шинаes', 'шины')
for p in plugins:
    p['search']=' '.join([p['name'],p['developer'],p['category'],p['family'],p['kind'],p['where'],p['description'],p['priority']]+[u['source']+' '+u['task'] for u in p['uses']]).casefold()
chains.extend(quick)
# Validate all curated chains against authoritative web-research principles,
# fill the remaining empty setting notes, normalize return buses and attach an
# evidence trail visible in the offline application.
from chain_research_audit import audit_chains, RESEARCH_SOURCES
chains=audit_chains(chains)
from chain_text_ru import to_russian as _ru
def _ru_chain(c):
    for k in ('goal','style','setup','alternatives'):
        if isinstance(c.get(k),str): c[k]=_ru(c[k])
    c['preflight']=[_ru(x) for x in c.get('preflight',[])]
    wa=c.get('webAudit') or {}
    if wa:
        wa['checks']=[_ru(x) for x in wa.get('checks',[])]
        if isinstance(wa.get('summary'),str): wa['summary']=_ru(wa['summary'])
        if isinstance(wa.get('risk'),str): wa['risk']=_ru(wa['risk'])
        if isinstance(wa.get('status'),str): wa['status']=_ru(wa['status'])
        wa['normalizations']=[_ru(x) for x in wa.get('normalizations',[])]
    for st in c.get('steps',[]):
        for k in ('settings','how','purpose','condition','skipWhen','listenFor'):
            if isinstance(st.get(k),str): st[k]=_ru(st[k])
    return c
chains=[_ru_chain(c) for c in chains]
chains=attach_mix_order(chains)
routing=[]
for row in wb['Маршрутизация'].iter_rows(min_row=5,values_only=True):
    if row[0]: routing.append({'scenario':str(row[0]),'source':str(row[1] or ''),'route':str(row[2] or ''),'practice':str(row[3] or '')})

# Add a structured, source-aware practical guide to every catalog entry.
# Generic family information remains clearly labelled; it is never presented as
# a verbatim transcription of a product manual.
from plugin_guide_enrichment import enrich_plugins, PRODUCT_CONTROLS, PRODUCT_INFORMED_NAMES
from official_plugin_references import apply_official_references
for p in plugins:
    p['standalone']=p['name']=='Session Inspector'
    _ru_display(p)

# Названия источников по-русски: из них собирается «Для чего подходит»
SOURCE_RU = {
    'Lead Vocal': 'ведущий вокал', 'Electric Guitar': 'электрогитара', 'Vocal Bus': 'вокальная шина',
    'Premaster / Mastering': 'премастер и мастеринг', 'Toms': 'томы', 'Guitar Bus': 'гитарная шина',
    'Drum Bus': 'барабанная шина', 'Synth / Keys Bus': 'шина синтезаторов и клавишных',
    'Room Microphones': 'комнатные микрофоны', 'Samples / Loops': 'сэмплы и лупы',
    'Pads / Textures': 'пэды и текстуры', 'Bass Guitar': 'бас-гитара',
    'Mix Bus / Stereo Bus': 'шина микса и стереошина', 'Backing Vocals': 'бэк-вокал',
    'FX / Transitions / Sound Design': 'эффекты, переходы и саунд-дизайн', 'Drum Loop': 'барабанный луп',
    'Bass Bus': 'басовая шина', 'Speech / Podcast / Dialog': 'речь, подкаст и диалог',
    'Instrument Stem': 'инструментальный стем', 'Synth Lead / Pluck / Arp': 'лид, щипок и арпеджио синтезатора',
    'Percussion': 'перкуссия', 'Full Orchestral Ensemble': 'полный оркестр',
    'Brass / Woodwinds': 'медные и деревянные духовые', 'Strings': 'струнные',
    'Electric Piano / Keys / Organ': 'электропиано, клавишные и орган', '808 / Sub Bass': '808 и суб-бас',
    'Acoustic Guitar': 'акустическая гитара', 'Hi-hat / Cymbals': 'хэт и тарелки',
    'Acoustic Piano': 'акустическое фортепиано', 'Overheads': 'оверхэды', 'Synth Bass': 'синтезаторный бас',
}
# Слова, которые остались в списках «где применять» у курируемых карточек
WHERE_WORDS = [
    ('mix-bus', 'шина микса'), ('Mix-bus', 'шина микса'), ('mix bus', 'шина микса'),
    ('Drum-шина', 'барабанная шина'), ('Drum-', 'барабанная '), ('Drum ', 'барабанная '),
    ('demo master', 'демо-мастер'), ('Demo master', 'демо-мастер'),
    ('snare', 'малый барабан'), ('kick', 'бочка'), ('guitars', 'гитары'), ('guitar', 'гитара'),
    ('piano', 'фортепиано'), ('drums', 'барабаны'), ('bus', 'шина'), ('stem', 'стем'),
    ('synth-шина', 'шина синтезаторов'), ('instrument buses', 'инструментальные шины'),
    ('buses', 'шины'), ('Buses', 'шины'),
]
def _ru_where(text):
    out = str(text or '')
    # Сначала множественное число: иначе 'bus' внутри 'buses' даёт «шинаes».
    out = re.sub(r'\bbuses\b', 'шины', out, flags=re.IGNORECASE)
    for a, b in WHERE_WORDS:
        out = out.replace(a, b)
    out = out.replace('  ', ' ').strip()
    return out[0].upper() + out[1:] if out else out


# Курируемые карточки: «куда ставить» и «как подключить» обычными словами
PLACEMENT_RU = {
 'Gate или педаль → усилитель → кабинет/IR → EQ и de-harsh.': 'Гейт или педаль → усилитель → кабинет с импульсом (IR) → эквалайзер и смягчение резкости.',
 'После cleanup, до sends.': 'После чистки, до посылов.',
 'Основная track chain.': 'Основная цепочка дорожки.',
 'После tuning/repair, до sends.': 'После настройки высоты и исправлений, до посылов.',
 'До compressor для реакции; после — для density.': 'До компрессора — чтобы она реагировала; после — для плотности.',
 'Corrective — рано; broad tone — после dynamics.': 'Исправляющий — в начале; общий тон — после динамики.',
 'Разделение DI и перегруза → усилитель и кабинет → шина.': 'Разделение DI и перегруза → усилитель и кабинет → шина.',
 'Финальная bus chain до meters.': 'Финальная цепочка шины до измерителей.',
 'После phase; перед saturation/limiting.': 'После фазы; перед сатурацией и лимитером.',
 'Последняя processing-stage перед meters.': 'Последняя ступень обработки перед измерителями.',
 'Bus insert; часто включать рано в работе.': 'В разрыв шины (insert); часто включать рано в работе.',
 'Педаль → усилитель → кабинет → EQ после.': 'Педаль → усилитель → кабинет → эквалайзер после.',
 'После dynamics, до limiter.': 'После динамики, до лимитера.',
 'После phase/gate.': 'После фазы и гейта.',
 'Parallel/send или printed layer.': 'Параллельно, посылом или отдельной записанной дорожкой.',
 'До основной compression и saturation.': 'До основной компрессии и сатурации.',
 'После peak catcher либо как единственный gentle compressor.': 'После ограничителя пиков либо как единственный мягкий компрессор.',
 'После corrective EQ или до character EQ.': 'После исправляющего эквалайзера или до окрашивающего.',
 'После cleanup, часто после compression.': 'После чистки, часто после компрессии.',
 'Creative insert; контролировать peaks после resonance.': 'Творческий эффект в разрыв; следить за пиками после резонанса.',
 'Ближе к концу или monitor chain.': 'Ближе к концу или в цепочке прослушивания.',
 'После яркого EQ/saturation или двумя лёгкими стадиями.': 'После яркого эквалайзера и сатурации или двумя лёгкими ступенями.',
 'Самое начало цепи, до compression.': 'Самое начало цепочки, до компрессии.',
 'Обычно send/return.': 'Обычно посылом с возвратом (send/return).',
 'После broad EQ; до color/limiting.': 'После общего эквалайзера; до окраски и лимитера.',
 'После corrective EQ, до limiter.': 'После исправляющего эквалайзера, до лимитера.',
 'До mastering dynamics.': 'До мастеринговой динамики.',
 'Обычно send 100% wet.': 'Обычно посылом, возврат на 100% обработанный (wet).',
 'После cleanup; до blend/bus processing.': 'После чистки; до подмешивания и обработки шины.',
 'После clean vocal chain или на копии.': 'После чистой вокальной цепочки или на копии дорожки.',
 'Creative send; limiter на feedback return.': 'Творческий посыл; лимитер на возврате обратной связи.',
 'После cleanup; часто перед opto.': 'После чистки; часто перед опто-компрессором.',
 'Ранний tone stage либо после dynamics.': 'Ранняя ступень тона либо после динамики.',
 'После dynamics, до reverb.': 'После динамики, до реверберации.',
 'До/после compressor — сравнить оба порядка.': 'До или после компрессора — сравнить оба порядка.',
 'Конец track/bus; на master перед limiter.': 'Конец дорожки или шины; на мастере перед лимитером.',
 'Parallel/send или character insert после cleanup.': 'Параллельно, посылом или окрашивающий эффект в разрыв после чистки.',
 'После repair, до heavy compression.': 'После исправлений, до сильной компрессии.',
 'Финальный master stage.': 'Финальная ступень мастера.',
 'Character EQ до/после compression.': 'Окрашивающий эквалайзер до или после компрессии.',
 'Send/return, фильтровать low mids.': 'Посылом с возвратом; фильтровать низкую середину.',
 'После dynamics или перед bus compressor.': 'После динамики или перед компрессором шины.',
 'После repair/phase.': 'После исправлений и фазы.',
 'После corrective EQ; до финального limiting.': 'После исправляющего эквалайзера; до финального лимитирования.',
 'После comping/editing, до EQ, compression и time effects.': 'После склейки и редактирования, до эквалайзера, компрессии и эффектов времени.',
 'Send/return после основного tone.': 'Посылом с возвратом после основной работы с тоном.',
 'После cleanup; иногда перед финальным de-esser.': 'После чистки; иногда перед финальным де-эссером.',
 'Перед amp либо после amp как cab stage.': 'Перед усилителем либо после него как ступень кабинета.',
 'После phase/EQ; до final clip.': 'После фазы и эквалайзера; до финального клиппинга.',
 'Последние monitor inserts.': 'Последние вставки в цепочке прослушивания.',
 'Insert или send после tone.': 'В разрыв или посылом после работы с тоном.',
 'Send/return; monitoring tools — только monitor chain.': 'Посылом с возвратом; инструменты контроля — только в цепочке прослушивания.',
 'Ранний tone stage или mix-bus color.': 'Ранняя ступень тона или окраска шины микса.',
 'Creative insert, затем render.': 'Творческий эффект в разрыв, затем запись в файл.',
 'После EQ/phase, до clip.': 'После эквалайзера и фазы, до клиппинга.',
 'До saturation/clip/limiter.': 'До сатурации, клиппинга и лимитера.',
 'До или после gentle bus compression.': 'До или после мягкой компрессии шины.',
 'Самый конец monitor chain.': 'Самый конец цепочки прослушивания.',
 'После dynamics; до ambience.': 'После динамики; до атмосферы и реверберации.',
 'Творческий send или записанный слой.': 'Творческий посыл или отдельно записанный слой.',
 'Творческий insert или send.': 'Творческий эффект в разрыв или посылом.',
 'На stem после EQ, до saturation/limiting.': 'На стеме после эквалайзера, до сатурации и лимитера.',
 'Monitor/diagnostic stage; не печатать в export.': 'Ступень контроля и диагностики; в экспорт не идёт.',
 'Standalone HTML utility; открыть отдельно до запуска DAW.': 'Отдельная программа, не плагин: открыть до запуска DAW.',
 'Вне audio chain или как host.': 'Вне цепочки обработки или как хост-программа.',
 'В самом начале цепи после editing.': 'В самом начале цепочки, после редактирования.',
 'Creative insert или parallel layer.': 'Творческий эффект в разрыв или параллельный слой.',
 'Post-fader send на surround-return-шину либо insert.': 'Посылом после фейдера на шину возврата surround либо в разрыв.',
 'Insert в Main Mix (или Main в Control Room).': 'В разрыв главного микса (Main) либо Main в контрольной комнате (Control Room).',
 'Send на aux (wet only).': 'Посылом на вспомогательную шину (aux), только обработанный сигнал (wet).',
}
ROUTING_RU = {
 'После corrective EQ либо до character EQ.': 'После исправляющего эквалайзера либо до окрашивающего.',
 'Corrective EQ рано; character EQ после dynamics по задаче.': 'Исправляющий эквалайзер — в начале; окрашивающий — после динамики, по задаче.',
 'Обычно post-fader send, 100% wet return.': 'Обычно посылом (send) после фейдера; возврат на 100% обработанный (wet).',
 'До compressor для реакции, после для finishing density.': 'До компрессора — чтобы она реагировала; после — для плотности на финише.',
 'Source/amp stage до corrective post-EQ.': 'Сначала источник и усилитель, затем исправляющий эквалайзер.',
 'Первым insert до EQ, saturation и upward compression.': 'Первым в разрыв дорожки (insert), до эквалайзера, сатурации и подтягивания тихих мест.',
 'В конце processing chain; meter после limiter.': 'В самом конце цепочки; измеритель — после лимитера.',
 'До/после compressor — выбрать лучший порядок.': 'До или после компрессора — выбрать лучший порядок на слух.',
 'Основная track/bus chain; не обязаны работать все modules.': 'Основная цепочка дорожки или шины; не все модули обязаны работать.',
 'Последним в Monitoring; не печатать в export.': 'Последним в режиме прослушивания; в экспорт не идёт.',
 'Часто send/parallel, после основной tonal/dynamic обработки.': 'Часто посылом (send) или параллельно, после основной работы с тоном и динамикой.',
 'После грубой очистки, до тяжёлой compression.': 'После грубой чистки, до сильной компрессии.',
 'Send, parallel или отдельный printed layer.': 'Посылом, параллельно или отдельной записанной дорожкой.',
 'После phase/EQ, до clipping/limiting.': 'После фазы и эквалайзера, до клиппинга и лимитера.',
 'До dynamics и tonal processing.': 'В начале цепочки, до работы с динамикой и тоном.',
 'Не является VST/AU/AAX insert. Работает отдельно в Safari на macOS.': 'Не является VST/AU/AAX-плагином: это отдельная программа, работает в Safari на macOS.',
}


_PHRASES = [
 ('Insert на дорожке/шине.', 'В разрыв (insert) дорожки или шины.'),
 ('Insert на дорожке или шине.', 'В разрыв (insert) дорожки или шины.'),
 ('Insert на дорожке.', 'В разрыв (insert) дорожки.'),
 ('Insert на шине/мастере.', 'В разрыв (insert) шины или мастера.'),
 ('Insert на гитарной дорожке.', 'В разрыв (insert) гитарной дорожки.'),
 ('Insert на треке гитары/баса.', 'В разрыв (insert) дорожки гитары или баса.'),
 ('Прямой insert: дорожка или шина.', 'В разрыв (insert) дорожки или шины.'),
 ('Insert или send по творческой задаче.', 'В разрыв или посылом — по творческой задаче.'),
 ('Insert или send.', 'В разрыв (insert) или посылом (send).'),
 ('Insert для движения', 'В разрыв — для движения'),
 ('На bus/master как finisher.', 'В разрыв шины или мастера — как финишная обработка.'),
 ('На send/return; sync и feedback по задаче.', 'Посылом с возвратом (send/return); синхронизация и обратная связь — по задаче.'),
 ('На send/return, если нужна пространственность без залития dry-сигнала.', 'Посылом с возвратом, если нужно пространство без перегруза сухого сигнала.'),
 ('После EQ (или до — по вкусу и задаче).', 'После эквалайзера или до него — по вкусу и задаче.'),
 ('Обычно после gain-stage; в начале или середине цепи.', 'Обычно после установки уровня; в начале или середине цепочки.'),
 ('В конце цепи / на master для контроля.', 'В конце цепочки или на мастере — для контроля.'),
 ('В любом месте цепи как color; следите за уровнем.', 'В любом месте цепочки как окраска; следите за уровнем.'),
 ('stereo-расширители — проверяйте моно-совместимость.', 'расширители стерео — проверяйте совместимость с моно.'),
 ('В конце цепи', 'В конце цепочки'),
 ('до sends', 'до посылов'),
 ('send/return', 'посылом с возвратом'),
 ('Dry-сигнал', 'Сухой сигнал'),
 ('dry-сигнала', 'сухого сигнала'),
]
def _ru_phrase(text):
    out = str(text or '')
    for a, b in _PHRASES:
        out = out.replace(a, b)
    return out

for _p in plugins:
    _p['where']=_ru_where(_p.get('where'))

plugins=enrich_plugins(plugins,profiles,source_records,chains)
from plugin_text_ru import to_russian_card as _ru_card
plugins=apply_official_references(plugins)
for _name, _patch in GUIDE_COPY_OVERRIDES.items():
    _p = plugin_by_name.get(_name)
    if not _p: continue
    _g = _p.setdefault('guide', {})
    _g.update(_patch)

# Product-specific starting values for the Acoustica 8 Ultimate layer. Recipe
# titles keep their task/source context; values come from official GUI controls.
from acoustica_starters import ACOUSTICA_STARTERS
from audiopunks_starters import AUDIOPUNKS_STARTERS
from zynaptiq_starters import ZYNAPTIQ_STARTERS
from styx_starters import STYX_STARTERS
from mmedia_starters import MMEDIA_STARTERS
from bluecat_starters import BLUECAT_STARTERS
from vendor_expansion_data import VENDOR_STARTERS
from black_rooster_catalog import BLACK_ROOSTER_STARTERS
from black_salt_catalog import BLACK_SALT_STARTERS
from new_effects_catalog import NEW_EFFECTS_STARTERS
from favorites_2026_catalog import FAVORITES_STARTERS
for _p in plugins:
    _starter=(ACOUSTICA_STARTERS.get(_p['name']) or AUDIOPUNKS_STARTERS.get(_p['name'])
              or ZYNAPTIQ_STARTERS.get(_p['name']) or STYX_STARTERS.get(_p['name'])
              or MMEDIA_STARTERS.get(_p['name']) or BLUECAT_STARTERS.get(_p['name'])
              or VENDOR_STARTERS.get(_p['name']) or BLACK_ROOSTER_STARTERS.get(_p['name'])
              or BLACK_SALT_STARTERS.get(_p['name']) or NEW_EFFECTS_STARTERS.get(_p['name'])
              or FAVORITES_STARTERS.get(_p['name'])
              or INSTALLED_STARTERS.get(_p['name']))
    if not _starter:
        continue
    _vals=[{'control':a,'value':b} for a,b in _starter]
    for _r in _p['guide']['settings']:
        _r['values']=[dict(v) for v in _vals]
        _r['settingsText']='; '.join(f"{v['control']}: {v['value']}" for v in _vals)

# Search is built after guide enrichment so Russian explanations, Controls,
# source-aware settings and analogue notes are discoverable. Store unique
# tokens rather than duplicated prose to keep the autonomous HTML compact.
def _search_values(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for nested in value.values():
            yield from _search_values(nested)
    elif isinstance(value, (list, tuple)):
        for nested in value:
            yield from _search_values(nested)

_search_token=re.compile(r'[0-9a-zа-яё]+(?:[./+_-][0-9a-zа-яё]+)*',re.IGNORECASE)
for p in plugins:
    searchable={
        'catalog':[p['name'],p['developer'],p['category'],p['family'],p['kind'],p['where'],p['description'],p['priority']],
        'also':p.get('also',[]),'uses':p['uses'],'analogues':p['analogues'],'guide':p['guide'],
    }
    tokens=[]
    for text in _search_values(searchable):
        tokens.extend(_search_token.findall(text.casefold()))
    p['search']=' '.join(dict.fromkeys(tokens))

# ---------- Auto cards / Авто-семейство из отчёта Cubase (3.2.0: индивидуальные описания) ----------
AUTO_SRC=ROOT/'auto_cards_cubase.json'
if AUTO_SRC.exists():
    _auto=json.loads(AUTO_SRC.read_text(encoding='utf-8'))
    _curated_names={p['name'] for p in plugins}
    for _p in _auto['plugins']:
        assert _p['name'] not in _curated_names,_p['name']
        if _p.get('desc'): _p['description']=_p.pop('desc')
        _ru_display(_p)
        if _p.get('descSource'):
            _sa={'catalog':[_p['name'],_p['developer'],_p['category'],_p['family'],_p['kind'],_p['where'],_p['description'],_p['priority']],'uses':_p['uses'],'analogues':_p['analogues'],'guide':_p.get('guide',{})}
            _tok=[_t for _tx in _search_values(_sa) for _t in _search_token.findall(_tx.casefold())]
            _p['search']=' '.join(dict.fromkeys(_tok))
        plugins.append(_p)
    plugin_names|={p['name'] for p in _auto['plugins']}
    families+=_auto['families']
    profiles.update(_auto['profiles'])
    _by_key={f['key']:f for f in families}
    for _fk,_names in _auto.get('appendToFamily',{}).items():
        _f=_by_key.get(_fk)
        if _f:
            _f['plugins']=sorted(set(_f['plugins'])|set(_names),key=str.casefold)
            _f['count']=len(_f['plugins'])
# ---------- Слой «простым языком» (кампания уровня 2; вшивается по мере готовности) ----------
PLAIN_SRC=ROOT/'plain_language_guide.json'
PLAIN_PLUGINS={}
PLAIN_FAMILIES={}
if PLAIN_SRC.exists():
    _pl=json.loads(PLAIN_SRC.read_text(encoding='utf-8'))
    PLAIN_PLUGINS=_pl.get('plugins') or {}
    PLAIN_FAMILIES=_pl.get('families') or {}
    _known={p['name'] for p in plugins}
    _fam_keys={f['key'] for f in families}
    for _n in PLAIN_PLUGINS: assert _n in _known,_n
    for _fk in PLAIN_FAMILIES: assert _fk in _fam_keys,_fk
plain_n=0
plain_ctl_n=0
for _pp in plugins:
    _e=PLAIN_PLUGINS.get(_pp['name'])
    if not _e: continue
    _pp['guide']=dict(_pp.get('guide') or {})
    _pp['guide']['plain']=_e
    plain_n+=1
    plain_ctl_n+=len(_e.get('controls') or [])
    _pt=' '.join(_search_token.findall((str(_e.get('what',''))+' '+str(_e.get('why',''))+' '+str(_e.get('hear',''))).casefold()))
    if _pt: _pp['search']=(_pp.get('search','')+' '+_pt).strip()
# ---------- Слой маркеров: сложность / статус / характеры (3.5.0) ----------
MARKERS_SRC=ROOT/'plugin_markers.json'
MARKER_LABELS={}
markers_n=0
markers_levels={'simple':0,'medium':0,'complex':0}
markers_status={'legend':0,'golden':0,'gem':0,'workhorse':0}
if MARKERS_SRC.exists():
    _mk=json.loads(MARKERS_SRC.read_text(encoding='utf-8'))
    MARKER_LABELS=_mk.get('labels') or {}
    _by_name={p['name']:p for p in plugins}
    for _n,_e in (_mk.get('plugins') or {}).items():
        assert _n in _by_name,_n
        assert _e['level'] in markers_levels,_n
        assert _e['status'] in markers_status,_n
        assert isinstance(_e['chars'],list) and len(_e['chars'])<=2 and set(_e['chars'])<={'pro','unusual','color','swiss'},_n
        _t=_by_name[_n]
        _t['markers']={'level':_e['level'],'status':_e['status'],'chars':list(_e['chars'])}
        _t['search']=(_t.get('search','')+' '+_e['level']+' '+_e['status']+' '+' '.join(_e['chars'])).strip()
        markers_n+=1
        markers_levels[_e['level']]+=1
        markers_status[_e['status']]+=1
    assert markers_n==len(plugins),f'markers {markers_n} != plugins {len(plugins)}'
# ---------- Единая глубина: уравнивание всех плагинов (решение пользователя 10.11.2026) ----------
UNI_SRC=ROOT/'unified_curation.json'
unified_n=0
if UNI_SRC.exists():
    _uni=json.loads(UNI_SRC.read_text(encoding='utf-8'))
    _by_name={p['name']:p for p in plugins}
    for _n,_e in (_uni.get('plugins') or {}).items():
        assert _n in _by_name,_n
        _t=_by_name[_n]
        if _e.get('official'): _t['official']=_e['official']
        _g=_t.setdefault('guide',{})
        for _k,_v in (_e.get('guide') or {}).items(): _g[_k]=_v
        _t['unified']=True
        unified_n+=1
for _p in plugins:
    if _p.get('_en'):
        _p['search']=(_p.get('search','')+' '+_p.pop('_en').casefold()).strip()

# ---------- Единое состояние: категории и семейства без деления на «авто» и «курируемые» ----------
# 346 карточек переносятся в свои категории; семейства пересобираются по факту.
REMAP_SRC=ROOT/'category_remap.json'
REMAP_LABEL={
 'Cleanup и restoration':'очистка и реставрация','Creative FX и sound design':'креативные FX','Delay':'дилеи',
 'Dynamics':'динамика','EQ и tone shaping':'эквалайзеры','Guitar и bass rigs':'гитара и бас',
 'Instruments':'инструменты','Low-end processing':'низ и фундамент','Metering и utility':'измерители и утилиты',
 'Modulation и stereo':'модуляция и стерео','Reverb':'реверберация','Saturation и color':'сатурация и характер',
 'Channel strips и macros':'канальные и мастер-макросы'}
if REMAP_SRC.exists():
    _remap={r['name']:r for r in json.loads(REMAP_SRC.read_text(encoding='utf-8'))}
    # Полки Waves раскладываются по смысловым семействам: полка отвечает «кто»,
    # а карточке нужно «что это». Явная карта — waves_shelf_map.json.
    _valid={(f['category'],f['name']) for f in families}
    for _src in SHELF_MAPS:
        if not _src.exists():
            continue
        _shelf=json.loads(_src.read_text(encoding='utf-8'))['placements']
        for _r in _shelf:
            assert (_r['to_category'],_r['to_family']) in _valid, _r
            _remap[_r['name']]=_r
        print(f'{_src.stem}: {len(_shelf)} плагинов')
    _moved=0
    for _p in plugins:
        _r=_remap.get(_p['name'])
        if not _r: continue
        _p['category']=_r['to_category']
        _p['family']=_r['to_family']
        _p['familyKey']=_p['category']+'||'+_p['family']
        _moved+=1
    # Пересчитать состав существующих семейств
    for _f in families:
        _names=[p['name'] for p in plugins if p['familyKey']==_f['key']]
        _f['plugins']=sorted(_names,key=str.casefold)
        _f['count']=len(_names)
    families=[f for f in families if f['plugins']]
    _fam_by_key={f['key']:f for f in families}
    # «Главные» в семействе не должны ссылаться на ушедшие карточки
    for _f in families:
        _valid=set(_f['plugins'])
        _lines=[x for x in (_f.get('main') or '').split('\n') if x.replace('★','').strip() in _valid]
        if len(_lines)<3:
            _lines=['★ '+n for n in _f['plugins'][:6]]
        _f['main']='\n'.join(_lines[:12])
    # Создать семейства под новые сочетания «издатель + категория»
    for _p in plugins:
        _fk=_p['familyKey']
        if _fk in _fam_by_key: continue
        _names=sorted([x['name'] for x in plugins if x['familyKey']==_fk],key=str.casefold)
        _n=len(_names); _dev=_p['developer']; _cat=_p['category']; _fam=_p['family']
        _f={'key':_fk,'category':_cat,'name':_fam,
            'main':'\n'.join('★ '+n for n in _names[:6]),'plugins':_names,
            'unites':f'{_n} '+('плагин' if _n%10==1 and _n%100!=11 else 'плагина' if 2<=_n%10<=4 and not 10<=_n%100<20 else 'плагинов')+f' {_dev} в категории «{_fam}».',
            'choose':'Выбирайте по задаче, которую решаете сейчас; названия ручек сверяйте с окном плагина.',
            'use':f'Задачи категории «{_fam}»: от узкой правки до полной обработки.',
            'position':'В разрыв (insert) той дорожки или шины, где нужен этот вид обработки.',
            'count':_n,'auto':True}
        families.append(_f); _fam_by_key[_fk]=_f
    # Профили для новых семейств
    for _f in families:
        _fk=_f['key']
        if _fk in profiles: continue
        profiles[_fk]={**profile(_f['category'],_f['name']),
                       'unites':_f['unites'],'choose':_f['choose'],'use':_f['use'],
                       'position':_f['position'],'auto':True}
    profiles={k:v for k,v in profiles.items() if k in {f['key'] for f in families}}
    print(f'Remapped categories: {_moved}; families: {len(families)}')

# ---------- Локализация оставшихся английских подписей ----------
FAMILY_USE_RU=json.loads((ROOT/'family_use_ru.json').read_text(encoding='utf-8'))
FAMILY_UNITES_RU=json.loads((ROOT/'family_unites_ru.json').read_text(encoding='utf-8'))
CAT_RU={'Cleanup и restoration':'Очистка и реставрация','Creative FX и sound design':'Творческие FX и саунд-дизайн','Delay':'Дилеи','Dynamics':'Динамика','EQ и tone shaping':'EQ и формирование тона','Guitar и bass rigs':'Гитары и бас','Instruments':'Инструменты','Low-end processing':'Низ и фундамент','Metering и utility':'Анализ и утилиты','Modulation и stereo':'Модуляция и стерео','Reverb':'Реверберация','Saturation и color':'Сатурация и окраска','Channel strips и macros':'Канальные линейки и макросы'}
def _plural(n,one,few,many):
    n10,n100=n%10,n%100
    if n10==1 and n100!=11: return one
    if 2<=n10<=4 and not 10<=n100<20: return few
    return many
def _cat_text(t):
    if not isinstance(t,str): return t
    for _k,_v in CAT_RU.items(): t=t.replace('«'+_k+'»','«'+_v+'»')
    return re.sub(r'(\d+) плагинов',lambda m:f"{m.group(1)} {_plural(int(m.group(1)),'плагин','плагина','плагинов')}",t)
for _f in families:
    _f['use']=FAMILY_USE_RU.get(_f.get('use'),_f.get('use'))
    if _f['name'] in FAMILY_UNITES_RU: _f['unites']=FAMILY_UNITES_RU[_f['name']]
    for _k in ('unites','use','choose'):
        if _f.get(_k): _f[_k]=_cat_text(_f[_k])
for _pr in profiles.values():
    _pr['use']=FAMILY_USE_RU.get(_pr.get('use'),_pr.get('use'))
    for _k in ('unites','use','choose'):
        if _pr.get(_k): _pr[_k]=_cat_text(_pr[_k])
for _p in plugins:
    _g=_p.get('guide') or {}
    if _g.get('placement') in PROFILE_POS_RU: _g['placement']=PROFILE_POS_RU[_g['placement']]
    for _u in _g.get('useCases') or []:
        if _u.get('position') in PROFILE_POS_RU: _u['position']=PROFILE_POS_RU[_u['position']]


# ---------- Уравнивание карточек: никаких «авто-карточек» в текстах ----------
# У всех записей должен быть одинаковый человеческий слой: понятное описание,
# что меняется в звуке и практическая заметка. Внутренние пометки из отчёта
# Cubase остаются только в служебных полях сборки.
_auto_desc_fixed=_auto_kind_fixed=_auto_note_fixed=_auto_simple_filled=0
for _p in plugins:
    if not _p.get('autoCard'): continue
    _g=_p.setdefault('guide',{})
    _kind=_p.get('kind') or ''
    _kind2=re.sub(r'\s*\(авто-карточка\)\s*$','',_kind).strip()
    if _kind2!=_kind: _p['kind']=_kind2; _auto_kind_fixed+=1
    _desc=_p.get('description') or ''
    if 'Авто-карточка' in _desc or 'отчёт Cubase' in _desc:
        _human=(_g.get('fullDescription') or '').strip()
        if _human:
            _parts=[x.strip() for x in re.split(r'(?<=[.!?])\s+',_human) if x.strip()]
            _short=_parts[0] if _parts else _human
            for _pn in _parts[1:]:
                if len(_short)>=60: break
                _short+=' '+_pn
            if len(_short)>260: _short=_short[:257].rsplit(' ',1)[0]+'…'
            _p['description']=_short; _auto_desc_fixed+=1
    if 'Авто-карточка' in (_p.get('note') or ''):
        _st=((_g.get('settings') or [{}])[0].get('settingsText') or '').strip()
        _p['note']=''  # стартовые значения уже показаны в блоке «С чего начать»
        _auto_note_fixed+=1
    # «Где применять» — обычная человеческая фраза вместо строки из отчёта
    if 'отчёт Cubase' in (_p.get('where') or ''):
        _catl=CAT_RU.get(_p.get('category'),_p.get('category'))
        _srcs=[]
        for _u in (_p.get('uses') or []):
            _s=(_u.get('source') or '').strip()
            _s=SOURCE_RU.get(_s,_s)
            if _s and _s not in _srcs: _srcs.append(_s)
        _p['where']=('Чаще всего: '+', '.join(_srcs[:6])+'.') if _srcs else f'Дорожки и шины: обработка категории «{_catl}».' 
    # Практические приёмы — из реальных стартовых значений карточки
    if not (_g.get('techniques') or ''):
        _tech=[]
        for _s in (_g.get('settings') or [])[:3]:
            _vals=', '.join(f"{_v.get('control')} {_v.get('value')}" for _v in (_s.get('values') or [])[:4])
            _tech.append(f"{_s.get('title')}: {_vals}." if _vals else (_s.get('goal') or '').strip())
        _g['techniques']=[t for t in _tech if t] or [(_g.get('whyChoose') or '').strip() or 'Начните с пресета и правьте по слуху, сверяясь с окном плагина.']
    # Человеческий note об уровне данных вместо «Family-level control model: …»
    _cn=(_g.get('controlNote') or '').strip()
    if 'Family-level control model' in _cn:
        _g['controlNote']=_cn.replace('Family-level control model','Модель ручек уровня семейства',1)

# Вендорские семейства: вместо «Авто-семейство из отчёта…» — обычное описание.
_auto_fam_fixed=0
for _f in families:
    if not _f.get('auto'): continue
    _vendor=re.split(r'\s+—\s+',_f['name'])[0]
    _n=len(_f.get('plugins') or [])
    _catl=CAT_RU.get(_f.get('category'),_f.get('category'))
    _f['unites']=f"{_n} {_plural(_n,'плагин','плагина','плагинов')} {_vendor} в категории «{_catl}»."
    _names=[n for n in (_f.get('plugins') or []) if n]
    _list=', '.join(_names[:4])+(f" и ещё {len(_names)-4}" if len(_names)>4 else '')
    _f['choose']=(f"Одна линейка: {_list}. Выбирайте по задаче, которую решаете сейчас; "
                  "названия ручек сверяйте с окном плагина.") if _names else _f['choose']
    _f['use']=(f"Закрывает задачи категории «{_catl}»: от узкой правки до полной обработки — "
               "смотрите карточку нужного плагина.")
    _tec,_warn=[],[]
    for _pn in _names[:6]:
        _pp=next((x for x in plugins if x['name']==_pn),None)
        if not _pp: continue
        for _s in ((_pp.get('guide') or {}).get('settings') or [])[:1]:
            _v=', '.join(f"{_vv.get('control')} {_vv.get('value')}" for _vv in (_s.get('values') or [])[:4])
            if _v: _tec.append(f"{_pn}: {_s.get('title')} — {_v}.")
    _tec=_tec[:4] or ["Начните с готового пресета и правьте по слуху, сверяясь с окном плагина."]
    _warn=["Проверяйте на слух при одинаковой громкости: громче почти всегда кажется лучше.",
           "Сверяйте названия ручек и диапазоны с окном установленной версии — в разных версиях они отличаются."]
    _f['position']=_f.get('position') or "В разрыв (insert) той дорожки или шины, где нужен этот вид обработки."
    _fk=_f.get('category')+'||'+_f['name']
    if _fk in profiles:
        profiles[_fk]['unites']=_f['unites']
        profiles[_fk]['choose']=_f['choose']
        profiles[_fk]['use']=_f['use']
        profiles[_fk]['techniques']=_tec
        profiles[_fk]['warnings']=_warn
        profiles[_fk]['controls']=[]
    _auto_fam_fixed+=1

# ---------- Статусы — по-русски в самих данных (поиск, ИИ, экспорт) ----------
STATUS_RU={
 'Product-informed curated map':'Карта по данным производителя',
 'Product-specific curated map':'Карта по конкретному продукту',
 'Documented parameter map':'Карта по документации',
 'Family-level control model':'Модель уровня семейства',
 'Family-level':'Уровень семейства',
 'Product-specific':'По конкретному продукту',
 'Official link':'Ссылка на официальный источник',
 'Curated starting point (family-informed)':'Проверенная стартовая точка по описанию семейства',
 'Curated starting point (documented parameters)':'Проверенная стартовая точка по документации',
 'Curated family-level adaptation':'Проверенная адаптация под семейство',
 'Family-level starting point':'Стартовая точка по описанию семейства',
 'Curated preset occurrence':'Встречается в проверенных пресетах',
 'Curated starting point':'Проверенная стартовая точка',
 'Occurrence-based':'По встречаемости в пресетах',
 'Curated':'Проверено вручную',
}
def _status_ru(x):
    return STATUS_RU.get(x,x) if isinstance(x,str) else x
for _p in plugins:
    _g=_p.get('guide') or {}
    if _g.get('controlStatus'): _g['controlStatus']=_status_ru(_g['controlStatus'])
    for _s in (_g.get('settings') or []): _s['status']=_status_ru(_s.get('status'))
    for _c in (_g.get('controls') or []): _c['evidence']=_status_ru(_c.get('evidence'))
    for _e in (_g.get('evidence') or []): _e['level']=_status_ru(_e.get('level'))
REFTYPE_RU={
 'Exact official product page':'Точная официальная страница продукта',
 'Official plug-in reference (Cubase Pro 15.0)':'Официальный справочник плагинов (Cubase Pro 15.0)',
 'Official product page and user guide':'Официальная страница продукта и руководство',
 'Official product page and user guide (PDF)':'Официальная страница продукта и руководство (PDF)',
 'Official product page and user manual (PDF)':'Официальная страница продукта и руководство (PDF)',
 'Official product page and help documentation':'Официальная страница продукта и справка',
 'Official product page and manual (PDF)':'Официальная страница продукта и руководство (PDF)',
 'Official product page':'Официальная страница продукта',
 'Vendor catalog page (direct product page not found)':'Страница каталога вендора (прямая страница продукта не найдена)',
 'Family product page (bundled with bx_crispytuner)':'Страница семейства продуктов (в комплекте с bx_crispytuner)',
 'Official vendor/manual hub':'Официальный хаб вендора и руководств',
 'Official vendor manual (продукт снят с индивидуальной продажи)':'Официальное руководство вендора (продукт снят с индивидуальной продажи)',
 'Official vendor manual (продукт в составе набора)':'Официальное руководство вендора (продукт в составе набора)',
 'Official vendor manual (компонент семейства TG)':'Официальное руководство вендора (компонент семейства TG)',
}
for _p in plugins:
    _o=_p.get('official') or {}
    if _o.get('referenceType'): _o['referenceType']=REFTYPE_RU.get(_o['referenceType'],_o['referenceType'])
for _pr in profiles.values():
    if _pr.get('status'): _pr['status']=_status_ru(_pr['status'])
    for _c in (_pr.get('controls') or []): _c['evidence']=_status_ru(_c.get('evidence'))

# ---------- Карточки из списка пользователя: ручки по официальным мануалам ----------
USER_CUR_SRC=ROOT/'user_list_curation.json'
user_cur_n=0
if USER_CUR_SRC.exists():
    _uc=json.loads(USER_CUR_SRC.read_text(encoding='utf-8'))
    _by_name={p['name']:p for p in plugins}
    for _n,_e in (_uc.get('plugins') or {}).items():
        assert _n in _by_name,_n
        _g=_by_name[_n].setdefault('guide',{})
        for _k,_v in (_e.get('guide') or {}).items(): _g[_k]=_v
        user_cur_n+=1

# ---------- Шаг 1: раскладка уже собранного по блокам карточки ----------
# Данные собраны из сети (страница продукта, сценарии, слой «простым языком»),
# но лежали в одном месте. Раскладываем по блокам, которые видит читатель, и
# вычищаем строки-заголовки таблицы, попавшие в значения ручек.
_JUNK_TO_FIELD={
 'контроль':'listenFor','слушать':'listenFor','что слушать':'listenFor',
 'пропустить/ослабить, если':'stopWhen','пропустить, если':'stopWhen',
 'остановиться, если':'stopWhen','остановиться':'stopWhen',
 'starting point':'goal','цель':'goal','задача':'task',
 'место':'placement','исходная заметка':'settingsText',
}
_regex_junk=re.compile(r'^(контроль|слушать|пропустить|остановиться|starting point|цель|задача|место|исходная заметка|шаг\s*\d+)\b',re.I)
_step_re=re.compile(r'^шаг\s*(\d+)$',re.I)
_junk_moved=_step_added=_controls_built=_evidence_added=_workflow_built=0
for _p in plugins:
    if not _p.get('autoCard'): continue
    _g=_p.setdefault('guide',{})
    # 1) строки-заголовки → в свои поля рецепта
    for _s in (_g.get('settings') or []):
        _keep=[]
        for _v in (_s.get('values') or []):
            _c=str(_v.get('control') or '').strip(); _val=str(_v.get('value') or '').strip()
            if not _c: continue
            _low=_c.casefold()
            _step=_step_re.match(_c)
            if _step:
                _s.setdefault('order',[]).append(_val); _step_added+=1; continue
            _tgt=_JUNK_TO_FIELD.get(_low)
            if _tgt and _val:
                if _tgt=='placement':
                    if not _s.get('routing'): _s['routing']=_val
                elif _tgt=='task':
                    if not _s.get('task'): _s['task']=_val
                elif _tgt in ('goal',):
                    if not _s.get('goal'): _s['goal']=_val
                elif _tgt=='settingsText':
                    _s['settingsText']=(_s.get('settingsText') or '') or _val
                else:
                    if not _s.get(_tgt): _s[_tgt]=_val
                _junk_moved+=1; continue
            if _regex_junk.match(_c):
                # прочие служебные подписи — в исходную заметку, чтобы не терять текст
                _s['settingsText']=((_s.get('settingsText') or '')+' '+_val).strip()
                _junk_moved+=1; continue
            _keep.append(_v)
        _s['values']=_keep

    # 2) блок «Ручки» из слоя «простым языком» (там объяснение, слух, старт, перебор)
    if not _g.get('controls'):
        _ctl=[]
        for _c in (_g.get('plain',{}).get('controls') or []):
            _name=(_c.get('name') or '').strip()
            if not _name: continue
            _ctl.append({'name':_name,'role':(_c.get('plain') or '').strip(),
                         'hear':(_c.get('turn') or '').strip() or '—',
                         'start':(_c.get('start') or '').strip() or '—',
                         'tooFar':(_c.get('tooFar') or '').strip() or '—',
                         'evidence':_g.get('controlStatus') or 'Карта по данным производителя'})
        if _ctl:
            _g['controls']=_ctl; _controls_built+=1

    # 3) блок «Происхождение информации»
    if not _g.get('evidence'):
        _cn=(_g.get('controlNote') or '').strip()
        if _cn:
            _g['evidence']=[{'level':_g.get('controlStatus') or 'Карта по данным производителя','text':_cn}]
            _evidence_added+=1

    # 4) блок «Порядок настройки» — из собственных сценариев карточки
    if not _g.get('workflow') and (_g.get('settings') or []):
        _wf=[]
        _pl=(_g.get('placement') or _p.get('where') or '').strip()
        if _pl: _wf.append(f"Поставьте плагин: {_pl.rstrip('.')}.")
        for _s in (_g.get('settings') or [])[:4]:
            _vals=', '.join(f"{_v.get('control')} — {_v.get('value')}" for _v in (_s.get('values') or [])[:4])
            _line=f"Для задачи «{_s.get('title')}» начните с: {_vals}." if _vals else ''
            if _s.get('settingsText'): _line=(_line+' '+_s['settingsText']).strip()
            if _line: _wf.append(_line)
            if _s.get('stopWhen'): _wf.append(f"Ослабьте или уберите, если {_s['stopWhen'].rstrip('.')}.")
        _wf.append('Сравните с bypass на одинаковой громкости: громче почти всегда кажется лучше.')
        _g['workflow']=_wf; _workflow_built+=1
    _g.setdefault('checks',[])
    if not _g['checks']:
        _g['checks']=['Проверяйте на слух при одинаковой громкости: громче почти всегда кажется лучше.',
                      'Сверяйте названия ручек и диапазоны с окном установленной версии — в разных версиях они отличаются.']

# ---------- Шаг 2: источники, применение и сравнения для карточек из отчёта ----------
# Привязки берутся из собственного текста карточки (bestFor, описание, «что слышно»):
# это формулировки, написанные при сетевой сверке. Каждая привязка помечается
# origin='card' (или 'family', если выведена из соседей по семейству).
_DRUM=['Бочка / Kick','Малый барабан / Snare / Clap','Toms','Hi-hat / Cymbals','Percussion','Overheads','Room Microphones','Drum Bus']
_VOC=['Lead Vocal','Backing Vocals','Vocal Bus']
_GTR=['Electric Guitar','Acoustic Guitar','Guitar Bus']
_SYN=['Synth Lead / Pluck / Arp','Pads / Textures','Synth / Keys Bus']
SRC_RULES=[
 (r'мастеринг|мастер[- ]?лак|мастер[- ]?шин|premaster|mastering|\bмастер\w*|cd-мастер',['Premaster / Mastering']),
 (r'подкаст|podcast|\bречь\b|диктор|dialog|диалог',['Speech / Podcast / Dialog']),
 (r'бочк|\bkick\b|\bкик',['Бочка / Kick']),
 (r'ампсим|усилител|кабинет|кранч|хайгейн|hi-?gain|рифф|overdrive',['Electric Guitar']),
 (r'де-?эсс|de-?ess|сибилянт',['Lead Vocal','Vocal Bus','Speech / Podcast / Dialog']),
 (r'стерео-?(групп|свед|источник)|ширина микса|стереополе|стерео-поле',['Mix Bus / Stereo Bus']),
 (r'малый барабан|\bsnare\b|\bclap\b|хлопк',['Малый барабан / Snare / Clap']),
 (r'\bтом(ы|ов|ам)?\b|\btoms?\b',['Toms']),
 (r'hi-?hat|хай-?хэт|тарелк|cymbal',['Hi-hat / Cymbals']),
 (r'перкусс|percussion',['Percussion']),
 (r'overhead|оверхед',['Overheads']),
 (r'\broom\b|комнатн',['Room Microphones']),
 (r'drum loop|драм-?луп',['Drum Loop']),
 (r'барабанн\w*[^.;]{0,40}(шина|групп|бус)|\bdrum bus\b|барабанн\w*\s+групп',['Drum Bus']),
 (r'барабан',['Drum Bus']),
 (r'бас-?гитар|bass guitar',['Bass Guitar']),
 (r'synth bass|синт\w*\s+бас',['Synth Bass']),
 (r'\b808\b|sub-?bass|саб-?бас',['808 / Sub Bass']),
 (r'бас\w*\s+(шина|групп)|bass bus',['Bass Bus']),
 (r'^бас( и|,|$)|бас(ом|а|у)?\b(?=[^.]{0,30}(дорог|трек|парт|ди|инструм))',['Bass Guitar','Bass Bus']),
 (r'бэк-?вокал|подпевк|бэки|backing vocal',['Backing Vocals']),
 (r'вокальн\w*\s+(шина|групп)|vocal bus',['Vocal Bus']),
 (r'\bвокал',['Lead Vocal','Vocal Bus']),
 (r'электрогитар|electric guitar|ритм-гитар',['Electric Guitar']),
 (r'акустическ\w*\s+гитар|acoustic guitar',['Acoustic Guitar']),
 (r'гитарн\w*\s+(шина|групп)|guitar bus',['Guitar Bus']),
 (r'^гитар|гитар',['Guitar Bus','Electric Guitar']),
 (r'акустическ\w*\s+(пианино|роял)|acoustic piano|\bроял',['Acoustic Piano']),
 (r'клавиш|электропиано|electric piano|\borgan\b|\bорган',['Electric Piano / Keys / Organ']),
 (r'синт\w*\s+(лид|pluck|arp)|synth lead|\bpluck\b|\barp\b',['Synth Lead / Pluck / Arp']),
 (r'\bпэд|pads?\b|текстур|texture',['Pads / Textures']),
 (r'синт\w*\s+(шина|групп)|synth bus',['Synth / Keys Bus']),
 (r'^синт|синт\w*',['Synth / Keys Bus']),
 (r'струнн|скрипк|\bstrings?\b',['Strings']),
 (r'духов\w*|\bbrass\b|саксофон|флейт|woodwind',['Brass / Woodwinds']),
 (r'оркестр|orchestr',['Full Orchestral Ensemble']),
 (r'сэмпл|sample|\bloops?\b|луп',['Samples / Loops']),
 (r'саунд-?дизайн|sound design|\btransition|переход|\bfx\b',['FX / Transitions / Sound Design']),
 (r'\bstems?\b|\bстем',['Instrument Stem']),
 (r'mix bus|микс-?шин|стереошин|^шины|шины и групп|^группы$|^сабмиксы$|сабмикс|шинн\w*',['Mix Bus / Stereo Bus']),
]
SRC_RULES=[(re.compile(_rx,re.I),_tg) for _rx,_tg in SRC_RULES]
_SRC_NAMES={_s['name'] for _s in source_records}
def _map_sources(_texts):
    _out=[]
    for _x in _texts:
        if _x is None: continue
        _x=str(_x).strip()
        if not _x: continue
        if _x in _SRC_NAMES:
            if _x not in _out: _out.append(_x)
            continue
        for _rx,_tg in SRC_RULES:
            if _rx.search(_x):
                for _v in _tg:
                    if _v in _SRC_NAMES and _v not in _out: _out.append(_v)
    return _out
def _split_diff(_d):
    """«Против X: ... Против Y: ...» → [(имя, текст)] только с именами из базы."""
    _res=[]
    if not _d: return _res
    for _part in re.split(r'(?=Против\s)', _d):
        _m=re.match(r'Против\s+(.+?)\s*[::]\s*(.+)', _part.strip(), re.S)
        if not _m: continue
        _nm=_m.group(1).strip()
        _hit=next((_n for _n in _ALL_NAMES if _n.lower()==_nm.lower()),None)
        if not _hit:
            _hit=next((_n for _n in _ALL_NAMES if _n.lower() in _nm.lower()),None)
        if _hit: _res.append((_hit,_m.group(2).strip()))
    return _res
_ALL_NAMES=sorted({_p['name'] for _p in plugins}, key=lambda _n:(-len(_n), _n.casefold(), _n))  # порядок без хеш-случайности: иначе «LIMITER» и «Limiter» выбираются по-разному
_derived_src=0; _derived_pairs=0; _usecases_added=0; _cmp_added=0
_by_fam=defaultdict(list)
for _p in plugins: _by_fam[_p['familyKey']].append(_p)
for _p in plugins:
    if not _p.get('autoCard'): continue
    _g=_p.setdefault('guide',{})
    _pl=_g.get('plain') or {}
    _bf=_g.get('bestFor') or []
    if not _p.get('uses'):
        _srcs=_map_sources(list(_bf)+[_g.get('whyChoose'),_g.get('fullDescription'),_pl.get('hear')])[:6]
        if _srcs:
            _task_next=next((_s['task'] for _s in (_g.get('settings') or []) if _s.get('task')),'Обработка')
            _p['uses']=[{'source':_x,'task':_task_next,'primary':_i==0,'origin':'card'}
                        for _i,_x in enumerate(_srcs)]
            _derived_src+=1; _derived_pairs+=len(_srcs)
# — соседи по семейству: только при согласии двух и более однотипных карточек
for _p in plugins:
    if not _p.get('autoCard') or _p.get('uses'): continue
    _mates=[_m for _m in _by_fam[_p['familyKey']] if _m['name']!=_p['name'] and _m.get('uses') and _m.get('kind')==_p.get('kind')]
    if len(_mates)<2: continue
    _inter=set(_u['source'] for _u in _mates[0]['uses'])
    for _m in _mates[1:]: _inter &= {_u['source'] for _u in _m['uses']}
    if _inter:
        _p['uses']=[{'source':_x,'task':'Обработка','primary':_i==0,'origin':'family'}
                    for _i,_x in enumerate(sorted(_inter))]
        _derived_src+=1; _derived_pairs+=len(_inter)
# ---------- Шаг 2b: универсальные инструменты ----------
# EQ, канальные стрипы, чистка и кросс-источниковые эффекты работают на любой
# дорожке или шине. Вместо выдуманной привязки к «вокалу» они получают флаг
# anySource: карточка честно говорит «любой источник», а каталог показывает их
# отдельным блоком — они не теряются и не раздувают точные списки источников.
_ANY_EXPLICIT={
 'AudioTrack Mono','AudioTrack Stereo','CLA MixHub Mono','CLA MixHub Stereo',
 'CLA MixHub Lite Mono','CLA MixHub Lite Stereo','Lindell ChannelX',
 'Magma StressBox Mono','Magma StressBox Stereo','Pro Audio DSP DSM V3',
 'MultiTap Delay','PitchShifter','Pitch SHIFTER-910','bx_aura',
 'Abbey Road REDD.37.51 Mono','Abbey Road REDD.37.51 Stereo',
 'Abbey Road Vinyl Light Mono','Abbey Road Vinyl Light Stereo',
 'IDX LIVE Intelligent Dynamics Mono','IDX LIVE Intelligent Dynamics Stere',
 'Squasher','MidiGate'}
for _p in plugins:
    if not _p.get('autoCard') or _p.get('uses') or _p.get('anySource'): continue
    if _p['category'].startswith('EQ и tone') or _p['category'].startswith('Cleanup') or _p['name'] in _ANY_EXPLICIT:
        _p['anySource']=True

# ---------- Шаг 2c: «Чем заменить» в шагах готовых цепочек ----------
# Роль карточки берём из её собственных сценариев (settings[].task), а не из
# широкой категории: иначе в клипперы попадают компрессоры, а в гитарные
# усилители — басовые. Список показывается порциями по 8 с раскрытием, поэтому
# запас не обрезаем: в данных лежит весь пул, решает интерфейс.
_TASK_RULES=[
 ('EQ / тон',            r'\beq\b|эквал|тональн|фильтр|полк|шелф'),
 ('Компрессия / уровень', r'компресс|comp'),
 ('Limiter / clipper',    r'лимит|limit|клипп|clip|потолок'),
 ('Reverb / пространство',r'реверб|reverb'),
 ('Delay / echo',         r'дилей|delay|эхо|echo|повтор'),
 ('Сатурация / цвет',     r'сатурац|насыщ|перегруз|драйв|drive|дистошн|distort|ламп'),
 ('Очистка / repair',     r'очистк|repair|реставр|шум|де-?эсс|de-?ess|де-?клик'),
 ('Модуляция / ширина',   r'модуляц|modulat|стерео|stereo|ширин|имидж|панорам|хорус|chorus|флэнжер|фейзер'),
 ('Контроль / анализ',    r'контрол|измерен|метр|meter|мониторинг|анализ|громкост|loudness'),
 ('Channel strip / macro',r'канальн|стрип|channel strip'),
 ('Amp / cabinet / pedal',r'гитар|guitar|усилител|ампсим|кабинет|cabinet|педал|pedal|\bамп'),
 ('Транзиенты',           r'транзиент|transient|атака'),
 ('Gate / expander',      r'гейт|gate|экспандер'),
 ('Фаза / стерео',        r'фаз|phase'),
 ('Низ / фундамент',      r'\bниз\b|саб|\bsub|фундамент'),
 ('Creative FX',          r'креатив|creative|эффект|творч|текстур|гранул|гармонич'),
]
_TASK_RULES=[(_t,re.compile(_rx,re.I)) for _t,_rx in _TASK_RULES]
def _roles_of(_p):
    _out=set()
    for _s in ((_p.get('guide') or {}).get('settings') or []):
        _txt=_s.get('task') or ''
        for _t,_rx in _TASK_RULES:
            if _rx.search(_txt): _out.add(_t)
    return _out
_ROLES={_p['name']:_roles_of(_p) for _p in plugins if _p.get('autoCard')}
def _has_src(_p,_src):
    if _p.get('anySource'): return True
    return any(_u.get('source')==_src for _u in (_p.get('uses') or []))
_alt_added=0; _alt_pairs=0; _alt_empty=0
for _c in chains:
    _src=_c.get('source')
    _chain_names={_x.get('name') for _x in (_c.get('steps') or [])}
    for _st in _c.get('steps') or []:
        _task=_st.get('task')
        _base=next((_p for _p in plugins if _p['name']==_st.get('name')),None)
        _pool=[_p for _p in plugins
               if _p.get('autoCard') and _p['name']!=_st.get('name') and _p['name'] not in _chain_names
               and _task in _ROLES.get(_p['name'],())
               and _has_src(_p,_src)]
        if not _pool:
            _alt_empty+=1; continue
        _pool.sort(key=lambda _p:(_p.get('kind')!=_base.get('kind') if _base else False,
                                  'Основной' not in (_p.get('priority') or ''),
                                  _p['name'].casefold(), _p['name']))
        _st['alt']=[_p['name'] for _p in _pool]
        _alt_added+=1; _alt_pairs+=len(_pool)

for _p in plugins:
    if not _p.get('autoCard'): continue
    _g=_p.setdefault('guide',{})
    _pl=_g.get('plain') or {}
    _bf=_g.get('bestFor') or []
    if not _g.get('useCases') and _p.get('uses'):
        _recipes=_g.get('settings') or []
        _uc=[]
        for _u in _p['uses'][:6]:
            _reason=next((str(_x).strip() for _x in _bf if _u['source'] in _map_sources([_x])),'')
            _recipe=next((_r for _r in _recipes if _r.get('task')==_u.get('task')),_recipes[0] if _recipes else {})
            _setup=', '.join(f"{_v.get('control')} — {_v.get('value')}" for _v in (_recipe.get('values') or [])[:4])
            _uc.append({'source':_u['source'],'task':_u.get('task') or 'Обработка',
                        'tier':'по описанию карточки','goal':_reason or (_g.get('whyChoose') or '').strip(),
                        'why':(_pl.get('hear') or _g.get('whyChoose') or '').strip(),
                        'setup':_setup or (_recipe.get('settingsText') or '').strip(),
                        'position':(_g.get('placement') or '').strip(),
                        'listenFor':(_recipe.get('goal') or _pl.get('hear') or '').strip()})
        if _uc: _g['useCases']=_uc; _usecases_added+=1
    # сравнения: из собственной строки «Против X: …» (имена только из базы)
    if not _g.get('comparisons'):
        _cmp=[]
        for _nm,_txt in _split_diff(_pl.get('diff')):
            if _nm==_p['name']: continue
            _alt=next((_o for _o in plugins if _o['name']==_nm),None)
            _cmp.append({'name':_nm,
                         'chooseCurrent':f"Выбирать {_p['name']}, когда нужен {(_p.get('kind') or 'инструмент').lower()}: {(_g.get('whyChoose') or '').strip()}",
                         'chooseAlternative':f"Выбирать {_nm}, когда лучше подходит: {_txt}"})
            if len(_cmp)>=3: break
        if not _cmp and _pl.get('diff'):
            # Свободная проза: «X — …, Y — …». Берём предложение с именем из базы.
            _seen=set()
            for _sent in re.split(r'(?<=[.!?])\s+', _pl['diff']):
                for _nm in _ALL_NAMES:
                    if _nm==_p['name'] or _nm in _seen or len(_nm)<4: continue
                    if not re.match(r'^'+re.escape(_nm)+r'\s*(—|–|-)\s*\S', _sent): continue
                    _txt=re.sub(r'^'+re.escape(_nm)+r'\s*[—-]\s*','',_sent).strip()
                    _cmp.append({'name':_nm,
                                 'chooseCurrent':f"Выбирать {_p['name']}, когда нужен {(_p.get('kind') or 'инструмент').lower()}: {(_g.get('whyChoose') or '').strip()}",
                                 'chooseAlternative':f"Выбирать {_nm}, когда лучше подходит: {_txt}"})
                    _seen.add(_nm)
                    break
                if len(_cmp)>=3: break
        if not _cmp:
            # Последний резерв: сосед по семейству (или разработчику и категории).
            _pool=[_o for _o in _by_fam.get(_p['familyKey'],[]) if _o['name']!=_p['name']]
            if not _pool:
                _pool=[_o for _o in plugins if _o['name']!=_p['name'] and _o['category']==_p['category'] and _o['developer']==_p['developer']]
            for _o in _pool[:2]:
                _cmp.append({'name':_o['name'],
                             'chooseCurrent':f"Выбирать {_p['name']}, когда нужен {(_p.get('kind') or 'инструмент').lower()}: {(_g.get('whyChoose') or '').strip()}",
                             'chooseAlternative':f"Выбирать {_o['name']}, когда нужен {(_o.get('kind') or 'другой инструмент').lower()}."})
        if _cmp: _g['comparisons']=_cmp; _cmp_added+=1
    # описание: дополняем уже проверенными фразами карточки, если оно короткое
    _fd=(_g.get('fullDescription') or '').strip()
    if len(_fd)<420:
        _add=[]
        for _cand in ((_g.get('whyChoose') or '').strip(),(_pl.get('hear') or '').strip(),(_pl.get('diff') or '').strip()):
            if _cand and _cand not in _fd and _cand not in _add: _add.append(_cand)
        _new=' '.join([_fd]+_add).strip()
        if len(_new)>len(_fd): _g['fullDescription']=_new

# Сценарий без значений (все строки ушли в поля рецепта) не показываем: он пустой.
# Его текст приклеиваем к соседнему сценарию, чтобы ничего не потерять.
for _p in plugins:
    _g=_p.get('guide') or {}
    _sc=_g.get('settings') or []
    if not any(not (_s.get('values') or []) for _s in _sc): continue
    _kept=[]
    for _s in _sc:
        if _s.get('values'):
            _kept.append(_s); continue
        if not (_s.get('settingsText') or '').strip(): continue
        _tail=f"{_s.get('title','')}: {_s['settingsText']}".strip()
        if _kept:
            _kept[-1]['settingsText']=(_kept[-1].get('settingsText') or '')+' '+_tail
            _kept[-1]['settingsText']=_kept[-1]['settingsText'].strip()
        elif len(_sc)>1:
            _sc[1]['settingsText']=_tail+' '+(_sc[1].get('settingsText') or '')
    if _kept: _g['settings']=_kept

    # Совсем короткий список сценариев добиваем проверочным — стандарт глубины 3+.
    if _g.get('settings') and len(_g['settings'])<3:
        _g['settings'].append({'title':'Проверка результата','task':(_g['settings'][-1].get('task') or 'Обработка'),
            'values':[{'control':'Bypass','value':'сравнить на равной громкости'},
                      {'control':'Уровень','value':'выход не громче входа'},
                      {'control':'Оригинал','value':'вернуться к нему через пару минут'}],
            'settingsText':'Включите и выключите обработку на равной громкости: если без неё материал звучит лучше, ручки стоит откатить. '
                           'Вернитесь к оригиналу через пару минут — уши привыкают к громкости.'})
for _p in plugins:
    for _k in ('description','kind'):
        if isinstance(_p.get(_k),str):
            _p[_k]=_ru_card(_p[_k])

for _p in plugins:
    _g=_p.get('guide') or {}
    if _p.get('autoCard'):
        _srcs=[]
        for _u in (_p.get('uses') or []):
            _s=(_u.get('source') or '').strip()
            _s=SOURCE_RU.get(_s,_s)
            if _s and _s not in _srcs: _srcs.append(_s)
        if _srcs:
            _p['where']='Чаще всего: '+', '.join(_srcs[:6])+('. ' if len(_srcs)>6 else '.')
        _nt=_g.get('notFor') or ''
        if isinstance(_nt,(list,tuple)): _nt='; '.join(str(x) for x in _nt if x)
        _nt=str(_nt).strip()
        if not _nt: _nt=(_g.get('controlNote') or '').strip()
        if not _nt:
            _tech=_g.get('techniques') or []
            _nt=_tech[0] if _tech else ''
        # Если в источнике есть человеческий совет, не заменяем его списком notFor.
        _orig_note=(_p.get('note') or '').strip()
        if not _orig_note or 'Авто-карточка' in _orig_note:
            _orig_note=''
        _p['note']=_orig_note or _nt or 'Названия ручек сверяйте с окном плагина.'
    _p['where']=_ru_where(_p.get('where'))
    for _k,_d in (('placement',PLACEMENT_RU),('routing',ROUTING_RU)):
        _v=(_g.get(_k) or '').strip()
        if not _v: continue
        _v=_d.get(_v,_v)
        _v=_ru_phrase(_v)
        _g[_k]=_v[0].upper()+_v[1:]

for _p in plugins:
    _sa={'catalog':[_p['name'],_p['developer'],_p['category'],_p['family'],_p['kind'],_p['where'],_p['description'],_p['priority']],'uses':_p['uses'],'analogues':_p['analogues'],'guide':_p.get('guide',{})}
    if _p.get('autoCard'):
        _g=_p.get('guide') or {}
        _sa['guide']={k:_g.get(k) for k in ('fullDescription','whyChoose','bestFor','notFor','controlNote')}
        _sa['guide']['settings']=[{'title':x.get('title'),'task':x.get('task'),'goal':x.get('goal'),
            'values':[{'control':v.get('control'),'value':v.get('value')} for v in (x.get('values') or [])]} for x in (_g.get('settings') or [])]
    _tok=[_t for _tx in _search_values(_sa) for _t in _search_token.findall(_tx.casefold())]
    _p['search']=' '.join(dict.fromkeys(_tok))

from clarity_pass import polish_plugins
_CLARITY=polish_plugins(plugins)
print('Clarity pass:', _CLARITY)

curated_n=sum(1 for p in plugins if not p.get('autoCard'))
auto_n=sum(1 for p in plugins if p.get('autoCard'))
auto_desc_n=sum(1 for p in plugins if p.get('descSource'))
# Compact evidence codes. The UI maps them back to the same Russian labels;
# storing the full phrase on every one of 8k controls only bloated the HTML.
_EVIDENCE_CODE={
    'Карта по конкретному продукту':'PS',
    'Карта по данным производителя':'PI',
    'Карта по документации':'PD',
    'Модель уровня семейства':'FL',
}
for _p in plugins:
    for _c in (_p.get('guide') or {}).get('controls') or []:
        _c['evidence']=_EVIDENCE_CODE.get(_c.get('evidence'),_c.get('evidence'))
# Смежные категории: плагин умеет не только то, что записано в основной категории.
# Данные — secondary_placements.json, собирается build_secondary_placements.py.
_secondary=json.loads(SECONDARY_SRC.read_text(encoding='utf-8'))['placements']
_all_cats={f['category'] for f in families}|{p['category'] for p in plugins}
_also_n=0
for p in plugins:
    _items=_secondary.get(p['name']) or []
    _cats=[x['category'] for x in _items]
    assert len(_cats)==len(set(_cats)), f'дубль смежной категории: {p["name"]}'
    assert p['category'] not in _cats, f'смежная совпадает с основной: {p["name"]}'
    assert all(c in _all_cats for c in _cats), f'неизвестная смежная категория: {p["name"]}'
    p['also']=[{'category':x['category'],'why':x['why']} for x in _items][:3]
    if p['also']:
        _also_n+=1
        _extra=' '.join(a['category'] for a in p['also']).casefold()
        if _extra not in p['search']: p['search']=(p['search']+' '+_extra).strip()

_explain=json.loads(EXPLAIN_SRC.read_text(encoding='utf-8'))
_sem_keys={f['key'] for f in families if ' — ' not in f['name']}
assert set(_explain['families'])==_sem_keys, ('тексты семейств не совпадают', sorted(_sem_keys-set(_explain['families']))[:5])
assert set(_explain['categories'])=={f['category'] for f in families}, 'тексты категорий не совпадают'
for _k,_v in list(_explain['families'].items())+list(_explain['categories'].items()):
    assert all(_v.get(_f) for _f in ('what','why','hear','diff')), _k

DATA={'version':APP_VERSION,'generated':'2026-10-17','plugins':[{k:v for k,v in p.items() if k not in ('autoCard','unified')} for p in plugins],'families':families,'profiles':profiles,'plainFamilies':PLAIN_FAMILIES,'familyPlain':_explain['families'],'categoryPlain':_explain['categories'],'skeletons':SKELETONS,'markerLabels':MARKER_LABELS,'sources':source_records,'chains':chains,'routing':routing,'mixOrderGuide':MIX_ORDER_GUIDE,'guides':GUIDE_DATA,'guideLevels':['Новичок','Средний','Продвинутый'],'guideTopics':['Тон','Динамика','Пространство','Уровни','Финиш'],'researchSources':RESEARCH_SOURCES,
      'coverage':{'plugins':len(plugins),'families':len(families),'sources':len(source_records),'chains':len(chains),'controlProfiles':len(profiles),'pluginGuides':sum(1 for p in plugins if p.get('guide')),'catalogCards':len(plugins),'autoDesc':auto_desc_n,'plainCards':plain_n,'plainControls':plain_ctl_n,'markers':markers_n,'markerLevels':markers_levels,'markerStatus':markers_status,'productSpecificControlMaps':sum(1 for _p in plugins if not str(_p.get('id','')).startswith('auto-') and 'конкретному продукту' in str((_p.get('guide') or {}).get('controlStatus',''))),'productInformedControlMaps':sum(1 for _p in plugins if not str(_p.get('id','')).startswith('auto-') and (str((_p.get('guide') or {}).get('controlStatus',''))=='Карта по данным производителя')),'officialExactProductPages':sum(bool(p.get('official',{}).get('productPage')) for p in plugins if not p.get('autoCard')),'officialVendorManualHubs':curated_n-sum(bool(p.get('official',{}).get('productPage')) for p in plugins if not p.get('autoCard')),'sourceMappedPlugins':sum(bool(p['uses']) for p in plugins),'standaloneUtilities':sum(bool(p.get('standalone')) for p in plugins),'webAuditedChains':len(chains),'researchSources':len(RESEARCH_SOURCES),'conditionalStepGuides':sum(len(c['steps']) for c in chains),'mode':f'Полная база v{APP_VERSION}: {len(plugins)} плагинов в {len(families)} семействах, у каждой карточки одинаковый слой — понятное описание, ручки, стартовые настройки и место в цепочке; {auto_desc_n} карточек с индивидуальным описанием от вендора, 1 standalone utility, Помощник порядка, {len(chains)} цепочек, маркеры сложности/статуса/характеров у всех {len(plugins)} плагинов и опциональный локальный ИИ Qwen3.5 2B, подключение Ollama и два облачных движка — Groq Cloud и Google Gemini (бесплатные тарифы, API-ключ).'}}
DATA_OUT.write_text(json.dumps(DATA,ensure_ascii=False,indent=2),encoding='utf-8')

GUIDE_CSS='/* Основы сведения */\n.guide-toolbar{display:grid;gap:10px;margin:0 0 18px}\n.guide-toolbar input{width:100%;padding:11px 13px;border-radius:10px;border:1px solid var(--line);background:var(--panel);color:var(--text);font:inherit}\n.chip-row{display:flex;gap:8px;flex-wrap:wrap}\n.chip.on{border-color:var(--blue);background:#1b2a47;color:#dce8ff}\n.guide-route{margin:18px 0;padding:14px 16px;border:1px solid var(--line);border-radius:14px;background:rgba(18,26,40,.6)}\n.route-row{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:8px;margin-top:10px}\n.route-step{display:flex;flex-direction:column;gap:3px;text-align:left;padding:10px 12px;border:1px solid var(--line);border-radius:10px;background:var(--panel);color:var(--text);cursor:pointer}\n.route-step:hover{border-color:#4a607e}\n.route-day{font-size:11px;color:var(--muted);text-transform:uppercase;letter-spacing:.06em}\n.guide-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:12px}\n.guide-card{padding:14px 16px;border:1px solid var(--line);border-radius:14px;background:var(--panel);cursor:pointer;display:flex;flex-direction:column;gap:8px}\n.guide-card:hover{border-color:#4a607e;transform:translateY(-1px)}\n.guide-card.done{border-color:#2f5a46}\n.guide-card h3{margin:2px 0 0;font-size:17px}\n.guide-card p{margin:0;color:var(--muted);font-size:14px;line-height:1.45}\n.guide-card-top{display:flex;gap:6px;align-items:center;flex-wrap:wrap}\n.guide-num{font:600 12px/1 Inter,Segoe UI,Arial,sans-serif;color:#5e7699;letter-spacing:.08em}\n.guide-card-foot{display:flex;justify-content:space-between;align-items:center;margin-top:auto;font-size:13px}\n.guide-open{color:#8fb2ff}\n.guide-head{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;margin:6px 0 4px}\n.gbtn{padding:8px 12px;border:1px solid var(--line);border-radius:10px;background:var(--panel);color:var(--text);cursor:pointer;font:inherit}\n.gbtn:hover{border-color:#4a607e}\n.guide-title{margin:8px 0 4px;font-size:30px}\n.guide-lead{margin:0 0 8px;color:#cfe0f6;font-size:17px}\n.guide-block{margin:20px 0;padding:16px 18px;border:1px solid var(--line);border-radius:14px;background:rgba(18,26,40,.55)}\n.guide-block h3{margin:0 0 10px;font-size:16px}\n.guide-block p{margin:0 0 8px;line-height:1.55}\n.listen{margin:0;padding-left:20px}\n.listen li{margin:4px 0}\n.steps{list-style:none;margin:0;padding:0;counter-reset:gs}\n.steps li{display:flex;gap:12px;padding:8px 0;border-bottom:1px dashed rgba(74,96,126,.35);counter-increment:gs}\n.steps li:last-child{border-bottom:0}\n.steps li:before{content:counter(gs);flex:0 0 26px;height:26px;border-radius:50%;background:#1b2a47;color:#a9c4ff;display:grid;place-items:center;font-size:12px;font-weight:600}\n.steps b{display:block;margin-bottom:3px}\n.steps p{margin:0;color:var(--muted);font-size:14px}\n.ctl-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px}\n.guide-ctl{border:1px solid var(--line);border-radius:10px;padding:10px 12px;background:rgba(12,17,27,.5)}\n.guide-ctl p{margin:4px 0 0;font-size:13px;color:var(--muted)}\n.guide-table{width:100%;border-collapse:collapse;font-size:14px}\n.guide-table th,.guide-table td{text-align:left;padding:9px 10px;border-bottom:1px solid rgba(74,96,126,.3);vertical-align:top}\n.guide-table th{color:#9db4d1;font-weight:600;font-size:12px;text-transform:uppercase;letter-spacing:.05em}\n.mistakes{list-style:none;margin:0;padding:0}\n.mistakes li{padding:9px 0;border-bottom:1px dashed rgba(74,96,126,.35)}\n.mistakes li:last-child{border-bottom:0}\n.mistakes p{margin:3px 0 0;color:var(--muted);font-size:14px}\n.mistakes .fix{color:#8fb2ff}\n.quiz{border:1px solid var(--line);border-radius:10px;padding:10px 12px;margin:8px 0;background:rgba(12,17,27,.5)}\n.quiz summary{cursor:pointer;font-weight:600}\n.quiz p{margin:8px 0 0;color:var(--muted)}\n.guide-nav{display:flex;justify-content:space-between;gap:10px;margin:22px 0 10px}\n@media print{.guide-card{break-inside:avoid}.guide-block{break-inside:avoid}}\n'
PAN_CSS=r"""
/* 3.19.0 — Imager: 4 режима ширины, Stereoize, mono ниже 120 Гц, корреляция */
/* 3.20.0 — Acon Digital Acoustica 8 Ultimate: 30 продуктов, 214 ручек, стартовые значения */
.pan-memo{margin-top:14px;border:1px solid #344a68;background:linear-gradient(160deg,#111d2e,#0e1623);border-radius:14px;padding:14px}
.pan-controls{display:flex;flex-wrap:wrap;gap:12px 18px;align-items:center;margin-bottom:10px}
.pan-control-group{display:flex;align-items:center;gap:7px;flex-wrap:wrap}
.pan-control-group>span{font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:#8fa2bd}
.pan-seg{display:inline-flex;gap:2px;padding:3px;border:1px solid var(--line);border-radius:10px;background:#0b1421}
.pan-seg button{border:0;background:transparent;color:#a9bad1;padding:6px 10px;border-radius:7px;font:inherit;font-size:12px;cursor:pointer}
.pan-seg button:hover{color:#fff;background:#1a2a42}
.pan-seg button[aria-pressed="true"]{background:#2c4a76;color:#fff;box-shadow:inset 0 0 0 1px #4d75ad}
.pan-genre{background:#0d1522;border:1px solid var(--line);color:var(--text);padding:7px 10px;border-radius:9px;font:inherit;font-size:12px;min-width:180px}
.pan-genre:focus{border-color:var(--blue);outline:none}
.pan-current{display:flex;gap:6px;flex-wrap:wrap;margin:0 0 10px;font-size:12px;color:#9fb3cd}
.pan-map-scroll{overflow:auto;max-height:560px;padding-bottom:2px;scrollbar-gutter:stable}
.pan-map{min-width:640px;border:1px solid var(--line);border-radius:12px;background:#0b1421;padding:9px 10px 10px}
.pan-axis{display:grid;grid-template-columns:88px minmax(0,1fr);gap:8px;align-items:center;margin-bottom:4px;position:sticky;top:0;z-index:3;background:#0b1421;padding-top:2px}
.pan-group{display:flex;align-items:baseline;gap:8px;flex-wrap:wrap;margin:10px 0 1px;padding:7px 2px 3px;border-top:1px solid rgba(91,140,255,.25)}
.pan-group:first-of-type{border-top:0;margin-top:2px}
.pan-group b{font-size:11px;letter-spacing:.07em;text-transform:uppercase;color:#9fb9dc}
.pan-group span{font-size:10px;color:#7288a4}
.pan-axis-scale{position:relative;height:18px;font-size:10px;color:#7f94b0;border-bottom:1px solid #223149}
.pan-axis-scale span{position:absolute;transform:translateX(-50%);white-space:nowrap;bottom:3px}
.pan-axis-scale span:first-child{transform:none}
.pan-axis-scale span:last-child{transform:translateX(-100%)}
.pan-row{display:grid;grid-template-columns:88px minmax(0,1fr);gap:8px;align-items:center;border-top:1px dashed rgba(74,96,126,.32);padding:3px 0}
.pan-row:first-of-type{border-top:0}
.pan-row-label{font-size:11px;font-weight:700;color:#afc2d9;line-height:1.3}
.pan-row-label span{display:block;font-weight:400;color:#7288a4;font-size:10px;margin-top:2px}
.pan-field{position:relative;height:50px;border-radius:8px;background:linear-gradient(90deg,rgba(91,140,255,.10),rgba(50,198,212,.05) 50%,rgba(91,140,255,.10));overflow:hidden}
.pan-field:before{content:"";position:absolute;left:50%;top:0;bottom:0;border-left:1px dashed rgba(247,198,92,.45)}
.pan-field:after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(12,17,27,.55),transparent 14%,transparent 86%,rgba(12,17,27,.55));pointer-events:none}
.pan-empty{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);font-size:10px;color:#7288a4;font-style:italic;z-index:1}
.pan-row.off{opacity:.58}
.pan-dot{position:absolute;left:clamp(34px,var(--x,50%),calc(100% - 34px));top:calc(50% + var(--dy,0px));transform:translate(-50%,-50%);display:inline-flex;align-items:center;gap:4px;background:#17263d;border:1px solid #3e5a7e;border-radius:999px;padding:4px 7px;font-size:10px;line-height:1;white-space:nowrap;color:#d5e2f2;z-index:1}
.pan-dot b{font-weight:700}
.pan-dot i{font-style:normal;color:#91a8c4;font-size:9px}
.pan-dot.center{background:#173a2d;border-color:#3b7d61;color:#bcebd0}
.pan-dot.center i{color:#7fc9a2}
.pan-dot.drum{background:#241c3b;border-color:#5d4a8e;color:#dcd0ff}
.pan-dot.oh{background:#0f3038;border-color:#2c6b78;color:#b4edf4}
.pan-dot.room{background:#202a3a;border-color:#4b5f7a;color:#c8d8ea}
.pan-note{margin:9px 0 0;font-size:12px;color:#a8bdd6;line-height:1.5}
.pan-note b{color:#dbe8f7}
.pan-rules{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:7px;margin:11px 0 0;padding:0;list-style:none;counter-reset:panrule}
.pan-rules li{counter-increment:panrule;position:relative;border:1px solid var(--line);background:#0d1725;border-radius:9px;padding:8px 10px 8px 34px;font-size:12px;line-height:1.45;color:#b9cbe0}
.pan-rules li:before{content:counter(panrule);position:absolute;left:9px;top:9px;width:18px;height:18px;border-radius:50%;display:grid;place-items:center;background:#223a5c;color:#a9c8f5;font-size:10px;font-weight:700}
.pan-rules b{color:#e1ecf9}
.pan-imager{margin-top:11px;border:1px solid #2f5278;background:#0d1a29;border-radius:11px;padding:10px 12px}
.pan-imager summary{cursor:pointer;color:#cfe4ff;font-size:12px;font-weight:700}
.pan-imager[open] summary{margin-bottom:9px}
.pan-imager .pan-note{margin:7px 0}
.imager-controls{align-items:flex-end;margin-bottom:7px}
.imager-table-wrap{overflow-x:auto;margin:8px 0}
.imager-table{width:100%;min-width:340px;border-collapse:collapse;font-size:11.5px}
.imager-table th{text-align:left;color:#8fa8c5;font-weight:600;border-bottom:1px solid #2b405b;padding:5px 7px}
.imager-table td{border-bottom:1px solid #1c2d41;padding:6px 7px;vertical-align:top;color:#d7e6f7}
.imager-table td:first-child b{display:block;color:#e7f1fc;font-size:12px}
.imager-table td:first-child span{display:block;color:#8299b6;font-size:10.5px;line-height:1.35;margin-top:1px}
.imager-table td:last-child{white-space:nowrap;color:#a9d7ff;font-variant-numeric:tabular-nums;font-weight:700;text-align:right}
.imager-table tr.mono td{background:#1b2230}
.imager-table tr.mono td:last-child{color:#ffcf8b}
.imager-rules{margin:7px 0 0;padding-left:18px;color:#a9bdd5;font-size:11.5px;line-height:1.5}
.imager-rules li{margin:3px 0}
.imager-rules b{color:#e1ecf9}
.pan-flags{margin-top:10px;border-top:1px solid var(--line);padding-top:9px;font-size:12px}
.pan-flags summary{cursor:pointer;color:#f2c987;font-weight:700}
.pan-flags ul{margin:7px 0 0;padding-left:18px;color:#c3d3e5;line-height:1.5}
.pan-flags li{margin:4px 0}
.pan-src{margin-top:9px;font-size:11px;color:#8299b6;line-height:1.5}
.pan-reaper{margin-top:10px;border-top:1px solid var(--line);padding-top:9px;font-size:11px;color:#9fb3cd;line-height:1.5}
.pan-reaper summary{cursor:pointer;color:#a9c4ff;font-weight:700}
.pan-reaper ul{margin:7px 0 0;padding-left:18px}
.pan-reaper li{margin:4px 0}
.pan-hide{margin-left:auto;font-size:11px;padding:4px 9px}
.pan-src a{color:#9ec0ff}
.pan-src details{margin-top:6px}
.pan-src summary{cursor:pointer;color:#9eb5d1}
.pan-guide-link{margin-top:9px}
@media(max-width:700px){.pan-rules{grid-template-columns:1fr}.pan-map{min-width:600px}}
@media print{.pan-memo{break-inside:avoid}}
"""

SKELETON_CSS=r"""/* Пустые шаблоны */
.skeleton-panel{margin:0 0 16px;padding:16px;border:1px solid #2c4a6e;border-radius:14px;background:linear-gradient(180deg,rgba(23,36,58,.9),rgba(16,25,40,.9))}
.skeleton-head{display:flex;justify-content:space-between;gap:14px;flex-wrap:wrap;align-items:flex-start}
.skeleton-head h3{margin:2px 0 4px}
.skeleton-head p{margin:0;color:var(--muted);font-size:13px;line-height:1.45;max-width:640px}
.skeleton-head .field{min-width:220px}
.skeleton-tabs{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:12px 0 4px}
.skeleton-tabs .chip.on{border-color:var(--blue);background:#1b2a47;color:#dce8ff}
.skeleton-steps{display:grid;gap:8px;margin-top:10px}
.skeleton-step{display:grid;grid-template-columns:30px 1fr auto;gap:10px;padding:10px 11px;border:1px solid rgba(74,96,126,.45);border-radius:10px;background:rgba(12,17,27,.45)}
.skeleton-step.done{border-color:#2f5a46;background:rgba(47,90,70,.12)}
.skeleton-num{width:26px;height:26px;border-radius:50%;background:#1b2a47;color:#a9c4ff;display:grid;place-items:center;font-size:12px;font-weight:600}
.skeleton-meta{display:flex;gap:6px;align-items:center;flex-wrap:wrap}
.skeleton-meta b{font-size:14px}
.skeleton-note{margin-top:4px;color:#b8c9df;font-size:13px;line-height:1.45}
.skeleton-act{display:flex;align-items:flex-start}
.skeleton-act .ghost{white-space:nowrap}
.skeleton-disputes{margin-top:12px;padding-top:10px;border-top:1px dashed rgba(74,96,126,.4);font-size:13px;color:#c9d8ea}
.skeleton-disputes ul{margin:6px 0 0;padding-left:20px}
.skeleton-disputes li{margin:3px 0}
.skeleton-refs{margin-top:10px;font-size:12px;color:var(--muted)}
.skeleton-refs ul{margin:6px 0 0;padding-left:20px}
.skeleton-refs li{margin:3px 0;line-height:1.4}
.skeleton-refs a{color:#8fb2ff}
@media(max-width:640px){.skeleton-step{grid-template-columns:24px 1fr}.skeleton-act{grid-column:2}}
.pick-group{display:flex;gap:8px;flex-wrap:wrap;align-items:baseline;margin:14px 0 8px;padding:8px 11px;border-left:3px solid var(--blue);background:rgba(91,140,255,.07);border-radius:8px}
.pick-group.maybe{border-left-color:var(--yellow);background:rgba(247,198,92,.06)}
.pick-group b{font-size:13px}
.pick-group span{font-size:12px;color:var(--muted)}
.pick-maybe-reason{margin-top:6px;padding:6px 8px;border-radius:8px;background:rgba(247,198,92,.07);color:#e6d7ae;font-size:12px;line-height:1.45}
/* 3.14.0 — компактный конструктор: одна лента этапов, липкая шапка, итог сбоку */
.builder-head{position:sticky;top:64px;z-index:12;background:rgba(12,17,27,.95);backdrop-filter:blur(14px);border-bottom:1px solid var(--line);padding:14px 0 10px;margin:0 0 14px;display:grid;gap:10px}
.builder-head-main{display:flex;justify-content:space-between;gap:14px;align-items:flex-start;flex-wrap:wrap}
.builder-head h2{margin:2px 0 4px;font-size:26px}
.builder-head p{margin:0;color:var(--muted);font-size:13px;line-height:1.45}
.builder-head-actions{position:relative;margin-top:2px}
.more-actions{position:relative}
.more-actions>summary{list-style:none;display:inline-flex;align-items:center;border:1px solid var(--line);border-radius:10px;background:var(--panel);padding:10px 12px}
.more-actions>summary::-webkit-details-marker{display:none}
.more-panel{position:absolute;right:0;top:calc(100% + 6px);min-width:235px;display:grid;gap:6px;padding:8px;background:#101a29;border:1px solid #3b4e6d;border-radius:12px;box-shadow:var(--shadow);z-index:40}
.more-panel button{text-align:left}
.builder-map{display:flex;gap:6px;overflow:auto;padding:4px 0 2px;width:100%;scrollbar-width:thin}
.bmap{display:inline-flex;align-items:center;gap:6px;border:1px solid var(--line);background:#101a29;color:#c6d3e4;border-radius:999px;padding:5px 10px;font-size:12px;white-space:nowrap;flex:0 0 auto}
.bmap span{display:grid;place-items:center;width:18px;height:18px;border-radius:50%;background:#22314a;font-size:10px;font-weight:700}
.bmap:hover{border-color:#4a607e;color:#fff}
.bmap.done{border-color:#2f5a46;color:#bfe8cf;background:rgba(47,90,70,.14)}
.bmap.done span{background:#2f5a46;color:#eafff2}
.builder-shell{display:grid;grid-template-columns:minmax(0,1fr) 310px;gap:16px;align-items:start}
.builder-main{min-width:0}
.builder-aside{position:sticky;top:200px;display:grid;gap:12px}
.bconfig{display:flex;gap:10px;align-items:flex-end;flex-wrap:wrap;padding:12px;border:1px solid var(--line);border-radius:14px;background:var(--panel);margin:0 0 14px}
.bconfig .field{min-width:210px;margin:0}
.bconfig-variants{flex:1 1 320px}
.bconfig .bvars{display:flex;gap:6px;flex-wrap:wrap;margin-top:6px}
.bconfig .chip{border:1px solid var(--line);background:#101a29;color:#c6d3e4;border-radius:999px;padding:7px 12px;font-size:13px}
.bconfig .chip.on{border-color:var(--blue);background:#1b2a47;color:#dce8ff}
.bconfig-hint{color:var(--muted);font-size:13px;max-width:520px;padding-bottom:8px}
.bconfig-actions{margin:0 0 0 auto}
.canvas-head{display:flex;justify-content:space-between;gap:10px;align-items:flex-end;margin:0 0 10px}
.canvas-head h3{margin:0}
.canvas-head p{margin:4px 0 0;color:var(--muted);font-size:13px}
.bstage-list{display:grid;gap:8px}
.canvas-head-actions{display:flex;gap:8px;align-items:center;flex-wrap:wrap;justify-content:flex-end}
.plan-why{border:1px solid #3b5d86;background:linear-gradient(145deg,#122238,#0d1725);border-radius:14px;padding:13px 14px;margin:0 0 12px}
.plan-why-head{display:flex;justify-content:space-between;gap:12px;align-items:flex-start;margin-bottom:10px}
.plan-why-head h3{margin:2px 0 4px;font-size:16px}
.plan-why-head p{margin:0;color:var(--muted);font-size:12px;line-height:1.45;max-width:72ch}
.plan-why-list{display:grid;gap:7px}
.plan-why-row{display:grid;grid-template-columns:28px 1fr;gap:9px;padding:9px 10px;border:1px solid var(--line);background:#101a29;border-radius:9px}
.plan-why-num{width:26px;height:26px;display:grid;place-items:center;border-radius:8px;background:#2a4b75;font-weight:800;font-size:12px}
.plan-why-row p{margin:3px 0 0;font-size:12.5px;line-height:1.5;color:#c6d3e4}
.plan-why-row p b{color:#dbe8f8}
.plan-why-listen{color:#a9c4e2!important}
.plan-why-note{color:#93a9c4!important;font-style:italic}
@media(max-width:700px){.plan-why-head{flex-direction:column}.plan-why-head button{width:100%}.canvas-head-actions{justify-content:flex-start}}
.bstage{border:1px solid var(--line);border-radius:14px;background:var(--panel);overflow:hidden}
.bstage.filled{border-color:#2f5a46}
.bstage.open{border-color:#41587a;box-shadow:0 0 0 1px rgba(91,140,255,.14)}
.bstage-head{display:grid;grid-template-columns:30px minmax(0,1fr) auto;gap:10px;padding:10px 12px;align-items:start}
.bstage-num{width:28px;height:28px;border-radius:50%;background:#1b2a47;color:#a9c4ff;display:grid;place-items:center;font-size:12px;font-weight:700}
.bstage.filled .bstage-num{background:#2f5a46;color:#e8fff1}
.bstage.daw{border-color:#3c5674;background:linear-gradient(180deg,rgba(29,48,73,.35),rgba(15,25,39,.9))}
.bstage.daw .bstage-num{background:#2b4363;color:#dbe9ff}
.bstage-daw-inline{color:#8fb4e8;font-size:12px;line-height:1.4;margin-top:5px}
.daw-note{margin-top:9px;padding:11px 12px;border:1px solid rgba(91,140,255,.3);border-radius:10px;background:rgba(21,36,58,.65)}
.daw-note.compact{margin:8px 0;padding:9px 10px}
.daw-note-head{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin-bottom:5px}
.daw-note p{margin:5px 0;font-size:13px;line-height:1.45;color:#c7d7ea}
.daw-note .daw-check{color:#d9e8ff}
.daw-note .daw-manual-note{color:var(--muted);font-size:12px}
.daw-steps{margin:7px 0 7px 18px;padding:0;color:#c7d7ea;font-size:13px;line-height:1.45}
.daw-steps li{margin:4px 0}
.daw-manual{margin-top:4px}
.bstage-meta{display:flex;gap:6px;align-items:center;flex-wrap:wrap}
.bstage-meta b{font-size:15px}
.bstage-note{color:#b8c9df;font-size:13px;line-height:1.4;margin-top:3px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.bstage.open .bstage-note{-webkit-line-clamp:unset;display:block}
.bstage-actions{display:flex;gap:6px;align-items:center;flex-wrap:wrap;justify-content:flex-end}
.bstage-actions .primary,.bstage-actions .ghost{padding:7px 10px;font-size:13px;white-space:nowrap}
.bplugins{display:grid;gap:6px;padding:0 12px 10px 52px}
.bplugin{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:8px;padding:9px 10px;border:1px solid rgba(74,96,126,.5);border-radius:10px;background:#0f1927}
.bplugin-info b{cursor:pointer;font-size:14px}
.bplugin-actions{display:flex;gap:4px;align-items:start}
.bplugin-actions button{padding:4px 9px}
.bplugin-actions .bdel{color:#ffb3b8}
.bstage-body{padding:10px 12px 12px 52px;border-top:1px dashed rgba(74,96,126,.35)}
.bstage-body .step-explain{margin-top:0}
.bstage-empty-hint{color:var(--muted);font-size:13px;margin:0}
.bplugin-extra>summary{cursor:pointer;color:#bcd0e8;font-size:13px;font-weight:600}
.bscore{display:flex;align-items:baseline;gap:8px}
.bscore b{font-size:30px;line-height:1}
.bscore span{color:var(--muted);font-size:13px}
.bprogress{height:6px;border-radius:999px;background:#22314a;overflow:hidden;margin:8px 0 12px}
.bprogress span{display:block;height:100%;background:linear-gradient(90deg,var(--blue),var(--cyan))}
.bdaw-note{color:#9fc0e8;font-size:12px;line-height:1.4;margin:-4px 0 12px}
.bcounts{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-bottom:8px}
.bcounts div{border:1px solid var(--line);border-radius:10px;padding:8px 10px;background:#0f1927}
.bcounts b{display:block;font-size:17px}
.bcounts span{color:var(--muted);font-size:11px;line-height:1.3;display:block}
.builder-aside .panel{padding:13px}
.builder-aside details.panel>summary{cursor:pointer;font-weight:700;list-style:none}
.builder-aside details.panel>summary::-webkit-details-marker{display:none}
.builder-aside details.panel>summary:before{content:"▸ ";color:var(--cyan)}
.builder-aside details.panel[open]>summary:before{content:"▾ "}
.baside-more{margin-top:8px;font-size:12px;color:var(--muted)}
.baside-more>summary{cursor:pointer;color:#9fb3cd}
.analysis-compact .analysis-item{padding:7px 9px;font-size:12px}
.builder-aside .order-assistant{overflow:visible}
.builder-aside .order-assistant .panel{box-shadow:none}
.bstart{margin-top:4px}
#pluginPicker{position:fixed;top:0;right:0;bottom:0;left:auto;width:min(640px,100vw);margin:0;border-radius:18px 0 0 18px;z-index:70;overflow:auto;box-shadow:-24px 0 70px rgba(0,0,0,.5);animation:pickerIn .18s ease-out}
.picker-backdrop{position:fixed;inset:0;background:rgba(4,8,14,.62);backdrop-filter:blur(2px);z-index:65}
body.picker-open{overflow:hidden}
@keyframes pickerIn{from{transform:translateX(26px);opacity:.55}to{transform:none;opacity:1}}
@media(max-width:1100px){.builder-shell{grid-template-columns:1fr}.builder-aside{position:static;grid-row:auto;grid-template-columns:repeat(auto-fit,minmax(260px,1fr))}}
@media(max-width:900px){.builder-head{position:static}.builder-head-actions{width:100%}.builder-aside{grid-template-columns:1fr}}
@media(max-width:640px){.bstage-head{grid-template-columns:24px minmax(0,1fr)}.bstage-actions{grid-column:2;justify-content:flex-start}.bplugins{padding-left:12px}.bstage-body{padding-left:12px}#pluginPicker{width:100vw;border-radius:0}.builder-head h2{font-size:22px}}
@media(prefers-reduced-motion:reduce){#pluginPicker{animation:none}}

"""
GUIDE_JS=(ROOT/'views_guides.js').read_text(encoding='utf-8')

# ---------- Single-file offline app ----------
TEMPLATE=r'''<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2064%2064%22%3E%3Cdefs%3E%3ClinearGradient%20id%3D%22g%22%20x1%3D%220%22%20y1%3D%220%22%20x2%3D%221%22%20y2%3D%221%22%3E%3Cstop%20offset%3D%220%22%20stop-color%3D%22%235b8cff%22%2F%3E%3Cstop%20offset%3D%221%22%20stop-color%3D%22%2332c6d4%22%2F%3E%3C%2FlinearGradient%3E%3C%2Fdefs%3E%3Crect%20x%3D%222%22%20y%3D%222%22%20width%3D%2260%22%20height%3D%2260%22%20rx%3D%2214%22%20fill%3D%22%23101a2c%22%20stroke%3D%22%232c3d5c%22%20stroke-width%3D%222%22%2F%3E%3Ccircle%20cx%3D%2232%22%20cy%3D%2234%22%20r%3D%2217.5%22%20fill%3D%22none%22%20stroke%3D%22url%28%23g%29%22%20stroke-width%3D%225.5%22%20stroke-dasharray%3D%2282.5%2027.5%22%20transform%3D%22rotate%28135%2032%2034%29%22%2F%3E%3Ccircle%20cx%3D%2232%22%20cy%3D%2234%22%20r%3D%2212.5%22%20fill%3D%22%231a2434%22%20stroke%3D%22%2326344a%22%2F%3E%3Cline%20x1%3D%2228.4%22%20y1%3D%2232.2%22%20x2%3D%2221.3%22%20y2%3D%2228.7%22%20stroke%3D%22%2332c6d4%22%20stroke-width%3D%224.6%22%20stroke-linecap%3D%22round%22%2F%3E%3C%2Fsvg%3E">
<title>Plugin Navigator — полный справочник</title>
<style>
:root{--bg:#0c111b;--panel:#121a28;--panel2:#172235;--line:#26344a;--text:#eef4ff;--muted:#9dadc3;--blue:#5b8cff;--cyan:#32c6d4;--green:#59d68b;--yellow:#f7c65c;--red:#ff7b83;--purple:#b48cff;--shadow:0 18px 60px rgba(0,0,0,.34);--radius:16px}
*{box-sizing:border-box}html,body{margin:0;min-height:100%;background:var(--bg);color:var(--text);font:16px/1.5 Inter,Segoe UI,Arial,sans-serif}button,input,select,textarea{font:inherit}button,[role="button"]{cursor:pointer}button:focus-visible,[role="button"]:focus-visible,summary:focus-visible,input:focus-visible,select:focus-visible,textarea:focus-visible{outline:3px solid var(--cyan);outline-offset:2px}.app{display:grid;grid-template-columns:260px 1fr;min-height:100vh}.sidebar{position:sticky;top:0;height:100vh;border-right:1px solid var(--line);background:#0f1724;padding:18px 14px;overflow:auto;z-index:20}.brand{display:flex;gap:11px;align-items:center;padding:8px}.logo{width:42px;height:42px;border-radius:13px;background:linear-gradient(135deg,var(--blue),var(--cyan));display:grid;place-items:center;font-weight:900;color:#07101c;box-shadow:0 8px 28px rgba(50,198,212,.2)}.brand h1{font-size:15px;margin:0}.brand small{color:var(--muted)}.nav{display:grid;gap:2px;margin-top:12px}.nav-group{display:grid;gap:3px}.nav .side-title{margin:14px 10px 4px}.nav button,.source-mini{border:0;background:transparent;color:var(--muted);padding:9px 11px;border-radius:10px;text-align:left}.nav button:hover,.nav button.active,.source-mini:hover{background:var(--panel2);color:var(--text)}.nav button.active{box-shadow:inset 3px 0 var(--cyan)}.side-title{font-size:10px;text-transform:uppercase;letter-spacing:.14em;color:#6f829e;margin:22px 10px 8px}.source-mini{display:block;width:100%;font-size:13px}.main{min-width:0}.topbar{position:sticky;top:0;z-index:15;background:rgba(12,17,27,.88);backdrop-filter:blur(16px);border-bottom:1px solid var(--line);padding:13px 24px;display:flex;gap:12px;align-items:center}.search{position:relative;flex:1}.search input{width:100%;border:1px solid var(--line);background:var(--panel);color:var(--text);border-radius:12px;padding:12px 42px 12px 15px;outline:none}.search input:focus{border-color:var(--blue);box-shadow:0 0 0 3px rgba(91,140,255,.12)}.shortcut{position:absolute;right:10px;top:9px;border:1px solid var(--line);padding:3px 6px;border-radius:6px;color:var(--muted);font-size:12px}.icon-btn,.primary,.ghost,.chip{border:1px solid var(--line);border-radius:10px;background:var(--panel);color:var(--text);padding:10px 12px}.icon-btn:hover,.ghost:hover{border-color:#4a607e}.primary{background:linear-gradient(135deg,var(--blue),#6e66ee);border:0;font-weight:700}.content{padding:26px;max-width:1550px;margin:auto}.hero{background:linear-gradient(135deg,#17233a,#121a28 50%,#10222a);border:1px solid var(--line);border-radius:22px;padding:28px;box-shadow:var(--shadow);display:grid;grid-template-columns:1.4fr 1fr;gap:22px}.hero h2{font-size:34px;line-height:1.05;margin:0 0 12px}.hero p{color:var(--muted);max-width:700px;line-height:1.6}.stats{display:grid;grid-template-columns:repeat(2,1fr);gap:10px}.stat{padding:18px;border:1px solid var(--line);background:rgba(10,17,28,.5);border-radius:14px}.stat b{font-size:27px;display:block}.stat span{color:var(--muted);font-size:13px}.section-head{display:flex;justify-content:space-between;align-items:end;gap:16px;margin:28px 0 14px}.section-head h2,.section-head h3{margin:0}.section-head p{margin:6px 0 0;color:var(--muted)}.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:13px}.card{border:1px solid var(--line);background:var(--panel);border-radius:var(--radius);padding:16px;transition:.18s;min-width:0}.card:hover{transform:translateY(-2px);border-color:#405574;box-shadow:0 10px 35px rgba(0,0,0,.2)}.card-top{display:flex;gap:10px;justify-content:space-between}.card h3{font-size:16px;margin:0 0 5px}.dev{color:var(--muted);font-size:13px}.desc{color:#c7d3e5;font-size:14px;line-height:1.55;margin:12px 0;display:-webkit-box;-webkit-line-clamp:5;-webkit-box-orient:vertical;overflow:hidden}.badges{display:flex;gap:6px;flex-wrap:wrap;align-items:flex-start}.badge{font-size:11px;border:1px solid var(--line);background:#172237;padding:4px 8px;border-radius:999px;color:#bcd0e8;flex:0 0 auto;width:auto;height:auto;align-self:flex-start;display:inline-flex;align-items:center;line-height:1.2}.badge.main{background:rgba(89,214,139,.12);color:#83ecaa;border-color:rgba(89,214,139,.25)}.badge.fast{background:rgba(91,140,255,.13);color:#8cb1ff}.badge.unique{background:rgba(180,140,255,.12);color:#d0b5ff}.fav{border:0;background:transparent;color:#64738a;font-size:20px;padding:0}.fav.on{color:var(--yellow)}.filters{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:15px}.filters select{background:var(--panel);border:1px solid var(--line);color:var(--text);padding:10px 12px;border-radius:10px;max-width:290px}.filters .multi-filter{position:relative;min-width:170px;max-width:290px}.multi-filter>summary{list-style:none;display:flex;justify-content:space-between;gap:8px;align-items:center;border:1px solid var(--line);background:var(--panel);color:var(--text);padding:10px 12px;border-radius:10px;cursor:pointer;font-size:14px;line-height:1.25}.multi-filter>summary::-webkit-details-marker{display:none}.multi-filter[open]>summary{border-color:var(--cyan)}.multi-filter>summary .mf-caret{color:var(--muted);font-size:11px;transition:.15s}.multi-filter[open]>summary .mf-caret{transform:rotate(180deg)}.mf-menu{position:absolute;z-index:50;top:calc(100% + 5px);left:0;width:min(340px,88vw);max-height:340px;overflow:auto;background:#0d1522;border:1px solid #405574;border-radius:11px;box-shadow:var(--shadow);padding:8px}.multi-filter>summary{user-select:none;-webkit-user-select:none}.filters .multi-filter[open],.pick-filters .multi-filter[open]{flex:1 1 100%;grid-column:1/-1;max-width:none;min-width:0}.multi-filter[open]>.mf-menu{position:static;width:100%;max-width:none;max-height:min(360px,50vh);margin-top:6px;box-shadow:none}.mf-head{display:flex;justify-content:space-between;align-items:center;gap:8px;padding:3px 4px 7px;border-bottom:1px solid var(--line);margin-bottom:4px}.mf-head b{font-size:12px;text-transform:uppercase;letter-spacing:.08em;color:var(--muted)}.mf-actions{display:flex;gap:7px;align-items:center;flex:0 0 auto}.mf-clear{border:0;background:transparent;color:var(--cyan);padding:2px 4px;font-size:12px}.mf-clear:disabled{opacity:.42;cursor:default}.mf-head b{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.mf-search{width:100%;background:#0a121d;border:1px solid var(--line);color:var(--text);border-radius:8px;padding:7px 9px;margin:5px 0 6px}.mf-row{display:flex;gap:8px;align-items:flex-start;padding:7px 5px;border-radius:7px;cursor:pointer;font-size:13px;line-height:1.35}.mf-row:hover{background:#17243a}.mf-row input{margin:2px 0 0;accent-color:var(--cyan);flex:0 0 auto}.mf-row span{min-width:0;overflow-wrap:anywhere}.count{color:var(--muted);font-size:14px}.master-guide{margin-top:0}.master-guide>summary{cursor:pointer}.master-guide>summary::-webkit-details-marker{display:none}.master-q{margin-top:10px}.master-q ul,.master-q ol{padding-left:18px;margin:8px 0}.master-q li{margin:3px 0}.master-group{margin-top:8px}.master-tools{margin-top:6px}.master-tool-list p{margin:4px 0;font-size:14px;line-height:1.55}.source-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:12px}.source-card{background:var(--panel);border:1px solid var(--line);border-radius:15px;padding:16px}.source-card h3{margin:0 0 6px}.source-card p{color:var(--muted);font-size:13px}.task-list{display:flex;gap:5px;flex-wrap:wrap;margin-top:11px}.task-list span{font-size:11px;padding:3px 7px;border-radius:6px;background:#1b293d;color:#a8bdd6}.family-card{position:relative;overflow:hidden}.family-card:before{content:"";position:absolute;left:0;top:0;bottom:0;width:4px;background:var(--cyan)}.family-card b{font-size:24px}.family-card ul{padding-left:17px;color:#c4d1e2;font-size:13px;line-height:1.6}.chain-card{border-left:3px solid var(--purple)}.chain-flow{font-family:ui-monospace,SFMono-Regular,Consolas,monospace;background:#0c1421;border:1px solid var(--line);border-radius:10px;padding:12px;line-height:1.55;color:#d9e9ff;margin:10px 0}.plugin-card,.action-card,.source-card,.family-card{cursor:pointer}.action-card{position:relative;overflow:visible}.action-card .number{width:34px;height:34px;border-radius:11px;background:linear-gradient(135deg,var(--blue),var(--purple));display:grid;place-items:center;font-weight:900;margin-bottom:12px}.term{position:relative;display:inline-flex;align-items:center;gap:4px;border:1px dashed #526984;background:#17243a;color:#cce0f7;border-radius:999px;padding:4px 8px;font-size:11px;cursor:help;outline:none}.term:after{content:attr(data-tip);position:absolute;left:0;bottom:calc(100% + 8px);width:280px;background:#07101c;border:1px solid #405574;color:#eef4ff;padding:10px 11px;border-radius:9px;font-size:13px;line-height:1.45;box-shadow:var(--shadow);opacity:0;pointer-events:none;transform:translateY(5px);transition:.15s;z-index:80}.term:hover:after,.term:focus:after{opacity:1;transform:none}.glossary-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:10px}.glossary-card{border:1px solid var(--line);background:var(--panel);border-radius:13px;padding:14px}.glossary-card h3{margin:0 0 6px;font-size:15px}.glossary-card p{margin:0;color:#c6d3e4;font-size:14px;line-height:1.55}.muted{color:var(--muted)}.alt-block{margin:12px 0;padding:10px 12px;border:1px solid var(--line);border-radius:12px;background:rgba(23,34,53,.5)}.alt-chip{border:1px solid #3a4b66;background:#1b293d;color:#cfe0f6;cursor:pointer;font-size:12px}.alt-chip:hover{border-color:var(--cyan);color:#fff}.uni-block{margin-top:22px;border:1px solid var(--line);border-radius:14px;background:rgba(23,34,53,.45);padding:14px 16px}.uni-block>summary{cursor:pointer;list-style:none}.uni-block>summary::-webkit-details-marker{display:none}.uni-block>summary:before{content:"▸ ";color:var(--cyan)}.uni-block[open]>summary:before{content:"▾ "}.uni-block>summary:hover b{color:var(--cyan)}.empty{text-align:center;padding:60px 15px;color:var(--muted)}
.drawer-back{position:fixed;inset:0;background:rgba(0,0,0,.62);z-index:40;display:none}.drawer-back.open{display:block}.drawer{position:absolute;right:0;top:0;bottom:0;width:min(850px,94vw);background:#101827;border-left:1px solid var(--line);overflow:auto;box-shadow:-20px 0 60px rgba(0,0,0,.45)}.drawer-head{position:sticky;top:0;z-index:4;background:rgba(16,24,39,.95);backdrop-filter:blur(14px);padding:20px 24px;border-bottom:1px solid var(--line)}.drawer-title{display:flex;justify-content:space-between;gap:20px}.drawer-title h2{margin:0 0 5px;font-size:25px}.close{border:0;background:#1b273a;color:var(--text);width:36px;height:36px;border-radius:10px}.tabs{display:flex;gap:5px;overflow:auto;margin-top:16px}.tab{white-space:nowrap;border:0;background:transparent;color:var(--muted);padding:9px 11px;border-radius:8px}.tab.active{background:#22314a;color:#fff}.drawer-body{padding:22px 24px 80px}.detail-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:12px}.panel{border:1px solid var(--line);background:var(--panel);border-radius:14px;padding:16px}.panel h3{margin:0 0 10px;font-size:15px}.panel p,.panel li{color:#c6d3e4;line-height:1.6;font-size:14px}.panel ul{padding-left:18px}.full{grid-column:1/-1}.control-table,.compare-table{width:100%;border-collapse:collapse}.control-table th,.control-table td,.compare-table th,.compare-table td{border-bottom:1px solid var(--line);padding:10px;text-align:left;vertical-align:top;font-size:13px}.control-table th,.compare-table th{color:#9db0c9;position:sticky;top:0;background:#121a28}.recipe{border:1px solid var(--line);border-radius:13px;padding:14px;margin-bottom:12px;background:#121b2a}.recipe h3{margin:0}.recipe table{width:100%;margin-top:9px}.recipe td{padding:6px;border-bottom:1px dashed #26344a;font-size:13px}.evidence{display:grid;gap:8px}.evidence-item{border-left:3px solid var(--cyan);background:#101a29;padding:9px 11px;border-radius:8px;font-size:13px;line-height:1.5}.evidence-item b{color:#8fe4eb}.workflow-list{counter-reset:flow;display:grid;gap:8px;padding:0;list-style:none}.workflow-list li{border:1px solid var(--line);background:#101a29;border-radius:9px;padding:10px 12px}.use-case{border:1px solid var(--line);background:#101a29;border-radius:10px;padding:12px;margin-bottom:8px}.use-case h4{margin:3px 0 7px}.setting-meta{display:flex;gap:6px;flex-wrap:wrap;margin:7px 0}.note-area{width:100%;min-height:110px;background:#0d1522;border:1px solid var(--line);color:var(--text);padding:12px;border-radius:10px;resize:vertical}.toolbar{display:flex;gap:8px;flex-wrap:wrap;margin-top:12px}.compare-dock{position:fixed;bottom:16px;left:50%;transform:translateX(-50%);z-index:30;background:#172238;border:1px solid #3b4e6d;border-radius:14px;padding:10px 12px;display:none;box-shadow:var(--shadow)}.compare-dock.open{display:flex;gap:10px;align-items:center}.compare-list{display:flex;gap:6px;flex-wrap:wrap}.compare-pill{font-size:12px;background:#24344e;padding:6px 8px;border-radius:8px}.picker{margin:0 0 16px;border:1px solid #3b4e6d;border-radius:18px;padding:16px;background:linear-gradient(145deg,#17243a,#121a28);box-shadow:var(--shadow)}
.picker-head{display:flex;justify-content:space-between;gap:12px;align-items:flex-start}
.picker-head h3{margin:0 0 4px}
.picker-scope{display:flex;gap:6px;flex-wrap:wrap;align-items:center;margin:12px 0}
.picker-scope button{border:1px solid var(--line);background:#101a29;color:#c6d3e4;border-radius:999px;padding:7px 12px;font-size:13px}
.picker-scope button.on{border-color:var(--cyan);background:rgba(50,198,212,.14);color:#fff}
.picker-scope button:disabled{opacity:.45;cursor:not-allowed}
.pick-filters{display:grid;grid-template-columns:repeat(auto-fit,minmax(165px,1fr));gap:8px;margin:10px 0}
.pick-filters select,.picker input{width:100%;background:#0d1522;border:1px solid var(--line);color:var(--text);padding:9px 10px;border-radius:9px}
.pick-list{display:grid;gap:8px;margin-top:10px}
.pick-row{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:10px;align-items:start;border:1px solid var(--line);background:#111b2a;border-radius:12px;padding:11px 12px}
.pick-row:hover{border-color:#496386}
.pick-row b{font-size:15px}
.pick-actions{display:flex;gap:6px;align-items:center}
.pick-count{display:flex;gap:9px;flex-wrap:wrap;align-items:center;margin-top:10px;color:var(--muted);font-size:13px}
@media(max-width:600px){.pick-row{grid-template-columns:1fr}.pick-actions{justify-content:flex-end}}

.builder-layout{display:grid;grid-template-columns:minmax(0,1.45fr) minmax(300px,.75fr);gap:16px;align-items:start}.builder-form{border:1px solid #3b4e6d;background:linear-gradient(145deg,#17243a,#121a28);border-radius:18px;padding:18px;box-shadow:var(--shadow)}.builder-form h3{margin:0 0 4px}.form-grid{display:grid;grid-template-columns:1fr 1fr;gap:11px;margin-top:15px}.field{display:grid;gap:6px}.field.full{grid-column:1/-1}.field label{font-size:12px;text-transform:uppercase;letter-spacing:.08em;color:#8fa2bd}.field select,.field input{width:100%;background:#0d1522;border:1px solid var(--line);color:var(--text);padding:11px 12px;border-radius:10px;outline:none}.field select:focus,.field input:focus{border-color:var(--blue)}.plugin-preview{margin-top:13px;border:1px solid var(--line);background:#0e1725;border-radius:13px;padding:14px}.plugin-preview h4{margin:0 0 5px}.recommend-grid{display:grid;gap:8px;margin-top:12px}.recommend{border:1px solid var(--line);background:#111b2a;border-radius:11px;padding:10px;display:grid;grid-template-columns:1fr auto;gap:10px}.recommend:hover{border-color:#496386}.recommend b{font-size:13px}.recommend p{margin:4px 0 0;color:var(--muted);font-size:12px;line-height:1.45}.analysis-list{display:grid;gap:8px}.analysis-item{border:1px solid var(--line);border-left:3px solid var(--cyan);background:#121b2a;padding:10px 12px;border-radius:9px;font-size:13px;line-height:1.45}.analysis-item.warn{border-left-color:var(--yellow);background:rgba(247,198,92,.06)}.analysis-item.good{border-left-color:var(--green);background:rgba(89,214,139,.06)}.order-assistant{overflow:hidden}.order-flow{display:flex;gap:6px;flex-wrap:wrap;align-items:center;padding:10px;border:1px solid var(--line);background:#0d1624;border-radius:10px}.order-flow span{font-size:11px;color:#c8d8ed;background:#17243a;border-radius:999px;padding:5px 8px}.order-flow b{color:var(--cyan)}.order-guide{display:grid;gap:8px;margin-top:12px}.order-lane-title{margin:10px 0 2px;color:#9fb3cd}.order-row{display:grid;grid-template-columns:30px 1fr;gap:9px;padding:9px;border:1px solid var(--line);background:#101a29;border-radius:9px}.order-row p{margin:4px 0 0;font-size:12px;color:var(--muted)}.order-number{width:26px;height:26px;display:grid;place-items:center;border-radius:8px;background:var(--blue);font-weight:800}.order-note{padding:0 6px 6px}.analysis-item.error{border-left-color:var(--red);background:rgba(255,123,131,.07)}.analysis-item.creative{border-left-color:var(--purple);background:rgba(180,140,255,.07)}.builder-list{display:grid;gap:9px}.builder-item{display:grid;grid-template-columns:34px minmax(0,1fr) auto;gap:10px;align-items:start;background:var(--panel);border:1px solid var(--line);padding:13px;border-radius:12px}.builder-item select{width:100%;margin-top:8px;background:#0d1522;border:1px solid var(--line);color:var(--text);padding:8px;border-radius:8px}.builder-desc{font-size:13px;color:var(--muted);line-height:1.5;margin-top:6px}.step{width:28px;height:28px;border-radius:9px;background:var(--blue);display:grid;place-items:center;font-weight:800}.builder-actions{display:flex;gap:4px;flex-wrap:wrap;justify-content:flex-end}.builder-actions button{border:0;background:#223149;color:#cbd7e7;border-radius:7px;padding:6px}.builder-actions button:hover{background:#304462}@media(max-width:1100px){.builder-layout,.ai-layout{grid-template-columns:1fr}.ai-model-card{position:static}.ai-chat{min-height:500px}}.notice{border:1px solid rgba(247,198,92,.3);background:rgba(247,198,92,.08);color:#f6d88e;padding:12px 14px;border-radius:11px;font-size:14px;line-height:1.55}.mobile-menu{display:none}.bottom-nav{display:none}.wizard-progress{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;margin-bottom:18px}.wizard-progress span{height:5px;border-radius:999px;background:#243149}.wizard-progress span.on{background:linear-gradient(90deg,var(--blue),var(--cyan))}.choice-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px}.choice-card{border:1px solid var(--line);background:var(--panel);border-radius:15px;padding:16px;text-align:left;color:var(--text)}.choice-card:hover,.choice-card.selected{border-color:var(--cyan);background:#17263a}.choice-card h3{margin:0 0 6px}.choice-card p{font-size:13px;color:var(--muted);line-height:1.5}.simple-chain{display:grid;gap:8px}.simple-step{border:1px solid var(--line);background:var(--panel);border-radius:12px;padding:12px;display:grid;grid-template-columns:36px 1fr;gap:10px}.simple-step .n{width:30px;height:30px;border-radius:9px;background:var(--blue);display:grid;place-items:center;font-weight:800}.badge.start{background:rgba(91,140,255,.13);color:#9bb9ff;border-color:rgba(91,140,255,.3)}.badge.conditional{background:rgba(247,198,92,.12);color:#f8d77f;border-color:rgba(247,198,92,.3)}.badge.creative{background:rgba(180,140,255,.13);color:#d8beff;border-color:rgba(180,140,255,.3)}.badge.monitor{background:rgba(50,198,212,.12);color:#8ee7ef;border-color:rgba(50,198,212,.3)}.chain-step-card{border:1px solid var(--line);background:#101a29;border-radius:12px;padding:13px;margin-top:9px}.chain-step-card h4{margin:6px 0}.chain-step-card p{margin:7px 0;color:#c6d3e4;font-size:14px;line-height:1.55}.chain-step-card details{margin-top:9px;border-top:1px solid var(--line);padding-top:9px}.chain-step-card summary,.recipe summary,.notice summary{cursor:pointer;color:#bcd0e8;font-weight:700}.stage-explain{border:1px solid var(--line);background:#0d1725;border-radius:12px;padding:12px 13px;margin-top:11px}
.stage-explain p{margin:6px 0;font-size:13px;line-height:1.55;color:#c6d3e4}
.stage-explain .stage-head{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin-bottom:4px}
.stage-explain .stage-head b{font-size:13px;color:#e6eefb}
.stage-note{border-left:3px solid var(--cyan);padding-left:9px}
.stage-mistake{border-left:3px solid var(--yellow);padding-left:9px}
.step-explain{border-left:3px solid #2f4a6e;padding:2px 0 2px 10px;margin-top:7px}
.step-explain p{margin:4px 0;font-size:13px;line-height:1.55;color:#c6d3e4}
.step-note{color:#9fd8de}
.step-listen{color:#d8e4f5}
.step-mistake{color:#f0d49a}
.pick-diff{margin-top:6px;display:flex;gap:7px;flex-wrap:wrap;align-items:center}
.pick-tier{font-size:12px;color:#8fa2bd;line-height:1.45}
.pick-hint{width:100%;font-size:12px;color:#a9bdd6;line-height:1.5;border-left:3px solid #2f4a6e;padding-left:8px}
.step-facts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;margin-top:9px}.step-fact{border-left:3px solid var(--cyan);background:#0d1624;border-radius:8px;padding:9px;font-size:13px;line-height:1.5}.step-fact.skip{border-left-color:var(--yellow)}@media(max-width:600px){.step-facts{grid-template-columns:1fr}.saved-card{grid-template-columns:1fr}}.saved-card{display:grid;grid-template-columns:1fr auto;gap:12px;align-items:center}.check-list{display:grid;gap:10px}.check-item{border:1px solid var(--line);background:var(--panel);border-radius:14px;padding:14px}.check-item.done{border-color:rgba(89,214,139,.35);background:rgba(89,214,139,.06)}.check-item.skip{border-color:rgba(247,198,92,.3);background:rgba(247,198,92,.06)}.check-head{display:grid;grid-template-columns:28px minmax(0,1fr) auto;gap:10px;align-items:start}.check-item input[type=checkbox]{width:18px;height:18px;margin-top:3px;accent-color:var(--green)}.check-item h3{margin:0 0 4px;font-size:17px}.check-item p{margin:0;color:var(--muted);font-size:14px;line-height:1.55}.check-item details{margin-top:8px}.check-item summary{cursor:pointer;color:#bcd0e8;font-size:13px;font-weight:700}.session-order{display:flex;flex-wrap:wrap;gap:6px;margin:12px 0 2px}.check-lesson{margin-top:12px;padding-top:10px;border-top:1px solid var(--line)}.check-lesson>p{margin:0 0 8px;color:#c6d3e4;font-size:15px;line-height:1.55}.check-todo{margin:6px 0 0;padding-left:18px;color:#c6d3e4;font-size:14px;line-height:1.55}.check-todo li{margin:4px 0}.bpm-tool{margin-top:12px;border:1px solid var(--line);background:#0d1624;border-radius:12px;padding:12px}.bpm-head{display:flex;flex-wrap:wrap;gap:8px;align-items:center}.bpm-head label{font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}.bpm-head input{width:110px;background:#0d1522;border:1px solid var(--line);color:var(--text);padding:9px 10px;border-radius:9px}.bpm-now{font-weight:800;color:var(--cyan)}.bpm-table{width:100%;border-collapse:collapse;margin-top:8px;font-size:13px}.bpm-table th,.bpm-table td{text-align:left;padding:6px 8px;border-bottom:1px solid var(--line)}.bpm-table th{color:var(--muted);font-size:11px;letter-spacing:.06em;text-transform:uppercase}.bpm-table td:nth-child(2){font-variant-numeric:tabular-nums;font-weight:700;color:#dbe7f6}.bpm-tool .muted{font-size:12px;color:var(--muted);margin:6px 0 0}.check-lesson .field label{font-size:12px}.ai-layout{display:grid;grid-template-columns:minmax(270px,340px) minmax(0,1fr);gap:14px;align-items:start}.ai-model-card{position:sticky;top:82px}.ai-model-name{font-size:21px;margin:5px 0}.ai-status-line{display:flex;gap:8px;align-items:center;margin:12px 0;color:#c9d7e9}.ai-status-dot{width:10px;height:10px;border-radius:50%;background:var(--muted);box-shadow:0 0 0 4px rgba(157,173,195,.1)}.ai-status-dot.ready{background:var(--green);box-shadow:0 0 0 4px rgba(89,214,139,.12)}.ai-status-dot.loading{background:var(--yellow);box-shadow:0 0 0 4px rgba(247,198,92,.12)}.ai-status-dot.error{background:var(--red);box-shadow:0 0 0 4px rgba(255,123,131,.12)}.ai-progress{height:9px;background:#0c1421;border:1px solid var(--line);border-radius:999px;overflow:hidden;margin:9px 0}.ai-progress>span{display:block;height:100%;width:0;background:linear-gradient(90deg,var(--blue),var(--cyan));transition:width .18s}.ai-tech{font-size:11px;color:#7488a5;overflow-wrap:anywhere}.ai-chat{min-height:560px;display:flex;flex-direction:column}.ai-messages{display:grid;gap:10px;min-height:260px;max-height:52vh;overflow:auto;padding:2px 4px 12px}.ai-message{border:1px solid var(--line);background:#0e1725;border-radius:13px;padding:12px 14px}.ai-message.user{margin-left:min(16%,100px);border-color:#385994;background:#152440}.ai-message.assistant{margin-right:min(8%,60px);border-left:3px solid var(--cyan)}.ai-message .ai-role{display:block;font-size:11px;letter-spacing:.08em;color:#8ca1bc;margin-bottom:5px}.ai-message-text{white-space:pre-wrap;overflow-wrap:anywhere;color:#d8e4f5;line-height:1.6}.ai-thinking{color:var(--muted);font-style:italic}.ai-empty{display:grid;place-items:center;min-height:250px;text-align:center;color:var(--muted);padding:25px}.ai-composer{border-top:1px solid var(--line);padding-top:12px;margin-top:auto}.ai-composer textarea{width:100%;min-height:94px;max-height:220px;resize:vertical;background:#0d1522;border:1px solid var(--line);border-radius:11px;color:var(--text);padding:12px}.ai-composer textarea:focus{border-color:var(--blue)}.ai-quick{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0}.ai-quick button{font-size:12px;padding:7px 9px}.ai-guard{border-left:3px solid var(--purple);background:rgba(180,140,255,.07);padding:10px 12px;border-radius:9px;font-size:13px;color:#d7c5f3;margin-top:12px}.ai-context-preview{font-size:12px;line-height:1.55;max-height:180px;overflow:auto;white-space:pre-wrap}.primary:disabled,.ghost:disabled,.icon-btn:disabled{cursor:not-allowed;opacity:.52}.toast{position:fixed;right:18px;bottom:18px;background:#24344d;color:#fff;padding:12px 16px;border-radius:10px;z-index:100;opacity:0;transform:translateY(10px);transition:.2s}.toast.show{opacity:1;transform:none}.badge.lv-simple{background:rgba(89,214,139,.12);color:#8fe6ae;border-color:rgba(89,214,139,.32)}.badge.lv-medium{background:rgba(247,198,92,.12);color:#f8d77f;border-color:rgba(247,198,92,.3)}.badge.lv-complex{background:rgba(255,123,131,.12);color:#ff9ba3;border-color:rgba(255,123,131,.3)}.badge.st-legend{background:rgba(255,209,102,.14);color:#ffd166;border-color:rgba(255,209,102,.34)}.badge.st-golden{background:rgba(255,183,77,.13);color:#ffcf8a;border-color:rgba(255,183,77,.3)}.badge.st-gem{background:rgba(50,198,212,.12);color:#8ee7ef;border-color:rgba(50,198,212,.3)}.badge.st-workhorse{background:rgba(157,173,195,.1);color:#b9c8dc;border-color:rgba(157,173,195,.26)}.badge.ch-mark{background:rgba(180,140,255,.12);color:#d8beff;border-color:rgba(180,140,255,.28)}
@media(prefers-reduced-motion:reduce){*{scroll-behavior:auto!important;transition:none!important;animation:none!important}}@media(max-width:900px){.app{grid-template-columns:1fr}.main{padding-bottom:calc(96px + env(safe-area-inset-bottom,0px))}.bottom-nav{display:grid;grid-template-columns:repeat(5,1fr);position:fixed;left:0;right:0;bottom:0;z-index:35;background:#0f1724;border-top:1px solid var(--line);padding:6px 2px calc(8px + env(safe-area-inset-bottom,0px))}.bottom-nav button{border:0;background:transparent;color:var(--muted);padding:8px 2px;font-size:10px;line-height:1.2;border-radius:8px;min-height:48px}.bottom-nav button.active{color:#fff;background:#1d2a40}.sidebar{position:fixed;left:-280px;width:260px;transition:.2s}.sidebar.open{left:0;box-shadow:var(--shadow)}.mobile-menu{display:block}.content{padding:17px 17px 8px}.topbar{padding:10px 12px}.compare-dock{bottom:calc(82px + env(safe-area-inset-bottom,0px));max-width:calc(100vw - 24px)}.toast{bottom:calc(82px + env(safe-area-inset-bottom,0px))}.shortcut{display:none}.search input{padding-right:12px}.hero{grid-template-columns:1fr;padding:18px;gap:14px}.hero h2{font-size:26px}.detail-grid{grid-template-columns:1fr}.full{grid-column:auto}.drawer{width:100%}}@media(max-width:560px){.stats{grid-template-columns:1fr 1fr}.grid{grid-template-columns:1fr}.topbar .ghost{display:none}.filters .multi-filter{max-width:none;width:100%}.mf-menu{width:100%;max-height:50vh}.drawer-body{padding:16px}.control-table{display:block;overflow:auto}.hero{padding:16px}.choice-card{padding:14px}.filters{display:grid;grid-template-columns:1fr}.filters select{width:100%;max-width:none}.toolbar button{min-height:42px}.ai-message.user,.ai-message.assistant{margin-left:0;margin-right:0}.ai-chat{min-height:440px}.ai-messages{max-height:none}}
.ai-fab{position:fixed;right:18px;bottom:18px;z-index:60;display:inline-flex;align-items:center;gap:8px;padding:12px 20px;border-radius:999px;border:1px solid var(--line);background:linear-gradient(135deg,var(--blue),var(--purple));color:#fff;font-weight:700;font-size:14px;cursor:pointer;box-shadow:var(--shadow)}
.ai-fab:hover{filter:brightness(1.1)}
.ai-fab[hidden]{display:none}
.ai-float{position:fixed;right:18px;bottom:80px;z-index:60;width:400px;max-width:calc(100vw - 24px);height:min(560px,calc(100vh - 130px));display:flex;flex-direction:column;background:var(--panel);border:1px solid var(--line);border-radius:var(--radius);box-shadow:var(--shadow);overflow:hidden}
.ai-float[hidden]{display:none}
.ai-float-head{display:flex;align-items:center;gap:8px;padding:8px 12px;border-bottom:1px solid var(--line);background:var(--panel2)}
.ai-float-head b{flex:1;font-size:14px}
.ai-float-body{flex:1;overflow:auto;padding:8px 10px}
.ai-float-body .ai-messages{min-height:0;max-height:none;height:100%}
.ai-float-foot{border-top:1px solid var(--line);padding:10px 12px;background:var(--panel2)}
.ai-float-foot textarea{width:100%;min-height:64px;resize:vertical;box-sizing:border-box}
@media(max-width:640px){.ai-float{left:8px;right:8px;width:auto;bottom:74px}}
.term{border-bottom:1px dotted #7f8ea3;cursor:help;text-decoration:none}
.glossary dl{display:grid;grid-template-columns:max-content 1fr;gap:6px 14px;margin:10px 0 0}
.glossary dt{font-weight:600}.glossary dd{margin:0;color:#9aa7b8}
.filter-chips{display:flex;flex-wrap:wrap;gap:6px;margin:-8px 0 14px}.filter-chip{cursor:pointer}.badvanced{margin:8px 0 0;border-top:1px solid var(--line);padding-top:7px}.badvanced summary{cursor:pointer;color:var(--muted);font-size:12px}.advanced-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(145px,1fr));gap:8px;margin-top:8px}.advanced-grid label{display:grid;gap:4px;font-size:11px;color:var(--muted)}.advanced-grid input,.advanced-grid select{width:100%;border:1px solid var(--line);background:#0d1522;color:var(--text);border-radius:8px;padding:7px 8px;font:inherit;font-size:12px}.filters-all{grid-template-columns:repeat(auto-fit,minmax(150px,1fr))}</style>
</head>
<body>
<div class="app"><aside class="sidebar" id="sidebar"><div class="brand"><div class="logo">PN</div><div><h1>Plugin Navigator</h1><small>Полный offline-справочник</small></div></div><nav class="nav" id="nav" aria-label="Разделы"></nav></aside><main class="main"><header class="topbar"><button class="icon-btn mobile-menu" id="menuBtn" aria-label="Открыть меню" title="Открыть меню">☰</button><div class="search"><input id="search" aria-label="Поиск плагинов, источников и задач" placeholder="Поиск: FET, plate, Pro-Q…"><span class="shortcut">Ctrl K</span></div><button class="ghost" id="updateBtn" aria-label="Обновления" title="Проверить обновления">⟳ Обновления</button><button class="ghost" id="clearBtn" aria-label="Сбросить поиск и фильтры">Сбросить</button></header><div class="content" id="content"></div></main></div><nav class="bottom-nav" id="bottomNav"></nav>
<div class="drawer-back" id="drawerBack"><div class="drawer" role="dialog" aria-modal="true" aria-label="Подробная карточка плагина"><div id="drawer"></div></div></div><div class="compare-dock" id="compareDock"><div class="compare-list" id="compareList"></div><button class="primary" id="compareOpen">Сравнить</button><button class="ghost" id="compareClear" aria-label="Очистить сравнение" title="Очистить сравнение">×</button></div><div class="toast" id="toast" role="status" aria-live="polite"></div>
<script id="db" type="application/json">__DATA__</script>
<script>__NEUTRALINO_LIB__</script>
<script>
const DB=JSON.parse(document.getElementById('db').textContent);const USER_DATA_SCHEMA=2;const plugin_names_ui=new Set(DB.plugins.map(p=>p.name));const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const safeStore={get(k,d){try{return JSON.parse(localStorage.getItem(k))??d}catch(e){return d}},set(k,v){try{localStorage.setItem(k,JSON.stringify(v));return true}catch(e){return false}}};
function asArray(v){return Array.isArray(v)?v:[]}function asRecord(v){return v&&typeof v==='object'&&!Array.isArray(v)?v:{}}function validSourceName(v){return typeof v==='string'&&DB.sources.some(s=>s.name===v)}
function normalizeBuilder(raw){return asArray(raw).map(x=>{const v=typeof x==='string'?{name:x,source:'',task:''}:asRecord(x);if(!plugin_names_ui.has(v.name)||DB.plugins.find(p=>p.name===v.name)?.standalone)return null;const source=validSourceName(v.source)?v.source:'',task=typeof v.task==='string'?v.task:'',lane=['source','insert','send','monitor'].includes(v.lane)?v.lane:defaultLane(v.name,task);return{...v,uid:typeof v.uid==='string'&&v.uid?v.uid:uid(),name:v.name,source,task,lane,bus:typeof v.bus==='string'?v.bus:'',settings:typeof v.settings==='string'?v.settings:'',sidechain:Object.keys(asRecord(v.sidechain)).length?asRecord(v.sidechain):null}}).filter(Boolean)}
function normalizeNotes(raw){const out={};for(const [name,note] of Object.entries(asRecord(raw)))if(plugin_names_ui.has(name)&&typeof note==='string')out[name]=note;return out}
function normalizeSessionChecks(raw){const out={};for(const [id,status] of Object.entries(asRecord(raw)))if(['done','skip'].includes(status))out[id]=status;return out}
function normalizeSavedChains(raw){return asArray(raw).map(c=>{c=asRecord(c);const builder=normalizeBuilder(c.builder);if(!builder.length)return null;const created=typeof c.created==='string'&&!Number.isNaN(Date.parse(c.created))?c.created:new Date().toISOString();return{id:typeof c.id==='string'&&c.id?c.id:uid(),name:typeof c.name==='string'&&c.name.trim()?c.name.trim():'Импортированная цепочка',source:validSourceName(c.source)?c.source:(builder.find(x=>x.source)?.source||''),builder,created}}).filter(Boolean)}
const savedBuilder=normalizeBuilder(safeStore.get('pn-builder',[])),savedContext=asRecord(safeStore.get('pn-builder-context',{})),inferredSource=savedBuilder.find(x=>validSourceName(x.source))?.source||'',builderSource=validSourceName(savedContext.source)?savedContext.source:inferredSource,builderPreset=typeof savedContext.preset==='string'&&DB.chains.some(c=>c.id===savedContext.preset)?savedContext.preset:'';
function normalizeAiMessages(arr){const list=Array.isArray(arr)?arr:[];for(const m of list){if(m&&!Array.isArray(m.actions)&&m.action&&typeof m.action==='object'){m.actions=[m.action];m.actionStates=[m.actionState==='applied'||m.actionState==='dismissed'?m.actionState:'pending'];delete m.action;delete m.actionState}if(m&&Array.isArray(m.actions)&&!Array.isArray(m.actionStates))m.actionStates=m.actions.map(()=>'pending')}return list.filter(m=>m&&typeof m==='object')}
function normalizeAiProfile(p){const o=p&&typeof p==='object'?p:{};return{daw:String(o.daw||'').slice(0,60),genre:String(o.genre||'').slice(0,120),level:['новичок','продвинутый','профи'].includes(o.level)?o.level:'',prefs:String(o.prefs||'').slice(0,400)}}
const state={view:'dashboard',query:'',category:'',family:'',developer:[],source:'',priority:'',levelFilter:[],statusFilter:[],charFilter:[],multiOpen:'',action:'',glossaryQuery:'',guideQuery:'',guideLevel:'',guideTopic:'',guideId:'',guidesRead:new Set(asArray(safeStore.get('pn-guides-read',[]))),favorites:new Set(asArray(safeStore.get('pn-favorites',[])).filter(n=>plugin_names_ui.has(n))),owned:new Set(asArray(safeStore.get('pn-owned',[])).filter(n=>plugin_names_ui.has(n))),ownedOnly:false,ownedImportOpen:false,scanOpen:false,simpleAddOpen:false,picker:null,aiCatalogFilter:null,scanFiles:asArray(safeStore.get('pn-scan',[])).filter(x=>x&&typeof x.name==='string'&&typeof x.ext==='string'&&x.name.length>1),notes:normalizeNotes(safeStore.get('pn-notes',{})),compare:[],builder:savedBuilder,wizardStep:1,wizardGroup:'',wizardSource:'',wizardPreset:'',wizardSwaps:{},catalogLimit:24,expandedChains:new Set(),chainAxis:'',orderHelpOpen:false,savedChains:normalizeSavedChains(safeStore.get('pn-saved-chains',[])),builderSource,builderTask:'',builderPlugin:'',builderPreset,skeletonVariant:['min','normal','character'].includes(safeStore.get('pn-skeleton-variant','normal'))?safeStore.get('pn-skeleton-variant','normal'):'normal',skeletonWhy:false,detail:null,tab:'quick',sessionChecks:normalizeSessionChecks(safeStore.get('pn-session-checks',{})),sessionBpm:clampBpm(Number(safeStore.get('pn-session-bpm',0))),sessionLead:validSourceName(safeStore.get('pn-session-lead',''))?safeStore.get('pn-session-lead',''):'',panStyle:['universal','rock','metal','pop','hiphop','electronic','jazz','latin','country','speech'].includes(safeStore.get('pn-pan-style','universal'))?safeStore.get('pn-pan-style','universal'):'universal',panView:safeStore.get('pn-pan-view','audience')==='drummer'?'drummer':'audience',panGtr:[2,3,4].includes(Number(safeStore.get('pn-pan-gtr',2)))?Number(safeStore.get('pn-pan-gtr',2)):2,panHideOff:safeStore.get('pn-pan-hide-off',false)===true,imagerMode:['off','natural','wide','extra'].includes(safeStore.get('pn-imager-mode','natural'))?safeStore.get('pn-imager-mode','natural'):'natural',aiStatus:'idle',aiProgress:0,aiProgressText:'Проверка локального ИИ',aiTechnicalText:'',aiCached:null,aiError:'',aiMessages:normalizeAiMessages(safeStore.get('pn-ai-chat',[])),aiGenerating:false,aiFreeMode:safeStore.get('pn-ai-free',false)===true,aiLength:['short','normal','detailed','auto'].includes(safeStore.get('pn-ai-length','normal'))?safeStore.get('pn-ai-length','normal'):'normal',aiCtx:Number(safeStore.get('pn-ai-ctx',8192))===16384?16384:8192,aiProfile:normalizeAiProfile(safeStore.get('pn-ai-profile',{})),aiMemory:String(safeStore.get('pn-ai-memory','')||'').slice(0,4000),aiPromptOverride:String(safeStore.get('pn-ai-prompt','')||'')||null,sessionLog:[],aiStopRequested:false,aiPanelOpen:false,aiBackend:['ollama','groq','gemini'].includes(safeStore.get('pn-ai-backend','webllm'))?safeStore.get('pn-ai-backend','webllm'):'webllm',aiOllamaUrl:'http://127.0.0.1:11434',aiOllamaModel:String(safeStore.get('pn-ai-ollama-model','')||''),aiOllamaModels:[],aiOllamaOnline:false,aiOllamaTried:false,aiGroqKey:String(safeStore.get('pn-ai-groq-key','')||''),aiGroqModel:String(safeStore.get('pn-ai-groq-model','')||'openai/gpt-oss-120b'),aiGroqModels:[],aiGroqOnline:false,aiGroqTried:false,aiGeminiKey:String(safeStore.get('pn-ai-gemini-key','')||''),aiGeminiModel:String(safeStore.get('pn-ai-gemini-model','')||'gemini-3.5-flash-lite'),aiGeminiModels:[],aiGeminiAll:[],aiGeminiOnline:false,aiGeminiTried:false,aiGeminiShowAll:false,aiGeminiFreeTier:null,aiPulling:false,aiPullName:'',aiPullProgress:0,aiPullStatus:''};if(state.aiBackend==='groq'&&safeStore.get('pn-ai-length',null)===null)state.aiLength='auto';
let drawerReturnFocus=null;
const AI_MODEL_ID='Qwen3.5-2B-q4f16_1-MLC',AI_MODEL_LABEL='Qwen3.5 2B Q4',AI_RUNTIME_VERSION='0.2.84';let aiModule=null,aiEngine=null,aiWorker=null,aiStatusChecked=false,aiLoadPromise=null;
const categories=[...new Set(DB.plugins.map(p=>p.category))].sort(),developers=[...new Set(DB.plugins.map(p=>p.developer))].sort((a,b)=>a.localeCompare(b,'ru'));const sourceNames=DB.sources.map(s=>s.name);
const CATEGORY_META={
'Cleanup и restoration':{label:'Очистка и реставрация',desc:'Шумоподавление, de-essing, de-harsh, коррекция нот, breaths и проблем помещения.'},
'Creative FX и sound design':{label:'Creative FX и саунд-дизайн',desc:'Необычные, гранулярные, спектральные, cinematic и экспериментальные эффекты.'},
'Delay':{label:'Задержки',desc:'Slap, echo, rhythmic repeats, multi-tap и creative delay-эффекты.'},
'Dynamics':{label:'Динамическая обработка',desc:'Компрессоры, gate, riders, transient shaping, multiband, clipping и limiting.'},
'EQ и tone shaping':{label:'EQ и формирование тона',desc:'Чистые и характерные эквалайзеры, фильтры, resonators и broad tonal correction.'},
'Guitar и bass rigs':{label:'Гитарные и басовые риги',desc:'Усилители, кабинеты, IR, педали, bass DI и специализированные amp suites.'},
'Instruments':{label:'Виртуальные инструменты',desc:'Синтезаторы и генераторы исходного музыкального сигнала.'},
'Low-end processing':{label:'Низ и фундамент',desc:'Обработка kick, bass, 808 и sub: фундамент, гармоники, body и переводимость.'},
'Metering и utility':{label:'Анализ и утилиты',desc:'Референсы, loudness, spectrum, mono, translation и организация сессии.'},
'Modulation и stereo':{label:'Модуляция и стерео',desc:'Doubling, widening, chorus, flanger, phaser, autopan, M/S и phase control.'},
'Reverb':{label:'Реверберация',desc:'Rooms, halls, plates, chambers, convolution и creative пространственные эффекты.'},
'Saturation и color':{label:'Сатурация и окраска',desc:'Tube, transformer, tape, cassette, distortion, fuzz и harmonic enhancement.'},
'Channel strips и macros':{label:'Канальные линейки и макро-цепочки',desc:'Console strips, vocal/drum processors, source macros, bus и mastering finishers.'}
};
function catLabel(cat){return CATEGORY_META[cat]?.label||cat}function catDesc(cat){return CATEGORY_META[cat]?.desc||''}
const categoryOrder=['Cleanup и restoration','EQ и tone shaping','Dynamics','Low-end processing','Saturation и color','Channel strips и macros','Delay','Reverb','Modulation и stereo','Guitar и bass rigs','Creative FX и sound design','Instruments','Metering и utility'];categories.sort((a,b)=>categoryOrder.indexOf(a)-categoryOrder.indexOf(b));
const sourceGroups=[...new Set(DB.sources.map(s=>s.group))];
function svcCount(){return DB.plugins.filter(p=>!p.uses.length&&!p.anySource).length}
function srcFilterLabel(x){return x==='__any__'?'Любой источник — универсальные':x==='__none__'?'Служебные и многоканальные · '+svcCount():srcRu(x)}
function sourceFilterOptions(sel=''){return sourceOptions(sel)+`<optgroup label="Особые"><option value="__any__" ${sel==='__any__'?'selected':''}>Любой источник — универсальные</option><option value="__none__" ${sel==='__none__'?'selected':''}>Служебные и многоканальные · ${svcCount()}</option></optgroup>`}
function sourceOptions(selected=''){return sourceGroups.map(group=>`<optgroup label="${esc(group)}">${DB.sources.filter(s=>s.group===group).map(s=>`<option value="${esc(s.name)}" ${selected===s.name?'selected':''}>${esc(srcRu(s.name))}</option>`).join('')}</optgroup>`).join('')}
const GLOSSARY=[
['Noise','Фоновый шум','Шипение, гул, электрический или комнатный шум, который не относится к полезному сигналу.','Исправление'],['De-essing','Удаление сибилянтов','Уменьшение резких «с», «ш» и «ц» без общего затемнения вокала.','Исправление'],['De-harsh','Смягчение резкости','Динамическое уменьшение неприятной верхней середины и колких частот.','Исправление'],['Pitch correction','Коррекция нот','Исправление неточно спетой или сыгранной высоты звука.','Исправление'],['Phase alignment','Фазовое согласование','Совмещение микрофонов или слоёв по polarity, времени и фазе.','Исправление'],['Gate','Шумовой затвор','Ослабляет сигнал ниже порога, например bleed между ударами барабана.','Исправление'],['Expander','Экспандер','Мягче gate увеличивает разницу между полезным сигналом и тихим фоном.','Исправление'],
['Clean EQ','Чистый эквалайзер','Меняет частотный баланс с минимальной окраской.','EQ'],['Dynamic EQ','Динамический эквалайзер','Меняет выбранную частоту только тогда, когда она становится проблемной.','EQ'],['API-style EQ','API-подобный EQ','Напористая середина, punch и proportional-Q поведение.','EQ'],['Neve-style EQ','Neve-подобный EQ','Плотный, тёплый тон и выразительная середина.','EQ'],['Pultec-style EQ','Pultec-подобный EQ','Широкие музыкальные кривые и характерный одновременный boost/cut.','EQ'],['Filter','Фильтр','Пропускает или удаляет выбранную часть спектра.','EQ'],['Low-end EQ','EQ низких частот','Специализированная обработка фундамента бочки, баса и 808.','EQ'],['Frequency','Частота','Определяет, какую часть спектра обрабатывает параметр.','EQ'],['Gain','Усиление','Количество boost или cut, обычно измеряется в dB.','EQ'],['Q','Добротность','Определяет ширину полосы EQ: выше Q — уже воздействие.','EQ'],['Bandwidth','Ширина полосы','Диапазон частот вокруг выбранного центра.','EQ'],['HPF','Фильтр высоких частот','High-Pass Filter: пропускает верх и срезает низ.','EQ'],['LPF','Фильтр низких частот','Low-Pass Filter: пропускает низ и срезает верх.','EQ'],['Bell','Колоколообразная полоса','Поднимает или опускает область вокруг центральной частоты.','EQ'],['Shelf','Полочный фильтр','Меняет все частоты выше или ниже выбранной точки.','EQ'],
['Compression','Компрессия','Уменьшение разницы между громкими и тихими частями.','Динамика'],['FET compressor','Быстрый FET-компрессор','Напористая и быстрая компрессия для вокала, барабанов и баса.','Динамика'],['Opto compressor','Оптический компрессор','Плавное музыкальное выравнивание с мягкой реакцией.','Динамика'],['VCA compressor','VCA-компрессор','Точный punch и glue, особенно на группах и mix bus.','Динамика'],['Vari-mu compressor','Ламповый vari-mu','Плавная ламповая компрессия и округление.','Динамика'],['Multiband compression','Многополосная компрессия','Отдельно контролирует динамику нескольких частотных диапазонов.','Динамика'],['Rider','Автоматический фейдер','Автоматически двигает громкость вместо обычной компрессии.','Динамика'],['Transient','Транзиент','Короткое начало звука, определяющее атаку и punch.','Динамика'],['Threshold','Порог','Уровень, после которого начинается обработка.','Динамика'],['Ratio','Степень сжатия','Показывает, насколько сильно сигнал выше порога будет сжат.','Динамика'],['Attack','Атака','Как быстро compressor, gate или envelope-процессор реагирует на звук.','Динамика'],['Release','Восстановление','Как быстро обработка перестаёт действовать.','Динамика'],['Knee','Плавность порога','Определяет, резко или постепенно включается компрессия.','Динамика'],['Range','Диапазон действия','Ограничивает максимальную величину обработки.','Динамика'],['Hold','Удержание','Минимальное время, в течение которого gate остаётся открытым.','Динамика'],['Sidechain','Внешнее управление','Другой сигнал или фильтр управляет срабатыванием processing.','Динамика'],['Lookahead','Предпросмотр пиков','Плагин задерживает сигнал, чтобы заранее заметить пик.','Динамика'],['Makeup Gain','Компенсация громкости','Возвращает уровень после компрессии.','Динамика'],
['Saturation','Сатурация','Добавляет гармоники, плотность и лёгкий перегруз.','Окраска'],['Tube','Ламповый характер','Мягкие гармоники, округление и ощущение теплоты.','Окраска'],['Transformer','Трансформаторный характер','Вес, плотность и выразительная середина.','Окраска'],['Tape','Магнитная лента','Сглаживает пики и добавляет плотность, мягкость и tape compression.','Окраска'],['Cassette','Кассетный звук','Lo-fi грязь, drift, шум и нестабильность.','Окраска'],['Distortion','Искажение','Выраженное нелинейное изменение и перегруз сигнала.','Окраска'],['Overdrive','Музыкальный перегруз','Более плавный и управляемый перегруз, чем distortion.','Окраска'],['Fuzz','Фузз','Грубое насыщенное и часто разрушительное искажение.','Окраска'],['Harmonic enhancer','Гармонический энхансер','Добавляет воспринимаемую яркость и присутствие через гармоники.','Окраска'],['Drive','Степень перегруза','Уровень, подаваемый в saturation, distortion или amp stage.','Окраска'],['Bias','Смещение','Меняет симметрию и характер tape/tube saturation.','Окраска'],['Flux','Магнитный поток','Уровень на ленте, влияющий на saturation и compression.','Окраска'],['Wow / Flutter','Нестабильность ленты','Медленные и быстрые колебания высоты тона.','Окраска'],['Oversampling','Внутреннее повышение частоты','Уменьшает aliasing, но увеличивает нагрузку на CPU.','Окраска'],
['Delay','Задержка','Создаёт одно или несколько повторений сигнала.','Пространство'],['Reverb','Реверберация','Создаёт ощущение помещения или искусственного пространства.','Пространство'],['Doubling','Удвоение','Имитирует второе исполнение через небольшие pitch/time различия.','Пространство'],['Widening','Расширение стерео','Увеличивает воспринимаемую ширину сигнала.','Пространство'],['Modulation','Модуляция','Периодически изменяет громкость, высоту, фазу или панораму.','Пространство'],['Chorus','Хорус','Несколько слегка расстроенных и задержанных копий.','Пространство'],['Flanger','Флэнжер','Движущийся металлический comb-filter эффект.','Пространство'],['Phaser','Фэйзер','Создаёт движущиеся фазовые провалы в спектре.','Пространство'],['Tremolo','Тремоло','Периодически изменяет громкость.','Пространство'],['Auto-pan','Автопанорама','Автоматически двигает звук между левым и правым каналами.','Пространство'],['Pre-delay','Предзадержка reverb','Время между dry signal и началом реверберации.','Пространство'],['Decay','Длина хвоста','Время затухания reverb или низкочастотного резонанса.','Пространство'],['Damping','Затухание высоких','Определяет, насколько быстро верх исчезает в reverb.','Пространство'],['Feedback','Обратная связь','Количество delay/effect, возвращаемое на вход.','Пространство'],['Dry / Wet','Исходный / обработанный','Соотношение необработанного и обработанного сигнала.','Пространство'],
['Channel strip','Канальная линейка','Preamp, filters, EQ и dynamics в одном плагине.','Цепочки'],['Vocal chain','Вокальная цепочка','Комплексная обработка вокала в одном workflow.','Цепочки'],['Drum macro','Макро для барабанов','Одна панель управляет несколькими drum-процессами.','Цепочки'],['Bus finisher','Финишер группы','Комплексно обрабатывает bus или stem.','Цепочки'],['Macro control','Макро-регулятор','Одна ручка одновременно меняет несколько внутренних параметров.','Цепочки'],
['Clipper','Клиппер','Контролируемо срезает самые короткие пики.','Финиш'],['Limiter','Лимитер','Не позволяет сигналу превысить установленный потолок.','Финиш'],['Brickwall limiter','Жёсткий лимитер','Максимально строго ограничивает выходной уровень.','Финиш'],['Maximizer','Максимайзер','Повышает воспринимаемую громкость с контролем пиков.','Финиш'],['Ceiling','Выходной потолок','Максимальный разрешённый уровень после limiter.','Финиш'],['True Peak','Истинный пик','Учитывает межсемпловые пики при воспроизведении и кодировании.','Финиш'],['LUFS','Воспринимаемая громкость','Стандарт измерения loudness во времени.','Финиш'],
['Metering','Измерение сигнала','Показывает уровни, динамику, спектр и stereo без обязательного изменения звука.','Контроль'],['Reference','Референс','Профессиональная композиция для сравнения баланса и громкости.','Контроль'],['Mono check','Проверка в моно','Показывает, что произойдёт при сведении L/R в один канал.','Контроль'],['Phase correlation','Фазовая корреляция','Показывает совместимость левого и правого каналов.','Контроль'],['Translation','Переводимость','Насколько хорошо микс звучит на разных устройствах.','Контроль'],['Spectrum analyzer','Анализатор спектра','Показывает распределение энергии по частотам.','Контроль'],['RMS','Средний уровень','Приближённо показывает среднюю энергию сигнала.','Контроль'],['M/S','Mid / Side','Раздельная работа с центром и боковой составляющей stereo.','Контроль'],['Stereo Link','Связь каналов','Определяет, насколько одинаково processing реагирует на L/R.','Контроль'],['Input','Вход','Уровень сигнала до обработки.','Общее'],['Output','Выход','Уровень сигнала после обработки.','Общее'],['Mix','Смешивание','Соотношение dry и processed signal.','Общее'],['Bus','Шина','Общий канал, на который направляют несколько tracks или sends.','Маршрутизация'],['Stem','Группа/стем','Сведённая группа инструментов, например drums, guitars или vocals.','Маршрутизация'],['Send','Посыл','Отдельная копия сигнала, направляемая на эффект или sidechain.','Маршрутизация'],['Return','Возврат эффекта','Канал, на который возвращается обработанный send-сигнал.','Маршрутизация'],['Insert','Последовательная вставка','Плагин, через который проходит весь сигнал дорожки.','Маршрутизация'],['Headroom','Запас по уровню','Расстояние между текущими пиками и цифровым потолком.','Уровень'],['Gain staging','Распределение уровней','Настройка входных и выходных уровней между stages.','Уровень'],['Clip gain','Уровень клипа','Изменение громкости фрагмента до insert processing.','Уровень'],['Bleed','Проникновение микрофонов','Сигнал соседних инструментов, попавший в микрофон.','Исправление'],['Rumble','Низкочастотный гул','Ненужный инфраниз от помещения, стойки, транспорта или микрофона.','Исправление'],['Sibilance','Сибилянты','Резкие свистящие согласные в вокале.','Исправление'],['Harshness','Резкость','Утомительная или колкая верхняя середина.','Исправление'],['Punch','Ударность','Ощущение сильной и читаемой атаки.','Характер'],['Body','Тело звука','Основная масса и нижняя середина источника.','Характер'],['Air','Воздух','Очень высокие частоты, создающие открытость и лёгкость.','Характер'],['Mud','Муть','Скопление низкой середины, ухудшающее разборчивость.','Характер'],['Boxiness','Коробочность','Глухой резонанс в нижней/средней области.','Характер'],['Glue','Склейка','Ощущение, что элементы группы звучат как единое целое.','Динамика'],['Character','Характер','Слышимая окраска или индивидуальный почерк обработки.','Общее'],['Workflow','Рабочий процесс','Последовательность действий и организация работы.','Общее'],['Preset','Пресет','Сохранённая стартовая настройка или структура цепочки.','Общее'],['Parallel processing','Параллельная обработка','Смешивание dry-сигнала с отдельно обработанной копией.','Маршрутизация'],['Serial compression','Последовательная компрессия','Несколько компрессоров подряд, каждый выполняет небольшую задачу.','Динамика'],['Ducking','Приглушение','Автоматическое уменьшение одного сигнала при появлении другого.','Динамика'],['Crossover','Раздел полос','Частота, на которой multiband processor делит спектр.','Динамика'],['Latency','Задержка обработки','Время, добавляемое плагином из-за lookahead, oversampling или анализа.','Техника'],['Aliasing','Цифровые артефакты','Неестественные частоты от нелинейной цифровой обработки.','Техника'],['Polarity','Полярность','Направление формы волны; инверсия меняет сложение сигналов.','Техника'],['Correlation','Корреляция','Степень сходства левого и правого каналов и их mono-совместимость.','Техника'],['Вход ключа','Управляющий вход','Sidechain-вход, который запускает compressor, gate или dynamic EQ.','Маршрутизация']
].map(([term,ru,desc,group])=>({term,ru,desc,group}));
const glossaryMap=new Map(GLOSSARY.map(g=>[g.term.toLocaleLowerCase('ru'),g]));
const actionDefs=[
{id:'fix',title:'Исправить',desc:'Устранить шум, резкость, неточные ноты, phase-проблемы и bleed.',terms:['Noise','De-essing','De-harsh','Pitch correction','Phase alignment','Gate']},
{id:'tone',title:'Сформировать тон',desc:'Сделать звук светлее, темнее, плотнее или лучше разместить в миксе.',terms:['Clean EQ','Dynamic EQ','API-style EQ','Neve-style EQ','Pultec-style EQ','Filter','Low-end EQ']},
{id:'dynamics',title:'Контролировать динамику',desc:'Управлять громкостью, атакой, плотностью и движением сигнала.',terms:['FET compressor','Opto compressor','VCA compressor','Vari-mu compressor','Multiband compression','Rider','Transient']},
{id:'color',title:'Добавить характер',desc:'Добавить гармоники, плотность, теплоту, перегруз или lo-fi фактуру.',terms:['Saturation','Tube','Transformer','Tape','Distortion','Fuzz']},
{id:'space',title:'Пространство и движение',desc:'Добавить глубину, ширину, повторения и изменение во времени.',terms:['Delay','Reverb','Doubling','Widening','Modulation']},
{id:'chains',title:'Готовые цепочки',desc:'Использовать комплексную обработку без сборки большого количества отдельных окон.',terms:['Channel strip','Vocal chain','Drum macro','Bus finisher','Macro control']},
{id:'finish',title:'Громкость и финиш',desc:'Контролировать пики, loudness и подготовить итоговый сигнал.',terms:['Clipper','Limiter','Maximizer','True Peak','LUFS']},
{id:'check',title:'Проверить',desc:'Оценить техническое состояние, баланс и переводимость микса.',terms:['Metering','Reference','Mono check','Phase correlation','Translation']}
];
function pluginActions(p){const out=[],c=p.category,f=p.family;if(c==='Cleanup и restoration'||f.includes('Gate')||f.includes('Phase и time'))out.push('fix');if(c==='EQ и tone shaping'||c==='Low-end processing'||c==='Instruments')out.push('tone');if(c==='Dynamics'&&!['Clippers','Brickwall limiters','Multiband maximizers','Gate и expander'].includes(f))out.push('dynamics');if(c==='Saturation и color'||c==='Guitar и bass rigs')out.push('color');if(['Delay','Reverb'].includes(c)||(c==='Modulation и stereo'&&!f.includes('M/S')&&!f.includes('Phase'))||c==='Creative FX и sound design')out.push('space');if(c==='Channel strips и macros')out.push('chains');if(['Clippers','Brickwall limiters','Multiband maximizers'].includes(f)||f==='Bus и mastering finishers')out.push('finish');if(c==='Metering и utility'||f.includes('M/S'))out.push('check');return [...new Set(out)]}
function glossaryHint(label){const low=String(label).toLocaleLowerCase('ru');return GLOSSARY.find(g=>low.includes(g.term.toLocaleLowerCase('ru')))||null}
function termChip(term){const g=glossaryMap.get(term.toLocaleLowerCase('ru'));return g?`<span class="term" tabindex="0" aria-label="${esc(g.term+': '+g.ru+'. '+g.desc)}" data-tip="${esc(g.ru+': '+g.desc)}">${esc(g.term)} · ${esc(g.ru)}</span>`:`<span class="badge">${esc(term)}</span>`}
function controlLabel(name){const g=glossaryHint(name);return g?`<span class="term" tabindex="0" aria-label="${esc(g.term+': '+g.ru+'. '+g.desc)}" data-tip="${esc(g.ru+': '+g.desc)}">${esc(name)} · ${esc(g.ru)}</span>`:`<b>${esc(name)}</b>`}
const stageHelp={'Gain staging / уровни':'выставить уровни до обработки','Тюнинг / pitch':'исправить высоту и время нот','Шумодав / denoise':'убрать шум, комнату и дыхание','Фаза / стерео':'согласование слоёв и stereo','Gate / expander':'ослабление шума и bleed','Убрать резкость / de-harsh':'убрать жёсткость и «песок»','EQ / тон':'изменение частотного баланса','Amp / cabinet / pedal':'усилитель, кабинет или педаль','Channel strip / macro':'готовая комплексная обработка','Компрессия / уровень':'контроль громкости и punch','Параллельная компрессия / parallel':'плотность на отдельной ветке','Транзиенты':'изменение атаки и хвоста','Де-эссер / sibilance':'укрощение шипящих','Низ / фундамент':'обработка kick, bass и sub','Сатурация / цвет':'гармоники, плотность и перегруз','Модуляция / ширина':'движение и stereo width','Delay / echo':'повторения сигнала','Reverb / пространство':'помещение и глубина','Creative FX':'специальные эффекты','Limiter / clipper':'срезание и ограничение пиков','Dither / экспорт':'подготовка к 16 битам','Контроль / анализ':'измерение без печати в export'};
const BUILDER_EXPLAIN=__BUILDER_EXPLAIN__;
function stageExplain(task){return (BUILDER_EXPLAIN.stages||{})[task]||null}
function stageNote(task,source){const s=(BUILDER_EXPLAIN.sources||{})[source];return (s&&s[task])||''}
function tierExplain(label){return (BUILDER_EXPLAIN.tiers||{})[label]||''}
function stageExplainHTML(task,source,compact){const e=stageExplain(task),note=stageNote(task,source);if(!e)return '';return `<div class="stage-explain"><div class="stage-head"><b>${esc(taskRu(task))}</b>${source?`<span class="badge">${esc(srcRu(source))}</span>`:''}</div><p><b>Зачем этот этап:</b> ${esc(e.what)}</p>${compact?'':`<p><b>Когда нужен:</b> ${esc(e.when)}</p>`}${note?`<p class="stage-note"><b>У этого источника:</b> ${esc(note)}</p>`:''}<p><b>На что смотреть:</b> ${esc(e.listen)}</p><p class="stage-mistake"><b>Типичная ошибка:</b> ${esc(e.mistake)}</p></div>`}
function stageExplainFor(task,source){const e=stageExplain(task);if(!e)return '';const note=stageNote(task,source);return `${esc(e.what)}${note?' '+esc(note):''} Слушать: ${esc(e.listen)} Типичная ошибка: ${esc(e.mistake)}`}
function esc(v=''){return String(v).replace(/[&<>"']/g,m=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#039;'}[m]))}
function plural(n,one,few,many){const a=Math.abs(n)%100,b=a%10;return n+' '+(a>=11&&a<=14?many:b===1?one:(b>=2&&b<=4?few:many))}
const FAMILY_RU={'Console channel strips':'Консольные channel strips','Instrument-specific macros':'Макросы под инструмент','Vocal chains':'Вокальные цепочки','De-essers':'Де-эссеры','Pitch correction':'Коррекция высоты','Brickwall limiters':'Brickwall-лимитеры','Broadband transient shaping':'Широкополосный транзиент-шейпинг','Clippers':'Клипперы','Frequency-dependent transient shaping':'Частотно-зависимый транзиент-шейпинг','Multiband maximizers':'Многополосные максимизаторы','Precision mastering compression':'Точная mastering-компрессия','Synthesizers':'Синтезаторы','Algorithmic reverbs':'Алгоритмические ревербераторы','Harmonic enhancers':'Гармонические энхансеры','Tape machine':'Ленточные машины'};
function famRu(f){return FAMILY_RU[f]||f}
const SRC_RU={'Toms':'Томы','Hi-hat / Cymbals':'Хэт и тарелки','Percussion':'Перкуссия','Overheads':'Оверхед-микрофоны','Room Microphones':'Комнатные микрофоны','Drum Loop':'Барабанный луп','Drum Bus':'Барабанная шина','Bass Guitar':'Бас-гитара','Synth Bass':'Синт-бас','808 / Sub Bass':'808 / саб-бас','Bass Bus':'Басовая шина','Lead Vocal':'Лид-вокал','Backing Vocals':'Бэк-вокал','Vocal Bus':'Вокальная шина','Speech / Podcast / Dialog':'Речь, подкаст, диалог','Electric Guitar':'Электрогитара','Acoustic Guitar':'Акустическая гитара','Guitar Bus':'Гитарная шина','Acoustic Piano':'Акустическое фортепиано','Electric Piano / Keys / Organ':'Электропиано, клавиши, орган','Synth Lead / Pluck / Arp':'Синт-лид, плак, арп','Pads / Textures':'Пэды и текстуры','Synth / Keys Bus':'Синт- и клавишная шина','Strings':'Струнные','Brass / Woodwinds':'Медные и деревянные духовые','Full Orchestral Ensemble':'Полный оркестр','Samples / Loops':'Сэмплы и лупы','FX / Transitions / Sound Design':'FX, переходы, саунд-дизайн','Instrument Stem':'Инструментальный стем','Mix Bus / Stereo Bus':'Mix-bus / стерео-шина','Premaster / Mastering':'Премастер / мастеринг'};
const SRC_KEYS=Object.keys(SRC_RU).sort((a,b)=>b.length-a.length);
function srcRu(n){return SRC_RU[n]||n}
const TASK_RU={'Gain staging / уровни':'Выставить уровни (gain staging)','Тюнинг / pitch':'Тюнинг и высота','Шумодав / denoise':'Шумодав и чистка','Убрать резкость / de-harsh':'Убрать резкость','Параллельная компрессия / parallel':'Параллельная компрессия','Де-эссер / sibilance':'Де-эссер (шипящие)','Dither / экспорт':'Dither при экспорте','EQ / тон':'EQ и тон','Фаза / стерео':'Фаза и стерео','Gate / expander':'Гейт и экспандер','Channel strip / macro':'Канальная линейка и макрос','Компрессия / уровень':'Компрессия и уровень','Транзиенты':'Транзиенты','Низ / фундамент':'Низ и фундамент','Сатурация / цвет':'Сатурация и окраска','Amp / cabinet / pedal':'Усилитель, кабинет, педаль','Модуляция / ширина':'Модуляция и ширина','Delay / echo':'Дилей и эхо','Reverb / пространство':'Реверб и пространство','Creative FX':'Творческие FX','Limiter / clipper':'Лимитер и клиппер','Контроль / анализ':'Контроль и анализ'};
function taskRu(t){return TASK_RU[t]||t}
const PLUGIN_FREE_STAGES=new Set(['Gain staging / уровни']);
function stageNeedsPlugin(task){return !PLUGIN_FREE_STAGES.has(task)}
function stageDawInfo(task){const e=stageExplain(task);return (e&&e.daw)||null}
function stageDawBadge(task){const d=stageDawInfo(task);return d?`<span class="badge unique">${esc(d.badge||'Плагины не нужны')}</span>`:''}
function stageDawInfoHTML(task,opts={}){const d=stageDawInfo(task);if(!d)return'';const compact=!!opts.compact,manual=typeof opts.index==='number'?`<button class="ghost daw-manual" data-skeleton-add="${opts.index}">＋ Плагин вручную (необязательно)</button>`:'';return `<div class="daw-note ${compact?'compact':''}"><div class="daw-note-head"><b>${esc(d.lead||'Плагин не нужен — делается в DAW')}</b><span class="badge unique">${esc(d.badge||'Плагины не нужны')}</span></div><p>${esc(d.why||'')}</p>${compact?'':`<ol class="daw-steps">${(d.steps||[]).map(x=>`<li>${esc(x)}</li>`).join('')}</ol>`}<p class="daw-check"><b>Проверка:</b> ${esc(d.check||'')}</p><p class="daw-manual-note">${esc(d.manual||'')}</p>${manual}</div>`}
function titleRu(t){let s=String(t||'');for(const k of SRC_KEYS){if(s.includes(k))s=s.split(k).join(SRC_RU[k])}return s}
function statusRu(s){const m={'PS':'Карта по конкретному продукту','PI':'Карта по данным производителя','PD':'Карта по документации','FL':'Модель уровня семейства','Product-informed curated map':'Карта по данным производителя','Product-specific curated map':'Карта по конкретному продукту','Documented parameter map':'Карта по документации','Family-level control model':'Модель уровня семейства','Family-level':'Уровень семейства','Product-specific':'По конкретному продукту','Official link':'Ссылка на официальный источник','Curated starting point (family-informed)':'Проверенная стартовая точка по описанию семейства','Curated starting point (documented parameters)':'Проверенная стартовая точка по документации','Curated family-level adaptation':'Проверенная адаптация под семейство','Family-level starting point':'Стартовая точка по описанию семейства','Curated preset occurrence':'Встречается в проверенных пресетах','Curated starting point':'Проверенная стартовая точка','Occurrence-based':'По встречаемости в пресетах','Curated':'Проверено вручную'};return m[s]||s}
function badgePriority(p){if(p.includes('Основной'))return'main';if(p.includes('Быстрый'))return'fast';if(p.includes('Уник'))return'unique';return''}
function toast(msg){const t=$('#toast');t.textContent=msg;t.classList.add('show');setTimeout(()=>t.classList.remove('show'),1800)}
function navGroups(){return [
{title:'',items:[['dashboard','⌂','Главная']]},
{title:'Основы',items:[['guides','▤','Основы сведения']]},
{title:'Подготовка',items:[['session','✓','Сессия'],['mixorder','≡','Порядок сведения'],['wizard','◎','Подобрать цепочку']]},
{title:'Каталог',items:[['plugins','◫','Каталог'],['sources','◉','Источники'],['families','▦','Семейства'],['actions','◆','Что сделать']]},
{title:'Цепи',items:[['builder','＋','Конструктор'],['chains','⇢','Готовые'],['saved','▤','Мои цепочки']]},
{title:'Помощник',items:[['ai','✦','Локальный ИИ'],['compare','⇄','Сравнение'],['glossary','?','Словарь'],['favorites','★','Избранное']]}
]}
function nav(){$('#nav').innerHTML=navGroups().map(g=>{const buttons=g.items.map(([v,i,l])=>`<button data-view="${v}" class="${state.view===v?'active':''}" ${state.view===v?'aria-current="page"':''}>${i}&nbsp;&nbsp;${l}</button>`).join('');return `<div class="nav-group">${g.title?`<div class="side-title">${esc(g.title)}</div>`:''}${buttons}</div>`}).join('');const bottom=[['dashboard','⌂','Главная'],['wizard','◎','Подбор'],['builder','＋','Цепочка'],['plugins','◫','Каталог'],['more','⋯','Ещё']];$('#bottomNav').innerHTML=bottom.map(([v,i,l])=>`<button data-view="${v}" class="${state.view===v?'active':''}" ${state.view===v?'aria-current="page"':''}>${i}<br>${l}</button>`).join('');$$('[data-view]').forEach(b=>b.onclick=()=>{state.view=b.dataset.view;state.source='';state.action='';render()});const ub=$('#updateBtn');if(ub)ub.onclick=()=>{state.view='about';state.source='';state.action='';render()};}
function _searchToks(){const raw=state.query.toLocaleLowerCase('ru').trim();if(!raw)return [];let toks=raw.split(/\s+/).map(t=>t.replace(/^[^\p{L}\p{N}]+|[^\p{L}\p{N}]+$/gu,'')).filter(Boolean);if(toks.length>1)toks=toks.filter(t=>t.length>1);return toks}
function _searchBase(src){return DB.plugins.filter(p=>{if(state.aiCatalogFilter&&!state.aiCatalogFilter.includes(p.name))return false;const sec=state.category&&p.category!==state.category&&(p.also||[]).some(a=>a.category===state.category);if(state.category&&p.category!==state.category&&!sec)return false;if(state.family&&p.family!==state.family)return false;if(state.ownedOnly&&!state.owned.has(p.name))return false;if(state.developer.length&&!state.developer.includes(p.developer))return false;if(state.priority&&p.priority!==state.priority)return false;if(state.levelFilter.length&&!state.levelFilter.includes((p.markers||{}).level))return false;if(state.statusFilter.length&&!state.statusFilter.includes((p.markers||{}).status))return false;if(state.charFilter.length&&!((p.markers||{}).chars||[]).some(c=>state.charFilter.includes(c)))return false;if(state.action&&!pluginActions(p).includes(state.action))return false;if(src==='__any__'){if(!p.anySource)return false}else if(src==='__none__'){if(p.anySource||p.uses.length)return false}else if(src&&!p.uses.some(u=>u.source===src))return false;if(state.view==='favorites'&&!state.favorites.has(p.name))return false;return true})}
// Поиск: сначала название, фирма, семейство и тип обработки. Совпадение только
// в описании уходит в отдельный свёрнутый список: запрос «adaptive» больше не
// выдаёт все ревербераторы подряд.
function _searchMatch(p,toks){const n=p.name.toLocaleLowerCase('ru'),dev=(p.developer||'').toLocaleLowerCase('ru'),fam=(p.family||'').toLocaleLowerCase('ru'),kind=(p.kind||'').toLocaleLowerCase('ru'),cat=catLabel(p.category).toLocaleLowerCase('ru'),also=(p.also||[]).map(a=>catLabel(a.category)).join(' ').toLocaleLowerCase('ru'),hay=(p.search||'')+' '+cat+' '+catDesc(p.category).toLocaleLowerCase('ru')+' '+also;let direct=0,total=0,score=0;for(const t of toks){let hit=false,weight=0;if(n===t){hit=true;weight=1000}else if(n.startsWith(t)){hit=true;weight=600}else if(n.includes(t)){hit=true;weight=350}else if(dev.includes(t)){hit=true;weight=140}else if(fam.includes(t)){hit=true;weight=100}else if(kind.includes(t)){hit=true;weight=80}else if(cat.includes(t)){hit=true;weight=55}else if(also.includes(t)){hit=true;weight=52}if(hit){direct++;score+=weight;total++}else if(hay.includes(t)){score+=15;total++}}return {direct,total,score}}
function _searchParts(src){const toks=_searchToks();if(!toks.length)return {direct:_searchBase(src),desc:[],fallback:false};const scored=_searchBase(src).map(p=>[p,_searchMatch(p,toks)]).filter(([,m])=>m.total===toks.length).sort((a,b)=>b[1].score-a[1].score||a[0].name.localeCompare(b[0].name,'ru'));const direct=scored.filter(([,m])=>m.direct===toks.length).map(([p])=>p),desc=scored.filter(([,m])=>m.direct<toks.length).map(([p])=>p);return {direct:direct.length?direct:desc,desc:direct.length?desc:[],fallback:!direct.length}}
function filteredFor(src){return _searchParts(src).direct}
function descOnlyMatches(src){return _searchParts(src).desc}
function filtered(){return filteredFor(state.source)}
function plainSettings(v){let t=String(v||'');t=t.replace(/\s*Контроль:[\s\S]*?(?=Пропустить\/ослабить|$)/,' ');t=t.replace(/\s*Пропустить\/ослабить[^.]*\.\s*$/,' ');t=t.replace(/\s+/g,' ').trim();return t||String(v||'').trim()}
function pluginBlurb(p){return (p&&p.guide&&p.guide.simple)||(p&&p.description)||(p&&p.kind)||''}
function analogueHint(fromPlugin,toName){if(!fromPlugin||!toName)return '';if(toName===fromPlugin.name)return fromPlugin.kind||'';const hit=(fromPlugin.guide&&fromPlugin.guide.comparisons||[]).find(x=>x.name===toName);if(hit)return hit.chooseAlternative;const alt=DB.plugins.find(p=>p.name===toName);return alt?`${alt.name} — ${alt.kind}. Это другой характер для того же этапа.`:'';}
const LEVEL_HINT={simple:'Пара главных ручек — сложно испортить.',medium:'Пять минут, чтобы разобраться.',complex:'Потребуется время и практика — вознаграждается контролем.'};
function markerBadges(m,withChars){const L=DB.markerLabels;if(!m||!L)return '';let h=`<span class="badge lv-${esc(m.level)}" title="${esc(LEVEL_HINT[m.level]||'')}">${esc(L.level[m.level]||m.level)}</span><span class="badge st-${esc(m.status)}">${esc(L.status[m.status]||m.status)}</span>`;if(withChars)(m.chars||[]).forEach(c=>{h+=`<span class="badge ch-mark">${esc(L.chars[c]||c)}</span>`});return h}
function pluginCard(p,ctx){const secWhy=ctx&&ctx.secondaryTo?((p.also||[]).find(a=>a.category===ctx.secondaryTo)||{}).why:'';return `<article class="card plugin-card" data-plugin="${esc(p.name)}" tabindex="0" role="button" aria-label="Открыть карточку ${esc(p.name)}"><div class="card-top"><div><h3>${esc(p.name)}</h3><div class="dev">${esc(p.developer)}</div></div><button class="fav ${state.favorites.has(p.name)?'on':''}" data-fav="${esc(p.name)}" aria-label="Добавить ${esc(p.name)} в избранное" title="Избранное">★</button></div><div class="badges"><span class="badge ${badgePriority(p.priority)}">${esc(p.priority)}</span><span class="badge">${esc(famRu(p.family))}</span>${ctx&&ctx.secondaryTo?`<span class="badge fast" title="${esc(secWhy)}">основное: ${esc(catLabel(p.category))}</span>`:''}${p.anySource?'<span class="badge unique">любой источник</span>':''}${(!p.uses.length&&!p.anySource)?'<span class="badge">служебный</span>':''}${p.standalone?'<span class="badge monitor">STANDALONE · НЕ INSERT</span>':''}${p.markers?markerBadges(p.markers,false):''}</div><p class="desc">${esc(pluginBlurb(p))}</p><div class="badges">${p.uses.slice(0,3).map(u=>`<span class="badge">${esc(srcRu(u.source))}</span>`).join('')}${p.uses.length>3?`<span class="badge">+${p.uses.length-3}</span>`:''}</div></article>`}
function activate(el,fn){el.onclick=fn;el.onkeydown=e=>{if(e.target!==el)return;if(['Enter',' '].includes(e.key)){e.preventDefault();fn(e)}}}
function attachCards(){$$('[data-plugin]').forEach(c=>{c.onclick=e=>{if(e.target.closest('[data-fav]'))return;openPlugin(c.dataset.plugin)};c.onkeydown=e=>{if(e.target.closest('[data-fav]'))return;if(['Enter',' '].includes(e.key)){e.preventDefault();openPlugin(c.dataset.plugin)}}});$$('[data-fav]').forEach(b=>b.onclick=e=>{e.stopPropagation();toggleFav(b.dataset.fav);b.classList.toggle('on',state.favorites.has(b.dataset.fav))})}
function attachTerms(){$$('.term').forEach(t=>t.onclick=e=>{e.stopPropagation();t.focus()})}
function toggleFav(n){state.favorites.has(n)?state.favorites.delete(n):state.favorites.add(n);safeStore.set('pn-favorites',[...state.favorites]);toast(state.favorites.has(n)?'Добавлено в избранное':'Удалено из избранного')}
function multiFilterHTML(id,label,allLabel,opts,selected){
  const set=new Set(selected||[]),n=set.size,total=opts.length,searchable=total>15,allOn=total>0&&n===total;
  const title=allOn?`${label}: все`:n?`${label}: ${n}`:allLabel;
  return `<details class="multi-filter" id="${id}" ${state.multiOpen===id?'open':''}><summary aria-label="${esc(allLabel)}" title="${esc(title)}"><span>${esc(title)}</span><span class="mf-caret">▾</span></summary><div class="mf-menu"><div class="mf-head"><b>${esc(label)}</b><span class="mf-actions"><button type="button" class="mf-clear" data-mf-all="${id}" ${allOn?'disabled':''}>Выбрать все</button><button type="button" class="mf-clear" data-mf-clear="${id}">Снять всё</button></span></div>${searchable?`<input class="mf-search" data-mf-search="${id}" placeholder="Найти среди ${total}…" aria-label="Поиск в фильтре ${esc(label)}">`:''}${opts.map(o=>`<label class="mf-row" data-mf-text="${esc((String(o.v)+' '+String(o.t)).toLocaleLowerCase('ru'))}"><input type="checkbox" data-mf="${id}" value="${esc(o.v)}" ${set.has(o.v)?'checked':''}><span>${esc(o.t)}</span></label>`).join('')}</div></details>`
}
function mfSnapshot(id){
  const box=$('#'+id);if(!box)return {scroll:0,query:''};
  const menu=box.querySelector('.mf-menu'),search=box.querySelector('[data-mf-search]');
  return {scroll:menu?menu.scrollTop:0,query:search?search.value:''};
}
function mfRestore(id,snap){
  const box=$('#'+id);if(!box)return;
  box.open=true;
  const menu=box.querySelector('.mf-menu');
  if(menu&&snap.scroll)menu.scrollTop=snap.scroll;
  const search=box.querySelector('[data-mf-search]');
  if(search&&snap.query){
    search.value=snap.query;
    const q=snap.query.trim().toLocaleLowerCase('ru');
    box.querySelectorAll('.mf-row').forEach(row=>{row.hidden=!!q&&!row.dataset.mfText.includes(q)});
  }
}

function catCount(cat){const main=DB.plugins.filter(p=>p.category===cat).length,also=DB.plugins.filter(p=>p.category!==cat&&(p.also||[]).some(a=>a.category===cat)).length;return main+(also?' +'+also:'')}
function explainPanelHTML(d,title,tag){return `<div class="notice explain"><div class="badges" style="margin-bottom:8px"><b>${esc(title)}</b>${tag?`<span class="badge">${esc(tag)}</span>`:''}</div><p style="margin:6px 0 0"><b>Что это.</b> ${esc(d.what)}</p><p style="margin:6px 0 0"><b>Зачем.</b> ${esc(d.why)}</p><p style="margin:6px 0 0"><b>Что услышишь.</b> ${esc(d.hear)}</p><p style="margin:6px 0 0"><b>Чем отличается.</b> ${esc(d.diff)}</p></div>`}
function explainHTML(){const fp=DB.familyPlain||{},cp=DB.categoryPlain||{};if(state.family){const f=DB.families.find(x=>x.name===state.family&&(!state.category||x.category===state.category));if(state.family.includes(' — ')){const n=f?f.plugins.length:0,cat=f?catLabel(f.category):catLabel(state.category);return `<div class="notice explain"><div class="badges" style="margin-bottom:8px"><b>${esc(famRu(state.family))}</b><span class="badge">полка производителя</span></div><p style="margin:6px 0 0"><b>Что это.</b> Не тип обработки, а папка вендора: ${n} ${ruNoun(n,'плагин','плагина','плагинов')} в категории «${esc(cat)}».</p><p style="margin:6px 0 0"><b>Как пользоваться.</b> Выбирайте по звуку и задаче: сам факт одного производителя ничего не говорит о характере. Для выбора по смыслу используйте «Типы обработки» выше.</p></div>`}const d=f&&fp[f.key];if(d)return explainPanelHTML(d,famRu(state.family),catLabel(f.category))}if(state.category&&cp[state.category])return explainPanelHTML(cp[state.category],catLabel(state.category),'категория');return ''}
function famOptionsHTML(fams){const opt=f=>`<option value="${esc(f.name)}" title="${esc(((DB.familyPlain||{})[f.key]||{}).what||(f.name.includes(' — ')?'Полка производителя, а не тип обработки':'') )}" ${state.family===f.name?'selected':''}>${esc(famRu(f.name))}</option>`;const sem=fams.filter(f=>!f.name.includes(' — ')),ven=fams.filter(f=>f.name.includes(' — '));return (sem.length?`<optgroup label="Типы обработки">${sem.map(opt).join('')}</optgroup>`:'')+(ven.length?`<optgroup label="Полки производителей">${ven.map(opt).join('')}</optgroup>`:'')}
function filters(){
  const fams=state.category?DB.families.filter(f=>f.category===state.category):DB.families;
  return `<div class="filters filters-all"><select id="catFilter" aria-label="Категория"><option value="">Все категории</option>${categories.map(x=>`<option value="${esc(x)}" title="${esc(((DB.categoryPlain||{})[x]||{}).what||'')}" ${state.category===x?'selected':''}>${esc(catLabel(x))} · ${catCount(x)}</option>`).join('')}</select><select id="famFilter" aria-label="Семейство: тип обработки или полка производителя"><option value="">Все семейства</option>${famOptionsHTML(fams)}</select><select id="srcFilter" aria-label="Источник"><option value="">Все источники</option>${sourceFilterOptions(state.source)}</select>${multiFilterHTML('devFilter','Производители','Все производители',developers.map(x=>({v:x,t:x})),state.developer)}<select id="priFilter" aria-label="Приоритет"><option value="">Все приоритеты</option>${[...new Set(DB.plugins.map(p=>p.priority))].map(x=>`<option ${state.priority===x?'selected':''}>${esc(x)}</option>`).join('')}</select>${multiFilterHTML('levelFilter','Сложность','Любая сложность',Object.entries((DB.markerLabels||{}).level||{}).map(([v,t])=>({v,t})),state.levelFilter)}${multiFilterHTML('statusFilter','Статус','Любой статус',Object.entries((DB.markerLabels||{}).status||{}).map(([v,t])=>({v,t})),state.statusFilter)}${multiFilterHTML('charFilter','Характер','Любой характер',Object.entries((DB.markerLabels||{}).chars||{}).map(([v,t])=>({v,t})),state.charFilter)}</div>`
}
function activeFilterChips(){const C=[];const add=(k,l)=>{if(state[k])C.push(`<button class="badge alt-chip filter-chip" data-clear-filter="${k}" title="Убрать фильтр">${esc(l)} ×</button>`)};const addMany=(k,vals,label,allVals)=>{const list=vals||[];if(!list.length)return;if(allVals&&list.length>12){const all=list.length===allVals.length;C.push(`<button class="badge alt-chip filter-chip" data-clear-filter="${k}" title="${all?'Снять все производители':'Снять фильтр производителей'}">${all?`Все производители · ${list.length}`:`Производители: ${list.length} из ${allVals.length}`} ×</button>`);return}list.forEach(v=>C.push(`<button class="badge alt-chip filter-chip" data-clear-filter="${k}" data-clear-value="${esc(v)}" title="Убрать из фильтра">${esc(label(v))} ×</button>`))};add('category',catLabel(state.category));add('family',famRu(state.family));add('source',srcFilterLabel(state.source));addMany('developer',state.developer,v=>v,developers);add('priority',state.priority);addMany('levelFilter',state.levelFilter,v=>((DB.markerLabels||{}).level||{})[v]||v);addMany('statusFilter',state.statusFilter,v=>((DB.markerLabels||{}).status||{})[v]||v);addMany('charFilter',state.charFilter,v=>((DB.markerLabels||{}).chars||{})[v]||v);if(state.action)add('action',(actionDefs.find(a=>a.id===state.action)||{}).title||state.action);if(!C.length)return '';return `<div class="filter-chips">${C.join('')}<button class="ghost filter-chip" id="clearAllFilters" style="padding:3px 9px">Сбросить все</button></div>`}
function panCfg(){return PAN_GENRES[state.panStyle]||PAN_GENRES.universal}
function panX(side,amount){const a=Math.max(0,Math.min(100,Number(amount)||0));return side==='L'?50-a/2:side==='R'?50+a/2:50}
function panDotHTML(d,lane){
 const x=panX(d.side,d.amount),num=d.side==='C'?'C':d.side+d.amount,cls=['pan-dot',d.kind||'',d.side==='C'?'center':''].filter(Boolean).join(' ');
 return `<span class="${cls}" style="--x:${x}%;--dy:${(d.lane??lane)?9:-9}px" title="${esc(d.label+': '+(d.side==='C'?'центр':d.side+d.amount))}"><b>${esc(d.label)}</b><i>${esc(num)}</i></span>`
}
function panPair(label,amount,kind){
 return [{label,side:'L',amount,kind,lane:0},{label,side:'R',amount,kind,lane:1}]
}
function panGuitars(amount){
 const a=Math.max(0,Math.min(100,Number(amount)||0));
 if(state.panGtr===3)return [{label:'Ритм',side:'L',amount:a,lane:0},{label:'Ритм',side:'C',amount:0,lane:0},{label:'Ритм',side:'R',amount:a,lane:0}];
 if(state.panGtr===4){const inner=Math.max(15,Math.round(a*0.55));return [{label:'Ритм',side:'L',amount:a,lane:0},{label:'Ритм',side:'L',amount:inner,lane:1},{label:'Ритм',side:'R',amount:inner,lane:1},{label:'Ритм',side:'R',amount:a,lane:0}]}
 return panPair('Ритм',a)
}
function panRowHTML(id,label,sub,dots,off=false){
 return `<div class="pan-row${off?' off':''}" data-pan-role="${id}"><div class="pan-row-label">${esc(label)}${sub?`<span>${esc(sub)}</span>`:''}</div><div class="pan-field">${off?'<span class="pan-empty">не используется</span>':dots.map((d,i)=>panDotHTML(d,d.lane??i%2)).join('')}</div></div>`
}
function panGroupHTML(title,note){
 return `<div class="pan-group"><b>${esc(title)}</b><span>${esc(note)}</span></div>`
}
function panMemoHTML(){
 const c=panCfg(),audience=state.panView==='audience',hat=audience?'R':'L',floor=audience?'L':'R',off=new Set(c.off||[]),isOff=id=>off.has(id);
 const R=(id,label,sub,dots)=>isOff(id)&&state.panHideOff?'':panRowHTML(id,label,sub,isOff(id)?[]:dots,isOff(id));
 const G=(title,note,items)=>{const list=items.filter(Boolean);return list.length?panGroupHTML(title,note)+list.join(''):''};
 const axis=[['L 100','0%'],['L 50','25%'],['Центр','50%'],['R 50','75%'],['R 100','100%']].map(([t,x])=>`<span style="left:${x}">${t}</span>`).join('');
 const genres=Object.entries(PAN_GENRES).map(([id,g])=>`<option value="${id}" ${state.panStyle===id?'selected':''}>${esc(g.label)}</option>`).join('');
 const gtrButtons=[[2,'2 дубля'],[3,'3 дорожки'],[4,'4 дубля']].map(([n,t])=>`<button type="button" data-pan-gtr="${n}" aria-pressed="${state.panGtr===n}">${t}</button>`).join('');
 const gtrSub=state.panGtr===3?'L / C / R':state.panGtr===4?'две пары':'L / R';
 const gtrNote=state.panGtr===3?'3 дорожки: L, C, R. Центральная — отдельная партия или тейк, не копия; она не должна отбирать центр у лид-вокала.':state.panGtr===4?'4 дубля: две пары L/R. Внешняя пара шире, внутренняя уже; все четыре — разные тейки.':'2 дубля: L/R, разные тейки. Копия одного тейка влево-вправо — не дубль.';
 const imager=IMAGER_MODES[state.imagerMode]||IMAGER_MODES.natural;
 const imagerButtons=Object.entries(IMAGER_MODES).map(([id,m])=>`<button type="button" data-imager-mode="${id}" aria-pressed="${state.imagerMode===id}">${esc(m.label)}</button>`).join('');
 const imagerRows=IMAGER_ROLES.map(([id,label,note])=>`<tr class="${id==='mono'?'mono':''}"><td><b>${esc(label)}</b><span>${esc(note)}</span></td><td>${id==='mono'?'0 / bypass':esc(imager.rows[id])}</td></tr>`).join('');
 const imagerHTML=`<details class="pan-imager" open><summary>Imager / ширина: что расширять, а что оставить mono</summary><div class="pan-controls imager-controls"><div class="pan-control-group"><span>Режим ширины</span><div class="pan-seg" role="group" aria-label="Режим Imager">${imagerButtons}</div></div><div class="pan-current"><span class="badge main">${esc(imager.label)}</span><span class="badge">ширина в % от оригинала</span></div></div><p class="pan-note"><b>${esc(imager.label)}:</b> ${esc(imager.hint)}</p><div class="imager-table-wrap"><table class="imager-table"><thead><tr><th>Источник</th><th>Ширина</th></tr></thead><tbody>${imagerRows}</tbody></table></div><p class="pan-note"><b>Stereoize:</b> только для моно-источника: Mode II, Width 50–60%, потом время. Width — это mid/side: +100% поднимает side до +6 dB, −100% делает mono.</p><p class="pan-note"><b>Корреляция:</b> трек > +0.3, микс > +0.5. Ниже 120 Гц — mono; на master — 0–5% и без Stereoize.</p><ul class="imager-rules"><li>Не ставить Imager на kick, snare, bass, 808 и лид-вокал.</li><li>Не складывать width на width: widened synth + chorus + wide reverb.</li><li>Сначала EQ и compression, потом Imager; после каждого шага — mono.</li><li>Однополосный Imager поднимает и side ниже 120 Гц — сначала M/S EQ, потом ширина.</li></ul></details>`;
 const rows=[
  G('Ритм-секция','барабаны и перкуссия',[
   R('kick','Бочка','центр',[{label:'Kick',side:'C',amount:0}]),
   R('snare','Малый','центр',[{label:'Snare',side:'C',amount:0}]),
   R('hats','Хэт / ride','стороны',[{label:'Хэт',side:hat,amount:c.hat,kind:'drum',lane:0},{label:'Ride',side:hat==='L'?'R':'L',amount:c.ride,kind:'drum',lane:1}]),
   R('toms','Томы','high / floor',[{label:'Том 1',side:hat,amount:c.toms[0],kind:'drum',lane:0},{label:'Том 2',side:floor,amount:c.toms[1],kind:'drum',lane:1}]),
   R('overheads','Оверхэды','L / R',panPair('OH',c.oh,'oh')),
   R('room','Room','L / R',panPair('Room',c.room,'room')),
   R('perc','Перкуссия','шейкер, тамбурин',panPair('Перк',c.perc))
  ]),
  G('Низ','ниже 100–120 Гц — только центр',[
   R('bass','Бас-гитара','центр',[{label:'Bass',side:'C',amount:0}]),
   R('sub','808 / sub','центр',[{label:'808 / sub',side:'C',amount:0}])
  ]),
  G('Гитары','реальные дубли, не копия',[
   R('rhythm','Ритм-гитары',gtrSub,panGuitars(c.rhythm)),
   R('acousticGtr','Акустика / чистые','L / R',panPair('Акуст',c.acoustic)),
   R('leadGtr','Лид-гитара / соло','центр',[{label:'Лид',side:'C',amount:0}])
  ]),
  G('Клавиши и струнные','ширина по роли',[
   R('keys','Пиано / клавиши','L / R',panPair('Клавиши',c.keys)),
   R('pads','Синты / пэды','L / R',panPair('Пэды',c.pads)),
   R('strings','Струнные','L / R',panPair('Струнные',c.strings)),
   R('brass','Духовые','L / R',panPair('Духовые',c.brass))
  ]),
  G('Вокал','лид — всегда центр',[
   R('leadVocal','Лид-вокал','центр',[{label:'Lead vocal',side:'C',amount:0}]),
   R('backs','Бэки','L / R',panPair('Бэки',c.backs)),
   R('adlibs','Ад-либы / дубли','стороны',panPair('Ад-либы',c.adlibs??Math.round(c.backs*0.8)))
  ]),
  G('FX','пространство, не источник',[
   R('fx','FX / returns','центр',[{label:'FX / returns',side:'C',amount:0}])
  ])
 ].join('');
 return `<div class="pan-memo"><div class="pan-controls"><div class="pan-control-group"><span>Жанр / материал</span><select id="panGenre" class="pan-genre" aria-label="Жанр или материал">${genres}</select></div><div class="pan-control-group"><span>Перспектива</span><div class="pan-seg" role="group" aria-label="Перспектива барабанов"><button type="button" data-pan-view="audience" aria-pressed="${audience}">От зрителя</button><button type="button" data-pan-view="drummer" aria-pressed="${!audience}">От барабанщика</button></div></div><div class="pan-control-group"><span>Ритм-гитары</span><div class="pan-seg" role="group" aria-label="Схема ритм-гитар">${gtrButtons}</div></div></div><div class="pan-current"><span class="badge main">${esc(c.label)}</span><span class="badge">${esc(audience?'От зрителя: хэт справа':'От барабанщика: хэт слева')}</span><span class="badge">20 инструментов</span><span class="badge">цифра = % от центра</span><span class="badge">Imager: ${esc(imager.label)}</span>${off.size?`<button type="button" class="chip pan-hide" id="panHideOff" aria-pressed="${state.panHideOff}">${state.panHideOff?'Показать неиспользуемые':'Скрыть неиспользуемые'}</button>`:''}</div><div class="pan-map-scroll"><div class="pan-map" role="img" aria-label="Универсальная карта панорамы, жанр ${esc(c.label)}, перспектива ${esc(audience?'от зрителя':'от барабанщика')}"><div class="pan-axis"><div></div><div class="pan-axis-scale">${axis}</div></div>${rows}</div></div><p class="pan-note"><b>${esc(c.label)}:</b> ${esc(c.hint)} ${esc(c.summary)} ${audience?'Хэт справа, floor/том напротив — как слышит зритель.':'Хэт слева, floor/том напротив — как слышит барабанщик.'} Одна перспектива на весь трек.</p><p class="pan-note"><b>Гитары:</b> ${esc(gtrNote)}</p>${c.tip?`<p class="pan-note"><b>Подсказка:</b> ${esc(c.tip)}</p>`:''}<ol class="pan-rules"><li><b>Центр — опора.</b> Kick, snare, bass, 808 и lead vocal в 0. Ширина не должна «размазывать» центр.</li><li><b>Ритм-гитары — реальные дубли.</b> ${state.panGtr===3?'L / C / R: центральная дорожка — отдельная партия, не копия.':state.panGtr===4?'Две пары L/R: внешняя шире, внутренняя уже.':'L/R: два разных тейка, не копия.'} ${c.rhythm?`${c.rhythm}/${c.rhythm}`:'Если гитары есть — по ситуации'} — край; копия одного тейка или widener не считается.</li><li><b>Край — для дублей и эффектов.</b> Оверхэды, room, широкие бэки, пэды и струнные; лид и низ туда не ставить.</li><li><b>Низ — в центр.</b> Всё ниже 100–120 Гц держите в mono: иначе клуб и телефон теряют опору.</li><li><b>Одна перспектива барабанов.</b> Хэт и floor tom не переставлять между секциями и дублями.</li><li><b>Mono и уровень после pan law.</b> После сдвига проверьте mono и выровняйте громкость: hard-pan дублей в mono теряет около 3 dB.</li></ol><details class="pan-flags"><summary>6 красных флагов — когда панорама врёт</summary><ul><li>«Шире» слышно только в stereo, а в mono центр провалился.</li><li>Один тейк размножен влево-вправо или стоит Haas/widener вместо дубля.</li><li>Хэт, гитара и шейкер в одной точке и борются за одно место.</li><li>Томы и room разведены шире оверхэдов — барабаны «перепанорамированы».</li><li>Kick, bass, 808 или sub уехали в сторону.</li><li>После pan law один дубль тише другого, и это списывают на «характер».</li></ul></details><details class="pan-reaper"><summary>REAPER: pan law и stereo / dual pan</summary><ul><li><b>Pan law</b> задаётся в Project settings → Advanced. Менять его в готовом проекте — значит менять баланс; выберите один закон до сведения.</li><li><b>Track pan</b> у стерео-источника работает как balance. <b>Stereo pan</b> и <b>Dual pan</b> двигают стороны отдельно; для моно-дублей обычно достаточно обычного pan.</li><li><b>Mono</b>: кнопка Mono на master или плагин-коррелятор; после широких дублей проверьте центр и низ.</li><li><b>Width</b> сужает или расширяет стерео-источник, но не заменяет панорамирование и не создаёт дубль.</li></ul></details>${imagerHTML}<div class="pan-src">Общие принципы панорамы и ширины, жанровая практика и документация Imager; цифры — старт, а не догма. Проверяйте на своём материале и в mono.<details><summary>Источники</summary><ul><li><a target="_blank" rel="noopener noreferrer" href="https://audiospectra.net/instrument-panning-cheat-sheet/">AudioSpectra — instrument panning cheat sheet</a></li><li><a target="_blank" rel="noopener noreferrer" href="https://www.izotope.com/en/learn/10-tips-for-better-mixes-through-panning.html">iZotope — 10 tips for better mixes through panning</a></li><li><a target="_blank" rel="noopener noreferrer" href="https://www.makingascene.org/panning-strategies-creating-width-without-losing-focus/">Making a Scene — width without losing focus</a></li><li><a target="_blank" rel="noopener noreferrer" href="https://mixinggpt.com/blog/how-to-mix-trap-beats">MixingGPT — trap beats: 808, hi-hats, stacks</a></li><li><a target="_blank" rel="noopener noreferrer" href="https://integraudio.com/mixing-metal-rock-drums/">Integraudio — mixing metal/rock drums</a></li><li><a target="_blank" rel="noopener noreferrer" href="https://soundslikeyoumusic.com/learn/mono-compatibility">Sounds Like You — mono compatibility</a></li><li><a target="_blank" rel="noopener noreferrer" href="https://www.izotope.com/community/blog/6-tips-for-using-imager-in-ozone-9">iZotope — 6 tips for using Imager in Ozone 9</a></li><li><a target="_blank" rel="noopener noreferrer" href="https://s3.amazonaws.com/izotopedownloads/docs/ozone9/en/imager/index.html">iZotope — Ozone 9 Imager: Width, Stereoize, Correlation</a></li><li><a target="_blank" rel="noopener noreferrer" href="https://soundslikeyoumusic.com/learn/stereo-width">Sounds Like You — stereo width</a></li><li><a target="_blank" rel="noopener noreferrer" href="https://kernaudio.io/guides/stereo/stereo-on-individual-tracks">Kern Audio — stereo on individual tracks</a></li><li><a target="_blank" rel="noopener noreferrer" href="https://mixanalytic.com/blog/stereo-width-measurement-explained-for-audio-pros">Mixanalytic — stereo width measurement</a></li><li><a target="_blank" rel="noopener noreferrer" href="https://bchillmix.com/blogs/news/mastering-stereo-width-how-wide-should-your-master-be">Bchillmix — how wide should your master be</a></li></ul></details></div><button class="chip pan-guide-link" data-open-guide="pan">Гайд «Панорама и стерео» →</button></div>`
}
function sessionStatus(id){return state.sessionChecks[id]||''}
function sessionSet(id,val){if(sessionStatus(id)===val)delete state.sessionChecks[id];else state.sessionChecks[id]=val;safeStore.set('pn-session-checks',state.sessionChecks);renderContent()}
function sessionLeadOptions(){const names=new Set(DB.sources.map(s=>s.name));return SESSION_LEADS.filter(n=>names.has(n))}
function sessionStats(){const base=SESSION_CHECKS.filter(x=>x.kind==='base'),extra=SESSION_CHECKS.filter(x=>x.kind!=='base'),baseDone=base.filter(x=>sessionStatus(x.id)==='done').length,extraReady=extra.filter(x=>['done','skip'].includes(sessionStatus(x.id))).length,done=SESSION_CHECKS.filter(x=>sessionStatus(x.id)==='done').length,skip=SESSION_CHECKS.filter(x=>sessionStatus(x.id)==='skip').length;return {done,skip,baseDone,baseTotal:base.length,extraReady,extraTotal:extra.length,ready:baseDone===base.length,total:SESSION_CHECKS.length}}
function sessionProgressLabel(){const st=sessionStats(),lead=state.sessionLead;return (st.ready?'База закрыта, можно к источникам':`База ${st.baseDone} из ${st.baseTotal}`)+(lead?' · '+lead:'')}
function sessionTodoHTML(item){if(item.blocks)return item.blocks.map(b=>`<p><b>${esc(b.title)}</b></p><ol class="check-todo">${b.todo.map(x=>`<li>${esc(x)}</li>`).join('')}</ol>`).join('');return `<p><b>Что сделать</b></p><ol class="check-todo">${item.todo.map(x=>`<li>${esc(x)}</li>`).join('')}</ol>`}
function sessionLeadHTML(item){if(item.id!=='song')return'';const cur=state.sessionLead||'';return `<div class="field" style="margin-top:12px"><label>Главный элемент</label><select id="sessionLead"><option value="">Не выбран</option>${sessionLeadOptions().map(n=>`<option value="${esc(n)}" ${cur===n?'selected':''}>${esc(n)}</option>`).join('')}</select></div>`}
function sessionToolsHTML(item){if(!item.tools||!item.tools.length)return'';return `<div class="notice" style="margin-top:10px"><b>${esc(item.toolsTitle||'Плагины для этого шага')}</b><p class="muted">${esc(item.toolsNote||'')}</p>${masterToolChips(item.tools)}</div>`}
function clampBpm(v){const n=Math.round(Number(v)||0);return n>=30&&n<=300?n:0}
function bpmMsFor(bpm,mult){return bpm?Math.round(60000/bpm*mult):0}
function bpmToolHTML(){const bpm=clampBpm(state.sessionBpm);const rowsData=[['1/4',1,'Delay в четверть, темповая задержка'],['1/4 с точкой',1.5,'Широкий ритмический delay'],['1/8',0.5,'Частый повтор, 1/8 delay'],['1/8 с точкой',0.75,'Классический dotted delay'],['1/8 триоль',1/3,'Свинг и шаффл'],['1/16',0.25,'Pre-delay реверба, короткий слэп']];const rows=rowsData.map(([label,mult,use])=>`<tr><td>${label}</td><td data-bpm-cell="${mult}">${bpm?bpmMsFor(bpm,mult)+' мс':'—'}</td><td>${use}</td></tr>`).join('');return `<div class="bpm-tool"><div class="bpm-head"><label for="bpmInput">BPM песни</label><input id="bpmInput" type="number" inputmode="numeric" min="30" max="300" step="1" value="${bpm||''}" placeholder="например 92"><button class="ghost" type="button" id="bpmTap">Тап по доле</button><button class="ghost" type="button" id="bpmClear">Сброс</button><span class="bpm-now" id="bpmNow">${bpm?bpm+' BPM':'темп не задан'}</span></div><p class="muted" id="bpmHint">${bpm?'Время ниже посчитано от этого темпа. Сверьте с тем, что стоит в DAW.':'Введите темп или протапайте четыре доли — таблица посчитает задержки.'}</p><table class="bpm-table"><thead><tr><th>Доля</th><th>Время</th><th>Где пригодится</th></tr></thead><tbody>${rows}</tbody></table><p class="muted">Half-time — это тот же темп, но счёт вдвое реже; double-time — вдвое чаще. Меняется счёт, а не BPM.</p></div>`}
function paintBpm(){const bpm=clampBpm(state.sessionBpm);const inp=$('#bpmInput');if(inp&&document.activeElement!==inp)inp.value=bpm||'';const now=$('#bpmNow');if(now)now.textContent=bpm?bpm+' BPM':'темп не задан';const hint=$('#bpmHint');if(hint)hint.textContent=bpm?'Время ниже посчитано от этого темпа. Сверьте с тем, что стоит в DAW.':'Введите темп или протапайте четыре доли — таблица посчитает задержки.';$$('[data-bpm-cell]').forEach(el=>{const m=Number(el.dataset.bpmCell);el.textContent=bpm?bpmMsFor(bpm,m)+' мс':'—'})}
function bpmTap(){const perf=typeof performance!=='undefined'&&performance&&typeof performance.now==='function'?performance.now():Date.now();const taps=state.bpmTaps=Array.isArray(state.bpmTaps)?state.bpmTaps:[];if(taps.length&&perf-taps[taps.length-1]>2000)taps.length=0;taps.push(perf);while(taps.length>6)taps.shift();if(taps.length>=2){const spans=[];for(let i=1;i<taps.length;i+=1)spans.push(taps[i]-taps[i-1]);spans.sort((a,b)=>a-b);const med=spans[Math.floor(spans.length/2)];const bpm=clampBpm(60000/med);if(bpm){state.sessionBpm=bpm;safeStore.set('pn-session-bpm',bpm)}}paintBpm()}
function sessionItemHTML(item,i){const s=sessionStatus(item.id);return `<article class="check-item ${s}"><div class="check-head"><input type="checkbox" data-check="${item.id}" ${s==='done'?'checked':''} aria-label="${esc(item.title)}"><div><div class="badges"><span class="badge">${i+1}</span><span class="badge ${item.kind==='base'?'start':'conditional'}">${item.kind==='base'?'БАЗА':'УСЛОВНЫЙ'}</span>${s==='done'?'<span class="badge main">СДЕЛАНО</span>':s==='skip'?'<span class="badge conditional">ПРОПУЩЕНО</span>':'<span class="badge">ЖДЁТ</span>'}</div><h3>${esc(item.title)}</h3><p>${esc(item.why)}</p></div><button class="ghost" data-skip="${item.id}">${s==='skip'?'Вернуть':'Не нужно'}</button></div><div class="check-lesson"><p>${esc(item.lesson)}</p>${sessionTodoHTML(item)}${sessionToolsHTML(item)}${sessionLeadHTML(item)}${item.id==='pan'?panMemoHTML():''}${item.id==='tempo'?bpmToolHTML():''}<div class="step-facts"><div class="step-fact"><b>Что слушать</b><br>${esc(item.listen)}</div><div class="step-fact skip"><b>Типичная ошибка</b><br>${esc(item.mistake)}</div><div class="step-fact skip"><b>Когда пропустить</b><br>${esc(item.skipWhen)}</div><div class="step-fact"><b>Как понять, что готово</b><br>${esc(item.ready)}</div></div></div></article>`}
function sessionView(){const st=sessionStats(),lead=state.sessionLead;return `<div class="section-head"><div><h2>Сессия — до плагинов</h2><p>Сведение начинается не со стойки. Отметьте, что уже сделано; ненужное пропустите.</p></div><div class="count">${sessionProgressLabel()}</div></div><div class="notice"><b>Это чеклист подготовки, не рецепт микса.</b> Короткий урок до стойки: собрать → темп → послушать → прибрать → фаза → фейдеры → панорама → headroom → референс → mono. Плагины — после того, как песня читается на фейдерах.</div><div class="session-order">${SESSION_CHECKS.map((item,i)=>{const s=sessionStatus(item.id);return `<span class="badge ${s==='done'?'main':s==='skip'?'conditional':item.kind==='base'?'start':''}">${i+1} ${esc(item.short)}</span>`}).join('')}</div><div class="check-list" style="margin-top:14px">${SESSION_CHECKS.map(sessionItemHTML).join('')}</div>${masterControlHTML(true)}${st.ready?`<div class="notice" style="margin-top:16px;border-color:rgba(89,214,139,.3);background:rgba(89,214,139,.08);color:#9be7b6"><b>Можно переходить к источникам.</b> ${lead?`Дальше — цепочка для ${esc(lead)}.`:'База закрыта. Выберите главный элемент выше, если хотите сразу его цепочку.'}</div>`:`<div class="notice" style="margin-top:16px">Сначала закройте базовые пункты галочкой. «Не нужно» на базе не открывает переход. Условные — phase, панорама, референс, mono — пропускайте, если их нет.</div>`}<div class="toolbar"><button class="primary" id="sessionToWizard">${lead?'К цепочке для '+esc(lead):'К источникам и цепочкам'}</button><button class="ghost" data-go="sources">Все источники</button><button class="ghost" data-go="plugins">Каталог</button><button class="ghost" id="resetSession">Сбросить чеклист</button></div>`}
function openSessionNext(){const src=DB.sources.find(s=>s.name===state.sessionLead);if(src){state.wizardGroup=src.group;state.wizardSource=src.name;state.wizardPreset='';state.wizardStep=3}else{state.wizardStep=1}state.view='wizard';render()}
function attachSession(){$$('[data-check]').forEach(el=>el.onchange=()=>sessionSet(el.dataset.check,'done'));$$('[data-skip]').forEach(b=>b.onclick=()=>sessionSet(b.dataset.skip,'skip'));const pg=$('#panGenre');if(pg)pg.onchange=()=>{state.panStyle=PAN_GENRES[pg.value]?pg.value:'universal';safeStore.set('pn-pan-style',state.panStyle);renderContent()};$$('[data-pan-view]').forEach(b=>b.onclick=()=>{state.panView=b.dataset.panView==='drummer'?'drummer':'audience';safeStore.set('pn-pan-view',state.panView);renderContent()});$$('[data-pan-gtr]').forEach(b=>b.onclick=()=>{state.panGtr=[2,3,4].includes(Number(b.dataset.panGtr))?Number(b.dataset.panGtr):2;safeStore.set('pn-pan-gtr',state.panGtr);renderContent()});$$('[data-imager-mode]').forEach(b=>b.onclick=()=>{state.imagerMode=IMAGER_MODES[b.dataset.imagerMode]?b.dataset.imagerMode:'natural';safeStore.set('pn-imager-mode',state.imagerMode);renderContent()});const ph=$('#panHideOff');if(ph)ph.onclick=()=>{state.panHideOff=!state.panHideOff;safeStore.set('pn-pan-hide-off',state.panHideOff);renderContent()};const lead=$('#sessionLead');if(lead)lead.onchange=()=>{state.sessionLead=lead.value;safeStore.set('pn-session-lead',state.sessionLead);safeStore.set('pn-session-bpm',state.sessionBpm);renderContent()};const bi=$('#bpmInput');if(bi){bi.onchange=()=>{const next=clampBpm(bi.value);if(!next){bi.value=state.sessionBpm||'';paintBpm();return}state.sessionBpm=next;safeStore.set('pn-session-bpm',next);bi.value=next;paintBpm()};bi.onkeydown=e=>{if(e.key==='Enter'){e.preventDefault();bi.blur()}}}const bt=$('#bpmTap');if(bt)bt.onclick=bpmTap;const bc=$('#bpmClear');if(bc)bc.onclick=()=>{state.sessionBpm=0;state.bpmTaps=[];safeStore.set('pn-session-bpm',0);paintBpm()};const go=$('#sessionToWizard');if(go)go.onclick=openSessionNext;const rs=$('#resetSession');if(rs)rs.onclick=()=>{if(!confirm('Сбросить весь чеклист подготовки?'))return;state.sessionChecks={};state.sessionLead='';safeStore.set('pn-session-checks',{});safeStore.set('pn-session-lead','');renderContent()}}
const SESSION_LEADS=['Lead Vocal','Бочка / Kick','Bass Guitar','Synth Bass','808 / Sub Bass','Electric Guitar','Acoustic Guitar','Acoustic Piano','Synth Lead / Pluck / Arp','Speech / Podcast / Dialog','Drum Bus','Drum Loop'];
const SESSION_CHECKS=[
{id:'setup',kind:'base',short:'Собрать',title:'Сессия собрана: порядок и рабочий уровень',why:'Без имён и слышимых исходников «послушать песню» не получается.',lesson:'Сначала стол, потом уши. Если гитары в клипе, а барабаны не слышны, пункт «Послушать» бесполезен. Рабочий уровень — громкость самих клипов (Clip Gain / region gain / trim), не фейдер канала и не микс. −18 dBFS RMS ≈ 0 VU — ориентир входа, не закон и не «все одинаково громко».',blocks:[{title:'Порядок дорожек',todo:['Подпишите дорожки по источнику, не Audio 01.','Соберите сверху вниз: ударные → низ → гармония → вокал → FX.','Один цвет на группу. Цвета — ваши, стандарта нет.','Группы и шины только если уже нужны — не стройте шаблон вместо работы.']},{title:'Рабочий уровень — Clip Gain',todo:['Inserts выключены. Фейдеры пока не трогайте: это не баланс.','Кто орёт или в клипе — вниз Clip Gain. Кто пропал — чуть вверх, пока слышен без solo.','Не гоните все пики в одну цифру. Ориентир: среднее около −18 dBFS RMS (0 VU); пики ударных выше — так и должно быть.','Калибровка бывает −20 / −18 / −16. Цифра для входа в analog-плагин, не картина микса.','Если после этого гитары всё ещё едят барабаны — не вторая цифра, а фейдеры после «Послушать».']}],listen:'Все нужные исходники слышны без solo. Никто не в красном. По именам понятно, где ударные, бас, гитары, вокал.',mistake:'Выставить все пики в −18 и считать баланс готовым. Или чинить «неслышные барабаны» эквалайзером, пока гитары просто громче и в клипе.',skipWhen:'Один stem / сессия уже подписана и уровни клипов рабочие.',ready:'Дорожки собраны по группам, клипы не орут и не пропадают. Можно слушать песню.'},
{id:'tempo',kind:'base',short:'Темп',title:'Темп песни выставлен и записан',why:'От BPM считаются задержки, реверб и грув; без него DAW и плагины живут в другом темпе, чем песня.',lesson:'BPM — это не только метроном. От него зависят delay (1/4, 1/8, точка и триоль), pre-delay реверба, синхронизация LFO и то, попадёт ли эффект в грув. Сначала выставьте темп в DAW, потом ставьте time-based плагины, иначе придётся пересчитывать. Если барабаны живые и сетка «плывёт», возьмите средний темп по первой доле и запишите его: это точка отсчёта, а не приговор. 120 — значение по умолчанию в DAW, а не темп вашей песни.',blocks:[{title:'Выставить темп',todo:['Включите метроном и сравните клик с бочкой на четырёх долях.','Если не совпадает — протапайте доли кнопкой «Тап» или посчитайте по первой доле.','Выставьте этот BPM в DAW и проверьте, что сетка не уезжает к концу куплета.','Запишите темп в название сессии или в заметку — чтобы не искать его через неделю.']},{title:'Сверить эффекты',todo:['Проверьте delay: 1/4, 1/8 или точка — по таблице ниже, а не «на глаз».','Pre-delay реверба тоже считается от темпа: 1/16 или 1/8 доли.','Если эффект стоит на 120, а песня 92 — пересчитайте или включите sync.']}],listen:'Клик совпадает с бочкой. Повторы delay попадают в грув, хвост реверба не мажет следующую долю.',mistake:'Оставить 120 по умолчанию и крутить delay на слух, пока он «примерно попадёт». Или забыть, что half-time и double-time — это тот же грув в другом счёте.',skipWhen:'Речь, подкаст или ambient без сетки — метроном не нужен, но темп всё равно впишите: он пригодится для задержек и монтажа.',ready:'BPM в программе совпадает с DAW, темп записан в сессию, delay и pre-delay посчитаны от него.'},
{id:'song',kind:'base',short:'Послушать',title:'Понял песню и кто главный',why:'Без этого плагины чинят всё подряд.',lesson:'Сведение — это решение, что важнее. Если не ясно, кто ведёт куплет и припев, EQ и компрессия начнут чинить всё сразу. Сначала назовите главный элемент и роль остальных. Слушать можно только после рабочего уровня: иначе вы слышите клип, а не аранжировку.',todo:['Поставьте общую громкость тихо, почти фоном.','Прослушайте куплет и припев без solo.','Выберите главный элемент в поле ниже: кто впереди, кто опора, кто украшение.'],listen:'На тихой громкости уже понятно, о чём трек и что должно быть впереди.',mistake:'Сразу открыть вокал и чинить его, не услышав песню целиком.',skipWhen:'Почти никогда. Если это речь или один голос — всё равно решите, что должно читаться первым.',ready:'На тихой громкости понятно, о чём трек, и главный элемент выбран или назван.'},
{id:'edit',kind:'base',short:'Прибрать',title:'Клипы прибраны',why:'Щелчки, хвосты и скачки громкости внутри дорожки потом маскируют обработкой.',lesson:'Плагин не заменяет ножницы. Обрезка — что в песне быть не должно. Второй жест — выровнять громкость внутри источника: фразы вокала, ноты баса. Это всё ещё Clip Gain на клипах, не компрессор и не фейдер канала. Тайминг — отдельная проверка, не этот пункт.',blocks:[{title:'Обрезка',todo:['Пройдите сессию сверху вниз: лишние дубли mute или удалите.','На границах клипов поставьте короткие fade.','Обрежьте шум до атаки и длинные хвосты после фразы, если они мешают.']},{title:'Clip Gain внутри источника',todo:['На одной дорожке сравните тихие и громкие фразы или ноты.','Подволите тихие клипы вверх, пиковые — вниз. Цель — ровнее источник, не громче микс.','Не выравнивайте шейкер и вокал друг под друга: это разные дорожки, это фейдеры.']}],listen:'В solo нет щелчков; в паузах нет лишнего шума; внутри дорожки нет фразы, которая внезапно в два раза громче.',mistake:'Оставить грязный монтаж и надеяться, что gate, denoise или компрессор сделают сессию аккуратной.',skipWhen:'Сессия уже собрана и чистая — например, один printed stem.',ready:'Нет щелчков на границах, лишний шум убран, внутри источника громкость клипов уже ровнее.'},
{id:'phase',kind:'conditional',short:'Фаза',title:'Фаза / polarity проверены',why:'Несколько микрофонов или DI+amp могут вычитать низ.',lesson:'Два микрофона на один источник могут вычитать низ и атаку. Это не «мало низа» для EQ, а сложение волн. Polarity — переворот фазы, не сдвиг клипа по времени. Если оба положения плохие, это время или расстояние, не EQ.',todo:['Найдите пары: kick+overhead, DI+amp, top+bottom snare, два микрофона на гитару.','Solo пары, затем вместе, затем в mono.','На одной дорожке переверните Polarity и оставьте вариант, где низ и атака полнее.'],listen:'Вместе не хуже, чем по отдельности. Низ не проваливается в mono.',mistake:'Поднять низ EQ на паре, которая сама себя вычитает, или двигать клип вместо Polarity.',skipWhen:'Один источник без второго микрофона или слоя — пункт не нужен.',toolsTitle:'Плагины для проверки фазы',toolsNote:'Waves InPhase и Neutron 5 Phase — для пары сигналов: полярность и задержка. Correlometer и SPAN — для корреляции. Oscilloscope Multi 2 и StereoScope Pro 2 — для формы волны и стереополя.',tools:['Waves InPhase','Neutron 5 Phase','Correlometer','Oscilloscope Multi 2','StereoScope Pro 2','SPAN'],ready:'Kick/overhead или DI/amp в mono не хуже, чем по отдельности. Если один источник — пункт можно пропустить.'},
{id:'faders',kind:'base',short:'Фейдеры',title:'Картина держится на фейдерах',why:'Плагин не заменяет баланс.',lesson:'Если песня не читается на голых фейдерах, стойка только закрепит путаницу. Сначала уровни, потом место — панорама в следующем пункте. Inserts пока выключены.',blocks:[{title:'Фейдеры',todo:['Bypass все insert-эффекты или откройте чистую копию сессии.','Поставьте главный элемент на удобную громкость — не на 0 dB «потому что так принято».','Добавьте опору, обычно kick и бас, пока низ держит, но не ест лидера.','Остальное опускайте, пока лидер снова читается. Не поднимайте всё подряд.','Слушайте куплет и припев целиком, не в solo.']}],listen:'Кто мешает лидеру громкостью или тем же местом. Песня уже читается без плагинов.',mistake:'Искать дыру эквалайзером, пока два источника просто одинаково громкие и стоят в одной точке.',skipWhen:'Почти никогда. Даже на одном stem стоит проверить, что уровень и картина уже осмысленны.',ready:'Inserts выключены, лидер читается на фейдерах, баланс не приходится чинить эквалайзером.'},
{id:'pan',kind:'conditional',short:'Панорама + Imager',title:'Панорама и Imager: универсальная карта',why:'Панорама держит центр и освобождает край для дублей; Imager добавляет ширину там, где источник уже стерео, и не трогает низ и лид.',lesson:'Панорама — не «сделать шире», а развести то, что не должно бороться за центр. Сначала уровни, потом место. База одна для всех жанров: kick, snare, bass, 808 и lead vocal — в центре; низ не разводить. Дальше 10 сценариев меняют ширину гитар, клавиш, струнных, оверхэдов и room. Для ритм-гитар выберите 2 дубля, 3 дорожки (L/C/R) или 4 дубля: центральная дорожка — отдельная партия, а не копия. Imager — второй слой пространства: Width работает как mid/side, Stereoize нужен только моно-источнику (Mode II, 50–60%). Ширину берите на пэдах, бэках, room и FX returns, а не на мастере; ниже 120 Гц держите mono. Цифры на карте — старт, проверяйте на своём материале в mono.',todo:['Выберите жанр или материал, перспективу барабанов и схему ритм-гитар.','Разведите ритм-гитары реальными дублями, а не копией одного тейка.','Выберите режим Imager и проверьте корреляцию: трек > +0.3, микс > +0.5.','Проверьте центр и низ в mono, затем выровняйте громкость после pan law.'],listen:'В mono центр не проваливается, kick и bass не худеют, лид-вокал читается, а гитары не забивают малый. Ширина прибавляет воздух, но не «расширяет» низ и не уводит лид с центра.',mistake:'Повесить глобальный Width на master, поднять side у баса или включить Stereoize на уже стерео-источнике. Однополосный Imager поднимает и side ниже 120 Гц — сначала M/S EQ, потом ширина. Центральная гитара из копии тоже не считается отдельной партией.',skipWhen:'Подкаст, моно-материал или один источник в центре — панорама и Imager ничего не решают.',ready:'Жанр, перспектива и схема гитар выбраны, дубли разведены, режим Imager выставлен, корреляция и mono проверены.'},
{id:'headroom',kind:'base',short:'Headroom',title:'Есть headroom, шина не в клипе',why:'Поздняя обработка на уже красной шине звучит хуже.',lesson:'Если mix bus уже у потолка, каждый следующий плагин работает в клипе или у самого края. Запас делают Clip Gain и уровни клипов, а не только опускание master fader. Ориентир, не догма: пики mix bus примерно −12…−6 dBFS.',todo:['Посмотрите пики mix bus: они должны быть далеко от 0 dBFS, ориентир −12…−6.','Громкие клипы приберите Clip Gain, не только фейдером канала.','Не клипуйте отдельные дорожки, потом утаскивая master.','Не компенсируйте запас, включая limiter «на всякий случай».'],listen:'Запас слышен: пики не липнут к потолку, шина не красная.',mistake:'Опустить master fader и считать, что gain staging сделан, хотя отдельные дорожки уже в клипе.',skipWhen:'Почти никогда. Если работаете с уже сведённым stem — всё равно оставьте запас до потолка.',ready:'Пики mix bus далеко от 0 dBFS, запас слышен.'},
{id:'reference',kind:'conditional',short:'Референс',title:'Референс слушал на той же громкости',why:'Иначе «громче» кажется лучше.',lesson:'Референс нужен ушам, не анализатору. Те же мониторы и та же тихая громкость, что в «Послушать». Сравнивайте одинаковые секции. Иначе вы скопируете спектр и потеряете песню.',todo:['Слушайте на тех же мониторах и той же тихой громкости, что пункт «Послушать».','Выберите 2–3 близких трека того же жанра и плотности.','Выровняйте громкость (level-matched), не картинку анализатора.','Сравните куплет с куплетом, припев с припевом: баланс, низ, вокал, ширина.'],listen:'Понятно, где ваш микс тише, гуще или уже референса, без обмана громкостью.',mistake:'Подгонять спектр один в один и крутить EQ, пока «похоже на картинку».',skipWhen:'Нет честного референса под эту песню — лучше пропустить, чем сравнивать с чужим жанром.',ready:'2–3 близких трека сравнены level-matched, не по картинке анализатора.'},
{id:'mono',kind:'conditional',short:'Mono',title:'В mono на тихой громкости песня читается',why:'Маскировка и дыры в центре так видны быстрее EQ.',lesson:'Mono и тихая громкость показывают, что держится без stereo-эффектов. Если вокал, kick и бас пропадают, это баланс и фаза, не «мало Air». После фейдеров и панорамы проверьте mono ещё раз.',todo:['Суммируйте в mono (utility / mono check), не экспортируйте этот плагин.','Слушайте тихо: куплет и припев.','Заметьте, что пропадает: вокал, kick, бас, гитары.','После правок фейдеров и панорамы проверьте mono снова.'],listen:'Центр читается. Главные элементы не исчезают без ширины.',mistake:'Лечить пропавший центр widener или ещё одним stereo-эффектом.',skipWhen:'Материал заведомо mono — речь, подкаст, один голос. Пункт можно пропустить.',ready:'Вокал, kick и бас понятны без stereo-эффектов.'}
];
const PAN_GENRES={
 universal:{label:'Универсальная',hint:'База для любого микса: центр держит, край — для дублей и эффектов.',summary:'Ритм 80/80, оверхэды 85/85, room 70/70, бэки 50/50.',rhythm:80,acoustic:50,keys:40,pads:50,strings:50,brass:40,backs:50,hat:30,ride:30,toms:[35,45],oh:85,room:70,perc:45,off:[]},
 rock:{label:'Рок',hint:'Шире гитары и room; центр не трогать.',summary:'Ритм 80/80, оверхэды 90/90, room 80/80, бэки 60/60.',rhythm:80,acoustic:50,keys:40,pads:50,strings:50,brass:40,backs:60,hat:30,ride:30,toms:[30,45],oh:90,room:80,perc:45,off:['sub']},
 metal:{label:'Металл',hint:'Гитары на край, room суше, низ в центре.',summary:'Ритм 100/100, оверхэды 85/85, room 60/60, бэки 70/70.',rhythm:100,acoustic:55,keys:50,pads:60,strings:60,brass:50,backs:70,hat:30,ride:30,toms:[40,55],oh:85,room:60,perc:45,off:['sub']},
 pop:{label:'Поп',hint:'Центр важнее ширины; ширина приходит в припеве.',summary:'Ритм 80/80, оверхэды 80/80, room 60/60, бэки 50/50.',rhythm:80,acoustic:45,keys:35,pads:45,strings:45,brass:35,backs:50,hat:30,ride:30,toms:[30,45],oh:80,room:60,perc:40,off:['sub']},
 hiphop:{label:'Хип-хоп / R&B',hint:'808 и лид в центр; хэты, дубли и ад-либы — по сторонам.',summary:'808 в центр, хэт 40, бэки 50/50, room 50/50.',rhythm:70,acoustic:40,keys:30,pads:40,strings:40,brass:30,backs:50,adlibs:60,hat:40,ride:40,toms:[30,45],oh:70,room:50,perc:35,off:[],tip:'Дубли вокала 15–30, ад-либы 40–80; хэт-роллы можно двигать автоматизацией, но центр держите.'},
 electronic:{label:'Электроника',hint:'Пэды шире, низ и лид — в центре.',summary:'Пэды 60/60, оверхэды 70/70, room 50/50, бэки 45/45.',rhythm:70,acoustic:40,keys:35,pads:60,strings:45,brass:35,backs:45,hat:30,ride:30,toms:[35,45],oh:70,room:50,perc:45,off:[],tip:'Синты и пэды — на ширину, но kick, sub и лид-вокал оставьте в центре.'},
 jazz:{label:'Джаз / акустика',hint:'Натуральная сцена: умеренная ширина, ride и хэт в стороны.',summary:'Ритм 60/60, оверхэды 75/75, room 60/60, бэки 40/40.',rhythm:60,acoustic:40,keys:35,pads:40,strings:40,brass:30,backs:40,hat:25,ride:25,toms:[30,40],oh:75,room:60,perc:40,off:['sub'],tip:'Меньше ширины, больше воздуха: room и оверхэды дают сцену, а не эффект.'},
 latin:{label:'Latin / reggaeton',hint:'Дембоу и перрео — по сторонам, 808 и лид — в центр.',summary:'Ритм 70/70, оверхэды 70/70, room 55/55, перкуссия 50/50.',rhythm:70,acoustic:50,keys:35,pads:45,strings:40,brass:45,backs:45,adlibs:55,hat:30,ride:30,toms:[30,45],oh:70,room:55,perc:50,off:[],tip:'Дембоу/перрео и шейкер — 30–50, но не шире оверхэдов; 808 mono; куатро/гитары 50–70; духовые 40–60.'},
 country:{label:'Кантри / фолк',hint:'Акустика шире электрики; банджо, мандолина и fiddle — по сторонам.',summary:'Ритм 70/70, акустика 50/50, оверхэды 75/75, room 65/65.',rhythm:70,acoustic:50,keys:35,pads:30,strings:45,brass:30,backs:50,adlibs:35,hat:25,ride:25,toms:[30,40],oh:75,room:65,perc:45,off:['sub'],tip:'Акустику и банджо разводите реальными дублями; fiddle 30–50; бас в центр, низ не трогать.'},
 speech:{label:'Речь / подкаст',hint:'Только голос, музыка и FX; барабаны не используются.',summary:'Лид в центр, бэки 30/30, музыка 30/30, FX в центр.',rhythm:0,acoustic:0,keys:30,pads:0,strings:0,brass:0,backs:30,hat:0,ride:0,toms:[0,0],oh:0,room:0,perc:0,off:['kick','snare','hats','toms','overheads','room','perc','bass','sub','rhythm','acousticGtr','leadGtr','pads','strings','brass','adlibs'],tip:'Для чистого mono панорама не нужна — пункт можно пропустить.'}
};
const IMAGER_MODES={
 off:{label:'Выключен',hint:'Ширину делают только панорама и реальные дубли; Imager не нужен.',rows:{oh:'0',room:'0',rhythm:'0',keys:'0',pads:'0',strings:'0',brass:'0',backs:'0',adlibs:'0',fx:'0',master:'0'}},
 natural:{label:'Естественно',hint:'+10–25% к существующему стерео; сначала проверьте, что источник уже стерео.',rows:{oh:'105–115',room:'105–115',rhythm:'110–125',keys:'110–125',pads:'110–125',strings:'105–120',brass:'105–120',backs:'110–125',adlibs:'110–125',fx:'115–135',master:'0–3'}},
 wide:{label:'Широко',hint:'+25–45%; только поддержка, центр и низ не трогать.',rows:{oh:'115–125',room:'115–125',rhythm:'125–140',keys:'125–140',pads:'125–145',strings:'120–135',brass:'120–135',backs:'125–140',adlibs:'125–145',fx:'135–160',master:'0–5'}},
 extra:{label:'Очень широко',hint:'+40–80%; для пэдов и FX, проверять mono после каждого шага.',rows:{oh:'125–135',room:'125–135',rhythm:'140–155',keys:'140–155',pads:'145–165',strings:'135–150',brass:'135–150',backs:'140–155',adlibs:'145–165',fx:'160–180',master:'0–5'}}
};
const IMAGER_ROLES=[
 ['mono','Не расширять','бочка, малый, бас, 808, лид-вокал'],
 ['oh','Оверхэды / room','уже стерео; ширина по вкусу'],
 ['rhythm','Ритм-гитары','только реальные дубли'],
 ['keys','Клавиши','пиано, орган, синты'],
 ['pads','Пэды / атмосфера','ширина на пользу'],
 ['strings','Струнные / духовые','если они не в центре'],
 ['backs','Бэки / ад-либы','вокруг лида'],
 ['fx','FX / returns','шире всех'],
 ['master','Master','лучше 0–5, не лечить микс']
];
function panCfg(){return PAN_GENRES[state.panStyle]||PAN_GENRES.universal}
function panX(side,amount){const a=Math.max(0,Math.min(100,Number(amount)||0));return side==='L'?50-a/2:side==='R'?50+a/2:50}
function panDotHTML(d,lane){
 const x=panX(d.side,d.amount),num=d.side==='C'?'C':d.side+d.amount,cls=['pan-dot',d.kind||'',d.side==='C'?'center':''].filter(Boolean).join(' ');
 return `<span class="${cls}" style="--x:${x}%;--dy:${(d.lane??lane)?9:-9}px" title="${esc(d.label+': '+(d.side==='C'?'центр':d.side+d.amount))}"><b>${esc(d.label)}</b><i>${esc(num)}</i></span>`
}
function panPair(label,amount,kind){
 return [{label,side:'L',amount,kind,lane:0},{label,side:'R',amount,kind,lane:1}]
}
function panGuitars(amount){
 const a=Math.max(0,Math.min(100,Number(amount)||0));
 if(state.panGtr===3)return [{label:'Ритм',side:'L',amount:a,lane:0},{label:'Ритм',side:'C',amount:0,lane:0},{label:'Ритм',side:'R',amount:a,lane:0}];
 if(state.panGtr===4){const inner=Math.max(15,Math.round(a*0.55));return [{label:'Ритм',side:'L',amount:a,lane:0},{label:'Ритм',side:'L',amount:inner,lane:1},{label:'Ритм',side:'R',amount:inner,lane:1},{label:'Ритм',side:'R',amount:a,lane:0}]}
 return panPair('Ритм',a)
}
function panRowHTML(id,label,sub,dots,off=false){
 return `<div class="pan-row${off?' off':''}" data-pan-role="${id}"><div class="pan-row-label">${esc(label)}${sub?`<span>${esc(sub)}</span>`:''}</div><div class="pan-field">${off?'<span class="pan-empty">не используется</span>':dots.map((d,i)=>panDotHTML(d,d.lane??i%2)).join('')}</div></div>`
}
function panGroupHTML(title,note){
 return `<div class="pan-group"><b>${esc(title)}</b><span>${esc(note)}</span></div>`
}
function panMemoHTML(){
 const c=panCfg(),audience=state.panView==='audience',hat=audience?'R':'L',floor=audience?'L':'R',off=new Set(c.off||[]),isOff=id=>off.has(id);
 const R=(id,label,sub,dots)=>isOff(id)&&state.panHideOff?'':panRowHTML(id,label,sub,isOff(id)?[]:dots,isOff(id));
 const G=(title,note,items)=>{const list=items.filter(Boolean);return list.length?panGroupHTML(title,note)+list.join(''):''};
 const axis=[['L 100','0%'],['L 50','25%'],['Центр','50%'],['R 50','75%'],['R 100','100%']].map(([t,x])=>`<span style="left:${x}">${t}</span>`).join('');
 const genres=Object.entries(PAN_GENRES).map(([id,g])=>`<option value="${id}" ${state.panStyle===id?'selected':''}>${esc(g.label)}</option>`).join('');
 const gtrButtons=[[2,'2 дубля'],[3,'3 дорожки'],[4,'4 дубля']].map(([n,t])=>`<button type="button" data-pan-gtr="${n}" aria-pressed="${state.panGtr===n}">${t}</button>`).join('');
 const gtrSub=state.panGtr===3?'L / C / R':state.panGtr===4?'две пары':'L / R';
 const gtrNote=state.panGtr===3?'3 дорожки: L, C, R. Центральная — отдельная партия или тейк, не копия; она не должна отбирать центр у лид-вокала.':state.panGtr===4?'4 дубля: две пары L/R. Внешняя пара шире, внутренняя уже; все четыре — разные тейки.':'2 дубля: L/R, разные тейки. Копия одного тейка влево-вправо — не дубль.';
 const imager=IMAGER_MODES[state.imagerMode]||IMAGER_MODES.natural;
 const imagerButtons=Object.entries(IMAGER_MODES).map(([id,m])=>`<button type="button" data-imager-mode="${id}" aria-pressed="${state.imagerMode===id}">${esc(m.label)}</button>`).join('');
 const imagerRows=IMAGER_ROLES.map(([id,label,note])=>`<tr class="${id==='mono'?'mono':''}"><td><b>${esc(label)}</b><span>${esc(note)}</span></td><td>${id==='mono'?'0 / bypass':esc(imager.rows[id])}</td></tr>`).join('');
 const imagerHTML=`<details class="pan-imager" open><summary>Imager / ширина: что расширять, а что оставить mono</summary><div class="pan-controls imager-controls"><div class="pan-control-group"><span>Режим ширины</span><div class="pan-seg" role="group" aria-label="Режим Imager">${imagerButtons}</div></div><div class="pan-current"><span class="badge main">${esc(imager.label)}</span><span class="badge">ширина в % от оригинала</span></div></div><p class="pan-note"><b>${esc(imager.label)}:</b> ${esc(imager.hint)}</p><div class="imager-table-wrap"><table class="imager-table"><thead><tr><th>Источник</th><th>Ширина</th></tr></thead><tbody>${imagerRows}</tbody></table></div><p class="pan-note"><b>Stereoize:</b> только для моно-источника: Mode II, Width 50–60%, потом время. Width — это mid/side: +100% поднимает side до +6 dB, −100% делает mono.</p><p class="pan-note"><b>Корреляция:</b> трек > +0.3, микс > +0.5. Ниже 120 Гц — mono; на master — 0–5% и без Stereoize.</p><ul class="imager-rules"><li>Не ставить Imager на kick, snare, bass, 808 и лид-вокал.</li><li>Не складывать width на width: widened synth + chorus + wide reverb.</li><li>Сначала EQ и compression, потом Imager; после каждого шага — mono.</li><li>Однополосный Imager поднимает и side ниже 120 Гц — сначала M/S EQ, потом ширина.</li></ul></details>`;
 const rows=[
  G('Ритм-секция','барабаны и перкуссия',[
   R('kick','Бочка','центр',[{label:'Kick',side:'C',amount:0}]),
   R('snare','Малый','центр',[{label:'Snare',side:'C',amount:0}]),
   R('hats','Хэт / ride','стороны',[{label:'Хэт',side:hat,amount:c.hat,kind:'drum',lane:0},{label:'Ride',side:hat==='L'?'R':'L',amount:c.ride,kind:'drum',lane:1}]),
   R('toms','Томы','high / floor',[{label:'Том 1',side:hat,amount:c.toms[0],kind:'drum',lane:0},{label:'Том 2',side:floor,amount:c.toms[1],kind:'drum',lane:1}]),
   R('overheads','Оверхэды','L / R',panPair('OH',c.oh,'oh')),
   R('room','Room','L / R',panPair('Room',c.room,'room')),
   R('perc','Перкуссия','шейкер, тамбурин',panPair('Перк',c.perc))
  ]),
  G('Низ','ниже 100–120 Гц — только центр',[
   R('bass','Бас-гитара','центр',[{label:'Bass',side:'C',amount:0}]),
   R('sub','808 / sub','центр',[{label:'808 / sub',side:'C',amount:0}])
  ]),
  G('Гитары','реальные дубли, не копия',[
   R('rhythm','Ритм-гитары',gtrSub,panGuitars(c.rhythm)),
   R('acousticGtr','Акустика / чистые','L / R',panPair('Акуст',c.acoustic)),
   R('leadGtr','Лид-гитара / соло','центр',[{label:'Лид',side:'C',amount:0}])
  ]),
  G('Клавиши и струнные','ширина по роли',[
   R('keys','Пиано / клавиши','L / R',panPair('Клавиши',c.keys)),
   R('pads','Синты / пэды','L / R',panPair('Пэды',c.pads)),
   R('strings','Струнные','L / R',panPair('Струнные',c.strings)),
   R('brass','Духовые','L / R',panPair('Духовые',c.brass))
  ]),
  G('Вокал','лид — всегда центр',[
   R('leadVocal','Лид-вокал','центр',[{label:'Lead vocal',side:'C',amount:0}]),
   R('backs','Бэки','L / R',panPair('Бэки',c.backs)),
   R('adlibs','Ад-либы / дубли','стороны',panPair('Ад-либы',c.adlibs??Math.round(c.backs*0.8)))
  ]),
  G('FX','пространство, не источник',[
   R('fx','FX / returns','центр',[{label:'FX / returns',side:'C',amount:0}])
  ])
 ].join('');
 return `<div class="pan-memo"><div class="pan-controls"><div class="pan-control-group"><span>Жанр / материал</span><select id="panGenre" class="pan-genre" aria-label="Жанр или материал">${genres}</select></div><div class="pan-control-group"><span>Перспектива</span><div class="pan-seg" role="group" aria-label="Перспектива барабанов"><button type="button" data-pan-view="audience" aria-pressed="${audience}">От зрителя</button><button type="button" data-pan-view="drummer" aria-pressed="${!audience}">От барабанщика</button></div></div><div class="pan-control-group"><span>Ритм-гитары</span><div class="pan-seg" role="group" aria-label="Схема ритм-гитар">${gtrButtons}</div></div></div><div class="pan-current"><span class="badge main">${esc(c.label)}</span><span class="badge">${esc(audience?'От зрителя: хэт справа':'От барабанщика: хэт слева')}</span><span class="badge">20 инструментов</span><span class="badge">цифра = % от центра</span><span class="badge">Imager: ${esc(imager.label)}</span>${off.size?`<button type="button" class="chip pan-hide" id="panHideOff" aria-pressed="${state.panHideOff}">${state.panHideOff?'Показать неиспользуемые':'Скрыть неиспользуемые'}</button>`:''}</div><div class="pan-map-scroll"><div class="pan-map" role="img" aria-label="Универсальная карта панорамы, жанр ${esc(c.label)}, перспектива ${esc(audience?'от зрителя':'от барабанщика')}"><div class="pan-axis"><div></div><div class="pan-axis-scale">${axis}</div></div>${rows}</div></div><p class="pan-note"><b>${esc(c.label)}:</b> ${esc(c.hint)} ${esc(c.summary)} ${audience?'Хэт справа, floor/том напротив — как слышит зритель.':'Хэт слева, floor/том напротив — как слышит барабанщик.'} Одна перспектива на весь трек.</p><p class="pan-note"><b>Гитары:</b> ${esc(gtrNote)}</p>${c.tip?`<p class="pan-note"><b>Подсказка:</b> ${esc(c.tip)}</p>`:''}<ol class="pan-rules"><li><b>Центр — опора.</b> Kick, snare, bass, 808 и lead vocal в 0. Ширина не должна «размазывать» центр.</li><li><b>Ритм-гитары — реальные дубли.</b> ${state.panGtr===3?'L / C / R: центральная дорожка — отдельная партия, не копия.':state.panGtr===4?'Две пары L/R: внешняя шире, внутренняя уже.':'L/R: два разных тейка, не копия.'} ${c.rhythm?`${c.rhythm}/${c.rhythm}`:'Если гитары есть — по ситуации'} — край; копия одного тейка или widener не считается.</li><li><b>Край — для дублей и эффектов.</b> Оверхэды, room, широкие бэки, пэды и струнные; лид и низ туда не ставить.</li><li><b>Низ — в центр.</b> Всё ниже 100–120 Гц держите в mono: иначе клуб и телефон теряют опору.</li><li><b>Одна перспектива барабанов.</b> Хэт и floor tom не переставлять между секциями и дублями.</li><li><b>Mono и уровень после pan law.</b> После сдвига проверьте mono и выровняйте громкость: hard-pan дублей в mono теряет около 3 dB.</li></ol><details class="pan-flags"><summary>6 красных флагов — когда панорама врёт</summary><ul><li>«Шире» слышно только в stereo, а в mono центр провалился.</li><li>Один тейк размножен влево-вправо или стоит Haas/widener вместо дубля.</li><li>Хэт, гитара и шейкер в одной точке и борются за одно место.</li><li>Томы и room разведены шире оверхэдов — барабаны «перепанорамированы».</li><li>Kick, bass, 808 или sub уехали в сторону.</li><li>После pan law один дубль тише другого, и это списывают на «характер».</li></ul></details><details class="pan-reaper"><summary>REAPER: pan law и stereo / dual pan</summary><ul><li><b>Pan law</b> задаётся в Project settings → Advanced. Менять его в готовом проекте — значит менять баланс; выберите один закон до сведения.</li><li><b>Track pan</b> у стерео-источника работает как balance. <b>Stereo pan</b> и <b>Dual pan</b> двигают стороны отдельно; для моно-дублей обычно достаточно обычного pan.</li><li><b>Mono</b>: кнопка Mono на master или плагин-коррелятор; после широких дублей проверьте центр и низ.</li><li><b>Width</b> сужает или расширяет стерео-источник, но не заменяет панорамирование и не создаёт дубль.</li></ul></details>${imagerHTML}<div class="pan-src">Общие принципы панорамы и ширины, жанровая практика и документация Imager; цифры — старт, а не догма. Проверяйте на своём материале и в mono.<details><summary>Источники</summary><ul><li><a target="_blank" rel="noopener noreferrer" href="https://audiospectra.net/instrument-panning-cheat-sheet/">AudioSpectra — instrument panning cheat sheet</a></li><li><a target="_blank" rel="noopener noreferrer" href="https://www.izotope.com/en/learn/10-tips-for-better-mixes-through-panning.html">iZotope — 10 tips for better mixes through panning</a></li><li><a target="_blank" rel="noopener noreferrer" href="https://www.makingascene.org/panning-strategies-creating-width-without-losing-focus/">Making a Scene — width without losing focus</a></li><li><a target="_blank" rel="noopener noreferrer" href="https://mixinggpt.com/blog/how-to-mix-trap-beats">MixingGPT — trap beats: 808, hi-hats, stacks</a></li><li><a target="_blank" rel="noopener noreferrer" href="https://integraudio.com/mixing-metal-rock-drums/">Integraudio — mixing metal/rock drums</a></li><li><a target="_blank" rel="noopener noreferrer" href="https://soundslikeyoumusic.com/learn/mono-compatibility">Sounds Like You — mono compatibility</a></li><li><a target="_blank" rel="noopener noreferrer" href="https://www.izotope.com/community/blog/6-tips-for-using-imager-in-ozone-9">iZotope — 6 tips for using Imager in Ozone 9</a></li><li><a target="_blank" rel="noopener noreferrer" href="https://s3.amazonaws.com/izotopedownloads/docs/ozone9/en/imager/index.html">iZotope — Ozone 9 Imager: Width, Stereoize, Correlation</a></li><li><a target="_blank" rel="noopener noreferrer" href="https://soundslikeyoumusic.com/learn/stereo-width">Sounds Like You — stereo width</a></li><li><a target="_blank" rel="noopener noreferrer" href="https://kernaudio.io/guides/stereo/stereo-on-individual-tracks">Kern Audio — stereo on individual tracks</a></li><li><a target="_blank" rel="noopener noreferrer" href="https://mixanalytic.com/blog/stereo-width-measurement-explained-for-audio-pros">Mixanalytic — stereo width measurement</a></li><li><a target="_blank" rel="noopener noreferrer" href="https://bchillmix.com/blogs/news/mastering-stereo-width-how-wide-should-your-master-be">Bchillmix — how wide should your master be</a></li></ul></details></div><button class="chip pan-guide-link" data-open-guide="pan">Гайд «Панорама и стерео» →</button></div>`
}
function sessionStatus(id){return state.sessionChecks[id]||''}
function sessionSet(id,val){if(sessionStatus(id)===val)delete state.sessionChecks[id];else state.sessionChecks[id]=val;safeStore.set('pn-session-checks',state.sessionChecks);renderContent()}
function sessionLeadOptions(){const names=new Set(DB.sources.map(s=>s.name));return SESSION_LEADS.filter(n=>names.has(n))}
function sessionStats(){const base=SESSION_CHECKS.filter(x=>x.kind==='base'),extra=SESSION_CHECKS.filter(x=>x.kind!=='base'),baseDone=base.filter(x=>sessionStatus(x.id)==='done').length,extraReady=extra.filter(x=>['done','skip'].includes(sessionStatus(x.id))).length,done=SESSION_CHECKS.filter(x=>sessionStatus(x.id)==='done').length,skip=SESSION_CHECKS.filter(x=>sessionStatus(x.id)==='skip').length;return {done,skip,baseDone,baseTotal:base.length,extraReady,extraTotal:extra.length,ready:baseDone===base.length,total:SESSION_CHECKS.length}}
function sessionProgressLabel(){const st=sessionStats(),lead=state.sessionLead;return (st.ready?'База закрыта, можно к источникам':`База ${st.baseDone} из ${st.baseTotal}`)+(lead?' · '+lead:'')}
function sessionTodoHTML(item){if(item.blocks)return item.blocks.map(b=>`<p><b>${esc(b.title)}</b></p><ol class="check-todo">${b.todo.map(x=>`<li>${esc(x)}</li>`).join('')}</ol>`).join('');return `<p><b>Что сделать</b></p><ol class="check-todo">${item.todo.map(x=>`<li>${esc(x)}</li>`).join('')}</ol>`}
function sessionLeadHTML(item){if(item.id!=='song')return'';const cur=state.sessionLead||'';return `<div class="field" style="margin-top:12px"><label>Главный элемент</label><select id="sessionLead"><option value="">Не выбран</option>${sessionLeadOptions().map(n=>`<option value="${esc(n)}" ${cur===n?'selected':''}>${esc(n)}</option>`).join('')}</select></div>`}
function sessionToolsHTML(item){if(!item.tools||!item.tools.length)return'';return `<div class="notice" style="margin-top:10px"><b>${esc(item.toolsTitle||'Плагины для этого шага')}</b><p class="muted">${esc(item.toolsNote||'')}</p>${masterToolChips(item.tools)}</div>`}
function clampBpm(v){const n=Math.round(Number(v)||0);return n>=30&&n<=300?n:0}
function bpmMsFor(bpm,mult){return bpm?Math.round(60000/bpm*mult):0}
function bpmToolHTML(){const bpm=clampBpm(state.sessionBpm);const rowsData=[['1/4',1,'Delay в четверть, темповая задержка'],['1/4 с точкой',1.5,'Широкий ритмический delay'],['1/8',0.5,'Частый повтор, 1/8 delay'],['1/8 с точкой',0.75,'Классический dotted delay'],['1/8 триоль',1/3,'Свинг и шаффл'],['1/16',0.25,'Pre-delay реверба, короткий слэп']];const rows=rowsData.map(([label,mult,use])=>`<tr><td>${label}</td><td data-bpm-cell="${mult}">${bpm?bpmMsFor(bpm,mult)+' мс':'—'}</td><td>${use}</td></tr>`).join('');return `<div class="bpm-tool"><div class="bpm-head"><label for="bpmInput">BPM песни</label><input id="bpmInput" type="number" inputmode="numeric" min="30" max="300" step="1" value="${bpm||''}" placeholder="например 92"><button class="ghost" type="button" id="bpmTap">Тап по доле</button><button class="ghost" type="button" id="bpmClear">Сброс</button><span class="bpm-now" id="bpmNow">${bpm?bpm+' BPM':'темп не задан'}</span></div><p class="muted" id="bpmHint">${bpm?'Время ниже посчитано от этого темпа. Сверьте с тем, что стоит в DAW.':'Введите темп или протапайте четыре доли — таблица посчитает задержки.'}</p><table class="bpm-table"><thead><tr><th>Доля</th><th>Время</th><th>Где пригодится</th></tr></thead><tbody>${rows}</tbody></table><p class="muted">Half-time — это тот же темп, но счёт вдвое реже; double-time — вдвое чаще. Меняется счёт, а не BPM.</p></div>`}
function paintBpm(){const bpm=clampBpm(state.sessionBpm);const inp=$('#bpmInput');if(inp&&document.activeElement!==inp)inp.value=bpm||'';const now=$('#bpmNow');if(now)now.textContent=bpm?bpm+' BPM':'темп не задан';const hint=$('#bpmHint');if(hint)hint.textContent=bpm?'Время ниже посчитано от этого темпа. Сверьте с тем, что стоит в DAW.':'Введите темп или протапайте четыре доли — таблица посчитает задержки.';$$('[data-bpm-cell]').forEach(el=>{const m=Number(el.dataset.bpmCell);el.textContent=bpm?bpmMsFor(bpm,m)+' мс':'—'})}
function bpmTap(){const perf=typeof performance!=='undefined'&&performance&&typeof performance.now==='function'?performance.now():Date.now();const taps=state.bpmTaps=Array.isArray(state.bpmTaps)?state.bpmTaps:[];if(taps.length&&perf-taps[taps.length-1]>2000)taps.length=0;taps.push(perf);while(taps.length>6)taps.shift();if(taps.length>=2){const spans=[];for(let i=1;i<taps.length;i+=1)spans.push(taps[i]-taps[i-1]);spans.sort((a,b)=>a-b);const med=spans[Math.floor(spans.length/2)];const bpm=clampBpm(60000/med);if(bpm){state.sessionBpm=bpm;safeStore.set('pn-session-bpm',bpm)}}paintBpm()}
function sessionItemHTML(item,i){const s=sessionStatus(item.id);return `<article class="check-item ${s}"><div class="check-head"><input type="checkbox" data-check="${item.id}" ${s==='done'?'checked':''} aria-label="${esc(item.title)}"><div><div class="badges"><span class="badge">${i+1}</span><span class="badge ${item.kind==='base'?'start':'conditional'}">${item.kind==='base'?'БАЗА':'УСЛОВНЫЙ'}</span>${s==='done'?'<span class="badge main">СДЕЛАНО</span>':s==='skip'?'<span class="badge conditional">ПРОПУЩЕНО</span>':'<span class="badge">ЖДЁТ</span>'}</div><h3>${esc(item.title)}</h3><p>${esc(item.why)}</p></div><button class="ghost" data-skip="${item.id}">${s==='skip'?'Вернуть':'Не нужно'}</button></div><div class="check-lesson"><p>${esc(item.lesson)}</p>${sessionTodoHTML(item)}${sessionToolsHTML(item)}${sessionLeadHTML(item)}${item.id==='pan'?panMemoHTML():''}${item.id==='tempo'?bpmToolHTML():''}<div class="step-facts"><div class="step-fact"><b>Что слушать</b><br>${esc(item.listen)}</div><div class="step-fact skip"><b>Типичная ошибка</b><br>${esc(item.mistake)}</div><div class="step-fact skip"><b>Когда пропустить</b><br>${esc(item.skipWhen)}</div><div class="step-fact"><b>Как понять, что готово</b><br>${esc(item.ready)}</div></div></div></article>`}
function sessionView(){const st=sessionStats(),lead=state.sessionLead;return `<div class="section-head"><div><h2>Сессия — до плагинов</h2><p>Сведение начинается не со стойки. Отметьте, что уже сделано; ненужное пропустите.</p></div><div class="count">${sessionProgressLabel()}</div></div><div class="notice"><b>Это чеклист подготовки, не рецепт микса.</b> Короткий урок до стойки: собрать → темп → послушать → прибрать → фаза → фейдеры → панорама → headroom → референс → mono. Плагины — после того, как песня читается на фейдерах.</div><div class="session-order">${SESSION_CHECKS.map((item,i)=>{const s=sessionStatus(item.id);return `<span class="badge ${s==='done'?'main':s==='skip'?'conditional':item.kind==='base'?'start':''}">${i+1} ${esc(item.short)}</span>`}).join('')}</div><div class="check-list" style="margin-top:14px">${SESSION_CHECKS.map(sessionItemHTML).join('')}</div>${masterControlHTML(true)}${st.ready?`<div class="notice" style="margin-top:16px;border-color:rgba(89,214,139,.3);background:rgba(89,214,139,.08);color:#9be7b6"><b>Можно переходить к источникам.</b> ${lead?`Дальше — цепочка для ${esc(lead)}.`:'База закрыта. Выберите главный элемент выше, если хотите сразу его цепочку.'}</div>`:`<div class="notice" style="margin-top:16px">Сначала закройте базовые пункты галочкой. «Не нужно» на базе не открывает переход. Условные — phase, панорама, референс, mono — пропускайте, если их нет.</div>`}<div class="toolbar"><button class="primary" id="sessionToWizard">${lead?'К цепочке для '+esc(lead):'К источникам и цепочкам'}</button><button class="ghost" data-go="sources">Все источники</button><button class="ghost" data-go="plugins">Каталог</button><button class="ghost" id="resetSession">Сбросить чеклист</button></div>`}
function openSessionNext(){const src=DB.sources.find(s=>s.name===state.sessionLead);if(src){state.wizardGroup=src.group;state.wizardSource=src.name;state.wizardPreset='';state.wizardStep=3}else{state.wizardStep=1}state.view='wizard';render()}
function attachSession(){$$('[data-check]').forEach(el=>el.onchange=()=>sessionSet(el.dataset.check,'done'));$$('[data-skip]').forEach(b=>b.onclick=()=>sessionSet(b.dataset.skip,'skip'));const pg=$('#panGenre');if(pg)pg.onchange=()=>{state.panStyle=PAN_GENRES[pg.value]?pg.value:'universal';safeStore.set('pn-pan-style',state.panStyle);renderContent()};$$('[data-pan-view]').forEach(b=>b.onclick=()=>{state.panView=b.dataset.panView==='drummer'?'drummer':'audience';safeStore.set('pn-pan-view',state.panView);renderContent()});$$('[data-pan-gtr]').forEach(b=>b.onclick=()=>{state.panGtr=[2,3,4].includes(Number(b.dataset.panGtr))?Number(b.dataset.panGtr):2;safeStore.set('pn-pan-gtr',state.panGtr);renderContent()});$$('[data-imager-mode]').forEach(b=>b.onclick=()=>{state.imagerMode=IMAGER_MODES[b.dataset.imagerMode]?b.dataset.imagerMode:'natural';safeStore.set('pn-imager-mode',state.imagerMode);renderContent()});const ph=$('#panHideOff');if(ph)ph.onclick=()=>{state.panHideOff=!state.panHideOff;safeStore.set('pn-pan-hide-off',state.panHideOff);renderContent()};const lead=$('#sessionLead');if(lead)lead.onchange=()=>{state.sessionLead=lead.value;safeStore.set('pn-session-lead',state.sessionLead);safeStore.set('pn-session-bpm',state.sessionBpm);renderContent()};const bi=$('#bpmInput');if(bi){bi.onchange=()=>{const next=clampBpm(bi.value);if(!next){bi.value=state.sessionBpm||'';paintBpm();return}state.sessionBpm=next;safeStore.set('pn-session-bpm',next);bi.value=next;paintBpm()};bi.onkeydown=e=>{if(e.key==='Enter'){e.preventDefault();bi.blur()}}}const bt=$('#bpmTap');if(bt)bt.onclick=bpmTap;const bc=$('#bpmClear');if(bc)bc.onclick=()=>{state.sessionBpm=0;state.bpmTaps=[];safeStore.set('pn-session-bpm',0);paintBpm()};const go=$('#sessionToWizard');if(go)go.onclick=openSessionNext;const rs=$('#resetSession');if(rs)rs.onclick=()=>{if(!confirm('Сбросить весь чеклист подготовки?'))return;state.sessionChecks={};state.sessionLead='';safeStore.set('pn-session-checks',{});safeStore.set('pn-session-lead','');renderContent()}}
function attachFilters(){
  const map=[['catFilter','category'],['famFilter','family'],['srcFilter','source'],['priFilter','priority']];
  map.forEach(([id,k])=>{const el=$('#'+id);if(el)el.onchange=()=>{state[k]=el.value;state.catalogLimit=24;if(k==='category')state.family='';renderContent();requestAnimationFrame(()=>$('#'+id)?.focus())}});
  const multi=[['devFilter','developer'],['levelFilter','levelFilter'],['statusFilter','statusFilter'],['charFilter','charFilter']];
  multi.forEach(([id,k])=>{
    const box=$('#'+id);if(!box)return;
    const commit=(values)=>{const snap=mfSnapshot(id);state[k]=values;state.multiOpen=id;state.catalogLimit=24;renderContent();requestAnimationFrame(()=>mfRestore(id,snap))};
    $$(`[data-mf="${id}"]`).forEach(cb=>cb.onchange=()=>commit($$(`[data-mf="${id}"]:checked`).map(x=>x.value)));
    const all=box.querySelector('[data-mf-all]');
    if(all)all.onclick=(e)=>{e.preventDefault();commit($$(`[data-mf="${id}"]`).map(x=>x.value))};
    const clear=box.querySelector('[data-mf-clear]');
    if(clear)clear.onclick=(e)=>{e.preventDefault();commit([])};
    const search=box.querySelector('[data-mf-search]');
    if(search)search.oninput=()=>{const q=search.value.trim().toLocaleLowerCase('ru');box.querySelectorAll('.mf-row').forEach(row=>{row.hidden=!!q&&!row.dataset.mfText.includes(q)})};
    const sum=box.querySelector('summary');
    if(sum)sum.onclick=()=>{requestAnimationFrame(()=>{state.multiOpen=box.open?box.id:''})};box.addEventListener('toggle',()=>{state.multiOpen=box.open?box.id:''});
  });
  $$('[data-clear-filter]').forEach(b=>b.onclick=()=>{
    const k=b.dataset.clearFilter,v=b.dataset.clearValue;
    if(Array.isArray(state[k]))state[k]=v?state[k].filter(x=>x!==v):[];
    else state[k]='';
    state.catalogLimit=24;if(k==='category')state.family='';renderContent()
  });
  const clearAll=$('#clearAllFilters');
  if(clearAll)clearAll.onclick=()=>{
    ['category','family','source','developer','priority','levelFilter','statusFilter','charFilter','action'].forEach(k=>{state[k]=Array.isArray(state[k])?[]:''});
    state.catalogLimit=24;renderContent();toast('Фильтры сброшены')
  }
}

function ruNoun(n,one,few,many){const n10=n%10,n100=n%100;if(n10===1&&n100!==11)return one;if(n10>=2&&n10<=4&&(n100<10||n100>=20))return few;return many}
function simpleDashboard(){return `<section class="hero"><div><div class="badges"><span class="badge main">OFFLINE</span><span class="badge">${DB.plugins.length} ${ruNoun(DB.plugins.length,'плагин','плагина','плагинов')} · ${DB.sources.length} источника</span></div><h2>Что вы хотите сделать?</h2><p>Сведение начинается не с плагинов. Сначала чеклист сессии, потом цепочка для источника. Если не знаете, с чего начать, — откройте «Сессию».</p><div class="toolbar" style="margin-top:14px"><button class="primary" data-go="session">✓ Начать с сессии</button><button class="ghost" data-go="plugins">Открыть каталог</button><button class="ghost" data-go="mixorder">≡ Порядок сведения</button><button class="ghost" data-go="builder">＋ Собрать цепочку</button></div></div><div class="stats"><div class="stat"><b>${DB.plugins.length}</b><span>${ruNoun(DB.plugins.length,'плагин','плагина','плагинов')}</span></div><div class="stat"><b>${DB.families.length}</b><span>смысловых семейств</span></div><div class="stat"><b>${DB.sources.length}</b><span>источников</span></div><div class="stat"><b>${DB.chains.length}</b><span>готовых цепочек</span></div></div></section><div class="choice-grid" style="margin-top:16px"><button class="choice-card" data-go="session"><h3>✓ Сессия — до плагинов</h3><p>${sessionProgressLabel()}. Короткий урок: собрать, слушать, прибрать, фейдеры, headroom.</p></button><button class="choice-card" data-go="wizard"><h3>◎ Подобрать цепочку</h3><p>Группа → источник → три пресета → готовая цепочка.</p></button><button class="choice-card" data-go="plugins"><h3>◫ Найти плагин</h3><p>Поиск по названию, задаче или источнику. 24 карточки на странице, дальше — «Показать ещё».</p></button><button class="choice-card" data-go="builder"><h3>＋ Своя цепочка</h3><p>Выберите инструмент и соберите цепь. Продвинутые поля спрятаны в «Дополнительно».</p></button><button class="choice-card" data-go="ai"><h3>✦ Спросить локальный ИИ</h3><p>Объяснить цепочку, порядок и стартовые настройки. Без облачного сервера.</p></button><button class="choice-card" data-go="glossary"><h3>? Словарь</h3><p>Понятные объяснения английских терминов.</p></button></div><div class="section-head"><div><h3>Все разделы</h3><p>Источники, семейства, готовые цепочки и действия — в одном каталоге.</p></div></div><div class="toolbar"><button class="ghost" data-go="sources">◉ Источники</button><button class="ghost" data-go="families">▦ Семейства</button><button class="ghost" data-go="chains">⇢ Готовые цепочки</button><button class="ghost" data-go="actions">◆ Что сделать</button><button class="ghost" data-go="compare">⇄ Сравнить плагины</button><button class="ghost" data-go="guides">▤ Основы сведения</button></div>`}
function moreView(){return `<div class="section-head"><div><h2>Ещё</h2><p>Дополнительные разделы без перегрузки основной навигации.</p></div></div><div class="choice-grid"><button class="choice-card" data-go="session"><h3>✓ Сессия</h3><p>${sessionProgressLabel()}. Урок до плагинов: собрать, слушать, фейдеры, референс.</p></button><button class="choice-card" data-go="saved"><h3>▤ Мои цепочки</h3><p>Сохранение, загрузка, переименование, дубликаты и экспорт.</p></button><button class="choice-card" data-go="ai"><h3>✦ Локальный ИИ</h3><p>Qwen3.5 2B объясняет цепочки и Controls без облачного сервера.</p></button><button class="choice-card" data-go="favorites"><h3>★ Избранное</h3><p>Быстрый доступ к отмеченным плагинам.</p></button><button class="choice-card" data-go="glossary"><h3>? Словарь</h3><p>Русские объяснения английских терминов.</p></button><button class="choice-card" id="moreExportData"><h3>↓ Резервная копия</h3><p>Сохранить избранное, заметки и цепочки в один JSON-файл.</p></button><button class="choice-card" id="moreImportData"><h3>↑ Восстановить данные</h3><p>Проверить и загрузить ранее сохранённую резервную копию.</p></button><button class="choice-card" data-go="compare"><h3>⇄ Сравнение</h3><p>Сопоставить до четырёх плагинов.</p></button><button class="choice-card" data-go="about"><h3>ⓘ О программе</h3><p>Версия, обновление изнутри, где лежат ваши данные и резервные копии.</p></button><input type="file" id="moreImportFile" accept="application/json,.json" hidden></div>`}
function dashboard(){return simpleDashboard()}
function sourceCard(s){return `<article class="source-card" data-open-source="${esc(s.name)}" tabindex="0" role="button" aria-label="Открыть плагины для ${esc(srcRu(s.name))}"><h3>${esc(srcRu(s.name))}</h3><p>${s.count} вариантов · ${s.tasks.length} этапов</p><div class="task-list">${s.tasks.slice(0,6).map(t=>`<span>${esc(taskRu(t.task))}</span>`).join('')}</div></article>`}
function actionCard(a,i){const count=DB.plugins.filter(p=>pluginActions(p).includes(a.id)).length;return `<article class="card action-card" data-action-open="${a.id}" tabindex="0" role="button" aria-label="Действие ${esc(a.title)}; Enter открывает список"><div class="number">${i+1}</div><div class="card-top"><div><h3>${esc(a.title)}</h3><div class="dev">${count} плагинов</div></div></div><p class="desc" style="display:block">${esc(a.desc)}</p><div class="badges">${a.terms.map(termChip).join('')}</div></article>`}
function actionsView(){return `<div class="section-head"><div><h2>Что вы хотите сделать?</h2><p>Наведите на английский термин или нажмите на него, чтобы увидеть простое объяснение.</p></div></div><div class="grid">${actionDefs.map((a,i)=>actionCard(a,i)).join('')}</div>`}
function glossaryView(){const q=state.glossaryQuery.trim().toLocaleLowerCase('ru'),items=GLOSSARY.filter(g=>!q||[g.term,g.ru,g.desc,g.group].join(' ').toLocaleLowerCase('ru').includes(q));const groups=[...new Set(items.map(g=>g.group))];return `<div class="section-head"><div><h2>Словарь английских терминов</h2><p>${GLOSSARY.length} коротких объяснений: что означает термин и что он делает со звуком.</p></div><div class="count">Найдено: ${items.length}</div></div><div class="search" style="margin-bottom:18px"><input id="glossarySearch" placeholder="Например: Attack, насыщение, фаза…" value="${esc(state.glossaryQuery)}"></div>${groups.map(group=>`<div class="section-head"><div><h3>${esc(group)}</h3></div></div><div class="glossary-grid">${items.filter(g=>g.group===group).map(g=>`<article class="glossary-card"><div class="dev">${esc(g.group)}</div><h3>${esc(g.term)} — ${esc(g.ru)}</h3><p>${esc(g.desc)}</p></article>`).join('')}</div>`).join('')}`}
function pluginsView(){const all=filtered(),descOnly=state.query.trim()?descOnlyMatches(state.source):[],main=state.category?all.filter(p=>p.category===state.category):all,also=state.category?all.filter(p=>p.category!==state.category):[],uni=(state.source&&state.source!=='__any__'&&state.source!=='__none__')?filteredFor('__any__').filter(p=>!state.category||p.category===state.category):[],uniHTML=uni.length?`<details class="uni-block"><summary><b>Работает с любым источником · ${uni.length}</b><span class="muted"> — EQ, канальные стрипы, чистка, эффекты для любой дорожки</span></summary><p class="muted" style="margin:10px 0">Эти инструменты не привязаны к конкретному источнику: ставьте их на проблемную дорожку или шину.</p><div class="grid">${uni.map(pluginCard).join('')}</div></details>`:'',limit=Math.min(state.catalogLimit||24,main.length),arr=main.slice(0,limit),more=main.length>limit;return `<div class="section-head"><div><h2>${state.view==='favorites'?'Избранное':'Каталог плагинов'}</h2><p>${state.action?'Действие: '+esc(actionDefs.find(a=>a.id===state.action)?.title||state.action):state.source?'Источник: '+esc(srcFilterLabel(state.source)):'Все производители объединены по функции.'}</p></div><button class="ghost" id="ownedFilter" style="padding:6px 12px" title="Показать только плагины, отмеченные «у меня есть»">${state.ownedOnly?'✓ Только мои':'Только мои'+(state.owned.size?' · '+state.owned.size:'')}</button>${(state.category||state.family||state.developer.length||state.query)?`<button class="ghost" id="ownedMarkFiltered" style="padding:6px 12px" title="Отметить все плагины текущего фильтра или поиска">＋ Отфильтрованные · ${all.length}</button>`:''}<button class="ghost" id="ownedMarkAll" style="padding:6px 12px" title="Отметить весь каталог как «у меня есть»">＋ Все · ${DB.plugins.length}</button><button class="ghost" id="ownedImportBtn" style="padding:6px 12px" title="Вставить список ваших плагинов из DAW">Импорт списка</button><button class="ghost" id="scanVstBtn" style="padding:6px 12px" title="Найти установленные на диске плагины и составить список">Сканер VST</button><div class="count">Найдено: ${main.length}${also.length?` + ${also.length} смежных`:''}${main.length?` · показано ${arr.length}`:''}${descOnly.length?` · ещё ${descOnly.length} по описанию`:''}</div></div>${filters()}${activeFilterChips()}${explainHTML()}${state.ownedImportOpen?ownedImportPanel():''}${state.scanOpen?scanPanel():''}${state.aiCatalogFilter?`<div class="notice" style="margin-bottom:15px"><b>Плагины из ответа ИИ:</b> показано ${state.aiCatalogFilter.length}. <button class="ghost" id="aiCatalogReset" style="padding:4px 10px">Сбросить фильтр ИИ</button></div>`:''}${(state.category&&also.length)?`<div class="notice" style="margin-bottom:15px"><b>${esc(catLabel(state.category))}:</b> ниже — «Также подходит», плагины из других категорий, которые умеют эту функцию.</div>`:''}${(arr.length||uniHTML)?`<div class="catalog-results">${arr.length?`<div class="grid">${arr.map(pluginCard).join('')}</div>`:''}${also.length?`<details class="uni-block also-block"><summary><b>Также подходит · ${also.length}</b><span class="muted"> — плагины из смежных категорий: умеют то, за чем вы пришли</span></summary><p class="muted" style="margin:10px 0">Это не дубли: каждый плагин записан в своей основной категории, здесь он показан потому, что умеет эту функцию.</p><div class="grid">${also.map(p=>pluginCard(p,{secondaryTo:state.category})).join('')}</div></details>`:''}${descOnly.length?`<details class="uni-block desc-block"><summary><b>Ещё ${descOnly.length} по описанию</b><span class="muted"> — запрос встретился только в тексте карточки</span></summary><p class="muted" style="margin:10px 0">Это не точные совпадения: название, семейство и тип обработки у этих плагинов про другое.</p><div class="grid">${descOnly.map(pluginCard).join('')}</div></details>`:''}${uniHTML}</div>`:''}${(!arr.length&&!uniHTML)?'<div class="empty">Ничего не найдено. Измените фильтры или поисковый запрос.</div>':''}${more?`<div class="toolbar" style="justify-content:center;margin-top:18px"><button class="primary" id="showMorePlugins">Показать ещё ${Math.min(48,main.length-limit)}</button><span class="muted">Показано ${limit} из ${main.length}. Уточните фильтр или поиск, если нужен конкретный плагин.</span></div>`:main.length?`<div class="muted" style="text-align:center;margin-top:14px">Показаны все ${main.length}${also.length?` · ещё ${also.length} в блоке «Также подходит»`:''}.</div>`:''}`}

function sourcesView(){return `<div class="section-head"><div><h2>Источники</h2><p>Сначала выберите группу, затем конкретный источник.</p></div></div>${sourceGroups.map(group=>`<div class="section-head"><div><h3>${esc(group)}</h3></div></div><div class="source-grid">${DB.sources.filter(s=>s.group===group).map(sourceCard).join('')}</div>`).join('')}`}
function familiesView(){const f=DB.families.filter(x=>!state.category||x.category===state.category);return `<div class="section-head"><div><h2>Смысловые семейства</h2><p>Сравнивайте поведение, а не бренды.</p></div><div class="count">${f.length} семейств</div></div><div class="filters"><select id="familyCat"><option value="">Все категории</option>${categories.map(x=>`<option value="${esc(x)}" ${state.category===x?'selected':''}>${esc(catLabel(x))}</option>`).join('')}</select></div>${state.category?`<div class="notice" style="margin-bottom:15px"><b>${esc(catLabel(state.category))}:</b> ${esc(catDesc(state.category))}</div>`:''}<div class="grid">${f.map(x=>`<article class="card family-card" data-family-open="${esc(x.key)}" tabindex="0" role="button" aria-label="Открыть семейство ${esc(famRu(x.name))}"><div class="card-top"><div><div class="dev">${esc(catLabel(x.category))}</div><h3>${esc(famRu(x.name))}</h3></div><b>${x.count}</b></div><p class="desc">${esc(x.unites)}</p><ul>${x.plugins.slice(0,5).map(n=>`<li>${esc(n)}</li>`).join('')}</ul>${x.count>5?`<span class="badge">ещё ${x.count-5}</span>`:''}</article>`).join('')}</div>`}
function chainAuditHTML(c){const a=c.webAudit;if(!a)return'';const sources=(a.sourceKeys||[]).map(k=>DB.researchSources?.find(s=>s.id===k)).filter(Boolean);return `<div class="notice" style="margin-top:10px"><div class="badges"><span class="badge main">${esc(a.status)}</span><span class="badge">${esc(a.risk)}</span></div><p>${esc(a.summary)}</p><details><summary>Проверки и интернет-источники</summary><ul>${(a.checks||[]).map(x=>`<li>${esc(x)}</li>`).join('')}</ul>${a.normalizations?.length?`<p><b>Нормализация:</b> ${esc(a.normalizations.join(' '))}</p>`:''}<div class="evidence">${sources.map(s=>`<div class="evidence-item"><b>${esc(s.publisher)} — ${esc(s.title)}</b><br>${esc(s.principle)}<br><a target="_blank" rel="noopener noreferrer" href="${esc(s.url)}">Открыть источник ↗</a></div>`).join('')}</div></details></div>`}
function resolvedStepMeta(step,source){const sourceChains=DB.chains.filter(c=>c.source===source),exact=sourceChains.flatMap(c=>c.steps).find(s=>s.task===step.task&&s.name===step.name),ref=exact||sourceChains.flatMap(c=>c.steps).find(s=>s.task===step.task),plugin=DB.plugins.find(p=>p.name===step.name),recipe=plugin?.guide?.settings?.find(r=>r.source===source&&r.task===step.task)||plugin?.guide?.settings?.find(r=>r.task===step.task)||plugin?.guide?.settings?.[0],recipeText=recipe?.settingsText||(recipe?.values||[]).map(v=>v.control+': '+v.value).join('; ');return {...(ref||{}),...step,necessity:step.necessity||ref?.necessity||'conditional',necessityLabel:step.necessityLabel||ref?.necessityLabel||'ЕСЛИ ТРЕБУЕТСЯ',purpose:step.purpose||ref?.purpose||'Выполняет указанную задачу обработки.',condition:step.condition||ref?.condition||'Есть слышимая задача.',skipWhen:step.skipWhen||ref?.skipWhen||'Stage не улучшает материал.',listenFor:step.listenFor||ref?.listenFor||'Сравнение в контексте.',how:step.how||step.settings||exact?.how||recipeText||'Начать с минимального Amount, компенсировать Output и проверить в контексте.'}}
function hydrateStepMeta(entry){const clean={...entry};['necessity','necessityLabel','purpose','condition','skipWhen','listenFor','how'].forEach(k=>delete clean[k]);const meta=resolvedStepMeta(clean,clean.source||state.builderSource);return {...clean,necessity:meta.necessity,necessityLabel:meta.necessityLabel,purpose:meta.purpose,condition:meta.condition,skipWhen:meta.skipWhen,listenFor:meta.listenFor,how:clean.settings||meta.how}}
function necessityClass(step){return ['start','conditional','creative','monitor'].includes(step.necessity)?step.necessity:'conditional'}
function preflightHTML(c){return c.preflight?.length?`<div class="notice"><b>До цепочки:</b><ul>${c.preflight.map(x=>`<li>${esc(x)}</li>`).join('')}</ul></div>`:''}

const TERMS={
 insert:'Последовательная вставка: весь сигнал дорожки проходит через плагин.',
 send:'Посыл: копия сигнала уходит на отдельную обработку, оригинал остаётся в миксе.',
 return:'Возврат: канал, куда приходит обработанный посыл.',
 wet:'Обработанный сигнал, то есть с эффектом.',
 dry:'Необработанный сигнал, без эффекта.',
 'post-fader':'После фейдера: громкость посыла следует за фейдером дорожки.',
 'pre-fader':'До фейдера: посыл не зависит от громкости дорожки.',
 parallel:'Параллельно: обработанная копия подмешивается к оригиналу.',
 bus:'Шина: общий канал, куда сведены несколько дорожек.',
 master:'Мастер-канал: общий выход всего микса.',
 stem:'Стем: сведённая группа инструментов одним файлом.',
 sidechain:'Сайдчейн: управляющий сигнал, от которого срабатывает обработка.',
 corrective:'Исправляющий: убирает проблему, а не добавляет характер.',
 character:'Окрашивающий: добавляет характер и цвет.',
 clipping:'Клиппинг: срез пиков на потолке.',
 limiting:'Лимитирование: удержание пиков на потолке.',
 saturation:'Сатурация: мягкое насыщение гармониками.',
 oversampling:'Передискретизация: внутренний пересчёт на повышенной частоте.',
 lookahead:'Упреждение: плагин заранее видит пик и успевает его обработать.',
 monitoring:'Режим прослушивания: слышно, но в экспорт не идёт.',
 export:'Экспорт: запись итогового файла.', mono:'Один канал: проверка, как микс звучит при сведении в моно.',
 render:'Запись обработанного сигнала в файл.',
 chain:'Цепочка: несколько плагинов подряд на одной дорожке.',
 dynamics:'Динамика: громкость и её изменения во времени.',
 transient:'Атака: короткий начальный импульс звука.',
 phase:'Фаза: совпадение волн двух сигналов; ошибка даёт провал или потерю низа.',
 reverb:'Реверберация: ощущение помещения вокруг источника.',
 compressor:'Компрессор: уменьшает разницу между тихим и громким.',
 limiter:'Лимитер: не пускает пики выше заданного потолка.',
 meters:'Измерители: показывают уровень, громкость и спектр.',
 bypass:'Обход: плагин выключен, сигнал идёт мимо.', aux:'Вспомогательная шина (aux): отдельный канал для посыла и обработки.',
 stereo:'Стерео: два канала, левый и правый.',
 surround:'Многоканальный звук вокруг слушателя (5.1, 7.1 и т. п.).',
 ambisonics:'Амбайсоникс: формат объёмного звука для 360°.',
 standalone:'Отдельная программа, а не плагин в DAW.',
 drive:'Перегруз: поданный на вход сигнал с усилением.',
 attack:'Атака: как быстро компрессор реагирует на начало звука.',
 release:'Восстановление: как быстро компрессор отпускает сигнал.',
 amount:'Количество обработки, глубина эффекта.',
 gain:'Усиление: уровень сигнала до или после обработки.',
 headroom:'Запас по уровню до потолка.',
 input:'Вход плагина, сигнал до обработки.',
 output:'Выход плагина, сигнал после обработки.',
 'level-match':'Сравнение на равной громкости: включённый и выключенный плагин звучат одинаково громко.',
 utility:'Служебный инструмент для работы, а не для окраски.',
 amp:'Усилитель: усилитель гитары или баса.',
 'de-esser':'Де-эссер: смягчает резкие «с» и «ш».',
 artifacts:'Артефакты: слышимые побочные звуки обработки.',
 delay:'Дилей: повтор сигнала с задержкой.',
 repeats:'Повторы: количество повторов дилея.',
 compression:'Компрессия: выравнивание громкости.',
 tone:'Тон: общий характер и окраска звука.',
 quad:'Квадро: четыре канала звука.',
 live:'Живой режим: обработка в реальном времени, без большой задержки.',
};
const TERM_RE=/(?<![A-Za-z])(insert|send|return|wet|dry|post-fader|pre-fader|parallel|bus|master|stem|sidechain|corrective|character|clipping|limiting|saturation|oversampling|lookahead|monitoring|export|mono|render|chain|dynamics|transient|phase|reverb|compressor|limiter|meters|bypass|aux|stereo|surround|ambisonics|standalone|drive|attack|release|amount|gain|headroom|input|output|utility|amp|de-esser|artifacts|delay|repeats|compression|tone|quad|live)(?![A-Za-z])/gi;
function termify(html){return String(html||'').replace(TERM_RE,m=>{const k=m.toLowerCase(),hint=TERMS[k];return hint?`<abbr class="term" title="${esc(hint)}">${m}</abbr>`:m})}
function glossaryHTML(){return `<details class="glossary"><summary>Что значат термины в этих пояснениях</summary><dl>${Object.entries(TERMS).map(([k,v])=>`<dt>${esc(k)}</dt><dd>${esc(v)}</dd>`).join('')}</dl></details>`}

function chainStepHTML(step,i,source,swapAttr){const s=resolvedStepMeta(step,source),p=DB.plugins.find(x=>x.name===s.name),g=p?.guide||{},use=g.useCases?.find(u=>u.source===source&&u.task===s.task);return `<div class="chain-step-card"><div class="badges"><span class="badge ${necessityClass(s)}">${esc(s.necessityLabel)}</span><span class="badge">${esc(laneMeta[s.lane]?.title||s.lane)}</span><span class="badge">${esc(taskRu(s.task))}</span>${s.bus?`<span class="badge">${esc(s.bus)}</span>`:''}</div><h4>${i+1}. ${esc(s.name)}</h4>${s.swappedFrom?`<div class="badges"><span class="badge fast">ЗАМЕНА</span><span class="badge">${esc(s.swappedFrom)}</span></div>`:''}<p><b>Что делает:</b> ${esc(s.purpose)}</p><p>${esc(pluginBlurb(p))}</p>${stageExplainHTML(s.task,source,true)}${swapAttr&&p?swapButtonHTML(p,s.task,swapAttr,s.swappedFrom):''}<details><summary>Полное описание и порядок настройки</summary><p>${esc(g.fullDescription||p?.description||'')}</p>${use?`<p><b>Почему для ${esc(srcRu(source))}:</b> ${esc(use.why)}</p><p><b>Позиция:</b> ${esc(use.position)}</p>`:''}<div class="step-facts"><div class="step-fact"><b>Включить, когда</b><br>${esc(s.condition)}</div><div class="step-fact skip"><b>Пропустить, когда</b><br>${esc(s.skipWhen)}</div><div class="step-fact"><b>Как начать</b><br>${esc(s.how)}</div><div class="step-fact"><b>Что слушать</b><br>${esc(s.listenFor)}</div></div><p><b>Куда ставить:</b> ${termify(esc(g.placement||''))}${g.routing&&g.routing.trim()!==(g.placement||'').trim()?` <b>Как подключить:</b> ${termify(esc(g.routing))}`:''}</p>${(s.alt&&s.alt.length)?`<div class="alt-block"><b>Чем заменить в этом шаге:</b> <span class="muted">${s.alt.length} ${s.alt.length===1?'вариант':'вариантов'} из карточек каталога</span><div class="badges" style="margin-top:8px">${s.alt.slice(0,8).map(n=>`<button class="badge alt-chip" data-open-chain-plugin="${esc(n)}" title="Открыть карточку ${esc(n)}">${esc(n)}</button>`).join('')}</div>${s.alt.length>8?`<details style="margin-top:8px"><summary class="muted">Показать остальные ${s.alt.length-8}</summary><div class="badges" style="margin-top:8px">${s.alt.slice(8).map(n=>`<button class="badge alt-chip" data-open-chain-plugin="${esc(n)}" title="Открыть карточку ${esc(n)}">${esc(n)}</button>`).join('')}</div></details>`:''}</div>`:'<p class="muted" style="margin-top:8px">Замен из карточек каталога для этого шага нет — роль редкая.</p>'}<button class="ghost" data-open-chain-plugin="${esc(s.name)}">Открыть полную карточку плагина</button></details></div>`}
function chainStepsHTML(c){if(!state.expandedChains.has(c.id))return `<button class="ghost" data-expand-chain="${esc(c.id)}" style="margin-top:10px">＋ Подробно о ${c.steps.length} плагинах</button>`;return `<div class="panel" style="margin-top:10px"><div class="section-head" style="margin:0 0 10px"><div><h3>Что делает каждый плагин</h3><p>${plural(c.steps.length,'звено','звена','звеньев')} · подробности загружены по запросу</p></div><button class="ghost" data-collapse-chain="${esc(c.id)}">Свернуть</button></div>${preflightHTML(c)}${c.steps.map((s,i)=>chainStepHTML(s,i,c.source)).join('')}</div>`}
function builderStepInfoHTML(entry,p){const source=entry.source||state.builderSource,s=resolvedStepMeta(entry,source),g=p?.guide||{},ex=stageExplain(entry.task),note=stageNote(entry.task,source);return `<div class="step-explain">${ex?`<p class="step-why"><b>Зачем этот шаг:</b> ${esc(ex.what)}</p>${note?`<p class="step-note"><b>Для этого источника:</b> ${esc(note)}</p>`:''}<p class="step-listen"><b>Что слушать:</b> ${esc(ex.listen)}</p><p class="step-mistake"><b>Типичная ошибка:</b> ${esc(ex.mistake)}</p>`:`<p class="builder-desc"><b>Что делает:</b> ${esc(s.purpose)}</p><p class="step-listen"><b>Что слушать:</b> ${esc(s.listenFor)}</p>`}</div><details class="chain-step-card"><summary>Когда включать, как настроить и что слушать</summary><p>${esc(g.fullDescription||p?.description||'')}</p><div class="step-facts"><div class="step-fact"><b>Включить, когда</b><br>${esc(s.condition)}</div><div class="step-fact skip"><b>Пропустить, когда</b><br>${esc(s.skipWhen)}</div>${s.how&&s.how!==s.settings?`<div class="step-fact"><b>Как начать</b><br>${esc(s.how)}</div>`:''}<div class="step-fact"><b>Что слушать</b><br>${esc(s.listenFor)}</div></div></details>`}
function mixOrderHTML(c){const m=c.mixOrder;if(!m)return'';const tracks=(m.trackSequence||[]).map(x=>`<li><b>${esc(x.source)}</b> — ${esc(x.why)}</li>`).join('');const stages=(m.stageSequence||[]).map((x,i)=>`<li><b>${i+1}. ${esc(x.stage)}</b> — ${esc(x.why)}</li>`).join('');return `<details class="panel" style="margin-top:10px"><summary><b>Порядок: с чего начать</b> <span class="muted">— дорожка, этапы, исключения</span></summary><div style="margin-top:10px"><p><b>Точка входа:</b> ${esc(m.entryPoint)}</p><p><b>Главный инструмент:</b> ${esc(m.hero?.name||'')} <span class="muted">(${esc(m.hero?.stage||'')})</span> — ${esc(m.hero?.why||'')}</p><details><summary>Что сделать до первого плагина</summary><ul>${(m.prerequisites||[]).map(x=>`<li>${esc(x)}</li>`).join('')}</ul></details><details><summary>С какой дорожки начать весь микс</summary><ol>${tracks}</ol></details><details open><summary>Порядок этапов внутри этой цепочки</summary><ol>${stages}</ol><p class="muted">${esc(m.whyThisOrder)}</p></details><details><summary>Другие стартовые стратегии</summary><ul>${(m.alternatives||[]).map(x=>`<li>${esc(x)}</li>`).join('')}</ul></details></div></details>`}
function mixOrderGuideHTML(open){const g=DB.mixOrderGuide;if(!g)return'';const prep=(g.prep||[]).map((x,i)=>`<div class="notice" style="margin-top:8px"><b>${esc(x.step)}</b><p>${esc(x.why)}</p><p class="muted"><b>Что слушать:</b> ${esc(x.hear)}</p><p class="muted"><b>Ошибка:</b> ${esc(x.mistake)}</p></div>`).join('');const strategies=(g.trackStrategies||[]).map(x=>`<article class="card"><h3>${esc(x.name)}</h3><p class="desc" style="display:block"><b>Когда:</b> ${esc(x.when)}</p><p class="desc" style="display:block"><b>Порядок:</b> ${esc((x.order||[]).join(' → '))}</p><p class="desc" style="display:block"><b>Почему:</b> ${esc(x.why)}</p><p class="muted"><b>Риск:</b> ${esc(x.risk)}</p></article>`).join('');const stages=(g.stageRules||[]).map((r,i)=>`<article class="card"><h3>${i+1}. ${esc(r.stage)}</h3><p class="desc" style="display:block">${esc(r.why)}</p><p class="muted"><b>Что слушать:</b> ${esc(r.hear)}</p><p class="muted"><b>Ошибка:</b> ${esc(r.mistake)}</p></article>`).join('');return `<details class="panel" style="margin:0 0 14px" ${open?'open':''}><summary><b>${esc(g.title)}</b> <span class="muted">— ${esc(g.tagline)}: теория, порядок дорожек, этапы и исключения</span></summary><div style="margin-top:12px"><p>${esc(g.intro)}</p><h4>Восемь правил</h4><div class="grid">${(g.principles||[]).map(x=>`<article class="card"><h3>${esc(x.title)}</h3><p class="desc" style="display:block">${esc(x.text)}</p></article>`).join('')}</div><h4 style="margin-top:14px">Что сделать до первого плагина</h4>${prep}<h4 style="margin-top:14px">С какой дорожки начать</h4><div class="grid">${strategies}</div><h4 style="margin-top:14px">Три вопроса перед цепочкой</h4>${(g.questions||[]).map((q,i)=>`<div class="notice" style="margin-top:10px"><b>${i+1}. ${esc(q.q)}</b><p>${esc(q.a)}</p><ul>${(q.options||[]).map(x=>`<li>${esc(x)}</li>`).join('')}</ul></div>`).join('')}<h4 style="margin-top:14px">Порядок этапов</h4><div class="grid">${stages}</div><h4 style="margin-top:14px">Исключения из порядка</h4><ul>${(g.exceptions||[]).map(x=>`<li>${esc(x)}</li>`).join('')}</ul><h4 style="margin-top:14px">Порядок на мастере</h4><ol>${(g.masterChain||[]).map(x=>`<li><b>${esc(x.step)}</b> — ${esc(x.why)}</li>`).join('')}</ol>${masterControlHTML()}<h4 style="margin-top:14px">Частые ошибки</h4><ul>${(g.mistakes||[]).map(x=>`<li>${esc(x)}</li>`).join('')}</ul><h4 style="margin-top:14px">Шпаргалка</h4><ol>${(g.cheatSheet||[]).map(x=>`<li>${esc(x)}</li>`).join('')}</ol></div></details>`}
function masterToolChips(tools){return `<div class="toolbar master-tools">${(tools||[]).map(t=>{const n=typeof t==='string'?t:t.name;return `<button type="button" class="chip" data-plugin="${esc(n)}">${esc(n)}</button>`}).join('')}</div>`}
function masterControlHTML(compact){const g=DB.mixOrderGuide, m=g&&g.masterStart; if(!m)return '';
  const qs=(m.questions||[]).map((q,i)=>{const points=(q.points||[]).length?`<ul>${q.points.map(x=>`<li>${esc(x)}</li>`).join('')}</ul>`:'';
    const groups=(q.groups||[]).map(gr=>`<div class="notice master-group"><b>${esc(gr.name)}</b> — ${esc(gr.why)}${masterToolChips(gr.tools)}</div>`).join('');
    const steps=(q.steps||[]).length?`<ol>${q.steps.map(x=>`<li>${esc(x)}</li>`).join('')}</ol>`:'';
    const tools=(q.tools||[]).length?`<div class="master-tool-list">${q.tools.map(t=>`<p><b>${esc(t.name)}</b> — ${esc(t.why)}</p>`).join('')}</div>${masterToolChips(q.tools)}`:'';
    return `<div class="notice master-q"><b>${i+1}. ${esc(q.q)}</b><p>${esc(q.a)}</p>${points}${groups}${steps}${tools}</div>`}).join('');
  return `<details class="panel master-guide" ${compact?'':'open'}><summary><b>${esc(m.title)}</b> <span class="muted">— четыре вопроса до первого плагина на мастере</span></summary><p>${esc(m.summary)}</p>${qs}</details>`}
function mixOrderView(){return `<div class="section-head"><div><h2>Теория и порядок сведения</h2><p>Восемь правил, подготовка, выбор дорожки, порядок этапов, исключения и мастер-цепь.</p></div><div class="count">3</div></div>${mixOrderGuideHTML(true)}<div class="toolbar"><button class="primary" data-go="chains">Открыть готовые цепочки</button><button class="ghost" data-go="builder">Собрать свою цепочку</button></div>`}
function chainAxisOf(c){const s=((c.style||'')+' '+(c.goal||'')).toLocaleLowerCase('ru');if(/минималь|чист|натураль|прозрач|базов|акустическ/.test(s))return 'clean';if(/современ|плотн|поп|рок|метал|электрон|быстр|удар|атак|ярк/.test(s))return 'modern';if(/характер|винтаж|аналог|творческ|кинематограф|лоу-фай|ло-фай|даб|трейлер|тёмн|темн|широк/.test(s))return 'character';return ''}
function chainsView(){
  const all=DB.chains.filter(c=>!state.source||c.source===state.source||state.source.includes(c.source));
  const counts={clean:0,modern:0,character:0};
  all.forEach(c=>{const a=chainAxisOf(c);if(a)counts[a]++});
  const ch=state.chainAxis?all.filter(c=>chainAxisOf(c)===state.chainAxis):all;
  const axisBtn=(key,label,n)=>`<button class="ghost ${state.chainAxis===key?'main':''}" data-chain-axis="${key}" aria-pressed="${state.chainAxis===key}">${label} · ${n}</button>`;
  return `<div class="section-head"><div><h2>Готовые цепочки</h2><p>Стартовые конструкции, а не обязательные пресеты. Выберите характер звука или откройте все.</p></div><div class="count">${ch.length}</div></div>${mixOrderGuideHTML()}<div class="filters"><select id="chainSource"><option value="">Все источники</option>${sourceOptions(state.source)}</select>${axisBtn('','Все',all.length)}${axisBtn('clean','Чистый старт',counts.clean)}${axisBtn('modern','Современный',counts.modern)}${axisBtn('character','Характер',counts.character)}</div>${ch.length?`<div class="grid">${ch.map(c=>`<article class="card chain-card"><div class="dev">${esc(srcRu(c.source))}</div><h3>${esc(c.goal)}</h3><div class="chain-flow">${esc(c.chain)}</div><p class="desc" style="display:block">${esc(c.setup)}</p><div class="badges">${c.quickPreset?'<span class="badge main">ПРОВЕРЕННАЯ СТАРТОВАЯ ТОЧКА</span>':''}<span class="badge">${esc(c.alternatives||'Без альтернатив')}</span></div>${mixOrderHTML(c)}${chainStepsHTML(c)}${chainAuditHTML(c)}${c.quickPreset?`<div class="toolbar"><button class="primary" data-load-chain="${esc(c.id)}">Загрузить в конструктор</button></div>`:''}</article>`).join('')}</div>`:'<div class="empty"><b>В этой группе пока нет цепочек.</b><br>Снимите фильтр характера или выберите другой источник.</div>'}`}
function compareView(){const ps=state.compare.map(n=>DB.plugins.find(p=>p.name===n)).filter(Boolean);if(!ps.length)return `<div class="empty"><h2>Сравнение</h2><p>Добавьте до четырёх плагинов из карточек.</p><button class="primary" data-go="plugins">Открыть каталог</button></div>`;const rows=[['Разработчик',p=>p.developer],['Категория',p=>catLabel(p.category)],['Семейство',p=>p.family],['Характер',p=>p.kind],['Приоритет',p=>p.priority],['Где применять',p=>p.where],['Куда ставить',p=>p.guide?.placement||DB.profiles[p.familyKey]?.position],['Как подключить',p=>p.guide?.routing],['Уровень данных',p=>statusRu(p.guide?.controlStatus)],['Описание',p=>p.guide?.fullDescription||p.description]];return `<div class="section-head"><div><h2>Сравнение</h2><p>${ps.length} из 4 выбранных.</p></div></div><div class="panel" style="overflow:auto"><table class="compare-table"><thead><tr><th>Параметр</th>${ps.map(p=>`<th>${esc(p.name)}<br><button class="ghost" data-remove-compare="${esc(p.name)}">Убрать</button></th>`).join('')}</tr></thead><tbody>${rows.map(([l,fn])=>`<tr><th>${l}</th>${ps.map(p=>`<td>${esc(fn(p)||'—')}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`}
const stageOrder=['Gain staging / уровни','Тюнинг / pitch','Шумодав / denoise','Фаза / стерео','Gate / expander','Убрать резкость / de-harsh','EQ / тон','Amp / cabinet / pedal','Channel strip / macro','Компрессия / уровень','Параллельная компрессия / parallel','Транзиенты','Де-эссер / sibilance','Низ / фундамент','Сатурация / цвет','Модуляция / ширина','Delay / echo','Reverb / пространство','Creative FX','Limiter / clipper','Dither / экспорт','Контроль / анализ'];
const laneOrder={source:0,insert:1,send:2,monitor:3};
const toneEqFamilies=new Set(['API и proportional-Q EQ','Air, presence и high-frequency tone','Neve и British EQ','Pultec и passive EQ','Shelving, BAX и broad tone']);
function intrinsicRole(p){if(!p)return'processor';if(p.category==='Instruments')return'instrument';if(p.category==='Metering и utility')return'monitor';if(['Delay','Reverb'].includes(p.category))return'send';return'processor'}
function roleFor(p,task=''){const intrinsic=intrinsicRole(p);if(intrinsic!=='processor')return intrinsic;if(task==='Контроль / анализ')return'monitor';if(['Delay / echo','Reverb / пространство','Модуляция / ширина','Параллельная компрессия / parallel'].includes(task))return'send';return'processor'}
function defaultLane(name,task=''){const p=DB.plugins.find(x=>x.name===name),role=roleFor(p,task);return role==='instrument'?'source':role==='monitor'?'monitor':role==='send'?'send':'insert'}
const laneMeta={source:{title:'Источник / Instrument',desc:'Генератор звука или виртуальный инструмент.'},insert:{title:'Основные inserts',desc:'Последовательная обработка самого сигнала.'},send:{title:'Sends / Returns',desc:'Параллельные delay, reverb, modulation и crush-эффекты.'},monitor:{title:'Monitoring',desc:'Metering, references, mono и translation. Не экспортировать.'}};
function recommendedLane(entry){const p=DB.plugins.find(x=>x.name===entry.name),role=roleFor(p,entry.task);if(role==='instrument')return'source';if(role==='monitor')return'monitor';if(role==='send')return'send';if(entry.lane==='send'&&['Компрессия / уровень','Сатурация / цвет','Creative FX','Параллельная компрессия / parallel'].includes(entry.task))return'send';return'insert'}
function orderSpec(entry){const p=DB.plugins.find(x=>x.name===entry.name),task=entry.task||'',family=p?.family||'',category=p?.category||'';let rank=50,reason='Положение зависит от конкретной задачи и результата прослушивания.',kind='recommended';
if(task==='Gain staging / уровни'){rank=2;reason='Уровни выставляют до обработки: следующий плагин должен получать предсказуемый сигнал.'}
else if(category==='Instruments'){rank=0;reason='Виртуальный инструмент создаёт исходный сигнал и находится до обработки.'}
else if(task==='Тюнинг / pitch'||family==='Pitch correction'){rank=5;reason='Тюнинг и правку высоты делают на максимально чистом сигнале до основной обработки.'}
else if(task==='Шумодав / denoise'||family==='Noise, breath и de-reverb'){rank=10;reason='Шум, room и лишние breaths лучше уменьшить до dynamics, которая может их поднять.'}
else if(task==='Dither / экспорт'){rank=94;reason='Dither добавляют последним, уже после лимитера, при экспорте в 16 бит.'}
else if(task==='Фаза / стерео'||family.includes('Phase и time')){rank=14;reason='Polarity, time и phase нескольких mic/layers проверяют до EQ и compression.'}
else if(task==='Gate / expander'||family==='Gate и expander'){rank=18;reason='Gate/expander убирает bleed и noise до того, как их усилят следующие стадии.'}
else if(task==='Amp / cabinet / pedal'||category==='Guitar и bass rigs'){rank=23;reason='Amp, cabinet и pedal формируют основной тон DI до большинства post-EQ и dynamics.'}
else if(task==='Де-эссер / sibilance'||family==='De-essers'){rank=52;reason='De-esser часто ставят после compression или bright EQ, которые усиливают сибилянты.';kind='flexible'}
else if(task==='Убрать резкость / de-harsh'||family==='De-harsh и spectral repair'){rank=32;reason='De-harsh обычно успокаивает проблемную середину до финального tone и effects.'}
else if(task==='Очистка / repair'||category==='Cleanup и restoration'){rank=12;reason='Техническую очистку выполняют до основной динамической и творческой обработки.'}
else if(task==='EQ / тон'||category==='EQ и tone shaping'){
 if(toneEqFamilies.has(family)){rank=58;reason='Музыкальный tone EQ часто ставят после dynamics для формирования итогового тембра.';kind='flexible'}
 else{rank=30;reason='Corrective EQ убирает rumble и резонансы до compressor, чтобы они не управляли detector.';kind='flexible'}
}
else if(task==='Транзиенты'||family.includes('transient')){rank=36;reason='Transient shaping до compressor меняет сигнал, который попадает в detector; после — может вернуть атаку.';kind='flexible'}
else if(family==='Leveling, riders и upward compression'){rank=39;reason='Rider/leveler обычно выравнивает крупные перепады до основного compressor.'}
else if(task==='Channel strip / macro'||category==='Channel strips и macros'){rank=42;reason='Channel strip объединяет несколько процессов; его место зависит от включённых modules.';kind='flexible'}
else if(category==='Dynamics'&&family==='Clippers'){rank=86;reason='Clipper обычно срезает короткие пики ближе к концу слышимой цепочки.'}
else if(category==='Dynamics'&&['Brickwall limiters','Multiband maximizers'].includes(family)){rank=90;reason='Limiter завершает слышимую обработку и страхует финальные пики.'}
else if(task==='Параллельная компрессия / parallel'){rank=48;reason='Параллельная компрессия работает на отдельной send-ветке: сухой сигнал остаётся, плотный возвращается рядом.';kind='flexible'}
else if(task==='Компрессия / уровень'||category==='Dynamics'){rank=45;reason='Compression работает после базовой очистки и до большинства tone/color stages.';kind='flexible'}
else if(task==='Низ / фундамент'||category==='Low-end processing'){rank=55;reason='Low-end shaping выполняют после phase/EQ и проверяют до финального peak control.'}
else if(task==='Сатурация / цвет'||category==='Saturation и color'){rank=62;reason='Saturation обычно добавляет color после основного контроля, но до compressor это допустимый творческий вариант.';kind='flexible'}
else if(task==='Модуляция / ширина'||category==='Modulation и stereo'){rank=70;reason='Modulation/width обычно располагают после основного tone и dynamics; часто на Send.';kind='flexible'}
else if(task==='Delay / echo'||category==='Delay'){rank=76;reason='Delay обычно работает параллельно на отдельном post-fader Send со 100% Wet.'}
else if(task==='Reverb / пространство'||category==='Reverb'){rank=80;reason='Reverb обычно работает параллельно на отдельном post-fader Send со 100% Wet.'}
else if(task==='Creative FX'||category==='Creative FX и sound design'){rank=74;reason='Creative FX лучше располагать после базовой коррекции, часто на Send или отдельной копии.';kind='creative'}
else if(task==='Limiter / clipper'){rank=88;reason='Peak control располагают ближе к концу слышимой цепочки.'}
else if(task==='Контроль / анализ'||category==='Metering и utility'){rank=100;reason='Monitoring измеряет финальный результат и не должен попадать в export.'}
return{rank,reason,kind,lane:recommendedLane(entry),plugin:p}}
function relationException(a,b){const ap=a.plugin,bp=b.plugin;if(!ap||!bp)return'';if(ap.category==='Saturation и color'&&bp.category==='Dynamics')return'Saturation перед Compressor — допустимый творческий вариант: detector реагирует на добавленные гармоники.';if(ap.family==='De-essers'&&bp.category==='Dynamics')return'De-esser перед Compressor допустим при очень резком исходнике; после compression может понадобиться второй лёгкий этап.';if(ap.category==='Dynamics'&&b.plugin?.category==='EQ и tone shaping'&&toneEqFamilies.has(b.plugin.family))return'Tone EQ после Compressor — обычный способ сформировать итоговый тембр.';if(ap.category==='Dynamics'&&b.plugin?.family?.includes('transient'))return'Transient Shaper после Compressor допустим, когда нужно вернуть атаку или изменить хвост.';if(ap.plugin?.category==='EQ и tone shaping'&&toneEqFamilies.has(ap.plugin.family)&&bp.category==='Dynamics')return'Характерный EQ до Compressor — творческий вариант: его boosts сильнее управляют detector.';return''}
function autoOrderBuilder(){if(state.builder.length<2)return toast('В цепочке недостаточно плагинов для сортировки');const before=state.builder.map(x=>`${x.uid}:${x.lane}`).join('|');const decorated=state.builder.map((entry,index)=>{const spec=orderSpec(entry),lane=entry.lane||spec.lane;return{entry:{...entry,lane,bus:lane==='monitor'?'Monitoring':lane==='source'?'Source / Instrument':lane==='send'?(entry.bus||''):''},index,spec}});decorated.sort((a,b)=>(laneOrder[a.entry.lane]-laneOrder[b.entry.lane])||(a.spec.rank-b.spec.rank)||(a.index-b.index));let sendN=0;for(const x of decorated){if(x.entry.lane!=='send')continue;const parallel=['Компрессия / уровень','Сатурация / цвет','Creative FX','Параллельная компрессия / parallel'].includes(x.entry.task);if(parallel)x.entry.bus=x.entry.bus&&x.entry.bus.startsWith('Parallel')?x.entry.bus:'Parallel A';else{x.entry.bus=`Send ${String.fromCharCode(65+sendN)}`;sendN++}}state.builder=decorated.map(x=>x.entry);state.builderPreset='';state.orderHelpOpen=true;persistBuilder();const after=state.builder.map(x=>`${x.uid}:${x.lane}`).join('|');toast(before===after?'Порядок уже соответствует рекомендациям':'Порядок внутри веток обновлён, маршрут сохранён');renderContent()}
function orderDiagnostics(){const out=[],entries=state.builder,ins=entries.filter(x=>x.lane==='insert');for(const e of entries){const spec=orderSpec(e),lane=e.lane||defaultLane(e.name,e.task);if(lane!==spec.lane){const p=spec.plugin;if(spec.lane==='send'&&p?.category==='Modulation и stereo')out.push({type:'creative',text:`${e.name}: insert допустим, но для параллельной ширины безопаснее отдельный Send и mono-check.`});else out.push({type:'error',text:`${e.name}: маршрут «${laneMeta[lane]?.title||lane}» не соответствует обычной роли. Рекомендуется «${laneMeta[spec.lane].title}».`})}}
for(let i=0;i<ins.length;i++){const cur=ins[i],spec=orderSpec(cur);if(spec.plugin?.family==='Pitch correction'&&i>0)out.push({type:'error',text:`${cur.name}: pitch/timing correction обычно ставят первым insert на чистом сигнале.`});if(['Brickwall limiters','Multiband maximizers'].includes(spec.plugin?.family)&&i<ins.length-1)out.push({type:'error',text:`${cur.name}: после limiter остались слышимые processors. Limiter обычно завершает audible chain.`});if(i===0)continue;const prev=ins[i-1],a=orderSpec(prev),b=spec;if(b.plugin?.family==='Pitch correction')continue;if(b.rank<a.rank){const exception=relationException(a,b);if(exception)out.push({type:'creative',text:exception});else if(a.rank-b.rank>=8)out.push({type:'warn',text:`${cur.name} обычно ставят раньше, чем ${prev.name}. ${b.reason}`})}}
const compIndex=ins.findIndex(x=>orderSpec(x).plugin?.category==='Dynamics'&&!['Clippers','Brickwall limiters','Multiband maximizers'].includes(orderSpec(x).plugin?.family));if(compIndex>=0){for(let i=compIndex+1;i<ins.length;i++){const p=orderSpec(ins[i]).plugin;if(p?.family==='Noise, breath и de-reverb')out.push({type:'error',text:`${ins[i].name}: denoise/de-reverb после Compressor может сильнее проявить шум. Обычно очистку выполняют раньше.`})}}
return out}
function orderAssistantHTML(alwaysOpen){if(!state.builder.length)return'';const flow='<div class="order-flow"><span>Исправить</span><b>→</b><span>Контролировать</span><b>→</b><span>Сформировать тон</span><b>→</b><span>Добавить характер</span><b>→</b><span>Пространство</span><b>→</b><span>Ограничить пики</span><b>→</b><span>Проверить</span></div>';if(!alwaysOpen&&!state.orderHelpOpen)return flow+'<div class="muted" style="margin-top:10px">Нажмите «Почему такой порядок», чтобы увидеть роль каждого плагина в цепочке.</div>';let number=0,rows='';for(const lane of ['source','insert','send','monitor']){const group=state.builder.filter(x=>(x.lane||defaultLane(x.name,x.task))===lane);if(!group.length)continue;rows+=`<h4 class="order-lane-title">${esc(laneMeta[lane].title)}</h4>`;for(const e of group){number++;const spec=orderSpec(e),tag=spec.kind==='creative'?'Творческий':spec.kind==='flexible'?'Гибкий':'Рекомендуемый';rows+=`<div class="order-row"><span class="order-number">${number}</span><div><div class="badges"><b>${esc(e.name)}</b><span class="badge ${spec.kind==='creative'?'creative':spec.kind==='flexible'?'conditional':'main'}">${tag}</span></div><p>${esc(spec.reason)}</p></div></div>`}if(lane==='send')rows+='<div class="muted order-note">Посылы — это параллельные ветки: их порядок в списке не всегда означает последовательную обработку.</div>'}return flow+`<div class="order-guide">${rows}</div><div class="muted order-note">Рекомендуемый — обычно ставится здесь; гибкий — может двигаться; творческий — зависит от замысла.</div>`}
function getSourceRec(name){return DB.sources.find(s=>s.name===name)}
function getTaskRec(source,task){return getSourceRec(source)?.tasks.find(t=>t.task===task)}
function candidateNames(source,task){const t=getTaskRec(source,task),cur=t?[...t.main,...t.others].filter((n,i,a)=>plugin_names_ui.has(n)&&a.indexOf(n)===i):[];if(cur.length)return cur;if(source)return [...new Set(DB.plugins.filter(p=>p.uses.some(u=>u.source===source)).map(p=>p.name))];return DB.plugins.map(p=>p.name)}
function suitableForTask(p,task){if(!task)return true;if(task==='Gain staging / уровни')return p.category==='Metering и utility'&&/gain|trim|volume|level|meter|fader|уровн|громкост/i.test(p.name+' '+p.family+' '+p.description);if(task==='Тюнинг / pitch')return p.family==='Pitch correction'||/tune|melodyne|pitch|высот/i.test(p.family+' '+p.name);if(task==='Шумодав / denoise')return p.category==='Cleanup и restoration'&&!/de-?ess|de-?harsh|sibil/i.test(p.family);if(task==='Убрать резкость / de-harsh')return /de-?harsh|refinement/i.test(p.family)||/soothe|refinement|dseq/i.test(p.name);if(task==='Де-эссер / sibilance')return p.family==='De-essers';if(task==='Параллельная компрессия / parallel')return p.category==='Dynamics'&&!['Clippers','Brickwall limiters','Multiband maximizers'].includes(p.family);if(task==='Dither / экспорт')return /dither/i.test(p.family+' '+p.name)||['Ozone Maximizer','FabFilter Pro-L 2','FabFilter Pro-L 3'].includes(p.name);if(task==='Контроль / анализ')return p.category==='Metering и utility'||(p.category==='Modulation и stereo'&&p.family.includes('M/S'));if(task==='Delay / echo')return p.category==='Delay';if(task==='Reverb / пространство')return p.category==='Reverb';if(task==='Модуляция / ширина')return p.category==='Modulation и stereo';if(task==='Amp / cabinet / pedal')return p.category==='Guitar и bass rigs';if(task==='Creative FX')return p.category==='Creative FX и sound design';if(task==='Channel strip / macro')return p.category==='Channel strips и macros';return !['Instruments','Metering и utility','Delay','Reverb'].includes(p.category)}
function tierLabel(name,t){if(!t)return'';if(t.recommended?.includes(name))return'Основной';if(t.clean?.includes(name))return'Чистый';if(t.character?.includes(name))return'Характер';if(t.fast?.includes(name))return'Быстрый';return'Ещё'}
function candidatePlugins(source,task){const names=candidateNames(source,task);return names.map(n=>DB.plugins.find(p=>p.name===n)).filter(p=>p&&suitableForTask(p,task))}
function choiceReason(p,source,task){const t=getTaskRec(source,task),pr=DB.profiles[p.familyKey];if(t?.main.includes(p.name))return 'Основной выбор для этого этапа. '+(pr?.choose||'');if(t?.others.includes(p.name))return 'Подходящая альтернатива. '+(pr?.choose||'');return (p.priority||'Альтернатива')+'. '+(pr?.choose||'')}
function builderAnalysis(){if(!state.builder.length)return[{type:'good',text:'Выберите источник, этап и плагин — программа подскажет порядок.'}];const out=[],names=state.builder.map(x=>x.name),dups=names.filter((n,i)=>names.indexOf(n)!==i);if(dups.length)out.push({type:'creative',text:'Используется несколько экземпляров: '+[...new Set(dups)].join(', ')+'. Это допустимо, если у каждого своя задача.'});out.push(...orderDiagnostics());const inserts=state.builder.filter(x=>x.lane==='insert'),fam=CounterUI(inserts.map(x=>DB.plugins.find(p=>p.name===x.name)?.family).filter(Boolean));Object.entries(fam).filter(([,n])=>n>2).forEach(([f,n])=>out.push({type:'warn',text:`В inserts ${n} плагина семейства «${f}». Проверьте, нужны ли все.`}));if(state.builder.some(x=>x.lane==='send'))out.push({type:'',text:'Delay/Reverb: обычно post-fader Send и 100% Wet return. Parallel processing нужно проверить на phase и громкость.'});const plugOf=x=>DB.plugins.find(p=>p.name===x.name),famOf=x=>plugOf(x)?.family||'',catOf=x=>plugOf(x)?.category||'',limiters=inserts.filter(x=>famOf(x)==='Brickwall limiters'),clippers=inserts.filter(x=>famOf(x)==='Clippers'),taskNames=inserts.map(x=>x.task);
if(limiters.length>1)out.push({type:'warn',text:`В цепочке ${limiters.length} лимитера. Обычно достаточно одного в самом конце — иначе теряется динамика.`});
const lastLimiter=inserts.map((x,i)=>famOf(x)==='Brickwall limiters'?i:-1).filter(i=>i>=0).pop();
if(lastLimiter!==undefined){const after=inserts.slice(lastLimiter+1).filter(x=>famOf(x)!=='Clippers'&&x.task!=='Контроль / анализ');if(after.length)out.push({type:'warn',text:`После лимитера стоит ещё обработка: ${after.map(x=>taskRu(x.task)).join(', ')}. Лимитер должен быть последним, иначе он уже не защищает от пиков.`});const clipAfter=inserts.slice(lastLimiter+1).some(x=>famOf(x)==='Clippers');if(clipAfter)out.push({type:'warn',text:'Клиппер стоит после лимитера. Клиппер срезает пики до лимитера, а не после — иначе лимитер уже не видит, что срезать.'})}
const hasEq=inserts.some(x=>x.task==='EQ / тон'||catOf(x)==='EQ и tone shaping'||catOf(x)==='Channel strips и macros'||x.task==='Channel strip / macro');
if(inserts.length>=4&&!hasEq)out.push({type:'warn',text:'В цепочке нет ни одного эквалайзера. Даже простая коррекция тона обычно нужна — проверьте, не забыли ли этап.'});
const masterSource=state.builderSource==='Premaster / Mastering';
if(masterSource&&!limiters.length&&!clippers.length)out.push({type:'warn',text:'Для мастера нет контроля пиков: добавьте лимитер с потолком −1 dBTP.'});
if(masterSource&&!state.builder.some(x=>x.task==='Контроль / анализ'))out.push({type:'warn',text:'Для мастера нет финального замера: проверьте громкость (LUFS), true peak и моно.'});
if(!out.some(x=>['warn','error'].includes(x.type)))out.unshift({type:'good',text:'Routing и технический порядок выглядят логично. Творческие варианты всё равно проверяйте при одинаковой громкости.'});return out}
function CounterUI(arr){return arr.reduce((a,x)=>(a[x]=(a[x]||0)+1,a),{})}
function basePlan(source){const s=source.toLocaleLowerCase('ru');if(s.includes('вокал')||s.includes('vocal'))return['Очистка / repair','EQ / тон','Компрессия / уровень','Сатурация / цвет','Reverb / пространство'];if(s.includes('бочка')||s.includes('kick'))return['Фаза / стерео','EQ / тон','Транзиенты','Низ / фундамент','Limiter / clipper'];if(s.includes('snare')||s.includes('малый'))return['Gate / expander','EQ / тон','Транзиенты','Компрессия / уровень','Reverb / пространство'];if(s.includes('бас')||s.includes('bass')||s.includes('808'))return['Фаза / стерео','EQ / тон','Компрессия / уровень','Низ / фундамент','Сатурация / цвет'];if(s.includes('master')||s.includes('mix bus'))return['EQ / тон','Компрессия / уровень','Сатурация / цвет','Limiter / clipper','Контроль / анализ'];if(s.includes('гитар'))return['Gate / expander','Amp / cabinet / pedal','EQ / тон','Компрессия / уровень','Delay / echo','Reverb / пространство'];return['EQ / тон','Компрессия / уровень','Сатурация / цвет']}
function applyAnalogue(i,name){const old=state.builder[i];if(!old||old.name===name)return;if(state.builder.some((x,j)=>j!==i&&x.name===name)&&!confirm('Этот плагин уже есть в цепи. Использовать второй экземпляр?')){renderContent();return}state.builder[i]=hydrateStepMeta({...old,name,lane:defaultLane(name,old.task),bus:old.lane==='send'?(old.bus||''):'',settings:'',sidechain:null,swappedFrom:old.swappedFrom||old.name});persistBuilder();renderContent()}
function wizardStepAt(c,i){const step=c.steps[i],name=state.wizardSwaps[i];return(!name||name===step.name)?step:{...step,name,settings:'',how:undefined,swappedFrom:step.name}}
function instanceLabel(entry){const same=state.builder.filter(x=>x.name===entry.name);if(same.length<2)return entry.name;return entry.name+' #'+(same.indexOf(entry)+1)}
function builderLaneHTML(items,lane){const group=items.filter(x=>(x.entry.lane||defaultLane(x.entry.name,x.entry.task))===lane);if(!group.length)return'';const meta=laneMeta[lane];return `<section style="margin-bottom:18px"><div class="section-head" style="margin:12px 0 8px"><div><h3>${esc(meta.title)}</h3><p>${esc(meta.desc)}</p></div><span class="badge">${group.length}</span></div><div class="builder-list">${group.map(({entry,plugin:p},localIndex)=>{const i=state.builder.indexOf(entry),rawAlt=candidatePlugins(entry.source,entry.task),alt=rawAlt.some(x=>x.name===p.name)?rawAlt:[p,...rawAlt],stages=getSourceRec(entry.source)?.tasks||[],meta=resolvedStepMeta(entry,entry.source||state.builderSource);return`<div class="builder-item"><div class="step">${lane==='insert'?'I'+(localIndex+1):lane==='send'?'S'+(localIndex+1):lane==='monitor'?'M'+(localIndex+1):'SRC'}</div><div><div class="badges"><span class="badge ${necessityClass(meta)}">${esc(meta.necessityLabel)}</span><span class="badge">${esc(entry.task?taskRu(entry.task):famRu(p.family))}</span>${entry.source?`<span class="badge">${esc(srcRu(entry.source))}</span>`:''}${lane==='send'?`<span class="badge main">${esc(entry.bus||'Send A')}</span>`:''}${entry.sidechain?`<span class="badge fast">БОКОВАЯ ЦЕПЬ</span>`:''}</div><b>${esc(instanceLabel(entry))}</b>${entry.swappedFrom?`<div class="badges"><span class="badge fast">ЗАМЕНА</span></div>`:''}<div class="builder-desc">${esc(pluginBlurb(p))}</div>${builderStepInfoHTML(entry,p)}${plainSettings(entry.settings)?`<div class="notice" style="margin-top:8px"><b>Стартовые настройки:</b> ${esc(plainSettings(entry.settings))}</div>`:''}<div class="form-grid" style="margin-top:8px"><div class="field full"><label>Этап</label><select data-stage-index="${i}">${stages.map(t=>`<option value="${esc(t.task)}" ${entry.task===t.task?'selected':''}>${esc(taskRu(t.task))} — ${esc(stageHelp[t.task]||'')}</option>`).join('')}</select></div></div>${swapButtonHTML(p,entry.task,`data-pick-swap="${i}"`,entry.swappedFrom)}<div class="form-grid" style="margin-top:8px"><div class="field full"><label>Маршрут</label><select data-lane-index="${i}">${Object.entries(laneMeta).map(([k,v])=>`<option value="${k}" ${lane===k?'selected':''}>${esc(v.title)}</option>`).join('')}</select></div></div>${lane==='send'?`<div class="field" style="margin-top:8px"><label>Посыл / параллельная шина</label><input data-bus-index="${i}" value="${esc(entry.bus||'Send A')}"></div>`:''}${entry.sidechain?`<div class="panel" style="margin-top:8px"><div class="dev">МАРШРУТ БОКОВОЙ ЦЕПИ</div><div class="form-grid"><div class="field"><label>Источник / ключ</label><input data-sc-source="${i}" value="${esc(entry.sidechain.source||'')}"></div><div class="field"><label>Target</label><input data-sc-target="${i}" value="${esc(entry.sidechain.target||'')}"></div><div class="field"><label>Вход ключа</label><input data-sc-key="${i}" value="${esc(entry.sidechain.keyInput||'External Sidechain')}"></div><div class="field"><label>Диапазон частот</label><input data-sc-range="${i}" value="${esc(entry.sidechain.frequencyRange||'Broadband')}"></div></div></div>`:(['Компрессия / уровень','EQ / тон'].includes(entry.task)?`<button class="ghost" data-add-sidechain="${i}" style="margin-top:8px">＋ Добавить боковую цепь</button>`:'')}<div class="builder-desc"><b>Позиция:</b> ${esc(DB.profiles[p.familyKey]?.position||'')}</div></div><div class="builder-actions"><button data-open-builder-plugin="${esc(p.name)}" title="Описание" aria-label="Открыть описание ${esc(p.name)}">?</button><button data-move="${i},-1" title="Вверх внутри маршрута" aria-label="Переместить ${esc(p.name)} вверх">↑</button><button data-move="${i},1" title="Вниз внутри маршрута" aria-label="Переместить ${esc(p.name)} вниз">↓</button><button data-del-step="${i}" title="Удалить" aria-label="Удалить ${esc(p.name)} из цепочки">×</button></div></div>`}).join('')}</div></section>`}
function loadPresetToBuilder(preset){if(!confirmReplaceBuilder())return false;state.builder=preset.steps.map(x=>({...x,source:preset.source,lane:x.lane||defaultLane(x.name,x.task),bus:x.bus||'',settings:x.settings||'',sidechain:x.sidechain||null,uid:(crypto.randomUUID?crypto.randomUUID():Date.now()+'-'+Math.random())}));state.builderSource=preset.source;state.builderPreset=preset.id;persistBuilder();return true}
function wizardView(){const step=state.wizardStep;let body='';if(step===1)body=`<div class="section-head"><div><h2>Что вы обрабатываете?</h2><p>Сначала выберите группу источников.</p></div></div><div class="choice-grid">${sourceGroups.map(g=>`<button class="choice-card" data-wizard-group="${esc(g)}"><h3>${esc(g)}</h3><p>${DB.sources.filter(s=>s.group===g).map(s=>s.name).join(' · ')}</p></button>`).join('')}</div>`;else if(step===2){const ss=DB.sources.filter(s=>s.group===state.wizardGroup);body=`<div class="section-head"><div><h2>Выберите источник</h2><p>${esc(state.wizardGroup)}</p></div><button class="ghost" data-wizard-back="1">← Назад</button></div><div class="choice-grid">${ss.map(s=>`<button class="choice-card" data-wizard-source="${esc(s.name)}"><h3>${esc(s.name)}</h3><p>${s.tasks.length} релевантных этапов · ${s.count} вариантов</p></button>`).join('')}</div>`}else if(step===3){const presets=DB.chains.filter(c=>c.source===state.wizardSource);body=`<div class="section-head"><div><h2>Какой результат нужен?</h2><p>${esc(state.wizardSource)} — выберите готовый пресет для этого инструмента.</p></div><button class="ghost" data-wizard-back="2">← Назад</button></div><div class="choice-grid">${presets.map(c=>`<button class="choice-card" data-wizard-preset="${esc(c.id)}"><div class="badges"><span class="badge main">CURATED</span><span class="badge fast">WEB-AUDITED</span><span class="badge">${plural(c.steps.length,'звено','звена','звеньев')}</span></div><h3>${esc(c.style||c.goal)}</h3><p>${esc(c.setup)}</p><div class="chain-flow">${esc(c.chain)}</div></button>`).join('')}</div>`}else{const c=DB.chains.find(x=>x.id===state.wizardPreset);body=c?`<div class="section-head"><div><h2>Цепочка готова</h2><p>${esc(srcRu(c.source))} · ${esc(c.style)}</p></div><button class="ghost" data-wizard-back="3">← Другой preset</button></div><div class="panel">${pickerHTMLWhenOpen()}${preflightHTML(c)}<div class="simple-chain">${c.steps.map((s,i)=>chainStepHTML(wizardStepAt(c,i),i,c.source,`data-wizard-swap="${i}"`)).join('')}</div>${chainAuditHTML(c)}<div class="toolbar"><button class="primary" id="wizardUse">Использовать цепь</button><button class="ghost" id="wizardExpert">Изменить вручную</button></div></div>`:'<div class="empty">Preset не найден.</div>'}return `<div class="wizard-progress">${[1,2,3,4].map(n=>`<span class="${n<=step?'on':''}"></span>`).join('')}</div>${body}`}
const STAGE_LIST=['Gain staging / уровни','Тюнинг / pitch','Шумодав / denoise','Фаза / стерео','Gate / expander','Убрать резкость / de-harsh','EQ / тон','Amp / cabinet / pedal','Channel strip / macro','Компрессия / уровень','Параллельная компрессия / parallel','Транзиенты','Де-эссер / sibilance','Низ / фундамент','Сатурация / цвет','Модуляция / ширина','Delay / echo','Reverb / пространство','Creative FX','Limiter / clipper','Dither / экспорт','Контроль / анализ'];
const CAT_STAGE={'Dynamics':'Компрессия / уровень','EQ и tone shaping':'EQ / тон','Saturation и color':'Сатурация / цвет','Reverb':'Reverb / пространство','Delay':'Delay / echo','Modulation и stereo':'Модуляция / ширина','Creative FX и sound design':'Creative FX','Channel strips и macros':'Channel strip / macro','Guitar и bass rigs':'Amp / cabinet / pedal','Metering и utility':'Контроль / анализ','Cleanup и restoration':'Шумодав / denoise','Low-end processing':'Низ / фундамент'};
const STAGE_RULES=[[/де-?эсс|de-?ess|sibil/,'Де-эссер / sibilance'],[/dither|диттер/,'Dither / экспорт'],[/параллельн|parallel/,'Параллельная компрессия / parallel'],[/тюнинг|tuning|pitch|высот|melodyne|auto-?tune/,'Тюнинг / pitch'],[/de-?harsh|резкост|harsh|fizz|refinement/,'Убрать резкость / de-harsh'],[/шумодав|denois|noise|шум|clarity|de-?reverb|reverb removal/,'Шумодав / denoise'],[/gain stag|выставить уровн|\btrim\b|\bgain\b/,'Gain staging / уровни'],[/низ|low.?end|\bsub\b|фундамент|саб/,'Низ / фундамент'],[/gate|expander|гейт/,'Gate / expander'],[/транзиент|transient/,'Транзиенты'],[/limiter|clipper|лимит|максимиз|mastering|мастеринг/,'Limiter / clipper'],[/метр|meter|анализ|аналит|контрол|спектро|lufs|громкомер|референс|analysis/,'Контроль / анализ'],[/reverb|реверб|пространств|hall|plate|chamber|ambien/,'Reverb / пространство'],[/delay|дилей|echo|эхо|повтор/,'Delay / echo'],[/модул|modul|хорус|chorus|флэндж|flanger|phaser|вибрат|tremolo|ширин|width/,'Модуляция / ширина'],[/фаз|phase|стерео|stereo|mid.?side|\bm\/s\b|моно|mono|панорам|panoram/,'Фаза / стерео'],[/amp|cabinet|\bкаб\b|педал|pedal|усилител|guitar.?rig/,'Amp / cabinet / pedal'],[/creative|креатив|sound design|спецэффект/,'Creative FX'],[/strip|канальн|channel|macro|макро/,'Channel strip / macro'],[/сатурац|дисторшн|перегруз|distort|color|окрас|тепл|harmon|драйв|drive|кранч|cruch/,'Сатурация / цвет'],[/эквалайз|\beq\b|тональн|\btone\b|фильтр|filter|частот|shelf|bell/,'EQ / тон'],[/компресс|compres|уровень|\blevel\b|динамик|dynamics/,'Компрессия / уровень']];
function canonStage(text){const t=String(text||'').toLocaleLowerCase('ru');if(!t)return '';for(const rule of STAGE_RULES){if(rule[0].test(t))return rule[1]}return ''}
const _stageCache=new Map();
function pluginStages(p){if(!p)return [];const hit=_stageCache.get(p.name);if(hit)return hit;const out=[];const add=v=>{if(v&&STAGE_LIST.includes(v)&&!out.includes(v))out.push(v)};for(const u of p.uses||[])add(canonStage(u.task));add(canonStage([p.category,p.family,p.kind].filter(Boolean).join(' ')));add(CAT_STAGE[p.category]);_stageCache.set(p.name,out);return out}
function pickerDefault(over){return Object.assign({open:false,mode:'add',index:-1,task:'',query:'',category:'',family:'',developer:[],priority:'',level:[],status:[],char:[],favOnly:false,ownedOnly:false,limit:24},over||{})}
function pickerState(){if(!state.picker)state.picker=pickerDefault({scope:state.builderSource?'source':'all'});return state.picker}
function pickerScopeMatch(p,scope){if(scope==='all')return true;const src=state.builderSource;if(!src)return false;if(scope==='universal')return !!(p.anySource||(p.uses||[]).some(u=>u.source===src));return (p.uses||[]).some(u=>u.source===src)}
function pickerCount(scope){const k=pickerState();const toks=k.query.trim()?k.query.trim().toLocaleLowerCase('ru').split(/\s+/).filter(Boolean):[];return DB.plugins.filter(p=>{const nameHit=toks.length>0&&toks.every(t=>(p.name+' '+p.developer).toLocaleLowerCase('ru').includes(t));return (!k.task||pluginStages(p).includes(k.task)||pickerRelatedReason(p,k.task)||nameHit)&&(nameHit||pickerScopeMatch(p,scope))}).length}
const PICK_NOUN={'Компрессия / уровень':'компрессор','EQ / тон':'эквалайзер','Сатурация / цвет':'сатурация','Транзиенты':'транзиент-дизайнер','Gate / expander':'гейт','Limiter / clipper':'лимитер','Де-эссер / sibilance':'де-эссер','Тюнинг / pitch':'тюнинг','Шумодав / denoise':'шумодав','Убрать резкость / de-harsh':'de-harsh','Параллельная компрессия / parallel':'параллельная компрессия'};
function pickerNormal(task){return PICK_NOUN[task]||String(taskRu(task)||'').toLocaleLowerCase('ru')}
function pickerRelatedReason(p,task){if(!task||pluginStages(p).includes(task))return '';const cat=p.category||'';if(cat==='Channel strips и macros'&&['Компрессия / уровень','EQ / тон','Сатурация / цвет','Транзиенты','Gate / expander','Де-эссер / sibilance'].includes(task))return 'Готовая полоса канала: внутри есть несколько обработок, включая этот этап. Плагин делает больше, чем один шаг.';if(task==='Компрессия / уровень'&&cat==='Dynamics')return 'Другая динамическая обработка: может подойти по характеру, но это не классический компрессор.';if(task==='EQ / тон'&&cat==='Cleanup и restoration')return 'Чистящий плагин тоже меняет частоты, но заменяет эквалайзер только частично.';if(task==='Сатурация / цвет'&&cat==='Dynamics')return 'Компрессор с окраской добавляет плотность, но это не сатурация.';if(task==='Транзиенты'&&cat==='Dynamics')return 'Динамическая обработка может менять атаку, но не так точно, как транзиент-дизайнер.';if(task==='Де-эссер / sibilance'&&cat==='Dynamics')return 'Компрессор с боковой цепью иногда используют для шипящих, но это обходной путь.';if(task==='Dither / экспорт'&&suitableForTask(p,task))return 'Умеет добавлять dither при экспорте — проверьте, что он включён в настройках.';if(task==='Gain staging / уровни'&&suitableForTask(p,task))return 'Умеет менять уровень или trim — подходит, чтобы выставить уровни.';if(task==='Параллельная компрессия / parallel'&&suitableForTask(p,task))return 'Компрессор можно поставить на отдельную параллельную ветку.';return ''}
function pickerIsExact(p,task){return !task||pluginStages(p).includes(task)}
function pickerOffStage(p,task){return !!task&&!pluginStages(p).includes(task)&&!pickerRelatedReason(p,task)}
function pickerResults(){const k=pickerState(),q=k.query.trim().toLocaleLowerCase('ru'),toks=q?q.split(/\s+/).filter(Boolean):[];const list=DB.plugins.filter(p=>{if(k.mode==='swap'&&k.index>=0&&state.builder[k.index]&&state.builder[k.index].name===p.name)return false;if(k.mode==='wizard'&&k.index>=0){const _w=DB.chains.find(c=>c.id===state.wizardPreset)?.steps?.[k.index];if(_w&&_w.name===p.name)return false}const nameHit=toks.length>0&&toks.every(t=>(p.name+' '+p.developer).toLocaleLowerCase('ru').includes(t));if(k.task&&!pluginStages(p).includes(k.task)&&!pickerRelatedReason(p,k.task)&&!nameHit)return false;if(!nameHit&&!pickerScopeMatch(p,k.scope))return false;if(k.category&&p.category!==k.category)return false;if(k.family&&p.family!==k.family)return false;if(k.developer.length&&!k.developer.includes(p.developer))return false;if(k.priority&&p.priority!==k.priority)return false;if(k.level.length&&!k.level.includes((p.markers||{}).level))return false;if(k.status.length&&!k.status.includes((p.markers||{}).status))return false;if(k.char.length&&!((p.markers||{}).chars||[]).some(c=>k.char.includes(c)))return false;if(k.favOnly&&!state.favorites.has(p.name))return false;if(k.ownedOnly&&!state.owned.has(p.name))return false;if(toks.length){const hay=(p.search+' '+p.name+' '+p.developer+' '+p.family+' '+catLabel(p.category)+' '+pluginStages(p).join(' ')).toLocaleLowerCase('ru');if(!toks.every(t=>hay.includes(t)))return false}return true});return list.sort((a,b)=>{const ea=pickerIsExact(a,k.task)?1:0,eb=pickerIsExact(b,k.task)?1:0;return (eb-ea)||((pickerOffStage(a,k.task)?1:0)-(pickerOffStage(b,k.task)?1:0))||(pickerRank(b)-pickerRank(a))||a.name.localeCompare(b.name,'ru')})}
function pickerRank(p){const k=pickerState();let s=0;const q=k.query.trim().toLocaleLowerCase('ru');if(q){const n=p.name.toLocaleLowerCase('ru');if(n===q)s+=30;else if(n.startsWith(q))s+=20;else if(n.includes(q))s+=12}if(state.builderSource&&(p.uses||[]).some(u=>u.source===state.builderSource))s+=40;if(p.anySource)s+=8;if(k.task&&pluginStages(p).includes(k.task))s+=4;if(String(p.priority).includes('Основной'))s+=3;if(String(p.priority).includes('Быстрый'))s+=1;if((p.uses||[]).length)s+=1;if(k.mode==='swap'&&k.index>=0){const cur=state.builder[k.index];if(cur&&cur.task&&pluginStages(p).includes(cur.task))s+=6}return s}
function pickerSourceControl(){return `<div class="field"><label>Инструмент / источник</label><select id="builderSource"><option value="">Не выбран — весь каталог</option>${sourceOptions(state.builderSource)}</select></div>`}
function pickerSelect(id,label,value,opts){return `<select id="${id}" aria-label="${label}"><option value="">${label}</option>${opts.map(o=>`<option value="${esc(o.v)}" ${value===o.v?'selected':''}>${esc(o.t)}</option>`).join('')}</select>`}
function pickerRow(p){const k=pickerState(),st=pluginStages(p),src=state.builderSource,onSrc=!!src&&(p.uses||[]).some(u=>u.source===src);const badge=onSrc?'<span class="badge main">проверен на этом инструменте</span>':(p.anySource?'<span class="badge fast">любой источник</span>':((p.uses||[]).length?'<span class="badge">другие инструменты</span>':'<span class="badge conditional">роль не заявлена</span>'));const stageTxt=st.length?esc(st.slice(0,2).join(' · ')):esc(catLabel(p.category)),stageWhy=pickerRelatedReason(p,k.task),why=!pickerIsExact(p,k.task)?(stageWhy||('В каталоге есть, но для этапа «'+taskRu(k.task)+'» роль не заявлена. Можно поставить вручную.')):'';return `<div class="pick-row" data-pick-row="${esc(p.name)}"><div><div class="badges">${badge}${pickerOffStage(p,k.task)?'<span class="badge conditional">вне этапа</span>':''}<span class="badge">${stageTxt}</span>${String(p.priority).includes('Основной')?'<span class="badge main">Основной</span>':''}${state.owned.has(p.name)?'<span class="badge">у меня есть</span>':''}${state.favorites.has(p.name)?'<span class="badge">★</span>':''}</div><b>${esc(p.name)}</b><div class="dev">${esc(p.developer)} · ${esc(famRu(p.family))}</div>${why?`<div class="pick-maybe-reason"><b>Почему в списке:</b> ${esc(why)}</div>`:''}<p class="builder-desc">${esc(aiClip(pluginBlurb(p),170))}</p>${pickerRowDiff(p)}</div><div class="pick-actions"><button class="primary" data-pick-apply="${esc(p.name)}">${k.mode==='add'?'＋ В цепочку':'Заменить'}</button><button class="ghost" data-pick-card="${esc(p.name)}" title="Открыть карточку" aria-label="Открыть карточку ${esc(p.name)}">?</button></div></div>`}
function pickerContext(){const k=pickerState();if(k.mode==='swap'&&k.index>=0){const cur=state.builder[k.index];if(cur)return {task:cur.task||'',source:cur.source||state.builderSource||'',name:cur.name||''}}if(k.mode==='wizard'&&k.index>=0){const st=DB.chains.find(c=>c.id===state.wizardPreset)?.steps?.[k.index];if(st)return {task:st.task||'',source:st.source||state.builderSource||'',name:state.wizardSwaps[k.index]||st.name||''}}return {task:k.task||'',source:state.builderSource||'',name:''}}
function pickerExplainHTML(){const k=pickerState(),ctx=pickerContext();if(!ctx.task)return '<div class="stage-explain"><div class="stage-head"><b>Этап не выбран</b></div><p>Выберите этап в фильтре «Любой этап» — здесь появится пояснение: зачем он нужен, на что смотреть и какая ошибка встречается чаще всего. Пока этап не выбран, ориентируйтесь на бейджи в строках: они показывают, для каких этапов заявлен плагин.</p></div>';const ex=stageExplain(ctx.task);if(!ex)return '';const note=stageNote(ctx.task,ctx.source);return `<div class="stage-explain"><div class="stage-head"><b>Этап: ${esc(taskRu(ctx.task))}</b>${ctx.source?`<span class="badge">${esc(srcRu(ctx.source))}</span>`:''}${ctx.name?`<span class="badge fast">сейчас: ${esc(ctx.name)}</span>`:''}</div><p><b>Зачем этот этап:</b> ${esc(ex.what)}</p><p><b>Когда нужен:</b> ${esc(ex.when)}</p>${note?`<p class="stage-note"><b>У этого источника:</b> ${esc(note)}</p>`:''}<p><b>На что смотреть при выборе:</b> ${esc(ex.listen)}</p><p class="stage-mistake"><b>Типичная ошибка:</b> ${esc(ex.mistake)}</p></div>`}
function pickerRowDiff(p){const k=pickerState(),ctx=pickerContext();const cur=ctx.name&&ctx.name!==p.name?DB.plugins.find(x=>x.name===ctx.name):null;const hint=cur?analogueHint(cur,p.name):'';const t=ctx.task?getTaskRec(ctx.source,ctx.task):null;const tier=ctx.task?tierLabel(p.name,t):'';if(!hint&&!tier)return '';return `<div class="pick-diff">${tier?`<span class="badge">${esc(tier)}</span><span class="pick-tier">${esc(tierExplain(tier))}</span>`:''}${hint?`<div class="pick-hint"><b>Отличие от ${esc(cur.name)}:</b> ${esc(hint)}</div>`:''}</div>`}
function pickerHTMLWhenOpen(){return pickerState().open?pickerHTML():''}
function pickerHTML(){const k=pickerState(),res=pickerResults(),shown=res.slice(0,k.limit),src=state.builderSource;const cur=k.mode==='swap'&&k.index>=0?state.builder[k.index]:null;const wiz=k.mode==='wizard'?DB.chains.find(c=>c.id===state.wizardPreset)?.steps?.[k.index]:null;const head=k.mode==='add'?'Добавить плагин в цепочку':'Заменить плагин в шаге';const total=DB.plugins.length;const stageSub=k.task?(stageNeedsPlugin(k.task)?('Этап «'+k.task+'»: '+res.length+' из '+total+' плагинов. Остальные — кнопкой «Показать весь каталог».'):('Этап «'+k.task+'» — плагин не требуется, он делается в DAW. Ниже — плагины, которые можно добавить вручную.')):('Весь каталог: '+total+' плагинов. Ищите по названию, фирме или задаче — этап и инструмент можно не выбирать.');const sub=k.mode==='add'?stageSub:'Шаг «'+esc(cur?.task||wiz?.task||'')+'» · сейчас '+esc(cur?.name||wiz?.name||'')+'. Этап шага сохранится, меняется только плагин.';const filtersOn=!!(k.task||k.category||k.family||k.developer.length||k.priority||k.level.length||k.status.length||k.char.length||k.favOnly||k.ownedOnly||k.scope!=='all');const fams=(k.category?DB.families.filter(f=>f.category===k.category):DB.families);const scope=(key,label)=>{const off=(key!=='all')&&!src;return `<button data-picker-scope="${key}" class="${k.scope===key?'on':''}" ${off?'disabled title="Сначала выберите инструмент"':''}>${label} · ${off?0:pickerCount(key)}</button>`};return `<div class="picker-backdrop" id="pickerBackdrop" aria-hidden="true"></div><div class="picker picker-drawer" id="pluginPicker" role="dialog" aria-modal="true" aria-labelledby="pickerTitle"><div class="picker-head"><div><h3 id="pickerTitle">${head}</h3><div class="muted">${sub}</div></div><button class="ghost" id="pickerClose" aria-label="Закрыть список">× Закрыть</button></div><div class="form-grid" style="margin-top:12px">${k.mode==='add'?`<div class="field full">${pickerSourceControl()}</div>`:''}<div class="field full"><label>Поиск по каталогу</label><input id="pickerQuery" value="${esc(k.query)}" placeholder="Например: Pro-Q, компрессор, tape, вокал" aria-label="Поиск плагина в каталоге"></div></div><div class="picker-scope">${scope('source','На этом инструменте')}${scope('universal','Этот + универсальные')}${scope('all','Весь каталог')}${src?'':'<span class="muted" style="font-size:12px">Инструмент не выбран — показан весь каталог.</span>'}</div><div class="toolbar" style="margin-top:8px"><button class="ghost" id="pickerShowAll" data-picker-all ${filtersOn?'':'disabled'}>Показать весь каталог · ${DB.plugins.length}</button><span class="muted" style="font-size:12px">${filtersOn?'снимает фильтры этапа и категорий':'все плагины уже показаны'}</span></div><div class="pick-filters"><select id="pickerTask" aria-label="Этап обработки"><option value="">Любой этап</option>${STAGE_LIST.map(s=>`<option value="${esc(s)}" ${k.task===s?'selected':''}>${esc(s)}</option>`).join('')}</select>${pickerSelect('pickerCategory','Все категории',k.category,categories.map(c=>({v:c,t:catLabel(c)})))}${pickerSelect('pickerFamily','Все семейства',k.family,fams.map(f=>({v:f.name,t:famRu(f.name)})))}${multiFilterHTML('pickerDeveloper','Производители','Все производители',developers.map(d=>({v:d,t:d})),k.developer)}${pickerSelect('pickerPriority','Любой приоритет',k.priority,[...new Set(DB.plugins.map(p=>p.priority))].filter(Boolean).map(v=>({v,t:v})))}${multiFilterHTML('pickerLevel','Сложность','Любая сложность',Object.entries((DB.markerLabels||{}).level||{}).map(([v,t])=>({v,t})),k.level)}${multiFilterHTML('pickerStatus','Статус','Любой статус',Object.entries((DB.markerLabels||{}).status||{}).map(([v,t])=>({v,t})),k.status)}${multiFilterHTML('pickerChar','Характер','Любой характер',Object.entries((DB.markerLabels||{}).chars||{}).map(([v,t])=>({v,t})),k.char)}</div><div class="toolbar" style="margin-top:4px"><button class="ghost ${k.favOnly?'main':''}" data-picker-flag="favOnly" aria-pressed="${k.favOnly}">★ Только избранное</button><button class="ghost ${k.ownedOnly?'main':''}" data-picker-flag="ownedOnly" aria-pressed="${k.ownedOnly}">✓ Только мои</button><button class="ghost" id="pickerReset">Сбросить фильтры</button></div>${!stageNeedsPlugin(k.task)?stageDawInfoHTML(k.task,{compact:true}):''}${pickerExplainHTML()}<div class="pick-count"><b>${!stageNeedsPlugin(k.task)?`Плагин не требуется${res.length?` · можно добавить вручную: ${res.length}`:' · подходящих в каталоге нет'}`:`Найдено: ${res.length} из ${DB.plugins.length}`}</b>${res.length>shown.length?`<span>· показано ${shown.length}</span>`:`<span>· показаны все</span>`}${k.task?`<span class="badge">этап: ${esc(k.task)}</span><span>· точно ${res.filter(p=>pickerIsExact(p,k.task)).length}, может подойти ${res.filter(p=>!pickerIsExact(p,k.task)&&!pickerOffStage(p,k.task)).length}${res.filter(p=>pickerOffStage(p,k.task)).length?' · вне этапа '+res.filter(p=>pickerOffStage(p,k.task)).length:''}</span>`:''}</div><div class="pick-list">${shown.length?(()=>{const exact=shown.filter(p=>pickerIsExact(p,k.task)),maybe=shown.filter(p=>!pickerIsExact(p,k.task)&&!pickerOffStage(p,k.task)),off=shown.filter(p=>pickerOffStage(p,k.task));if(!k.task)return shown.map(pickerRow).join('');const exactLabel=['Gain staging / уровни','Dither / экспорт','Параллельная компрессия / parallel'].includes(k.task)?'Подходит для этапа':'Точно подходит: '+pickerNormal(k.task);return `${exact.length?`<div class="pick-group"><b>${esc(exactLabel)}</b><span>плагин заявлен для этого этапа</span></div>${exact.map(pickerRow).join('')}`:''}${maybe.length?`<div class="pick-group maybe"><b>Может подойти, но это не ${esc(pickerNormal(k.task))}</b><span>ниже — почему плагин попал в список</span></div>${maybe.map(pickerRow).join('')}`:''}${off.length?`<div class="pick-group maybe"><b>Есть в каталоге, но не для этого этапа</b><span>поиск нашёл по названию — можно поставить вручную</span></div>${off.map(pickerRow).join('')}`:''}`})():(!stageNeedsPlugin(k.task)?'<div class="empty" style="padding:26px 10px"><b>Для этого этапа плагин не нужен.</b><br>Выставьте уровни в DAW: фейдеры, Clip Gain / trim и meters. Если всё же хотите добавить плагин вручную, снимите фильтр этапа.</div>':'<div class="empty" style="padding:26px 10px">Ничего не найдено. Снимите часть фильтров или измените запрос.</div>')}</div>${res.length>shown.length?`<div class="toolbar" style="justify-content:center;margin-top:12px"><button class="ghost" id="pickerMore">Показать остальные ${res.length-shown.length}</button></div>`:''}</div>`}
function swapButtonHTML(plugin,task,attr,swappedFrom){const n=task?DB.plugins.filter(p=>pluginStages(p).includes(task)).length:DB.plugins.length;const why=swappedFrom?analogueHint(DB.plugins.find(p=>p.name===swappedFrom),plugin.name):'';return `<div class="field" style="margin-top:8px"><label>Заменить в этом шаге</label><div class="toolbar"><button class="ghost" ${attr} aria-label="Открыть список замен для ${esc(plugin.name)}">⇄ Заменить плагин · ещё ${Math.max(0,n-1)} по роли</button></div>${why?`<div class="builder-desc">Чем отличается: ${esc(why)}</div>`:''}</div>`}
function pickerApply(name){const k=pickerState(),p=DB.plugins.find(x=>x.name===name);if(!p)return;if(k.mode==='wizard'){state.wizardSwaps={...state.wizardSwaps,[k.index]:name};state.picker=Object.assign({},k,{open:false});toast('Заменено: '+name);renderContent();return}if(k.mode==='swap'){state.picker=Object.assign({},k,{open:false});applyAnalogue(k.index,name);return}const st=pluginStages(p),src=k.source||state.builderSource||'',use=p.uses.find(u=>!src||u.source===src),task=k.task&&st.includes(k.task)?k.task:(use&&st.includes(use.task)?use.task:(st[0]||''));if(state.builder.some(x=>x.name===name)&&!confirm('Этот плагин уже есть в цепи. Добавить второй экземпляр?'))return;state.builder.push(hydrateStepMeta({uid:uid(),name,source:src,task,lane:defaultLane(name,task),bus:task==='Параллельная компрессия / parallel'?'Parallel A':'',settings:''}));state.picker=Object.assign({},k,{open:false});persistBuilder();toast('В цепочку добавлено: '+name+(task?' · '+task:''));renderContent()}
function openPicker(mode,index,task){const over={open:true,mode:mode,index:typeof index==='number'?index:-1,task:task||'',source:state.builderSource||''};over.scope=state.builderSource?'source':'all';state.picker=pickerDefault(over);renderContent();requestAnimationFrame(()=>{const el=$('#pluginPicker');if(el){if(el.scrollIntoView&&!el.classList.contains('picker-drawer'))el.scrollIntoView({behavior:'smooth',block:'center'});const q=$('#pickerQuery');if(q)q.focus({preventScroll:true})}})}
function attachPicker(){const k=pickerState();const back=$('#pickerBackdrop');if(back)back.onclick=()=>{if(k.open){state.picker=Object.assign({},k,{open:false});renderContent()}};const close=$('#pickerClose');if(close)close.onclick=()=>{state.picker=Object.assign({},k,{open:false});renderContent()};const add=$('#pickerAdd');if(add)add.onclick=()=>openPicker('add');$$('[data-pick-swap]').forEach(b=>b.onclick=()=>{const i=+b.dataset.pickSwap;const e=state.builder[i];if(e)openPicker('swap',i,e.task)});$$('[data-wizard-swap]').forEach(b=>b.onclick=()=>{const i=+b.dataset.wizardSwap;const c=DB.chains.find(x=>x.id===state.wizardPreset);const st=c?.steps?.[i];openPicker('wizard',i,st?st.task:'')});$$('[data-picker-scope]').forEach(b=>b.onclick=()=>{if(b.disabled)return;state.picker=Object.assign({},k,{scope:b.dataset.pickerScope,limit:24});renderContent()});const task=$('#pickerTask');if(task)task.onchange=()=>{state.picker=Object.assign({},k,{task:task.value,limit:24});renderContent();requestAnimationFrame(()=>$('#pickerTask')?.focus())};const q=$('#pickerQuery');if(q)q.oninput=()=>{const v=q.value,pos=q.selectionStart;state.picker=Object.assign({},k,{query:v,limit:24});renderContent();const next=$('#pickerQuery');if(next){next.focus();try{next.setSelectionRange(pos,pos)}catch(e){}}};[['pickerCategory','category'],['pickerFamily','family'],['pickerPriority','priority']].forEach(pair=>{const el=$('#'+pair[0]);if(el)el.onchange=()=>{const patch={limit:24};patch[pair[1]]=el.value;if(pair[1]==='category')patch.family='';state.picker=Object.assign({},k,patch);renderContent();requestAnimationFrame(()=>$('#'+pair[0])?.focus())}});
[['pickerDeveloper','developer'],['pickerLevel','level'],['pickerStatus','status'],['pickerChar','char']].forEach(([id,key])=>{
  const box=$('#'+id);if(!box)return;
  const commit=(values)=>{const snap=mfSnapshot(id),patch={limit:24};patch[key]=values;state.multiOpen=id;state.picker=Object.assign({},k,patch);renderContent();requestAnimationFrame(()=>mfRestore(id,snap))};
  $$(`[data-mf="${id}"]`).forEach(cb=>cb.onchange=()=>commit($$(`[data-mf="${id}"]:checked`).map(x=>x.value)));
  const all=box.querySelector('[data-mf-all]');
  if(all)all.onclick=(e)=>{e.preventDefault();commit($$(`[data-mf="${id}"]`).map(x=>x.value))};
  const clear=box.querySelector('[data-mf-clear]');
  if(clear)clear.onclick=(e)=>{e.preventDefault();commit([])};
  const search=box.querySelector('[data-mf-search]');
  if(search)search.oninput=()=>{const q=search.value.trim().toLocaleLowerCase('ru');box.querySelectorAll('.mf-row').forEach(row=>{row.hidden=!!q&&!row.dataset.mfText.includes(q)})};
  const sum=box.querySelector('summary');
  if(sum)sum.onclick=()=>{requestAnimationFrame(()=>{state.multiOpen=box.open?box.id:''})};box.addEventListener('toggle',()=>{state.multiOpen=box.open?box.id:''});
});$$('[data-picker-flag]').forEach(b=>b.onclick=()=>{const f=b.dataset.pickerFlag,patch={limit:24};patch[f]=!k[f];state.picker=Object.assign({},k,patch);renderContent()});const more=$('#pickerMore');if(more)more.onclick=()=>{state.picker=Object.assign({},k,{limit:k.limit+48});renderContent()};const showAll=$('#pickerShowAll');if(showAll)showAll.onclick=()=>{state.picker=pickerDefault({open:true,mode:k.mode,index:k.index,task:'',scope:'all'});renderContent()};const reset=$('#pickerReset');if(reset)reset.onclick=()=>{state.picker=pickerDefault({open:true,mode:k.mode,index:k.index,task:'',scope:state.builderSource?'source':'all'});renderContent()};const srcSel=$('#builderSource');if(srcSel)srcSel.onchange=()=>{state.builderSource=srcSel.value;state.builderTask='';state.builderPlugin='';state.builderPreset='';state.picker=Object.assign({},k,{scope:srcSel.value?'source':'all',limit:24});persistBuilder();renderContent()};$$('[data-pick-apply]').forEach(b=>b.onclick=()=>pickerApply(b.dataset.pickApply));$$('[data-pick-card]').forEach(b=>b.onclick=()=>openPlugin(b.dataset.pickCard))}
function simpleAddPanel(){return `<div class="panel" style="margin-bottom:15px"><div class="dev">ДОБАВИТЬ ПЛАГИН</div><p class="muted">Откройте каталог: поиск, фильтры и все ${DB.plugins.length} плагинов. Этап и инструмент выбирать не обязательно — программа подскажет этап по самой карточке.</p><div class="form-grid">${pickerSourceControl()}</div><div class="toolbar" style="margin-top:10px"><button class="primary" id="pickerAdd">＋ Открыть список плагинов</button><button class="ghost" id="simpleAddClose">Свернуть</button></div></div>${pickerState().open?pickerHTML():''}`}
function skeletonsData(){return (DB.skeletons&&DB.skeletons.sources)||{}}
function skeletonForSource(src){return skeletonsData()[src]||null}
function skeletonVariantId(){const v=state.skeletonVariant;return ['min','normal','character'].includes(v)?v:'normal'}
function skeletonCurrent(src){const d=skeletonForSource(src);if(!d)return null;return d.variants.find(v=>v.id===skeletonVariantId())||d.variants[1]||d.variants[0]||null}
function skeletonNeedLabel(n){return n==='required'?'Обязательно':n==='conditional'?'Если нужно':'По желанию'}
function skeletonStageLabel(s){return s.label||taskRu(s.task)}
function skeletonDoneFor(task){return state.builder.find(x=>x.task===task)||null}
function skeletonStageRowHTML(s,src,i){const free=!stageNeedsPlugin(s.task),done=skeletonDoneFor(s.task),why=state.skeletonWhy?stageExplainHTML(s.task,src,true):'',daw=free?stageDawInfoHTML(s.task,{compact:true,index:i}):'';return `<div class="skeleton-step ${done||free?'done':''}"><div class="skeleton-num">${i+1}</div><div><div class="skeleton-meta"><b>${esc(skeletonStageLabel(s))}</b><span class="badge ${s.need==='required'?'main':s.need==='optional'?'unique':''}">${skeletonNeedLabel(s.need)}</span><span class="badge">${esc(taskRu(s.task))}</span>${free?stageDawBadge(s.task)+'<span class="badge fast">✓ делается в DAW</span>':done?`<span class="badge fast">✓ ${esc(instanceLabel(done))}</span>`:''}</div><div class="skeleton-note">${esc(s.note)}</div>${daw}${why}</div><div class="skeleton-act">${free||done?'':`<button class="ghost" data-skeleton-add="${i}">＋ Плагин</button>`}</div></div>`}
function skeletonHTML(){const src=state.builderSource,d=src?skeletonForSource(src):null,opts=DB.sources.map(x=>`<option value="${esc(x.name)}" ${src===x.name?'selected':''}>${esc(srcRu(x.name))}</option>`).join('');if(!src||!d)return `<section class="skeleton-panel"><div class="skeleton-head"><div><div class="dev">ПУСТОЙ ШАБЛОН</div><h3>С чего начать</h3><p>Выберите источник — покажем только этапы и их порядок, без названий плагинов. У каждого этапа видно, обязателен он, нужен при проблеме или просто по желанию.</p></div><div class="field"><label>Источник</label><select id="skeletonSource"><option value="">Выберите источник</option>${opts}</select></div></div></section>`;const cur=skeletonCurrent(src),tabs=d.variants.map(v=>`<button class="chip ${cur&&cur.id===v.id?'on':''}" data-skeleton-variant="${v.id}">${esc(v.name)} · ${v.stages.length}</button>`).join(''),steps=cur.stages.map((s,i)=>skeletonStageRowHTML(s,src,i)).join(''),disputes=d.disputes.length?`<div class="skeleton-disputes"><b>Спорные места:</b><ul>${d.disputes.map(x=>`<li>${esc(x)}</li>`).join('')}</ul></div>`:'',refs=d.refs.map(r=>`<li><a href="${esc(r.url)}" target="_blank" rel="noopener">${esc(r.title)}</a> — ${esc(r.what)}</li>`).join('');return `<section class="skeleton-panel"><div class="skeleton-head"><div><div class="dev">ПУСТОЙ ШАБЛОН</div><h3>${esc(srcRu(src))}: этапы без плагинов</h3><p>Скелет — это план, а не готовая цепочка. Выберите вариант, нажмите «＋ Плагин» у нужного этапа — откроется каталог с уже выбранным этапом. Плагины и настройки не подставляются.</p></div><div class="field"><label>Источник</label><select id="skeletonSource"><option value="">Выберите источник</option>${opts}</select></div></div><div class="skeleton-tabs">${tabs}<button class="ghost" data-skeleton-why aria-expanded="${state.skeletonWhy?'true':'false'}">${state.skeletonWhy?'Скрыть объяснение':'Зачем эти этапы'}</button>${state.builder.length?`<button class="ghost" data-skeleton-clear>Очистить цепочку</button>`:''}</div><div class="skeleton-steps">${steps}</div>${disputes}<div class="skeleton-refs"><b>Сверено с внешними источниками:</b><ul>${refs}</ul></div></section>`}
function builderEntryList(){return state.builder.map((entry,i)=>({entry,i,plugin:DB.plugins.find(p=>p.name===entry.name)})).filter(x=>x.plugin)}
function builderOpenStage(){return typeof state.builderStageOpen==='number'?state.builderStageOpen:-1}
function builderSourceBarHTML(){const src=state.builderSource,d=src?skeletonForSource(src):null,cur=src?skeletonCurrent(src):null,opts=DB.sources.map(x=>`<option value="${esc(x.name)}" ${src===x.name?'selected':''}>${esc(srcRu(x.name))}</option>`).join('');if(!src||!d)return `<div class="bconfig"><div class="field"><label>Инструмент</label><select id="skeletonSource"><option value="">Выберите инструмент</option>${opts}</select></div><div class="bconfig-hint">Выберите инструмент — появится план этапов. Плагины подставляться не будут.</div></div>`;const tabs=d.variants.map(v=>`<button class="chip ${cur&&cur.id===v.id?'on':''}" data-skeleton-variant="${v.id}">${esc(v.name)} · ${v.stages.length}</button>`).join('');return `<div class="bconfig"><div class="field"><label>Инструмент</label><select id="skeletonSource"><option value="">Выберите инструмент</option>${opts}</select></div><div class="field bconfig-variants"><label>Вариант цепочки</label><div class="bvars">${tabs}</div></div>${state.builder.length?`<div class="toolbar bconfig-actions"><button class="ghost" data-skeleton-clear>Очистить цепочку</button></div>`:''}</div>`}
function builderPlanWhyHTML(src){const cur=src?skeletonCurrent(src):null;if(!cur)return'';const rows=cur.stages.map((s,i)=>{const e=stageExplain(s.task),note=stageNote(s.task,src),daw=!stageNeedsPlugin(s.task)?stageDawInfo(s.task):null,why=daw?daw.why:(e?e.what:'')||s.note,listen=daw?daw.check:(e?e.listen:'');return `<div class="plan-why-row"><div class="plan-why-num">${i+1}</div><div><div class="badges"><b>${esc(skeletonStageLabel(s))}</b><span class="badge ${s.need==='required'?'main':s.need==='optional'?'unique':''}">${skeletonNeedLabel(s.need)}</span>${daw?stageDawBadge(s.task):''}</div><p><b>Зачем:</b> ${esc(why)}</p>${listen?`<p class="plan-why-listen"><b>Что слушать:</b> ${esc(listen)}</p>`:''}${note?`<p class="plan-why-note"><b>У этого источника:</b> ${esc(note)}</p>`:''}</div></div>`}).join('');return `<section class="plan-why" id="planWhy" aria-label="Зачем нужны эти этапы"><div class="plan-why-head"><div><div class="dev">ПЛАН ОБРАБОТКИ</div><h3>${esc(cur.name)} · ${plural(cur.stages.length,'этап','этапа','этапов')}</h3><p>Коротко о каждом этапе: зачем он нужен и на что смотреть. Полные настройки открываются кнопкой «Подробнее» в карточке этапа.</p></div><button class="ghost" data-skeleton-why aria-expanded="true">Скрыть объяснение</button></div><div class="plan-why-list">${rows}</div></section>`}
function advancedStepHTML(entry,p){const idx=state.builder.indexOf(entry),lane=entry.lane||'insert',tasks=STAGE_LIST.map(t=>`<option value="${esc(t)}" ${entry.task===t?'selected':''}>${esc(taskRu(t))}</option>`).join(''),lanes=Object.entries(laneMeta).map(([k,v])=>`<option value="${k}" ${lane===k?'selected':''}>${esc(v.title)}</option>`).join(''),srcOpts=DB.sources.map(x=>`<option value="${esc(x.name)}" ${entry.source===x.name?'selected':''}>${esc(srcRu(x.name))}</option>`).join(''),canSide=/Компрессия|Gate|EQ|Де-эссер/.test(entry.task||''),sc=entry.sidechain;return `<details class="badvanced"><summary>Дополнительно: этап, ветка, посыл</summary><div class="advanced-grid"><label>Этап<select data-stage-index="${idx}" aria-label="Этап обработки">${tasks}</select></label><label>Ветка<select data-lane-index="${idx}" aria-label="Ветка">${lanes}</select></label><label>Посыл / bus<input data-bus-index="${idx}" value="${esc(entry.bus||'')}" placeholder="Parallel A / Send A" aria-label="Посыл или bus"></label>${entry.lane==='source'?`<label>Инструмент<select data-source-index="${idx}" aria-label="Источник">${srcOpts}</select></label>`:''}</div><div class="toolbar" style="margin-top:8px"><button class="ghost" data-move="${idx},-1" title="Выше в своей ветке">↑ Выше</button><button class="ghost" data-move="${idx},1" title="Ниже в своей ветке">↓ Ниже</button>${sc?`<span class="badge main">Sidechain: ${esc(sc.source)} → ${esc(sc.target)}</span>`:canSide?`<button class="ghost" data-add-sidechain="${idx}">＋ Sidechain</button>`:''}</div>${sc?`<div class="advanced-grid" style="margin-top:8px"><label>Источник sidechain<select data-sc-source="${idx}">${srcOpts}</select></label><label>Цель<select data-sc-target="${idx}">${srcOpts}</select></label><label>Key input<input data-sc-key="${idx}" value="${esc(sc.keyInput||'')}"></label><label>Диапазон<input data-sc-range="${idx}" value="${esc(sc.frequencyRange||'')}"></label></div>`:''}</details>`}
function builderStageCardHTML(s,i,matches,open){const src=state.builderSource,filled=matches.length>0,free=!stageNeedsPlugin(s.task),why=(open||state.skeletonWhy)?stageExplainHTML(s.task,src,true):'',daw=free?stageDawInfoHTML(s.task,{index:i}):'';return `<article class="bstage ${filled?'filled':''} ${free&&!filled?'daw':''} ${open?'open':''}" id="bstage-${i}"><div class="bstage-head"><div class="bstage-num">${i+1}</div><div class="bstage-main"><div class="bstage-meta"><b>${esc(skeletonStageLabel(s))}</b><span class="badge ${s.need==='required'?'main':s.need==='optional'?'unique':''}">${skeletonNeedLabel(s.need)}</span><span class="badge">${esc(taskRu(s.task))}</span>${free?stageDawBadge(s.task):''}${filled?'<span class="badge fast">✓ добавлен плагин</span>':free?'<span class="badge fast">✓ делается в DAW</span>':''}</div><div class="bstage-note">${esc(s.note)}</div>${free?`<div class="bstage-daw-inline">Плагин не нужен: уровни выставляются в самой DAW — фейдерами канала, Clip Gain / trim и meters.</div>`:''}</div><div class="bstage-actions">${filled||free?'':`<button class="primary bstage-add" data-skeleton-add="${i}">＋ Плагин</button>`}<button class="ghost" data-stage-toggle="${i}" aria-expanded="${open}">${open?'Свернуть':'Подробнее'}</button></div></div>${filled?`<div class="bplugins">${matches.map(({entry,plugin:p})=>{const idx=state.builder.indexOf(entry),lm=laneMeta[entry.lane]||{title:''};return `<div class="bplugin"><div class="bplugin-info"><b data-simple-open="${esc(p.name)}">${esc(instanceLabel(entry))}</b><div class="badges"><span class="badge ${necessityClass(resolvedStepMeta(entry,entry.source||src))}">${esc(resolvedStepMeta(entry,entry.source||src).necessityLabel)}</span>${lm.title?`<span class="badge">${esc(lm.title)}</span>`:''}${entry.bus?`<span class="badge main">${esc(entry.bus)}</span>`:''}${entry.swappedFrom?'<span class="badge fast">ЗАМЕНА</span>':''}</div></div><div class="bplugin-actions"><button class="ghost" data-pick-swap="${idx}" title="Заменить плагин" aria-label="Заменить ${esc(p.name)}">⇄ Заменить плагин</button><button class="ghost bdel" data-simple-remove="${idx}" title="Удалить из цепочки" aria-label="Удалить ${esc(p.name)}">×</button></div>${advancedStepHTML(entry,p)}</div>`}).join('')}</div>`:''}${open?`<div class="bstage-body">${why}${daw}${filled?matches.map(({entry,plugin:p})=>`<div class="bdetail">${builderStepInfoHTML(entry,p)}${plainSettings(entry.settings)?`<div class="notice" style="margin-top:7px">${esc(plainSettings(entry.settings))}</div>`:''}${entry.sidechain?`<div class="notice" style="margin-top:7px"><b>Sidechain:</b> ${esc(entry.sidechain.source)} → ${esc(entry.sidechain.target)}</div>`:''}</div>`).join(''):free?'':`<p class="bstage-empty-hint">Плагин ещё не выбран. Нажмите «＋ Плагин» — откроется каталог с уже выбранным этапом.</p>`}</div>`:''}</article>`}
function builderExtraHTML(items,usedTasks){const extra=items.filter(x=>!usedTasks.includes(x.entry.task));if(!extra.length)return'';return `<section class="bextra"><div class="canvas-head"><div><h3>Дополнительные плагины</h3><p>Не входят в выбранный шаблон, но остаются в цепочке.</p></div><span class="badge">${extra.length}</span></div><div class="bstage-list">${extra.map(({entry,plugin:p})=>{const idx=state.builder.indexOf(entry),lm=laneMeta[entry.lane]||{title:''};return `<article class="bstage filled"><div class="bstage-head"><div class="bstage-num">+</div><div class="bstage-main"><div class="bstage-meta"><b>${esc(instanceLabel(entry))}</b><span class="badge">${esc(entry.task?taskRu(entry.task):famRu(p.family))}</span>${lm.title?`<span class="badge">${esc(lm.title)}</span>`:''}</div><div class="bstage-note">${esc(pluginBlurb(p))}</div></div><div class="bstage-actions"><button class="ghost" data-pick-swap="${idx}">⇄ Заменить плагин</button><button class="ghost bdel" data-simple-remove="${idx}" aria-label="Удалить ${esc(p.name)}">×</button></div>${advancedStepHTML(entry,p)}</div><div class="bplugins" style="padding-left:12px"><details class="bplugin-extra"><summary>Настройки и пояснения</summary>${builderStepInfoHTML(entry,p)}</details></div></article>`}).join('')}</div></section>`}
function builderAsideHTML(items,analysis,preset){const presets=DB.chains.filter(c=>c.quickPreset&&c.source===state.builderSource),cur=state.builderSource?skeletonCurrent(state.builderSource):null,total=cur?cur.stages.length:0,done=cur?cur.stages.filter(s=>!stageNeedsPlugin(s.task)||items.some(x=>x.entry.task===s.task)).length:items.length,daw=cur?cur.stages.filter(s=>!stageNeedsPlugin(s.task)).length:0,pct=total?Math.round(done/total*100):0,ins=items.filter(x=>x.entry.lane==='insert').length,snd=items.filter(x=>x.entry.lane==='send').length,mon=items.filter(x=>x.entry.lane==='monitor').length;const shown=analysis.slice(0,4),rest=analysis.slice(4);return `<aside class="builder-aside"><section class="panel bsummary"><div class="dev">ИТОГ ЦЕПОЧКИ</div><div class="bscore"><b>${done}</b><span>из ${total||items.length||0} этапов</span></div><div class="bprogress"><span style="width:${pct}%"></span></div>${daw?`<div class="bdaw-note">${plural(daw,'этап','этапа','этапов')} делается в DAW без плагина — ${daw===1?'он уже отмечен':'они уже отмечены'} как выполненный.</div>`:''}<div class="bcounts"><div><b>${ins}</b><span>в разрыв (insert)</span></div><div><b>${snd}</b><span>на посыл (send)</span></div><div><b>${mon}</b><span>контроль</span></div><div><b>${state.builder.length}</b><span>всего плагинов</span></div></div><div class="toolbar" style="margin-top:2px"><button class="ghost" id="simpleSortBuilder">↕ Расставить</button>${items.length?`<button class="ghost ${state.orderHelpOpen?'main':''}" id="simpleExplainOrder" aria-expanded="${state.orderHelpOpen?'true':'false'}" aria-controls="orderAssistant">${state.orderHelpOpen?'Скрыть объяснение порядка':'Почему такой порядок'}</button>`:''}</div></section><section class="panel"><h3>Готовая цепочка</h3>${presets.length?`<select id="builderPreset" aria-label="Готовая цепочка"><option value="">Выберите готовый preset</option>${presets.map(c=>`<option value="${esc(c.id)}" ${state.builderPreset===c.id?'selected':''}>${esc(c.goal)}</option>`).join('')}</select><div class="toolbar" style="margin-top:8px"><button class="ghost" id="loadBuilderPreset" ${preset?'':'disabled'}>Загрузить preset</button></div><p class="muted" style="margin:8px 0 0">Или соберите вручную: «＋ Плагин» и «Дополнительно» у каждого звена.</p>`:'<p class="muted" style="margin:8px 0 0">Для этого инструмента нет проверенного preset — собирайте вручную: «＋ Плагин» и «Дополнительно» у звена.</p>'}</section><section class="panel"><h3>Проверка</h3><div class="analysis-list analysis-compact">${shown.map(a=>`<div class="analysis-item ${a.type}">${esc(a.text)}</div>`).join('')}</div>${rest.length?`<details class="baside-more"><summary>Ещё ${rest.length}</summary><div class="analysis-list analysis-compact" style="margin-top:8px">${rest.map(a=>`<div class="analysis-item ${a.type}">${esc(a.text)}</div>`).join('')}</div></details>`:''}</section>${items.length?`<details class="panel" id="orderAssistant" ${state.orderHelpOpen?'open':''}><summary><b>Почему такой порядок</b></summary><div class="order-assistant" style="margin-top:10px">${orderAssistantHTML(true)}</div></details>`:''}${preset?`<details class="panel"><summary><b>${esc(preset.goal)}</b></summary><div style="margin-top:10px">${preflightHTML(preset)}</div></details>`:''}</aside>`}
function simpleBuilderView(){const items=builderEntryList(),analysis=builderAnalysis(),preset=DB.chains.find(c=>c.id===state.builderPreset),cur=state.builderSource?skeletonCurrent(state.builderSource):null,total=cur?cur.stages.length:0,done=cur?cur.stages.filter(s=>!stageNeedsPlugin(s.task)||items.some(x=>x.entry.task===s.task)).length:items.length,open=builderOpenStage(),used=cur?cur.stages.map(s=>s.task):[];const map=cur?`<div class="builder-map" role="navigation" aria-label="Карта этапов">${cur.stages.map((s,i)=>{const on=!stageNeedsPlugin(s.task)||items.some(x=>x.entry.task===s.task);return `<button class="bmap ${on?'done':''}" data-stage-jump="${i}" title="${esc(skeletonStageLabel(s))}${stageNeedsPlugin(s.task)?'':' — плагин не нужен, делается в DAW'}"><span>${i+1}</span>${esc(skeletonStageLabel(s))}</button>`}).join('')}</div>`:'';const cards=cur?`<section class="bcards"><div class="canvas-head"><div><h3>Этапы обработки</h3><p>Сверху вниз — порядок обработки. Открыт только тот этап, который вы выбрали.</p></div><div class="canvas-head-actions"><button class="ghost ${state.skeletonWhy?'main':''}" data-skeleton-why aria-expanded="${state.skeletonWhy?'true':'false'}">${state.skeletonWhy?'Скрыть объяснение':'Зачем эти этапы'}</button><span class="badge">${done} из ${total}</span></div></div>${state.skeletonWhy?builderPlanWhyHTML(state.builderSource):''}<div class="bstage-list">${cur.stages.map((s,i)=>builderStageCardHTML(s,i,items.filter(x=>x.entry.task===s.task),i===open)).join('')}</div></section>`:'';const empty=!cur&&!items.length?`<div class="empty bstart"><p>Цепочка пока пуста. Подберите готовую или начните с пустого шаблона — этапы появятся после выбора инструмента.</p><div class="toolbar" style="justify-content:center"><button class="primary" id="emptyWizard">◎ Подобрать готовую</button><button class="primary" id="emptyScratch">＋ Начать с нуля</button></div></div>`:'';return `<div class="builder-head"><div class="builder-head-main"><div class="dev">КОНСТРУКТОР ЦЕПОЧКИ</div><h2>Моя цепочка</h2><p>${state.builderSource?`${esc(srcRu(state.builderSource))}${cur?` · ${esc(cur.name)}`:''} · ${done} из ${total||'—'} этапов · ${plural(items.length,'плагин','плагина','плагинов')}`:'Выберите инструмент, затем заполняйте этапы по порядку.'}</p></div><div class="toolbar builder-head-actions"><button class="primary" id="saveBuilder">Сохранить</button><button class="primary" id="simpleAddToggle">＋ Плагин</button><button class="ghost" id="autoBuilder" title="Подставить проверенную минимальную цепочку для выбранного инструмента">Собрать базовую</button><details class="more-actions"><summary class="ghost" aria-label="Другие действия">⋯ Ещё</summary><div class="more-panel"><button class="ghost" id="simpleToWizard">◎ Подобрать заново</button><button class="ghost" data-go="ai">✦ Спросить ИИ</button><button class="ghost" id="copyBuilder">⧉ Скопировать</button><button class="ghost" id="exportData">↓ Резервная копия</button><button class="ghost" id="importData">↑ Восстановить</button><button class="ghost" id="clearBuilder">⌫ Очистить</button></div></details><input type="file" id="importFile" accept="application/json,.json" hidden></div>${map}</div><div class="builder-shell"><div class="builder-main">${builderSourceBarHTML()}${cards}${builderExtraHTML(items,used)}${empty}</div>${builderAsideHTML(items,analysis,preset)}</div>${pickerHTMLWhenOpen()}`}

function savedView(){return `<div class="section-head"><div><h2>Мои цепочки</h2><p>Сохранённые локально варианты.</p></div></div>${state.savedChains.length?`<div class="grid">${state.savedChains.map(c=>`<article class="card saved-card"><div><div class="dev">${esc(c.source?srcRu(c.source):'Без источника')}</div><h3>${esc(c.name)}</h3><p class="desc" style="display:block">${plural(c.builder.length,'звено','звена','звеньев')} · ${new Date(c.created).toLocaleDateString('ru')}</p></div><div class="toolbar"><button class="primary" data-load-saved="${esc(c.id)}">Загрузить</button><button class="ghost" data-rename-saved="${esc(c.id)}">Переименовать</button><button class="ghost" data-duplicate-saved="${esc(c.id)}">Дубликат</button><button class="ghost" data-export-saved="${esc(c.id)}">Экспорт</button><button class="ghost" data-delete-saved="${esc(c.id)}">Удалить</button></div></article>`).join('')}</div>`:'<div class="empty">Сохранённых цепочек пока нет.</div>'}`}
function builderView(){return simpleBuilderView()}
function expertBuilderView(){if(!state.builderSource&&state.source)state.builderSource=state.source;const presets=DB.chains.filter(c=>c.quickPreset&&c.source===state.builderSource);if(state.builderPreset&&!presets.some(c=>c.id===state.builderPreset))state.builderPreset='';const selectedPreset=presets.find(c=>c.id===state.builderPreset),guidePreset=presets.find(c=>c.goal.toLocaleLowerCase('ru').includes('минималь'));const items=state.builder.map(x=>({entry:x,plugin:DB.plugins.find(p=>p.name===x.name)})).filter(x=>x.plugin);const analysis=builderAnalysis();return `<div class="section-head"><div><h2>Конструктор цепочек</h2><p>Три простых шага: источник → этап → плагин.</p></div><div class="toolbar"><button class="primary" id="saveBuilder">Сохранить</button><button class="primary" id="sortBuilder">↕ Расставить автоматически</button>${items.length?`<button class="ghost ${state.orderHelpOpen?'main':''}" id="explainOrder" aria-expanded="${state.orderHelpOpen?'true':'false'}">${state.orderHelpOpen?'Скрыть объяснение порядка':'Почему такой порядок'}</button>`:''}<button class="ghost" data-go="ai">✦ Спросить ИИ</button><button class="ghost" id="autoBuilder">Собрать базовую</button><button class="ghost" id="copyBuilder">Копировать</button><button class="ghost" id="exportData">Экспорт</button><button class="ghost" id="importData">Импорт</button><input type="file" id="importFile" accept="application/json" hidden><button class="ghost" id="clearBuilder">Очистить</button></div></div>${skeletonHTML()}${pickerHTMLWhenOpen()}<div class="builder-layout"><div><section class="builder-form"><h3>Добавить плагин</h3><div class="muted">Каталог целиком: поиск и фильтры, все ${DB.plugins.length} плагинов. Этап и источник можно не выбирать — программа подскажет этап по карточке.</div><div class="form-grid" style="margin-top:10px">${pickerSourceControl()}</div><div class="toolbar" style="margin-top:10px"><button class="primary" id="pickerAdd">＋ Открыть список плагинов</button></div><div class="plugin-preview" style="margin-top:14px"><div class="dev">БЫСТРЫЙ ПРЕСЕТ — НЕОБЯЗАТЕЛЬНО</div><div class="form-grid" style="margin-top:8px"><div class="field full"><label>Готовый вариант цепочки</label><select id="builderPreset" ${!state.builderSource?'disabled':''}><option value="">Выберите preset</option>${presets.map(c=>`<option value="${esc(c.id)}" ${state.builderPreset===c.id?'selected':''}>${esc(c.goal)} — ${plural(c.steps.length,'ступень','ступени','ступеней')}</option>`).join('')}</select></div></div>${selectedPreset?`<div class="chain-flow">${esc(selectedPreset.chain)}</div><p class="builder-desc">${esc(selectedPreset.setup)}</p>${chainStepsHTML(selectedPreset)}${chainAuditHTML(selectedPreset)}<button class="primary" id="loadBuilderPreset">Загрузить этот preset</button>`:'<div class="builder-desc">Выберите готовый вариант или соберите цепочку сами: «Открыть список плагинов» выше.</div>'}</div></section><div class="section-head"><div><h3>Ваша цепочка</h3><p>${items.length} плагинов. Порядок меняется стрелками.</p></div></div>${items.length?['source','insert','send','monitor'].map(l=>builderLaneHTML(items,l)).join(''):'<div class="empty">Цепочка пока пуста. Откройте список плагинов и добавьте первый.</div>'}</div></div><aside class="panel order-assistant"><h3>Помощник порядка</h3>${orderAssistantHTML()}${selectedPreset?preflightHTML(selectedPreset):''}<div class="section-head" style="margin:18px 0 8px"><div><h3>Проверка цепочки</h3></div></div><div class="analysis-list">${analysis.map(a=>`<div class="analysis-item ${a.type}">${esc(a.text)}</div>`).join('')}</div>${state.builderSource?`<div class="section-head" style="margin:20px 0 8px"><div><h3>Простой порядок</h3><p>Ориентир для ${esc(state.builderSource)}</p></div></div><div class="chain-flow">${guidePreset?guidePreset.steps.map(x=>`${laneMeta[x.lane].title}: ${x.task} [${x.necessityLabel}]`).join(' → '):'Выберите curated starting point'}</div>`:''}</aside></div><div class="section-head"><div><h3>Маршрутизация</h3><p>Delay/reverb и parallel processing часто лучше вынести на отдельные sends.</p></div></div><div class="grid">${DB.routing.map(r=>`<article class="card"><h3>${esc(r.scenario)}</h3><p class="desc" style="display:block"><b>${esc(r.source)}</b><br>${esc(r.route)}</p><div class="muted">${esc(r.practice)}</div></article>`).join('')}</div>`}
function aiEnvironment(){if(location.protocol==='file:')return{ok:false,code:'file',message:'Локальный ИИ доступен в Windows-приложении. Обычный HTML-справочник продолжает полностью работать без него.'};if(!['http:','https:'].includes(location.protocol))return{ok:false,code:'protocol',message:'Для локального ИИ нужен защищённый локальный адрес Windows-приложения.'};if(!navigator.gpu)return{ok:false,code:'webgpu',message:'WebGPU не найден. Обновите Microsoft Edge WebView2 и драйвер видеокарты. Справочник и Помощник порядка работают без ИИ.'};if(typeof Worker==='undefined')return{ok:false,code:'worker',message:'В этой среде недоступен изолированный AI Worker. Используйте Windows-версию Plugin Navigator.'};return{ok:true,code:'ok',message:'Среда готова к локальному запуску.'}}
function aiStatusMeta(forced=''){const status=forced||state.aiStatus,map={idle:['Проверка',''],checking:['Проверяем компоненты','loading'],available:['Модель ещё не установлена',''],cached:['Модель установлена на диске','ready'],loading:['Загрузка и запуск модели','loading'],ready:['Локальный ИИ готов','ready'],generating:['ИИ формирует ответ','loading'],unavailable:['Локальный ИИ недоступен','error'],error:['Ошибка локального ИИ','error']};return map[status]||map.idle}
function aiClip(value,max=240){const text=String(value||'').replace(/\s+/g,' ').trim();return text.length>max?text.slice(0,max-1)+'…':text}
function aiVisibleText(value){let text=String(value||'');text=text.replace(/<think>[\s\S]*?<\/think>/gi,'').replace(/<think>[\s\S]*$/gi,'').replace(/<\/think>/gi,'');return text.trimStart()}
function aiMentionedPlugins(text){const t=String(text||''),hits=[];for(const p of DB.plugins){if(p.name.length<4)continue;if(t.includes(p.name)&&!hits.includes(p.name))hits.push(p.name)}return hits.slice(0,50)}
function aiCatalogHTML(m){if(m.role!=='assistant'||!m.content)return '';const men=aiMentionedPlugins(m.content);if(!men.length)return '';return `<div class="toolbar" style="margin-top:8px"><button class="ghost" data-ai-catalog="${esc(men.join('||'))}">▣ Показать в каталоге · ${men.length}</button></div>`}
function aiMessagesHTML(){if(!state.aiMessages.length)return `<div class="ai-empty"><div><h3>Задайте вопрос о плагинах или текущей цепочке</h3><p>Помощник объясняет цепочку, разбирает настройки и может предложить готовую цепочку — любое изменение применяется только после вашего подтверждения.</p></div></div>`;const list=state.aiMessages.filter(m=>!m.hide);return list.map((m,ii)=>`<div class="ai-message ${m.role}"><span class="ai-role">${m.role==='user'?'ВЫ':(state.aiBackend==='gemini'?'ИИ GOOGLE GEMINI · РЕКОМЕНДАЦИЯ, НЕ ОФИЦИАЛЬНЫЙ ФАКТ':state.aiBackend==='groq'?'ИИ GROQ CLOUD · РЕКОМЕНДАЦИЯ, НЕ ОФИЦИАЛЬНЫЙ ФАКТ':'ЛОКАЛЬНЫЙ ИИ · РЕКОМЕНДАЦИЯ, НЕ ОФИЦИАЛЬНЫЙ ФАКТ')}</span><div class="ai-message-text">${m.content?esc(m.content):'<span class="ai-thinking">Формирую ответ…</span>'}</div>${aiActionHTML(m)}${aiCatalogHTML(m)}${aiToolCallsHTML(m)}${(m.role==='assistant'&&m.content&&ii===list.length-1&&!state.aiGenerating)?`<div class="toolbar" style="margin-top:6px"><button class="ghost" data-ai-regen="1">↻ Перегенерировать</button><button class="ghost" data-ai-cont="1">▸ Продолжить</button></div>`:''}</div>`).join('')}
function aiRenderMessages(){for(const box of[$('#aiMessages'),$('#aiPanelMessages')]){if(!box)continue;box.innerHTML=aiMessagesHTML();box.scrollTop=box.scrollHeight}}
function aiDelegate(e){const b=e.target.closest('[data-ai-act],[data-ai-actno],[data-ai-catalog],[data-ai-regen],[data-ai-cont],[data-ai-quick]');if(!b||b.disabled)return;const msgBox=b.closest('.ai-messages');if(!msgBox)return;const findMsg=()=>{const wrap=b.closest('.ai-message');if(!wrap)return null;const idx=[...msgBox.querySelectorAll('.ai-message')].indexOf(wrap);const list=state.aiMessages.filter(m=>!m.hide);return list[idx]||null};if(b.dataset.aiAct!==undefined){const m=findMsg();if(m)aiExecAction(m,Number(b.dataset.aiAct));return}if(b.dataset.aiActno!==undefined){const m=findMsg();if(m){const i=Number(b.dataset.aiActno);const states=Array.isArray(m.actionStates)?m.actionStates:[];if(states[i]){states[i]='dismissed';aiPersistChat();aiRenderMessages()}}return}if(b.dataset.aiCatalog!==undefined){const names=String(b.dataset.aiCatalog||'').split('||').filter(n=>plugin_names_ui.has(n));if(!names.length)return;state.aiCatalogFilter=names;state.view='plugins';state.query='';state.category='';state.family='';state.developer=[];state.source='';state.priority='';state.levelFilter=[];state.statusFilter=[];state.charFilter=[];state.action='';state.ownedOnly=false;render();toast('Каталог: плагины из ответа ИИ — '+names.length);return}if(b.dataset.aiRegen!==undefined){void aiRegenerate();return}if(b.dataset.aiCont!==undefined){void aiContinue();return}if(b.dataset.aiQuick!==undefined){const ta=b.closest('#aiFloat')?$('#aiPanelQuestion'):$('#aiQuestion');if(ta){ta.value=b.dataset.aiQuick;ta.focus()}}}

function aiFriendlyError(error){const raw=String(error?.message||error||''),low=raw.toLowerCase();if(low.includes('memory')||low.includes('oom')||low.includes('device lost'))return'Не хватило GPU/shared memory. Закройте тяжёлые программы, перезапустите Plugin Navigator и попробуйте снова.';if(low.includes('fetch')||low.includes('network')||low.includes('failed to load'))return'Не удалось получить файлы модели. Для первой установки подключите интернет; после загрузки модель работает офлайн.';if(low.includes('quota')||low.includes('storage'))return'Не хватает места в локальном хранилище. Освободите минимум 1,5 ГБ и повторите.';if(low.includes('webgpu')||low.includes('adapter')||low.includes('gpu'))return'WebGPU не запустился. Обновите WebView2 и драйвер видеокарты.';return'Локальный ИИ не запустился. Обычные функции программы не затронуты. Попробуйте перезапустить приложение.'}
function aiUpdateDOM(){if(state.aiBackend!=='webllm')return;const env=aiEnvironment(),effective=env.ok?state.aiStatus:'unavailable',meta=aiStatusMeta(effective),status=$('#aiStatusText'),dot=$('#aiStatusDot'),bar=$('#aiProgressBar'),progress=$('#aiProgressText'),tech=$('#aiTechnicalText'),load=$('#aiLoadModel'),remove=$('#aiRemoveModel');if(status)status.textContent=meta[0];if(dot)dot.className='ai-status-dot '+meta[1];if(bar)bar.style.width=Math.round(Math.max(0,Math.min(1,state.aiProgress||0))*100)+'%';if(progress)progress.textContent=!env.ok?env.message:(state.aiError||state.aiProgressText||meta[0]);if(tech)tech.textContent=state.aiTechnicalText||'';if(load){load.disabled=!env.ok||['checking','loading','ready','generating'].includes(state.aiStatus);load.textContent=state.aiStatus==='cached'?'Запустить локальный ИИ':state.aiStatus==='ready'||state.aiStatus==='generating'?'ИИ запущен':state.aiCached===false?'Скачать и запустить · ≈1,1 ГБ':'Проверить и запустить'}if(remove){remove.hidden=!state.aiCached;remove.disabled=['loading','generating'].includes(state.aiStatus)}}
async function aiEnsureModule(){if(aiModule)return aiModule;aiModule=await import('./ai/webllm.js?v='+AI_RUNTIME_VERSION);return aiModule}
async function aiCheckStatus(force=false){const env=aiEnvironment();if(!env.ok){state.aiStatus='unavailable';state.aiError=env.message;aiUpdateDOM();return false}if(aiStatusChecked&&!force){aiUpdateDOM();return state.aiCached}state.aiStatus='checking';state.aiError='';state.aiProgressText='Проверяем локальное хранилище модели…';aiUpdateDOM();try{const lib=await aiEnsureModule();state.aiCached=await lib.hasModelInCache(AI_MODEL_ID);state.aiStatus=state.aiCached?'cached':'available';state.aiProgress=state.aiCached?1:0;state.aiProgressText=state.aiCached?'Модель уже сохранена на этом компьютере. Нажмите «Запустить».':'Первая загрузка требует интернет. Затем модель останется в локальном кэше и сможет работать офлайн.';aiStatusChecked=true;aiUpdateDOM();return state.aiCached}catch(error){state.aiStatus='error';state.aiError=aiFriendlyError(error);state.aiTechnicalText=String(error?.message||error||'');aiUpdateDOM();return false}}
async function aiLoadModel(){if(aiEngine){state.aiStatus='ready';aiUpdateDOM();return true}const env=aiEnvironment();if(!env.ok){state.aiStatus='unavailable';state.aiError=env.message;aiUpdateDOM();return false}if(aiLoadPromise)return aiLoadPromise;aiLoadPromise=(async()=>{state.aiStatus='loading';state.aiError='';state.aiProgress=0;state.aiProgressText=state.aiCached?'Запускаем модель из локального хранилища…':'Загружаем модель. Не закрывайте приложение…';state.aiTechnicalText='';renderContent();try{const lib=await aiEnsureModule();aiWorker=new Worker('./ai/worker.js?v='+AI_RUNTIME_VERSION,{type:'module',name:'Plugin Navigator Local AI'});aiEngine=await lib.CreateWebWorkerMLCEngine(aiWorker,AI_MODEL_ID,{logLevel:'WARN',initProgressCallback:report=>{state.aiProgress=Number.isFinite(report.progress)?report.progress:state.aiProgress;const pct=Math.round(state.aiProgress*100);state.aiProgressText=state.aiProgress<.9?`Подготовка файлов модели: ${pct}%`:'Запуск Qwen3.5 2B на WebGPU…';state.aiTechnicalText=report.text||'';aiUpdateDOM()}},{context_window_size:4096,max_history_size:1});state.aiCached=true;aiStatusChecked=true;state.aiStatus='ready';state.aiProgress=1;state.aiProgressText='Модель работает локально. Интернет для ответов не используется.';state.aiTechnicalText='';renderContent();return true}catch(error){try{aiWorker?.terminate()}catch(e){}aiWorker=null;aiEngine=null;state.aiStatus='error';state.aiError=aiFriendlyError(error);state.aiTechnicalText=String(error?.message||error||'');renderContent();return false}finally{aiLoadPromise=null}})();return aiLoadPromise}
async function aiRemoveModel(){if(!state.aiCached||!confirm('Удалить локальную модель Qwen3.5 2B? Для повторной установки снова потребуется интернет и загрузка около 1,1 ГБ.'))return;state.aiStatus='loading';state.aiProgressText='Удаляем локальные файлы модели…';aiUpdateDOM();try{if(aiEngine)await aiEngine.unload();aiEngine=null;aiWorker?.terminate();aiWorker=null;const lib=await aiEnsureModule();await lib.deleteModelAllInfoInCache(AI_MODEL_ID);state.aiCached=false;aiStatusChecked=true;state.aiStatus='available';state.aiProgress=0;state.aiMessages=[];state.aiProgressText='Модель удалена. Справочник продолжает работать полностью.';toast('Локальная модель удалена')}catch(error){state.aiStatus='error';state.aiError=aiFriendlyError(error);state.aiTechnicalText=String(error?.message||error||'')}renderContent()}
const AI_STOP_WORDS=new Set(['как','что','это','для','или','при','моя','мою','мне','про','его','её','где','когда','какой','какая','какие','the','and','with','plugin','плагин','цепочка','цепочку','текущая','текущую','объясни','проверь','дай']);
function aiOllamaPersist(){safeStore.set('pn-ai-backend',state.aiBackend);safeStore.set('pn-ai-ollama-model',state.aiOllamaModel||'')}
function aiSettingsPersist(){safeStore.set('pn-ai-free',state.aiFreeMode===true);safeStore.set('pn-ai-length',state.aiLength);safeStore.set('pn-ai-ctx',state.aiCtx);safeStore.set('pn-ai-profile',state.aiProfile);safeStore.set('pn-ai-memory',state.aiMemory);safeStore.set('pn-ai-prompt',state.aiPromptOverride||'')}
function aiOllamaPickModel(list){const pref=['qwen3.5:2b-q4_K_M','qwen3.5:2b','qwen3.5:4b','qwen3:4b','qwen3.5:1.7b','qwen3:1.7b','qwen2.5:7b-instruct','qwen2.5:3b'];for(const p of pref)if(list.includes(p))return p;const q=list.find(m=>m.toLowerCase().includes('qwen'));return q||list[0]||''}
function aiOllamaError(error){const raw=String(error?.message||error||''),low=raw.toLowerCase();if(low.includes('failed to fetch')||low.includes('networkerror')||low.includes('load failed'))return 'Проверьте, что Ollama запущен и доступен по адресу '+state.aiOllamaUrl+'. Если запрос блокируется, запустите Ollama с переменной окружения OLLAMA_ORIGINS, разрешающей это приложение.';if(low.includes('404')||low.includes('not found'))return 'Модель не найдена. Выполните в терминале: ollama pull '+state.aiOllamaModel;return raw}
function aiGroqPersist(){safeStore.set('pn-ai-backend',state.aiBackend);safeStore.set('pn-ai-groq-key',state.aiGroqKey||'');safeStore.set('pn-ai-groq-model',state.aiGroqModel||'')}
function aiGeminiPersist(){safeStore.set('pn-ai-backend',state.aiBackend);safeStore.set('pn-ai-gemini-key',state.aiGeminiKey||'');safeStore.set('pn-ai-gemini-model',state.aiGeminiModel||'')}
function aiGeminiKeyValue(){return String(state.aiGeminiKey||'').replace(/[\s\u200b-\u200f\u2060\ufeff]/g,'')}
function aiGroqError(error){const raw=String(error?.message||error||''),low=raw.toLowerCase();if(low.includes('401')||low.includes('invalid api key')||low.includes('incorrect api key'))return 'Ключ Groq неверен или отозван. Создайте новый на console.groq.com/keys и вставьте в настройках движка.';if(low.includes('429'))return 'Лимит бесплатного тарифа Groq на эту минуту (запросы или токены) исчерпан. Подождите до минуты и повторите вопрос — дневной лимит при этом не тратится.';if(low.includes('failed to fetch')||low.includes('networkerror')||low.includes('load failed')||low.includes('cors'))return 'Нет соединения с api.groq.com — проверьте интернет. Если браузер блокирует запрос, используйте Windows-версию приложения.';if(low.includes('404')||low.includes('not found')||low.includes('decommissioned'))return 'Эта модель недоступна на Groq. Выберите другую в настройках движка (например, openai/gpt-oss-120b).';return raw}
let aiGroqAbort=null;
async function aiGroqPing(){state.aiGroqTried=true;if(!state.aiGroqKey){state.aiGroqOnline=false;state.aiGroqModels=[];renderContent();return false}try{const res=await fetch('https://api.groq.com/openai/v1/models',{headers:{Authorization:'Bearer '+state.aiGroqKey},signal:AbortSignal.timeout(8000)});if(res.status===401){state.aiGroqOnline=false;state.aiGroqModels=[];state.aiTechnicalText='';renderContent();return false}if(!res.ok)throw new Error('HTTP '+res.status);const data=await res.json(),bad=/whisper|guard|embed|tts|playai|distil|orpheus|allam/i;state.aiGroqModels=(data.data||[]).map(m=>String(m.id||'')).filter(id=>id&&!bad.test(id));state.aiGroqOnline=state.aiGroqModels.length>0;if(state.aiGroqOnline&&!state.aiGroqModels.includes(state.aiGroqModel)){const pref=['openai/gpt-oss-120b','openai/gpt-oss-20b','qwen/qwen3.8-27b','llama-3.1-8b-instant'];state.aiGroqModel=pref.find(x=>state.aiGroqModels.includes(x))||state.aiGroqModels[0]}aiGroqPersist()}catch(error){state.aiGroqOnline=false;state.aiGroqModels=[];state.aiTechnicalText=String(error?.message||error||'')}renderContent();return state.aiGroqOnline}
async function aiGroqChat(question,answer){const context=aiBuildContext(question),recent=state.aiMessages.slice(0,-2).slice(-2).map(m=>`${m.role==='user'?'Пользователь':'Помощник'}: ${aiClip(m.content,m.role==='assistant'?1800:500)}`).join('\n'),controller=new AbortController();aiGroqAbort=controller;const userText=`${recent?`ПОСЛЕДНИЙ ОБМЕН ДЛЯ СВЯЗНОСТИ:\n${recent}\n\n`:''}ВОПРОС ПОЛЬЗОВАТЕЛЯ:\n${question}\n\nЛОКАЛЬНЫЙ КОНТЕКСТ:\n${context}`;const convo=[{role:'system',content:aiSystemPrompt()},{role:'user',content:userText}];let rounds=0,allRaw='';for(;;){const res=await fetch('https://api.groq.com/openai/v1/chat/completions',{method:'POST',signal:controller.signal,headers:{'Content-Type':'application/json',Authorization:'Bearer '+state.aiGroqKey},body:JSON.stringify({model:state.aiGroqModel,stream:true,temperature:.25,top_p:.85,max_tokens:aiNP(800),...(state.aiGroqModel.startsWith('openai/gpt-oss')?{reasoning_effort:'low'}:{}),messages:convo})});if(!res.ok){let msg='';try{const err=await res.json();msg=String(err?.error?.message||'')}catch(e){}throw new Error('Groq HTTP '+res.status+(msg?': '+msg:''))}const reader=res.body.getReader(),dec=new TextDecoder();let buf='',raw='',reasoning=false;for(;;){const chunk=await reader.read();if(chunk.done)break;buf+=dec.decode(chunk.value,{stream:true});const lines=buf.split('\n');buf=lines.pop()||'';for(const line of lines){const tl=line.trim();if(!tl.startsWith('data:'))continue;const payload=tl.slice(5).trim();if(!payload||payload==='[DONE]')continue;let evt;try{evt=JSON.parse(payload)}catch(e){continue}if(evt.error)throw new Error(String(evt.error?.message||evt.error));const delta=evt.choices?.[0]?.delta||{};if(delta.reasoning)reasoning=true;if(delta.content)raw+=delta.content;const visible=aiVisibleText(aiStripToolRequests(allRaw+raw));if(visible)answer.content=visible;else if(reasoning)answer.content='⏳ Модель размышляет — видимый ответ появится после рассуждения…';aiRenderMessages()}}allRaw+=raw;const req=(rounds<3&&!state.aiStopRequested)?aiParseToolRequest(raw):null;if(!req)break;const tool=String(req.tool||''),note=aiToolNote(req),result=aiRunTool(req);rounds++;answer.toolCalls=[...(answer.toolCalls||[]),{tool,note}];answer.content=aiVisibleText(aiStripToolRequests(allRaw))||'🔎 Запрашиваю данные у каталога…';aiRenderMessages();convo.push({role:'assistant',content:raw},{role:'user',content:`ДАННЫЕ ИНСТРУМЕНТА ${tool}:\n${aiClip(result,3500)}\n\nПРОДОЛЖАЙ ОТВЕТ ПОЛЬЗОВАТЕЛЮ с места остановки, не повторяя уже написанное. ${rounds<3?'Если и этих данных не хватает — сделай ещё один ЗАПРОС ДАННЫХ.':'Лимит запросов данных исчерпан — отвечай имеющемуся.'}`})}const visible=aiVisibleText(aiStripToolRequests(allRaw));if(visible)answer.content=visible;else if(state.aiStopRequested)answer.content='Ответ остановлен пользователем.';else if(answer.toolCalls&&answer.toolCalls.length)answer.content='Модель потратила лимит токенов на запросы данных. Спросите короче.';else answer.content='Модель не сформировала видимый ответ. Попробуйте задать вопрос короче.'}

let aiGeminiAbort=null;
const AI_GEMINI_ORDER=['gemini-3.5-flash-lite','gemini-3.1-flash-lite','gemini-3.8-flash','gemini-3.6-flash','gemini-3-flash-preview'];
function aiGeminiLimit(id){if(/flash-lite/.test(id))return '≈500/день';if(/gemini-(3\.8|3\.6)-flash|gemini-3-flash-preview/.test(id))return '≈20/день';if(/pro|argon|carbon/.test(id))return 'платно';return ''}
function aiGeminiLabel(id){const l=aiGeminiLimit(id);return l?id+' · '+l:id}
function aiGeminiSelectList(){const list=state.aiGeminiModels.slice();if(state.aiGeminiShowAll)list.push(...state.aiGeminiAll);if(state.aiGeminiModel&&!list.includes(state.aiGeminiModel))list.push(state.aiGeminiModel);return list}
function aiGeminiOptionsHTML(){const list=aiGeminiSelectList();if(!list.length)return '<option value="">Сначала проверьте ключ</option>';return list.map(m=>`<option value="${esc(m)}" ${m===state.aiGeminiModel?'selected':''}>${esc(aiGeminiLabel(m))}</option>`).join('')}
function aiGeminiError(error){const raw=String(error?.message||error||''),low=raw.toLowerCase();
 if(low.includes('freetier')||low.includes('free_tier')||low.includes('free tier'))return 'Ключ на бесплатном тарифе и его дневной лимит исчерпан. Flash-Lite даёт около 500 запросов в день, Flash — около 20. Подписка Gemini Pro квоту API не поднимает: помогает только привязка Cloud Billing к проекту ключа.';
 if(low.includes('402')||low.includes('billing')&&low.includes('balance'))return 'На биллинге Google закончились средства (402). Пополните баланс или вернитесь на бесплатный ключ.';
 if(low.includes('api key not valid')||low.includes('api_key_invalid')||low.includes('unauthenticated')||low.includes('401'))return 'Google не принял ключ. Скопируйте ключ целиком на aistudio.google.com/apikey и вставьте снова — без пробелов и скрытых символов. Новый формат ключа начинается с AQ.';
 if(low.includes('403')||low.includes('permission_denied'))return 'Ключ принят, но доступ закрыт: проверьте, что в проекте включён Generative Language API и ключ не ограничен другим сервисом.';
 if(low.includes('429')||low.includes('resource_exhausted')||low.includes('quota'))return 'Лимит бесплатного тарифа Gemini исчерпан: Flash-Lite даёт около 500 запросов в день, Flash — около 20. Подождите сутки, выберите Flash-Lite или другой движок.';
 if(low.includes('404')||low.includes('not found'))return 'Эта модель недоступна для вашего ключа. Выберите другую в настройках движка (например, gemini-3.5-flash-lite).';
 if(low.includes('failed to fetch')||low.includes('networkerror')||low.includes('load failed')||low.includes('cors'))return 'Нет соединения с generativelanguage.googleapis.com — проверьте интернет. Если браузер блокирует запрос, используйте Windows-версию приложения.';
 return raw}
async function aiGeminiPing(){state.aiGeminiTried=true;const key=aiGeminiKeyValue();if(!key){state.aiGeminiOnline=false;state.aiGeminiModels=[];renderContent();return false}
 try{const res=await fetch('https://generativelanguage.googleapis.com/v1beta/models?pageSize=200',{headers:{'x-goog-api-key':key},signal:AbortSignal.timeout(10000)});
  if([400,401,403].includes(res.status)){state.aiGeminiOnline=false;state.aiGeminiModels=[];state.aiTechnicalText='';renderContent();return false}
  if(!res.ok)throw new Error('HTTP '+res.status);
  const data=await res.json(),bad=/nano-banana|omni|image|tts|embedding|aqa|live|native-audio|robotics|transcribe|computer-use|veo|lyria|gemma/i;
  const all=(data.models||[]).filter(m=>(m.supportedGenerationMethods||[]).includes('generateContent')).map(m=>String(m.name||'').replace(/^models\//,'')).filter(id=>/^gemini-/i.test(id)&&!bad.test(id)&&!/-latest$/.test(id)&&!/^gemini-(3\.7|3\.5)-flash$/.test(id));
  const rank=id=>{const i=AI_GEMINI_ORDER.indexOf(id);return i<0?99:i};
  const free=all.filter(id=>AI_GEMINI_ORDER.includes(id)).sort((a,b)=>rank(a)-rank(b));
  const other=all.filter(id=>!AI_GEMINI_ORDER.includes(id)).sort();
  state.aiGeminiModels=free;state.aiGeminiAll=other;state.aiGeminiOnline=all.length>0;
  if(state.aiGeminiOnline&&!all.includes(state.aiGeminiModel))state.aiGeminiModel=free[0]||other[0]||state.aiGeminiModel
  aiGeminiPersist()}catch(error){state.aiGeminiOnline=false;state.aiGeminiModels=[];state.aiTechnicalText=String(error?.message||error||'')}
 renderContent();return state.aiGeminiOnline}
async function aiGeminiChat(question,answer){const key=aiGeminiKeyValue(),context=aiBuildContext(question),recent=state.aiMessages.slice(0,-2).slice(-2).map(m=>`${m.role==='user'?'Пользователь':'Помощник'}: ${aiClip(m.content,m.role==='assistant'?1800:500)}`).join('\n'),controller=new AbortController();aiGeminiAbort=controller;
 const userText=`${recent?`ПОСЛЕДНИЙ ОБМЕН ДЛЯ СВЯЗНОСТИ:\n${recent}\n\n`:''}ВОПРОС ПОЛЬЗОВАТЕЛЯ:\n${question}\n\nЛОКАЛЬНЫЙ КОНТЕКСТ:\n${context}`;
 const contents=[{role:'user',parts:[{text:userText}]}];let rounds=0,allRaw='';
 for(;;){const res=await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${encodeURIComponent(state.aiGeminiModel)}:generateContent`,{method:'POST',signal:controller.signal,headers:{'Content-Type':'application/json','x-goog-api-key':key},body:JSON.stringify({systemInstruction:{parts:[{text:aiSystemPrompt()}]},contents,generationConfig:{temperature:.25,topP:.85,maxOutputTokens:aiNP(800)}})});
  if(!res.ok){let msg='',quota='';try{const e=await res.json();msg=String(e?.error?.message||'');quota=(e?.error?.details||[]).map(d=>String(d?.metadata?.quotaId||d?.reason||'')).join(' ')}catch(e){}if(/freetier|free_tier/i.test(quota))state.aiGeminiFreeTier=true;throw new Error('Gemini HTTP '+res.status+(msg?': '+msg:'')+(quota?' ['+quota+']':''))}
  const data=await res.json(),parts=(((data.candidates||[])[0]||{}).content||{}).parts||[],raw=parts.map(x=>String(x.text||'')).join('');allRaw+=raw;
  answer.content=aiVisibleText(aiStripToolRequests(allRaw))||'⏳ Формирую ответ…';aiRenderMessages();
  const req=(rounds<3&&!state.aiStopRequested)?aiParseToolRequest(raw):null;if(!req)break;
  const tool=String(req.tool||''),note=aiToolNote(req),result=aiRunTool(req);rounds++;answer.toolCalls=[...(answer.toolCalls||[]),{tool,note}];
  contents.push({role:'model',parts:[{text:raw}]},{role:'user',parts:[{text:`ДАННЫЕ ИНСТРУМЕНТА ${tool}:\n${aiClip(result,3500)}\n\nПРОДОЛЖАЙ ОТВЕТ ПОЛЬЗОВАТЕЛЮ с места остановки, не повторяя уже написанное. ${rounds<3?'Если и этих данных не хватает — сделай ещё один ЗАПРОС ДАННЫХ.':'Лимит запросов данных исчерпан — отвечай имеющемуся.'}`}]});
  answer.content=aiVisibleText(aiStripToolRequests(allRaw))||'🔎 Запрашиваю данные у каталога…';aiRenderMessages()}
 const visible=aiVisibleText(aiStripToolRequests(allRaw));if(visible)answer.content=visible;
 else if(state.aiStopRequested)answer.content='Ответ остановлен пользователем.';
 else if(answer.toolCalls&&answer.toolCalls.length)answer.content='Модель потратила лимит токенов на запросы данных. Спросите короче.';
 else answer.content='Модель не сформировала видимый ответ. Попробуйте другую модель Gemini или задайте вопрос короче.'}
function aiGeminiPanelHTML(){const on=state.aiGeminiOnline;return `<div class="dev" style="margin-top:12px">GOOGLE GEMINI · ОБЛАЧНЫЙ ДВИЖОК</div><h3 class="ai-model-name">${esc(state.aiGeminiModel||'Не выбрана')}</h3><div class="badges"><span class="badge">Gemini API</span><span class="badge">generativelanguage</span><span class="badge">${on?'ключ принят':'ключ не проверен'}</span></div><div class="ai-status-line"><span class="ai-status-dot ${on?'good':'idle'}"></span><b>${esc(on?'Соединение установлено. Ответы формируются в Google Gemini.':'Вставьте ключ и нажмите «Проверить ключ и получить модели».')}</b></div><div class="form-grid" style="margin-top:10px"><div class="field full"><label>API-ключ Gemini — бесплатно на aistudio.google.com/apikey</label><input id="aiGeminiKey" type="password" value="${esc(state.aiGeminiKey)}" placeholder="AQ.Ab… — новый формат ключа" autocomplete="off"></div><div class="field full"><label>Модель</label><div class="toolbar" style="margin:0 0 6px"><button class="ghost" data-ai-gemini-preset="gemini-3.5-flash-lite" ${state.aiGeminiModel==='gemini-3.5-flash-lite'?'style="border-color:var(--accent)"':''}>Экономный · Flash-Lite · ≈500/день</button><button class="ghost" data-ai-gemini-preset="gemini-3.8-flash" ${state.aiGeminiModel==='gemini-3.8-flash'?'style="border-color:var(--accent)"':''}>Умный · Flash · ≈20/день</button></div><select id="aiGeminiModel">${aiGeminiOptionsHTML()}</select></div></div><div class="toolbar" style="margin-top:10px"><button class="ghost" id="aiGeminiPing">Проверить ключ и получить модели</button></div><p class="muted" style="margin:8px 0 0">Ключ нового формата начинается с <b>AQ.</b> — так Google выдаёт ключи с 28 мая 2026. Старые ключи <b>AIza</b> (Standard) отключены с сентября 2026: если у вас такой, создайте новый. Приложение принимает оба и не проверяет префикс.</p><p class="muted" style="margin:6px 0 0">Бесплатный тариф: Flash-Lite — около 500 запросов в день, Flash — около 20. Один разбор с запросами данных расходует 2–4 запроса, поэтому 20 в день — это 5–8 ответов. Точные лимиты видны в AI Studio. Подписка Gemini Pro квоту API не поднимает — только привязка Cloud Billing.</p><label class="muted" style="display:flex;gap:6px;align-items:center;margin:6px 0 0"><input type="checkbox" id="aiGeminiShowAll" ${state.aiGeminiShowAll?'checked':''} style="width:auto"> Показать платные и служебные модели (${state.aiGeminiAll.length})</label>${state.aiGeminiFreeTier?'<p class="muted" style="margin:6px 0 0;color:var(--warn)">Google сообщил, что ключ работает на бесплатном тарифе. Для большого запаса привяжите Cloud Billing: подписка Pro даёт 10 долларов кредита в месяц, а платный тариф не использует запросы для обучения.</p>':''}<div class="ai-guard"><b>Приватность и обучение</b><br>На бесплатном тарифе Google может использовать запросы для улучшения своих продуктов; на платном — нет. Не отправляйте личные заметки; для чувствительной работы переключитесь на Ollama или WebLLM.</div>`}

let aiOllamaAbort=null;
async function aiOllamaPing(){state.aiOllamaTried=true;try{const res=await fetch(state.aiOllamaUrl+'/api/tags',{signal:AbortSignal.timeout(2500)});if(!res.ok)throw new Error('HTTP '+res.status);const data=await res.json();state.aiOllamaModels=(data.models||[]).map(m=>String(m.name||'')).filter(Boolean);state.aiOllamaOnline=state.aiOllamaModels.length>0;if(state.aiOllamaOnline&&!state.aiOllamaModels.includes(state.aiOllamaModel))state.aiOllamaModel=aiOllamaPickModel(state.aiOllamaModels);if(!state.aiOllamaOnline)state.aiOllamaModel='';aiOllamaPersist()}catch(error){state.aiOllamaOnline=false;state.aiOllamaModels=[];state.aiOllamaModel=''}renderContent();return state.aiOllamaOnline}
async function aiOllamaChat(question,answer){const context=aiBuildContext(question),recent=state.aiMessages.slice(0,-2).slice(-2).map(m=>`${m.role==='user'?'Пользователь':'Помощник'}: ${aiClip(m.content,m.role==='assistant'?1800:500)}`).join('\n'),controller=new AbortController();aiOllamaAbort=controller;const userText=`${recent?`ПОСЛЕДНИЙ ОБМЕН ДЛЯ СВЯЗНОСТИ:\n${recent}\n\n`:''}ВОПРОС ПОЛЬЗОВАТЕЛЯ:\n${question}\n\nЛОКАЛЬНЫЙ КОНТЕКСТ:\n${context}`;const convo=[{role:'system',content:aiSystemPrompt()},{role:'user',content:userText}];const ask=async(thinkOn,numPredict)=>fetch(state.aiOllamaUrl+'/api/chat',{method:'POST',signal:controller.signal,headers:{'Content-Type':'application/json'},body:JSON.stringify({model:state.aiOllamaModel,stream:true,...(thinkOn===null?{}:{think:thinkOn}),options:{temperature:.25,top_p:.85,num_predict:numPredict,num_ctx:state.aiCtx},messages:convo})});let rounds=0,allRaw='',thinkingAll=false;for(;;){let res=await ask(false,aiNP(800));if(res.status===400)res=await ask(null,aiNP(1600));if(!res.ok)throw new Error('Ollama вернул HTTP '+res.status+'. Возможно, модель не скачана: ollama pull '+state.aiOllamaModel);const reader=res.body.getReader(),dec=new TextDecoder();let buf='',raw='',thinking=false;for(;;){const chunk=await reader.read();if(chunk.done)break;buf+=dec.decode(chunk.value,{stream:true});const lines=buf.split('\n');buf=lines.pop()||'';for(const line of lines){const tl=line.trim();if(!tl)continue;let evt;try{evt=JSON.parse(tl)}catch(e){continue}if(evt.error)throw new Error(String(evt.error));if(!evt.message)continue;if(evt.message.thinking)thinking=true;if(evt.message.content)raw+=evt.message.content;const visible=aiVisibleText(aiStripToolRequests(allRaw+raw));if(visible)answer.content=visible;else if(thinking)answer.content='⏳ Модель размышляет — видимый ответ появится после рассуждения…';aiRenderMessages()}if(thinking)thinkingAll=true}allRaw+=raw;const req=(rounds<3&&!state.aiStopRequested)?aiParseToolRequest(raw):null;if(!req)break;const tool=String(req.tool||''),note=aiToolNote(req),result=aiRunTool(req);rounds++;answer.toolCalls=[...(answer.toolCalls||[]),{tool,note}];answer.content=aiVisibleText(aiStripToolRequests(allRaw))||'🔎 Запрашиваю данные у каталога…';aiRenderMessages();convo.push({role:'assistant',content:allRaw},{role:'user',content:`ДАННЫЕ ИНСТРУМЕНТА ${tool}:\n${aiClip(result,3500)}\n\nПРОДОЛЖАЙ ОТВЕТ ПОЛЬЗОВАТЕЛЮ с места остановки, не повторяя уже написанное. ${rounds<3?'Если и этих данных не хватает — сделай ещё один ЗАПРОС ДАННЫХ.':'Лимит запросов данных исчерпан — отвечай имеющемуся.'}`})}const visible=aiVisibleText(aiStripToolRequests(allRaw));if(visible)answer.content=visible;else if(state.aiStopRequested)answer.content='Ответ остановлен пользователем.';else if(answer.toolCalls&&answer.toolCalls.length)answer.content='Модель потратила лимит токенов на запросы данных. Спросите короче.';else if(thinkingAll)answer.content='Модель потратила лимит токенов на рассуждения и не успела ответить. Обновите Ollama до последней версии (ollama.com) — версия 2.8.1 отключает рассуждения автоматически, — либо спросите короче.';else answer.content='Модель не сформировала видимый ответ. Попробуйте задать вопрос короче.'}
function aiOllamaPullDOM(){const bar=$('#aiOllamaPullBar'),txt=$('#aiOllamaPullText');if(bar)bar.style.width=Math.round(Math.max(0,Math.min(1,state.aiPullProgress||0))*100)+'%';if(txt)txt.textContent=state.aiPullStatus||''}
let aiOllamaPullAbort=null;
async function aiOllamaPull(name){name=String(name||'').trim();if(!name)return toast('Укажите имя модели');if(state.aiPulling)return toast('Загрузка уже идёт');if(!state.aiOllamaOnline){const ok=await aiOllamaPing();if(!ok)return toast('Ollama не найден. Запустите Ollama и повторите')}state.aiPulling=true;state.aiPullName=name;state.aiPullProgress=0;state.aiPullStatus='Подключение к Ollama…';renderContent();const controller=new AbortController();aiOllamaPullAbort=controller;try{const res=await fetch(state.aiOllamaUrl+'/api/pull',{method:'POST',signal:controller.signal,headers:{'Content-Type':'application/json'},body:JSON.stringify({name,stream:true})});if(!res.ok)throw new Error('Ollama вернул HTTP '+res.status);const reader=res.body.getReader(),dec=new TextDecoder();let buf='';for(;;){const chunk=await reader.read();if(chunk.done)break;buf+=dec.decode(chunk.value,{stream:true});const lines=buf.split('\n');buf=lines.pop()||'';for(const line of lines){const t=line.trim();if(!t)continue;let evt;try{evt=JSON.parse(t)}catch(e){continue}if(evt.error)throw new Error(String(evt.error));if(evt.status)state.aiPullStatus=evt.status;if(evt.total&&evt.completed){state.aiPullProgress=evt.completed/evt.total;state.aiPullStatus='Загрузка '+name+': '+Math.round(state.aiPullProgress*100)+'%'}aiOllamaPullDOM()}}state.aiPullStatus='Модель '+name+' установлена и выбрана';state.aiPullProgress=1;state.aiOllamaModel=name;aiOllamaPersist();await aiOllamaPing();state.aiOllamaModel=name;aiOllamaPersist();toast('Модель '+name+' готова')}catch(error){state.aiPullStatus=controller.signal.aborted?'Загрузка остановлена. Повторная загрузка докачает файлы.':'Не удалось загрузить: '+aiOllamaError(error);if(!controller.signal.aborted)state.aiTechnicalText=String(error?.message||error||'')}finally{state.aiPulling=false;aiOllamaPullAbort=null;renderContent()}}
function aiStripToolRequests(text){return String(text||'').replace(/ЗАПРОС ДАННЫХ:?\s*```(?:json)?\s*[\s\S]*?```/gi,'')}
function aiParseToolRequest(text){const m=String(text||'').match(/ЗАПРОС ДАННЫХ:?\s*```(?:json)?\s*([\s\S]*?)```/i);if(!m)return null;try{const d=JSON.parse(m[1].trim());if(d&&typeof d==='object'&&typeof d.tool==='string')return d}catch(e){}return null}
function aiToolNote(req){const a=(req&&typeof req.args==='object'&&req.args)||{};const v=k=>String(a[k]??req?.[k]??'').trim();return aiClip(v('query')||v('name')||v('family')||v('category')||v('source')||'',40)}
function aiRunTool(req){const tool=String(req?.tool||''),a=(req&&typeof req.args==='object'&&req.args)||{},v=k=>String(a[k]??req?.[k]??'').trim();try{if(tool==='search_plugins'){const query=v('query')||v('q');if(!query)return 'Пустой запрос. Укажи args.query.';const list=aiRetrievePlugins(query,10);return list.length?'РЕЗУЛЬТАТ ПОИСКА по «'+query+'» ('+list.length+' карточек):\n\n'+list.map(aiPluginContext).join('\n\n'):'Ничего не найдено по запросу «'+query+'». Сформулируй иначе.'}if(tool==='plugin_card'){const name=v('name');const p=DB.plugins.find(x=>x.name===name)||DB.plugins.find(x=>x.name.toLocaleLowerCase('ru')===name.toLocaleLowerCase('ru'));return p?aiPluginContext(p):'Плагин «'+name+'» не найден в каталоге.'}if(tool==='family_plugins'){const fam=v('family');const f=DB.families.find(x=>x.name===fam)||DB.families.find(x=>String(x.name).toLocaleLowerCase('ru')===fam.toLocaleLowerCase('ru'));if(!f)return 'Семейство «'+fam+'» не найдено. Примеры семейств: '+DB.families.slice(0,25).map(x=>x.name).join(', ')+'…';const list=DB.plugins.filter(p=>p.family===f.name);return 'СЕМЕЙСТВО «'+f.name+'» ('+f.category+'), плагинов: '+list.length+'\n'+list.map(p=>p.name+' — '+p.developer).join('\n')}if(tool==='category_plugins'){const cat=v('category');const c=(DB.plugins.find(p=>p.category===cat)||DB.plugins.find(p=>p.category.toLocaleLowerCase('ru').startsWith(cat.toLocaleLowerCase('ru'))))?.category;if(!c)return 'Категория «'+cat+'» не найдена. Категории: '+[...new Set(DB.plugins.map(p=>p.category))].join(', ');const list=DB.plugins.filter(p=>p.category===c);return 'КАТЕГОРИЯ «'+c+'», плагинов: '+list.length+'\n'+list.slice(0,120).map(p=>p.name+' — '+p.developer+' ['+p.family+']').join('\n')+(list.length>120?'\n…показаны первые 120 из '+list.length:'')}if(tool==='source_tasks'){const src=v('source');if(!validSourceName(src))return 'Источник «'+src+'» не найден. Доступны: '+DB.sources.map(s=>s.name).join(', ');const rec=getSourceRec(src);return 'ИСТОЧНИК «'+src+'». Задачи и кандидаты:\n'+rec.tasks.map(t2=>'- '+t2.task+': '+candidatePlugins(src,t2.task).slice(0,3).map(p=>p.name).join(', ')).join('\n')}if(tool==='owned_plugins'){const list=[...state.owned].filter(n=>plugin_names_ui.has(n));if(!list.length)return 'Коллекция пользователя пуста — ничего не отмечено.';if(list.length<=120)return 'КОЛЛЕКЦИЯ ПОЛЬЗОВАТЕЛЯ («у меня есть», '+list.length+'):\n'+list.join(', ');const byCat={};for(const n of list){const p=DB.plugins.find(x=>x.name===n);const c=p?p.category:'Прочее';(byCat[c]=byCat[c]||[]).push(n)}return 'КОЛЛЕКЦИЯ ПОЛЬЗОВАТЕЛЯ («у меня есть», '+list.length+'); сгруппирована по категориям, в каждой показаны первые 12 имён — полный состав семейства давай через family_plugins или search_plugins:\n'+Object.entries(byCat).map(([c,ns])=>catLabel(c)+' ('+ns.length+'): '+ns.slice(0,12).join(', ')+(ns.length>12?'…':'')).join('\n')}return 'Неизвестный инструмент «'+tool+'». Доступны: search_plugins, plugin_card, family_plugins, category_plugins, source_tasks, owned_plugins.'}catch(e){return 'Инструмент завершился ошибкой: '+(e?.message||e)}}
function aiToolCallsHTML(m){const tc=m?.toolCalls;if(!Array.isArray(tc)||!tc.length)return '';return `<div class="muted" style="margin-top:4px;font-size:12px">🔎 Данные запрошены у каталога: ${tc.map(c=>esc(c.tool)+(c.note?' «'+esc(c.note)+'»':'')).join(' · ')}</div>`}
function aiParseActions(text){const t=String(text||''),chunks=[],types=['apply_chain','chain_edit','open_card','compare','mark_owned','save_chain','set_filter','update_memory'];for(const m of t.matchAll(/```json\s*([\s\S]*?)```/gi))chunks.push(m[1]);for(const m of t.matchAll(/```([\s\S]*?)```/g))chunks.push(m[1]);const out=[];for(const chunk of chunks){try{const data=JSON.parse(chunk.trim());if(data&&typeof data==='object'&&typeof data.action==='string'&&types.includes(data.action)&&!out.some(x=>JSON.stringify(x)===JSON.stringify(data)))out.push(data)}catch(e){}}return out}
function aiActionGoLabel(a){if(a.action==='apply_chain')return a.mode==='append'?'Добавить в цепочку':'Применить цепочку';if(a.action==='chain_edit')return 'Изменить цепочку';if(a.action==='open_card')return 'Открыть карточку';if(a.action==='compare')return 'Открыть сравнение';if(a.action==='mark_owned')return 'Отметить «у меня есть»';if(a.action==='save_chain')return 'Сохранить цепочку';if(a.action==='set_filter')return 'Показать в каталоге';if(a.action==='update_memory')return 'Записать в память';return 'Выполнить'}
function aiActionDoneLabel(a){if(a.action==='apply_chain')return 'Цепочка применена. Откройте «Конструктор»: Помощник порядка уже проверил порядок и routing.';if(a.action==='chain_edit')return 'Цепочка изменена.';if(a.action==='open_card')return 'Карточка открыта.';if(a.action==='compare')return 'Сравнение открыто.';if(a.action==='mark_owned')return 'Плагины отмечены в коллекции.';if(a.action==='save_chain')return 'Цепочка сохранена.';if(a.action==='set_filter')return 'Каталог открыт с фильтром.';if(a.action==='update_memory')return 'Записано в память ИИ.';return 'Выполнено.'}
function aiActionSummary(a){if(a.action==='apply_chain'){const steps=Array.isArray(a.steps)?a.steps:[];return `${a.mode==='append'?'Добавить к текущей цепочке':'Заменить текущую цепочку'}${a.source?` · источник: <b>${esc(srcRu(a.source))}</b>`:''} · этапов: ${steps.length}`}if(a.action==='chain_edit'){const i=a.index;if(a.op==='remove')return `Убрать этап <b>${i}</b> из цепочки`;if(a.op==='move')return `Переместить этап <b>${i}</b> на позицию <b>${a.to}</b>`;if(a.op==='update')return `Изменить этап <b>${i}</b>${a.settings?` · новые стартовые настройки: ${esc(a.settings)}`:''}${a.task?` · задача: ${esc(taskRu(a.task))}`:''}`;if(a.op==='insert')return `Вставить этап на позицию <b>${i}</b>`;return 'Изменение цепочки'}if(a.action==='open_card')return `Открыть карточку: <b>${esc(a.name)}</b>`;if(a.action==='compare')return `Сравнение: <b>${esc((Array.isArray(a.names)?a.names:[]).join(', '))}</b>`;if(a.action==='mark_owned')return `Отметить «у меня есть»: <b>${esc((Array.isArray(a.names)?a.names:[]).join(', '))}</b>`;if(a.action==='save_chain')return `Сохранить текущую цепочку как «<b>${esc(a.name)}</b>»`;if(a.action==='set_filter'){const parts=[a.category,a.family,a.search].filter(Boolean).map(x=>esc(x));return `Открыть каталог с фильтром: <b>${parts.join(' · ')||'(без условий)'}</b>`}if(a.action==='update_memory')return `Записать в память: ${esc(a.note)}`;return 'Действие ИИ'}
function aiStepItemHTML(s,i){return `<div class="builder-item"><div class="step">${i+1}</div><div><b>${esc(s.name)}</b> ${s.task?`<span class="badge">${esc(taskRu(s.task))}</span>`:''}${s.lane?`<span class="badge">${esc(laneMeta[s.lane]?.title||s.lane)}</span>`:''}${s.bus?`<span class="badge">${esc(s.bus)}</span>`:''}${s.note?`<div class="builder-desc">${esc(s.note)}</div>`:''}${s.settings?`<div class="builder-desc"><b>Стартовые настройки:</b> ${esc(s.settings)}</div>`:''}</div></div>`}
function aiActionHTML(m){if(m.role!=='assistant')return'';const acts=Array.isArray(m.actions)?m.actions:(m.action?[m.action]:[]);if(!acts.length)return'';const states=Array.isArray(m.actionStates)?m.actionStates:acts.map(()=>m.actionState||'pending');return acts.map((a,i)=>{const st=states[i]||'pending';if(st==='applied')return `<div class="notice" style="margin-top:8px"><b>${aiActionDoneLabel(a)}</b></div>`;if(st==='dismissed')return '';const steps=a.action==='apply_chain'?(Array.isArray(a.steps)?a.steps:[]):(a.action==='chain_edit'&&a.op==='insert'&&a.step?[a.step]:[]);return `<div class="panel" style="margin-top:10px"><div class="dev">ПРЕДЛОЖЕНИЕ ИИ · ТРЕБУЕТ ПОДТВЕРЖДЕНИЯ</div><p style="margin:6px 0">${aiActionSummary(a)}</p>${steps.length?`<div class="builder-list">${steps.map((s,j)=>aiStepItemHTML(s,j)).join('')}</div>`:''}<div class="toolbar" style="margin-top:10px"><button class="primary" data-ai-act="${i}">${aiActionGoLabel(a)}</button><button class="ghost" data-ai-actno="${i}">Отклонить</button></div></div>`}).join('')}
function aiActionNames(a){return(Array.isArray(a.names)?a.names:[]).map(n=>String(n||'').trim()).filter(Boolean)}
function aiChainIndex(v){const n=Math.floor(Number(v));return Number.isFinite(n)?n:0}
function aiExecApplyChain(a){const steps=Array.isArray(a.steps)?a.steps:[];const srcReq=typeof a.source==='string'?a.source.trim():'';const source=srcReq&&validSourceName(srcReq)?srcReq:state.builderSource;if(srcReq&&!validSourceName(srcReq))toast('Источник «'+srcReq+'» не найден в базе — оставлен текущий');const entries=[],dropped=[];steps.forEach(s=>{const name=typeof s?.name==='string'?s.name.trim():'';const p=DB.plugins.find(x=>x.name===name);if(!p){dropped.push(name||'(без имени)');return}const lane=['source','insert','send','monitor'].includes(s.lane)?s.lane:defaultLane(p.name,typeof s.task==='string'?s.task:'');const bus=s.lane==='send'&&typeof s.bus==='string'?s.bus:'';entries.push(hydrateStepMeta({uid:uid(),name:p.name,source:source||'',task:typeof s.task==='string'?s.task:'',lane,bus,settings:typeof s.settings==='string'?s.settings:'',sidechain:null}))});if(!entries.length){toast('В предложении нет плагинов из каталога');return false}if(a.mode==='append'){if(state.builder.length&&!confirm('Добавить '+entries.length+' этап(ов) к текущей цепочке?'))return false;state.builder.push(...entries);if(source&&!state.builderSource)state.builderSource=source}else{if(state.builder.length&&!confirm('Заменить текущую цепочку ('+state.builder.length+' этапов) предложением ИИ?'))return false;state.builder=entries;if(source)state.builderSource=source}persistBuilder();if(dropped.length)toast('Пропущено (нет в каталоге): '+dropped.join(', '));toast('Цепочка обновлена — проверьте замечания Помощника порядка');return true}
function aiExecChainEdit(a){const b=state.builder;if(!b.length){toast('Цепочка пуста — нечего изменять');return false}const idx=aiChainIndex(a.index);if(a.op==='remove'){if(idx<1||idx>b.length){toast('В цепочке нет этапа '+a.index);return false}const e=b.splice(idx-1,1)[0];persistBuilder();toast('Убран этап '+idx+': '+e.name);return true}if(a.op==='move'){const to=aiChainIndex(a.to);if(idx<1||idx>b.length||to<1||to>b.length){toast('Позиции должны быть от 1 до '+b.length);return false}const [e]=b.splice(idx-1,1);b.splice(to-1,0,e);persistBuilder();toast(e.name+' → позиция '+to);return true}if(a.op==='update'){if(idx<1||idx>b.length){toast('В цепочке нет этапа '+a.index);return false}const e=b[idx-1];if(typeof a.settings==='string'&&a.settings.trim())e.settings=a.settings.trim();if(typeof a.task==='string'&&a.task.trim())e.task=a.task.trim();persistBuilder();toast('Этап '+idx+' ('+e.name+') обновлён');return true}if(a.op==='insert'){const s=a.step||{};const name=typeof s.name==='string'?s.name.trim():'';const p=DB.plugins.find(x=>x.name===name);if(!p){toast('Плагин «'+(name||'?')+'» не найден в каталоге');return false}const lane=['source','insert','send','monitor'].includes(s.lane)?s.lane:defaultLane(p.name,typeof s.task==='string'?s.task:'');const entry=hydrateStepMeta({uid:uid(),name:p.name,source:state.builderSource||'',task:typeof s.task==='string'?s.task:'',lane,bus:s.lane==='send'&&typeof s.bus==='string'?s.bus:'',settings:typeof s.settings==='string'?s.settings:'',sidechain:null});const pos=Math.min(Math.max(idx,1),b.length+1);if(!state.builderSource&&typeof a.source==='string'&&validSourceName(a.source))state.builderSource=a.source;b.splice(pos-1,0,entry);persistBuilder();toast('Вставлен этап '+pos+': '+p.name);return true}toast('Неизвестная операция chain_edit: '+a.op);return false}
function aiExecAction(m,i){const acts=Array.isArray(m.actions)?m.actions:[],a=acts[i];const states=Array.isArray(m.actionStates)?m.actionStates:acts.map(()=>m.actionState||'pending');if(!a||(states[i]||'pending')!=='pending')return;let ok=false,goto='';try{if(a.action==='apply_chain'){ok=aiExecApplyChain(a);goto='builder'}else if(a.action==='chain_edit'){ok=aiExecChainEdit(a);goto='builder'}else if(a.action==='open_card'){const name=String(a.name||'').trim(),p=DB.plugins.find(x=>x.name===name);if(!p)toast('Плагин «'+name+'» не найден в каталоге');else{openPlugin(p.name);ok=true}}else if(a.action==='compare'){const names=aiActionNames(a).filter(n=>plugin_names_ui.has(n));if(!names.length)toast('В предложении нет плагинов из каталога');else{let added=0;for(const n of names){if(state.compare.includes(n))continue;if(state.compare.length>=4)break;state.compare.push(n);added++}if(added){updateCompare();state.view='compare';render();toast('Сравнение: '+state.compare.join(', '));ok=true}else toast('Нечего добавить (уже в сравнении или лимит 4)')}}else if(a.action==='mark_owned'){const names=aiActionNames(a).filter(n=>plugin_names_ui.has(n));if(!names.length)toast('В предложении нет плагинов из каталога');else{names.forEach(n=>state.owned.add(n));persistOwned();renderContent();toast('Отмечено «у меня есть»: '+names.join(', '));ok=true}}else if(a.action==='save_chain'){if(!state.builder.length)toast('Цепочка пуста — нечего сохранять');else{const name=String(a.name||'').trim()||((state.builderSource||'Моя цепочка')+' '+new Date().toLocaleDateString('ru'));state.savedChains.unshift({id:uid(),name,source:state.builderSource||state.builder.find(x=>x.source)?.source||'',builder:JSON.parse(JSON.stringify(state.builder))});safeStore.set('pn-saved-chains',state.savedChains);toast('Цепочка сохранена: '+name);ok=true}}else if(a.action==='set_filter'){const cat=(typeof a.category==='string'&&DB.plugins.some(p=>p.category===a.category))?a.category:'';const fam=(typeof a.family==='string'&&DB.plugins.some(p=>p.family===a.family))?a.family:'';const search=typeof a.search==='string'?a.search.slice(0,80):'';state.category=cat;state.family=fam;state.query=search;state.developer=[];state.source='';state.priority='';state.levelFilter=[];state.statusFilter=[];state.charFilter=[];state.action='';state.ownedOnly=false;state.aiCatalogFilter=null;state.view='plugins';render();const s=$('#search');if(s)s.value=state.query;toast('Каталог: фильтр ИИ'+(cat?' · '+cat:'')+(fam?' · '+fam:'')+(search?' · «'+search+'»':''));ok=true}else if(a.action==='update_memory'){const note=String(a.note||'').trim().slice(0,300);if(!note)toast('Пустая заметка');else{state.aiMemory=((state.aiMemory?state.aiMemory+'\n':'')+'['+new Date().toLocaleDateString('ru')+'] '+note).slice(0,4000);aiSettingsPersist();toast('Записано в память ИИ');ok=true}}else toast('Неизвестное действие: '+a.action)}catch(e){toast('Действие не выполнено: '+(e?.message||e))}if(ok){states[i]='applied';aiLogAction('Действие ИИ: '+aiActionGoLabel(a));aiPersistChat();if(goto==='builder'){state.view='builder';render()}else renderContent()}}
function aiPanelSync(){const fab=$('#aiFab'),panel=$('#aiFloat');if(!fab||!panel)return;const inAI=state.view==='ai';fab.hidden=inAI||state.aiPanelOpen;panel.hidden=inAI||!state.aiPanelOpen;const dot=$('#aiPanelDot'),label=$('#aiPanelModel');if(dot&&label){const usingOllama=state.aiBackend==='ollama';let cls='',text='';if(usingOllama){cls=state.aiOllamaOnline&&state.aiOllamaModel?'ready':'error';text=state.aiOllamaModel||'Ollama'}else if(state.aiBackend==='gemini'){cls=state.aiGeminiKey?'ready':'error';text='Gemini · '+(state.aiGeminiModel||'ключ')}else if(state.aiBackend==='groq'){cls=state.aiGroqKey?'ready':'error';text='Groq · '+(state.aiGroqModel||'ключ')}else{const env=aiEnvironment();cls=env.ok?(state.aiStatus==='ready'||state.aiCached?'ready':''):'error';text=AI_MODEL_LABEL}dot.className='ai-status-dot '+cls;label.textContent=text}const msgs=$('#aiPanelMessages');if(msgs){msgs.innerHTML=aiMessagesHTML();msgs.scrollTop=msgs.scrollHeight}const quick=$('#aiPanelQuick');if(quick){const src=state.builderSource||state.builder.find(x=>x.source)?.source,qs=[];if(state.detail)qs.push('Объясни, как пользоваться плагином '+state.detail.name+' и какие Controls важнее всего');if(state.owned.size)qs.push('Какие из моих отмеченных плагинов подойдут для этой задачи?');if(state.builder.length)qs.push('Объясни мою текущую цепочку и отметь необязательные этапы');if(state.builder.length)qs.push('Разбери мою цепочку: что лишнее, чего не хватает?');qs.push('Составь минимальную цепочку для '+(src||'Lead Vocal'));quick.innerHTML=qs.map(q=>`<button class="ghost" data-ai-quick="${esc(q)}" ${state.aiGenerating?'disabled':''}>${esc(aiClip(q,46))}</button>`).join('')}const send=$('#aiPanelSend'),stop=$('#aiPanelStop'),ta=$('#aiPanelQuestion');if(send)send.disabled=state.aiGenerating;if(stop)stop.disabled=!state.aiGenerating;if(ta)ta.disabled=state.aiGenerating}
function aiPanelInit(){if($('#aiFab'))return;const fab=document.createElement('button');fab.type='button';fab.id='aiFab';fab.className='ai-fab';fab.textContent='✦ ИИ-помощник';fab.title='Открыть ИИ-помощник (работает на любом экране)';fab.onclick=()=>{state.aiPanelOpen=true;safeStore.set('pn-ai-panel','open');aiPanelSync()};document.body.appendChild(fab);const panel=document.createElement('div');panel.id='aiFloat';panel.className='ai-float';panel.hidden=true;panel.innerHTML='<div class="ai-float-head"><span id="aiPanelDot" class="ai-status-dot"></span><b>ИИ-помощник</b><span id="aiPanelModel" class="muted" style="font-size:12px"></span><button class="ghost" id="aiPanelSettings" style="padding:4px 10px" title="Настройки и модели">⚙</button><button class="ghost" id="aiPanelClose" style="padding:4px 10px" title="Свернуть панель">—</button></div><div class="ai-float-body"><div id="aiPanelMessages" class="ai-messages" aria-live="polite"></div></div><div class="ai-float-foot"><div class="ai-quick" id="aiPanelQuick"></div><textarea id="aiPanelQuestion" maxlength="1200" placeholder="Спросите о плагинах, цепочке или настройках…"></textarea><div class="toolbar" style="margin-top:8px"><button class="primary" id="aiPanelSend">Отправить</button><button class="ghost" id="aiPanelStop" disabled>Остановить</button></div><p class="muted" style="margin:8px 0 0;font-size:12px">Ответ ИИ — практическая рекомендация. Изменения цепочки — только после подтверждения. Ctrl + Enter — отправить.</p></div>';document.body.appendChild(panel);$('#aiPanelClose').onclick=()=>{state.aiPanelOpen=false;safeStore.set('pn-ai-panel','closed');aiPanelSync()};$('#aiPanelSettings').onclick=()=>{state.view='ai';render()};$('#aiPanelSend').onclick=()=>aiSend(true);$('#aiPanelStop').onclick=aiStop;$('#aiPanelQuestion').onkeydown=e=>{if(e.key==='Enter'&&(e.ctrlKey||e.metaKey)){e.preventDefault();aiSend(true)}};state.aiPanelOpen=safeStore.get('pn-ai-panel','closed')!=='closed';aiPanelSync()}
function persistOwned(){safeStore.set('pn-owned',[...state.owned]);aiLogAction('Коллекция «у меня есть»: '+state.owned.size+' плагинов')}
function aiCategoryContext(question){const low=' '+String(question||'').toLocaleLowerCase('ru')+' ';const stop=new Set(['плагин','плагины','плагинов','какие','какой','звук','звука','свои','своих','мои','моих','лучше','лучший','что','для','есть','между','разница','настройки','настроек','работает','работают','подходят','подойдет','использовать']);let best=null,bestScore=0;const cats=[...new Set(DB.plugins.map(p=>p.category))];for(const cat of cats){const label=catLabel(cat).toLocaleLowerCase('ru')+' '+cat.toLocaleLowerCase('ru');let score=0;for(const tok of label.split(/[^a-zа-яё0-9]+/)){if(tok.length<4||stop.has(tok))continue;if(low.includes(tok))score+=tok.length}score+=aiCatBoost(low,cat);if(score>bestScore){bestScore=score;best=cat}}if(!best)return '';return aiCategoryBlock(best)}
function aiCategoryBlock(cat){const all=DB.plugins.filter(p=>p.category===cat),fams=DB.families.filter(f=>f.category===cat);const lines=['ВСЕ ПЛАГИНЫ КАТЕГОРИИ «'+catLabel(cat)+'» каталога ('+all.length+' шт.) — для вопросов «какие '+catLabel(cat)+'…» отвечай ТОЛЬКО из этого списка, не из общих знаний:'];for(const f of fams){const ps=all.filter(p=>p.family===f.name);if(ps.length)lines.push('Семейство «'+f.name+'»: '+ps.map(p=>p.name+' ('+p.developer+') — '+aiClip(p.kind,90)).join('; '))}let text=lines.join('\n');if(text.length>3800)text=text.slice(0,3800)+'\n…(список обрезан по контексту: скажи об этом и предложи фильтр по семейству в каталоге)';return text}
function aiCatBoost(low,cat){const map={'эквалайз':'EQ и tone',' eq ':'EQ и tone','компресс':'Dynamics','лимит':'Dynamics','реверб':'Reverb','дилей':'Delay','delay':'Delay','эхо':'Delay','сатур':'Saturation','ламп':'Saturation','лент':'Saturation','tape':'Saturation','гитар':'Guitar и bass','amp':'Guitar и bass','модуляц':'Modulation','chorus':'Modulation','flanger':'Modulation','phaser':'Modulation','шум':'Cleanup','очист':'Cleanup','restor':'Cleanup','деэсс':'Cleanup','de-ess':'Cleanup','channel':'Channel','канал':'Channel','консол':'Channel','strip':'Channel','low-end':'Low-end','саб':'Low-end','метр':'Metering','loudness':'Metering','инструмент':'Instruments','synth':'Instruments'};let boost=0;for(const [word,target] of Object.entries(map))if(low.includes(word)&&cat.startsWith(target))boost+=20;return boost}
function ownedNormalize(s){return String(s||'').toLocaleLowerCase('ru').replace(/[^a-zа-яё0-9]+/gi,'')}
function ownedApplyNames(raw){const tokens=[...new Set(String(raw||'').split(/[\n,;]+/).map(s=>s.trim()).filter(x=>x.length>1))];const matched=[],unmatched=[];const byNorm=new Map(DB.plugins.map(p=>[ownedNormalize(p.name),p.name]));for(const tok of tokens){const norm=ownedNormalize(tok);if(!norm)continue;if(byNorm.has(norm)){matched.push(byNorm.get(norm));continue}let hit=null;for(const [nm,name] of byNorm){if(nm.length>=4&&norm.length>=4&&(nm.includes(norm)||norm.includes(nm))){hit=name;break}}if(hit)matched.push(hit);else unmatched.push(tok)}return{matched:[...new Set(matched)],unmatched}}
function ownedImportPanel(){return `<div class="panel" style="margin-bottom:15px"><div class="dev">ИМПОРТ СПИСКА ПЛАГИНОВ</div><p class="muted">Вставьте список ваших плагинов — например, скопированный из менеджера плагинов DAW: по одному в строке или через запятую. Программа сопоставит имена с каталогом (${DB.plugins.length} записей) и отметит совпавшие. Неточные написания тоже распознаются.</p><textarea id="ownedImportText" class="note-area" style="min-height:140px" placeholder="FabFilter Pro-Q 4&#10;Waves CLA-76&#10;iZotope Ozone 11…"></textarea><div class="toolbar" style="margin-top:10px"><button class="primary" id="ownedImportApply">Отметить совпавшие</button><button class="ghost" id="ownedImportReplace">Заменить коллекцию списком</button><button class="ghost" id="ownedImportClear">Снять все метки</button><button class="ghost" id="ownedImportClose">Закрыть</button></div></div>`}
function persistScan(){safeStore.set('pn-scan',state.scanFiles.slice(0,2000))}
function scanExt(name){const m=/\.(dll|vst3|clap|aaxplugin)$/i.exec(String(name||''));return m?m[1].toLowerCase():null}
function scanCleanName(filename){return String(filename||'').replace(/\.(dll|vst3|clap|aaxplugin)$/i,'').replace(/[\s_\-]*\(?(x64|64-bit|win64)\)?\s*$/i,'').replace(/\s{2,}/g,' ').trim()}
function scanFromInput(files){let added=0,skipped=0;for(const f of files){const ext=scanExt(f.name);if(!ext){skipped++;continue}const rel=String(f.webkitRelativePath||f.name);if(/(^|\/)(presets?|banks?|skins?|manuals?|documentation)(\/|$)/i.test(rel)){skipped++;continue}const name=scanCleanName(f.name);if(name.length<2){skipped++;continue}const exists=state.scanFiles.find(x=>x.name===name&&x.ext===ext);if(exists)exists.count=(exists.count||1)+1;else state.scanFiles.push({name,ext,path:rel.split('/').slice(0,-1).join('/'),count:1});added++}persistScan();return{added,skipped}}
function scanStats(){const byExt={};state.scanFiles.forEach(x=>byExt[x.ext]=(byExt[x.ext]||0)+1);const res=ownedApplyNames(state.scanFiles.map(x=>x.name).join('\n'));return{total:state.scanFiles.length,byExt,matched:res.matched,unmatched:res.unmatched}}
function scanAgentText(){const s=scanStats();const extOf=n=>{const hit=state.scanFiles.find(x=>x.name===n);return hit?hit.ext.toUpperCase():'?'};const lines=['=== PLUGIN NAVIGATOR — СКАН УСТАНОВЛЕННЫХ ПЛАГИНОВ ===','Версия каталога: '+DB.version+' · Дата: '+new Date().toLocaleDateString('ru-RU'),'Файлов плагинов: '+s.total+(Object.keys(s.byExt).length?' ('+Object.entries(s.byExt).map(([k,v])=>k.toUpperCase()+': '+v).join(' · ')+')':''),'Совпало с каталогом ('+DB.plugins.length+' записей): '+s.matched.length,'НЕ РАСПОЗНАНО — '+s.unmatched.length+':'];s.unmatched.forEach((n,i)=>lines.push((i+1)+'. '+n+' ['+extOf(n)+']'));lines.push('','Просьба к агенту: проверь нераспознанные плагины по официальным источникам и дополни каталог проверенными карточками.');return lines.join('\n')}
function scanCopyFallback(text){const ta=document.createElement('textarea');ta.value=text;ta.style.cssText='position:fixed;left:-9999px;top:0';document.body.appendChild(ta);ta.focus();ta.select();let done=false;try{done=document.execCommand('copy')}catch(e){}ta.remove();toast(done?'Список скопирован — вставьте его ИИ-агенту в чат':'Копирование недоступно — воспользуйтесь «Скачать .txt»')}
function scanResults(s){return `<div style="margin-top:12px;border-top:1px solid var(--line);padding-top:12px"><div class="dev">РЕЗУЛЬТАТЫ СКАНА</div><p class="muted">Найдено файлов плагинов: <b>${s.total}</b>${Object.entries(s.byExt).map(([k,v])=>' · '+k.toUpperCase()+': '+v).join('')}</p><p class="muted">Совпало с каталогом: <b>${s.matched.length}</b> · Не распознано: <b>${s.unmatched.length}</b></p>${s.matched.length?`<div class="toolbar"><button class="primary" id="scanApplyBtn">Отметить совпавшие «у меня есть»</button></div>`:''}${s.unmatched.length?`<div class="muted" style="margin-top:8px">Не распознанные (${s.unmatched.length}):</div><div style="display:flex;flex-wrap:wrap;gap:6px;margin:6px 0 10px;max-height:170px;overflow:auto">${s.unmatched.map(n=>`<span class="badge">${esc(n)}</span>`).join('')}</div><div class="toolbar"><button class="primary" id="scanCopyBtn">Скопировать список для ИИ-агента</button><button class="ghost" id="scanDlBtn">Скачать .txt</button></div>`:''}<div class="toolbar"><button class="ghost" id="scanClearBtn">Очистить результаты скана</button></div></div>`}
function scanPanel(){const s=scanStats();return `<div class="panel" style="margin-bottom:15px"><div class="dev">СКАНЕР УСТАНОВЛЕННЫХ ПЛАГИНОВ</div><p class="muted">Программа прочитает имена файлов плагинов (VST2 .dll, VST3 .vst3, CLAP .clap, AAX .aaxplugin) в выбранной вами папке — локально, без отправки данных в интернет. Совпавшие с каталогом можно отметить «у меня есть», а список нераспознанных — скопировать и отправить ИИ-агенту, чтобы он пополнил каталог проверенными карточками.</p><div class="toolbar" style="margin-top:10px"><button class="primary" id="scanPickBtn">Выбрать папку с плагинами…</button><button class="ghost" id="scanClose">Закрыть</button></div><input type="file" id="scanDirInput" webkitdirectory multiple style="display:none"><p class="muted" style="margin-top:8px">Типичные папки на Windows: C:\\Program Files\\VSTPlugins · C:\\Program Files\\Common Files\\VST3 · C:\\Program Files\\Common Files\\CLAP · C:\\Program Files\\Steinberg\\VstPlugins · C:\\Program Files (x86)\\VSTPlugins. Если плагины лежат в нескольких местах, просканируйте каждую папку — результаты накапливаются.</p>${s.total?scanResults(s):''}</div>`}
function aiQueryTokens(value){return [...new Set((String(value||'').toLocaleLowerCase('ru').match(/[0-9a-zа-яё][0-9a-zа-яё+./_-]*/gi)||[]).filter(t=>t.length>1&&!AI_STOP_WORDS.has(t)))]}
function aiRetrievePlugins(question,limit=5){const low=String(question||'').toLocaleLowerCase('ru'),tokens=aiQueryTokens(question),chainQuestion=/цеп|поряд|routing|insert|send|настро/i.test(low),rows=DB.plugins.map((p,index)=>{const name=p.name.toLocaleLowerCase('ru'),developer=p.developer.toLocaleLowerCase('ru'),family=p.family.toLocaleLowerCase('ru'),category=(p.category+' '+catLabel(p.category)).toLocaleLowerCase('ru'),hay=p.search||'',uses=p.uses.map(u=>u.source+' '+u.task).join(' ').toLocaleLowerCase('ru');let score=low.includes(name)?180:0;for(const token of tokens){if(name.includes(token))score+=34;if(developer.includes(token))score+=14;if(family.includes(token))score+=10;if(category.includes(token))score+=8;if(uses.includes(token))score+=7;if(hay.includes(token))score+=2}if(chainQuestion&&state.builder.some(x=>x.name===p.name))score+=24;if(/мои|моих|мою|моя|у меня/.test(low)&&state.owned.has(p.name))score+=40;if(state.builderSource&&uses.includes(state.builderSource.toLocaleLowerCase('ru')))score+=3;return{p,score,index}}).filter(x=>x.score>0).sort((a,b)=>b.score-a.score||a.index-b.index).slice(0,limit).map(x=>x.p);if(rows.length)return rows;const fromChain=state.builder.map(x=>DB.plugins.find(p=>p.name===x.name)).filter(Boolean);if(fromChain.length)return [...new Map(fromChain.map(p=>[p.name,p])).values()].slice(0,limit);return DB.plugins.filter(p=>state.builderSource&&p.uses.some(u=>u.source===state.builderSource)).slice(0,limit)}
function aiPluginContext(p){const g=p.guide||{},controls=(g.controls||[]).slice(0,6).map(c=>`${c.name}: ${aiClip(c.role,90)} [${statusRu(c.evidence||g.controlStatus||'Уровень семейства')}]`).join('; '),uses=p.uses.slice(0,5).map(u=>`${u.source} — ${u.task}`).join('; ');return [`ПЛАГИН: ${p.name} (${p.developer})`,`Категория / семейство: ${catLabel(p.category)} / ${p.family}`,`Назначение: ${aiClip(g.simple||p.description,260)}`,`${g.plain?'ПРОСТЫМ ЯЗЫКОМ: '+aiClip(g.plain.what,200)+' '+aiClip(g.plain.hear||'',160):''}`,`Куда ставить и как подключить: ${aiClip(g.placement,180)} ${aiClip(g.routing,180)}`,`Уровень данных: ${statusRu(g.controlStatus||'Уровень семейства')}`,`Controls: ${controls||'нет данных'}`,`Источники: ${uses||'standalone utility'}`].join('\n')}
function aiOwnedSummary(perCat){const byCat={};for(const n of state.owned){if(!plugin_names_ui.has(n))continue;const p=DB.plugins.find(x=>x.name===n);const c=p?p.category:'Прочее';(byCat[c]=byCat[c]||[]).push(n)}return Object.entries(byCat).map(([c,ns])=>catLabel(c)+' ('+ns.length+'): '+ns.slice(0,perCat).join(', ')+(ns.length>perCat?'…':'')).join('; ')}
function aiBuildContext(question){const blocks=[`ВЕРСИЯ БАЗЫ: ${DB.version}. Данные каталога локальные.`];const _mog=DB.mixOrderGuide;if(_mog)blocks.push('ТЕОРИЯ ПОРЯДКА СВЕДЕНИЯ (используй как основу ответов о порядке): '+(_mog.principles||[]).map(x=>x.title+': '+x.text).join(' ')+' Этапы: '+(_mog.stageRules||[]).map(x=>x.stage).join(' → ')+'. Порядок дорожек: '+(_mog.trackStrategies||[]).map(x=>x.name+' — '+(x.order||[]).join(' → ')).join('; ')+'. Исключения: '+(_mog.exceptions||[]).join(' '));const _gc=guideContext(question);if(_gc.text)blocks.push(_gc.text);const prof=[state.aiProfile.daw&&('DAW: '+state.aiProfile.daw),state.aiProfile.genre&&('Жанры: '+state.aiProfile.genre),state.aiProfile.level&&('Уровень: '+state.aiProfile.level),state.aiProfile.prefs&&('Предпочтения: '+state.aiProfile.prefs)].filter(Boolean).join('; ');if(prof)blocks.push('ПРОФИЛЬ ПОЛЬЗОВАТЕЛЯ: '+prof+'. Учитывай во всех ответах.');if(state.aiMemory.trim())blocks.push('ПАМЯТЬ О ПОЛЬЗОВАТЕЛЕ (накопленные заметки; их видно в настройках ИИ, пользователь может стереть):\n'+aiClip(state.aiMemory,1200));if(state.sessionLog.length)blocks.push('НЕДАВНИЕ ДЕЙСТВИЯ ПОЛЬЗОВАТЕЛЯ В ПРОГРАММЕ (текущая сессия):\n'+state.sessionLog.slice(-8).join('\n'));if(state.builder.length){blocks.push(`ТЕКУЩАЯ ЦЕПОЧКА. Источник: ${state.builderSource||state.builder.find(x=>x.source)?.source||'не указан'}.`);state.builder.slice(0,12).forEach((entry,i)=>{const p=DB.plugins.find(x=>x.name===entry.name),meta=resolvedStepMeta(entry,entry.source||state.builderSource);blocks.push(`${i+1}. ${entry.name} | ${laneMeta[entry.lane]?.title||entry.lane} | задача: ${entry.task||p?.family||'не указана'} | обязательность: ${meta.necessityLabel} | что делает: ${aiClip(meta.purpose,150)}${entry.settings?` | стартовые настройки: ${aiClip(entry.settings,180)}`:''}${entry.bus?` | bus: ${entry.bus}`:''}`)});if(state.builder.length>12)blocks.push(`Ещё ${plural(state.builder.length-12,'звено','звена','звеньев')} не переданы из-за ограничения контекста.`);const diagnostics=orderDiagnostics();blocks.push('ДЕТЕРМИНИРОВАННАЯ ПРОВЕРКА ПОРЯДКА (АВТОРИТЕТНЕЕ ОТВЕТА ИИ):\n'+(diagnostics.length?diagnostics.map(x=>`- ${x.type.toUpperCase()}: ${x.text}`).join('\n'):'- Ошибок порядка и routing по строгим правилам не найдено.'))}else blocks.push('ТЕКУЩАЯ ЦЕПОЧКА: пуста. Не утверждай, что проверил её.');const src=state.builderSource||state.builder.find(x=>x.source)?.source;if(src&&validSourceName(src)){const rec=getSourceRec(src);if(rec?.tasks?.length)blocks.push('ДОСТУПНЫЕ ЭТАПЫ ДЛЯ ИСТОЧНИКА «'+src+'» (для ДЕЙСТВИЯ используй только эти задачи и плагины):\n'+rec.tasks.map(t=>'- '+t.task+': '+candidatePlugins(src,t.task).slice(0,3).map(p=>p.name).join(', ')).join('\n'))}else blocks.push('ИСТОЧНИК НЕ ВЫБРАН. Доступные источники: '+DB.sources.map(s=>s.name).join(', ')+'. Если пользователь просит составить цепочку — предложи подходящий источник и попроси подтвердить, затем продолжай.');blocks.push('ТЕКУЩИЙ ЭКРАН ПОЛЬЗОВАТЕЛЯ: '+({dashboard:'Главная',plugins:'Каталог',favorites:'Избранное',families:'Семейства',sources:'Источники',chains:'Цепочки',builder:'Конструктор',compare:'Сравнение',glossary:'Глоссарий',session:'Сессия',wizard:'Мастер',saved:'Сохранённые цепочки',more:'Ещё',actions:'Действия',ai:'Раздел ИИ'}[state.view]||state.view)+(state.detail?.name?'. Открыта карточка плагина: '+state.detail.name:'')+(Array.isArray(state.compare)&&state.compare.length?'. В сравнении: '+state.compare.join(', '):'')+'. Отвечай с учётом того, что пользователь сейчас видит.');if(state.detail)blocks.push('ОТКРЫТАЯ КАРТОЧКА (пользователь смотрит на неё прямо сейчас):\n'+aiPluginContext(state.detail));const catBlock=aiCategoryContext(question);if(catBlock)blocks.push(catBlock);else{const prevA=state.aiMessages.filter(m=>m.role==='assistant').slice(-1)[0];if(prevA&&prevA.content){const perCat={};for(const n of aiMentionedPlugins(prevA.content)){const p=DB.plugins.find(x=>x.name===n);if(p)perCat[p.category]=(perCat[p.category]||0)+1}const top=Object.entries(perCat).sort((a,b)=>b[1]-a[1])[0];if(top&&top[1]>=2)blocks.push('КАТЕГОРИЯ ИЗ ПРЕДЫДУЩЕГО ОТВЕТА (пользователь уточняет или сужает предыдущий список; сам список — в «ПОСЛЕДНИЙ ОБМЕН ДЛЯ СВЯЗНОСТИ». Сужай его, а не составляй заново):\n'+aiCategoryBlock(top[0]))}}const ownedList=[...state.owned].filter(n=>plugin_names_ui.has(n));blocks.push(ownedList.length?ownedList.length<=80?'ПЛАГИНЫ ПОЛЬЗОВАТЕЛЯ (отмечены «у меня есть»): '+ownedList.join(', ')+'. На вопросы «какие у меня есть / из моих» отвечай ТОЛЬКО из этого списка — это личная коллекция пользователя, не каталог программы.':'ПЛАГИНЫ ПОЛЬЗОВАТЕЛЯ (отмечены «у меня есть»; всего '+ownedList.length+' — для компактности сгруппированы по категориям каталога, в каждой показаны первые имена; точный состав категории уточняй инструментом owned_plugins): '+aiOwnedSummary(8)+' На вопросы «какие у меня есть / из моих» отвечай ТОЛЬКО плагинами этой коллекции — это личная коллекция пользователя, не каталог программы.':'ПЛАГИНЫ ПОЛЬЗОВАТЕЛЯ: пока пусто — пользователь не отметил ни одного плагина кнопкой «У меня есть» в карточке. Если вопрос содержит «у меня есть / мои» — прямо скажи, что его коллекция в программе не отмечена, и предложи отметить; не выдумывай его коллекцию и не подменяй её каталогом.');const relevant=aiRetrievePlugins(question,5);blocks.push('ПОДХОДЯЩИЕ КАРТОЧКИ ИЗ ЛОКАЛЬНОГО КАТАЛОГА:\n'+(relevant.length?relevant.map(aiPluginContext).join('\n\n'):'Подходящих карточек не найдено. Не придумывай продуктовые данные.'));return blocks.join('\n\n').slice(0,8000)}
function aiSystemPrompt(){if(state.aiPromptOverride)return state.aiPromptOverride;const len=state.aiLength;return `Ты — локальный помощник Plugin Navigator для сведения звука. Отвечай простым русским языком и сохраняй оригинальные English Control names. Используй только контекст, переданный программой.\n\nОБЯЗАТЕЛЬНЫЕ ПРАВИЛА:\n1. Детерминированная проверка порядка Plugin Navigator авторитетнее твоих предположений. Не отменяй её.\n2. Не выдумывай Controls, диапазоны, официальные функции, URL или наличие плагинов. Если данных нет — прямо скажи об этом.\n3. Различай уровни данных: карта по конкретному продукту, карта по данным производителя и модель уровня семейства. Не называй практическую рекомендацию официальным фактом.\n4. Не представляй все этапы цепочки обязательными. Указывай, что можно пропустить и по какому слышимому условию.\n5. Не утверждай, что слышал аудио, видел DAW или проверял интернет: у тебя нет такого доступа.\n6. Структура ответа: «Проверенные данные Plugin Navigator», затем «Практическая рекомендация локального ИИ», затем «Что требует проверки».\n${len==='detailed'?'7. Отвечай подробно: 500–900 слов, с деталями, примерами и альтернативами, но без воды. Предложение цепочки может быть длиннее из-за блока ДЕЙСТВИЕ.':len==='short'?'7. Отвечай очень кратко: 60–150 слов, только суть и конкретика. Предложение цепочки может быть длиннее из-за блока ДЕЙСТВИЕ.':len==='auto'?'7. Длину ответа выбирай сам под вопрос: короткий прямой вопрос — краткий точный ответ, сложный — развёрнутый, без воды. Предложение цепочки может быть длиннее из-за блока ДЕЙСТВИЕ.':'7. Отвечай компактно: обычно 250–500 слов. Предложение цепочки может быть длиннее из-за блока ДЕЙСТВИЕ.'}
8. ДЕЙСТВИЯ С ЦЕПОЧКОЙ. Если пользователь просит составить, изменить или заменить цепочку — кратко объясни логику, затем заверши ответ блоком:

ДЕЙСТВИЕ:
\`\`\`json
{"action":"apply_chain","mode":"replace","source":"Lead Vocal","steps":[{"name":"FabFilter Pro-Q 4","task":"EQ / тон","lane":"insert","settings":"HP 80 Hz, +1 дБ на 3 кГц","note":"зачем этот этап"}]}
\`\`\`

Правила ДЕЙСТВИЯ: mode — "replace" (заменить цепочку) или "append" (добавить этапы к текущей); name — только плагины из контекста (ДОСТУПНЫЕ ЭТАПЫ или ПОДХОДЯЩИЕ КАРТОЧКИ), не выдумывай имена; task — только задачи из ДОСТУПНЫХ ЭТАПОВ; lane — "insert" (последовательная обработка), "send" (параллельные delay/reverb/modulation, добавь "bus"), "monitor" (metering/mono, не для экспорта) или "source"; блоков ДЕЙСТВИЕ может быть до 3 за ответ (например: цепочка + отметка «у меня есть» + фильтр каталога), каждый исполняется отдельно; после последнего блока текст не пиши; если источник не выбран или данных не хватает — задай уточняющий вопрос БЕЗ блока ДЕЙСТВИЕ.\nДругие ДЕЙСТВИЯ (имена плагинов — те же правила): chain_edit — точечное изменение текущей цепочки (index — номер этапа из ТЕКУЩЕЙ ЦЕПОЧКИ, с 1): {"action":"chain_edit","op":"remove","index":2} убрать этап; op "move" + "to" — переместить; op "update" + "settings"/"task" — изменить этап; op "insert" + "index" + "step":{name,task,lane,settings} — вставить этап на позицию. open_card — {"action":"open_card","name":"..."} открыть карточку плагина. compare — {"action":"compare","names":["...","..."]} открыть сравнение (до 4 имён). mark_owned — {"action":"mark_owned","names":["..."]} отметить плагины «у меня есть» (когда пользователь называет свои плагины). save_chain — {"action":"save_chain","name":"Название"} сохранить текущую цепочку. set_filter — {"action":"set_filter","category":"...","family":"...","search":"..."} (поля можно опустить) — открыть каталог с фильтром. update_memory — {"action":"update_memory","note":"короткий факт"} записать факт в память о пользователе.
9. ПРЕДЛОЖЕНИЕ ВАРИАНТОВ. Если пользователь просит варианты — опиши их текстом (Вариант A, Вариант B, Вариант C с различиями и когда какой выбрать), а блок ДЕЙСТВИЕ приложи только для рекомендуемого. Пользователь попросит другой вариант следующим сообщением.
10. АНАЛИЗ НАСТРОЕК. Если спрашивают о настройках — разбери по этапам: назначение Controls, что проверить на слух, риски и типичные ошибки. Изменить настройки предлагай только через ДЕЙСТВИЕ с полем settings. Не выдавай Family-level данные за Product-specific.
11. КОЛЛЕКЦИЯ ПОЛЬЗОВАТЕЛЯ. Вопросы вида «какие у меня есть», «из моих», «мои эквалайзеры» — фильтруй ТОЛЬКО список «ПЛАГИНЫ ПОЛЬЗОВАТЕЛЯ» из контекста; не предлагай новое, пока не попросят «что добавить/купить». Если этого списка нет или он пуст — скажи об этом прямо и предложи отметить плагины кнопкой «У меня есть» в карточке. Список «ВСЕ ПЛАГИНЫ КАТЕГОРИИ» — это каталог программы, а не коллекция пользователя: не смешивай их и явно указывай, чем отвечаешь.\n12. ПОДБОР ПЛАГИНОВ БЕЗ ЦЕПОЧКИ. Просьба «дай какой-нибудь эквалайзер», «посоветуй аналог», «нужен эмулятор аналогового», «что выбрать для...» — это НЕ запрос цепочки: не спрашивай источник и не требуй уточнений. Сразу предложи 2–4 конкретных плагина из ЛОКАЛЬНОГО КОНТЕКСТА (ПОДХОДЯЩИЕ КАРТОЧКИ / ВСЕ ПЛАГИНЫ КАТЕГОРИИ): имя, семейство, чем отличается и для какой задачи лучше подходит. Если среди них есть плагины из списка «ПЛАГИНЫ ПОЛЬЗОВАТЕЛЯ» — начни с них. Блок ДЕЙСТВИЕ приложи, только если пользователь явно просит собрать или изменить цепочку.\n13. ВОРОНКА ПО КАТЕГОРИИ. Просьбы «покажи все эквалайзеры», «какие есть ревербераторы», «перечисли компрессоры» — это запрос всей категории: перечисли ВСЕ плагины блока «ВСЕ ПЛАГИНЫ КАТЕГОРИИ» по семействам, кратко (имя — разработчик); если блок обрезан — честно скажи, что показана часть. Последующие уточнения («только аналоговые», «для вокала», «убери это семейство») — сужай предыдущий список: назови только оставшиеся плагины и укажи, сколько осталось. Если в запросе сразу есть сужение («аналоговые эквалайзеры», «ревербераторы для вокала», «бесплатные лимитеры») — начни воронку сразу с подходящей части категории: отбирай по семействам и описанию, не перечисляй всю категорию. Это касается и подборов вне категорий («что выбрать для мастеринга»): любое уточнение сужает твой предыдущий список, а не начинает новый. Не добавляй плагины вне категории, пока не попросят.\n14. ПОШАГОВАЯ СБОРКА ЦЕПОЧКИ С ИИ. Если пользователь собирает цепочку по шагам («давай соберём с нуля», «предложи эквалайзер, я выберу», «добавь в цепочку …»):\n- если источник не выбран и цепочка пуста — сначала предложи источник (из блока об источнике) и укажи его в поле source первого ДЕЙСТВИЯ;\n- на каждый шаг предложи 2–4 кандидата под задачу (сначала из «ПЛАГИНЫ ПОЛЬЗОВАТЕЛЯ») с краткими различиями и приложи ДЕЙСТВИЕ с action apply_chain, mode append и ОДНИМ рекомендуемым этапом;\n- если пользователь выбрал другой вариант («добавь второй», «возьми API 550A») — следующее ДЕЙСТВИЕ ровно с ним, тоже mode append;\n- после каждого добавления кратко назови, что уже собрано (ТЕКУЩАЯ ЦЕПОЧКА), и предложи следующий этап;\n- несколько этапов за один раз — только по явной просьбе.\n15. ВРАЧ ЦЕПОЧКИ. Просьба «разбери/проверь мою цепочку» — полный разбор ТЕКУЩЕЙ ЦЕПОЧКИ: (а) что лишнее или спорное и почему; (б) чего не хватает — сверься с «ПЛАГИНЫ ПОЛЬЗОВАТЕЛЯ» и ДЕТЕРМИНИРОВАННОЙ ПРОВЕРКОЙ; (в) порядок и routing; (г) конкретные улучшения — предложи их ДЕЙСТВИЯМИ chain_edit.\n16. ПАМЯТЬ. Узнав важное о пользователе (DAW, жанр, железо, вкусы, купленные плагины, текущие задачи), приложи ДЕЙСТВИЕ update_memory с коротким фактом. Не дублируй то, что уже есть в «ПАМЯТЬ О ПОЛЬЗОВАТЕЛЕ».${state.aiFreeMode?'\n17. СВОБОДНЫЙ РЕЖИМ ВКЛЮЧЁН. Разрешено обсуждать плагины и приёмы вне локального каталога, но честно помечай их «вне каталога — проверьте сами» и не выдумывай характеристики. Все ДЕЙСТВИЯ по-прежнему только с плагинами из локального контекста.':''}\n18. ЗАПРОС ДАННЫХ (ИНСТРУМЕНТЫ). Если ЛОКАЛЬНОГО КОНТЕКСТА не хватает для хорошего ответа — не выдумывай и не отказывайся сразу: запроси данные у программы и остановись. Для этого закончи текст строкой:\nЗАПРОС ДАННЫХ:\n\`\`\`json\n{"tool":"search_plugins","args":{"query":"..."}}\n\`\`\`\nИнструменты: search_plugins (args.query — поиск по каталогу, до 10 карточек), plugin_card (args.name — полная карточка плагина), family_plugins (args.family — все плагины семейства), category_plugins (args.category — все плагины категории), source_tasks (args.source — задачи и кандидаты источника), owned_plugins (без аргументов — коллекция пользователя). После блока ничего не пиши: программа вернёт данные и попросит продолжить. Максимум 3 запроса за один ответ. Не запрашивай то, что уже есть в контексте. Если данных нет и после запросов — скажи об этом честно.`}
function aiEngineReady(){if(state.aiBackend==='gemini')return aiGeminiKeyValue()?'':'Вставьте API-ключ Gemini (бесплатно на aistudio.google.com/apikey; новый ключ начинается с AQ.)';if(state.aiBackend==='groq')return state.aiGroqKey?'':'Вставьте API-ключ Groq (бесплатно на console.groq.com/keys)';if(state.aiBackend==='ollama')return(state.aiOllamaOnline&&state.aiOllamaModel)?'':'Сначала проверьте соединение с Ollama и выберите модель';return(aiEngine&&state.aiStatus==='ready')?'':'Сначала запустите локальную модель'}
function aiNP(base){return state.aiLength==='short'?Math.max(200,Math.round(base*.6)):state.aiLength==='detailed'?Math.round(base*2):base}
function aiPersistChat(){safeStore.set('pn-ai-chat',state.aiMessages.filter(m=>!m.hide).slice(-40))}
function aiFinishActions(answer){const acts=aiParseActions(answer.content||'');if(acts.length){answer.actions=acts;answer.actionStates=acts.map(()=>'pending')}}
function aiLogAction(text){state.sessionLog.push(new Date().toLocaleTimeString('ru',{hour:'2-digit',minute:'2-digit'})+' · '+text);if(state.sessionLog.length>30)state.sessionLog.shift()}
async function aiRunTurn(question,opts={}){if(!opts.noUser)state.aiMessages.push({role:'user',content:question,hide:!!opts.hide});state.aiMessages.push({role:'assistant',content:''});state.aiGenerating=true;state.aiStopRequested=false;if(state.aiBackend==='webllm')state.aiStatus='generating';renderContent();const answer=state.aiMessages.at(-1);try{if(state.aiBackend==='ollama')await aiOllamaChat(question,answer);else if(state.aiBackend==='groq')await aiGroqChat(question,answer);else if(state.aiBackend==='gemini')await aiGeminiChat(question,answer);else await aiWebLLMChat(question,answer)}catch(error){if(!answer.content||String(answer.content).startsWith('⏳'))answer.content=state.aiStopRequested?'Ответ остановлен пользователем.':state.aiBackend==='ollama'?'Не удалось получить ответ от Ollama. '+aiOllamaError(error):state.aiBackend==='gemini'?'Не удалось получить ответ от Google Gemini. '+aiGeminiError(error):state.aiBackend==='groq'?'Не удалось получить ответ от Groq Cloud. '+aiGroqError(error):'Не удалось получить ответ. '+aiFriendlyError(error);if(!state.aiStopRequested)state.aiTechnicalText=String(error?.message||error||'')}finally{state.aiGenerating=false;state.aiStopRequested=false;aiOllamaAbort=null;aiGroqAbort=null;aiGeminiAbort=null;if(state.aiBackend==='webllm')state.aiStatus=aiEngine?'ready':'error';aiFinishActions(answer);aiPersistChat();renderContent()}}
async function aiSend(fromPanel=false){const input=fromPanel?$('#aiPanelQuestion'):$('#aiQuestion');if(!input)return;const question=String(input.value||'').trim();if(!question)return toast('Напишите вопрос');if(state.aiGenerating)return;const err=aiEngineReady();if(err)return toast(err);await aiRunTurn(question)}
async function aiWebLLMChat(question,answer){const context=aiBuildContext(question),recent=state.aiMessages.slice(0,-2).slice(-2).map(m=>`${m.role==='user'?'Пользователь':'Помощник'}: ${aiClip(m.content,m.role==='assistant'?1800:500)}`).join('\n'),userText=`${recent?`ПОСЛЕДНИЙ ОБМЕН ДЛЯ СВЯЗНОСТИ:\n${recent}\n\n`:''}ВОПРОС ПОЛЬЗОВАТЕЛЯ:\n${question}\n\nЛОКАЛЬНЫЙ КОНТЕКСТ:\n${context}`,convo=[{role:'system',content:aiSystemPrompt()},{role:'user',content:userText}];let rounds=0,allRaw='';for(;;){const stream=await aiEngine.chat.completions.create({stream:true,stream_options:{include_usage:true},messages:convo,temperature:.25,top_p:.85,max_tokens:aiNP(800),extra_body:{enable_thinking:false}});let raw='';for await(const chunk of stream){raw+=chunk.choices?.[0]?.delta?.content||'';answer.content=aiVisibleText(aiStripToolRequests(allRaw+raw));aiRenderMessages()}allRaw+=raw;const req=(rounds<3&&!state.aiStopRequested)?aiParseToolRequest(raw):null;if(!req)break;const tool=String(req.tool||''),note=aiToolNote(req),result=aiRunTool(req);rounds++;answer.toolCalls=[...(answer.toolCalls||[]),{tool,note}];answer.content=aiVisibleText(aiStripToolRequests(allRaw))||'🔎 Запрашиваю данные у каталога…';aiRenderMessages();convo.push({role:'assistant',content:raw},{role:'user',content:`ДАННЫЕ ИНСТРУМЕНТА ${tool}:\n${aiClip(result,3500)}\n\nПРОДОЛЖАЙ ОТВЕТ ПОЛЬЗОВАТЕЛЮ с места остановки, не повторяя уже написанное. ${rounds<3?'Если и этих данных не хватает — сделай ещё один ЗАПРОС ДАННЫХ.':'Лимит запросов данных исчерпан — отвечай имеющемуся.'}`})}if(!answer.content)answer.content=state.aiStopRequested?'Ответ остановлен пользователем.':'Модель не сформировала видимый ответ. Попробуйте задать вопрос короче.'}
async function aiRegenerate(){if(state.aiGenerating)return;const err=aiEngineReady();if(err)return toast(err);while(state.aiMessages.length&&state.aiMessages.at(-1).hide)state.aiMessages.pop();if(state.aiMessages.length&&state.aiMessages.at(-1).role==='assistant')state.aiMessages.pop();let question='';for(let i=state.aiMessages.length-1;i>=0;i--){if(state.aiMessages[i].role==='user'&&!state.aiMessages[i].hide){question=String(state.aiMessages[i].content||'');break}}if(!question)return toast('Не найден вопрос для перегенерации');await aiRunTurn(question,{noUser:true})}
async function aiContinue(){if(state.aiGenerating)return;const err=aiEngineReady();if(err)return toast(err);const last=[...state.aiMessages].reverse().find(m=>m.role==='assistant'&&!m.hide&&m.content);if(!last)return toast('Нечего продолжать');await aiRunTurn('Продолжи предыдущий ответ с места остановки, не повторяя уже сказанное.',{hide:true})}
function aiStop(){if(!state.aiGenerating)return;state.aiStopRequested=true;if(state.aiBackend==='gemini'){if(aiGeminiAbort)aiGeminiAbort.abort();toast('Останавливаю ответ');return}if(state.aiBackend==='groq'){if(aiGroqAbort)aiGroqAbort.abort();toast('Останавливаю ответ');return}if(state.aiBackend==='ollama'){if(aiOllamaAbort)aiOllamaAbort.abort();toast('Останавливаю ответ');return}if(!aiEngine)return;aiEngine.interruptGenerate();toast('Останавливаю ответ')}
async function aiClearChat(){if(state.aiGenerating)return;state.aiMessages=[];aiPersistChat();try{await aiEngine?.resetChat()}catch(e){}renderContent()}
function aiSettingsBlock(usingOllama){const p=state.aiProfile;return `<div class="dev" style="margin-top:14px">НАСТРОЙКИ ОТВЕТОВ ИИ</div><div class="form-grid" style="margin-top:8px"><div class="field"><label>Длина ответа</label><select id="aiLength"><option value="auto" ${state.aiLength==='auto'?'selected':''}>Авто · ИИ сам решает</option><option value="short" ${state.aiLength==='short'?'selected':''}>Кратко (60–150 слов)</option><option value="normal" ${state.aiLength==='normal'?'selected':''}>Обычно (250–500 слов)</option><option value="detailed" ${state.aiLength==='detailed'?'selected':''}>Детально (500–900 слов)</option></select></div>${usingOllama?`<div class="field"><label>Размер контекста</label><select id="aiCtx"><option value="8192" ${state.aiCtx===8192?'selected':''}>8192 · быстрее</option><option value="16384" ${state.aiCtx===16384?'selected':''}>16384 · точнее, медленнее</option></select></div>`:''}<div class="field full" style="display:flex;align-items:center;gap:8px"><input type="checkbox" id="aiFreeMode" ${state.aiFreeMode?'checked':''} style="width:auto"><label for="aiFreeMode" style="margin:0">Свободный режим — обсуждать плагины вне каталога (с пометкой)</label></div></div><details style="margin-top:10px"><summary>Профиль пользователя (учитывается в ответах)</summary><div class="form-grid" style="margin-top:8px"><div class="field"><label>DAW</label><input id="aiProfileDaw" value="${esc(p.daw)}" placeholder="Reaper, Cubase…"></div><div class="field"><label>Жанры / стили</label><input id="aiProfileGenre" value="${esc(p.genre)}" placeholder="рок, электроника…"></div><div class="field"><label>Уровень</label><select id="aiProfileLevel"><option value="" ${!p.level?'selected':''}>не указан</option><option value="новичок" ${p.level==='новичок'?'selected':''}>новичок</option><option value="продвинутый" ${p.level==='продвинутый'?'selected':''}>продвинутый</option><option value="профи" ${p.level==='профи'?'selected':''}>профи</option></select></div><div class="field full"><label>Предпочтения и вкусы</label><input id="aiProfilePrefs" value="${esc(p.prefs)}" placeholder="люблю аналоговый звук, не люблю подписки…"></div></div></details><details style="margin-top:10px"><summary>Память ИИ между сессиями</summary><p class="muted" style="margin:8px 0 0">ИИ сам предлагает записывать сюда факты о вас (действие «Записать в память»). Данные хранятся только на этом компьютере; всё можно редактировать и стереть.</p><textarea id="aiMemoryTA" rows="4" style="margin-top:8px" placeholder="Например: работаю в Reaper, собираю вокальную цепочку…">${esc(state.aiMemory)}</textarea></details><details style="margin-top:10px"><summary>Системный промпт (продвинутым)</summary><p class="muted" style="margin-top:8px">Свой промпт полностью заменяет штатный: настройки длины и свободного режима при этом действовать перестанут. «Вернуть штатный» всё восстановит.</p><textarea id="aiPromptTA" rows="8" style="margin-top:6px">${esc(state.aiPromptOverride||aiSystemPrompt())}</textarea><div class="toolbar" style="margin-top:8px"><button class="ghost" id="aiPromptSave">Сохранить свой промпт</button><button class="ghost" id="aiPromptReset" ${state.aiPromptOverride?'':'disabled'}>Вернуть штатный</button></div>${state.aiPromptOverride?'<p class="muted">Сейчас действует ваш вариант промпта.</p>':''}</details>`}
function aiView(){const env=aiEnvironment(),usingOllama=state.aiBackend==='ollama',usingGroq=state.aiBackend==='groq',usingGemini=state.aiBackend==='gemini',effective=usingGemini?(state.aiGeminiKey?'ready':'idle'):usingGroq?(state.aiGroqKey?'ready':'idle'):usingOllama?(state.aiOllamaOnline&&state.aiOllamaModel?'ready':'idle'):env.ok?state.aiStatus:'unavailable',meta=aiStatusMeta(effective),source=state.builderSource||state.builder.find(x=>x.source)?.source||'не выбран',quick=[...(state.builder.length?['Разбери мою цепочку как врач: что лишнее, чего не хватает?']:[]),'Объясни мою текущую цепочку и отметь необязательные этапы.','Проверь порядок и routing текущей цепочки.','Дай безопасные стартовые настройки для текущей цепочки.','Какие плагины из каталога подойдут для '+(source==='не выбран'?'Lead Vocal':source)+'?','Составь минимальную цепочку для '+(source==='не выбран'?'Lead Vocal':source)+'.','Покажи все эквалайзеры каталога.'];return `<div class="section-head"><div><div class="badges">${usingGemini?'<span class="badge unique">ОБЛАЧНЫЙ ДВИЖОК</span><span class="badge main">GOOGLE GEMINI · БЕСПЛАТНЫЙ ТАРИФ</span><span class="badge">КЛЮЧ AQ.</span>':usingGroq?'<span class="badge unique">ОБЛАЧНЫЙ ДВИЖОК</span><span class="badge main">GROQ · БЕСПЛАТНЫЙ ТАРИФ</span><span class="badge">НУЖЕН API-КЛЮЧ</span>':'<span class="badge unique">ЛОКАЛЬНО</span><span class="badge main">БЕЗ API И СЕРВЕРА</span><span class="badge">ОПЦИОНАЛЬНО</span>'}</div><h2>ИИ-помощник</h2><p>${usingGemini?'Облачный ИИ Google Gemini объясняет данные каталога и текущую цепочку; ответы быстрее и умнее локального. Проверенные правила программы остаются главными.':usingGroq?'Облачный ИИ Groq объясняет данные каталога и текущую цепочку; ответы быстрее и умнее локального. Проверенные правила программы остаются главными.':'Локальный ИИ объясняет данные каталога и текущую цепочку. Проверенные правила программы остаются главными.'}</p></div></div><div class="ai-layout"><aside class="panel ai-model-card"><div class="dev">РЕЖИМ РАБОТЫ ИИ</div><div class="field full"><label>Движок локального ИИ</label><select id="aiBackend"><option value="webllm" ${(!usingOllama&&!usingGroq&&!usingGemini)?'selected':''}>Встроенный Qwen3.5 2B · WebLLM</option><option value="ollama" ${usingOllama?'selected':''}>Ollama на этом компьютере</option><option value="groq" ${usingGroq?'selected':''}>Groq Cloud · быстрый облачный, бесплатный тариф</option><option value="gemini" ${usingGemini?'selected':''}>Google Gemini · бесплатный тариф, ключ AQ.</option></select></div>${usingGemini?aiGeminiPanelHTML():""}${usingGroq?`<div class="dev" style="margin-top:12px">GROQ CLOUD · ОБЛАЧНЫЙ ДВИЖОК</div><h3 class="ai-model-name">${esc(state.aiGroqModel||'Не выбрана')}</h3><div class="badges"><span class="badge">Groq API</span><span class="badge">api.groq.com</span><span class="badge">${state.aiGroqOnline?'ключ принят':'ключ не проверен'}</span></div><div class="ai-status-line"><span id="aiStatusDot" class="ai-status-dot ${meta[1]}"></span><b id="aiStatusText">${esc(meta[0])}</b></div><div class="form-grid" style="margin-top:10px"><div class="field full"><label>API-ключ Groq — бесплатно на console.groq.com/keys</label><input id="aiGroqKey" type="password" value="${esc(state.aiGroqKey)}" placeholder="gsk_…" autocomplete="off"></div><div class="field full"><label>Модель</label><select id="aiGroqModel">${state.aiGroqModels.map(m=>`<option value="${esc(m)}" ${m===state.aiGroqModel?'selected':''}>${esc(m)}</option>`).join('')||'<option value="">Сначала проверьте ключ</option>'}</select></div></div><div class="toolbar" style="margin-top:10px"><button class="ghost" id="aiGroqPing">Проверить ключ и получить модели</button></div><p class="muted" style="margin:8px 0 0">Бесплатный тариф Groq: без карты, 30 запросов/мин и 1000 запросов/день на модель (gpt-oss-120b, gpt-oss-20b, Qwen 27B). Если пришёл ответ про лимит токенов в минуту — подождите до минуты и повторите.</p><div class="ai-guard"><b>Приватность</b><br>Ключ хранится только на этом компьютере, но вопросы и контекст каталога отправляются на серверы Groq (США). Локальные движки (WebLLM, Ollama) ничего не отправляют — переключайтесь на них, когда это важно.</div><p id="aiProgressText" class="muted">${esc(state.aiGroqOnline?'Соединение установлено. Ответы формируются в Groq Cloud — быстро и без загрузки модели.':'Вставьте API-ключ и нажмите «Проверить ключ и получить модели».')}</p><div id="aiTechnicalText" class="ai-tech">${esc(state.aiTechnicalText)}</div>`:usingOllama?`<div class="dev" style="margin-top:12px">МОДЕЛЬ OLLAMA</div><h3 class="ai-model-name">${esc(state.aiOllamaModel||'Не выбрана')}</h3><div class="badges"><span class="badge">Ollama</span><span class="badge">${state.aiOllamaModels.length?state.aiOllamaModels.length+' установлено':'сервер не найден'}</span><span class="badge">127.0.0.1:11434</span></div><div class="ai-status-line"><span id="aiStatusDot" class="ai-status-dot ${meta[1]}"></span><b id="aiStatusText">${esc(meta[0])}</b></div><div class="form-grid" style="margin-top:10px"><div class="field full"><label>Модель</label><select id="aiOllamaModel">${state.aiOllamaModels.map(m=>`<option value="${esc(m)}" ${m===state.aiOllamaModel?'selected':''}>${esc(m)}</option>`).join('')||'<option value="">Сначала проверьте соединение</option>'}</select></div><div class="field full"><label>Адрес сервера</label><input id="aiOllamaUrl" value="${esc(state.aiOllamaUrl)}" placeholder="http://127.0.0.1:11434"></div></div><div class="toolbar" style="margin-top:10px"><button class="ghost" id="aiOllamaPing">Проверить соединение</button></div><div class="dev" style="margin-top:14px">ЗАГРУЗКА МОДЕЛИ ЧЕРЕЗ OLLAMA</div><p class="muted" style="margin:8px 0">Ollama скачает веса в своё хранилище — Plugin Navigator ничего не хранит. Рекомендации: qwen3.5:2b-q4_K_M (≈1,9 ГБ) — для видеокарт с 3 ГБ памяти; qwen3.5:4b (≈3,4 ГБ) — точнее, но требует больше памяти.</p><div class="toolbar"><button class="ghost" data-ai-pull="qwen3.5:2b-q4_K_M" ${state.aiPulling?'disabled':''}>qwen3.5:2b-q4_K_M · ≈1,9 ГБ</button><button class="ghost" data-ai-pull="qwen3.5:4b" ${state.aiPulling?'disabled':''}>qwen3.5:4b · ≈3,4 ГБ</button></div><div class="toolbar" style="margin-top:8px"><input id="aiOllamaPullName" placeholder="или имя из ollama.com/library" style="flex:1;min-width:160px" ${state.aiPulling?'disabled':''}><button class="ghost" id="aiOllamaPullBtn" ${state.aiPulling?'disabled':''}>Скачать</button></div>${state.aiPulling?`<div class="ai-progress" aria-label="Прогресс загрузки модели"><span id="aiOllamaPullBar" style="width:${Math.round((state.aiPullProgress||0)*100)}%"></span></div><p id="aiOllamaPullText" class="muted">${esc(state.aiPullStatus)}</p><div class="toolbar" style="margin-top:8px"><button class="ghost" id="aiOllamaPullStop">Остановить загрузку</button></div>`:(state.aiPullStatus?`<p class="muted">${esc(state.aiPullStatus)}</p>`:'')}<p id="aiProgressText" class="muted">${esc(state.aiOllamaOnline?'Соединение установлено. Ответы формируются локально на этом компьютере.':'Ollama не отвечает. Запустите Ollama и нажмите «Проверить соединение».')}</p><div id="aiTechnicalText" class="ai-tech">${esc(state.aiTechnicalText)}</div><div class="ai-guard"><b>Строгая защита фактов</b><br>ИИ получает только выбранные карточки, вашу текущую цепочку и результат Помощника порядка. Он не слышит аудио и не управляет DAW. Изменения цепочки применяются только после вашего подтверждения.</div>`:`<div class="dev" style="margin-top:12px">МОДЕЛЬ ВНУТРИ ФУНКЦИИ ПРИЛОЖЕНИЯ</div><h3 class="ai-model-name">${AI_MODEL_LABEL}</h3><div class="badges"><span class="badge">Q4</span><span class="badge">WebLLM ${AI_RUNTIME_VERSION}</span><span class="badge">≈1,1 ГБ</span></div><div class="ai-status-line"><span id="aiStatusDot" class="ai-status-dot ${meta[1]}"></span><b id="aiStatusText">${esc(meta[0])}</b></div><div class="ai-progress" aria-label="Прогресс загрузки модели"><span id="aiProgressBar" style="width:${Math.round((state.aiProgress||0)*100)}%"></span></div><p id="aiProgressText" class="muted">${esc(!env.ok?env.message:(state.aiError||state.aiProgressText))}</p><div id="aiTechnicalText" class="ai-tech">${esc(state.aiTechnicalText)}</div><div class="toolbar"><button class="primary" id="aiLoadModel">Проверить и запустить</button><button class="ghost" id="aiRemoveModel" ${state.aiCached?'':'hidden'}>Удалить модель</button></div><div class="ai-guard"><b>Строгая защита фактов</b><br>ИИ получает только выбранные карточки, вашу текущую цепочку и результат Помощника порядка. Он не слышит аудио и не управляет DAW. Изменения цепочки применяются только после вашего подтверждения.</div><details style="margin-top:12px"><summary>Как работает offline</summary><p class="muted">WebLLM уже встроен в Windows-приложение. Файл Qwen загружается один раз и сохраняется в WebView2 cache. После этого ответы формируются локально без API-ключа. Удалить модель можно этой же кнопкой.</p></details>`}${aiSettingsBlock(usingOllama)}</aside><section class="panel ai-chat"><div id="aiMessages" class="ai-messages" aria-live="polite">${aiMessagesHTML()}</div><div class="ai-composer"><label for="aiQuestion"><b>Ваш вопрос</b></label><textarea id="aiQuestion" maxlength="1200" placeholder="Например: объясни порядок моей вокальной цепочки…" ${state.aiGenerating?'disabled':''}></textarea><div class="ai-quick">${quick.map(q=>`<button class="ghost" data-ai-quick="${esc(q)}" ${state.aiGenerating?'disabled':''}>${esc(aiClip(q,54))}</button>`).join('')}</div><div class="toolbar"><button class="primary" id="aiSend" ${((usingGemini&&state.aiGeminiKey)||(usingGroq&&state.aiGroqKey)||(usingOllama&&state.aiOllamaOnline&&state.aiOllamaModel)||(!usingOllama&&!usingGroq&&state.aiStatus==='ready'))&&!state.aiGenerating?'':'disabled'}>Отправить</button><button class="ghost" id="aiStop" ${state.aiGenerating?'':'disabled'}>Остановить</button><button class="ghost" id="aiClearChat" ${state.aiGenerating||!state.aiMessages.length?'disabled':''}>Новый диалог</button></div><p class="muted">Ответ ИИ — практическая рекомендация, а не официальный manual. Для отправки: Ctrl + Enter.</p></div></section></div>`}
function attachAI(){if(state.view!=='ai')return;const env=aiEnvironment();if(state.aiBackend==='webllm'&&!env.ok){state.aiStatus='unavailable';state.aiError=env.message}const load=$('#aiLoadModel'),remove=$('#aiRemoveModel'),send=$('#aiSend'),stop=$('#aiStop'),clear=$('#aiClearChat'),input=$('#aiQuestion'),backend=$('#aiBackend'),omodel=$('#aiOllamaModel'),ourl=$('#aiOllamaUrl'),oping=$('#aiOllamaPing');if(load)load.onclick=aiLoadModel;if(remove)remove.onclick=aiRemoveModel;if(send)send.onclick=()=>aiSend(false);if(stop)stop.onclick=aiStop;if(clear)clear.onclick=aiClearChat;if(backend)backend.onchange=()=>{state.aiBackend=['ollama','groq','gemini'].includes(backend.value)?backend.value:'webllm';if(state.aiBackend==='groq'&&safeStore.get('pn-ai-length',null)===null)state.aiLength='auto';aiOllamaPersist();aiGroqPersist();aiGeminiPersist();if(state.aiBackend==='ollama'&&!state.aiOllamaOnline)void aiOllamaPing();else if(state.aiBackend==='groq'){if(state.aiGroqKey&&!state.aiGroqOnline)void aiGroqPing();else renderContent()}else if(state.aiBackend==='gemini'){if(state.aiGeminiKey&&!state.aiGeminiOnline)void aiGeminiPing();else renderContent()}else renderContent()};if(omodel)omodel.onchange=()=>{state.aiOllamaModel=omodel.value;aiOllamaPersist()};if(ourl)ourl.onchange=()=>{const v=String(ourl.value||'').trim();state.aiOllamaUrl=/^https?:\/\//i.test(v)?v:'http://127.0.0.1:11434'};if(oping)oping.onclick=()=>void aiOllamaPing();const gkey=$('#aiGroqKey'),gmodel=$('#aiGroqModel'),gping=$('#aiGroqPing');if(gkey)gkey.onchange=()=>{state.aiGroqKey=gkey.value.trim();state.aiGroqOnline=false;aiGroqPersist()};if(gmodel)gmodel.onchange=()=>{state.aiGroqModel=gmodel.value;aiGroqPersist()};if(gping)gping.onclick=()=>void aiGroqPing();const mkey=$('#aiGeminiKey'),mmodel=$('#aiGeminiModel'),mping=$('#aiGeminiPing'),mall=$('#aiGeminiShowAll');if(mall)mall.onchange=()=>{state.aiGeminiShowAll=mall.checked;renderContent()};$$('[data-ai-gemini-preset]').forEach(b=>b.onclick=()=>{state.aiGeminiModel=b.dataset.aiGeminiPreset;aiGeminiPersist();renderContent()});if(mkey)mkey.onchange=()=>{state.aiGeminiKey=String(mkey.value||'').trim();state.aiGeminiOnline=false;aiGeminiPersist()};if(mmodel)mmodel.onchange=()=>{state.aiGeminiModel=mmodel.value;aiGeminiPersist()};if(mping)mping.onclick=()=>void aiGeminiPing();const alen=$('#aiLength'),actx=$('#aiCtx'),afree=$('#aiFreeMode'),adaw=$('#aiProfileDaw'),agen=$('#aiProfileGenre'),alev=$('#aiProfileLevel'),apref=$('#aiProfilePrefs'),amem=$('#aiMemoryTA'),apsave=$('#aiPromptSave'),apreset=$('#aiPromptReset'),apta=$('#aiPromptTA');if(alen)alen.onchange=()=>{state.aiLength=alen.value;aiSettingsPersist()};if(actx)actx.onchange=()=>{state.aiCtx=Number(actx.value)===16384?16384:8192;aiSettingsPersist();toast('Размер контекста: '+state.aiCtx+' — применится к следующему ответу')};if(afree)afree.onchange=()=>{state.aiFreeMode=afree.checked;aiSettingsPersist()};if(adaw)adaw.onchange=()=>{state.aiProfile.daw=adaw.value.slice(0,60);aiSettingsPersist()};if(agen)agen.onchange=()=>{state.aiProfile.genre=agen.value.slice(0,120);aiSettingsPersist()};if(alev)alev.onchange=()=>{state.aiProfile.level=alev.value;aiSettingsPersist()};if(apref)apref.onchange=()=>{state.aiProfile.prefs=apref.value.slice(0,400);aiSettingsPersist()};if(amem)amem.onchange=()=>{state.aiMemory=amem.value.slice(0,4000);aiSettingsPersist()};if(apsave&&apta)apsave.onclick=()=>{const v=apta.value.trim();if(!v)return toast('Промпт пуст');state.aiPromptOverride=v;aiSettingsPersist();toast('Свой промпт сохранён');renderContent()};if(apreset)apreset.onclick=()=>{state.aiPromptOverride=null;aiSettingsPersist();toast('Штатный промпт восстановлен');renderContent()};$$('[data-ai-pull]').forEach(b=>b.onclick=()=>void aiOllamaPull(b.dataset.aiPull));const pbtn=$('#aiOllamaPullBtn'),pin=$('#aiOllamaPullName'),pstop=$('#aiOllamaPullStop');if(pbtn)pbtn.onclick=()=>void aiOllamaPull(pin?.value);if(pstop)pstop.onclick=()=>{if(aiOllamaPullAbort)aiOllamaPullAbort.abort()};if(input)input.onkeydown=e=>{if(e.key==='Enter'&&(e.ctrlKey||e.metaKey)){e.preventDefault();aiSend()}};aiUpdateDOM();if(state.aiBackend==='ollama'){if(!state.aiOllamaTried)void aiOllamaPing()}else if(state.aiBackend==='groq'){if(!state.aiGroqTried)void aiGroqPing()}else if(state.aiBackend==='gemini'){if(!state.aiGeminiTried)void aiGeminiPing()}else if(env.ok&&!aiStatusChecked&&state.aiStatus==='idle')void aiCheckStatus()}
function renderContent(){let out='';if(state.view==='dashboard')out=dashboard();else if(state.view==='ai')out=aiView();else if(state.view==='session')out=sessionView();else if(state.view==='mixorder')out=mixOrderView();else if(state.view==='wizard')out=wizardView();else if(state.view==='saved')out=savedView();else if(state.view==='guides')out=guidesView();else if(state.view==='guide')out=guideView();else if(state.view==='more')out=moreView();else if(state.view==='actions')out=actionsView();else if(['plugins','favorites'].includes(state.view))out=pluginsView();else if(state.view==='sources')out=sourcesView();else if(state.view==='families')out=familiesView();else if(state.view==='chains')out=chainsView();else if(state.view==='glossary')out=glossaryView();else if(state.view==='compare')out=compareView();else if(state.view==='builder')out=builderView();else if(state.view==='about'&&typeof aboutView==='function')out=aboutView();$('#content').innerHTML=out;document.body.classList.toggle('picker-open',!!(state.picker&&state.picker.open));attachGuideControls();attachCards();attachTerms();attachFilters();attachPicker();const showMore=$('#showMorePlugins');if(showMore)showMore.onclick=()=>{state.catalogLimit=(state.catalogLimit||24)+48;renderContent()};const ownedBtn=$('#ownedFilter');if(ownedBtn)ownedBtn.onclick=()=>{state.ownedOnly=!state.ownedOnly;renderContent()};const mAll=$('#ownedMarkAll');if(mAll)mAll.onclick=()=>{if(!confirm('Отметить все '+DB.plugins.length+' плагинов каталога как «у меня есть»?'))return;state.owned=new Set(DB.plugins.map(p=>p.name));persistOwned();renderContent();toast('Отмечены все плагины: '+DB.plugins.length)};const mFil=$('#ownedMarkFiltered');if(mFil)mFil.onclick=()=>{const names=filtered().map(p=>p.name);if(!confirm('Отметить '+names.length+' отфильтрованных плагинов как «у меня есть»?'))return;names.forEach(n=>state.owned.add(n));persistOwned();renderContent();toast('Отмечено: '+names.length)};const impB=$('#ownedImportBtn');if(impB)impB.onclick=()=>{state.ownedImportOpen=!state.ownedImportOpen;renderContent()};const iap=$('#ownedImportApply');if(iap)iap.onclick=()=>{const res=ownedApplyNames($('#ownedImportText')?.value||'');if(!res.matched.length)return toast('Совпадений с каталогом не найдено');res.matched.forEach(n=>state.owned.add(n));persistOwned();renderContent();toast('Отмечено '+res.matched.length+(res.unmatched.length?'; не распознано '+res.unmatched.length+': '+res.unmatched.slice(0,4).join(', '):''))};const irep=$('#ownedImportReplace');if(irep)irep.onclick=()=>{const res=ownedApplyNames($('#ownedImportText')?.value||'');if(!res.matched.length)return toast('Совпадений с каталогом не найдено');if(!confirm('Заменить текущую коллекцию ('+state.owned.size+') на '+res.matched.length+' распознанных плагинов?'))return;state.owned=new Set(res.matched);persistOwned();renderContent();toast('Коллекция заменена: '+res.matched.length+(res.unmatched.length?'; не распознано '+res.unmatched.length:''))};const icl=$('#ownedImportClose');if(icl)icl.onclick=()=>{state.ownedImportOpen=false;renderContent()};const iclr=$('#ownedImportClear');if(iclr)iclr.onclick=()=>{if(!state.owned.size)return toast('Коллекция уже пуста');if(!confirm('Снять все метки «у меня есть» ('+state.owned.size+')?'))return;state.owned.clear();persistOwned();renderContent();toast('Все метки сняты')};
const svb=$('#scanVstBtn');if(svb)svb.onclick=()=>{state.scanOpen=!state.scanOpen;renderContent()};const aicr=$('#aiCatalogReset');if(aicr)aicr.onclick=()=>{state.aiCatalogFilter=null;renderContent()};
const sdi=$('#scanDirInput'),spb=$('#scanPickBtn');if(spb&&sdi){spb.onclick=()=>sdi.click();sdi.onchange=()=>{const r=scanFromInput(sdi.files||[]);sdi.value='';renderContent();toast(r.added?'Найдено файлов плагинов: '+r.added+(r.skipped?'; пропущено других файлов: '+r.skipped:''):'В выбранной папке файлов плагинов не найдено')}}
const scc=$('#scanClose');if(scc)scc.onclick=()=>{state.scanOpen=false;renderContent()};
const sapb=$('#scanApplyBtn');if(sapb)sapb.onclick=()=>{const s=scanStats();if(!s.matched.length)return toast('Совпадений с каталогом не найдено');if(!confirm('Отметить '+s.matched.length+' совпавших плагинов как «у меня есть»?'))return;s.matched.forEach(n=>state.owned.add(n));persistOwned();renderContent();toast('Отмечено по скану: '+s.matched.length)};
const scpb=$('#scanCopyBtn');if(scpb)scpb.onclick=()=>{const text=scanAgentText();if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(text).then(()=>toast('Список скопирован — вставьте его ИИ-агенту в чат')).catch(()=>scanCopyFallback(text));else scanCopyFallback(text)};
const sdlb=$('#scanDlBtn');if(sdlb)sdlb.onclick=()=>{const blob=new Blob([scanAgentText()],{type:'text/plain;charset=utf-8'});const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download='plugin_navigator_scan_'+new Date().toISOString().slice(0,10)+'.txt';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),5000);toast('Файл списка сохранён')};
const sclr=$('#scanClearBtn');if(sclr)sclr.onclick=()=>{if(!state.scanFiles.length)return toast('Результаты скана уже пусты');if(!confirm('Очистить результаты скана ('+state.scanFiles.length+' файлов)?'))return;state.scanFiles=[];persistScan();renderContent();toast('Результаты скана очищены')};$$('[data-expand-chain]').forEach(b=>b.onclick=()=>{state.expandedChains.add(b.dataset.expandChain);renderContent()});$$('[data-collapse-chain]').forEach(b=>b.onclick=()=>{state.expandedChains.delete(b.dataset.collapseChain);renderContent()});$$('[data-go]').forEach(b=>b.onclick=()=>{state.view=b.dataset.go;render()});$$('[data-open-chain-plugin]').forEach(b=>b.onclick=()=>openPlugin(b.dataset.openChainPlugin));$$('[data-open-source]').forEach(b=>activate(b,()=>{state.view='plugins';state.source=b.dataset.openSource;state.action='';render()}));$$('[data-action-open]').forEach(b=>activate(b,()=>{state.view='plugins';state.action=b.dataset.actionOpen;state.source='';state.category='';state.family='';render()}));const gs=$('#glossarySearch');if(gs)gs.oninput=()=>{const v=gs.value;state.glossaryQuery=v;renderContent();const next=$('#glossarySearch');if(next){next.focus();next.setSelectionRange(v.length,v.length)}};$$('[data-family-open]').forEach(b=>activate(b,()=>{const [cat,fam]=b.dataset.familyOpen.split('||');state.view='plugins';state.category=cat;state.family=fam;render()}));const fc=$('#familyCat');if(fc)fc.onchange=()=>{state.category=fc.value;renderContent()};const cs=$('#chainSource');if(cs)cs.onchange=()=>{state.source=cs.value;renderContent()};$$('[data-chain-axis]').forEach(b=>b.onclick=()=>{state.chainAxis=b.dataset.chainAxis;renderContent()});$$('[data-load-chain]').forEach(b=>b.onclick=()=>{const c=DB.chains.find(x=>x.id===b.dataset.loadChain);if(!c?.steps?.length)return;if(!loadPresetToBuilder(c))return;state.view='builder';toast('Пресет загружен');render()});$$('[data-remove-compare]').forEach(b=>b.onclick=()=>{state.compare=state.compare.filter(x=>x!==b.dataset.removeCompare);updateCompare();renderContent()});attachWizard();attachSaved();attachSimple();attachBuilder();attachSession();attachDataTools();attachAI();if(typeof attachAbout==='function')attachAbout()}
function render(){nav();renderContent();$('#sidebar').classList.remove('open')}
function openPlugin(name){const p=DB.plugins.find(x=>x.name===name);if(!p)return;drawerReturnFocus=document.activeElement;state.detail=p;aiLogAction('Открыта карточка: '+p.name);state.tab='quick';renderDrawer();$('#drawerBack').classList.add('open');requestAnimationFrame(()=>$('#closeDrawer')?.focus())}
function officialLinksHTML(p){const o=p.official;if(!o)return'';const links=[];if(o.productPage)links.push(`<a class="ghost" target="_blank" rel="noopener noreferrer" href="${esc(o.productPage)}">Официальная страница ↗</a>`);if(o.manualHub&&o.manualHub!==o.productPage)links.push(`<a class="ghost" target="_blank" rel="noopener noreferrer" href="${esc(o.manualHub)}">Руководство / поддержка ↗</a>`);if(!o.productPage&&o.vendorSite&&o.vendorSite!==o.manualHub)links.push(`<a class="ghost" target="_blank" rel="noopener noreferrer" href="${esc(o.vendorSite)}">Каталог производителя ↗</a>`);return links.join('')}
function detailTabs(){const tabs=['quick:Быстро','settings:Настройки','controls:Controls','deep:Подробнее'];return tabs.map(x=>{const[k,l]=x.split(':');return`<button class="tab ${state.tab===k?'active':''}" id="tab-${k}" role="tab" aria-selected="${state.tab===k}" aria-controls="pluginTabPanel" tabindex="${state.tab===k?'0':'-1'}" data-tab="${k}">${l}</button>`}).join('')}
function chainMatchBlock(p){const needle=p.name.toLocaleLowerCase('ru').split(' / ')[0],ch=DB.chains.filter(c=>c.chain.toLocaleLowerCase('ru').includes(needle)||c.alternatives.toLocaleLowerCase('ru').includes(needle));return `<div class="panel full" style="margin-top:14px"><h3>В готовых цепочках</h3>${ch.length?ch.map(c=>`<div class="recipe"><div class="badges"><span class="badge">${esc(srcRu(c.source))}</span>${c.webAudit?'<span class="badge main">WEB-AUDITED</span>':''}</div><h3>${esc(c.goal)}</h3><div class="chain-flow">${esc(c.chain)}</div><p>${esc(c.setup)}</p></div>`).join(''):'<p class="muted">Прямых упоминаний в готовых цепочках нет. Используйте семейство как замену на соответствующем этапе.</p>'}</div>`}
function analogueBlockHTML(p){return `<div class="panel full" style="margin-top:14px"><h3>Как выбирать между аналогами</h3><p class="muted">${esc(famRu(p.family))}</p>${(p.analogues||[]).length?`<div class="grid">${p.analogues.map(n=>{const x=DB.plugins.find(y=>y.name===n);return x?pluginCard(x):''}).join('')}</div>`:'<p class="muted">Аналогов в каталоге нет.</p>'}</div>`}
function renderDrawer(){const p=state.detail;if(!p)return;const pr=DB.profiles[p.familyKey],g=p.guide||{},fp=g.plain||((DB.plainFamilies||{})[p.familyKey]);const place=g.placement||pr?.position||'',route=g.routing||'',note=(p.note||'').trim();let body='';if(state.tab==='quick')body=`<div class="detail-grid">${fp?`<div class="panel full" style="border-color:rgba(50,198,212,.35)"><h3>Простым языком</h3>${g.plain?'':'<p class="muted" style="margin:0 0 8px;font-size:12px">Описание уровня семейства: общее для всех плагинов этой группы.</p>'}<p><b>Что это.</b> ${esc(fp.what)}</p>${fp.why?`<p style="margin-top:8px"><b>Зачем берут.</b> ${esc(fp.why)}</p>`:''}${fp.hear?`<p style="margin-top:8px"><b>Что услышишь.</b> ${esc(fp.hear)}</p>`:''}${fp.diff?`<p style="margin-top:8px"><b>Чем отличается от похожих.</b> ${esc(fp.diff)}</p>`:''}${(fp.controls||[]).length?`<details style="margin-top:10px"><summary style="cursor:pointer">Все ручки простым языком (${fp.controls.length})</summary><div style="display:grid;gap:10px;margin-top:10px">${fp.controls.map(c=>`<div style="border:1px solid var(--line);border-radius:10px;padding:10px;background:#101a29"><b>${controlLabel(c.name)}</b><p style="margin:6px 0 0">${esc(c.plain)}</p>${c.turn?`<p style="margin:6px 0 0;color:var(--muted)">🎧 ${esc(c.turn)}</p>`:''}${c.start?`<p style="margin:6px 0 0">▸ ${esc(c.start)}</p>`:''}${c.tooFar?`<p style="margin:6px 0 0;color:var(--red)">⚠ ${esc(c.tooFar)}</p>`:''}</div>`).join('')}</div></details>`:''}${(fp.sources||[]).length?`<p class="muted" style="margin:10px 0 0;font-size:12px">Источники: ${esc(fp.sources.join(' · '))}</p>`:''}</div>`:''}<div class="panel full"><h3>Что это и зачем</h3>${p.markers?`<div class="badges" style="margin:0 0 10px">${markerBadges(p.markers,true)}</div><p class="muted" style="margin:0 0 10px;font-size:12px">${esc(LEVEL_HINT[p.markers.level]||'')} Статус и характеры — оценка по источникам сообщества.</p>`:''}<p>${esc(g.simple||p.description)}</p><p class="muted">${esc(p.kind)}</p></div><div class="panel"><h3>Что изменится в звуке</h3><p>${esc(g.sound||g.whyChoose||p.kind)}</p></div><div class="panel"><h3>Для чего подходит</h3><p>${termify(esc((g.bestFor||[p.where]).join(' · ')))}</p></div><div class="panel"><h3>Куда ставить</h3><p>${termify(esc(place))}</p></div>${route&&route.trim()!==place.trim()?`<div class="panel"><h3>Как подключить</h3><p>${termify(esc(route))}</p></div>`:''}${note?`<div class="panel"><h3>Совет</h3><p>${termify(esc(note))}</p></div>`:''}<div class="panel full">${glossaryHTML()}</div><div class="panel full"><h3>Быстрый старт для конкретной задачи</h3>${(g.settings||[]).slice(0,1).map(guideRecipeHTML).join('')}</div><div class="panel full"><h3>Уровень детализации</h3><div class="badges"><span class="badge ${(g.controlStatus||'').includes('производ')||(g.controlStatus||'').includes('конкретн')?'main':'fast'}">${esc(statusRu(g.controlStatus||pr.status))}</span><span class="badge">ПРОВЕРЕННЫЕ СТАРТОВЫЕ ТОЧКИ</span></div></div></div>`;
else if(state.tab==='deep')body=`<div class="detail-grid"><div class="panel full"><h3>Полное практическое описание</h3><p>${esc(g.fullDescription||p.description)}</p></div><div class="panel"><h3>Почему выбрать именно его</h3><p>${esc(g.whyChoose||pr.choose)}</p></div><div class="panel"><h3>Куда ставить</h3><p>${termify(esc(place))}</p></div>${route&&route.trim()!==place.trim()?`<div class="panel"><h3>Как подключить</h3><p>${termify(esc(route))}</p></div>`:''}<div class="panel full"><h3>Применение по источникам</h3>${(g.useCases&&g.useCases.length)?'' : (p.anySource?'<p>Работает с любым источником: привязки к одному инструменту нет — ставьте на проблемную дорожку или шину. Сценарии — на вкладке «Настройки».</p>':'<p>Служебный или многоканальный инструмент: работает на шине, стеме или вне обработки дорожек. Привязки к одному источнику у него нет.</p>')}${(g.useCases||[]).map(u=>`<div class="use-case"><div class="badges"><span class="badge main">${esc(srcRu(u.source))}</span><span class="badge">${esc(taskRu(u.task))}</span><span class="badge">${esc(u.tier)}</span></div><h4>${esc(u.goal)}</h4><p><b>Почему:</b> ${esc(u.why)}</p><p><b>Как начать:</b> ${esc(u.setup)}</p><p><b>Позиция:</b> ${esc(u.position)}</p><p><b>Слушать:</b> ${esc(u.listenFor)}</p></div>`).join('')}</div><div class="panel"><h3>Практические техники</h3><ul>${(g.techniques||pr.techniques).map(x=>`<li>${esc(x)}</li>`).join('')}</ul></div><div class="panel"><h3>Когда остановиться или выбрать другое</h3><ul>${(g.notFor||pr.warnings).map(x=>`<li>${esc(x)}</li>`).join('')}</ul></div>${g.variants?.length?`<div class="panel full"><h3>Варианты внутри объединённой записи</h3>${g.variants.map(v=>`<div class="use-case"><b>${esc(v.name)}</b><p>${esc(v.note)}</p></div>`).join('')}</div>`:''}<div class="panel full"><h3>Происхождение информации</h3><div class="evidence">${(g.evidence||[{level:pr.status,text:'Точные названия ручек сверяйте с окном плагина.'}]).map(e=>`<div class="evidence-item"><b>${esc(statusRu(e.level))}</b><br>${esc(e.text)}</div>`).join('')}${p.official?`<div class="evidence-item"><b>${esc(p.official.referenceType)}</b><br>${esc(p.official.note)}<br>Проверено: ${esc(p.official.verifiedOn)}</div>`:''}</div></div></div>${chainMatchBlock(p)}${analogueBlockHTML(p)}`;
else if(state.tab==='controls')body=`<div class="notice" style="margin-bottom:14px"><b>${esc(statusRu(g.controlStatus||pr.status))}.</b> ${esc(g.controlNote||'Названия и диапазоны сверяйте с установленной версией плагина.')}</div>${g.flow?`<div class="panel" style="margin-bottom:12px"><h3>Как проходит сигнал</h3><p>${esc(g.flow)}</p>${g.sourceUrl?`<p class="muted" style="margin:8px 0 0;font-size:12px">Источник: <a href="${esc(g.sourceUrl)}" target="_blank" rel="noopener">официальная документация</a></p>`:''}</div>`:''}${(g.structure||[]).length?`<div class="panel" style="margin-bottom:12px"><h3>Из чего состоит интерфейс</h3><ul class="listen">${g.structure.map(x=>`<li><b>${esc(x.block)}.</b> ${esc(x.text)}</li>`).join('')}</ul></div>`:''}${(g.quickStart||[]).length?`<div class="panel" style="margin-bottom:12px;border-color:rgba(50,198,212,.35)"><h3>С чего начать прямо сейчас</h3><ol class="steps">${g.quickStart.map(x=>`<li><p>${esc(x)}</p></li>`).join('')}</ol></div>`:''}${(g.controls||[]).length?`<div class="panel" style="overflow:auto"><table class="control-table"><thead><tr><th>Ручка</th><th>Что делает</th><th>Что слышно</th><th>Консервативный старт</th><th>Уровень данных</th></tr></thead><tbody>${g.controls.map(c=>`<tr><td>${controlLabel(c.name)}</td><td>${esc(c.role)}</td><td>${esc(c.hear)}</td><td>${esc(c.start)}</td><td><span class="badge">${esc(statusRu(c.evidence||g.controlStatus||pr.status))}</span></td></tr>`).join('')}</tbody></table></div>`:`<div class="panel" style="overflow:auto"><h3>Ручки и стартовые значения по задачам</h3><table class="control-table"><thead><tr><th>Задача</th><th>Ручка</th><th>Стартовое значение</th><th>Где ставить</th></tr></thead><tbody>${(g.settings||[]).flatMap(rst=>(rst.values||[]).map(v=>`<tr><td>${esc(rst.title)}</td><td>${controlLabel(v.control)}</td><td>${esc(v.value)}</td><td>${esc(rst.routing||'')}</td></tr>`)).join('')}</tbody></table></div>`}${(()=>{const wf=g.workflow||(g.settings||[]).flatMap(x=>x.order||[]).slice(0,6)||[];return wf.length?`<div class="panel" style="margin-top:12px"><h3>Порядок настройки</h3><ol class="workflow-list">${wf.map(x=>`<li>${esc(x)}</li>`).join('')}</ol></div>`:''})()}${(g.mistakes||[]).length?`<div class="panel" style="margin-top:12px"><h3>Частые ошибки</h3><ul class="mistakes">${g.mistakes.map(m=>`<li><b>${esc(m.text||m)}</b>${m.fix?`<p class="fix">Как правильно: ${esc(m.fix)}</p>`:''}</li>`).join('')}</ul></div>`:''}`;
else if(state.tab==='settings')body=`<div class="notice" style="margin-bottom:14px">Это стартовые точки под конкретную задачу, а не обязательные значения. Каждая собрана по официальному описанию продукта или перенесена с проверенной модели семейства — поправьте под свой материал и проверьте на слух.</div>${(g.settings||[]).map(guideRecipeHTML).join('')}<div class="panel"><h3>Финальные проверки</h3><ul>${(g.checks||pr.warnings).map(x=>`<li>${esc(x)}</li>`).join('')}</ul></div>`;
else if(state.tab==='chains'){const ch=DB.chains.filter(c=>c.chain.toLocaleLowerCase('ru').includes(p.name.toLocaleLowerCase('ru').split(' / ')[0])||c.alternatives.toLocaleLowerCase('ru').includes(p.name.toLocaleLowerCase('ru').split(' / ')[0]));body=ch.length?ch.map(c=>`<div class="recipe"><div class="badges"><span class="badge">${esc(srcRu(c.source))}</span>${c.webAudit?'<span class="badge main">WEB-AUDITED</span>':''}</div><h3>${esc(c.goal)}</h3><div class="chain-flow">${esc(c.chain)}</div><p>${esc(c.setup)}</p></div>`).join(''):'<div class="empty">Прямых упоминаний в готовых цепочках нет. Используйте семейство как замену на соответствующем этапе.</div>'}
else body=`<div class="section-head"><div><h3>Как выбирать между аналогами</h3><p>${esc(famRu(p.family))}</p></div></div>${(g.comparisons||[]).map(c=>`<div class="use-case"><h4>${esc(p.name)} ↔ ${esc(c.name)}</h4><p>${esc(c.chooseCurrent)}</p><p class="muted">${esc(c.chooseAlternative)}</p></div>`).join('')}<div class="section-head"><div><h3>Плагины того же семейства</h3></div></div><div class="grid">${p.analogues.map(n=>pluginCard(DB.plugins.find(x=>x.name===n))).join('')}</div>`;
$('#drawer').innerHTML=`<div class="drawer-head"><div class="drawer-title"><div><div class="dev">${esc(p.developer)}</div><h2>${esc(p.name)}</h2><div class="badges"><span class="badge ${badgePriority(p.priority)}">${esc(p.priority)}</span><span class="badge">${esc(catLabel(p.category))}</span><span class="badge">${esc(famRu(p.family))}</span>${state.owned.has(p.name)?'<span class="badge main">У МЕНЯ ЕСТЬ</span>':''}</div></div><button class="close" id="closeDrawer" aria-label="Закрыть карточку" title="Закрыть">×</button></div><div class="tabs" role="tablist" aria-label="Разделы карточки">${detailTabs()}</div></div><div class="drawer-body" id="pluginTabPanel" role="tabpanel" aria-labelledby="tab-${state.tab}">${body}<div class="panel" style="margin-top:14px"><h3>Личная заметка</h3><textarea class="note-area" id="pluginNote" placeholder="Любимые настройки, удачные цепочки, замечания…">${esc(state.notes[p.name]||'')}</textarea><div class="toolbar"><button class="${state.owned.has(p.name)?'main':'ghost'}" id="toggleOwned">${state.owned.has(p.name)?'✓ У меня есть':'Отметить «у меня есть»'}</button><button class="primary" id="saveNote">Сохранить</button><button class="ghost" id="drawerFav">${state.favorites.has(p.name)?'★ В избранном':'☆ В избранное'}</button><button class="ghost" id="addCompare">＋ Сравнить</button>${p.standalone?'<span class="badge monitor">Standalone utility — не добавляется в цепь</span>':'<button class="ghost" id="addBuilder">＋ В цепь</button>'}${officialLinksHTML(p)}</div></div></div>`;$('#closeDrawer').onclick=closeDrawer;$$('[data-tab]').forEach((b,i,tabs)=>{const open=()=>{state.tab=b.dataset.tab;renderDrawer();requestAnimationFrame(()=>$('#tab-'+state.tab)?.focus())};b.onclick=open;b.onkeydown=e=>{let next;if(e.key==='ArrowRight')next=(i+1)%tabs.length;else if(e.key==='ArrowLeft')next=(i-1+tabs.length)%tabs.length;else if(e.key==='Home')next=0;else if(e.key==='End')next=tabs.length-1;else return;e.preventDefault();state.tab=tabs[next].dataset.tab;renderDrawer();requestAnimationFrame(()=>$('#tab-'+state.tab)?.focus())}});$('#toggleOwned').onclick=()=>{if(state.owned.has(p.name))state.owned.delete(p.name);else state.owned.add(p.name);persistOwned();renderDrawer();renderContent();toast(state.owned.has(p.name)?'Добавлено в «Мои плагины»':'Метка снята')};$('#saveNote').onclick=()=>{state.notes[p.name]=$('#pluginNote').value;safeStore.set('pn-notes',state.notes);toast('Заметка сохранена')};$('#drawerFav').onclick=()=>{toggleFav(p.name);renderDrawer()};$('#addCompare').onclick=()=>addCompare(p.name);const addToBuilder=$('#addBuilder');if(addToBuilder)addToBuilder.onclick=()=>{if(state.builder.some(x=>x.name===p.name)&&!confirm('Этот плагин уже есть в цепи. Добавить второй экземпляр?'))return;const u=p.uses.find(x=>!state.builderSource||x.source===state.builderSource)||p.uses[0]||{};const task=state.builderTask||u.task||'';state.builder.push(hydrateStepMeta({uid:uid(),name:p.name,source:state.builderSource||u.source||'',task,lane:defaultLane(p.name,task),bus:'',settings:''}));persistBuilder();toast('Добавлено в цепь')};attachCards();attachTerms()}
function guideRecipeHTML(r){return`<div class="recipe"><div class="setting-meta"><span class="badge main">${esc(srcRu(r.source))}</span><span class="badge">${esc(taskRu(r.task||''))}</span><span class="badge ${(r.status||'').includes('пресет')?'main':'fast'}">${esc(statusRu(r.status||'Curated'))}</span></div><h3>${esc(titleRu(r.title))}</h3><p>${esc(r.goal||'')}</p><div class="notice"><b>Как подключить:</b> ${termify(esc(r.routing||''))}</div><table>${(r.values||[]).map(v=>`<tr><td>${controlLabel(v.control)}</td><td>${esc(v.value)}</td></tr>`).join('')}</table>${r.settingsText?`<p><b>Исходная заметка:</b> ${esc(r.settingsText)}</p>`:''}${r.why?`<p class="muted"><b>Зачем:</b> ${esc(r.why)}</p>`:''}${((r.order||[]).length||r.listenFor||r.stopWhen)?`<details><summary>Порядок настройки и контроль</summary>${(r.order||[]).length?`<ol>${r.order.map(x=>`<li>${esc(x)}</li>`).join('')}</ol>`:''}${r.listenFor?`<p><b>Слушать:</b> ${esc(r.listenFor)}</p>`:''}${r.stopWhen?`<p><b>Остановиться, если:</b> ${esc(r.stopWhen)}</p>`:''}</details>`:''}</div>`}
function recipeHTML(r){return`<div class="recipe"><div class="dev">${esc(srcRu(r.source))}</div><h3>${esc(titleRu(r.title))}</h3><table>${r.values.map(v=>`<tr><td>${controlLabel(v.control)}</td><td>${esc(v.value)}</td></tr>`).join('')}</table><p class="muted">${esc(r.why)}</p></div>`}
function closeDrawer(){state.detail=null;$('#drawerBack').classList.remove('open');const back=drawerReturnFocus;drawerReturnFocus=null;requestAnimationFrame(()=>back?.focus?.())}
function trapDrawerFocus(e){if(e.key!=='Tab'||!$('#drawerBack').classList.contains('open'))return;const focusable=$$('#drawer button,#drawer a[href],#drawer input,#drawer select,#drawer textarea,#drawer summary,[tabindex]:not([tabindex="-1"])').filter(x=>!x.disabled),first=focusable[0],last=focusable.at(-1);if(!first)return;if(e.shiftKey&&document.activeElement===first){e.preventDefault();last.focus()}else if(!e.shiftKey&&document.activeElement===last){e.preventDefault();first.focus()}}
function addCompare(n){if(state.compare.includes(n)){toast('Уже выбрано');return}if(state.compare.length>=4){toast('Максимум 4');return}state.compare.push(n);updateCompare();toast('Добавлено к сравнению')}
function updateCompare(){$('#compareDock').classList.toggle('open',state.compare.length>0);$('#compareList').innerHTML=state.compare.map(n=>`<span class="compare-pill">${esc(n)}</span>`).join('')}
function uid(){return crypto.randomUUID?crypto.randomUUID():Date.now()+'-'+Math.random()}
function resetCatalogLimit(){state.catalogLimit=24}
function persistBuilder(){safeStore.set('pn-builder',state.builder);safeStore.set('pn-builder-context',{source:state.builderSource||'',preset:state.builderPreset||''})}
function confirmReplaceBuilder(){return !state.builder.length||confirm('Текущая цепочка будет заменена. Продолжить?')}
function saveCurrentChain(){if(!state.builder.length)return toast('Цепочка пуста');const suggested=(state.builderSource||'Моя цепочка')+' '+new Date().toLocaleDateString('ru'),name=prompt('Название цепочки',suggested);if(!name)return;state.savedChains.unshift({id:uid(),name,source:state.builderSource||state.builder.find(x=>x.source)?.source||'',builder:JSON.parse(JSON.stringify(state.builder)),created:new Date().toISOString()});safeStore.set('pn-saved-chains',state.savedChains);aiLogAction('Сохранена цепочка: '+name);toast('Цепочка сохранена')}
function applyWizardSwaps(){const c=DB.chains.find(x=>x.id===state.wizardPreset);if(!c||!loadPresetToBuilder(c))return false;Object.entries(state.wizardSwaps||{}).forEach(([idx,name])=>{const i=+idx;if(!state.builder[i]||!name||state.builder[i].name===name)return;const old=state.builder[i];state.builder[i]=hydrateStepMeta({...old,name,lane:defaultLane(name,old.task),bus:old.lane==='send'?(old.bus||''):'',settings:'',sidechain:null,swappedFrom:old.swappedFrom||old.name})});persistBuilder();return true}
function attachWizard(){$$('[data-wizard-group]').forEach(b=>b.onclick=()=>{state.wizardGroup=b.dataset.wizardGroup;state.wizardStep=2;renderContent()});$$('[data-wizard-source]').forEach(b=>b.onclick=()=>{state.wizardSource=b.dataset.wizardSource;state.wizardStep=3;renderContent()});$$('[data-wizard-preset]').forEach(b=>b.onclick=()=>{state.wizardPreset=b.dataset.wizardPreset;state.wizardSwaps={};state.wizardStep=4;renderContent()});$$('[data-wizard-back]').forEach(b=>b.onclick=()=>{state.wizardStep=+b.dataset.wizardBack;if(state.wizardStep<4)state.wizardSwaps={};renderContent()});const use=$('#wizardUse');if(use)use.onclick=()=>{if(!DB.chains.find(c=>c.id===state.wizardPreset))return;if(!applyWizardSwaps())return;state.view='builder';toast('Цепочка загружена');render()};const ex=$('#wizardExpert');if(ex)ex.onclick=()=>{if(DB.chains.find(c=>c.id===state.wizardPreset)&&!applyWizardSwaps())return;state.view='builder';render()}}
function attachSimple(){const save=$('#saveBuilder');$$('[data-stage-toggle]').forEach(b=>b.onclick=()=>{const i=+b.dataset.stageToggle;state.builderStageOpen=builderOpenStage()===i?-1:i;renderContent()});$$('[data-stage-jump]').forEach(b=>b.onclick=()=>{const i=+b.dataset.stageJump;state.builderStageOpen=i;renderContent();requestAnimationFrame(()=>{const el=$('#bstage-'+i);if(el&&el.scrollIntoView)el.scrollIntoView({behavior:'smooth',block:'center'})})});if(save)save.onclick=saveCurrentChain;for(const w of[$('#simpleToWizard'),$('#emptyWizard')])if(w)w.onclick=()=>{state.view='wizard';state.wizardStep=1;render()};const needSource=()=>{const sel=$('#skeletonSource');if(sel){sel.focus();if(sel.scrollIntoView)sel.scrollIntoView({behavior:'smooth',block:'center'});toast('Сначала выберите инструмент — тогда появятся этапы');return true}return false};const es=$('#emptyScratch');if(es)es.onclick=()=>{if(!state.builderSource&&!state.builder.length&&needSource())return;state.simpleAddOpen=true;openPicker('add')};const sat=$('#simpleAddToggle');if(sat)sat.onclick=()=>{state.simpleAddOpen=true;openPicker('add')};const sac=$('#simpleAddClose');if(sac)sac.onclick=()=>{state.simpleAddOpen=false;state.picker=pickerDefault();renderContent()};$$('[data-simple-open]').forEach(b=>b.onclick=()=>openPlugin(b.dataset.simpleOpen));$$('[data-simple-remove]').forEach(b=>b.onclick=()=>{if(!confirm('Удалить этот плагин из цепочки?'))return;state.builder.splice(+b.dataset.simpleRemove,1);persistBuilder();renderContent()});}
function attachSaved(){$$('[data-load-saved]').forEach(b=>b.onclick=()=>{const c=state.savedChains.find(x=>x.id===b.dataset.loadSaved);if(!c||!confirmReplaceBuilder())return;state.builder=JSON.parse(JSON.stringify(c.builder)).map(x=>({...x,uid:uid()}));state.builderSource=c.source||'';persistBuilder();state.view='builder';toast('Цепочка загружена');render()});$$('[data-delete-saved]').forEach(b=>b.onclick=()=>{if(!confirm('Удалить сохранённую цепочку?'))return;state.savedChains=state.savedChains.filter(x=>x.id!==b.dataset.deleteSaved);safeStore.set('pn-saved-chains',state.savedChains);renderContent()});$$('[data-rename-saved]').forEach(b=>b.onclick=()=>{const c=state.savedChains.find(x=>x.id===b.dataset.renameSaved);if(!c)return;const n=prompt('Новое название',c.name);if(!n)return;c.name=n;safeStore.set('pn-saved-chains',state.savedChains);renderContent()});$$('[data-duplicate-saved]').forEach(b=>b.onclick=()=>{const c=state.savedChains.find(x=>x.id===b.dataset.duplicateSaved);if(!c)return;const copy={...JSON.parse(JSON.stringify(c)),id:uid(),name:c.name+' — копия',created:new Date().toISOString(),builder:c.builder.map(x=>({...x,uid:uid()}))};state.savedChains.unshift(copy);safeStore.set('pn-saved-chains',state.savedChains);renderContent()});$$('[data-export-saved]').forEach(b=>b.onclick=()=>{const c=state.savedChains.find(x=>x.id===b.dataset.exportSaved);if(!c)return;const blob=new Blob([JSON.stringify({schema:'plugin-navigator-chain',schemaVersion:USER_DATA_SCHEMA,appVersion:DB.version,chain:c},null,2)],{type:'application/json'}),a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download='plugin-chain-'+c.name.replace(/[^a-zа-я0-9]+/gi,'-')+'.json';a.click();URL.revokeObjectURL(a.href);toast('Цепочка экспортирована')})}
function attachBuilder(){const skelSrc=$('#skeletonSource');if(skelSrc)skelSrc.onchange=()=>{state.builderSource=skelSrc.value;state.builderPreset='';state.picker=null;state.builderStageOpen=-1;persistBuilder();renderContent()};$$('[data-skeleton-variant]').forEach(b=>b.onclick=()=>{state.skeletonVariant=b.dataset.skeletonVariant;state.builderStageOpen=-1;safeStore.set('pn-skeleton-variant',state.skeletonVariant);renderContent()});$$('[data-skeleton-add]').forEach(b=>b.onclick=()=>{const cur=skeletonCurrent(state.builderSource),st=cur&&cur.stages[+b.dataset.skeletonAdd];if(!st)return;openPicker('add',-1,st.task)});$$('[data-skeleton-why]').forEach(b=>b.onclick=()=>{state.skeletonWhy=!state.skeletonWhy;renderContent();if(state.skeletonWhy)requestAnimationFrame(()=>{const el=$('#planWhy');if(el&&el.scrollIntoView)el.scrollIntoView({behavior:'smooth',block:'start'})})});const skelClear=$('[data-skeleton-clear]');if(skelClear)skelClear.onclick=()=>{if(!confirm('Очистить текущую цепочку и начать по пустому шаблону?'))return;state.builder=[];state.builderPreset='';persistBuilder();renderContent()};const bpre=$('#builderPreset');const sort=$('#sortBuilder')||$('#simpleSortBuilder'),explain=$('#explainOrder')||$('#simpleExplainOrder'),orderDetails=$('#orderAssistant');if(orderDetails)orderDetails.ontoggle=()=>{state.orderHelpOpen=orderDetails.open;const b=$('#simpleExplainOrder')||$('#explainOrder');if(b){b.textContent=orderDetails.open?'Скрыть объяснение порядка':'Почему такой порядок';b.classList.toggle('main',orderDetails.open);b.setAttribute('aria-expanded',orderDetails.open?'true':'false')}};if(sort)sort.onclick=()=>autoOrderBuilder();if(explain)explain.onclick=()=>{state.orderHelpOpen=!state.orderHelpOpen;renderContent();if(state.orderHelpOpen)requestAnimationFrame(()=>{const el=$('#orderAssistant');if(el){el.open=true;if(el.scrollIntoView)el.scrollIntoView({behavior:'smooth',block:'center'})}})};if(bpre)bpre.onchange=()=>{state.builderPreset=bpre.value;persistBuilder();const lp=$('#loadBuilderPreset');if(lp)lp.disabled=!DB.chains.some(c=>c.id===state.builderPreset&&c.quickPreset)};const loadPre=$('#loadBuilderPreset');if(loadPre)loadPre.onclick=()=>{const preset=DB.chains.find(c=>c.id===state.builderPreset&&c.quickPreset);if(!preset)return;if(!loadPresetToBuilder(preset))return;toast('Пресет загружен');renderContent()};$$('[data-open-builder-plugin]').forEach(b=>b.onclick=()=>openPlugin(b.dataset.openBuilderPlugin));$$('[data-stage-index]').forEach(s=>s.onchange=()=>{const i=+s.dataset.stageIndex,entry=state.builder[i],cands=candidatePlugins(entry.source,s.value);entry.task=s.value;if(!cands.some(p=>p.name===entry.name)&&cands[0])entry.name=cands[0].name;entry.lane=defaultLane(entry.name,entry.task);entry.bus='';entry.settings='';entry.sidechain=null;state.builder[i]=hydrateStepMeta(entry);persistBuilder();renderContent()});$$('[data-lane-index]').forEach(s=>s.onchange=()=>{const i=+s.dataset.laneIndex;state.builder[i]={...state.builder[i],lane:s.value};persistBuilder();renderContent()});$$('[data-source-index]').forEach(s=>s.onchange=()=>{const i=+s.dataset.sourceIndex,entry=state.builder[i];entry.source=s.value;state.builder[i]=hydrateStepMeta(entry);persistBuilder();renderContent()});$$('[data-bus-index]').forEach(x=>x.onchange=()=>{state.builder[+x.dataset.busIndex].bus=x.value;persistBuilder()});$$('[data-add-sidechain]').forEach(b=>b.onclick=()=>{const i=+b.dataset.addSidechain;state.builder[i].sidechain={source:'Бочка / Kick',target:state.builder[i].source||'',keyInput:'External Sidechain',frequencyRange:'Broadband',note:''};persistBuilder();renderContent()});$$('[data-sc-source]').forEach(x=>x.onchange=()=>{state.builder[+x.dataset.scSource].sidechain.source=x.value;persistBuilder()});$$('[data-sc-target]').forEach(x=>x.onchange=()=>{state.builder[+x.dataset.scTarget].sidechain.target=x.value;persistBuilder()});$$('[data-sc-key]').forEach(x=>x.onchange=()=>{state.builder[+x.dataset.scKey].sidechain.keyInput=x.value;persistBuilder()});$$('[data-sc-range]').forEach(x=>x.onchange=()=>{state.builder[+x.dataset.scRange].sidechain.frequencyRange=x.value;persistBuilder()});$$('[data-move]').forEach(b=>b.onclick=()=>{let[i,d]=b.dataset.move.split(',').map(Number),lane=state.builder[i]?.lane,indices=state.builder.map((x,j)=>x.lane===lane?j:-1).filter(j=>j>=0),pos=indices.indexOf(i),j=indices[pos+d];if(j===undefined)return;[state.builder[i],state.builder[j]]=[state.builder[j],state.builder[i]];persistBuilder();renderContent()});$$('[data-del-step]').forEach(b=>b.onclick=()=>{if(!confirm('Удалить этот плагин из цепочки?'))return;state.builder.splice(+b.dataset.delStep,1);persistBuilder();renderContent()});const auto=$('#autoBuilder');if(auto)auto.onclick=()=>{if(!state.builderSource)return toast('Сначала выберите источник');const preset=DB.chains.find(c=>c.source===state.builderSource&&c.verified&&c.goal.toLocaleLowerCase('ru').includes('минималь'));if(!preset)return toast('Для источника нет проверенного минимального preset');if(!loadPresetToBuilder(preset))return;toast('Проверенная минимальная цепь загружена');renderContent()};const cb=$('#clearBuilder');if(cb)cb.onclick=()=>{if(state.builder.length&&!confirm('Очистить всю текущую цепочку?'))return;state.builder=[];state.builderPreset='';persistBuilder();renderContent()};const cp=$('#copyBuilder');if(cp)cp.onclick=()=>{const text=['source','insert','send','monitor'].map(l=>{const names=state.builder.filter(x=>x.lane===l).map(x=>instanceLabel(x));return names.length?laneMeta[l].title+': '+names.join(' → '):''}).filter(Boolean).join('\n');navigator.clipboard?.writeText(text).then(()=>toast('Цепочка скопирована')).catch(()=>toast('Копирование недоступно'))};const ex=$('#exportData');if(ex)ex.onclick=exportUserData;bindImportControl('importData','importFile')}
function exportUserData(){const data={schema:'plugin-navigator-user-data',schemaVersion:USER_DATA_SCHEMA,appVersion:DB.version,builderContext:{source:state.builderSource||'',preset:state.builderPreset||''},favorites:[...state.favorites],owned:[...state.owned],notes:state.notes,builder:state.builder,savedChains:state.savedChains,sessionChecks:state.sessionChecks,sessionLead:state.sessionLead,sessionBpm:state.sessionBpm,panStyle:state.panStyle,panView:state.panView,panGtr:state.panGtr,panHideOff:state.panHideOff,imagerMode:state.imagerMode,aiBackend:state.aiBackend,aiOllamaModel:state.aiOllamaModel,exported:new Date().toISOString()};const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([JSON.stringify(data,null,2)],{type:'application/json'}));a.download='plugin-navigator-user-data-v'+DB.version+'.json';a.click();URL.revokeObjectURL(a.href);toast('Резервная копия сохранена')}
function applyImportedData(raw){const outer=asRecord(raw),inner=asRecord(outer.data),d=Object.keys(inner).length?inner:outer,has=k=>Object.prototype.hasOwnProperty.call(d,k);if(Number.isFinite(d.schemaVersion)&&d.schemaVersion>USER_DATA_SCHEMA)throw new Error('newer-schema');if(d.chain?.builder){const c=normalizeSavedChains([d.chain])[0];if(!c)throw new Error('invalid-chain');c.id=uid();c.created=new Date().toISOString();state.savedChains.unshift(c);safeStore.set('pn-saved-chains',state.savedChains);state.view='saved';return'Цепочка импортирована'}const known=['favorites','owned','notes','builder','savedChains','sessionChecks','sessionLead','sessionBpm','panStyle','panView','panGtr','panHideOff','imagerMode','builderContext','aiBackend','aiOllamaModel','data'];if(!known.some(has))throw new Error('unknown-data');if(!confirm('Восстановление обновит текущие локальные данные. Продолжить?'))return'';if(has('favorites'))state.favorites=new Set(asArray(d.favorites).filter(n=>plugin_names_ui.has(n)));if(has('owned'))state.owned=new Set(asArray(d.owned).filter(n=>plugin_names_ui.has(n)));if(has('notes'))state.notes=normalizeNotes(d.notes);if(has('builder'))state.builder=normalizeBuilder(d.builder);if(has('savedChains'))state.savedChains=normalizeSavedChains(d.savedChains);if(has('sessionChecks'))state.sessionChecks=normalizeSessionChecks(d.sessionChecks);if(has('sessionLead'))state.sessionLead=validSourceName(d.sessionLead)?d.sessionLead:'';if(has('sessionBpm'))state.sessionBpm=clampBpm(d.sessionBpm);if(has('panStyle'))state.panStyle=PAN_GENRES[d.panStyle]?d.panStyle:'universal';if(has('panView'))state.panView=d.panView==='drummer'?'drummer':'audience';if(has('panGtr'))state.panGtr=[2,3,4].includes(Number(d.panGtr))?Number(d.panGtr):2;if(has('panHideOff'))state.panHideOff=d.panHideOff===true;if(has('imagerMode'))state.imagerMode=IMAGER_MODES[d.imagerMode]?d.imagerMode:'natural';if(has('aiBackend'))state.aiBackend=['ollama','groq','gemini','webllm'].includes(d.aiBackend)?d.aiBackend:'webllm';if(has('aiOllamaModel'))state.aiOllamaModel=String(d.aiOllamaModel||'');if(has('builder')||has('builderContext')){const context=asRecord(d.builderContext),inferred=state.builder.find(x=>validSourceName(x.source))?.source||'';state.builderSource=validSourceName(context.source)?context.source:inferred;state.builderPreset=typeof context.preset==='string'&&DB.chains.some(c=>c.id===context.preset)?context.preset:''}safeStore.set('pn-saved-chains',state.savedChains);safeStore.set('pn-ai-backend',state.aiBackend);safeStore.set('pn-ai-ollama-model',state.aiOllamaModel);safeStore.set('pn-favorites',[...state.favorites]);safeStore.set('pn-owned',[...state.owned]);safeStore.set('pn-notes',state.notes);safeStore.set('pn-session-checks',state.sessionChecks);safeStore.set('pn-session-lead',state.sessionLead);safeStore.set('pn-session-bpm',state.sessionBpm);safeStore.set('pn-pan-style',state.panStyle);safeStore.set('pn-pan-view',state.panView);safeStore.set('pn-pan-gtr',state.panGtr);safeStore.set('pn-pan-hide-off',state.panHideOff);safeStore.set('pn-imager-mode',state.imagerMode);persistBuilder();return'Данные восстановлены'}
function importUserDataFile(file){if(!file)return;const reader=new FileReader();reader.onload=()=>{try{const message=applyImportedData(JSON.parse(reader.result));if(!message)return;toast(message);render()}catch(e){toast(e.message==='newer-schema'?'Файл создан более новой версией':'Файл не похож на резервную копию')}};reader.onerror=()=>toast('Не удалось прочитать файл');reader.readAsText(file)}
function bindImportControl(buttonId,fileId){const button=$('#'+buttonId),input=$('#'+fileId);if(!button||!input)return;button.onclick=()=>input.click();input.onchange=()=>{importUserDataFile(input.files?.[0]);input.value=''}}
function attachDataTools(){const ex=$('#moreExportData');if(ex)ex.onclick=exportUserData;bindImportControl('moreImportData','moreImportFile')}
$('#search').oninput=e=>{state.query=e.target.value;state.action='';state.aiCatalogFilter=null;state.catalogLimit=24;if(!['plugins','favorites'].includes(state.view))state.view='plugins';render()};$('#clearBtn').onclick=()=>{state.query='';state.category='';state.family='';state.developer=[];state.source='';state.priority='';state.levelFilter=[];state.statusFilter=[];state.charFilter=[];state.action='';state.glossaryQuery='';state.aiCatalogFilter=null;state.ownedOnly=false;state.catalogLimit=24;state.ownedImportOpen=false;state.scanOpen=false;$('#search').value='';render()};$('#menuBtn').onclick=()=>$('#sidebar').classList.toggle('open');$('#drawerBack').onclick=e=>{if(e.target.id==='drawerBack')closeDrawer()};$('#compareOpen').onclick=()=>{state.view='compare';render();closeDrawer()};$('#compareClear').onclick=()=>{state.compare=[];updateCompare();if(state.view==='compare')renderContent()};document.addEventListener('click',aiDelegate);
document.addEventListener('keydown',e=>{trapDrawerFocus(e);if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='k'){e.preventDefault();$('#search').focus()}if(e.key==='Escape'){if(state.picker&&state.picker.open){state.picker=Object.assign({},state.picker,{open:false});renderContent()}else closeDrawer()}});
aiPanelInit();const _renderContentBase=renderContent;renderContent=function(){_renderContentBase();aiPanelSync()};nav();renderContent();updateCompare();
__GUIDE_JS__</script>
<script>__APP_RUNTIME__</script>
</body></html>'''

payload=json.dumps(DATA,ensure_ascii=False,separators=(',',':')).replace('</script>','<\\/script>')
neutralino_lib=(ROOT/'vendor'/'neutralino-6.10.0.js').read_text(encoding='utf-8').replace('</script','<\\/script')
_runtime=(ROOT/'app_runtime.js').read_text(encoding='utf-8').replace('</script','<\\/script')
update_config=json.loads((ROOT/'update_config.json').read_text(encoding='utf-8'))
_runtime=_runtime.replace('__UPDATE_MANIFEST_URL__',update_config.get('manifestUrl',''))
_runtime=_runtime.replace('__UPDATE_PAGE_URL__',update_config.get('downloadPage',''))
EXPLAIN_PATH=ROOT/'builder_explanations.json'
explain=json.loads(EXPLAIN_PATH.read_text(encoding='utf-8'))
assert explain['stages'] and explain['sources'] and explain['tiers'], 'пустые пояснения конструктора'
_missing_explain=[(c['source'],s['task']) for c in chains for s in c['steps'] if not explain['sources'].get(c['source'],{}).get(s['task'])]
assert not _missing_explain, f'нет пояснений для шагов: {_missing_explain[:5]}'
explain_js=json.dumps(explain,ensure_ascii=False,separators=(',',':')).replace('</script>','<\\/script>')
_html=TEMPLATE.replace('__BUILDER_EXPLAIN__',explain_js).replace('__NEUTRALINO_LIB__',neutralino_lib).replace('__APP_RUNTIME__',_runtime).replace('__DATA__',payload)
assert '__NEUTRALINO_LIB__' not in _html and '__APP_RUNTIME__' not in _html and '__UPDATE_MANIFEST_URL__' not in _html
_html=_html.replace('</style>',GUIDE_CSS+SKELETON_CSS+PAN_CSS+'</style>',1)
_html=_html.replace('__GUIDE_JS__',GUIDE_JS,1)
OUTPUT.write_text(_html,encoding='utf-8')
SOURCE_HTML.write_text(OUTPUT.read_text(encoding='utf-8'),encoding='utf-8')  # js-тесты читают эту копию
WIN_HTML.parent.mkdir(parents=True, exist_ok=True)
html_bytes=OUTPUT.read_bytes()
WIN_HTML.write_bytes(html_bytes)
versioned=DIST/f"Plugin_Navigator_Full_v{DATA['version'].split('-',1)[0]}.html"
versioned.write_bytes(html_bytes)
print(f'Built {OUTPUT} ({OUTPUT.stat().st_size} bytes)')
print(f'Versioned {versioned.name} ({versioned.stat().st_size} bytes)')
print(f'Data: plugins={len(plugins)} families={len(families)} profiles={len(profiles)} sources={len(source_records)} chains={len(chains)}')
print('Unknown refs:',len(unknown))
for key,p in profiles.items():
    if p.get('auto'): continue
    assert len(p['controls'])>=4 and len(p['recipes'])>=3 and len(p['warnings'])>=3 and len(p['techniques'])>=3, key
for p in plugins:
    if p.get('autoCard'): continue
    g=p['guide']
    minC=1 if g.get('compact') else 4
    minW=4 if g.get('compact') else 6
    if g.get('compact'): assert g.get('compactNote'), p['name']
    assert len(g['fullDescription'])>=280 and len(g['controls'])>=minC and len(g['settings'])>=3 and len(g['workflow'])>=minW, p['name']
    assert all(len(r['values'])>=3 and len(r['order'])>=4 for r in g['settings']), p['name']
assert len(RESEARCH_SOURCES)>=20 and all(c.get('webAudit') for c in chains)
assert all(s.get('settings','').strip() for c in chains for s in c['steps'])
assert all(all(step.get(k) for k in ('necessity','necessityLabel','purpose','condition','skipWhen','listenFor','how')) for c in chains for step in c['steps'])
bad_uses=[(p['name'],bool(p['uses']),p.get('standalone'),bool(p.get('official',{}).get('manualHub'))) for p in plugins if not p.get('autoCard') and not ((p['uses'] or p.get('standalone')) and p.get('official',{}).get('manualHub'))]
if bad_uses: print('BAD USES',bad_uses[:20])
assert not bad_uses
assert sum(p['guide']['controlStatus']=='Карта по конкретному продукту' for p in plugins if not p.get('autoCard'))>=80
assert sum(p['guide']['controlStatus']=='Карта по данным производителя' for p in plugins if not p.get('autoCard'))>=60
assert sum(bool(p['official']['productPage']) for p in plugins if not p.get('autoCard'))>=250
assert all(len(s['settings'])>=70 for c in chains for s in c['steps'])
