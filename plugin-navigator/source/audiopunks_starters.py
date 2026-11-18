"""Starting values for the eight Audiopunks Everything Bundle cards.

Each starter name matches audiopunks_controls.py exactly. Values are practical
starting points from the official manuals; where the manual gives no numeric
range, the value is deliberately qualitative.
"""

AUDIOPUNKS_STARTERS = {
    'Buenos': [
        ('Effect Card Slot', 'Buenos Notches'),
        ('Main Encoder', 'Малая/средняя глубина'),
        ('Secondary Encoder', 'Среднее положение'),
        ('Bypass Switch', 'Off — эффект включён'),
    ],
    'Ecoplate Reverb': [
        ('Decay / Length', '1.5–3 с'),
        ('Width', '100%'),
        ('Mix', '15–25% (insert)'),
        ('Pre-Delay (ms)', '15–30 мс'),
    ],
    'Mongrel Rack': [
        ('Rack Input', 'С headroom'),
        ('Rack Mix', '100%, затем parallel по вкусу'),
        ('Insert Order', '2–3 процессора для старта'),
        ('Rack Bypass', 'Off — рэк включён'),
    ],
    'SansAmp Rack': [
        ('Engine: Classic / PSA-1', 'Classic'),
        ('LEAD / NORMAL / BASS', 'NORMAL'),
        ('DRIVE', '12 часов'),
        ('Mix', '100% для полного драйва'),
    ],
    'Spectra 610 Complimiter': [
        ('Mode: Peak Limiting / Compression + Limiting / Compression Only', 'Compression + Limiting'),
        ('Vintage / Modern', 'Vintage для барабанов'),
        ('Slope (Ratio 1.1:1–100:1)', '4:1–8:1'),
        ('Mix', '70–100%'),
    ],
    'Tape Eater': [
        ('Chew Artefact Amount', '20–30%'),
        ('Chew Depth', 'Малая/средняя'),
        ('Magnetosis', '10–20%'),
        ('Internal Mix', '100%'),
    ],
    'Telefunken Echomixer': [
        ('Input Level (Gain IN)', '−18…−22 dBFS по LED'),
        ('Channel A Enable', 'On'),
        ('Reverb Mix', '15–30%'),
        ('Spring Tank Selector', 'Hammond IV'),
    ],
    'The Great British Spring': [
        ('Length (Reverb Time)', 'Среднее'),
        ('Pre-Delay (ms)', '20–40 мс'),
        ('Dry/Wet Mix', '15–25%'),
        ('Low-Pass Filter', '8–12 kHz'),
    ],
}
