"""Раскладка оставшихся вендорских полок: Voxengo, Arturia, iZotope,
TBProAudio, Bogren Digital, Neural DSP.

Правила собраны по описаниям продуктов и мануалам. Спорные случаи:
Soniformer — спектральный многополосный компрессор; TEQ-421 — фиксированный
3-полосный tone-EQ с гармонической окраской; SLM2V2 — лимитер-максимайзер,
а не метр; ISOL8 — инструмент мониторинга; IRDX — динамика динамика, не IR-загрузчик;
Mantra — вокальный канал-стрип.
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DB_PATH = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / 'plugin_navigator_database.json'
DB = json.loads(DB_PATH.read_text(encoding='utf-8'))

HI = 'High-gain guitar amps и suites'

VENDORS = {
    'Voxengo': {
        'file': 'voxengo_shelf_map.json',
        'rules': {
            'Dynamics': [
                (r'^(Crunchessor|Marquis)', 'Чистые и универсальные компрессоры'),
                (r'^Deft', 'VCA и bus-компрессоры'),
                (r'^(Drumformer|Soniformer)', 'Multiband и spectral dynamics'),
                (r'^(EBusLim|Elephant)', 'Brickwall limiters'),
                (r'^Polysquasher', 'Precision mastering compression'),
                (r'^(Peakbuster|TransGainer)', 'Broadband transient shaping'),
            ],
            'EQ и tone shaping': [
                (r'^(CurveEQ|PrimeEQ)', 'Linear-phase и mastering EQ'),
                (r'^(GlissEQ|Marvel GEQ|TEOTE)', 'Чистый parametric и dynamic EQ'),
                (r'^(HarmoniEQ|Overtone GEQ|TEQ-421)', 'Shelving, BAX и broad tone'),
            ],
            'Guitar и bass rigs': [(r'^(Boogex|Tube Amp)', 'Clean, crunch и boutique guitar amps')],
            'Metering и utility': [
                (r'^(AnSpec|Correlometer|SPAN)', 'Reference, loudness и spectrum'),
                (r'^BMS', 'Monitoring и translation'),
                (r'^(Beeper|SPAN Plus)', 'Workflow и session utilities'),
            ],
            'Modulation и stereo': [
                (r'^MSED', 'M/S, stereo matrix и mono control'),
                (r'^(Spatifier|Stereo Touch)', 'Doubling и widening'),
                (r'^Water Chorus', 'Chorus, flanger и phaser'),
            ],
            'Reverb': [(r'^OldSkoolVerb|^Sobor', 'Algorithmic reverbs')],
            'Saturation и color': [
                (r'^CRTIV Tape Bus', 'Tape machine'),
                (r'^(Powershaper|VariSaturator)', 'Overdrive, distortion и fuzz'),
                (r'^Shinechilla', 'Harmonic enhancers'),
                (r'^Warmifier', 'Tube и transformer saturation'),
            ],
            'Delay': [(r'^Tempo Delay', 'Универсальные и character delays')],
        },
        'moves': [
            (r'^LF Max Punch', 'Low-end processing', 'Kick, bass и body processors'),
            (r'^Voxformer', 'Channel strips и macros', 'Vocal chains'),
            (r'^PHA-979', 'Modulation и stereo', 'Phase и time alignment'),
            (r'^(Latency Delay|Sound Delay)', 'Modulation и stereo', 'Phase и time alignment'),
            (r'^OVC-128', 'Dynamics', 'Clippers'),
            (r'^Shumovick', 'Creative FX и sound design', 'Cinematic и lo-fi transformations'),
        ],
        'default': {
            'Dynamics': 'Чистые и универсальные компрессоры',
            'EQ и tone shaping': 'Чистый parametric и dynamic EQ',
            'Metering и utility': 'Workflow и session utilities',
            'Modulation и stereo': 'Chorus, flanger и phaser',
            'Delay': 'Универсальные и character delays',
            'Reverb': 'Algorithmic reverbs',
            'Saturation и color': 'Overdrive, distortion и fuzz',
            'Guitar и bass rigs': 'Clean, crunch и boutique guitar amps',
        },
    },
    'Arturia': {
        'file': 'arturia_shelf_map.json',
        'rules': {
            'Channel strips и macros': [
                (r'^Bus FORCE', 'Современные универсальные strips'),
                (r'^Mix DRUMS', 'Drum, kick и snare macros'),
            ],
            'Creative FX и sound design': [
                (r'^Efx FRAGMENTS', 'Spectral, granular и glitch'),
                (r'^Efx MOTIONS', 'Modular и multi-FX'),
                (r'^Pitch SHIFTER', 'Vocal pitch, formant и resynthesis'),
            ],
            'Delay': [
                (r'^Delay BRIGADE', 'Универсальные и character delays'),
                (r'^Delay ETERNITY', 'Универсальные и character delays'),
                (r'^Delay TAPE-201', 'Pitch, granular и lo-fi delays'),
            ],
            'Dynamics': [
                (r'^Bus PEAK', 'Brickwall limiters'),
                (r'^Bus TRANSIENT', 'Broadband transient shaping'),
                (r'^Comp DIODE-609', 'Diode-bridge и vintage compression'),
                (r'^Comp FET-76', 'FET-компрессоры'),
                (r'^Comp TUBE-STA', 'Vari-mu и tube compression'),
                (r'^Comp VCA-65', 'VCA и bus-компрессоры'),
            ],
            'EQ и tone shaping': [
                (r'^EQ SITRAL-295', 'Shelving, BAX и broad tone'),
                (r'^Filter ', 'Фильтры и resonators'),
            ],
            'Modulation и stereo': [
                (r'^(Chorus|Flanger|Phaser|Rotary)', 'Chorus, flanger и phaser'),
                (r'^Efx REFRACT', 'Doubling и widening'),
            ],
            'Reverb': [
                (r'^Efx AMBIENT', 'Creative и granular spaces'),
                (r'^Rev (INTENSITY|LX-24)', 'Algorithmic reverbs'),
                (r'^Rev PLATE-140', 'Plate и chamber reverbs'),
                (r'^Rev SPRING-636', 'Spring reverbs'),
            ],
            'Saturation и color': [
                (r'^Bus EXCITER-104', 'Harmonic enhancers'),
                (r'^Dist ', 'Overdrive, distortion и fuzz'),
                (r'^Tape J-37', 'Tape machine'),
                (r'^Tape MELLO-FI', 'Cassette и lo-fi'),
            ],
        },
        'moves': [
            (r'^Pre (1973|TridA|V76)', 'Saturation и color', 'Console, preamp и analog path'),
        ],
        'default': {
            'Channel strips и macros': 'Современные универсальные strips',
            'Creative FX и sound design': 'Modular и multi-FX',
            'Delay': 'Универсальные и character delays',
            'Dynamics': 'Чистые и универсальные компрессоры',
            'EQ и tone shaping': 'Чистый parametric и dynamic EQ',
            'Modulation и stereo': 'Chorus, flanger и phaser',
            'Reverb': 'Algorithmic reverbs',
            'Saturation и color': 'Overdrive, distortion и fuzz',
        },
    },
    'iZotope': {
        'file': 'izotope_shelf_map.json',
        'rules': {
            'Channel strips и macros': [
                (r'^Neutron 5$', 'Современные универсальные strips'),
                (r'^Ozone 12$', 'Bus и mastering finishers'),
                (r'^Ozone 12 Master Rebalance', 'Instrument-specific macros'),
            ],
            'Dynamics': [
                (r'^Neutron 5 Clipper', 'Clippers'),
                (r'^Neutron 5 Compressor', 'Чистые и универсальные компрессоры'),
                (r'^Neutron 5 Density', 'Leveling, riders и upward compression'),
                (r'^Neutron 5 Gate', 'Gate и expander'),
                (r'^Neutron 5 Transient Shaper', 'Broadband transient shaping'),
                (r'^Ozone 12 Dynamics', 'Multiband и spectral dynamics'),
                (r'^Ozone 12 Impact', 'Broadband transient shaping'),
                (r'^Ozone 12 Maximizer', 'Multiband maximizers'),
                (r'^Ozone 12 Unlimiter', 'Creative и extreme compression'),
                (r'^Ozone 12 Vintage Compressor', 'Diode-bridge и vintage compression'),
                (r'^Ozone 12 Vintage Limiter', 'Brickwall limiters'),
            ],
            'EQ и tone shaping': [
                (r'^Neutron 5 (Equalizer|Unmask)', 'Чистый parametric и dynamic EQ'),
                (r'^Neutron 5 Sculptor', 'Shelving, BAX и broad tone'),
                (r'^Ozone 12 Clarity', 'Air, presence и high-frequency tone'),
                (r'^Ozone 12 Equalizer', 'Чистый parametric и dynamic EQ'),
                (r'^Ozone 12 Match EQ', 'Linear-phase и mastering EQ'),
                (r'^Ozone 12 Stabilizer', 'Чистый parametric и dynamic EQ'),
                (r'^Ozone 12 Stem EQ', 'Чистый parametric и dynamic EQ'),
                (r'^Ozone 12 Vintage EQ', 'Pultec и passive EQ'),
            ],
            'Low-end processing': [(r'^Ozone 12 Low End Focus', 'Kick, bass и body processors')],
            'Metering и utility': [
                (r'^Neutron 5 Visual Mixer', 'Workflow и session utilities'),
                (r'^Tonal Balance', 'Reference, loudness и spectrum'),
            ],
            'Modulation и stereo': [(r'^Ozone 12 Imager', 'M/S, stereo matrix и mono control')],
            'Saturation и color': [
                (r'^(Neutron 5|Ozone 12) Exciter', 'Harmonic enhancers'),
                (r'^Ozone 12 Vintage Tape', 'Tape machine'),
            ],
        },
        'moves': [
            (r'^Ozone 12 Bass Control', 'Low-end processing', 'Kick, bass и body processors'),
            (r'^Neutron 5 Phase', 'Modulation и stereo', 'Phase и time alignment'),
            (r'^Ozone 12 Master Rebalance', 'Creative FX и sound design', 'Stem separation и drum production'),
            (r'^Ozone 12 Dynamic EQ', 'EQ и tone shaping', 'Чистый parametric и dynamic EQ'),
        ],
        'default': {
            'Channel strips и macros': 'Современные универсальные strips',
            'Dynamics': 'Чистые и универсальные компрессоры',
            'EQ и tone shaping': 'Чистый parametric и dynamic EQ',
            'Metering и utility': 'Workflow и session utilities',
            'Modulation и stereo': 'M/S, stereo matrix и mono control',
            'Saturation и color': 'Harmonic enhancers',
        },
    },
    'TBProAudio': {
        'file': 'tbproaudio_shelf_map.json',
        'rules': {
            'Channel strips и macros': [
                (r'^CS5501', 'Console channel strips'),
                (r'^FinalLoud', 'Bus и mastering finishers'),
            ],
            'Dynamics': [
                (r'^(DynaRide|GainRider)', 'Leveling, riders и upward compression'),
                (r'^Impress', 'Чистые и универсальные компрессоры'),
                (r'^(LAxLimit|SLM2)', 'Brickwall limiters'),
            ],
            'EQ и tone shaping': [
                (r'^Euphonia', 'Shelving, BAX и broad tone'),
                (r'^(dEQ6|gEQ12|sTilt)', 'Чистый parametric и dynamic EQ'),
            ],
            'Metering и utility': [
                (r'^(ABLM|ISOL8)', 'Monitoring и translation'),
                (r'^(TBPAMeter|dpMeter|mvMeter)', 'Reference, loudness и spectrum'),
                (r'^(TBPAVolume|AMM2)', 'Workflow и session utilities'),
            ],
            'Modulation и stereo': [
                (r'^ST1', 'M/S, stereo matrix и mono control'),
                (r'^TBPAMove', 'Tremolo, autopan и rhythmic movement'),
            ],
            'Saturation и color': [(r'^GSat', 'Tube и transformer saturation')],
        },
        'moves': [
            (r'^DSEQ3', 'Cleanup и restoration', 'De-harsh и spectral repair'),
            (r'^TBPAClip', 'Dynamics', 'Clippers'),
        ],
        'default': {
            'Channel strips и macros': 'Современные универсальные strips',
            'Dynamics': 'Чистые и универсальные компрессоры',
            'EQ и tone shaping': 'Чистый parametric и dynamic EQ',
            'Metering и utility': 'Reference, loudness и spectrum',
            'Modulation и stereo': 'M/S, stereo matrix и mono control',
            'Saturation и color': 'Tube и transformer saturation',
        },
    },
    'Bogren Digital': {
        'file': 'bogren_shelf_map.json',
        'rules': {
            'Guitar и bass rigs': [
                (r'^Bass[Kk]nob', 'Bass amps, DI и multiband rigs'),
                (r'^IRDX', 'Pedals, cabinets и IR'),
                (r'^(Amp[Kk]nob|MLC)', HI),
            ],
        },
        'moves': [],
        'default': {'Guitar и bass rigs': HI},
    },
    'Neural DSP': {
        'file': 'neuraldsp_shelf_map.json',
        'rules': {
            'Guitar и bass rigs': [
                (r'^Parallax', 'Bass amps, DI и multiband rigs'),
                (r'^(Archetype|Fortin|Soldano)', HI),
            ],
        },
        'moves': [(r'^Mantra', 'Channel strips и macros', 'Vocal chains')],
        'default': {'Guitar и bass rigs': HI},
    },
}


def family_index():
    idx = {}
    for f in DB['families']:
        if ' — ' not in f['name']:
            idx.setdefault(f['category'], set()).add(f['name'])
    return idx


def build_vendor(vendor, cfg, target_by_cat):
    prefix = f'{vendor} — '
    out, stats = [], Counter()
    for p in DB['plugins']:
        if not p['family'].startswith(prefix):
            continue
        move = next(((c, f) for rx, c, f in cfg['moves'] if re.search(rx, p['name'])), None)
        if move:
            new_cat, target = move
            assert target in target_by_cat[new_cat], f'{p["name"]}: {target} нет в {new_cat}'
            out.append({'name': p['name'], 'to_category': new_cat,
                        'to_family': target, 'from_family': p['family']})
            stats[f'{new_cat} / {target}'] += 1
            continue
        cat = p['category']
        target = next((fam for rx, fam in cfg['rules'].get(cat, []) if re.search(rx, p['name'])), None)
        if not target:
            target = cfg['default'].get(cat)
        assert target, f'{p["name"]}: нет правила для категории {cat}'
        assert target in target_by_cat[cat], f'{p["name"]}: {target} нет в {cat}'
        out.append({'name': p['name'], 'to_category': cat,
                    'to_family': target, 'from_family': p['family']})
        stats[f'{cat} / {target}'] += 1
    path = ROOT / cfg['file']
    path.write_text(json.dumps({'version': DB['version'], 'placements': out},
                               ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f'{vendor}: {len(out)} плагинов, {len(stats)} семейств')
    return out


def build():
    idx = family_index()
    total = 0
    for vendor, cfg in VENDORS.items():
        total += len(build_vendor(vendor, cfg, idx))
    print(f'Всего: {total}')


if __name__ == '__main__':
    build()
