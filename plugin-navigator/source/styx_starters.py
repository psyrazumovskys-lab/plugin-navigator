"""Starting values for the five added Styx Audio cards.

Names match styx_controls.py exactly. Values are conservative mix starting
points from the official Audioloom product pages.
"""

STYX_STARTERS = {
    'Hall of Fame': [
        ('SPACE', '15–30%'),
        ('DRIVE', '10–20%'),
        ('SC COMP', 'Среднее положение'),
        ('MIX', '100% на send'),
    ],
    'Satori Channel': [
        ('SATURATION MODE', 'Ed'),
        ('COMPRESSOR AMOUNT', '2–4 dB gain reduction'),
        ('EQ MIX', '100%'),
        ('LEVEL MATCH', 'On при настройке'),
    ],
    'Slap Happy': [
        ('DELAY', '80–110 мс'),
        ('SLAP AMOUNT', '15–25%'),
        ('WIDTH', '50–100%'),
        ('SC COMP', 'Среднее'),
    ],
    'Spring Time': [
        ('SPRING AMOUNT', '15–30% на вокале'),
        ('WIDTH', '40–70%'),
        ('SC COMP', '20–40%'),
        ('PAN DEPTH', 'Малые значения'),
    ],
    'Zen Stage': [
        ('MODE', 'SUSTAINED для мелодики'),
        ('GAIN STAGE', 'Нажать на громком участке'),
        ('SAFETY LIMITER', 'On'),
        ('LIMIT LED', 'Следить при настройке'),
    ],
}
