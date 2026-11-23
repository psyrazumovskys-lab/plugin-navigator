"""Starting values for the sixteen Zynaptiq ZAP VI cards.

Every starter name matches zynaptiq_controls.py exactly. Values are conservative
starting points from the official manuals and product pages; where no numeric
range is published, the value is deliberately qualitative.
"""

ZYNAPTIQ_STARTERS = {
    'LOUD': [
        ('MODE', 'CLEAN'),
        ('DRIVE', '20–40% на треке'),
        ('TONE', 'По центру'),
        ('AGC', 'On'),
    ],
    'WIDE': [
        ('ALGORITHM MODE', 'Stereo Mode A'),
        ('WIDTH', '20–30%'),
        ('DECORRELATE', 'Малые/средние'),
        ('MONO', 'Проверять перед финалом'),
    ],
    'INTENSITY 2': [
        ('INTENSITY', '30–50%'),
        ('ALGORITHM', 'SMOOTH'),
        ('SATURATE', 'Off'),
        ('AGC', 'On'),
    ],
    'BALANCE': [
        ('EQ AMOUNT', '20–40%'),
        ('SLOPE', 'Около 3 dB/oct'),
        ('BASS', '0'),
        ('WET GAIN', 'Level-match'),
    ],
    'PUNCH': [
        ('PUNCH', '30–50%'),
        ('RELEASE', 'Коротко/средне'),
        ('ALGORITHM', 'CRYSTAL'),
        ('CLIPPER', 'Off'),
    ],
    'PITCHSHIFT PRO': [
        ('ALGORITHM', 'CONFORM'),
        ('PITCH', '±1–12 полутонов'),
        ('FORMANT LINK', 'On для вокала'),
        ('MIX', '100%'),
    ],
    'MORPH 3 PRO': [
        ('X/Y MORPH', 'Центр'),
        ('TRANSIENT BYPASS', '50–100%'),
        ('FORMANTS', '0'),
        ('REVERB MIX', '0–20%'),
    ],
    'WORMHOLE': [
        ('SHIFT MODE', 'DETUNE A/B'),
        ('PITCH', 'Малые интервалы'),
        ('REVERB MIX', '15–35%'),
        ('FX BLEND', '50%'),
    ],
    'UNMIX::DRUMS': [
        ('DRUM LEVEL', '0 dB'),
        ('THRESHOLD', 'По центру'),
        ('BOOST MODE', 'SMOOTH'),
        ('BASS SYNTH', '0'),
    ],
    'ADAPTIVERB': [
        ('REVERB MODEL', 'RAY TRACING'),
        ('REVERB MIX', '15–30%'),
        ('HCF AMOUNT', '40–60%'),
        ('FREEZE', 'Off'),
    ],
    'PITCHMAP': [
        ('THRESHOLD', 'Максимум для коррекции'),
        ('FEEL', '50%'),
        ('PURIFY', '50%'),
        ('ALGORITHM', 'NATURAL'),
    ],
    'PITCHMAP::COLORS': [
        ('MODE', 'SICK'),
        ('SCALE SHIFT', '0'),
        ('FORMANT GAMMA', '0–30%'),
        ('TRANSIENT BYPASS', '50–100%'),
    ],
    'ORANGE VOCODER IV': [
        ('VOCODER ALGORITHM', 'SPEECH MODEL DETAILED'),
        ('HF UV', '20–40%'),
        ('SYNTH / AUX', 'SYNTH'),
        ('PITCH-Q MODE', 'Off, если не нужен'),
    ],
    'UNVEIL': [
        ('FOCUS', '60–80%'),
        ('t/f REFRACT', '20–40%'),
        ('PRESENCE', '20–40%'),
        ('TRANSIENT THRESH', 'По самым громким атакам'),
    ],
    'UNFILTER': [
        ('INTENSITY', '30–50%'),
        ('BIAS', 'По центру'),
        ('HIGH-PASS', '20–40 Hz'),
        ('OUTPUT LIMITER', 'On для batch'),
    ],
    'UNCHIRP': [
        ('DECHIRPING AMOUNT', '30–50%'),
        ('MUSICAL NOISE REDUCTION', '20–40%'),
        ('TRANSIENT THRESHOLD', 'По атакам'),
        ('SYNC', '20–40%'),
    ],
    'SUBSPACE': [
        ('PRESET A', 'On'),
        ('DRY/WET MIX', '15–25% на send'),
        ('SEND MODE', 'Off для insert'),
        ('PRESET C', 'Другой характер хвоста'),
    ],
    'ORANGE VOCODER NANO': [
        ('ALGORITHM', 'Advanced LPC-35 Medium'),
        ('FORMANT', '0'),
        ('SYNTH CUTOFF', '2–4 kHz'),
        ('GLIDE', '50–100 ms'),
    ],
}
