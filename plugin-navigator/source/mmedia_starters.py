"""Four conservative starting points for each added M Media product."""

MMEDIA_STARTERS = {
    'DUEL XT': [
        ('AMOUNT', '20–40%'),
        ('CHARGE', '25–40%'),
        ('ENERGY', '15–25%'),
        ('GAIN MATCH', 'On'),
    ],
    'AirXciter': [
        ('AIR', '10–20% на вокале'),
        ('OUTPUT', 'Level-match'),
        ('OVERSAMPLING', '4x'),
        ('BYPASS', 'Проверять в миксе'),
    ],
    'HarXciter': [
        ('DRIVE', '20–35%'),
        ('FREQUENCY SLIDER', 'По инструменту'),
        ('OUTPUT', 'Level-match'),
        ('RMS CALIBRATION', 'On'),
    ],
    'HarXciter XL': [
        ('DRIVE', '15–30%'),
        ('SATURATION MODE', 'Режим 1'),
        ('STEREO MODE', 'Full Stereo'),
        ('OUTPUT', 'Level-match'),
    ],
    'Flint': [
        ('COMPRESSION', '25–40%'),
        ('RELEASE', 'Среднее'),
        ('MIX', '100%'),
        ('LOOKAHEAD', 'Только при сильном сжатии'),
    ],
    'Super Awesome Drum Gate': [
        ('MAGIC', 'По самому громкому bleed'),
        ('HIT RECOVERY', 'По ghost notes'),
        ('THRESHOLD', 'По тихим полезным ударам'),
        ('SIDECHAIN', 'On, если есть key'),
    ],
    'Percussive': [
        ('LOW GAIN', '+1…+2 dB'),
        ('LOW-MID GAIN', '0…−2 dB'),
        ('DRIVE MODE', 'Mode I'),
        ('ATTACK', '+10–20%'),
    ],
    'Lo-Fi': [
        ('LO-FI', '15–30%'),
        ('CRACKLE', '0–10%'),
        ('RESO', 'По вкусу'),
        ('MIX', '100%'),
    ],
    '808 AUTHORITY': [
        ('SUB FOCUS', '20–30%'),
        ('TRANSLATE', '25–40%'),
        ('TAIL TIGHTEN', '20–30%'),
        ('MONO LOCK', 'On'),
    ],
    'DARK AUTHORITY': [
        ('CORRUPT', '15–25%'),
        ('DOMINION', '20–35%'),
        ('POSSESS', '0–15%'),
        ('OUTPUT', 'Level-match'),
    ],
    'MENACE': [
        ('MENACE', '15–30%'),
        ('MIX', '100%'),
        ('OUTPUT', 'Level-match'),
        ('BYPASS', 'Проверять в контексте'),
    ],
    'Emulsion': [
        ('MODEL', 'GREEN или GOLD'),
        ('DRIVE', 'Около нуля'),
        ('THD', 'Малые значения'),
        ('OUTPUT', 'Level-match'),
    ],
    'TIMBRAL BOX': [
        ('INPUT', 'По VU, около −12 dBFS'),
        ('BASS SAT MODE', 'A'),
        ('COMPRESSOR MODE', 'FULL MIX на мастере'),
        ('AUTOGAIN', 'On'),
    ],
    'Ultimate Cymbals And Rooms': [
        ('SMOOTH', '20–35%'),
        ('TAME', '10–20%'),
        ('BLOOM', '10–25%'),
        ('OUTPUT', 'Level-match'),
    ],
    'Ultimate Kick': [
        ('SUB', '15–25%'),
        ('IMPACT', '20–30%'),
        ('CLICK', '10–20%'),
        ('HEAT', '0–20%'),
    ],
    'Ultimate Toms': [
        ('FREQUENCY', 'По самой мутной ноте'),
        ('CLEAN', '20–30%'),
        ('ATTACK', '15–25%'),
        ('TIGHTEN', '15–25%'),
    ],
}
