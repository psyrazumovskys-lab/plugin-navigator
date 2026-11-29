#!/usr/bin/env python3
"""Раскладывает полки Waves по смысловым семействам.

Waves — единственный вендор, у которого в каталоге 656 плагинов лежат
в 12 полках «Waves — <категория>». Полка отвечает на вопрос «кто», но не
на вопрос «что это». Скрипт присваивает каждому плагину смысловое
семейство внутри его же категории: сначала по узнаваемым моделям и сериям,
затем — по функции полки как безопасному умолчанию.

Результат — waves_shelf_map.json: имя плагина, категория, семейство.
Каждую строку можно проверить и поправить руками.
"""
import json
import re
from collections import Counter
from pathlib import Path

SRC = Path(__file__).with_name('plugin_navigator_database.json')
OUT = Path(__file__).with_name('waves_shelf_map.json')

# (шаблон по имени, семейство). Порядок важен: первое совпадение выигрывает.
RULES = {
    'Dynamics': [
        (r'^L3|^L316|^L4\b', 'Multiband maximizers'),
        (r'^L1\b|^L1\+|^L2\b|^L2-SC|^L360|Spherix Limiter', 'Brickwall limiters'),
        (r'^C4\b|^C6\b|LinMB|^Curves (Equator|Resolve)|Silk Vocal', 'Multiband и spectral dynamics'),
        (r'C1 gate|PSE|C1 comp-gate', 'Gate и expander'),
        (r'Rider|^MV2\b|^MV360|MaxxVolume|OneKnob Louder|^IDX', 'Leveling, riders и upward compression'),
        (r'TransX Multi', 'Frequency-dependent transient shaping'),
        (r'TransX Wide|Smack Attack', 'Broadband transient shaping'),
        (r'CLA-2A|CLA-3A', 'Opto-компрессоры'),
        (r'RS124|PuigChild|Kramer PIE|^VComp', 'Vari-mu и tube compression'),
        (r'DPR-402', 'Diode-bridge и vintage compression'),
        (r'dbx-160|API-2500|^SSLComp', 'VCA и bus-компрессоры'),
        (r'CLA-76', 'FET-компрессоры'),
        (r'Magma StressBox|OneKnob Pumper', 'Creative и extreme compression'),
        (r'C360|Spherix Compressor', 'Чистые и универсальные компрессоры'),
    ],
    'EQ и tone shaping': [
        (r'API-5', 'API и proportional-Q EQ'),
        (r'Pultec|PuigTec|Passive EQ', 'Pultec и passive EQ'),
        (r'LinEQ|LinPhase', 'Linear-phase и mastering EQ'),
        (r'Scheps 73|^VEQ|SSL|Neve', 'Neve и British EQ'),
        (r"OneKnob Brighter|King's Microphones", 'Air, presence и high-frequency tone'),
        (r'OneKnob Filter', 'Фильтры и resonators'),
        (r'GEQ|H-EQ|^Q[0-9]|^REQ|^F6|Curves AQ|MannyM EQ|EMO-Q|EMO-F2|Q-Clone|Q-Capture|TRACT',
         'Чистый parametric и dynamic EQ'),
    ],
    'Channel strips и macros': [
        (r'TG12345|REDD', 'Console channel strips'),
        (r'TG Mastering|MixDown|MixCentric', 'Bus и mastering finishers'),
        (r'Maserati GRP', 'Bus и mastering finishers'),
        (r'DRM|Drums|EKramer DR|JJP-Drums|JJP-Cymb', 'Drum, kick и snare macros'),
        (r'Vocals|Voice|VX1|Sync Vx', 'Vocal chains'),
        (r'CLA Bass|CLA Unplugged|Maserati ACG|Maserati B72|PianoCentric|JJP-Strings',
         'Instrument-specific macros'),
        (r'MixHub|Scheps Omni|SSL|AudioTrack|RChannel|Magma Channel', 'Console channel strips'),
    ],
    'Cleanup и restoration': [
        (r'Tune', 'Pitch correction'),
        (r'TripleD', 'De-harsh и spectral repair'),
        (r'Clarity|NS1|WNS|Z-Noise|X-|W43', 'Noise, breath и de-reverb'),
    ],
    'Creative FX и sound design': [
        (r'Pitch|UltraPitch|Vocal Bender|Harmony|Gemstones', 'Vocal pitch, formant и resynthesis'),
    ],
    'Delay': [
        (r'SuperTap', 'Multi-tap и layered delays'),
    ],
    'Guitar и bass rigs': [
        (r'Archon', 'High-gain guitar amps и suites'),
        (r'Bass', 'Bass amps, DI и multiband rigs'),
        (r'Stomp|Tool Rack|Tuner', 'Pedals, cabinets и IR'),
    ],
    'Metering и utility': [
        (r'NX|Studio 3', 'Monitoring и translation'),
        (r'PAZ|Dorrough|VU Meter|WLM|Meter Bridge', 'Reference, loudness и spectrum'),
        (r'Immersive Wrapper|B360|M360|IDR360|Stream|InTrigger|Key Detector|Feedback Hunter|X-FDBK',
         'Workflow и session utilities'),
    ],
    'Modulation и stereo': [
        (r'Reel ADT|Doubler|PS22', 'Doubling и widening'),
        (r'^S1 |^S360|^Center|UM22', 'M/S, stereo matrix и mono control'),
        (r'Brauer Motion|Doppler|Vinyl', 'Tremolo, autopan и rhythmic movement'),
        (r'Enigma|MetaFilter|MetaFlanger|MondoMod|Kaleidoscopes', 'Chorus, flanger и phaser'),
    ],
    'Reverb': [
        (r'Chambers|Plates', 'Plate и chamber reverbs'),
        (r'^IR|IR360|IRLive|IR-L', 'Convolution, rooms и monitoring spaces'),
        (r'Lofi Space', 'Creative и granular spaces'),
        (r'Magma Springs', 'Spring reverbs'),
    ],
    'Saturation и color': [
        (r'Tape|J37', 'Tape machine'),
        (r'NLS', 'Console, preamp и analog path'),
        (r'Retro Fi', 'Cassette и lo-fi'),
        (r'Aphex|ToneCentric|Vitamin|HMX|Tone Shaper', 'Harmonic enhancers'),
        (r'MDMX|OneKnob Driver|MultiMod|Distortion', 'Overdrive, distortion и fuzz'),
        (r'Tube|Saturator|BB Tubes|Lil Tube', 'Tube и transformer saturation'),
    ],
    'Low-end processing': [
        (r'LoAir|Submarine|LFE360', 'Subharmonic и psychoacoustic bass'),
    ],
}

