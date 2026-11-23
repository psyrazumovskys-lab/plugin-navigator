"""Four curated use tags for every Kilohearts and Analog Obsession card.

Every pair is an existing source/task combination from the 33-source taxonomy.
Category defaults keep the layer consistent; product overrides cover tools whose
job is narrower than their category (gates, transient shapers, de-essers, amps).
"""

_EQ = [('Lead Vocal', 'EQ / тон'), ('Bass Guitar', 'EQ / тон'),
       ('Drum Bus', 'EQ / тон'), ('Mix Bus / Stereo Bus', 'EQ / тон')]
_COMP = [('Lead Vocal', 'Компрессия / уровень'), ('Bass Guitar', 'Компрессия / уровень'),
         ('Drum Bus', 'Компрессия / уровень'), ('Mix Bus / Stereo Bus', 'Компрессия / уровень')]
_SAT = [('Vocal Bus', 'Сатурация / цвет'), ('Drum Bus', 'Сатурация / цвет'),
        ('Bass Guitar', 'Сатурация / цвет'), ('Mix Bus / Stereo Bus', 'Сатурация / цвет')]
_STRIP = [('Lead Vocal', 'Channel strip / macro'), ('Bass Guitar', 'Channel strip / macro'),
          ('Drum Bus', 'Channel strip / macro'), ('Vocal Bus', 'Channel strip / macro')]
_MOD = [('Backing Vocals', 'Модуляция / ширина'), ('Synth Lead / Pluck / Arp', 'Модуляция / ширина'),
        ('Pads / Textures', 'Модуляция / ширина'), ('Electric Piano / Keys / Organ', 'Модуляция / ширина')]
_DELAY = [('Lead Vocal', 'Delay / echo'), ('Electric Guitar', 'Delay / echo'),
          ('Synth Lead / Pluck / Arp', 'Delay / echo'), ('Toms', 'Delay / echo')]
_REVERB = [('Lead Vocal', 'Reverb / пространство'), ('Малый барабан / Snare / Clap', 'Reverb / пространство'),
           ('Pads / Textures', 'Reverb / пространство'), ('Toms', 'Reverb / пространство')]
_CREATIVE = [('FX / Transitions / Sound Design', 'Creative FX'), ('Samples / Loops', 'Creative FX'),
             ('Drum Loop', 'Creative FX'), ('Acoustic Piano', 'Creative FX')]
_CLEAN = [('Lead Vocal', 'Де-эссер / sibilance'), ('Backing Vocals', 'Де-эссер / sibilance'),
          ('Overheads', 'Убрать резкость / de-harsh'), ('Speech / Podcast / Dialog', 'Шумодав / denoise')]
_LOW = [('Бочка / Kick', 'Низ / фундамент'), ('808 / Sub Bass', 'Низ / фундамент'),
        ('Bass Guitar', 'EQ / тон'), ('Mix Bus / Stereo Bus', 'EQ / тон')]
_GUITAR = [('Electric Guitar', 'Amp / cabinet / pedal'), ('Bass Guitar', 'Amp / cabinet / pedal'),
           ('Guitar Bus', 'EQ / тон'), ('Electric Guitar', 'Компрессия / уровень')]
_TRANS = [('Бочка / Kick', 'Транзиенты'), ('Малый барабан / Snare / Clap', 'Транзиенты'),
          ('Toms', 'Транзиенты'), ('Room Microphones', 'Транзиенты')]
_GATE = [('Бочка / Kick', 'Gate / expander'), ('Малый барабан / Snare / Clap', 'Gate / expander'),
         ('Toms', 'Gate / expander'), ('Electric Guitar', 'Gate / expander')]
_LIMIT = [('Mix Bus / Stereo Bus', 'Limiter / clipper'), ('Premaster / Mastering', 'Limiter / clipper'),
          ('Drum Bus', 'Limiter / clipper'), ('Speech / Podcast / Dialog', 'Limiter / clipper')]

_DEFAULT = {
    'Dynamics': _COMP,
    'EQ и tone shaping': _EQ,
    'Saturation и color': _SAT,
    'Channel strips и macros': _STRIP,
    'Modulation и stereo': _MOD,
    'Delay': _DELAY,
    'Reverb': _REVERB,
    'Creative FX и sound design': _CREATIVE,
    'Metering и utility': [],
    'Cleanup и restoration': _CLEAN,
    'Low-end processing': _LOW,
    'Guitar и bass rigs': _GUITAR,
}

_OVERRIDES = {
    'kHs Gate': _GATE,
    'kHs Gain': _EQ,
    'SweetDrums': [('Бочка / Kick', 'Компрессия / уровень'), ('Малый барабан / Snare / Clap', 'Компрессия / уровень'), ('Drum Bus', 'Компрессия / уровень'), ('Drum Bus', 'Сатурация / цвет')],
    'kHs Transient Shaper': _TRANS,
    'kHs Limiter': _LIMIT,
    'kHs Compressor': _COMP,
    'kHs Compactor': _COMP,
    'kHs Convolver': _REVERB,
    'kHs Reverb': _REVERB,
    'kHs Delay': _DELAY,
    'kHs Dual Delay': _DELAY,
    'kHs Chorus': _MOD, 'kHs Ensemble': _MOD, 'kHs Flanger': _MOD, 'kHs Phaser': _MOD,
    'kHs Pitch Shifter': _CREATIVE, 'kHs Frequency Shifter': _CREATIVE,
    'kHs Formant Filter': _CREATIVE, 'kHs Ring Mod': _CREATIVE,
    'kHs Tape Stop': _CREATIVE, 'kHs Trance Gate': _CREATIVE,
    'kHs Stereo': _MOD, 'kHs Channel Mixer': _MOD, 'kHs Haas': _MOD,
    'Carve EQ': _EQ, 'Slice EQ': _EQ,
    'Snap Heap': _CREATIVE, 'Multipass': _CREATIVE,
    'KABIN': _GUITAR, 'JAMP': _GUITAR, 'BlackShow': _GUITAR, 'BlackVibe': _GUITAR,
    'AHEAD': _GUITAR, 'PEDALz': _GUITAR, 'GUNNER': _GUITAR, 'OverDiver': _GUITAR,
    'DoDoD': _GUITAR, 'PigPie': _GUITAR, 'Zupaa': _GUITAR,
    'TRAX': _TRANS, 'ReLife': _TRANS, 'REALIZER': _TRANS, 'FetSnap': _TRANS, 'ATTRACTOR': _TRANS,
    'DrGate': _GATE,
    'LOADES': _CLEAN, 'SweetVox': _CLEAN,
    'TUBA': _SAT, 'LOVEND': _LOW,
    'Room041': _REVERB,
    'LALA': _COMP, 'YALA': _COMP, 'Kolin': _COMP, 'KolinMB': _COMP,
    'BUSTER': _COMP, 'BUSTERse': _COMP, 'Britpressor': _COMP, 'dBComp': _COMP,
    'EDComp': _COMP, 'FetCB': _COMP, 'FETish': _COMP, 'OSS': _COMP,
    'SPECOMP': _COMP, 'VariMoon': _COMP,
}

VENDOR_USES = {}
from vendor_expansion_data import ANALOG_OBSESSION, KILOHEARTS

for _vendor, _entries in (('Kilohearts', KILOHEARTS), ('Analog Obsession', ANALOG_OBSESSION)):
    for _name, _entry in _entries.items():
        _uses = _OVERRIDES.get(_name) or _DEFAULT.get(_entry['cat'])
        if not _uses:
            _uses = _STRIP
        VENDOR_USES[_name] = list(_uses[:4])
