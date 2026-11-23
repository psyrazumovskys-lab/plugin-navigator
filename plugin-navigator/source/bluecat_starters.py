"""Four conservative starting points for each Blue Cat Audio card.

Every starter name matches bluecat_controls.py exactly. Values are qualitative
or range-based because Blue Cat exposes different ranges in different skins and
versions; no preset value is presented as a factory default.
"""

BLUECAT_STARTERS = {
    'Dynamics 4': [
        ('THRESHOLD', '3–6 dB gain reduction'),
        ('RATIO', '2:1–4:1'),
        ('ATTACK', '10–30 ms'),
        ('RELEASE', '100–250 ms'),
    ],
    'Protector 2': [
        ('PRE-GAIN', '1–3 dB'),
        ('KNEE', '0–6 dB'),
        ('LOOK-AHEAD', '5–10 ms'),
        ('POST-GAIN', '−0.3 dBFS'),
    ],
    'MB-5 Dynamix 2': [
        ('BANDS', '3'),
        ('CROSSOVER FREQUENCY', '120 Hz / 2 kHz'),
        ('RATIO', '2:1–4:1'),
        ('OUTPUT LIMITER', 'On'),
    ],
    'MB-7 Mixer 2': [
        ('BANDS', '3–4'),
        ('CROSSOVER SLOPE', '24–48 dB/oct'),
        ('BAND GAIN', '0 dB'),
        ('MONO/MID-SIDE', 'Mono check'),
    ],
    'Liny EQ 5': [
        ('BAND 1 GAIN', '0 dB'),
        ('BAND 4 GAIN', '0 dB'),
        ('RANGE', '10 dB'),
        ('AUTO GAIN', 'On'),
    ],
    'DP Meter Pro 4': [
        ('K-SYSTEM', 'K-14'),
        ('HISTOGRAM TIME', '30–120 s'),
        ('ENVELOPE SOURCE', 'Peak'),
        ('MIDI CC OUTPUT', 'Назначить CC'),
    ],
    'FreqAnalyst Pro 2': [
        ('ANALYSIS MODE', 'Average'),
        ('SLOPE', '−4.5 dB/oct'),
        ('MEMORY SLOT', 'A'),
        ('FREEZE', 'Off'),
    ],
    'FreqAnalyst Multi 2': [
        ('CURVES', '2'),
        ('DIFF VIEW', 'On'),
        ('SLOPE', '−4.5 dB/oct'),
        ('MEMORY A/B', 'A/B'),
    ],
    'StereoScope Pro 2': [
        ('DISPLAY MODE', '3D waterfall'),
        ('CORRELATION', 'Смотреть среднее'),
        ('WIDTH', 'Сравнить до/после'),
        ('FREEZE', 'Off'),
    ],
    'StereoScope Multi 2': [
        ('CURVES', '2–4'),
        ('DIFF VIEW', 'On'),
        ('CORRELATION', 'Смотреть минимум'),
        ('FREEZE', 'Off'),
    ],
    'Oscilloscope Multi 2': [
        ('DISPLAY MODE', 'Trigger'),
        ('TRIGGER LEVEL', 'По атаке'),
        ('TIME BASE', 'По источнику'),
        ('LATENCY COMPENSATION', 'On'),
    ],
    'Remote Control 3': [
        ('ROWS', '4'),
        ('COLUMNS', '4'),
        ('WIDGET TYPE', 'Knob'),
        ('MIDI THRU', 'Off'),
    ],
    'PatchWork': [
        ('PARALLEL CHAINS', '2'),
        ('BUILT-IN FX', 'EQ + компрессор'),
        ('OVERSAMPLING', '2x'),
        ('DRY/WET', '100%'),
    ],
    'PatchWork Synth': [
        ('INSTRUMENT SLOTS', '2–4'),
        ('AUX OUTPUTS', 'On для мульти-аута'),
        ('POST FX', 'EQ + reverb'),
        ('MIDI INPUT', 'All channels'),
    ],
    'Connector': [
        ('MODE', 'APP'),
        ('PACKET SIZE', 'Auto'),
        ('SEND CLOCK', 'Off'),
        ('LATENCY COMPENSATION', 'On'),
    ],
    'Fader Hub': [
        ('SEND TO NETWORK', 'On'),
        ('NETWORK LATENCY COMPENSATION', 'Off для живой игры'),
        ('MULTICHANNEL MODE', 'On для записи'),
        ('MULTICORE', 'On'),
    ],
    "Plug'n Script": [
        ('SCRIPT SLOT', 'Готовый скрипт'),
        ('JIT COMPILATION', 'On'),
        ('PRESET', 'Сохранить'),
        ('EXPORT', 'После отладки'),
    ],
    "Plug'n Script Synth": [
        ('SCRIPT SLOT', 'Sin synth'),
        ('MIDI INPUT', 'All channels'),
        ('JIT COMPILATION', 'On'),
        ('OUTPUT', 'Level-match'),
    ],
    'Late Replies': [
        ('BASE DELAY', '1/4'),
        ('SYNC MODE', 'Host'),
        ('FEEDBACK', '20–40%'),
        ('OUTPUT LIMITER', 'On'),
    ],
    'Destructor': [
        ('DRIVE', '20–40%'),
        ('DYNAMICS', '30–50%'),
        ('OVERSAMPLING', '4x'),
        ('OUTPUT LIMITER', 'On'),
    ],
    'Axiom': [
        ('AMP A/B', 'A'),
        ('AMP GAIN', 'По пресету'),
        ('STEREO SPREAD', '0–20%'),
        ('LIMITER', 'On'),
    ],
    'AcouFiend': [
        ('DRY/WET', '50–70%'),
        ('HARMONIC', '1–3'),
        ('FADE IN', '200–500 ms'),
        ('ATTACK SENSITIVITY', 'Средне'),
    ],
    'Re-Guitar': [
        ('SOURCE PICKUP', 'Single Coil или Humbucker'),
        ('PICKUP MIX', '100%'),
        ('HOLLOW BODY', 'Off'),
        ('GAIN', 'Level-match'),
    ],
    'Re-Head': [
        ('WIDTH', '70%'),
        ('HEAD RESPONSE', '100%'),
        ('BINAURAL', 'On'),
        ('ITD/HAAS', '20–40%'),
    ],
    'Hot Tuna': [
        ('REFERENCE FREQUENCY', '440 Hz'),
        ('DIM/MUTE', '50–100% на сцене'),
        ('TUNER BYPASS', 'Off после настройки'),
        ('IN-TUNE INDICATOR', 'Добиться центра'),
    ],
    'Miaow Wah': [
        ('WAH MODEL', 'Cry Baby'),
        ('POSITION', '50%'),
        ('AUTO WAH', 'Off'),
        ('DEPTH', '40–60%'),
    ],
    'PolyVibe': [
        ('MODE', 'Classic'),
        ('INTENSITY', '100%'),
        ('DEPTH', '60–80%'),
        ('RATE', '1 Hz'),
    ],
    'Spinal Vibe': [
        ('SPEED', 'Slow'),
        ('SPEAKERS', '1'),
        ('CROSSOVER', '800 Hz'),
        ('MIX', '60–80% для гитары'),
    ],
}
