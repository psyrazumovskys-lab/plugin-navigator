"""Plain-language entries and markers for the 125 vendor cards added in 3.25.0.

The catalogue text in vendor_expansion_data.py is written for the detailed card.
This layer rewrites the same facts for the quick view: what the tool is, why a
musician reaches for it, what changes in the sound and how it differs from its
closest family. Controls are a four-control subset of the curated maps.
"""

from vendor_expansion_data import ANALOG_OBSESSION, KILOHEARTS

_CAT_WHY = {
    'Dynamics': 'Нужен, когда материал уже записан, но динамика ещё «ездит»: одни удары громче других, вокал уходит вперёд и назад, а шина не держит форму.',
    'EQ и tone shaping': 'Нужен, когда баланс частот мешает музыке: низа слишком много или мало, середина забита, верх резкий или тусклый.',
    'Saturation и color': 'Нужен, когда чистый цифровой звук кажется слишком гладким и ему не хватает плотности, гармоник или характера.',
    'Channel strips и macros': 'Нужен, когда хочется собрать дорожку одной цепочкой, а не десятком отдельных плагинов, и быстро получить готовый характер.',
    'Modulation и stereo': 'Нужен, когда звук должен двигаться, стать шире, получить вибрато, тремоло или другую форму движения.',
    'Delay': 'Нужен, когда звук должен повторяться, создавать пространство или ритмический рисунок.',
    'Reverb': 'Нужен, когда источник надо поместить в комнату, зал или вымышленное пространство.',
    'Creative FX и sound design': 'Нужен, когда звук должен перестать быть собой: превратиться в текстуру, ритм или новый слой.',
    'Metering и utility': 'Нужен, чтобы видеть и контролировать то, что не слышно в обычном миксе: уровни, фазу, ширину, громкость.',
    'Cleanup и restoration': 'Нужен, когда в записи слышна проблема: шум, резкие «с», дыхание, гул или грязь.',
    'Low-end processing': 'Нужен, когда низ должен быть слышен, плотен и стабилен на разных системах, а не только на больших колонках.',
    'Guitar и bass rigs': 'Нужен, когда DI-сигнал надо превратить в готовый усилитель, кабинет или педальный характер.',
}

_EXTRA_WHY = {
    'Kilohearts': 'Плагин работает и как обычный эффект, и как снапин внутри Phase Plant, Multipass или Snap Heap — один и тот же характер можно собрать в модульной среде.',
    'Analog Obsession': 'Это характерный аналоговый инструмент: он не пытается быть прозрачным, а добавляет окраску, плотность и поведение реальной схемы.',
}

_DIFF = {
    'kHs 3-Band EQ': 'Это не параметрический EQ: здесь нет добротности и узких вырезов. Зато полосы делятся быстро и музыкально, что удобно на шине.',
    'kHs Compressor': 'Простой компрессор без эмуляции конкретного железа. Его берут за предсказуемость и малый расход CPU, а не за характер.',
    'kHs Limiter': 'Это не mastering-limiter с десятком режимов, а компактная защита пиков. Для финальной громкости лучше подходит отдельный mastering-инструмент.',
    'Snap Heap': 'Это не эффект, а среда: восемь слотов, модуляция и снапины. Multipass делает похожее, но с частотным делением на полосы.',
    'Multipass': 'Главное отличие от Snap Heap — частотные полосы. Здесь цепочки строятся не параллельно, а для разных участков спектра.',
    'Carve EQ': 'Это динамический EQ для вырезания мешающих частот, а не обычный эквалайзер. Он слушает sidechain и освобождает место, не требуя ручной automation.',
    'Slice EQ': 'Это не обычный эквалайзер, а спектральный: он режет и поднимает узкие области, которые сложно поймать параметриком.',
    'Disperser': 'Это не reverb и не delay: плагин размазывает атаку и меняет фазу, поэтому звук теряет резкий край, но сохраняет высоту.',
    'KABIN': 'Это не IR-загрузчик, а готовый набор кабинетов и микрофонов. Для своих импульсов нужен отдельный загрузчик.',
    'PEDALz': 'Это пять педалей в одном окне, а не одна модель. Переключение меняет не только тембр, но и характер перегруза.',
    'CHANNEV': 'Это полный канальный стрип с преампом, EQ, компрессором и лентой. ATONE — более короткая цепочка без микрофонного преампа.',
    'ATONE': 'Это канальный стрип без микрофонного преампа: цвет даёт op-amp, а не лампа. Для записи с микрофона нужен отдельный преамп.',
    'LALA': 'Это оптический компрессор с плавным характером, а не FET с мгновенной атакой. На быстрых барабанах он сглаживает, а не щёлкает.',
    'YALA': 'Это ещё одна оптическая модель LA-2A. От LALA отличается набором sidechain-ручек и небольшими деталями поведения.',
    'Rare': 'Это Pultec с одновременным boost и cut на одной частоте. POORTEC делает похожее, но с двумя основными движениями и без полного набора аттенюаторов.',
}


