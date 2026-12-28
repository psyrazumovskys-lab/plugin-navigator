"""Black Rooster Audio: 27 installed effects that were missing from 3.25.1.

The cards are fed through the same pipeline as the curated catalog: product
fields here, product-specific Control names in BLACK_ROOSTER_CONTROLS, and
starter values in BLACK_ROOSTER_STARTERS. Wording is deliberately plain
Russian; the official pages are linked for verification.
"""

from __future__ import annotations


def ctl(name, role, hear, start):
    return {
        "name": name,
        "role": role,
        "hear": hear,
        "start": start,
        "evidence": "Product-specific curated map",
    }


def _card(name, *, category, family, kind, where, description, note, link,
          uses, controls, starter, priority="Основной", official_note=""):
    slug = "br-" + name.casefold()
    slug = "".join(ch if ch.isalnum() else "-" for ch in slug)
    slug = "-".join(part for part in slug.split("-") if part)
    return {
        "id": slug,
        "category": category,
        "family": family,
        "name": name,
        "developer": "Black Rooster Audio",
        "kind": kind,
        "where": where,
        "description": description,
        "analoguesText": "",
        "priority": priority,
        "note": note,
        "link": link,
        "uses": [{"source": source, "task": task, "primary": primary}
                 for source, task, primary in uses],
        "official": {
            "vendor": "Black Rooster Audio",
            "productPage": link,
            "vendorSite": "https://blackroosteraudio.com/en/products",
            "manualHub": "https://blackroosteraudio.com/en/products",
            "referenceType": "Точная официальная страница продукта",
            "verifiedOn": "2026-10-17",
            "note": ("Официальная страница продукта; точные названия ручек "
                     "сверяйте с окном установленной версии." if not official_note else official_note),
        },
        "controls": controls,
        "starter": starter,
    }


