"""Product-specific starting values for Acoustica 8 Ultimate cards.

Values are conservative starting points from the official Acon Digital
Acoustica 8 help pages. Every control name matches the product map in
acoustica_controls.py exactly; recipes keep their own task/source context.
"""

ACOUSTICA_STARTERS = {
    'DeNoise 3': [
        ('Mode: Automatic / Manual', 'Automatic'),
        ('Noise Floor (dB)', 'Поднимать до исчезновения artifacts'),
        ('Reduction Curve', 'По умолчанию'),
        ('M/S Mode', 'On для стерео'),
    ],
    'DeHum 3': [
        ('Mode: Automatic / Precision / Notch', 'Automatic'),
        ('Frequency (Hz)', '50/60 Hz по сети'),
        ('Harmonics', 'По видимому спектру'),
        ('Noise Floor (dB)', 'Поднимать при artifacts'),
    ],
    'DeClick 3': [
        ('Crackle Sensitivity (%)', 'Минимум, убирающий треск'),
        ('Click Sensitivity (%)', 'Средняя'),
        ('Thump Sensitivity (%)', 'Off, если нет хлопков'),
        ('M/S Mode', 'On для стерео'),
    ],
    'DeClip 3': [
        ('Positive Threshold (dBFS)', 'Detect'),
        ('Link Threshold Values', 'On'),
        ('Output Gain (dB)', 'Авто от Detect'),
        ('Quality (%)', 'Средняя'),
    ],
    'DeVerberate 3': [
        ('Mode: Voice / Other', 'Voice'),
        ('Sensitivity (%) — Voice', '0%'),
        ('Learn — Early Reflections', 'Learn 5–10 секунд'),
        ('Reverb Level (dB)', '−48 dB для Other'),
    ],
    'DeFilter': [
        ('Learn', '15–30 секунд busy material'),
        ('Target EQ Profile', 'Speech / Music / Automatic'),
        ('Emphasis Curve', '0–100% по области'),
        ('Master Gain (dB)', 'Level-match'),
    ],
    'DeEss:Dialogue': [
        ('Threshold (dB)', 'По самым резким S'),
        ('Reduction (dB)', '2–4 dB'),
        ('Tame (dB)', 'Мало'),
        ('Channel Linking (%)', '100%'),
    ],
    'DePlosive:Dialogue': [
        ('Sensitivity Curve', 'Default'),
        ('Noise Floor (dB)', 'Поднимать, если голос тонкий'),
        ('Solo Noise', 'On для проверки'),
    ],
    'DeWind:Dialogue': [
        ('Sensitivity Curve', 'Сузить при потере голоса'),
        ('Noise Floor (dB)', 'Поднимать при artifacts'),
        ('Solo Noise', 'On для проверки'),
    ],
    'DeRustle:Dialogue': [
        ('Sensitivity Curve', 'Default'),
        ('Noise Floor (dB)', 'Оставить немного rustle'),
        ('Solo Noise', 'On для проверки'),
    ],
    'DeBuzz:Dialogue': [
        ('Sensitivity Curve', 'Вокруг buzz'),
        ('Noise Floor (dB)', 'Поднимать при hollow-звуке'),
        ('Solo Noise', 'On для проверки'),
    ],
    'DeClick:Dialogue': [
        ('Sensitivity (%)', 'Средняя'),
        ('Click Expand (ms)', 'Минимум'),
        ('Detection Frequency', 'Выше области «п» и «т»'),
        ('Solo Noise', 'On для проверки'),
    ],
    'DeBird': [
        ('Sensitivity Curve', 'Вокруг пения'),
        ('Noise Floor (dB)', 'Не максимум'),
        ('Solo Noise', 'On для проверки'),
    ],
    'Extract:Dialogue 2': [
        ('Voice / Noise / Reverb Sliders', 'Voice 0 dB; Noise и Reverb по задаче'),
        ('Sensitivity Curve', '0% как старт'),
        ('Solo / Mute per Component', 'Проверять каждый компонент'),
    ],
    'Remix': [
        ('Stem Gain (dB)', '0 dB'),
        ('Sensitivity (%) per Stem', '0%'),
        ('Solo (S) / Mute (M)', 'Проверка каждого стема'),
        ('Stem Level Meters', 'Оставить headroom'),
    ],
    'Remix:Drums': [
        ('Stem Gain (dB)', '0 dB'),
        ('Stem Pan (%)', 'По оригинальной картине'),
        ('Sensitivity (%) per Stem', '0%'),
        ('Multi-channel Outputs', 'Для параллельной обработки'),
    ],
    'DeBleed:Drums': [
        ('Drum Type', 'По микрофону'),
        ('Trigger Threshold (dB)', 'По самым тихим ударам'),
        ('Floor (dB)', '−60 dB'),
        ('Sensitivity (%)', '0%'),
    ],
    'Equalize 2': [
        ('Band Count (up to 12)', '1–3'),
        ('Frequency (Hz)', 'По проблемной области'),
        ('Band Gain (dB)', '±1–4 dB'),
        ('Phase Mode', 'Minimum для трека'),
    ],
    'Dynamics': [
        ('Threshold (dB)', 'По целевому GR'),
        ('Ratio', '2:1–4:1'),
        ('Attack (ms)', '10–40 ms'),
        ('Release (ms)', '150–300 ms'),
    ],
    'Multiband Dynamics': [
        ('Crossovers 1–3', '200 / 600 / 2000 Hz'),
        ('Phase Mode', 'Mixed, 5 ms'),
        ('Channel Linking (%)', '100%'),
        ('Band Threshold / Ratio', 'По проблемной полосе'),
    ],
    'Limit': [
        ('Input (dB)', 'До 1–3 dB GR'),
        ('Attack (ms)', '40 ms'),
        ('Release (ms)', '150 ms'),
        ('Oversampling (off / 2x / 4x)', '2x/4x на финале'),
    ],
    'Dither': [
        ('Target Resolution', '16 или 24 bit'),
        ('Enable Noise Shaping', 'On для 16 bit'),
        ('Dither Level (%)', '100%'),
        ('Max. Noise Shaping (dB)', 'Умеренно'),
    ],
    'Verberate 2': [
        ('Dry Level (dB)', '−48 dB на send'),
        ('Reverb Level (dB)', '0 dB на send'),
        ('Algorithm', 'Vivid Hall'),
        ('Pre-Delay (ms)', '10–30 ms'),
    ],
    'Verberate Immersive 2': [
        ('Dry Level (dB)', '−48 dB на send'),
        ('Signal Panners (Dry / ER / Reverb)', 'Dry в центр'),
        ('Algorithm', 'Vivid Hall'),
        ('Pre-Delay (ms)', '10–40 ms'),
    ],
    'Convolve': [
        ('Topology', 'Matrix для true stereo'),
        ('Dry Level (dB)', '−48 dB на send'),
        ('Reverb Level (dB)', '0 dB на send'),
        ('Pre-Delay (ms)', '10–40 ms'),
    ],
    'Multiply 2': [
        ('Voice Count (#)', '2–3'),
        ('Frequency Modulation Depth (%)', 'Малая'),
        ('Stereo Spread (%)', '30–70%'),
        ('Pre-Delay (ms)', '10–30 ms'),
    ],
    'Vitalize': [
        ('Dry Level (dB)', '0 dB'),
        ('Vitalize Level (dB)', '−6 dB'),
        ('Output EQ — Low Cut / Low Shelf', 'Low cut 100–200 Hz'),
        ('Output EQ — High Shelf / High Cut', 'Осторожно выше 10 kHz'),
    ],
    'Phono Filter': [
        ('Filter Mode', 'De-emphasis'),
        ('Standard (RIAA / PCM)', 'RIAA'),
        ('Time Constants T1 / T2 / T3', 'RIAA / по документации'),
        ('Output Level (dB)', 'Level-match'),
    ],
    'Acoustica ARA2': [
        ('ARA2 Insert (first slot)', 'Первым в цепочке дорожки'),
        ('Clip Editor / Edit Sync', 'Правка клипа'),
        ('Render Changes', 'После завершения'),
        ('Host Assignment', 'Insert / Event FX / Warp'),
    ],
    'Link': [
        ('AudioSuite > Other > Acoustica 8 Link', 'Other > Acoustica 8 Link'),
        ('Send to Acoustica', 'Передать клип'),
        ('Edit in Acoustica', 'Правка в Acoustica'),
        ('Render', 'Вернуть в Pro Tools'),
    ],
}