def _plain_controls(entry):
    from clarity_rules import too_far_for
    out = []
    for name, role, hear, start in entry['ctl'][:4]:
        out.append({
            'name': name,
            'plain': role,
            'turn': hear,
            'start': start,
            'tooFar': too_far_for(name, hear),
        })
    return out


def _sources(vendor, name, link):
    if vendor == 'Kilohearts':
        return [f'Kilohearts: {name} — официальная документация', link]
    return [f'KVR Audio: {name} by Analog Obsession', link]


def _build(vendor, entries):
    result = {}
    for name, entry in entries.items():
        family = entry['fam']
        desc = entry['desc'].strip()
        # Заголовок карточки уже содержит название. «Carve EQ — ...» в поле
        # «Что это» читается как повтор; заменяем на «Это ...».
        for lead in (f'{name} — ', f'{name} - ', f'{name}: '):
            if desc.casefold().startswith(lead.casefold()):
                desc = 'Это ' + desc[len(lead):]
                break
        if desc.casefold().startswith(name.casefold() + ' '):
            desc = 'Этот плагин ' + desc[len(name):].lstrip()
        # У kHs-снапинов описание начинается с короткого имени без префикса.
        short = name[4:] if name.startswith('kHs ') else ''
        if short and desc.casefold().startswith(short.casefold() + ' — '):
            desc = 'Это ' + desc[len(short) + 3:]
        why = _CAT_WHY.get(entry['cat'], 'Нужен для конкретной задачи в миксе.')
        note = (entry.get('note') or '').strip()
        if note and note[:30].casefold() not in why.casefold():
            why = f'{why} {note}'
        elif not note:
            why = f'{why} {_EXTRA_WHY[vendor]}'
        # Две первые ручки дают слуховую реакцию, заметка — практический совет.
        # Имя ручки оставляем как на панели, чтобы реакцию было с чем соотнести.
        c1, c2 = entry['ctl'][0], entry['ctl'][1]
        hear = (f'{c1[0]}: {c1[2].strip()[:1].lower() + c1[2].strip()[1:]} '
                f'{c2[0]}: {c2[2].strip()[:1].lower() + c2[2].strip()[1:]} '
                f'{note}').strip()
        diff = _DIFF.get(
            name,
            f'В семействе «{family}» есть близкие инструменты. {name} отличается '
            f'ролью: {entry["kind"][:1].lower() + entry["kind"][1:]}. '
            f'Его берут для задач: {entry["where"].lower()}.',
        )
        result[name] = {
            'what': desc,
            'why': why,
            'hear': hear,
            'diff': diff,
            'sources': _sources(vendor, name, entry['link']),
            'controls': _plain_controls(entry),
        }
    return result


VENDOR_PLAIN = {**_build('Kilohearts', KILOHEARTS), **_build('Analog Obsession', ANALOG_OBSESSION)}

_LEGEND = {'LALA', 'YALA', 'Rare', 'RareSE', 'POORTEC', 'FetCB', 'FETish', 'Harqules', 'STEQ', 'CHANNEV'}
_GOLDEN = {'Snap Heap', 'Multipass', 'Carve EQ', 'Slice EQ', 'kHs Compressor', 'kHs Reverb', 'kHs Delay', 'BUSTERse', 'OAQ', 'TRAX'}
_COMPLEX = {'Snap Heap', 'Multipass', 'Carve EQ', 'Slice EQ', 'CHANNEV', 'PreBOX', 'GrapHack', 'DYNASAUR', 'KolinMB', 'OSS', 'ATONE', 'BLENDEQ'}
_UNUSUAL = {'Disperser', 'kHs Ring Mod', 'kHs Comb Filter', 'kHs Formant Filter', 'kHs Frequency Shifter', 'kHs Pitch Shifter', 'kHs Tape Stop', 'kHs Trance Gate', 'Chopa', 'MoMa', 'GrapHack', 'REALIZER'}


def _marker(vendor, name, entry):
    level = 'complex' if name in _COMPLEX else ('medium' if len(entry['ctl']) >= 6 else 'simple')
    if name in _LEGEND:
        status = 'legend'
    elif name in _GOLDEN:
        status = 'golden'
    elif vendor == 'Analog Obsession' or name.startswith('kHs '):
        status = 'gem'
    else:
        status = 'workhorse'
    chars = []
    if entry['cat'] in ('Saturation и color', 'EQ и tone shaping', 'Low-end processing', 'Guitar и bass rigs'):
        chars.append('color')
    if name in _UNUSUAL:
        chars.append('unusual')
    if name in _COMPLEX or entry['cat'] == 'Channel strips и macros':
        chars.append('swiss')
    if name in _GOLDEN or entry['cat'] == 'Dynamics':
        chars.append('pro')
    return {'level': level, 'status': status, 'chars': (list(dict.fromkeys(chars)) or ['swiss'])[:2]}


VENDOR_MARKERS = {
    name: _marker('Kilohearts', name, entry) for name, entry in KILOHEARTS.items()
}
VENDOR_MARKERS.update({
    name: _marker('Analog Obsession', name, entry) for name, entry in ANALOG_OBSESSION.items()
})

if __name__ == '__main__':
    print(len(VENDOR_PLAIN), len(VENDOR_MARKERS))
