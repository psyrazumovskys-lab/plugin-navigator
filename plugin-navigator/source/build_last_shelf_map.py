"""Последние 31 вендорская полка (48 плагинов) — в смысловые семейства.

Явная таблица по именам: полки маленькие и разнородные, правило-регулярка
на вендора тут только запутала бы. Проверено по описаниям продуктов:
KORG Durban — басовый процессор, Rosario — гитарный amp-sim, Zurich — блок
из 26 эффектов; Gateway — amp-modeler NAM; VOXITY — вокальная цепочка.
"""
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DB_PATH = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / 'plugin_navigator_database.json'
DB = json.loads(DB_PATH.read_text(encoding='utf-8'))
OUT = ROOT / 'last_shelves_map.json'

PLACEMENTS = {
    # Antares
    'Auto-Key 2': ('Metering и utility', 'Workflow и session utilities'),
    'Auto-Tune Pro': ('Cleanup и restoration', 'Pitch correction'),
    # Atkinson Advanced Modeling (NAM)
    'Gateway': ('Guitar и bass rigs', 'Clean, crunch и boutique guitar amps'),
    # Cymatics
    'Cymatics Voxity': ('Channel strips и macros', 'Vocal chains'),
    # KORG Gadget
    'Durban': ('Guitar и bass rigs', 'Bass amps, DI и multiband rigs'),
    'Rosario': ('Guitar и bass rigs', 'High-gain guitar amps и suites'),
    'Zurich': ('Creative FX и sound design', 'Modular и multi-FX'),
    # Leapwing
    'DynOne3': ('Dynamics', 'Multiband и spectral dynamics'),
    'CenterOne': ('Modulation и stereo', 'M/S, stereo matrix и mono control'),
    'StageOne2': ('Modulation и stereo', 'Doubling и widening'),
    # Mastering the Mix
    'LIMITER': ('Dynamics', 'Brickwall limiters'),
    'LEVELS': ('Metering и utility', 'Reference, loudness и spectrum'),
    'REF SEND': ('Metering и utility', 'Reference, loudness и spectrum'),
    'REFERENCE 3': ('Metering и utility', 'Reference, loudness и spectrum'),
    'FASTERMASTER': ('Channel strips и macros', 'Bus и mastering finishers'),
    'ANIMATE': ('Creative FX и sound design', 'Modular и multi-FX'),
    'STEREOVAULT': ('Modulation и stereo', 'M/S, stereo matrix и mono control'),
    'BASSROOM': ('Low-end processing', 'Kick, bass и body processors'),
    'FUSER': ('EQ и tone shaping', 'Чистый parametric и dynamic EQ'),
    'MIXROOM': ('EQ и tone shaping', 'Чистый parametric и dynamic EQ'),
    'RESO': ('EQ и tone shaping', 'Чистый parametric и dynamic EQ'),
    # Mercuriall / Overloud
    'Ampbox': ('Guitar и bass rigs', 'High-gain guitar amps и suites'),
    'TH-U': ('Guitar и bass rigs', 'High-gain guitar amps и suites'),
    'Gem ECHOSON': ('Delay', 'Multi-tap и layered delays'),
    'Gem OTD-2': ('Delay', 'Pitch, granular и lo-fi delays'),
    'Gem Comp G': ('Dynamics', 'VCA и bus-компрессоры'),
    'Gem Comp160': ('Dynamics', 'VCA и bus-компрессоры'),
    'Gem Modula': ('Modulation и stereo', 'Chorus, flanger и phaser'),
    'Gem FUSE': ('Saturation и color', 'Console, preamp и analog path'),
    'Gem Sculptube': ('Saturation и color', 'Tube и transformer saturation'),
    'Gem EQ495': ('EQ и tone shaping', 'Shelving, BAX и broad tone'),
    'Gem EQP': ('EQ и tone shaping', 'Pultec и passive EQ'),
    # Scaler / SoundToys / Soundshed / Toontrack
    'Scaler 3 Audio': ('Metering и utility', 'Workflow и session utilities'),
    'LittleRadiator': ('Saturation и color', 'Tube и transformer saturation'),
    'LittleMicroShift': ('Modulation и stereo', 'Doubling и widening'),
    'Soundshed Guitar': ('Guitar и bass rigs', 'Clean, crunch и boutique guitar amps'),
    'Toontrack Audio Sender': ('Metering и utility', 'Workflow и session utilities'),
    # Valhalla
    'ValhallaDelay': ('Delay', 'Универсальные и character delays'),
    'ValhallaFreqEcho': ('Delay', 'Pitch, granular и lo-fi delays'),
    'ValhallaUberMod': ('Delay', 'Универсальные и character delays'),
    'ValhallaSpaceModulator': ('Modulation и stereo', 'Chorus, flanger и phaser'),
    'ValhallaPlate': ('Reverb', 'Plate и chamber reverbs'),
    'ValhallaRoom': ('Reverb', 'Algorithmic reverbs'),
    'ValhallaShimmer': ('Reverb', 'Creative и granular spaces'),
    'ValhallaSupermassive': ('Reverb', 'Creative и granular spaces'),
    'ValhallaVintageVerb': ('Reverb', 'Algorithmic reverbs'),
    # Xfer / Youlean
    'Serum 2 FX': ('Creative FX и sound design', 'Modular и multi-FX'),
    'Youlean Loudness Meter 2': ('Metering и utility', 'Reference, loudness и spectrum'),
}


def main():
    idx = {}
    for f in DB['families']:
        if ' — ' not in f['name']:
            idx.setdefault(f['category'], set()).add(f['name'])

    shelves = [p for p in DB['plugins'] if ' — ' in p['family']]
    names = {p['name'] for p in shelves}
    missing = names - set(PLACEMENTS)
    extra = set(PLACEMENTS) - names
    assert not missing, f'нет правил: {sorted(missing)}'
    assert not extra, f'лишние правила: {sorted(extra)}'

    out, stats = [], Counter()
    for p in shelves:
        cat, fam = PLACEMENTS[p['name']]
        assert fam in idx[cat], f'{p["name"]}: {fam} нет в {cat}'
        out.append({'name': p['name'], 'to_category': cat,
                    'to_family': fam, 'from_family': p['family']})
        stats[f'{cat} / {fam}'] += 1

    OUT.write_text(json.dumps({'version': DB['version'], 'placements': out},
                              ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f'Последние полки: {len(out)} плагинов, {len(stats)} семейств')


if __name__ == '__main__':
    main()