# Явные переносы в другую категорию: полка ошиблась с категорией, а не с семейством.
MOVES = [
    (r'^Saphira ', 'Saturation и color', 'Harmonic enhancers'),
    (r'^Abbey Road Vinyl ', 'Saturation и color', 'Cassette и lo-fi'),
]

# Безопасное умолчание внутри категории: если модель не узнана, полка всё
# равно говорит, что это за класс обработки.
DEFAULT = {
    'Dynamics': 'Чистые и универсальные компрессоры',
    'EQ и tone shaping': 'Чистый parametric и dynamic EQ',
    'Channel strips и macros': 'Современные универсальные strips',
    'Cleanup и restoration': 'Noise, breath и de-reverb',
    'Creative FX и sound design': 'Modular и multi-FX',
    'Delay': 'Универсальные и character delays',
    'Guitar и bass rigs': 'Clean, crunch и boutique guitar amps',
    'Metering и utility': 'Reference, loudness и spectrum',
    'Modulation и stereo': 'Chorus, flanger и phaser',
    'Reverb': 'Algorithmic reverbs',
    'Saturation и color': 'Tube и transformer saturation',
    'Low-end processing': 'Kick, bass и body processors',
}


def build():
    db = json.loads(SRC.read_text(encoding='utf-8'))
    fams = {f['name']: f for f in db['families'] if ' — ' not in f['name']}
    target_by_cat = {}
    for f in db['families']:
        if ' — ' not in f['name']:
            target_by_cat.setdefault(f['category'], set()).add(f['name'])

    out, stats, unknown = [], Counter(), []
    for p in db['plugins']:
        if not p['family'].startswith('Waves — '):
            continue
        cat = p['category']
        move = next(((c, f) for rx, c, f in MOVES if re.search(rx, p['name'], re.I)), None)
        if move:
            cat, target = move
            assert target in target_by_cat[cat], f'{p["name"]}: {target} не в категории {cat}'
            out.append({'name': p['name'], 'to_category': cat, 'to_family': target,
                        'from_family': p['family']})
            stats[target] += 1
            continue
        target = None
        for pattern, name in RULES.get(cat, []):
            if re.search(pattern, p['name'], re.I):
                target = name
                break
        if target is None:
            target = DEFAULT[cat]
        assert target in target_by_cat[cat], f'{p["name"]}: {target} не в категории {cat}'
        out.append({'name': p['name'], 'to_category': cat, 'to_family': target,
                    'from_family': p['family']})
        stats[target] += 1

    out.sort(key=lambda r: (r['to_category'], r['to_family'], r['name'].casefold()))
    OUT.write_text(json.dumps({'version': 1, 'note': 'Раскладка полок Waves по смысловым семействам', 'placements': out},
                              ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

    print(f'Waves: {len(out)} плагинов в {len({r["from_family"] for r in out})} полках')
    for name, n in stats.most_common():
        print(f'  {n:3}  {name}')
    if unknown:
        print('не узнаны:', unknown)


if __name__ == '__main__':
    build()
