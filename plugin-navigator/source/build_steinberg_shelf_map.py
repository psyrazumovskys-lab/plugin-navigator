"""Раскладка полок Steinberg по смысловым семействам.

92 плагина в 11 полках «Steinberg Media Technologies — …». Правила собраны по
справочнику плагинов Cubase (steinberg.help) и проверены на спорных моделях:
Raiser — это лимитер, Squasher — многополосный компрессор, VST Amp Rack —
набор усилителей, MixerDelay — выравнивание времени, а не задержка-эффект.
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DB_PATH = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / 'plugin_navigator_database.json'
DB = json.loads(DB_PATH.read_text(encoding='utf-8'))
OUT = ROOT / 'steinberg_shelf_map.json'

RULES = {
    'EQ и tone shaping': [
        (r'^(AutoFilter|DualFilter|MorphFilter|StepFilter|WahWah|Underwater)', 'Фильтры и resonators'),
        (r'^EQ-P1A', 'Pultec и passive EQ'),
        (r'^(DJ-Eq)', 'Shelving, BAX и broad tone'),
        (r'^ToneBooster', 'Air, presence и high-frequency tone'),
        (r'^(EQ-M5|Frequency|GEQ-10|GEQ-30|StudioEQ)', 'Чистый parametric и dynamic EQ'),
    ],
    'Dynamics': [
        (r'^(EnvelopeShaper|UltraShaper)', 'Broadband transient shaping'),
        (r'^(Expander|Gate|MidiGate|MultibandExpander)', 'Gate и expander'),
        (r'^MultibandEnvelopeShaper', 'Frequency-dependent transient shaping'),
        (r'^(MultibandCompressor|Squasher)', 'Multiband и spectral dynamics'),
        (r'^(Black Valve|Tube Compressor)', 'Vari-mu и tube compression'),
        (r'^VintageCompressor', 'Diode-bridge и vintage compression'),
        (r'^(Brickwall Limiter|Limiter|Maximizer|Raiser)', 'Brickwall limiters'),
        (r'^(VoxComp|VSTDynamics)', 'Чистые и универсальные компрессоры'),
    ],
    'Modulation и stereo': [
        (r'^(AutoPan|Tremolo|Chopper|Tranceformer|Metalizer|FX Modulator)', 'Tremolo, autopan и rhythmic movement'),
        (r'^(Chorus|StudioChorus|Flanger|Phaser|Vibrato|Rotary|RingModulator)', 'Chorus, flanger и phaser'),
        (r'^(Cloner|Imager|StereoEnhancer|MonoToStereo)', 'Doubling и widening'),
        (r'^Renderer for Dolby Atmos', 'M/S, stereo matrix и mono control'),
    ],
    'Metering и utility': [
        (r'^SuperVision', 'Reference, loudness и spectrum'),
        (r'^(Mix6To2|Mix8To2|AmbiConverter|SMPTEGenerator|TestGenerator|Volume|Tuner|VST Connect)', 'Workflow и session utilities'),
    ],
    'Delay': [
        (r'^MultiTap Delay', 'Multi-tap и layered delays'),
        (r'^(MonoDelay|StereoDelay|PingPongDelay|StudioDelay|ModMachine)', 'Универсальные и character delays'),
    ],
    'Reverb': [
        (r'^REVerence', 'Convolution, rooms и monitoring spaces'),
        (r'^Shimmer', 'Creative и granular spaces'),
        (r'^(REVelation|RoomWorks|RoomWorks SE)', 'Algorithmic reverbs'),
    ],
    'Channel strips и macros': [
        (r'^VocalChain', 'Vocal chains'),
    ],
    'Guitar и bass rigs': [
        (r'^VST Bass Amp', 'Bass amps, DI и multiband rigs'),
        (r'^VST Amp Rack', 'High-gain guitar amps и suites'),
        (r'^AmpSimulator', 'Clean, crunch и boutique guitar amps'),
    ],
    'Saturation и color': [
        (r'^DaTube', 'Tube и transformer saturation'),
        (r'^Magneto', 'Tape machine'),
        (r'^(Bitcrusher|Grungelizer)', 'Cassette и lo-fi'),
        (r'^(Distortion|Distroyer|Quadrafuzz|SoftClipper)', 'Overdrive, distortion и fuzz'),
    ],
    'Creative FX и sound design': [
        (r'^LoopMash', 'Spectral, granular и glitch'),
        (r'^(PitchShifter|Vocoder)', 'Vocal pitch, formant и resynthesis'),
    ],
    'Cleanup и restoration': [
        (r'^Pitch Correct', 'Pitch correction'),
    ],
}

MOVES = [
    # Дизеринг — не канал-стрип, а утилита экспорта.
    (r'^Lin Dither', 'Metering и utility', 'Workflow и session utilities'),
    # Сдвиг канала для выравнивания фазы/времени — это не «дилей-эффект».
    (r'^MixerDelay', 'Modulation и stereo', 'Phase и time alignment'),
    # Субоктава — гитарная педаль по смыслу.
    (r'^Octaver', 'Guitar и bass rigs', 'Pedals, cabinets и IR'),
]

DEFAULT = {
    'EQ и tone shaping': 'Чистый parametric и dynamic EQ',
    'Dynamics': 'Чистые и универсальные компрессоры',
    'Modulation и stereo': 'Chorus, flanger и phaser',
    'Metering и utility': 'Workflow и session utilities',
    'Delay': 'Универсальные и character delays',
    'Reverb': 'Algorithmic reverbs',
    'Channel strips и macros': 'Современные универсальные strips',
    'Guitar и bass rigs': 'Clean, crunch и boutique guitar amps',
    'Saturation и color': 'Overdrive, distortion и fuzz',
    'Creative FX и sound design': 'Spectral, granular и glitch',
    'Cleanup и restoration': 'Noise, breath и de-reverb',
}


def build():
    target_by_cat = {}
    for f in DB['families']:
        if ' — ' not in f['name']:
            target_by_cat.setdefault(f['category'], set()).add(f['name'])

    out, stats = [], Counter()
    for p in DB['plugins']:
        if not p['family'].startswith('Steinberg Media Technologies'):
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
    print(f'Steinberg: {len(out)} плагинов, {len(stats)} семейств')
    for key, n in stats.most_common():
        print(f'{n:4d}  {key}')
    return out


if __name__ == '__main__':
    build()