BLACK_ROOSTER_PLUGINS = [
    _card(
        "VLA-2A",
        category="Dynamics", family="Opto-компрессоры",
        kind="Оптический leveling-компрессор в духе LA-2A",
        where="Лид-вокал, бэк-вокал, бас, акустическая гитара, шина и мастер",
        description=("VLA-2A — оптический leveling-компрессор с мягкой, зависимой от программы реакцией. "
                     "Он не ловит каждый пик, а плавно выравнивает фразу: вокал становится ровнее и плотнее, "
                     "атака не срезается. Две главные ручки — Peak Reduction и Gain — делают почти всю работу; "
                     "Limit/Compress меняет характер, Emphasis помогает детектору не реагировать на лишний низ."),
        note="Начните с Peak Reduction 25–35% и Gain для уровня bypass. На вокале сначала Compress и Response Slow; Limit — только для пиков.",
        link="https://blackroosteraudio.com/en/products/vla-2a",
        uses=[("Lead Vocal", "Компрессия / уровень", True), ("Bass Guitar", "Компрессия / уровень", False), ("Mix Bus / Stereo Bus", "Компрессия / уровень", False)],
        controls=[
            ctl("Peak Reduction", "Задаёт глубину оптической компрессии.", "Больше — ровнее и плотнее, но меньше жизни.", "25–35% для вокала; до 50% на сложной фразе."),
            ctl("Gain", "Компенсирует уровень после компрессии.", "Возвращает громкость к bypass.", "Выровнять с dry по VU или на слух."),
            ctl("Limit / Compress", "Переключает мягкий Compress и более жёсткий Limit.", "Limit сильнее держит пики, Compress музыкальнее.", "Compress как старт; Limit для пиков."),
            ctl("Emphasis", "Меняет частотную чувствительность детектора.", "HF меньше триггерит яркие источники, LF — низ.", "Flat на вокале; HF на ярком материале."),
            ctl("Response", "Выбирает скорость восстановления.", "Fast быстрее возвращает уровень, Slow мягче.", "Slow для вокала и баса."),
            ctl("VU Meter", "Показывает вход, gain reduction или выход.", "Помогает видеть реальную работу, а не громкость.", "Смотреть GR 2–5 dB, не по пикам."),
        ],
        starter=[("Peak Reduction", "25–35%"), ("Gain", "Level-match"), ("Limit / Compress", "Compress"), ("Emphasis", "Flat"), ("Response", "Slow")],
    ),
    _card(
        "VLA-2A Mark II",
        category="Dynamics", family="Opto-компрессоры",
        kind="Расширенный оптический LA-2A-компрессор",
        where="Вокал, барабаны, бас, шина и параллельная компрессия",
        description=("VLA-2A Mark II сохраняет мягкую оптическую компрессию LA-2A и добавляет то, чего не было у железа: "
                     "Emphasis, внешний sidechain, три ячейки T4A, Make-Up и Mix. Три ячейки меняют колено и характер — "
                     "от почти незаметного выравнивания до более firm grab. Mix позволяет сделать параллельную компрессию "
                     "внутри плагина, не строя отдельный посыл."),
        note="Cell A — прозрачный старт, Cell C — если нужен firmer контроль. Emphasis убирает over-trigger от ярких согласных; Mix 30–50% на параллели.",
        link="https://blackroosteraudio.com/en/products/vla-2a-mark-ii",
        uses=[("Lead Vocal", "Компрессия / уровень", True), ("Drum Bus", "Компрессия / уровень", False), ("Mix Bus / Stereo Bus", "Компрессия / уровень", False)],
        controls=[
            ctl("Peak Reduction", "Глубина оптической компрессии.", "Больше — плотнее и ровнее.", "20–40%; слушать фразу целиком."),
            ctl("Cell Selector A / B / C", "Выбирает одну из трёх оптических ячеек.", "A мягкая, B плотнее, C жёстче.", "A для вокала, C для drums/parallel."),
            ctl("Emphasis", "Pre-emphasis фильтр в цепи детектора.", "Меняет, какие частоты сильнее запускают компрессию.", "Поднять, если яркие согласные перегружают GR."),
            ctl("Ext SC", "Переключает детектор на внешний sidechain.", "Позволяет ducking от другого источника.", "Выключено, пока не нужен ducking."),
            ctl("Make-Up Gain", "Компенсирует уровень после компрессии.", "Даёт честный A/B.", "Level-match с bypass."),
            ctl("Mix", "Смешивает сухой и сжатый сигнал.", "Parallel сохраняет атаку.", "30–50% для drum bus."),
            ctl("VU Meter", "Показывает вход, GR или выход.", "Контроль реальной работы.", "GR 2–5 dB как старт."),
        ],
        starter=[("Peak Reduction", "25–35%"), ("Cell Selector", "A"), ("Emphasis", "Flat"), ("Make-Up Gain", "Level-match"), ("Mix", "100%")],
    ),
    _card(
        "VLA-3A",
        category="Dynamics", family="Opto-компрессоры",
        kind="Быстрый оптический компрессор в духе LA-3A",
        where="Вокал, барабаны, room-микрофоны, гитары, бас",
        description=("VLA-3A — оптический компрессор с более быстрой и яркой реакцией, чем у LA-2A. "
                     "Дискретный solid-state тракт и high-frequency contour в детекторе дают напор и середину, "
                     "а T4B-ячейка сохраняет плавный оптический release. Это выбор, когда нужна мягкость опто, "
                     "но источник слишком быстрый для LA-2A."),
        note="Peak Reduction до 35%, Gain для уровня. На барабанах Compress и быстрый захват; Limit — когда нужен более жёсткий контроль пиков.",
        link="https://blackroosteraudio.com/en/products/vla-3a",
        uses=[("Lead Vocal", "Компрессия / уровень", True), ("Drum Bus", "Компрессия / уровень", False), ("Electric Guitar", "Компрессия / уровень", False)],
        controls=[
            ctl("Peak Reduction", "Глубина оптической компрессии.", "Больше — плотнее и ярче.", "25–35%; на drums 30–50%."),
            ctl("Gain", "Make-up через дискретный усилитель.", "Добавляет лёгкую сатурацию и уровень.", "Level-match; не гнать в клип."),
            ctl("Limit / Compress", "Мягкий Compress или firmer Limit.", "Limit жёстче держит пики.", "Compress для музыки, Limit для peaks."),
            ctl("High-Frequency Contour", "Частотная окраска цепи детектора.", "Делает верх ярче и собраннее.", "Оставить по умолчанию; менять по источнику."),
            ctl("VU Meter", "Вход, GR или выход.", "Помогает не путать громкость с компрессией.", "GR 2–5 dB."),
        ],
        starter=[("Peak Reduction", "30%"), ("Gain", "Level-match"), ("Limit / Compress", "Compress"), ("VU Meter", "GR")],
    ),
    _card(
        "VLA-FET",
        category="Dynamics", family="FET-компрессоры",
        kind="FET-компрессор в духе 1176 с быстрой атакой",
        where="Барабаны, бас, вокал, параллельная компрессия, room-микрофоны",
        description=("VLA-FET — быстрый FET-компрессор в духе 1176: атака примерно 1–7 мс, агрессивный характер "
                     "и заметная окраска выходного трансформатора. Input задаёт количество компрессии, Output — уровень, "
                     "Ratio идёт от мягкого 4:1 до 20:1 и All. Sidechain HPF и Mix позволяют убрать лишний низ из детектора "
                     "и сделать параллель без отдельного посыла."),
        note="Input до 3–6 dB GR, Output level-match. Для parallel drums попробуйте Ratio All и Mix 30–50%; Sidechain HPF 80–150 Гц.",
        link="https://blackroosteraudio.com/en/products/vla-fet",
        uses=[("Drum Bus", "Компрессия / уровень", True), ("Bass Guitar", "Компрессия / уровень", False), ("Lead Vocal", "Компрессия / уровень", False)],
        controls=[
            ctl("Input", "Уровень в FET-компрессор и глубина сжатия.", "Больше — сильнее GR и окраска.", "До 3–6 dB GR."),
            ctl("Output", "Make-up после компрессии.", "Возвращает уровень к bypass.", "Level-match."),
            ctl("Ratio", "Выбирает 4:1, 8:1, 12:1, 20:1 или All.", "Выше — жёстче; All — aggressive crush.", "4:1 для вокала, 8:1–20:1 для drums."),
            ctl("Attack", "Скорость захвата (примерно 1–7 мс).", "Быстрее срезает transient.", "Fast на drums, чуть медленнее на вокале."),
            ctl("Release", "Скорость восстановления.", "Коротко — energy, длинно — smooth.", "По groove; Auto Fast для динамики."),
            ctl("Sidechain HPF", "Фильтр цепи детектора (7.5 Гц–1 кГц).", "Убирает низ из триггера, сохраняет тело.", "80–150 Гц на drums/bass."),
            ctl("Mix", "Сухой/обработанный баланс.", "Parallel сохраняет атаку.", "30–50% для parallel crush."),
            ctl("Link", "Связывает детектор L/R.", "Стабилизирует stereo image.", "Link On для шины."),
        ],
        starter=[("Input", "3–5 dB GR"), ("Output", "Level-match"), ("Ratio", "8:1"), ("Attack", "Fast"), ("Sidechain HPF", "100 Hz"), ("Mix", "100%")],
    ),
    _card(
        "VTC-2",
        category="Dynamics", family="Vari-mu и tube compression",
        kind="Ламповый компрессор с драйвом и параллелью",
        where="Вокал, бас, барабаны, brass, Rhodes, mix bus",
        description=("VTC-2 — ламповый компрессор, смоделированный по общему поведению leveling-усилителей 1950–1970-х. "
                     "Class-A 12AX7 добавляет тепло и плотность, Drive управляет сатурацией отдельно от компрессии, "
                     "а Ratio 2:1–20:1 и Attack/Release позволяют от мягкого leveling до плотного контроля. "
                     "Trim ±24 dB и Mix дают честный A/B и параллель внутри плагина."),
        note="Drive 20–35%, Threshold до 2–4 dB GR, Trim level-match. На вокале Ratio 4:1 и Mix 100%; на drums попробуйте Drive выше и Mix 30–50%.",
        link="https://blackroosteraudio.com/en/products/vtc-2",
        uses=[("Lead Vocal", "Компрессия / уровень", True), ("Bass Guitar", "Компрессия / уровень", False), ("Drum Bus", "Компрессия / уровень", False)],
        controls=[
            ctl("Drive", "Накачивает ламповую стадию и сатурацию.", "Больше — гуще и грязнее, независимо от GR.", "20–35%; на drums до 50%."),
            ctl("Threshold", "Определяет начало компрессии.", "Ниже — больше GR.", "2–4 dB GR."),
            ctl("Ratio", "2:1, 4:1, 10:1 или 20:1.", "Выше — плотнее и жёстче.", "4:1 вокал; 10:1 drums."),
            ctl("Attack", "Скорость захвата.", "Быстрее срезает атаку.", "Средне-быстро для вокала."),
            ctl("Release", "Скорость возврата.", "Длиннее — плавнее.", "По фразе, без pumping."),
            ctl("Trim", "Компенсация выхода ±24 dB.", "Убирает loudness bias.", "Level-match."),
            ctl("Mix", "Сухой/сжатый баланс.", "Parallel сохраняет transient.", "100% для leveling, 30–50% для parallel."),
            ctl("Mode", "Stereo Linked или Dual Mono.", "Linked держит центр, Dual даёт независимость.", "Linked на шине."),
        ],
        starter=[("Drive", "25%"), ("Threshold", "3 dB GR"), ("Ratio", "4:1"), ("Attack", "Medium-fast"), ("Release", "Medium"), ("Trim", "Level-match"), ("Mix", "100%"), ("Mode", "Stereo Linked")],
    ),
    _card(
        "OmniTec-436C",
        category="Dynamics", family="Vari-mu и tube compression",
        kind="Vari-mu ламповый компрессор",
        where="Вокал, бас, drum bus, mix bus, mastering",
        description=("OmniTec-436C — vari-mu компрессор с ламповой плавностью и плотным, «дорогим» сжатием. "
                     "Он округляет атаку и собирает хвост, поэтому хорош на вокале, басе и шине, где нельзя терять музыкальность. "
                     "Управление простое: Threshold, Ratio, Attack, Release и Output; сильный character появляется при более глубоком GR."),
        note="Начните с 1–3 dB GR и Ratio 2:1–4:1. На мастере оставьте 0.5–1.5 dB, на вокале — 2–4 dB.",
        link="https://blackroosteraudio.com/en/products/omnitec-436c",
        uses=[("Lead Vocal", "Компрессия / уровень", True), ("Mix Bus / Stereo Bus", "Компрессия / уровень", False), ("Bass Guitar", "Компрессия / уровень", False)],
        controls=[
            ctl("Threshold", "Начало vari-mu компрессии.", "Ниже — больше GR и плотности.", "1–3 dB GR на старте."),
            ctl("Ratio", "Сила сжатия.", "Выше — плотнее и жёстче.", "2:1–4:1 для музыки."),
            ctl("Attack", "Скорость захвата.", "Медленнее пропускает атаку.", "Медленно для вокала/баса."),
            ctl("Release", "Скорость восстановления.", "Длиннее — плавнее.", "По темпу, без pumping."),
            ctl("Output", "Компенсация уровня.", "Честный A/B.", "Level-match."),
        ],
        starter=[("Threshold", "2 dB GR"), ("Ratio", "2:1"), ("Attack", "Medium-slow"), ("Release", "Medium"), ("Output", "Level-match")],
    ),
    _card(
        "BlackAsh SC-5",
        category="Dynamics", family="VCA и bus-компрессоры",
        kind="VCA-компрессор 80-х с внешним sidechain",
        where="Барабаны, вокал, гитары, группы и параллельная компрессия",
        description=("BlackAsh SC-5 — VCA-компрессор синего семейства с более тёмным трактом и внешним sidechain. "
                     "Быстрый attack и предсказуемый control делают его удобным для drum bus и вокала; "
                     "SC позволяет запускать компрессию от другого источника, а Output возвращает уровень."),
        note="Threshold до 2–4 dB GR, Attack fast для drums. Внешний sidechain включайте только для ducking; без него SC не нужен.",
        link="https://blackroosteraudio.com/en/products/blackash-sc-5",
        uses=[("Drum Bus", "Компрессия / уровень", True), ("Lead Vocal", "Компрессия / уровень", False), ("Electric Guitar", "Компрессия / уровень", False)],
        controls=[
            ctl("Threshold", "Порог срабатывания VCA.", "Ниже — больше компрессии.", "2–4 dB GR."),
            ctl("Ratio", "Сила сжатия.", "Выше — плотнее.", "4:1 для шины."),
            ctl("Attack", "Скорость захвата.", "Fast подчёркивает punch.", "Fast на drums."),
            ctl("Release", "Скорость возврата.", "По groove.", "Средне-быстро."),
            ctl("Output", "Make-up gain.", "Компенсация уровня.", "Level-match."),
            ctl("Sidechain", "Внешний вход детектора.", "Ducking от другого источника.", "Off, пока не нужен."),
        ],
        starter=[("Threshold", "3 dB GR"), ("Ratio", "4:1"), ("Attack", "Fast"), ("Release", "Medium-fast"), ("Output", "Level-match"), ("Sidechain", "Off")],
    ),
    _card(
        "BlueAsh SC-5",
        category="Dynamics", family="VCA и bus-компрессоры",
        kind="VCA-компрессор 70-х с быстрым attack",
        where="Барабаны, электрогитары, drum bus, параллельная компрессия",
        description=("BlueAsh SC-5 — VCA-компрессор в духе классического синего железа 70-х. "
                     "Очень быстрый attack даёт punch и контроль на барабанах и гитарах, а внешний sidechain "
                     "позволяет строить ducking. Характер собранный и напористый, без ламповой мягкости."),
        note="Threshold до 3–5 dB GR, Attack fast, Ratio 4:1. На гитарах проверьте, не съедает ли компрессор середину.",
        link="https://blackroosteraudio.com/en/products/blueash-sc-5",
        uses=[("Drum Bus", "Компрессия / уровень", True), ("Electric Guitar", "Компрессия / уровень", False), ("Bass Guitar", "Компрессия / уровень", False)],
        controls=[
            ctl("Threshold", "Порог компрессии.", "Ниже — больше GR.", "3–5 dB GR."),
            ctl("Ratio", "Сила сжатия.", "Выше — жёстче.", "4:1."),
            ctl("Attack", "Скорость захвата.", "Fast = punch.", "Fast."),
            ctl("Release", "Скорость возврата.", "По груву.", "Medium-fast."),
            ctl("Output", "Make-up.", "Уровень после сжатия.", "Level-match."),
            ctl("Sidechain", "Внешний детектор.", "Ducking.", "Off."),
        ],
        starter=[("Threshold", "4 dB GR"), ("Ratio", "4:1"), ("Attack", "Fast"), ("Release", "Medium-fast"), ("Output", "Level-match"), ("Sidechain", "Off")],
    ),
    _card(
        "KH-COMP1",
        category="Dynamics", family="Чистые и универсальные компрессоры",
        kind="Подписной универсальный компрессор с Hilbert transformer",
        where="Вокал, барабаны, бас, шины, параллельная компрессия",
        description=("KH-COMP1 — универсальный компрессор Koen Heldens с Hilbert transformer и zero-latency дизайном. "
                     "Он задуман как быстрый и музыкальный инструмент для всего: от вокала до drum bus. "
                     "Гибкие Attack/Release, Ratio и Mix позволяют получить и прозрачное leveling, и заметный характер."),
        note="Начните с 2–4 dB GR и Ratio 4:1; Attack/Release по источнику. Mix 100% для контроля, 30–60% для parallel.",
        link="https://blackroosteraudio.com/en/products/kh-comp1",
        uses=[("Lead Vocal", "Компрессия / уровень", True), ("Drum Bus", "Компрессия / уровень", False), ("Bass Guitar", "Компрессия / уровень", False)],
        controls=[
            ctl("Threshold", "Порог срабатывания.", "Ниже — больше GR.", "2–4 dB GR."),
            ctl("Ratio", "Сила компрессии.", "Выше — плотнее.", "4:1."),
            ctl("Attack", "Скорость захвата.", "Быстро контролирует transient.", "Fast на drums."),
            ctl("Release", "Скорость возврата.", "Длиннее — ровнее.", "По фразе."),
            ctl("Mix", "Сухой/обработанный баланс.", "Parallel сохраняет атаку.", "100%; 30–60% для parallel."),
            ctl("Sidechain HPF", "Фильтр детектора.", "Убирает низ из триггера.", "80–150 Гц."),
            ctl("Output", "Make-up gain.", "Компенсация уровня.", "Level-match."),
        ],
        starter=[("Threshold", "3 dB GR"), ("Ratio", "4:1"), ("Attack", "Fast"), ("Release", "Medium"), ("Mix", "100%"), ("Sidechain HPF", "100 Hz"), ("Output", "Level-match")],
    ),
    _card(
        "The Canary",
        category="Dynamics", family="Broadband transient shaping",
        kind="Транзиент-шейпер и сустейн-контроль для барабанов",
        where="Бочка, малый, томы, перкуссия, drum loop",
        description=("The Canary — бесплатный транзиент-шейпер, который возвращает барабанам атаку и тело. "
                     "Attack делает удар резче, Sustain возвращает или убирает хвост; Tone и Output помогают "
                     "вписать результат в микс. Это не компрессор: он меняет форму envelope, а не общий уровень."),
        note="Сначала Attack +10–20%, затем Sustain по длине хвоста. Сравнивайте с bypass на одной громкости; на оверхедах работайте мягче.",
        link="https://blackroosteraudio.com/en/products/canary",
        uses=[("Бочка / Kick", "Транзиенты", True), ("Малый барабан / Snare / Clap", "Транзиенты", False), ("Toms", "Транзиенты", False)],
        controls=[
            ctl("Attack", "Уровень начала удара.", "Плюс — резче и громче атака, минус — мягче.", "+10–20% на бочке."),
            ctl("Sustain", "Уровень хвоста/тела.", "Плюс — длиннее и больше комнаты, минус — суше.", "Начать с малого."),
            ctl("Tone", "Наклон тембра обработки.", "Темнее или ярче тело удара.", "По источнику."),
            ctl("Output", "Компенсация уровня.", "Честный A/B.", "Level-match."),
            ctl("Mix", "Сухой/обработанный баланс.", "Сохраняет исходную атаку.", "50–100%."),
        ],
        starter=[("Attack", "+15%"), ("Sustain", "0%"), ("Tone", "0"), ("Output", "Level-match"), ("Mix", "100%")],
    ),
    _card(
        "VPRE-73",
        category="Saturation и color", family="Console, preamp и analog path",
        kind="Винтажный преамп и сатурация в духе Neve 1073",
        where="Вокал, гитара, бас, фортепиано, drum bus, мастер",
        description=("VPRE-73 — преамп-сатуратор в духе классического британского модуля 1073. "
                     "Он добавляет низкую плотность, мягкий верх и THD, не превращая источник в дисторшн. "
                     "Input задаёт количество окраски, Output возвращает уровень; High/Low shelf помогают "
                     "подстроить тон до или после сатурации."),
        note="Input 2–4 dB drive, Output level-match. На вокале HF shelf не выше +1–2 dB, иначе sibilance станет резче.",
        link="https://blackroosteraudio.com/en/products/vpre-73",
        uses=[("Vocal Bus", "Сатурация / цвет", True), ("Guitar Bus", "Сатурация / цвет", False), ("Mix Bus / Stereo Bus", "Сатурация / цвет", False)],
        controls=[
            ctl("Input / Drive", "Накачивает преамп и THD.", "Больше — плотнее и грязнее.", "2–4 dB drive."),
            ctl("High Shelf", "Полка высоких частот.", "Ярче или темнее верх.", "±1–2 dB."),
            ctl("Low Shelf", "Полка низких частот.", "Больше или меньше веса.", "±1–2 dB."),
            ctl("Output", "Компенсация уровня.", "Честный A/B.", "Level-match."),
            ctl("Mix", "Параллельная смесь.", "Сохраняет чистую атаку.", "50–100%."),
        ],
        starter=[("Input / Drive", "3 dB"), ("High Shelf", "0 dB"), ("Low Shelf", "0 dB"), ("Output", "Level-match"), ("Mix", "100%")],
    ),
    _card(
        "VPRE-73 Halloween Edition",
        category="Saturation и color", family="Console, preamp и analog path",
        kind="Ограниченная версия VPRE-73 с другим характером",
        where="Вокал, гитара, бас, шины, творческие слои",
        description=("VPRE-73 Halloween Edition — ограниченная версия того же преампа, выпущенная к Хэллоуину. "
                     "Это тот же 1073-подобный тракт с более тёмным и агрессивным характером; ручки и логика "
                     "совпадают с обычным VPRE-73, поэтому карточку удобно использовать как альтернативный окрас."),
        note="Ставьте на копию дорожки или parallel, если нужен более тёмный character. Не заменяйте обычный VPRE-73 без сравнения.",
        link="https://blackroosteraudio.com/en/products/vpre-73",
        uses=[("Guitar Bus", "Сатурация / цвет", True), ("Vocal Bus", "Сатурация / цвет", False), ("Drum Bus", "Сатурация / цвет", False)],
        controls=[
            ctl("Input / Drive", "Уровень драйва преампа.", "Больше — темнее и агрессивнее.", "2–4 dB."),
            ctl("High Shelf", "Полка верха.", "Ярче/темнее.", "0–1 dB."),
            ctl("Low Shelf", "Полка низа.", "Больше/меньше тела.", "0–2 dB."),
            ctl("Output", "Компенсация.", "A/B.", "Level-match."),
            ctl("Mix", "Параллель.", "Сохраняет dry.", "50–100%."),
        ],
        starter=[("Input / Drive", "3 dB"), ("High Shelf", "0 dB"), ("Low Shelf", "+1 dB"), ("Output", "Level-match"), ("Mix", "100%")],
    ),
    _card(
        "OmniTec-67A",
        category="Saturation и color", family="Console, preamp и analog path",
        kind="Винтажный ламповый преамп с сатурацией",
        where="Вокал, барабаны, бас, гитары, плотные шины",
        description=("OmniTec-67A — ламповый преамп, вдохновлённый мотоуновским 1567A. "
                     "Он добавляет густую ламповую сатурацию и «искру» верхней середины, превращая sterile источник "
                     "в плотный и характерный. Input управляет драйвом, Output — уровнем; Tone помогает "
                     "не перегрузить верх."),
        note="Drive 2–4 dB, Output level-match. На вокале осторожно с верхом: лампа быстро добавляет резкость.",
        link="https://blackroosteraudio.com/en/products/omnitec-67a",
        uses=[("Vocal Bus", "Сатурация / цвет", True), ("Drum Bus", "Сатурация / цвет", False), ("Bass Guitar", "Сатурация / цвет", False)],
        controls=[
            ctl("Input / Drive", "Драйв ламповой стадии.", "Больше — гуще и громче.", "2–4 dB."),
            ctl("Tone", "Наклон тембра после лампы.", "Темнее/ярче.", "По источнику."),
            ctl("Output", "Компенсация уровня.", "A/B.", "Level-match."),
            ctl("Mix", "Сухой/обработанный баланс.", "Сохраняет атаку.", "50–100%."),
        ],
        starter=[("Input / Drive", "3 dB"), ("Tone", "0"), ("Output", "Level-match"), ("Mix", "100%")],
    ),
    _card(
        "Magnetite",
        category="Saturation и color", family="Tape machine",
        kind="Ленточная сатурация с flutter и wow",
        where="Малый барабан, лупы, вокал, гитары, шина",
        description=("Magnetite — ленточная сатурация, которая добавляет мягкую компрессию, плотность и лёгкое движение. "
                     "Saturation задаёт количество гармоник, Flutter и Wow — нестабильность скорости, Tone — наклон спектра. "
                     "Эффект слышен на атаке и хвосте, поэтому особенно хорош на барабанах, лупах и вокале."),
        note="Saturation 15–30%, Flutter/Wow малыми значениями. На мастере не больше 10–15% и проверяйте mono/низ.",
        link="https://blackroosteraudio.com/en/products/magnetite",
        uses=[("Малый барабан / Snare / Clap", "Сатурация / цвет", True), ("Samples / Loops", "Сатурация / цвет", False), ("Drum Bus", "Сатурация / цвет", False)],
        controls=[
            ctl("Saturation", "Количество ленточных гармоник.", "Больше — плотнее и грязнее.", "15–30%."),
            ctl("Flutter", "Быстрая модуляция скорости.", "Добавляет дрожание и характер.", "Малое значение."),
            ctl("Wow", "Медленная модуляция скорости.", "Плавает тон, как на изношенной ленте.", "Малое значение."),
            ctl("Tone", "Наклон спектра.", "Темнее/ярче.", "0."),
            ctl("Mix", "Сухой/обработанный баланс.", "Сохраняет transient.", "30–100%."),
            ctl("Output", "Компенсация.", "A/B.", "Level-match."),
        ],
        starter=[("Saturation", "20%"), ("Flutter", "Low"), ("Wow", "Low"), ("Tone", "0"), ("Mix", "100%"), ("Output", "Level-match")],
    ),
    _card(
        "VEQ-1P",
        category="EQ и tone shaping", family="Pultec и passive EQ",
        kind="Пассивный program EQ с музыкальными полками",
        where="Вокал, бас, гитара, шина, мастер",
        description=("VEQ-1P — пассивный program equalizer в духе классического Pultec. "
                     "Низ и верх можно одновременно поднять и срезать, получая музыкальную полку без мутности; "
                     "середина остаётся нетронутой. Это широкий tone-shaper, а не хирургический EQ."),
        note="Сначала Low Boost/Cut и High Boost/Cut в противофазе по чуть-чуть. На мастере не больше 1–2 dB за движение.",
        link="https://blackroosteraudio.com/en/products/veq-1p",
        uses=[("Lead Vocal", "EQ / тон", True), ("Bass Guitar", "EQ / тон", False), ("Mix Bus / Stereo Bus", "EQ / тон", False)],
        controls=[
            ctl("Low Boost", "Подъём низкой полки.", "Больше веса и тела.", "1–3 dB."),
            ctl("Low Cut", "Спад низкой полки.", "Убирает гул, оставляя атаку.", "1–3 dB."),
            ctl("Low Frequency", "Частота низкой полки.", "Меняет область веса.", "60–120 Гц."),
            ctl("High Boost", "Подъём верхней полки.", "Больше воздуха и блеска.", "1–2 dB."),
            ctl("High Cut", "Спад верхней полки.", "Убирает резкость.", "1–2 dB."),
            ctl("High Frequency", "Частота верхней полки.", "Меняет область воздуха.", "8–16 кГц."),
            ctl("Output", "Компенсация уровня.", "A/B.", "Level-match."),
        ],
        starter=[("Low Boost", "2 dB"), ("Low Cut", "0 dB"), ("Low Frequency", "100 Hz"), ("High Boost", "1 dB"), ("High Cut", "0 dB"), ("High Frequency", "12 kHz"), ("Output", "Level-match")],
    ),
    _card(
        "VEQ-5",
        category="EQ и tone shaping", family="Neve и British EQ",
        kind="Среднечастотный эквалайзер 200 Гц–7 кГц",
        where="Вокал, гитары, клавиши, шина",
        description=("VEQ-5 — музыкальный среднечастотный EQ, сфокусированный на диапазоне 200 Гц–7 кГц. "
                     "Он создаёт плотную винтажную середину и помогает вокалу и гитарам выйти вперёд. "
                     "Полки и средние полосы широкие, поэтому движения слышны сразу; это инструмент тона, "
                     "а не точечного выреза."),
        note="Начните с ±1–2 dB в 800 Гц–3 кГц. На вокале избегайте узкого boost 2–4 кГц, если уже есть presence.",
        link="https://blackroosteraudio.com/en/products/veq-5",
        uses=[("Lead Vocal", "EQ / тон", True), ("Electric Guitar", "EQ / тон", False), ("Acoustic Piano", "EQ / тон", False)],
        controls=[
            ctl("Low Band", "Низкая полоса EQ.", "Больше тела или меньше мутности.", "±1–2 dB."),
            ctl("Mid Band", "Средняя полоса 200 Гц–7 кГц.", "Напор и разборчивость.", "±1–2 dB."),
            ctl("High Band", "Верхняя полоса.", "Яркость и воздух.", "±1–2 dB."),
            ctl("Frequency Select", "Выбор частот полос.", "Перемещает область обработки.", "По источнику."),
            ctl("Output", "Компенсация уровня.", "Честный A/B.", "Level-match."),
        ],
        starter=[("Low Band", "0 dB"), ("Mid Band", "+1 dB"), ("High Band", "0 dB"), ("Frequency Select", "1–3 kHz"), ("Output", "Level-match")],
    ),
    _card(
        "VHL-3C",
        category="EQ и tone shaping", family="Фильтры и resonators",
        kind="Пассивный high/low-pass фильтр",
        where="Синтезаторы, вокал, бас, шины, cleanup",
        description=("VHL-3C — бесплатный винтажный high/low-pass фильтр на двух constant-K звеньях. "
                     "Он аккуратно убирает низкий гул и лишний верх, сохраняя музыкальность переходов. "
                     "Это простой cleanup-инструмент, который часто лучше сложного EQ, когда нужно только "
                     "освободить место для других источников."),
        note="HPF на вокале 70–120 Гц, LPF 10–16 кГц — только по необходимости. На басе проверьте, не уходит ли фундамент.",
        link="https://blackroosteraudio.com/en/products/vhl-3c",
        uses=[("Lead Vocal", "EQ / тон", True), ("Synth Lead / Pluck / Arp", "EQ / тон", False), ("Bass Guitar", "EQ / тон", False)],
        controls=[
            ctl("High-Pass Frequency", "Частота среза низа.", "Выше — тоньше и чище.", "70–120 Гц вокал."),
            ctl("Low-Pass Frequency", "Частота среза верха.", "Ниже — темнее и мягче.", "10–16 кГц."),
            ctl("HPF Slope", "Крутизна низкого среза.", "Круче — агрессивнее cleanup.", "12–18 dB/oct."),
            ctl("LPF Slope", "Крутизна верхнего среза.", "Круче — быстрее убирает air.", "12–18 dB/oct."),
            ctl("Output", "Компенсация уровня.", "A/B.", "Level-match."),
        ],
        starter=[("High-Pass Frequency", "80 Hz"), ("Low-Pass Frequency", "16 kHz"), ("HPF Slope", "12 dB/oct"), ("LPF Slope", "12 dB/oct"), ("Output", "Level-match")],
    ),
    _card(
        "KH-EQ1",
        category="EQ и tone shaping", family="Чистый parametric и dynamic EQ",
        kind="Полупараметрический 5-полосный EQ с сатурацией",
        where="Вокал, инструменты, шина, каналы микса",
        description=("KH-EQ1 — полупараметрический пятиполосный EQ с сатурацией на каждой полосе. "
                     "Пять подобранных диапазонов дают быстрый музыкальный тон, а saturation добавляет плотность "
                     "и характер. Это не хирургический EQ: движения широкие, зато результат слышен сразу."),
        note="Начните с ±1–2 dB, saturation включайте по одной полосе. На мастере осторожно: пять полос легко перекрашивают баланс.",
        link="https://blackroosteraudio.com/en/products/kh-eq1",
        uses=[("Lead Vocal", "EQ / тон", True), ("Drum Bus", "EQ / тон", False), ("Mix Bus / Stereo Bus", "EQ / тон", False)],
        controls=[
            ctl("Band 1–5 Gain", "Уровень каждой из пяти полос.", "Меняет баланс в выбранных диапазонах.", "±1–2 dB."),
            ctl("Band Frequency", "Фиксированные частотные диапазоны полос.", "Выбирает область тона.", "По источнику."),
            ctl("Saturation", "Сатурация на полосе.", "Добавляет плотность и гармоники.", "Малые значения."),
            ctl("Output", "Компенсация уровня.", "Честный A/B.", "Level-match."),
            ctl("Bypass per Band", "Отключает отдельную полосу.", "Помогает услышать вклад.", "Проверять каждую полосу."),
        ],
        starter=[("Band 1", "0 dB"), ("Band 2", "+1 dB"), ("Band 3", "0 dB"), ("Band 4", "0 dB"), ("Band 5", "0 dB"), ("Saturation", "Low"), ("Output", "Level-match")],
    ),
    _card(
        "RO-GOLD",
        category="Reverb", family="Plate и chamber reverbs",
        kind="Бесплатный винтажный gold-plate reverb",
        where="Вокал, малый, гитары, струнные, send",
        description=("RO-GOLD — бесплатный plate-реверб, смоделированный по физике винтажной золотой пластины. "
                     "Он даёт мягкий, плотный хвост и сохраняет разборчивость источника. "
                     "Это не hall: пластина сидит близко к источнику и хорошо работает на вокале и барабанах."),
        note="Ставьте на send, return 100% wet. Pre-delay 20–40 мс для вокала; низ на return срежьте HPF 200–400 Гц.",
        link="https://blackroosteraudio.com/en/products/ro-gold",
        uses=[("Lead Vocal", "Reverb / пространство", True), ("Малый барабан / Snare / Clap", "Reverb / пространство", False), ("Acoustic Guitar", "Reverb / пространство", False)],
        controls=[
            ctl("Pre-Delay", "Пауза перед началом реверба.", "Больше — источник ближе, хвост позже.", "20–40 мс."),
            ctl("Decay", "Длина хвоста.", "Дольше — больше пространства.", "1.2–2.5 с."),
            ctl("Damping", "Затухание верха в хвосте.", "Больше — темнее и мягче.", "Средне."),
            ctl("Width", "Стерео-ширина хвоста.", "Шире — больше объёма, проверяйте mono.", "80–100%."),
            ctl("Mix", "Сухой/обработанный баланс.", "На send — 100% wet.", "100% на return."),
        ],
        starter=[("Pre-Delay", "25 ms"), ("Decay", "1.8 s"), ("Damping", "Medium"), ("Width", "100%"), ("Mix", "100%")],
    ),
    _card(
        "RO-140",
        category="Reverb", family="Plate и chamber reverbs",
        kind="Винтажный plate-реверб с выбором материала",
        where="Вокал, барабаны, гитары, струнные, send",
        description=("RO-140 — plate-реверб с шестью материалами пластины, от яркого до тёмного. "
                     "Он даёт классический плотный хвост, но позволяет подобрать характер под источник. "
                     "Хорош на вокале и малом, где нужен близкий, но не сухой звук."),
        note="Material выбирайте до Decay. На вокале Pre-delay 20–35 мс, HPF на return 250 Гц.",
        link="https://blackroosteraudio.com/en/products/ro-140",
        uses=[("Lead Vocal", "Reverb / пространство", True), ("Малый барабан / Snare / Clap", "Reverb / пространство", False), ("Strings", "Reverb / пространство", False)],
        controls=[
            ctl("Material", "Тип материала пластины.", "Меняет яркость и плотность хвоста.", "Steel/Plate как старт."),
            ctl("Pre-Delay", "Задержка начала реверба.", "Отделяет источник от хвоста.", "20–35 мс."),
            ctl("Decay", "Длина хвоста.", "Больше — длиннее.", "1.5–3 с."),
            ctl("Damping", "Затухание верха.", "Темнее/ярче.", "По источнику."),
            ctl("Mix", "Сухой/обработанный баланс.", "На send 100% wet.", "100%."),
        ],
        starter=[("Material", "Plate"), ("Pre-Delay", "25 ms"), ("Decay", "2 s"), ("Damping", "Medium"), ("Mix", "100%")],
    ),
    _card(
        "RO-SPR",
        category="Reverb", family="Spring reverbs",
        kind="Винтажный пружинный реверб",
        where="Гитары, клавиши, вокал, творческие send-эффекты",
        description=("RO-SPR — пружинный реверб с шестью типами пружин, bass cut, трёхполосным EQ и управлением длиной. "
                     "Он даёт характерный «boing» и psychedelic-окрас, который трудно получить пластиной. "
                     "На гитаре это классика, на вокале — заметный творческий эффект."),
        note="Spring type выбирайте под характер; Bass Cut 100–200 Гц, чтобы низ не гудел. На вокале Mix 15–30% через send.",
        link="https://blackroosteraudio.com/en/products/ro-spr",
        uses=[("Electric Guitar", "Reverb / пространство", True), ("Electric Piano / Keys / Organ", "Reverb / пространство", False), ("Lead Vocal", "Reverb / пространство", False)],
        controls=[
            ctl("Spring Type", "Тип пружины.", "Меняет характер и длину.", "Spring 1–3 как старт."),
            ctl("Length", "Длина пружины/хвоста.", "Дольше — больше пространства.", "Средне."),
            ctl("Bass Cut", "Срез низа на входе.", "Убирает гул.", "100–200 Гц."),
            ctl("Three-Band EQ", "Тембр хвоста.", "Тёмнее/ярче.", "По источнику."),
            ctl("Mix", "Сухой/обработанный баланс.", "На send 100% wet.", "100%."),
        ],
        starter=[("Spring Type", "Spring 1"), ("Length", "Medium"), ("Bass Cut", "150 Hz"), ("Three-Band EQ", "Flat"), ("Mix", "100%")],
    ),
    _card(
        "TD-201",
        category="Delay", family="Multi-tap и layered delays",
        kind="Винтажный многоголовочный ленточный эхо",
        where="Гитары, вокал, клавиши, transition, send",
        description=("TD-201 — ленточное эхо с несколькими головками, в духе классического tape delay. "
                     "Он даёт тёплые повторяющиеся слои, ping-pong и модуляцию скорости; фильтр и feedback "
                     "позволяют убрать грязь и не забить микс. Это character-delay, а не чистый цифровой повтор."),
        note="Начните с 1/8 или 1/4, Feedback 15–30%, HPF 200–500 Гц и LPF 4–8 кГц. На send — 100% wet.",
        link="https://blackroosteraudio.com/en/products/td-201",
        uses=[("Electric Guitar", "Delay / echo", True), ("Lead Vocal", "Delay / echo", False), ("FX / Transitions / Sound Design", "Delay / echo", False)],
        controls=[
            ctl("Delay Time", "Время задержки.", "Меняет ритм повторов.", "1/8 или 1/4."),
            ctl("Feedback", "Количество возвратов.", "Больше — длиннее хвост.", "15–30%."),
            ctl("Heads", "Активные головки.", "Меняет рисунок повторов.", "2–3 головки."),
            ctl("Wow / Flutter", "Модуляция скорости ленты.", "Добавляет движение.", "Малые значения."),
            ctl("Filter", "Тембр повторов.", "Убирает резкий верх/низ.", "HPF 200–500 Гц, LPF 4–8 кГц."),
            ctl("Mix", "Сухой/обработанный баланс.", "На send 100% wet.", "100%."),
        ],
        starter=[("Delay Time", "1/8"), ("Feedback", "20%"), ("Heads", "2–3"), ("Wow / Flutter", "Low"), ("Filter", "HPF 300 Hz / LPF 6 kHz"), ("Mix", "100%")],
    ),
    _card(
        "Cypress TT-15",
        category="Guitar и bass rigs", family="Clean, crunch и boutique guitar amps",
        kind="Бесплатный гитарный усилитель с чистым и crunch-звуком",
        where="Электрогитара, чистый и слегка перегруженный тон, DI",
        description=("Cypress TT-15 — бесплатный amp-sim маломощного винтажного усилителя. "
                     "Он быстро даёт чистый, слегка хрустящий тон и хорошо реагирует на гитарную громкость. "
                     "Шесть органов повторяют панель: Power, Output, Cabinet, Gain, Tone и Volume; главное — не перегрузить вход."),
        note="Gain до лёгкого crunch, Tone срезает верх, Cabinet отключайте, если играете через внешний кабинет.",
        link="https://blackroosteraudio.com/en/products/cypress-tt-15",
        uses=[("Electric Guitar", "Amp / cabinet / pedal", True), ("Guitar Bus", "Сатурация / цвет", False)],
        controls=[
            ctl("Power", "Включает обработку.", "Выключено — сухой сигнал.", "Включено."),
            ctl("Output", "Мощность оконечника.", "7 ватт раньше срывается, 15 ватт плотнее.", "15 W."),
            ctl("Cabinet", "Кабинет 2x12.", "Выключено — резче и суше.", "Включено."),
            ctl("Gain", "Уровень перегруза преампа.", "Больше — грязнее и плотнее.", "До умеренного crunch."),
            ctl("Tone", "Срез верха.", "Меньше — темнее.", "По вкусу."),
            ctl("Volume", "Выходной уровень.", "Больше — подталкивает оконечник.", "Без клиппинга."),
        ],
        starter=[("Power", "Вкл."), ("Output", "15 W"), ("Cabinet", "Вкл."), ("Gain", "10 часов"), ("Tone", "12 часов"), ("Volume", "По уровню")],
    ),
    _card(
        "GA-GT2",
        category="Guitar и bass rigs", family="Clean, crunch и boutique guitar amps",
        kind="Гитарный и басовый преамп/DI с перегрузом",
        where="Гитара, бас, вокал через DI, тяжёлый тон",
        description=("GA-GT2 — гитарный и басовый преамп/DI, который быстро даёт характер от винтажного до тяжёлого. "
                     "Gain управляет перегрузом, трёхполосный EQ и Presence формируют тон, Output — уровень. "
                     "Это удобный вход для DI-записи, когда нужен готовый характер без полного amp-suite."),
        note="Gain до нужного характера, Output level-match. Для баса срежьте лишний верх LPF, чтобы не спорить с тарелками.",
        link="https://blackroosteraudio.com/en/products/ga-gt2",
        uses=[("Electric Guitar", "Amp / cabinet / pedal", True), ("Bass Guitar", "Amp / cabinet / pedal", False)],
        controls=[
            ctl("Gain", "Перегруз преампа.", "Больше — агрессивнее.", "По жанру."),
            ctl("Bass", "Низ.", "Больше — тяжелее.", "По инструменту."),
            ctl("Mid", "Середина.", "Больше — разборчивее.", "Центр."),
            ctl("Treble", "Верх.", "Больше — ярче.", "Умеренно."),
            ctl("Presence", "Атака.", "Больше — резче.", "Мало."),
            ctl("Output", "Выход.", "Уровень.", "Level-match."),
        ],
        starter=[("Gain", "Medium"), ("Bass", "50%"), ("Mid", "50%"), ("Treble", "50%"), ("Presence", "30%"), ("Output", "Level-match")],
    ),
    _card(
        "Edelweiss '72",
        category="Channel strips и macros", family="Console channel strips",
        kind="Винтажный канальный strip для микса и мастеринга",
        where="Вокал, барабаны, инструменты, шина, мастер",
        description=("Edelweiss '72 — динамичный канальный toolchain для микса и мастеринга. "
                     "В одном окне собраны вход, фильтр, EQ и компрессия; порядок и глубина позволяют "
                     "быстро получить плотный, «взрослый» тон. Это не макрос с одной ручкой, а полноценный strip "
                     "для осознанной настройки."),
        note="Сначала Input и фильтры, затем EQ ±1–2 dB и компрессия 1–3 dB. На мастере оставьте больше запаса.",
        link="https://blackroosteraudio.com/en/products/edelweiss72",
        uses=[("Lead Vocal", "Channel strip / macro", True), ("Drum Bus", "Channel strip / macro", False), ("Mix Bus / Stereo Bus", "Компрессия / уровень", False)],
        controls=[
            ctl("Input / Trim", "Gain staging входа.", "Больше — плотнее и окрашеннее.", "Оставить headroom."),
            ctl("HPF / LPF", "Фильтры до EQ.", "Убирают края спектра.", "HPF 60–100 Гц."),
            ctl("EQ", "Тональная коррекция strip.", "Меняет баланс.", "±1–2 dB."),
            ctl("Compressor", "Динамика канала.", "Плотнее и ровнее.", "1–3 dB GR."),
            ctl("Make-Up / Output", "Компенсация уровня.", "Честный A/B.", "Level-match."),
        ],
        starter=[("Input / Trim", "Headroom"), ("HPF", "80 Hz"), ("EQ", "0 dB"), ("Compressor", "2 dB GR"), ("Make-Up / Output", "Level-match")],
    ),
    _card(
        "VWB-1X",
        category="Channel strips и macros", family="Современные универсальные strips",
        kind="Винтажный канальный strip: EQ, компрессия, сатурация",
        where="Вокал, барабаны, гитары, бас, шины",
        description=("VWB-1X — винтажный mixing workbench: канал аналоговой консоли в одном плагине. "
                     "EQ, компрессия и сатурация собраны в логичную цепочку, поэтому можно быстро получить "
                     "готовый тон без сборки отдельных плагинов. Модули включаются по необходимости, "
                     "а Output помогает честно сравнить с dry."),
        note="Включайте только нужные модули. Input без клипа, компрессия 1–3 dB, EQ широко; Output level-match.",
        link="https://blackroosteraudio.com/en/products/vwb-1x",
        uses=[("Lead Vocal", "Channel strip / macro", True), ("Drum Bus", "Channel strip / macro", False), ("Guitar Bus", "Channel strip / macro", False)],
        controls=[
            ctl("Input / Drive", "Gain staging и сатурация входа.", "Больше — плотнее и громче.", "Headroom."),
            ctl("EQ", "Тональные полосы канала.", "Меняет баланс.", "±1–3 dB."),
            ctl("Compressor", "Динамика канала.", "Плотнее и ровнее.", "1–3 dB GR."),
            ctl("Saturation", "Дополнительная окраска.", "Теплее/грязнее.", "Мало."),
            ctl("Output", "Компенсация уровня.", "A/B.", "Level-match."),
        ],
        starter=[("Input / Drive", "Headroom"), ("EQ", "0 dB"), ("Compressor", "2 dB GR"), ("Saturation", "Low"), ("Output", "Level-match")],
    ),
    _card(
        "PS-VC1",
        category="Channel strips и macros", family="Vocal chains",
        kind="Полный вокальный канал из шести модулей",
        where="Лид-вокал, бэк-вокал, речь, вокальная шина",
        description=("PS-VC1 — вокальная цепочка Professional Series: шесть модулей на одной панели. "
                     "Она закрывает cleanup, EQ, компрессию, сатурацию, de-ess и выход, сохраняя порядок обработки. "
                     "Это быстрый старт для вокала, но каждый модуль всё равно нужно настраивать под запись."),
        note="Сначала Input и cleanup, затем EQ, компрессия 2–3 dB, de-ess по необходимости. Не включайте все модули сразу.",
        link="https://blackroosteraudio.com/en/products/ps-vc1",
        uses=[("Lead Vocal", "Channel strip / macro", True), ("Backing Vocals", "Channel strip / macro", False), ("Speech / Podcast / Dialog", "Channel strip / macro", False)],
        controls=[
            ctl("Input", "Уровень входа цепочки.", "Headroom и плотность.", "Без клипа."),
            ctl("Cleanup / Filter", "Фильтр и чистка низа.", "Убирает гул и rumble.", "HPF 70–100 Гц."),
            ctl("EQ", "Тональная коррекция вокала.", "Ясность и тело.", "±1–2 dB."),
            ctl("Compressor", "Динамика вокала.", "Ровнее фраза.", "2–3 dB GR."),
            ctl("Saturation", "Лёгкая окраска.", "Плотнее и ярче.", "Мало."),
            ctl("De-Esser", "Контроль сибилянтов.", "Мягче «с» и «ш».", "По необходимости."),
            ctl("Output", "Финальный уровень.", "A/B.", "Level-match."),
        ],
        starter=[("Input", "Headroom"), ("Cleanup / Filter", "80 Hz"), ("EQ", "0 dB"), ("Compressor", "2–3 dB GR"), ("Saturation", "Low"), ("De-Esser", "Off"), ("Output", "Level-match")],
    ),
]


BLACK_ROOSTER_CONTROLS = {p["name"]: p.pop("controls") for p in BLACK_ROOSTER_PLUGINS}
BLACK_ROOSTER_STARTERS = {p["name"]: p.pop("starter") for p in BLACK_ROOSTER_PLUGINS}


BLACK_ROOSTER_USES = {
    p["name"]: [(u["source"], u["task"]) for u in p["uses"]]
    for p in BLACK_ROOSTER_PLUGINS
}
