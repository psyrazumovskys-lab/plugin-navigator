"""Раскладка полок Plugin Alliance по смысловым семействам.

Полка «Plugin Alliance — динамика» отвечает на вопрос «кто», а карточке нужен
ответ «что это». Скрипт читает базу, берёт плагины из полок Plugin Alliance и
раскладывает их по смысловым семействам. Результат — pa_shelf_map.json в
формате category_remap.json: {name,to_category,to_family,from_family}.

Правила построены по документации производителя и обзорам, спорные модели
проверены отдельно (см. комментарии у исключений).
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DB_PATH = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / 'plugin_navigator_database.json'
DB = json.loads(DB_PATH.read_text(encoding='utf-8'))
OUT = ROOT / 'pa_shelf_map.json'

# Категория полки -> [(regex, смысловое семейство)], порядок важен.
RULES = {
    'EQ и tone shaping': [
        (r'^SPL Passeq', 'Pultec и passive EQ'),
        (r'^SPL (PQ|Free Ranger|EQ Ranger)', 'Чистый parametric и dynamic EQ'),
        (r'^SPL Vitalizer', 'Air, presence и high-frequency tone'),
        (r'^(Dangerous BAX)', 'Shelving, BAX и broad tone'),
        (r'^Maag EQ', 'Air, presence и high-frequency tone'),
        (r'^(Lindell PEX|Lindell TE-100|Knif|Harris Doyle|Black Box Analog Design HG-Q)', 'Pultec и passive EQ'),
        (r'^(NEOLD RZ062|NEOLD V76U73|NEOLD WUNDERLICH)', 'Pultec и passive EQ'),
        (r'^(Millennia|Bettermaker EQ232D|Lindell EQ825)', 'Linear-phase и mastering EQ'),
        (r'^AMEK', 'Neve и British EQ'),
        (r'^(bx_cleansweep|elysia niveau)', 'Фильтры и resonators'),
        (r'^Bettermaker Passive', 'Pultec и passive EQ'),
        (r'^(bx_dynEQ|Swivel Audio Knocktonal)', 'Чистый parametric и dynamic EQ'),
        (r'^(bx_2098|bx_digital|bx_hybrid|bx_panEQ|elysia museq|TBTECH Kirchhoff|Bettermaker Passive|TOMO Audiolabs)', 'Чистый parametric и dynamic EQ'),
    ],
    'Dynamics': [
        (r'^SPL De-Verb', 'Broadband transient shaping'),
        (r'^SPL (Attacker|Mo-Verb|Transient Designer)', 'Broadband transient shaping'),
        (r'^(Swivel Audio Click Boom|TBTECH Trinity Shaper)', 'Frequency-dependent transient shaping'),
        (r'^(Shadow Hills OptoMax|Acme Opticom|NEOLD U2A|bx_opto|Mixland Vac Attack|Maag MAGNUM-K)', 'Opto-компрессоры'),
        (r'^(Kiive XTComp)', 'FET-компрессоры'),
        (r'^(NEOLD U17|Lindell 254E)', 'Diode-bridge и vintage compression'),
        (r'^(Lindell 354E|Lindell MBC|Pro Audio DSP DSM|ADPTR Hype)', 'Multiband и spectral dynamics'),
        (r'^(TBTECH Cenozoix)', 'Чистые и универсальные компрессоры'),
        (r'^(bx_XL)', 'Multiband maximizers'),
        (r'^(bx_limiter|bx_clipper|HUM Audio Devices LAAL)', 'Brickwall limiters'),
        (r'^(elysia alpha|bx_glue|Bettermaker Bus|Bettermaker C502V|Shadow Hills Class A)', 'VCA и bus-компрессоры'),
        (r'^(AMEK Mastering|Bettermaker Mastering)', 'Precision mastering compression'),
    ],
    'Saturation и color': [
        (r'^(Black Box Analog Design HG-2MS|THE OVEN|Looptrotter|elysia karacter|elysia phils cascade|Swivel Audio The Sauce)', 'Tube и transformer saturation'),
        (r'^(LTL SILVER BULLET|NEOLD BIG AL)', 'Harmonic enhancers'),
        (r'^Unfiltered Audio Needlepoint', 'Harmonic enhancers'),
        (r'^(Lindell 50 Buss|Lindell 80 Bus)', 'Console, preamp и analog path'),
        (r'^(Kiive Tape Face|SPL Machine Head)', 'Tape machine'),
        (r'^(NEOLD WARBLE|Unfiltered Audio lo-fi-af)', 'Cassette и lo-fi'),
        (r'^(bx_blackdist2|bx_distorange|bx_metal2|bx_yellowdrive|Unfiltered Audio Indent 2)', 'Overdrive, distortion и fuzz'),
        (r'^bx_subsynth', 'Subharmonic и psychoacoustic bass'),
    ],
    'Modulation и stereo': [
        (r'^(ADA Flanger|bx_bluechorus2|Cut Classic High Flyer|Karanyi Sounds Wavesurfer)', 'Chorus, flanger и phaser'),
        (r'^(ADA STD-1|Swivel Audio Spread)', 'Doubling и widening'),
        (r'^(THX Spatial Creator|fiedler audio splat|fiedler audio stage)', 'M/S, stereo matrix и mono control'),
        (r'^bx_stereomaker', 'M/S, stereo matrix и mono control'),
    ],
    'Metering и utility': [
        (r'^ADPTR StreamLiner', 'Reference, loudness и spectrum'),
        (r'^HEARS', 'Monitoring и translation'),
        (r'^(bx_meter|bx_crispyscale)', 'Reference, loudness и spectrum'),
        (r'^(bx_tuner|bx_crispytuner)', 'Workflow и session utilities'),
    ],
    'Delay': [
        (r'^Unfiltered Audio Sandman', 'Multi-tap и layered delays'),
        (r'^(NEOLD OLDTIMER|bx_delay2500|bx_pulsar|Unfiltered Audio Instant Delay)', 'Универсальные и character delays'),
    ],
    'Reverb': [
        (r'^(ADPTR Utopia|bx_rooMS|Bettermaker BM60)', 'Algorithmic reverbs'),
        (r'^(Unfiltered Audio Tails|bx_aura)', 'Creative и granular spaces'),
    ],
    'Channel strips и macros': [
        (r'^Lindell 69 Buss', 'Bus и mastering finishers'),
        (r'^(Lindell 50 Channel|Lindell 69 Channel|Lindell 80 Channel)', 'Console channel strips'),
        (r'^Lindell ChannelX', 'Современные универсальные strips'),
    ],
    'Guitar и bass rigs': [
        (r'^(Ampeg|bx_bassdude)', 'Bass amps, DI и multiband rigs'),
        (r'^(bx_megadual|bx_megasingle)', 'High-gain guitar amps и suites'),
        (r'^(bx_rockrack)', 'Clean, crunch и boutique guitar amps'),
    ],
    'Creative FX и sound design': [
        (r'^DS Tantra', 'Modular и multi-FX'),
    ],
    'Low-end processing': [
        (r'^Unfiltered Audio Bass Mint', 'Subharmonic и psychoacoustic bass'),
    ],
}

# Явные переносы в другую категорию: полка ошиблась категорией, а не семейством.
MOVES = [
    # De-Verb — это не компрессор, а обратный transient shaper: убирает хвост/реверб.
    (r'^SPL De-Verb', 'Cleanup и restoration', 'Noise, breath и de-reverb'),
    # Де-эссер живёт в семействе «De-essers» категории Cleanup.
    (r'^Lindell 902', 'Cleanup и restoration', 'De-essers'),
    # BDE — дисторшн с сохранением динамики, а не «усилитель бочки».
    (r'^Swivel Audio BDE', 'Saturation и color', 'Overdrive, distortion и fuzz'),
    # DrumXchanger — замена бочки/снейра сэмплами, то есть рабочая утилита.
    (r'^SPL DrumXchanger', 'Metering и utility', 'Workflow и session utilities'),
    # bx_subsynth — сабгармоники, место в низе, а не в сатурации.
    (r'^bx_subsynth', 'Low-end processing', 'Subharmonic и psychoacoustic bass'),
    # bx_tonebox — модульный multi-FX, а не «окраска».
    (r'^bx_tonebox', 'Creative FX и sound design', 'Modular и multi-FX'),
    # VSS-2 — полноценный канал-стрип: фильтры + VCA-компрессор + EQ + лампы.
    (r'^Vertigo VSS-2', 'Channel strips и macros', 'Современные универсальные strips'),
    # Гитарные и басовые усилители, ошибочно попавшие в сатурацию.
    (r'^(Chandler GAV19T|Friedman DS40|Fuchs Overdrive Supreme 50)', 'Guitar и bass rigs', 'Clean, crunch и boutique guitar amps'),
    (r'^(ENGL E765 RT|ENGL Savage 120|Fuchs Train II|Suhr SE100|bx_rockergain100)', 'Guitar и bass rigs', 'High-gain guitar amps и suites'),
    (r'^Gallien Krueger 800RB', 'Guitar и bass rigs', 'Bass amps, DI и multiband rigs'),
]

# Безопасное умолчание внутри категории.
DEFAULT = {
    'EQ и tone shaping': 'Чистый parametric и dynamic EQ',
    'Dynamics': 'Чистые и универсальные компрессоры',
    'Saturation и color': 'Harmonic enhancers',
    'Modulation и stereo': 'Chorus, flanger и phaser',
    'Metering и utility': 'Workflow и session utilities',
    'Delay': 'Универсальные и character delays',
    'Reverb': 'Algorithmic reverbs',
    'Channel strips и macros': 'Современные универсальные strips',
    'Guitar и bass rigs': 'Clean, crunch и boutique guitar amps',
    'Creative FX и sound design': 'Modular и multi-FX',
    'Low-end processing': 'Kick, bass и body processors',
}


def build():
    target_by_cat = {}
    for f in DB['families']:
        if ' — ' not in f['name']:
            target_by_cat.setdefault(f['category'], set()).add(f['name'])

    out, stats = [], Counter()
    for p in DB['plugins']:
        if not p['family'].startswith('Plugin Alliance'):
            continue
        cat = p['category']
        move = next(((c, f) for rx, c, f in MOVES if re.search(rx, p['name'])), None)
        if move:
            new_cat, target = move
            assert target in target_by_cat[new_cat], f'{p["name"]}: {target} нет в {new_cat}'
            out.append({'name': p['name'], 'to_category': new_cat,
                        'to_family': target, 'from_family': p['family']})
            stats[f'{new_cat} / {target}'] += 1
            continue

        target = None
        for rx, fam in RULES.get(cat, []):
            if re.search(rx, p['name']):
                target = fam
                break
        if not target:
            target = DEFAULT.get(cat)
        assert target, f'{p["name"]}: нет правила для категории {cat}'
        assert target in target_by_cat[cat], f'{p["name"]}: {target} нет в {cat}'
        out.append({'name': p['name'], 'to_category': cat,
                    'to_family': target, 'from_family': p['family']})
        stats[f'{cat} / {target}'] += 1

    OUT.write_text(json.dumps({'version': DB['version'], 'placements': out},
                              ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f'Plugin Alliance: {len(out)} плагинов, {len(stats)} семейств')
    for key, n in stats.most_common():
        print(f'{n:4d}  {key}')
    return out


if __name__ == '__main__':
    build()
