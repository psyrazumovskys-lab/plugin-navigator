"""New installed effects that were missing from the 3.27.1 catalogue.

The cards below follow the same pipeline as the rest of the curated catalogue:
product fields here, product-specific Control names in NEW_EFFECTS_CONTROLS,
starter values in NEW_EFFECTS_STARTERS, and plain-language entries in
plain_language_guide.json. Descriptions are written for a mixing musician:
what the tool does, where it belongs, and what to check.

Only products that are (a) present in the user's installed list, (b) effects
rather than instruments, and (c) absent from the 3.27.1 catalogue are included.
Reaper/Cockos and all VSTi/VST3i instruments are deliberately excluded.
"""

from __future__ import annotations

import re


def ctl(name, role, hear, start):
    return {
        "name": name,
        "role": role,
        "hear": hear,
        "start": start,
        "evidence": "Product-specific curated map",
    }


SITES = {
    "M Media Audio": "https://www.mmediaaudio.com/",
    "Mercurial Tones": "https://shop.mercurialtones.com/",
    "Cradle": "https://cradle.app/",
    "Dada Life": "https://dadalife.com/",
    "iZotope": "https://www.izotope.com/",
    "Heavyocity": "https://heavyocity.com/",
    "Kazrog": "https://kazrog.com/",
    "Auburn Sounds": "https://www.auburnsounds.com/",
    "Illformed": "https://illformed.com/",
    "Krotos": "https://krotos.studio/",
    "Ablaze": "https://ablazeaudio.com/",
    "Cure Audio": "https://cure.audio/",
    "Analog Obsession": "https://analogobsession.com/",
    "Cakewalk": "https://www.cakewalk.com/",
    "Acon Digital": "https://acondigital.com/",
}


def card(*, name, developer, category, family, kind, where, description, note,
         link, uses, controls, starter, markers, priority="Основной",
         version="", manual=None):
    return {
        "id": re.sub(r"[^a-z0-9]+", "-", name.casefold()).strip("-"),
        "category": category,
        "family": family,
        "name": name,
        "developer": developer,
        "version": version,
        "kind": kind,
        "where": where,
        "description": description,
        "analoguesText": "",
        "priority": priority,
        "note": f"Установленная версия {version}. {note}" if version else note,
        "link": link,
        "uses": [{"source": source, "task": task, "primary": primary}
                 for source, task, primary in uses],
        "official": {
            "vendor": developer,
            "productPage": link,
            "vendorSite": SITES.get(developer, ""),
            "manualHub": manual or SITES.get(developer, ""),
            "referenceType": "Точная официальная страница продукта",
            "verifiedOn": "2026-10-17",
            "note": "Официальная страница продукта; названия ручек сверены с описанием интерфейса.",
        },
        "controls": [ctl(*c) for c in controls],
        "starter": starter,
        "markers": markers,
    }


M = "https://www.mmediaaudio.com/plugins/"
MT = "https://shop.mercurialtones.com/products/"

NEW_EFFECTS_PLUGINS = [
    card(
        name="Alternate Timeline", developer="M Media Audio",
        category="EQ и tone shaping", family="Linear-phase и mastering EQ",
        kind="Мастер-процессор, который задаёт характер эпохи",
        where="Микс-шина, мастер, отдельные шины и инструменты",
        description=(
            "Alternate Timeline — это мастер-процессор, который одним выбором эпохи задаёт "
            "полосу, EQ, компрессию, сатурацию, ширину и уровень шума. Внутри четырнадцать "
            "готовых характеров: от цилиндра и проволоки до 1990-х, 2000-х и Modern. "
            "Каждая ручка потом двигается относительно выбранной эпохи, поэтому плагин "
            "удобно использовать как быстрый способ придать миксу цельность, а не как "
            "исторический музей. Начинайте с Modern или 1990s, сравнивайте с bypass на "
            "равной громкости и не гонитесь за громкостью: эпоха — это тон, а не мастеринг."
        ),
        note="Начните с Modern или 1990s и малого Amount. Сравнивайте с bypass на равной громкости; эпоха не должна становиться громче.",
        link=M + "alternate-timeline/", version="1.0.0",
        uses=[("Mix Bus / Stereo Bus", "EQ / тон", True),
              ("Premaster / Mastering", "EQ / тон", False),
              ("Instrument Stem", "EQ / тон", False)],
        controls=[
            ("Era", "Выбирает готовый характер эпохи.", "Меняет весь тон, динамику и шум.", "Modern или 1990s."),
            ("Amount / Mix", "Глубина обработки.", "Больше — сильнее характер и плотность.", "20–40%."),
            ("EQ / Tilt", "Баланс низа и верха внутри эпохи.", "Влево — теплее, вправо — ярче.", "По центру; малые движения."),
            ("Compression", "Компрессия выбранной эпохи.", "Больше — плотнее и ровнее.", "1–3 dB GR."),
            ("Saturation", "Сатурация и шум эпохи.", "Больше — грязнее и старее.", "10–25%."),
            ("Output", "Компенсация уровня.", "Нужна для честного A/B.", "Level-match с bypass."),
        ],
        starter=[("Era", "1990s"), ("Amount / Mix", "30%"), ("Compression", "2 dB GR"),
                 ("Saturation", "15%"), ("Output", "Level-match")],
        markers={"level": "medium", "status": "gem", "chars": ["color"]},
    ),
    card(
        name="Fifth Order", developer="M Media Audio",
        category="Saturation и color", family="Console, preamp и analog path",
        kind="Двухканальный ламповый преамп с мягкой окраской",
        where="Вокал, барабаны, бас, гитары, синты и шины",
        description=(
            "Fifth Order — бесплатный двухканальный ламповый преамп класса A. У каждого "
            "канала есть Input, Output, Bass и Treble, а между ними всегда включена "
            "небольшая окраска: она округляет края и добавляет плотность, но не имеет "
            "отдельной кнопки. Link связывает каналы, Auto-Level сравнивает вход и выход "
            "по RMS и не даёт громкости обмануть слух. Это не чистый преамп для "
            "академической записи, а быстрый способ сделать источник теплее и «дороже». "
            "Начните с малого Input и сравните с bypass."
        ),
        note="Input 1–3 dB, Bass/Treble по центру, Auto-Level On. Не путайте окраску с громкостью.",
        link=M + "fifth-order/", version="1.0.0",
        uses=[("Lead Vocal", "Сатурация / цвет", True),
              ("Drum Bus", "Сатурация / цвет", False),
              ("Bass Guitar", "Сатурация / цвет", False),
              ("Synth / Keys Bus", "Сатурация / цвет", False)],
        controls=[
            ("Input", "Сколько сигнала заходит в лампу.", "Больше — плотнее и грязнее.", "1–3 dB."),
            ("Output", "Выходной уровень канала.", "Компенсирует громкость.", "Level-match."),
            ("Bass", "Низкая полка.", "Больше — теплее и тяжелее.", "±1 dB."),
            ("Treble", "Высокая полка.", "Больше — ярче и воздушнее.", "±1 dB."),
            ("Link", "Связывает два канала.", "Одинаковые настройки L/R.", "On для шины, Off для двух источников."),
            ("Auto-Level", "Сравнивает вход и выход по RMS.", "Убирает эффект «громче лучше».", "On."),
        ],
        starter=[("Input", "2 dB"), ("Output", "Level-match"), ("Bass", "0 dB"),
                 ("Treble", "0 dB"), ("Link", "On"), ("Auto-Level", "On")],
        markers={"level": "simple", "status": "workhorse", "chars": ["color"]},
    ),
    card(
        name="Iron Deck", developer="M Media Audio",
        category="Saturation и color", family="Tape machine",
        kind="Двухканальная ленточная машина с мягкой компрессией",
        where="Барабаны, бас, гитары, вокал, шины и мастер",
        description=(
            "Iron Deck — бесплатная двухканальная ленточная машина. Каждый канал "
            "независим: можно обрабатывать левый и правый по-разному или использовать "
            "один канал на моно-дорожке. Внутри есть сатурация, мягкая RMS-компрессия, "
            "выбор скорости и кривые IEC/NAB, поэтому плагин добавляет не только "
            "«тепло», но и вес, и лёгкое выравнивание транзиентов. На барабанах он "
            "округляет атаку, на вокале добавляет плотность, на шине — склеивает. "
            "Начните с умеренного REC и сравните с bypass."
        ),
        note="REC 2–4, скорость 15 ips, IEC. На шине — малый Input, на дорожке можно сильнее.",
        link=M + "iron-deck/", version="1.0.0",
        uses=[("Drum Bus", "Сатурация / цвет", True),
              ("Bass Guitar", "Сатурация / цвет", False),
              ("Lead Vocal", "Сатурация / цвет", False),
              ("Mix Bus / Stereo Bus", "Сатурация / цвет", False)],
        controls=[
            ("REC / Input", "Уровень записи на ленту.", "Больше — сильнее сатурация и компрессия.", "2–4 по индикатору."),
            ("Speed", "Скорость ленты.", "Меняет верх и характер сжатия.", "15 ips."),
            ("EQ / IEC-NAB", "Кривая эквализации.", "Меняет баланс верха и низа.", "IEC."),
            ("Bias", "Подмагничивание.", "Меняет мягкость и потерю верха.", "По умолчанию."),
            ("Output", "Выходной уровень.", "Нужен для A/B.", "Level-match."),
        ],
        starter=[("REC / Input", "3"), ("Speed", "15 ips"), ("EQ / IEC-NAB", "IEC"),
                 ("Bias", "Default"), ("Output", "Level-match")],
        markers={"level": "simple", "status": "gem", "chars": ["color"]},
    ),
    card(
        name="Magic Buss", developer="M Media Audio",
        category="Dynamics", family="VCA и bus-компрессоры",
        kind="Три компрессора последовательно: FET, VCA и Vari-Mu",
        where="Drum bus, instrument bus, mix bus, premaster",
        description=(
            "Magic Buss — это три компрессора в одной цепочке: FET, VCA и Vari-Mu. "
            "У каждой ступени свой характер, свой параллельный Mix и возможность "
            "переставить порядок. По умолчанию каналы не связаны, поэтому левый и "
            "правый компрессируются независимо; это даёт более естественную ширину, "
            "но требует проверки моно. Плагин сделан для glue и плотности на шине, "
            "а не для исправления отдельных дорожек. Начните с малых Mix на всех "
            "ступенях и добавляйте характер постепенно."
        ),
        note="FET 1–2 dB, VCA 1–2 dB, Vari-Mu 1 dB, Mix 30–50%. Проверить моно и уровень.",
        link=M + "magic-buss/", version="1.1.0",
        uses=[("Drum Bus", "Компрессия / уровень", True),
              ("Mix Bus / Stereo Bus", "Компрессия / уровень", True),
              ("Instrument Stem", "Компрессия / уровень", False)],
        controls=[
            ("FET", "Быстрая пиковая компрессия.", "Больше — жёстче и агрессивнее.", "1–2 dB GR."),
            ("VCA", "Мягкая RMS-компрессия.", "Больше — ровнее и плотнее.", "1–2 dB GR."),
            ("Vari-Mu", "Медленная ламповая компрессия.", "Больше — теплее и музыкальнее.", "1 dB GR."),
            ("Mix", "Параллельный бленд каждой ступени.", "Меньше — сохраняет атаку.", "30–50%."),
            ("Order", "Меняет порядок ступеней.", "Меняет реакцию следующих компрессоров.", "FET → VCA → Vari-Mu."),
            ("Link", "Связывает каналы.", "Link — классическая стерео-компрессия.", "On для шины."),
            ("Output", "Компенсация уровня.", "Нужна для A/B.", "Level-match."),
        ],
        starter=[("FET", "1.5 dB GR"), ("VCA", "1.5 dB GR"), ("Vari-Mu", "1 dB GR"),
                 ("Mix", "35%"), ("Order", "FET → VCA → Vari-Mu"), ("Link", "On")],
        markers={"level": "medium", "status": "workhorse", "chars": ["color", "swiss"]},
    ),
    card(
        name="Speaker Breaker", developer="M Media Audio",
        category="Low-end processing", family="Kick, bass и body processors",
        kind="Динамическая коррекция низа по пяти полосам",
        where="Kick, bass, drum bus, mix bus, master",
        description=(
            "Speaker Breaker следит за балансом низа в реальном времени. Он смотрит "
            "на пять областей — sub, kick, low bass, upper bass и low-mid boxiness — "
            "и мягко убирает ту, которая вылезает вперёд относительно всего сигнала. "
            "Это не сабвуферный фильтр и не компрессор: плагин не убивает низ, а "
            "возвращает его в баланс, чтобы микс переводился на колонках, в машине и "
            "на телефоне. Начните с Neutral и Blend 50%, сравните с bypass."
        ),
        note="Neutral, Blend 50%. Если индикатор почти не загорается — низ уже в порядке, не добавляйте обработку.",
        link=M + "speaker-breaker/", version="1.0.0",
        uses=[("Бочка / Kick", "Низ / фундамент", True),
              ("Bass Guitar", "EQ / тон", True),
              ("Drum Bus", "EQ / тон", False),
              ("Mix Bus / Stereo Bus", "EQ / тон", False)],
        controls=[
            ("Contour", "Характер коррекции: Warm, Neutral, Open.", "Warm даёт низу больше свободы, Open — чище.", "Neutral."),
            ("Blend", "Параллельная смесь коррекции и dry.", "Меньше — прозрачнее, больше — сильнее контроль.", "50%."),
            ("Low Band Meter", "Показывает перегруз низких полос.", "Короткие вспышки — норма, постоянная засветка — перегруз.", "Короткие вспышки."),
            ("Output", "Выходной уровень.", "Компенсирует обработку.", "Level-match."),
        ],
        starter=[("Contour", "Neutral"), ("Blend", "50%"), ("Output", "Level-match")],
        markers={"level": "simple", "status": "gem", "chars": ["swiss"]},
    ),
    card(
        name="The Black Clamp", developer="M Media Audio",
        category="Dynamics", family="FET-компрессоры",
        kind="Двухканальный FET-компрессор с быстрой атакой",
        where="Барабаны, бас, гитары, вокал, drum bus, master",
        description=(
            "The Black Clamp — двухканальный FET-компрессор с быстрой атакой и "
            "характерным гармоническим окрасом. Каждый канал полностью независим, "
            "Link связывает их в стерео, а M/S позволяет обрабатывать середину и "
            "стороны отдельно. Это компрессор для punch и плотности: на барабанах "
            "он подчёркивает удар, на басу добавляет собранность, на вокале — "
            "агрессию. Начните с 2–4 dB GR и проверьте, не съел ли он атаку."
        ),
        note="2–4 dB GR, Attack по транзиенту, Release по темпу. M/S только после проверки стерео.",
        link=M + "the-black-clamp/", version="1.0.0",
        uses=[("Малый барабан / Snare / Clap", "Компрессия / уровень", True),
              ("Bass Guitar", "Компрессия / уровень", True),
              ("Lead Vocal", "Компрессия / уровень", False),
              ("Drum Bus", "Компрессия / уровень", False)],
        controls=[
            ("Input", "Уровень в компрессор.", "Больше — сильнее GR и окраска.", "2–4 dB GR."),
            ("Attack", "Скорость атаки.", "Быстрее — меньше транзиента, медленнее — больше удара.", "По источнику."),
            ("Release", "Скорость восстановления.", "Быстрее — плотнее, медленнее — свободнее.", "По темпу."),
            ("Ratio", "Степень сжатия.", "Больше — жёстче контроль.", "4:1."),
            ("Link / M/S", "Режим каналов.", "Link — стерео, M/S — раздельная обработка.", "Link."),
            ("Output", "Выходной уровень.", "Нужен для A/B.", "Level-match."),
        ],
        starter=[("Input", "2–4 dB GR"), ("Attack", "Средне-быстрая"), ("Release", "По темпу"),
                 ("Ratio", "4:1"), ("Link / M/S", "Link")],
        markers={"level": "medium", "status": "workhorse", "chars": ["pro"]},
    ),
    card(
        name="The Mad Scientist", developer="M Media Audio",
        category="Dynamics", family="Vari-mu и tube compression",
        kind="Параллельный компрессор по средней громкости с ламповым входом",
        where="Drum bus, vocal bus, bass, mix bus, parallel compression",
        description=(
            "The Mad Scientist — параллельный RMS-компрессор с ламповым входным "
            "каскадом. Чем сильнее Gain, тем больше чётных гармоник и плотности; "
            "при уменьшении Gain плагин снова звучит чисто. Фиксированное ratio 4:1 "
            "делает его предсказуемым на шинах, а Mix даёт классическую параллельную "
            "компрессию. M/S сохраняет ширину под сильным сжатием. Это не прозрачный "
            "контроль пиков, а инструмент для плотности и характера."
        ),
        note="Gain 2–4 dB, Mix 50–70%, Auto-release On. На мастере — только малые значения.",
        link=M + "the-mad-scientist/", version="1.0.0",
        uses=[("Drum Bus", "Компрессия / уровень", True),
              ("Vocal Bus", "Компрессия / уровень", True),
              ("Bass Guitar", "Компрессия / уровень", False),
              ("Mix Bus / Stereo Bus", "Компрессия / уровень", False)],
        controls=[
            ("Gain", "Входной уровень и количество ламповой сатурации.", "Больше — плотнее и теплее.", "2–4 dB."),
            ("Threshold", "Порог RMS-компрессора.", "Ниже — больше сжатия.", "По индикатору GR."),
            ("Mix", "Параллельная смесь dry/wet.", "50% сохраняет атаку, 100% — полная плотность.", "50–70%."),
            ("M/S", "Раздельная обработка середины и сторон.", "Сохраняет ширину.", "Off, если нет задачи."),
            ("Auto-release", "Программно-зависимый release.", "Музыкальнее фиксированного.", "On."),
            ("Output", "Выходной уровень.", "Нужен для A/B.", "Level-match."),
        ],
        starter=[("Gain", "3 dB"), ("Threshold", "По GR"), ("Mix", "60%"),
                 ("M/S", "Off"), ("Auto-release", "On")],
        markers={"level": "medium", "status": "gem", "chars": ["color"]},
    ),
    card(
        name="Thunderbuss Mix", developer="M Media Audio",
        category="Dynamics", family="VCA и bus-компрессоры",
        kind="Бесплатная 2-bus цепочка: vari-mu, сатурация и limiter",
        where="Mix bus, drum bus, instrument bus, premaster",
        description=(
            "Thunderbuss Mix — бесплатная 2-bus цепочка из трёх ступеней: vari-mu "
            "компрессор, ламповая сатурация и look-ahead limiter с фиксированным "
            "потолком −0.3 dBFS. У компрессора только Threshold, автоматический "
            "makeup и sidechain-фильтр; сатурация level-matched, поэтому ручка "
            "добавляет характер, а не громкость. Это готовый «клей» для шины, когда "
            "нужно быстро собрать микс, а не строить длинную цепь. Начните с малого "
            "Threshold и проверьте, не перегружен ли limiter."
        ),
        note="Threshold до 2–3 dB GR, Saturation 10–20%, limiter — только на пиках. Потолок фиксирован.",
        link=M + "thunderbuss-mix/", version="1.0.0",
        uses=[("Mix Bus / Stereo Bus", "Компрессия / уровень", True),
              ("Drum Bus", "Компрессия / уровень", False),
              ("Instrument Stem", "Компрессия / уровень", False)],
        controls=[
            ("Threshold", "Глубина vari-mu компрессии.", "Ниже — плотнее и ровнее.", "2–3 dB GR."),
            ("SC HP", "Фильтр низа в sidechain.", "Убирает реакцию на kick/bass.", "80–120 Hz."),
            ("Saturation", "Ламповая окраска.", "Больше — теплее и плотнее.", "10–20%."),
            ("Limiter", "Драйв в фиксированный потолок.", "Больше — громче и плотнее.", "Только на пиках."),
            ("Meter", "VU или GR.", "VU показывает пик, GR — работу компрессора.", "GR при настройке."),
            ("Output", "Выходной уровень.", "Компенсация.", "Level-match."),
        ],
        starter=[("Threshold", "2 dB GR"), ("SC HP", "100 Hz"), ("Saturation", "15%"),
                 ("Limiter", "По пикам"), ("Meter", "GR")],
        markers={"level": "simple", "status": "workhorse", "chars": ["swiss"]},
    ),
    card(
        name="Velvet Crush", developer="M Media Audio",
        category="EQ и tone shaping", family="Air, presence и high-frequency tone",
        kind="Динамическая коррекция верха по шести полосам",
        where="Вокал, тарелки, гитары, синты, шины и мастер",
        description=(
            "Velvet Crush следит за балансом верха и мягко убирает полосы, которые "
            "вылезают вперёд: presence, edge, clarity, sparkle, air и ultra-air. "
            "Он не добавляет яркость, а возвращает верх в баланс, поэтому подходит "
            "для уставших от резкости миксов. На тарелках и вокале плагин убирает "
            "жёсткость, не делая звук тусклым. Начните с Silk и Blend 50%, "
            "сравните с bypass на равной громкости."
        ),
        note="Silk, Blend 50%. Если верх уже сбалансирован, плагин почти не должен работать.",
        link=M + "velvet-crush/", version="1.0.0",
        uses=[("Lead Vocal", "EQ / тон", True),
              ("Overheads", "EQ / тон", True),
              ("Acoustic Guitar", "EQ / тон", False),
              ("Mix Bus / Stereo Bus", "EQ / тон", False)],
        controls=[
            ("Contour", "Характер коррекции: Silk, Velvet, Air.", "Silk мягче, Air контролирует сильнее.", "Silk."),
            ("Blend", "Параллельная смесь коррекции и dry.", "Меньше — прозрачнее.", "50%."),
            ("High Band Meter", "Показывает перегруз верхних полос.", "Короткие вспышки — норма.", "Короткие вспышки."),
            ("Output", "Выходной уровень.", "Компенсация.", "Level-match."),
        ],
        starter=[("Contour", "Silk"), ("Blend", "50%"), ("Output", "Level-match")],
        markers={"level": "simple", "status": "gem", "chars": ["swiss"]},
    ),
    card(
        name="Violet Crown", developer="M Media Audio",
        category="Channel strips и macros", family="Современные универсальные strips",
        kind="Стерео-стрип: шестиполосный EQ и RMS bus-компрессор",
        where="Mix bus, instrument bus, drum bus, отдельные источники",
        description=(
            "Violet Crown — бесплатный стерио-стрип: шесть фильтров EQ с отдельными "
            "boost и cut на каждую полосу плюс RMS-компрессор с программно-зависимым "
            "auto-release. EQ можно ставить до или после компрессора, а вход и выход "
            "дают запас по уровню. Это быстрый способ собрать шину: сначала broad EQ, "
            "потом мягкая компрессия, затем проверка моно. Плагин не заменяет "
            "мастер-цепочку, но хорошо работает как финишер инструментальной шины."
        ),
        note="EQ ±1–3 dB, Comp 1–3 dB GR, EQ-first. Проверить моно и level-match.",
        link=M + "violet-crown/", version="1.0.0",
        uses=[("Mix Bus / Stereo Bus", "EQ / тон", True),
              ("Drum Bus", "Channel strip / macro", False),
              ("Instrument Stem", "Channel strip / macro", False)],
        controls=[
            ("Low Shelf", "Низкая полка.", "Больше — вес, меньше — чище.", "±1–2 dB."),
            ("Mid Peak", "Средняя полоса.", "Двигает тело и присутствие.", "±1–2 dB."),
            ("High Shelf", "Высокая полка.", "Больше — воздух, меньше — мягче.", "±1–2 dB."),
            ("Compressor", "RMS bus-компрессор.", "Больше — плотнее и ровнее.", "1–3 dB GR."),
            ("EQ / Comp Order", "Порядок EQ и компрессора.", "Меняет, что попадает в детектор.", "EQ → Comp."),
            ("Output", "Выходной уровень.", "Компенсация.", "Level-match."),
        ],
        starter=[("Low Shelf", "0 dB"), ("Mid Peak", "0 dB"), ("High Shelf", "0 dB"),
                 ("Compressor", "2 dB GR"), ("EQ / Comp Order", "EQ → Comp")],
        markers={"level": "simple", "status": "workhorse", "chars": ["swiss"]},
    ),
    card(
        name="Volume Dealer", developer="M Media Audio",
        category="Dynamics", family="Brickwall limiters",
        kind="True-peak limiter с LUFS-метром и целевой громкостью",
        where="Master, premaster, mix bus, стемы",
        description=(
            "Volume Dealer — бесплатный true-peak limiter с полным LUFS-метром. "
            "Он ставится последним на мастер: играете трек, ждёте, пока Integrated "
            "LUFS стабилизируется, нажимаете Set Level — плагин сам считает "
            "корректирующую громкость. Это удобно для быстрого приведения микса к "
            "целевому уровню без ручного угадывания. Limiter не должен исправлять "
            "плохой баланс: сначала микс, потом громкость. Начните с потолка −1 dBTP."
        ),
        note="Потолок −1 dBTP, Gain только после баланса. Set Level — один раз, затем проверка на нескольких системах.",
        link=M + "volume-dealer/", version="1.0.0",
        uses=[("Premaster / Mastering", "Limiter / clipper", True),
              ("Mix Bus / Stereo Bus", "Limiter / clipper", False),
              ("Instrument Stem", "Limiter / clipper", False)],
        controls=[
            ("Ceiling", "Потолок true-peak.", "Ниже — безопаснее для кодеков.", "−1.0 dBTP."),
            ("Gain", "Входной уровень в limiter.", "Больше — громче и плотнее.", "По GR 1–3 dB."),
            ("Set Level", "Считает gain по Integrated LUFS.", "Приводит трек к цели.", "После стабилизации LUFS."),
            ("LUFS Meter", "Показывает Integrated / Short-term.", "Контроль громкости.", "Цель по площадке."),
            ("Release", "Скорость восстановления limiter.", "Быстрее — плотнее, медленнее — чище.", "Auto."),
        ],
        starter=[("Ceiling", "−1.0 dBTP"), ("Gain", "По GR"), ("Set Level", "После LUFS"),
                 ("Release", "Auto")],
        markers={"level": "simple", "status": "workhorse", "chars": ["pro"]},
    ),
    card(
        name="Warm Repeats", developer="M Media Audio",
        category="Delay", family="Multi-tap и layered delays",
        kind="Многоголовочный tape echo с независимым spring reverb",
        where="Вокал, гитара, синты, даб, переходы",
        description=(
            "Warm Repeats — бесплатный многоголовочный tape echo: три головки, "
            "семь комбинаций, регулируемый feedback и отдельный spring reverb, "
            "который работает параллельно, а не поверх эха. Fresh/Worn меняет "
            "характер ленты, Intensity выше 100% уходит в самовозбуждение, а "
            "фильтры в цепи повторов убирают гул и резкость. Это не чистый "
            "цифровой дилей, а инструмент с характером: сначала короткий slap, "
            "потом более длинные хвосты."
        ),
        note="Head Pattern Short, Intensity 20–35%, HP 250 Hz / LP 8 kHz. Для даба — больше feedback и Worn.",
        link=M + "warm-repeats/", version="1.0.0",
        uses=[("Lead Vocal", "Delay / echo", True),
              ("Electric Guitar", "Delay / echo", False),
              ("Synth Lead / Pluck / Arp", "Delay / echo", False),
              ("FX / Transitions / Sound Design", "Delay / echo", False)],
        controls=[
            ("Head Pattern", "Комбинация головок.", "Меняет ритм и плотность повторов.", "Short."),
            ("Repeat Rate", "Время задержки.", "Больше — дальше повтор.", "120–250 ms."),
            ("Intensity", "Количество feedback.", "Больше — длиннее хвост; выше 100% — самовозбуждение.", "20–35%."),
            ("Tape Age", "Fresh или Worn.", "Worn — грязнее и темнее.", "Fresh."),
            ("Spring Reverb", "Независимый пружинный реверб.", "Добавляет пространство к эху.", "10–20%."),
            ("Low / High Cut", "Фильтры повторов.", "Убирают гул и резкость.", "HP 250 / LP 8k."),
        ],
        starter=[("Head Pattern", "Short"), ("Repeat Rate", "180 ms"), ("Intensity", "25%"),
                 ("Tape Age", "Fresh"), ("Spring Reverb", "15%"), ("Low / High Cut", "HP 250 / LP 8k")],
        markers={"level": "simple", "status": "gem", "chars": ["color"]},
    ),
    card(
        name="Dagon", developer="Mercurial Tones",
        category="Dynamics", family="Multiband и spectral dynamics",
        kind="Умное подавление резонансов и слишком громких частей",
        where="Вокал, барабаны, гитары, синты, шины и мастер",
        description=(
            "Dagon — бесплатный spectral-процессор, который ищет не просто громкие "
            "частоты, а резонансы, выделяющиеся относительно соседнего спектра. "
            "Он мягко опускает их и слишком громкие части, не сплющивая весь "
            "источник. Это полезно на вокале с резким «носом», на барабанах с "
            "звенящим металлом и на синтах с опасными пиками. Начните с малого "
            "Amount и сравните с bypass: если источник стал тусклым, обработка "
            "слишком сильная."
        ),
        note="Amount 20–35%, Smart mode. Слушайте на вокале и тарелках; не лечите Dagon плохой баланс.",
        link=MT + "dagon", version="1.0.4",
        uses=[("Lead Vocal", "Убрать резкость / de-harsh", True),
              ("Overheads", "Убрать резкость / de-harsh", False),
              ("Synth Lead / Pluck / Arp", "EQ / тон", False),
              ("Mix Bus / Stereo Bus", "Убрать резкость / de-harsh", False)],
        controls=[
            ("Amount", "Сила подавления резонансов.", "Больше — спокойнее, но можно потерять детали.", "20–35%."),
            ("Mode", "Smart или фиксированный порог.", "Smart реагирует на относительную громкость.", "Smart."),
            ("Sensitivity", "Чувствительность детектора.", "Выше — больше пиков считается проблемой.", "Средняя."),
            ("Mix", "Параллельная смесь.", "Сохраняет атаку и воздух.", "80–100%."),
            ("Output", "Выходной уровень.", "Компенсация.", "Level-match."),
        ],
        starter=[("Amount", "30%"), ("Mode", "Smart"), ("Sensitivity", "Средняя"),
                 ("Mix", "100%"), ("Output", "Level-match")],
        markers={"level": "simple", "status": "gem", "chars": ["swiss"]},
    ),
    card(
        name="Manta", developer="Mercurial Tones",
        category="Delay", family="Multi-tap и layered delays",
        kind="Делей-воркстейшн: девять движков и spectral ducker",
        where="Вокал, гитара, синты, перкуссия, переходы",
        description=(
            "Manta — большой delay-воркстейшн: девять движков, включая tape, BBD, "
            "granular и fractal, восьмиполосный spectral ducker и отдельная "
            "post-FX цепочка для wet-сигнала. Ducker убирает повтор только в тех "
            "полосах, где он конфликтует с dry, поэтому вокал не мылится, а хвост "
            "остаётся слышным. Это не «поставить и забыть»: у каждого движка свой "
            "характер feedback и фильтрации. Начните с простого tape и короткого "
            "времени, потом добавляйте модуляцию и post-FX."
        ),
        note="Tape, 1/8, Feedback 25–35%, spectral ducker On. Сначала dry/wet, потом post-FX.",
        link=MT + "manta", version="1.1.2",
        uses=[("Lead Vocal", "Delay / echo", True),
              ("Electric Guitar", "Delay / echo", False),
              ("Synth Lead / Pluck / Arp", "Delay / echo", False),
              ("FX / Transitions / Sound Design", "Delay / echo", False)],
        controls=[
            ("Engine", "Выбор движка задержки.", "Меняет характер повторов.", "Tape."),
            ("Time", "Время задержки или нотная длительность.", "Больше — дальше повтор.", "1/8."),
            ("Feedback", "Количество повторов.", "Больше — длиннее хвост.", "25–35%."),
            ("Spectral Ducker", "Убирает конфликт wet с dry по полосам.", "Dry остаётся разборчивым.", "On."),
            ("Post-FX", "EQ, tube, compressor, clipper, chorus для wet.", "Меняет цвет хвоста.", "Малые значения."),
            ("Mix", "Баланс dry/wet.", "Больше — больше эффекта.", "20–35%."),
        ],
        starter=[("Engine", "Tape"), ("Time", "1/8"), ("Feedback", "30%"),
                 ("Spectral Ducker", "On"), ("Post-FX", "EQ + tube"), ("Mix", "25%")],
        markers={"level": "complex", "status": "gem", "chars": ["color", "unusual"]},
    ),
    card(
        name="Scepter", developer="Mercurial Tones",
        category="Metering и utility", family="Reference, loudness и spectrum",
        kind="Референс-анализ: спектр, matched EQ, бас, осциллограф, LUFS",
        where="Mix bus, master, контроль и сравнение с референсом",
        description=(
            "Scepter — анализатор для сравнения микса с референсом. Внутри "
            "спектральный вид, matched EQ, мониторинг низа, осциллограф, "
            "стерео-измерения и LUFS. Плагин не обрабатывает звук, а показывает, "
            "где ваш трек отличается от выбранного ориентира, чтобы решения "
            "принимались по делу. Это не «матчер, который сделает всё сам»: "
            "сначала слушайте, потом двигайте EQ. Начните с level-matched "
            "сравнения и смотрите на общий баланс, а не на отдельные пики."
        ),
        note="Level-matched A/B, смотреть broad balance. Не подгонять каждый пик под референс.",
        link=MT + "scepter", version="1.2.1",
        uses=[("Mix Bus / Stereo Bus", "Контроль / анализ", True),
              ("Premaster / Mastering", "Контроль / анализ", True)],
        controls=[
            ("Reference", "Загружает трек для сравнения.", "Показывает разницу, а не копирует.", "2–3 знакомых трека."),
            ("Spectrum", "Спектральный вид.", "Видно общий баланс и проблемные области.", "1/3 октавы."),
            ("Matched EQ", "Сравнение с референсом по полосам.", "Подсказывает, где перекос.", "Только как ориентир."),
            ("Bass Monitor", "Отдельный вид низа.", "Помогает не перегрузить sub.", "По необходимости."),
            ("Loudness", "LUFS и true-peak.", "Контроль громкости.", "Integrated + Short-term."),
            ("Oscilloscope", "Форма волны.", "Видно клиппинг и асимметрию.", "По необходимости."),
        ],
        starter=[("Reference", "Знакомый трек"), ("Spectrum", "1/3 октавы"), ("Loudness", "Integrated"),
                 ("Matched EQ", "Только ориентир")],
        markers={"level": "medium", "status": "workhorse", "chars": ["pro", "swiss"]},
    ),
    card(
        name="Vanguard", developer="Mercurial Tones",
        category="Dynamics", family="VCA и bus-компрессоры",
        kind="Bus-компрессор с тремя характерами и tube/RSX-сатурацией",
        where="Drum bus, mix bus, instrument bus, premaster",
        description=(
            "Vanguard — bus-компрессор с тремя характерами и ламповой "
            "сатурацией до компрессора. RSX-ступень анализирует входящий сигнал "
            "и меняет характер гармоник: тяжёлый низ получает более полный "
            "отклик, яркий материал — более сдержанный. Дальше компрессор "
            "склеивает шину, а Mix и Output помогают сравнивать честно. Это "
            "инструмент для glue и цвета, а не для точечного контроля пиков. "
            "Начните с малого GR и одного характера."
        ),
        note="GR 1–3 dB, Mix 50–100%, Tube/RSX умеренно. Сравнить три характера на одном уровне.",
        link=MT + "vanguard", version="1.0.3",
        uses=[("Drum Bus", "Компрессия / уровень", True),
              ("Mix Bus / Stereo Bus", "Компрессия / уровень", True),
              ("Instrument Stem", "Компрессия / уровень", False)],
        controls=[
            ("Character", "Три характера компрессора.", "Меняют плотность и агрессию.", "Средний."),
            ("Threshold", "Порог компрессора.", "Ниже — больше GR.", "1–3 dB GR."),
            ("Ratio", "Степень сжатия.", "Больше — жёстче.", "2:1."),
            ("Tube / RSX", "Сатурация до компрессора.", "Больше — теплее и плотнее.", "20–40%."),
            ("Mix", "Параллельная смесь.", "Сохраняет атаку.", "50–100%."),
            ("Output", "Выходной уровень.", "Компенсация.", "Level-match."),
        ],
        starter=[("Character", "Средний"), ("Threshold", "2 dB GR"), ("Ratio", "2:1"),
                 ("Tube / RSX", "30%"), ("Mix", "100%")],
        markers={"level": "medium", "status": "workhorse", "chars": ["color"]},
    ),
    card(
        name="Yasha", developer="Mercurial Tones",
        category="Modulation и stereo", family="Chorus, flanger и phaser",
        kind="BBD-хорус с двумя стерео-характерами и Punch",
        where="Вокал, гитары, синты, pads, шины",
        description=(
            "Yasha — аналогово-моделированный BBD-хорус с двумя стерео-"
            "характерами, тремя режимами размерности и Punch, который сохраняет "
            "атаку. Он не размывает транзиенты и держит низ коррелированным, "
            "поэтому подходит не только для синтов, но и для гитар, вокала и "
            "шин. Это не стерео-расширитель «на всё»: на моно-материале "
            "проверяйте, не появилась ли фазовость. Начните с малой Depth и "
            "средней скорости."
        ),
        note="Depth 20–35%, Speed средняя, Punch On. Проверить моно и не widening низ.",
        link=MT + "yasha", version="1.1.0",
        uses=[("Electric Guitar", "Delay / echo", True),
              ("Synth Lead / Pluck / Arp", "Модуляция / ширина", False),
              ("Pads / Textures", "Модуляция / ширина", False),
              ("Vocal Bus", "Delay / echo", False)],
        controls=[
            ("Character", "Два стерео-характера.", "Меняют ширину и цвет.", "Первый."),
            ("Mode", "Три режима размерности.", "Больше — шире и сложнее.", "Средний."),
            ("Depth", "Глубина модуляции.", "Больше — заметнее движение.", "20–35%."),
            ("Speed", "Скорость LFO.", "Быстрее — живее, медленнее — шире.", "Средняя."),
            ("Punch", "Сохраняет атаку.", "Включайте на барабанах и гитарах.", "On."),
            ("Mix", "Баланс dry/wet.", "Меньше — прозрачнее.", "30–50%."),
        ],
        starter=[("Character", "Первый"), ("Mode", "Средний"), ("Depth", "25%"),
                 ("Speed", "Средняя"), ("Punch", "On"), ("Mix", "40%")],
        markers={"level": "simple", "status": "gem", "chars": ["color"]},
    ),
    card(
        name="Orion", developer="Cradle",
        category="Channel strips и macros", family="Drum, kick и snare macros",
        kind="Drum-bus процессор: сатурация, компрессия, harmonic EQ, parallel",
        where="Drum bus, отдельные барабаны, перкуссия, loops",
        description=(
            "Orion — drum-bus процессор, собранный вокруг типичной цепочки "
            "обработки барабанов: harmonic saturation, компрессия, harmonic EQ "
            "и параллельные слои. Вместо трёх-четырёх плагинов вы получаете одно "
            "окно, где можно добавить вес, щелчок и плотность, не теряя атаку. "
            "Он рассчитан в первую очередь на drum bus, но работает и на "
            "отдельных источниках. Начните с малых значений Drive и GR, "
            "сравните с bypass и проверьте, не стал ли микс громче."
        ),
        note="Drive 20–30%, Comp 1–2 dB GR, Harmonics по вкусу. Сравнивать на равной громкости.",
        link="https://cradle.app/products/orion", version="1.0.0",
        uses=[("Drum Bus", "Channel strip / macro", True),
              ("Бочка / Kick", "Channel strip / macro", False),
              ("Малый барабан / Snare / Clap", "Channel strip / macro", False)],
        controls=[
            ("Drive", "Сатурация и плотность.", "Больше — агрессивнее и громче.", "20–30%."),
            ("Compression", "Компрессия drum bus.", "Больше — ровнее и плотнее.", "1–2 dB GR."),
            ("Harmonics", "Гармоническая EQ-секция.", "Добавляет тело или верх.", "Малые значения."),
            ("Lift", "Параллельный слой атаки.", "Больше — больше щелчка.", "10–20%."),
            ("Grit", "Параллельная грязь.", "Больше — жёстче.", "0–15%."),
            ("Output", "Выходной уровень.", "Компенсация.", "Level-match."),
        ],
        starter=[("Drive", "25%"), ("Compression", "1.5 dB GR"), ("Harmonics", "0"),
                 ("Lift", "15%"), ("Grit", "5%")],
        markers={"level": "medium", "status": "workhorse", "chars": ["color"]},
    ),
    card(
        name="The God Particle", developer="Cradle",
        category="Channel strips и macros", family="Bus и mastering finishers",
        kind="Фиксированная мастер-цепочка Jaycen Joshua",
        where="Mix bus, master, drum bus, отдельные источники",
        description=(
            "The God Particle — фиксированная мастер-цепочка, собранная по "
            "рабочему процессу Jaycen Joshua: EQ, многополосная динамика, "
            "сатурация, ширина и limiter в одном окне. На мастере плагин даёт "
            "быстрый «полированный» результат, но почти не имеет ручек, поэтому "
            "это не универсальный мастер-инструмент, а характер. Начните с "
            "малого Amount, сравните с bypass на равной громкости и проверьте, "
            "не стали ли низ и верх чрезмерными."
        ),
        note="Amount 10–25%, Limiter по пикам. На мастере — только после баланса; сравнивать level-matched.",
        link="https://cradle.app/products/the-god-particle", version="1.0.0",
        uses=[("Mix Bus / Stereo Bus", "EQ / тон", True),
              ("Premaster / Mastering", "EQ / тон", True),
              ("Drum Bus", "Channel strip / macro", False)],
        controls=[
            ("Amount", "Глубина всей мастер-цепочки.", "Больше — сильнее характер и плотность.", "10–25%."),
            ("EQ / Tone", "Общий баланс тона.", "Меняет яркость и вес.", "По центру."),
            ("Dynamics", "Многополосная динамика.", "Больше — плотнее.", "Малые значения."),
            ("Limiter", "Финальный limiter.", "Больше — громче.", "Только на пиках."),
            ("Output", "Выходной уровень.", "Компенсация.", "Level-match."),
        ],
        starter=[("Amount", "20%"), ("EQ / Tone", "Center"), ("Dynamics", "Low"),
                 ("Limiter", "По пикам")],
        markers={"level": "simple", "status": "gem", "chars": ["color"]},
    ),
    card(
        name="SausageFattener", developer="Dada Life",
        category="Saturation и color", family="Overdrive, distortion и fuzz",
        kind="Сатуратор-компрессор с двумя ручками для жирного звука",
        where="Барабаны, бас, синты, вокал, мастер",
        description=(
            "SausageFattener — культовый двухручечный плагин: одна ручка "
            "добавляет жир и компрессию, вторая — окраску. На малых значениях "
            "он работает как музыкальный компрессор, на больших превращает "
            "источник в агрессивный сатурированный слой. Это не прозрачный "
            "инструмент и не мастер-обработка по умолчанию: на мастере он "
            "быстро перегружает микс. Начните с малого Fatness и Color, "
            "сравните с bypass и проверьте низ."
        ),
        note="Fatness 20–40%, Color 10–25%. На мастере — только чуть-чуть или на параллельной копии.",
        link="https://dadalife.com/plugins/", version="1.4.1",
        uses=[("Drum Bus", "Сатурация / цвет", True),
              ("Bass Guitar", "Сатурация / цвет", False),
              ("Synth Lead / Pluck / Arp", "Сатурация / цвет", False),
              ("Mix Bus / Stereo Bus", "Сатурация / цвет", False)],
        controls=[
            ("Fatness", "Компрессия и плотность.", "Больше — жирнее и агрессивнее.", "20–40%."),
            ("Color", "Количество сатурации.", "Больше — грязнее и ярче.", "10–25%."),
            ("Output", "Выходной уровень.", "Компенсация.", "Level-match."),
            ("Bypass", "Сравнение с сухим сигналом.", "Разница должна быть музыкальной, а не просто громче.", "Переключать на равной громкости."),
        ],
        starter=[("Fatness", "30%"), ("Color", "15%"), ("Output", "Level-match"), ("Bypass", "A/B")],
        markers={"level": "simple", "status": "legend", "chars": ["color", "unusual"]},
    ),
    card(
        name="Endless Smile", developer="Dada Life",
        category="Creative FX и sound design", family="Cinematic и lo-fi transformations",
        kind="Инструмент build-up: растягивает и поднимает напряжение",
        where="Переходы, build-up, FX, синты, вокал, барабаны",
        description=(
            "Endless Smile создан для одного дела: сделать build-up. Он "
            "растягивает звук, добавляет движение и поднимает напряжение перед "
            "дропом, при этом остаётся простым в управлении. Это не реверб и "
            "не дилей общего назначения, а эффект перехода, который лучше "
            "ставить на отдельную копию или посыл, чтобы не портить основной "
            "источник. Начните с малого Amount и автоматизируйте его по "
            "секциям."
        ),
        note="Отдельный send или копия. Amount автоматизировать к дропу; не оставлять включённым на всём треке.",
        link="https://dadalife.com/plugins/", version="1.3.1",
        uses=[("FX / Transitions / Sound Design", "Creative FX", True),
              ("Synth Lead / Pluck / Arp", "Delay / echo", False),
              ("Lead Vocal", "Тюнинг / pitch", False)],
        controls=[
            ("Amount", "Сила растяжения и напряжения.", "Больше — сильнее эффект.", "20–50%."),
            ("Tone", "Баланс тёмного и яркого.", "Меняет цвет перехода.", "По центру."),
            ("Mix", "Баланс dry/wet.", "Меньше — прозрачнее.", "50–100%."),
            ("Output", "Выходной уровень.", "Компенсация.", "Level-match."),
        ],
        starter=[("Amount", "30%"), ("Tone", "Center"), ("Mix", "100%")],
        markers={"level": "simple", "status": "gem", "chars": ["unusual"]},
    ),
    card(
        name="Eternal Return", developer="Dada Life",
        category="Creative FX и sound design", family="Cinematic и lo-fi transformations",
        kind="Райзер для build-up",
        where="Переходы, build-up, FX, синты, барабаны",
        description=(
            "Eternal Return — райзер, который поднимает высоту и напряжение "
            "перед дропом. Он работает как отдельный эффект перехода: "
            "поставьте на копию или посыл, автоматизируйте Amount и уберите "
            "после перехода. Это не инструмент для постоянной обработки "
            "источника. Начните с малого Amount, проверьте, не конфликтует ли "
            "райзер с вокалом и не перегружает ли он верх."
        ),
        note="Только на переходе; автоматизировать Amount. После дропа выключить или убрать send.",
        link="https://dadalife.com/plugins/", version="1.0.0",
        uses=[("FX / Transitions / Sound Design", "Creative FX", True),
              ("Synth Lead / Pluck / Arp", "Delay / echo", False),
              ("Drum Loop", "Creative FX", False)],
        controls=[
            ("Amount", "Высота и сила райзера.", "Больше — выше и агрессивнее.", "20–50%."),
            ("Speed", "Скорость подъёма.", "Быстрее — резче переход.", "По длине build-up."),
            ("Tone", "Цвет райзера.", "Темнее или ярче.", "По центру."),
            ("Mix", "Баланс dry/wet.", "Меньше — прозрачнее.", "50–100%."),
        ],
        starter=[("Amount", "30%"), ("Speed", "По build-up"), ("Tone", "Center"), ("Mix", "100%")],
        markers={"level": "simple", "status": "gem", "chars": ["unusual"]},
    ),
    card(
        name="Space In-Your-Face", developer="Dada Life",
        category="Reverb", family="Algorithmic reverbs",
        kind="Реверб с акцентом на ширину и присутствие",
        where="Вокал, синты, гитары, FX, переходы",
        description=(
            "Space In-Your-Face — реверб, у которого главная задача не "
            "«добавить комнату», а сделать источник шире и заметнее. Он "
            "подходит для вокала, синтов и переходов, где нужен большой "
            "пространственный слой. Это не нейтральный room для акустической "
            "музыки: на плотном миксе легко перелить пространство. Начните с "
            "малого Mix, проверьте моно и уберите низ из посыла."
        ),
        note="Mix 10–25%, HP 250–400 Hz. Проверить моно; не ставить на весь микс без нужды.",
        link="https://dadalife.com/plugins/", version="1.0.1",
        uses=[("Lead Vocal", "Reverb / пространство", True),
              ("Synth Lead / Pluck / Arp", "Reverb / пространство", False),
              ("FX / Transitions / Sound Design", "Reverb / пространство", False)],
        controls=[
            ("Size", "Размер пространства.", "Больше — длиннее и шире.", "Средний."),
            ("Decay", "Длина хвоста.", "Больше — больше пространства.", "1.5–2.5 s."),
            ("Width", "Стерео-ширина реверба.", "Шире, но проверить моно.", "50–70%."),
            ("Mix", "Баланс dry/wet.", "Меньше — прозрачнее.", "10–25%."),
            ("Low Cut", "Фильтр низа в ревербе.", "Убирает гул.", "250–400 Hz."),
        ],
        starter=[("Size", "Medium"), ("Decay", "2.0 s"), ("Width", "60%"),
                 ("Mix", "20%"), ("Low Cut", "300 Hz")],
        markers={"level": "simple", "status": "gem", "chars": ["color"]},
    ),
    card(
        name="Wide Awake", developer="Dada Life",
        category="Modulation и stereo", family="Doubling и widening",
        kind="Стерео-экспандер из моно в широкую картинку",
        where="Синты, гитары, вокал, pads, FX, шины",
        description=(
            "Wide Awake превращает моно-источник в широкую стерео-картинку. "
            "Он полезен для синтов, гитар и подложек, которым не хватает "
            "объёма, но опасен на низах и на всём миксе: широкий низ теряет "
            "моно-совместимость. Начните с малого Amount, проверьте моно и "
            "не ставьте плагин на бас или бочку. Это не реверб и не хорус, а "
            "именно расширение."
        ),
        note="Amount 10–30%, low cut. Проверить моно; не использовать на басу и бочке.",
        link="https://dadalife.com/plugins/", version="1.0.0",
        uses=[("Synth Lead / Pluck / Arp", "Модуляция / ширина", True),
              ("Pads / Textures", "Модуляция / ширина", False),
              ("Electric Guitar", "Модуляция / ширина", False),
              ("Vocal Bus", "Delay / echo", False)],
        controls=[
            ("Amount", "Сила расширения.", "Больше — шире, но больше фазовых рисков.", "10–30%."),
            ("Tone", "Цвет расширения.", "Темнее или ярче.", "По центру."),
            ("Low Cut", "Убирает низ из расширения.", "Сохраняет моно-низ.", "120–200 Hz."),
            ("Mix", "Баланс dry/wet.", "Меньше — прозрачнее.", "30–60%."),
        ],
        starter=[("Amount", "20%"), ("Tone", "Center"), ("Low Cut", "150 Hz"), ("Mix", "50%")],
        markers={"level": "simple", "status": "workhorse", "chars": ["swiss"]},
    ),
    card(
        name="Trash", developer="iZotope",
        category="Saturation и color", family="Overdrive, distortion и fuzz",
        kind="Многополосный дисторшн с сотнями типов и IR",
        where="Барабаны, бас, синты, вокал, FX, sound design",
        description=(
            "Trash — многополосный дисторшн, который умеет от лёгкого "
            "подогрева до полного разрушения звука. Внутри сотни типов "
            "искажения, convolution-модуль, многополосное управление и "
            "фильтры, поэтому один плагин может дать и агрессивный бас, и "
            "лофай-текстуру, и параллельный слой. Это не «сатуратор для "
            "мастера»: на сложном материале легко перегрузить середину. "
            "Начните с одного полосового слоя и малого Drive."
        ),
        note="Drive 20–40%, Mix 30–50%. Сначала один band, потом multiband; проверять низ и моно.",
        link="https://www.izotope.com/en/products/trash.html", version="2.0.0",
        uses=[("Drum Loop", "Сатурация / цвет", True),
              ("Bass Guitar", "Сатурация / цвет", False),
              ("Synth Lead / Pluck / Arp", "Сатурация / цвет", False),
              ("FX / Transitions / Sound Design", "Creative FX", False)],
        controls=[
            ("Drive", "Сила искажения.", "Больше — агрессивнее.", "20–40%."),
            ("Type", "Тип дисторшна.", "Меняет характер гармоник.", "Smooth или Tape."),
            ("Multiband", "Раздельная обработка полос.", "Точнее, но сложнее.", "Начать с одного band."),
            ("Convolve", "IR-модуль.", "Добавляет окраску кабинета/железа.", "0–20%."),
            ("Mix", "Баланс dry/wet.", "Сохраняет атаку.", "30–50%."),
            ("Output", "Выходной уровень.", "Компенсация.", "Level-match."),
        ],
        starter=[("Drive", "30%"), ("Type", "Smooth"), ("Multiband", "Off"),
                 ("Convolve", "0%"), ("Mix", "40%")],
        markers={"level": "medium", "status": "legend", "chars": ["color", "unusual"]},
    ),
    card(
        name="Vinyl", developer="iZotope",
        category="Saturation и color", family="Cassette и lo-fi",
        kind="Ло-фай/винил: шум, щелчки, warp и tone",
        where="Сэмплы, барабаны, вокал, FX, lo-fi обработка",
        description=(
            "Vinyl — бесплатный ло-фай-эффект, который добавляет шум, "
            "щелчки, пыль, warp и ограничение полосы, как у старой пластинки. "
            "Он не восстанавливает повреждённую запись, а создаёт характер. "
            "На сэмплах и барабанах плагин даёт «пыльный» слой, на вокале — "
            "эффект старого радио. Начните с малого Amount и проверьте, не "
            "слишком ли сильно он съедает верх и динамику."
        ),
        note="Amount 15–30%, Wear/Dust умеренно. Не использовать как denoise — это эффект, не реставрация.",
        link="https://www.izotope.com/en/products/vinyl.html", version="1.12.0",
        uses=[("Samples / Loops", "Сатурация / цвет", True),
              ("Drum Loop", "Сатурация / цвет", False),
              ("Lead Vocal", "Сатурация / цвет", False),
              ("FX / Transitions / Sound Design", "Creative FX", False)],
        controls=[
            ("Amount", "Общая сила эффекта.", "Больше — грязнее и старее.", "15–30%."),
            ("Wear", "Износ пластинки.", "Больше — больше искажений.", "20–40%."),
            ("Dust", "Пыль и щелчки.", "Больше — больше шума.", "10–25%."),
            ("Warp", "Колебание скорости.", "Больше — более «плавающий» тон.", "5–15%."),
            ("Tone", "Полоса частот.", "Темнее или ярче.", "По центру."),
        ],
        starter=[("Amount", "20%"), ("Wear", "25%"), ("Dust", "15%"),
                 ("Warp", "8%"), ("Tone", "Center")],
        markers={"level": "simple", "status": "legend", "chars": ["color", "unusual"]},
    ),
    card(
        name="VocalSynth 2", developer="iZotope",
        category="Creative FX и sound design", family="Vocal pitch, formant и resynthesis",
        kind="Вокальный процессор: вокодер, поливокс, токбокс и эффекты",
        where="Вокал, речь, сэмплы, FX, sound design",
        description=(
            "VocalSynth 2 — вокальный процессор с несколькими движками: "
            "Vocoder, Compuvox, Polyvox, Talkbox и Biovox, плюс набор "
            "эффектов. Он умеет делать роботизированные голоса, хоровые "
            "слои, токбокс и странные текстуры. Это не питч-коррекция и не "
            "замена обычному вокальному стеку: сначала чистый вокал, потом "
            "эффект. Начните с одного движка и малого Mix, иначе голос "
            "быстро теряет разборчивость."
        ),
        note="Один движок, Mix 30–50%. Сначала чистый вокал, потом эффект; следить за разборчивостью.",
        link="https://www.izotope.com/en/products/vocalsynth.html", version="2.0.0",
        uses=[("Lead Vocal", "Тюнинг / pitch", True),
              ("Backing Vocals", "Тюнинг / pitch", False),
              ("Speech / Podcast / Dialog", "Тюнинг / pitch", False),
              ("FX / Transitions / Sound Design", "Creative FX", False)],
        controls=[
            ("Engine", "Vocoder / Compuvox / Polyvox / Talkbox / Biovox.", "Меняет тип голоса.", "Vocoder."),
            ("Carrier", "Источник тона для вокодера.", "Меняет тембр.", "Internal."),
            ("Mix", "Баланс dry/wet.", "Меньше — разборчивее.", "30–50%."),
            ("Formant", "Сдвиг формант.", "Меняет размер голоса.", "0."),
            ("Effects", "Стомпбокс-эффекты.", "Добавляют характер.", "По вкусу."),
            ("Output", "Выходной уровень.", "Компенсация.", "Level-match."),
        ],
        starter=[("Engine", "Vocoder"), ("Carrier", "Internal"), ("Mix", "40%"),
                 ("Formant", "0"), ("Effects", "Light")],
        markers={"level": "medium", "status": "legend", "chars": ["unusual"]},
    ),
    card(
        name="Fury", developer="Heavyocity",
        category="Saturation и color", family="Overdrive, distortion и fuzz",
        kind="Полумодульный дизайнер дисторшна",
        where="Барабаны, бас, синты, гитары, FX, sound design",
        description=(
            "Fury — полумодульный дизайнер дисторшна: секции Drive, "
            "Distortion и Tone, несколько модулей и более сотни комбинаций. "
            "Он умеет от мягкого подогрева до жёсткого клиппинга и ло-фай "
            "разрушения. Это не универсальный сатуратор для мастера, а "
            "творческий инструмент для барабанов, баса и синтов. Начните с "
            "одного модуля, малого Drive и проверьте, не потерялся ли низ."
        ),
        note="Один модуль, Drive 20–40%, Mix 50%. Проверить низ и моно; на мастере — только параллельно.",
        link="https://heavyocity.com/product/fury/", version="1.0.0",
        uses=[("Drum Loop", "Сатурация / цвет", True),
              ("Bass Guitar", "Сатурация / цвет", False),
              ("Synth Lead / Pluck / Arp", "Сатурация / цвет", False),
              ("FX / Transitions / Sound Design", "Creative FX", False)],
        controls=[
            ("Drive", "Входной драйв.", "Больше — сильнее искажение.", "20–40%."),
            ("Distortion", "Тип и глубина искажения.", "Меняет характер.", "Один модуль."),
            ("Tone", "Баланс тёмного и яркого.", "Меняет цвет.", "По центру."),
            ("Modulation", "Движение параметров.", "Добавляет жизнь.", "Малые значения."),
            ("Mix", "Баланс dry/wet.", "Сохраняет атаку.", "50%."),
            ("Output", "Выходной уровень.", "Компенсация.", "Level-match."),
        ],
        starter=[("Drive", "30%"), ("Distortion", "Smooth"), ("Tone", "Center"),
                 ("Modulation", "Off"), ("Mix", "50%")],
        markers={"level": "medium", "status": "gem", "chars": ["color", "unusual"]},
    ),
    card(
        name="Vast", developer="Heavyocity",
        category="Reverb", family="Creative и granular spaces",
        kind="Креативный convolution reverb с ритмическими эхо",
        where="Синты, вокал, барабаны, FX, sound design",
        description=(
            "Vast — креативный convolution reverb: можно подгружать свои "
            "импульсы, строить необычные пространства, добавлять ритмические "
            "эхо и модуляцию. Это не нейтральная комната для акустики, а "
            "инструмент для текстур и переходов. На вокале и синтах он "
            "создаёт большой слой, на барабанах — странные хвосты. Начните с "
            "малого Mix и проверьте, не размывается ли dry."
        ),
        note="Mix 10–25%, HP 250 Hz. Сначала dry, потом пространство; проверять моно.",
        link="https://heavyocity.com/product/vast/", version="1.0.0",
        uses=[("Synth Lead / Pluck / Arp", "Reverb / пространство", True),
              ("Lead Vocal", "Reverb / пространство", False),
              ("Drum Loop", "Creative FX", False),
              ("FX / Transitions / Sound Design", "Reverb / пространство", False)],
        controls=[
            ("Impulse", "Выбор или загрузка импульса.", "Меняет пространство.", "Small room или custom."),
            ("Size", "Размер пространства.", "Больше — длиннее.", "Средний."),
            ("Echo", "Ритмические эхо.", "Добавляет движение.", "Малые значения."),
            ("Modulation", "Модуляция хвоста.", "Делает пространство живым.", "10–20%."),
            ("Mix", "Баланс dry/wet.", "Меньше — прозрачнее.", "10–25%."),
            ("Low Cut", "Фильтр низа.", "Убирает гул.", "250–400 Hz."),
        ],
        starter=[("Impulse", "Small room"), ("Size", "Medium"), ("Echo", "Low"),
                 ("Modulation", "15%"), ("Mix", "20%"), ("Low Cut", "300 Hz")],
        markers={"level": "medium", "status": "gem", "chars": ["unusual"]},
    ),
    card(
        name="KClip 3", developer="Kazrog",
        category="Dynamics", family="Clippers",
        kind="Клиппер с восемью режимами, multiband и mid/side",
        where="Барабаны, бас, синты, шины, мастер и стемы",
        description=(
            "KClip 3 — клиппер, который убирает короткие пики мягче, чем "
            "limiter, и добавляет плотность без явного сжатия. Внутри восемь "
            "режимов, до четырёх полос, mid/side и oversampling до 32x. На "
            "барабанах он делает удар плотнее, на басу — ровнее, на мастере "
            "снимает пики перед limiter. Это не замена limiter и не "
            "исправление плохого баланса: сначала микс, потом клиппинг. "
            "Начните с малого Drive и смотрите на форму волны."
        ),
        note="Drive 1–3 dB, Soft Clip, 4x OS. На мастере — только после баланса; следить за искажениями на вокале.",
        link="https://kazrog.com/products/kclip-3", version="3.0.0",
        uses=[("Бочка / Kick", "Limiter / clipper", True),
              ("Bass Guitar", "Limiter / clipper", False),
              ("Drum Bus", "Limiter / clipper", False),
              ("Premaster / Mastering", "Limiter / clipper", False)],
        controls=[
            ("Drive", "Уровень в клиппер.", "Больше — плотнее и громче.", "1–3 dB."),
            ("Mode", "Алгоритм клиппинга.", "Меняет мягкость и характер.", "Soft Clip."),
            ("Multiband", "До четырёх полос.", "Точнее контролирует пики.", "Off или 2 band."),
            ("Mid/Side", "Раздельная обработка.", "Сохраняет ширину.", "Off."),
            ("Oversampling", "Кратность передискретизации.", "Выше — меньше алиасинга.", "4x."),
            ("Output", "Выходной уровень.", "Компенсация.", "Level-match."),
        ],
        starter=[("Drive", "2 dB"), ("Mode", "Soft Clip"), ("Multiband", "Off"),
                 ("Mid/Side", "Off"), ("Oversampling", "4x")],
        markers={"level": "medium", "status": "workhorse", "chars": ["pro"]},
    ),
    card(
        name="Graillon 3", developer="Auburn Sounds",
        category="Creative FX и sound design", family="Vocal pitch, formant и resynthesis",
        kind="Питч-коррекция и форманты с тремя движками",
        where="Вокал, речь, сэмплы, бэки, FX",
        description=(
            "Graillon 3 — вокальный питч-процессор: коррекция высоты, "
            "форманты, три движка и режим хард-тюна. Он умеет и мягко "
            "поправлять вокал, и делать явный эффект робота или "
            "«перетюненного» голоса. Это не замена ручной правке и не "
            "автотюн «из коробки»: сначала выберите, нужна ли прозрачная "
            "коррекция или характер. Начните с малой скорости и проверьте "
            "форманты, чтобы голос не стал неестественным."
        ),
        note="Correction 30–60%, Formant 0, Speed умеренная. Для эффекта — Hard Tune, для правки — мягкий режим.",
        link="https://www.auburnsounds.com/products/Graillon.html", version="3.0.0",
        uses=[("Lead Vocal", "Тюнинг / pitch", True),
              ("Backing Vocals", "Тюнинг / pitch", False),
              ("Speech / Podcast / Dialog", "Тюнинг / pitch", False),
              ("FX / Transitions / Sound Design", "Creative FX", False)],
        controls=[
            ("Correction", "Сила питч-коррекции.", "Больше — ровнее и жёстче.", "30–60%."),
            ("Speed", "Скорость реакции.", "Быстрее — жёстче тюн.", "Средняя."),
            ("Formant", "Сдвиг формант.", "Меняет размер голоса.", "0."),
            ("Engine", "Три движка обработки.", "Меняют характер и задержку.", "Natural."),
            ("Hard Tune", "Жёсткая коррекция в ноту.", "Даёт эффект автотюна.", "Off для правки."),
            ("Mix", "Баланс dry/wet.", "Меньше — прозрачнее.", "100%."),
        ],
        starter=[("Correction", "50%"), ("Speed", "Средняя"), ("Formant", "0"),
                 ("Engine", "Natural"), ("Hard Tune", "Off"), ("Mix", "100%")],
        markers={"level": "medium", "status": "workhorse", "chars": ["swiss"]},
    ),
    card(
        name="Glitch 2", developer="Illformed",
        category="Creative FX и sound design", family="Spectral, granular и glitch",
        kind="Секвенсор глитча: повторы, стопы, эффекты по шагам",
        where="Барабаны, синты, вокал, FX, переходы, IDM",
        description=(
            "Glitch 2 — секвенсор глитча: на сетке шагов включаются повторы, "
            "стопы, реверсы, модуляция и другие эффекты. Это инструмент для "
            "ритмических сюрпризов и переходов, а не для постоянной "
            "обработки. На барабанах он делает статтеры, на вокале — "
            "рубленые фразы, на синтах — движение. Начните с одного-двух "
            "шагов и синхронизации с темпом, иначе эффект съест грув."
        ),
        note="Sync On, 1–2 шага, Mix 50–100%. Не включать на всём треке; автоматизировать по секциям.",
        link="https://illformed.com/glitch/", version="2.0.0",
        uses=[("Drum Loop", "Creative FX", True),
              ("Lead Vocal", "Тюнинг / pitch", False),
              ("Synth Lead / Pluck / Arp", "Delay / echo", False),
              ("FX / Transitions / Sound Design", "Creative FX", False)],
        controls=[
            ("Pattern", "Набор активных шагов.", "Определяет ритм глитча.", "1–2 шага."),
            ("Effect", "Тип эффекта на шаге.", "Меняет характер.", "Stutter или Gate."),
            ("Sync", "Синхронизация с темпом.", "Держит ритм.", "On."),
            ("Mix", "Баланс dry/wet.", "Меньше — прозрачнее.", "50–100%."),
            ("Output", "Выходной уровень.", "Компенсация.", "Level-match."),
        ],
        starter=[("Pattern", "1–2 шага"), ("Effect", "Stutter"), ("Sync", "On"), ("Mix", "80%")],
        markers={"level": "medium", "status": "gem", "chars": ["unusual"]},
    ),
    card(
        name="Dehumaniser Simple Monsters", developer="Krotos",
        category="Creative FX и sound design", family="Vocal pitch, formant и resynthesis",
        kind="Монстр-вокал из пяти ручек и готовых пресетов",
        where="Вокал, речь, FX, игры, sound design",
        description=(
            "Dehumaniser Simple Monsters превращает голос в монстра. Внутри "
            "всего пять параметров, 35 пресетов и 48 встроенных звуков, "
            "поэтому результат слышен сразу. Это не инструмент для "
            "естественной обработки вокала, а творческий эффект для игр, "
            "кино и странных переходов. Начните с пресета, потом двигайте "
            "Pitch, Formant и Mix; следите, чтобы речь оставалась "
            "разборчивой, если это нужно."
        ),
        note="Начать с пресета, Pitch/Formant умеренно. Для разборчивости — меньше Mix и меньше модуляции.",
        link="https://krotos.studio/dehumaniser-simple-monsters", version="1.0.0",
        uses=[("Speech / Podcast / Dialog", "Тюнинг / pitch", True),
              ("Lead Vocal", "Тюнинг / pitch", False),
              ("FX / Transitions / Sound Design", "Creative FX", False)],
        controls=[
            ("Preset", "Готовый характер монстра.", "Меняет всё сразу.", "Выбрать близкий."),
            ("Pitch", "Высота голоса.", "Ниже — страшнее.", "−5…−12 st."),
            ("Formant", "Размер голоса.", "Меняет тело.", "По пресету."),
            ("Modulation", "Движение и дрожание.", "Добавляет живого монстра.", "10–30%."),
            ("Mix", "Баланс dry/wet.", "Меньше — разборчивее.", "50–100%."),
        ],
        starter=[("Preset", "Growl"), ("Pitch", "−7 st."), ("Formant", "Low"),
                 ("Modulation", "20%"), ("Mix", "80%")],
        markers={"level": "simple", "status": "gem", "chars": ["unusual"]},
    ),
    card(
        name="Ablaze Screamer", developer="Ablaze",
        category="Channel strips и macros", family="Vocal chains",
        kind="Вокальный стрип без задержки: Control, Thicken, Flavor",
        where="Лид-вокал, бэки, речь, подкасты",
        description=(
            "Ablaze Screamer — вокальный стрип с тремя секциями: Control "
            "(чистка и динамика), Thicken (плотность и сатурация) и Flavor "
            "(характер и воздух). Он сделан так, чтобы вокал сразу звучал "
            "собранно, без длинной цепи плагинов. Это не мастер-инструмент "
            "и не замена ручной автоматизации: на сложном вокале сначала "
            "исправьте проблемы, потом добавляйте характер. Начните с "
            "Control и малого Thicken."
        ),
        note="Control по GR 2–3 dB, Thicken 20–30%, Flavor по вкусу. Сравнить с bypass на равной громкости.",
        link="https://ablazeaudio.com/products/screamer", version="1.0.0",
        uses=[("Lead Vocal", "Channel strip / macro", True),
              ("Backing Vocals", "Channel strip / macro", False),
              ("Speech / Podcast / Dialog", "Channel strip / macro", False)],
        controls=[
            ("Control", "Чистка и динамика.", "Больше — ровнее и плотнее.", "2–3 dB GR."),
            ("Thicken", "Плотность и сатурация.", "Больше — жирнее.", "20–30%."),
            ("Flavor", "Характер и воздух.", "Больше — ярче и агрессивнее.", "10–20%."),
            ("Mix", "Баланс dry/wet.", "Меньше — прозрачнее.", "100%."),
            ("Output", "Выходной уровень.", "Компенсация.", "Level-match."),
        ],
        starter=[("Control", "2.5 dB GR"), ("Thicken", "25%"), ("Flavor", "15%"),
                 ("Mix", "100%")],
        markers={"level": "simple", "status": "workhorse", "chars": ["swiss"]},
    ),
    card(
        name="Scream", developer="Cure Audio",
        category="Saturation и color", family="Overdrive, distortion и fuzz",
        kind="Реконструкция фильтра Massive: drive и характер",
        where="Бас, синты, барабаны, вокал, FX",
        description=(
            "Scream — бесплатная реконструкция фильтра из Massive: один "
            "фильтр с драйвом и характером, который может быть и мягким "
            "подогревом, и агрессивным разрушением. Он не является полным "
            "синтезатором и не заменяет эквалайзер: это окрас и движение. "
            "На басу и синтах он добавляет злость, на барабанах — грязь, на "
            "вокале — эффект. Начните с малого Drive и проверьте, не "
            "пропал ли низ."
        ),
        note="Drive 20–40%, Cutoff по вкусу, Mix 50–100%. Проверить низ и моно.",
        link="https://cure.audio/pages/scream", version="1.0.0",
        uses=[("Bass Guitar", "Сатурация / цвет", True),
              ("Synth Lead / Pluck / Arp", "Сатурация / цвет", False),
              ("Drum Loop", "Сатурация / цвет", False),
              ("FX / Transitions / Sound Design", "Creative FX", False)],
        controls=[
            ("Cutoff", "Частота фильтра.", "Меняет яркость и резонанс.", "По источнику."),
            ("Resonance", "Резонанс фильтра.", "Больше — острее и агрессивнее.", "10–25%."),
            ("Drive", "Драйв фильтра.", "Больше — громче и грязнее.", "20–40%."),
            ("Mode", "Тип фильтра.", "Меняет характер.", "Low-pass."),
            ("Mix", "Баланс dry/wet.", "Меньше — прозрачнее.", "50–100%."),
        ],
        starter=[("Cutoff", "По источнику"), ("Resonance", "15%"), ("Drive", "30%"),
                 ("Mode", "Low-pass"), ("Mix", "100%")],
        markers={"level": "simple", "status": "gem", "chars": ["color"]},
    ),
    card(
        name="BESURE-N87", developer="Analog Obsession",
        category="Saturation и color", family="Console, preamp и analog path",
        kind="Эмуляция микрофонного характера U87",
        where="Вокал, речь, гитары, барабаны, шины",
        description=(
            "BESURE-N87 — эмуляция характера микрофона U87: мягкий верх, "
            "плотная середина и естественный низ. Это не корректор и не "
            "де-эссер, а окраска, которая делает источник ближе к "
            "«дорогой» записи. На вокале и речи она добавляет гладкость, "
            "на гитарах — тело. Начните с малого Amount и сравните с "
            "bypass: если источник стал мутным, обработка слишком сильная."
        ),
        note="Amount 20–40%, Output level-match. Не лечит проблемы записи — это характер.",
        link="https://analogobsession.com/product/besure-n87/", version="1.0.0",
        uses=[("Lead Vocal", "EQ / тон", True),
              ("Speech / Podcast / Dialog", "EQ / тон", False),
              ("Acoustic Guitar", "EQ / тон", False)],
        controls=[
            ("Amount", "Глубина характера.", "Больше — сильнее окраска.", "20–40%."),
            ("Proximity", "Эффект близости.", "Больше — теплее и плотнее низ.", "Малые значения."),
            ("HF", "Баланс верха.", "Мягче или ярче.", "По центру."),
            ("Output", "Выходной уровень.", "Компенсация.", "Level-match."),
        ],
        starter=[("Amount", "30%"), ("Proximity", "Low"), ("HF", "Center")],
        markers={"level": "simple", "status": "gem", "chars": ["color"]},
    ),
    card(
        name="FILTEQ", developer="Analog Obsession",
        category="EQ и tone shaping", family="Чистый parametric и dynamic EQ",
        kind="Параметрический EQ с музыкальными полками",
        where="Вокал, барабаны, гитары, шины, мастер",
        description=(
            "FILTEQ — параметрический EQ с музыкальными полками и мягкой "
            "сатурацией. Он не пытается быть хирургическим инструментом: "
            "полосы широкие, движения плавные, поэтому плагин хорошо "
            "подходит для общего тона и «клея». На вокале он убирает "
            "жёсткость, на барабанах добавляет тело, на шине — вес. "
            "Начните с одного-двух широких движений и сравните с bypass."
        ),
        note="Широкие полосы, ±1–3 dB. Сначала subtractive, потом boost; проверять уровень.",
        link="https://analogobsession.com/product/filteq/", version="1.0.0",
        uses=[("Lead Vocal", "EQ / тон", True),
              ("Drum Bus", "EQ / тон", False),
              ("Mix Bus / Stereo Bus", "EQ / тон", False)],
        controls=[
            ("Low Shelf", "Низкая полка.", "Больше — вес, меньше — чище.", "±1–2 dB."),
            ("Mid", "Средняя полоса.", "Двигает тело и присутствие.", "±1–3 dB."),
            ("High Shelf", "Высокая полка.", "Больше — воздух.", "±1–2 dB."),
            ("Saturation", "Мягкая окраска.", "Больше — теплее.", "10–20%."),
            ("Output", "Выходной уровень.", "Компенсация.", "Level-match."),
        ],
        starter=[("Low Shelf", "0 dB"), ("Mid", "0 dB"), ("High Shelf", "0 dB"),
                 ("Saturation", "10%")],
        markers={"level": "simple", "status": "workhorse", "chars": ["color"]},
    ),
    card(
        name="LCF", developer="Analog Obsession",
        category="EQ и tone shaping", family="Фильтры и resonators",
        kind="Винтажный фильтр низких и высоких частот",
        where="Вокал, барабаны, гитары, шины, мастер",
        description=(
            "LCF — винтажный фильтр низких и высоких частот с мягким "
            "характером и нечётными гармониками. Он убирает гул и лишний "
            "верх, но делает это музыкально, а не хирургически. На вокале "
            "помогает убрать близость и бубнёж, на барабанах — лишний низ, "
            "на шине — мутность. Это не полноценный EQ: сначала фильтры, "
            "потом точечные полосы."
        ),
        note="HP 60–100 Hz, LP 8–12 kHz. Слушать, не пропал ли низ и воздух.",
        link="https://analogobsession.com/product/lcf/", version="1.0.0",
        uses=[("Lead Vocal", "EQ / тон", True),
              ("Drum Bus", "EQ / тон", False),
              ("Mix Bus / Stereo Bus", "EQ / тон", False)],
        controls=[
            ("HPF", "Фильтр низких частот.", "Убирает гул и бубнёж.", "60–100 Hz."),
            ("LPF", "Фильтр высоких частот.", "Убирает резкость и шипение.", "8–12 kHz."),
            ("Drive", "Сатурация фильтра.", "Больше — теплее и плотнее.", "10–20%."),
            ("Output", "Выходной уровень.", "Компенсация.", "Level-match."),
        ],
        starter=[("HPF", "80 Hz"), ("LPF", "10 kHz"), ("Drive", "10%")],
        markers={"level": "simple", "status": "gem", "chars": ["color"]},
    ),
    card(
        name="N492ME", developer="Analog Obsession",
        category="EQ и tone shaping", family="Neve и British EQ",
        kind="Neumann-подобный четырёхполосный EQ с mid/side",
        where="Вокал, барабаны, шины, мастер",
        description=(
            "N492ME — четырёхполосный EQ в духе Neumann с mid/side и "
            "мягкой ламповой окраской. Полосы музыкальные, поэтому плагин "
            "хорошо работает на шинах и мастере, где нужен общий тон, а не "
            "хирургия. На вокале он добавляет гладкость, на барабанах — "
            "тело, на миксе — цельность. Начните с малых движений и "
            "проверьте моно после mid/side."
        ),
        note="±1–3 dB, M/S только при необходимости. Проверить моно и уровень.",
        link="https://analogobsession.com/product/n492me/", version="1.0.0",
        uses=[("Mix Bus / Stereo Bus", "EQ / тон", True),
              ("Lead Vocal", "EQ / тон", False),
              ("Drum Bus", "EQ / тон", False)],
        controls=[
            ("Low", "Низкая полоса.", "Больше — вес.", "±1–2 dB."),
            ("Low-Mid", "Нижняя середина.", "Больше — тело, меньше — чище.", "±1–3 dB."),
            ("High-Mid", "Верхняя середина.", "Больше — присутствие.", "±1–2 dB."),
            ("High", "Высокая полоса.", "Больше — воздух.", "±1–2 dB."),
            ("Mid/Side", "Раздельная обработка.", "Точнее, но проверять моно.", "Off."),
            ("Output", "Выходной уровень.", "Компенсация.", "Level-match."),
        ],
        starter=[("Low", "0 dB"), ("Low-Mid", "0 dB"), ("High-Mid", "0 dB"),
                 ("High", "0 dB"), ("Mid/Side", "Off")],
        markers={"level": "medium", "status": "gem", "chars": ["color"]},
    ),
    card(
        name="NCAR", developer="Analog Obsession",
        category="Channel strips и macros", family="Console channel strips",
        kind="Восьмиканальный summing с трёхполосным EQ на канал",
        where="Стем-суммирование, барабаны, шины, аналоговый окрас",
        description=(
            "NCAR — восьмиканальный summing-процессор: у каждого канала "
            "есть трёхполосный EQ и панорама, а на выходе — ламповая "
            "окраска. Он нужен, когда хочется собрать стемы в аналоговом "
            "духе и получить «клей» без длинной цепи. Это не обычный "
            "channel strip на один источник и не мастер-обработка. Начните "
            "с умеренного Drive и проверьте баланс каналов."
        ),
        note="Drive 20–30%, EQ по need. Сначала выровнять уровни каналов, потом окрас.",
        link="https://analogobsession.com/product/ncar/", version="1.0.0",
        uses=[("Instrument Stem", "Channel strip / macro", True),
              ("Drum Bus", "Channel strip / macro", False),
              ("Mix Bus / Stereo Bus", "Channel strip / macro", False)],
        controls=[
            ("Channel EQ", "Трёхполосный EQ на канал.", "Меняет тон каждого стема.", "Малые движения."),
            ("Pan", "Панорама канала.", "Разводит стемы.", "По схеме."),
            ("Drive", "Ламповая окраска выхода.", "Больше — теплее и плотнее.", "20–30%."),
            ("Output", "Выходной уровень.", "Компенсация.", "Level-match."),
        ],
        starter=[("Drive", "25%"), ("Channel EQ", "0 dB"), ("Pan", "Center")],
        markers={"level": "medium", "status": "gem", "chars": ["color"]},
    ),
    card(
        name="ROLLAMP", developer="Analog Obsession",
        category="Guitar и bass rigs", family="Clean, crunch и boutique guitar amps",
        kind="Комбо-усилитель в духе VOX/Fender",
        where="Гитары, бас, синты, бараны, lo-fi",
        description=(
            "ROLLAMP — комбо-усилитель в духе VOX/Fender с двумя каналами "
            "и пружинным ревербом. Он даёт не только дисторшн, но и "
            "характер кабинета: середину, компрессию и мягкий верх. На "
            "гитарах это готовый звук, на синтах и барабанах — грязный "
            "слой. Это не нейтральный сатуратор: окраска слышна сразу. "
            "Начните с малого Gain и проверьте, не потерялся ли низ."
        ),
        note="Gain 20–40%, Tone по центру, Mix 50–100%. Проверить низ и моно.",
        link="https://analogobsession.com/product/rollamp/", version="1.0.0",
        uses=[("Electric Guitar", "Сатурация / цвет", True),
              ("Bass Guitar", "Сатурация / цвет", False),
              ("Drum Loop", "Сатурация / цвет", False),
              ("Synth Lead / Pluck / Arp", "Сатурация / цвет", False)],
        controls=[
            ("Gain", "Усиление и дисторшн.", "Больше — громче и грязнее.", "20–40%."),
            ("Tone", "Баланс тёмного и яркого.", "Меняет характер.", "По центру."),
            ("Channel", "Два канала усилителя.", "Меняет характер.", "Clean."),
            ("Reverb", "Пружинный реверб.", "Добавляет пространство.", "10–20%."),
            ("Output", "Выходной уровень.", "Компенсация.", "Level-match."),
        ],
        starter=[("Gain", "30%"), ("Tone", "Center"), ("Channel", "Clean"),
                 ("Reverb", "15%")],
        markers={"level": "simple", "status": "gem", "chars": ["color"]},
    ),
    card(
        name="VX-64 Vocal Strip", developer="Cakewalk",
        category="Channel strips и macros", family="Vocal chains",
        kind="Вокальный стрип: EQ, компрессор, де-эссер, сатурация",
        where="Лид-вокал, бэки, речь",
        description=(
            "VX-64 Vocal Strip — вокальный канал-стрип: EQ, компрессор, "
            "де-эссер, сатурация и выход. Он собран как быстрый вокальный "
            "тракт, но не заменяет ручную правку и автоматизацию. На "
            "ровном вокале он даёт собранность, на проблемном — сначала "
            "нужна чистка. Начните с де-эссера и компрессора, потом EQ и "
            "сатурация; сравнивайте с bypass на равной громкости."
        ),
        note="De-esser по шипящим, Comp 2–3 dB GR, EQ после. Не лечить этим дубли и шум.",
        link="https://www.cakewalk.com/products/vx-64-vocal-strip", version="1.0.0",
        uses=[("Lead Vocal", "Channel strip / macro", True),
              ("Backing Vocals", "Channel strip / macro", False),
              ("Speech / Podcast / Dialog", "Channel strip / macro", False)],
        controls=[
            ("De-esser", "Подавление шипящих.", "Больше — мягче «с» и «ш».", "По шипящим."),
            ("Compressor", "Компрессия вокала.", "Больше — ровнее.", "2–3 dB GR."),
            ("EQ", "Тон вокала.", "Меняет тело и воздух.", "Малые движения."),
            ("Saturation", "Окраска.", "Больше — теплее.", "10–20%."),
            ("Output", "Выходной уровень.", "Компенсация.", "Level-match."),
        ],
        starter=[("De-esser", "По шипящим"), ("Compressor", "2.5 dB GR"), ("EQ", "0 dB"),
                 ("Saturation", "10%")],
        markers={"level": "simple", "status": "workhorse", "chars": ["swiss"]},
    ),
    card(
        name="Restoration Suite 3", developer="Acon Digital",
        category="Cleanup и restoration", family="Noise, breath и de-reverb",
        kind="Реставрация: DeNoise, DeHum, DeClick, DeClip",
        where="Записи, подкасты, видео, сэмплы, проблемные дорожки",
        description=(
            "Acon Restoration Suite 3 — набор для реставрации: DeNoise 3, "
            "DeHum 3, DeClick 3 и DeClip 3. DeNoise работает без профиля "
            "шума и умеет убирать фон, не съедая речь; DeHum давит гул, "
            "DeClick — щелчки, DeClip — клиппинг. Это не творческий эффект "
            "и не замена хорошей записи: сначала попробуйте переписать "
            "источник. Начните с малых значений и слушайте артефакты."
        ),
        note="Малые Amount, сначала DeHum/DeClick, потом DeNoise. Слушать артефакты и не пересушивать речь.",
        link="https://acondigital.com/products/restoration-suite/", version="3.0.0",
        uses=[("Speech / Podcast / Dialog", "Шумодав / denoise", True),
              ("Samples / Loops", "Шумодав / denoise", False),
              ("Samples / Loops", "Шумодав / denoise", False)],
        controls=[
            ("DeNoise Amount", "Сила подавления шума.", "Больше — чище, но больше артефактов.", "20–40%."),
            ("DeHum", "Подавление гула.", "Убирает 50/60 Hz и гармоники.", "Auto."),
            ("DeClick", "Подавление щелчков.", "Убирает треск и клики.", "Малые значения."),
            ("DeClip", "Восстановление клиппинга.", "Сглаживает перегруженные пики.", "По необходимости."),
            ("Output", "Выходной уровень.", "Компенсация.", "Level-match."),
        ],
        starter=[("DeNoise Amount", "30%"), ("DeHum", "Auto"), ("DeClick", "Low"),
                 ("DeClip", "Off")],
        markers={"level": "medium", "status": "workhorse", "chars": ["pro"]},
    ),
]


PLAIN_REWRITE = {'Alternate Timeline': {'description': 'Alternate Timeline — мастер-процессор, который одним выбором эпохи задаёт частотный баланс, компрессию, сатурацию, ширину и уровень шума. Внутри четырнадцать готовых характеров: от старых лент и проволоки до 1990-х, 2000-х и современного звука. Каждая ручка потом двигается относительно выбранной эпохи, поэтому плагин удобно использовать как быстрый способ придать миксу цельность. Начинайте с современного характера или 1990-х, сравнивайте с обходом на равной громкости и не гонитесь за громкостью: эпоха — это тон, а не мастеринг.', 'note': 'Начните с современного характера или 1990-х и малого значения Amount. Сравнивайте с обходом на равной громкости; эпоха не должна становиться громче.'}, 'Fifth Order': {'description': 'Fifth Order — бесплатный двухканальный ламповый предусилитель класса A. У каждого канала есть Input, Output, Bass и Treble, а между ними всегда включена небольшая окраска: она округляет края и добавляет плотность, но отдельной кнопки у неё нет. Link связывает каналы, Auto-Level сравнивает вход и выход по средней громкости и не даёт громкости обмануть слух. Это не чистый предусилитель для академической записи, а быстрый способ сделать источник теплее и «дороже». Начните с малого Input и сравните с обходом.', 'note': 'Input 1–3 дБ, Bass и Treble по центру, Auto-Level включён. Не путайте окраску с громкостью.'}, 'Iron Deck': {'description': 'Iron Deck — бесплатная двухканальная ленточная машина. Каждый канал независим: можно обрабатывать левый и правый по-разному или использовать один канал на моно-дорожке. Внутри есть сатурация, мягкая компрессия по средней громкости, выбор скорости и кривые IEC/NAB, поэтому плагин добавляет не только «тепло», но и вес, и лёгкое выравнивание атаки. На барабанах он округляет удар, на вокале добавляет плотность, на шине — склеивает. Начните с умеренного REC и сравните с обходом.', 'note': 'REC 2–4, скорость 15 ips, кривая IEC. На шине — малый Input, на дорожке можно сильнее.'}, 'Magic Buss': {'description': 'Magic Buss — это три компрессора в одной цепочке: быстрый FET, мягкий VCA и ламповый Vari-Mu. У каждой ступени свой характер, свой параллельный Mix и возможность переставить порядок. По умолчанию каналы не связаны, поэтому левый и правый компрессируются независимо; это даёт более естественную ширину, но требует проверки моно. Плагин сделан для склейки и плотности на шине, а не для исправления отдельных дорожек. Начните с малых значений Mix на всех ступенях и добавляйте характер постепенно.', 'note': 'FET 1–2 дБ снижения, VCA 1–2 дБ, Vari-Mu 1 дБ, Mix 30–50%. Проверить моно и уровень.', 'where': 'Шина барабанов, шина инструментов, микс-шина, премастер'}, 'Speaker Breaker': {'description': 'Speaker Breaker следит за балансом низа в реальном времени. Он смотрит на пять областей — саб, бочка, низкий бас, верхний бас и гул в нижней середине — и мягко убирает ту, которая вылезает вперёд. Это не сабвуферный фильтр и не компрессор: плагин не убивает низ, а возвращает его в баланс, чтобы микс переводился на колонках, в машине и на телефоне. Начните с Neutral и Blend 50%, сравните с обходом.', 'note': 'Neutral, Blend 50%. Если индикатор почти не загорается — низ уже в порядке, обработка не нужна.', 'where': 'Бочка, бас, шина барабанов, микс-шина, мастер'}, 'The Black Clamp': {'description': 'The Black Clamp — двухканальный быстрый компрессор с характерной ламповой окраской. Каждый канал полностью независим, Link связывает их в стерео, а M/S позволяет обрабатывать середину и стороны отдельно. Это компрессор для удара и плотности: на барабанах он подчёркивает атаку, на басу добавляет собранность, на вокале — агрессию. Начните с 2–4 дБ снижения и проверьте, не съел ли он атаку.', 'note': '2–4 дБ снижения, Attack по атаке, Release по темпу. M/S только после проверки стерео.', 'where': 'Барабаны, бас, гитары, вокал, шина барабанов, мастер'}, 'The Mad Scientist': {'description': 'The Mad Scientist — параллельный компрессор по средней громкости с ламповым входным каскадом. Чем сильнее Gain, тем больше чётных гармоник и плотности; при уменьшении Gain плагин снова звучит чисто. Фиксированное соотношение 4:1 делает его предсказуемым на шинах, а Mix даёт классическую параллельную компрессию. M/S сохраняет ширину под сильным сжатием. Это не прозрачный контроль пиков, а инструмент для плотности и характера.', 'note': 'Gain 2–4 дБ, Mix 50–70%, Auto-release включён. На мастере — только малые значения.', 'where': 'Шина барабанов, шина вокала, бас, микс-шина, параллельная компрессия'}, 'Thunderbuss Mix': {'description': 'Thunderbuss Mix — бесплатная цепочка для шины из трёх ступеней: ламповый компрессор Vari-Mu, ламповая сатурация и лимитер с предпросмотром и фиксированным потолком −0.3 dBFS. У компрессора только Threshold, автоматическая компенсация громкости и фильтр боковой цепи; сатурация выровнена по громкости, поэтому ручка добавляет характер, а не громкость. Это готовый «клей» для шины, когда нужно быстро собрать микс, а не строить длинную цепь. Начните с малого Threshold и проверьте, не перегружен ли лимитер.', 'note': 'Threshold до 2–3 дБ снижения, Saturation 10–20%, лимитер — только на пиках. Потолок фиксирован.', 'where': 'Микс-шина, шина барабанов, шина инструментов, премастер'}, 'Velvet Crush': {'description': 'Velvet Crush следит за балансом верха и мягко убирает полосы, которые вылезают вперёд: присутствие, край, ясность, блеск, воздух и сверхвоздух. Он не добавляет яркость, а возвращает верх в баланс, поэтому подходит для миксов, уставших от резкости. На тарелках и вокале плагин убирает жёсткость, не делая звук тусклым. Начните с Silk и Blend 50%, сравните с обходом на равной громкости.', 'note': 'Silk, Blend 50%. Если верх уже сбалансирован, плагин почти не должен работать.'}, 'Violet Crown': {'description': 'Violet Crown — бесплатная стерео-канальная линейка: шесть полос эквалайзера с отдельными подъёмами и срезами плюс компрессор по средней громкости с автоматическим восстановлением. Эквалайзер можно ставить до или после компрессора, а вход и выход дают запас по уровню. Это быстрый способ собрать шину: сначала широкий эквалайзер, потом мягкая компрессия, затем проверка моно. Плагин не заменяет мастер-цепочку, но хорошо работает как финишер инструментальной шины.', 'note': 'Эквалайзер ±1–3 дБ, компрессор 1–3 дБ снижения, сначала эквалайзер. Проверить моно и выровнять громкость.', 'where': 'Микс-шина, шина инструментов, шина барабанов, отдельные источники'}, 'Volume Dealer': {'description': 'Volume Dealer — бесплатный лимитер истинного пика с полным измерителем громкости LUFS. Он ставится последним на мастер: играете трек, ждёте, пока интегральная громкость стабилизируется, нажимаете Set Level — плагин сам считает поправку громкости. Это удобно для быстрого приведения микса к целевому уровню без ручного угадывания. Лимитер не должен исправлять плохой баланс: сначала микс, потом громкость. Начните с потолка −1 dBTP.', 'note': 'Потолок −1 dBTP, Gain только после баланса. Set Level — один раз, затем проверка на нескольких системах.', 'where': 'Мастер, премастер, микс-шина, стемы'}, 'Warm Repeats': {'description': 'Warm Repeats — бесплатное многоголовочное ленточное эхо: три головки, семь комбинаций, регулируемая обратная связь и отдельный пружинный ревербератор, который работает параллельно, а не поверх эха. Режимы Fresh и Worn меняют характер ленты, Intensity выше 100% уходит в самовозбуждение, а фильтры в цепи повторов убирают гул и резкость. Это не чистый цифровой дилей, а инструмент с характером: сначала короткий отскок, потом более длинные хвосты.', 'note': 'Head Pattern Short, Intensity 20–35%, HP 250 Гц / LP 8 кГц. Для даба — больше обратной связи и Worn.'}, 'Dagon': {'description': 'Dagon — бесплатный спектральный процессор, который ищет не просто громкие частоты, а резонансы, выделяющиеся на фоне соседних. Он мягко опускает их и слишком громкие части, не сплющивая весь источник. Это полезно на вокале с резким «носом», на барабанах с звенящим металлом и на синтах с опасными пиками. Начните с малого Amount и сравните с обходом: если источник стал тусклым, обработка слишком сильная.', 'note': 'Amount 20–35%, режим Smart. Слушайте на вокале и тарелках; Dagon не исправляет плохой баланс.'}, 'Manta': {'description': 'Manta — большая мастерская задержек: девять движков, включая ленту, BBD, гранулярный и fractal, восьмиполосный спектральный подавитель и отдельная цепочка обработки для эффекта. Подавитель убирает повтор только в тех полосах, где он конфликтует с сухим сигналом, поэтому вокал не мылится, а хвост остаётся слышным. Это не «поставить и забыть»: у каждого движка свой характер обратной связи и фильтрации. Начните с простой ленты и короткого времени, потом добавляйте модуляцию и обработку.', 'note': 'Tape, 1/8, Feedback 25–35%, спектральный подавитель включён. Сначала баланс сухого и обработанного, потом обработка.'}, 'Scepter': {'description': 'Scepter — анализатор для сравнения микса с референсом. Внутри спектральный вид, сравнение эквалайзера, контроль низа, осциллограф, стерео-измерения и громкость LUFS. Плагин не обрабатывает звук, а показывает, где ваш трек отличается от выбранного ориентира, чтобы решения принимались по делу. Это не «матчер, который сделает всё сам»: сначала слушайте, потом двигайте эквалайзер. Начните со сравнения на равной громкости и смотрите на общий баланс, а не на отдельные пики.', 'note': 'Сравнение на равной громкости, общий баланс. Не подгонять каждый пик под референс.'}, 'Vanguard': {'description': 'Vanguard — компрессор для шины с тремя характерами и ламповой сатурацией до компрессора. Ступень RSX анализирует входящий сигнал и меняет характер гармоник: тяжёлый низ получает более полный отклик, яркий материал — более сдержанный. Дальше компрессор склеивает шину, а Mix и Output помогают сравнивать честно. Это инструмент для склейки и цвета, а не для точечного контроля пиков. Начните с малого снижения громкости и одного характера.', 'note': 'Снижение 1–3 дБ, Mix 50–100%, Tube/RSX умеренно. Сравнить три характера на одном уровне.'}, 'Yasha': {'description': 'Yasha — хорус с аналоговым характером, двумя стерео-режимами, тремя режимами размерности и Punch, который сохраняет атаку. Он не размывает удар и держит низ собранным, поэтому подходит не только для синтов, но и для гитар, вокала и шин. Это не стерео-расширитель «на всё»: на моно-материале проверяйте, не появилась ли фазовость. Начните с малой Depth и средней скорости.', 'note': 'Depth 20–35%, Speed средняя, Punch включён. Проверить моно и не расширять низ.'}, 'Orion': {'description': 'Orion — процессор для шины барабанов: гармоническая сатурация, компрессия, гармонический эквалайзер и параллельные слои в одном окне. Вместо трёх-четырёх плагинов вы получаете одно место, где можно добавить вес, щелчок и плотность, не теряя атаку. Он рассчитан в первую очередь на шину барабанов, но работает и на отдельных источниках. Начните с малых Drive и снижения громкости, сравните с обходом и проверьте, не стал ли микс громче.', 'note': 'Drive 20–30%, компрессия 1–2 дБ снижения, Harmonics по вкусу. Сравнивать на равной громкости.'}, 'The God Particle': {'description': 'The God Particle — фиксированная мастер-цепочка, собранная по рабочему процессу Jaycen Joshua: эквалайзер, многополосная динамика, сатурация, ширина и лимитер в одном окне. На мастере плагин даёт быстрый «полированный» результат, но почти не имеет ручек, поэтому это не универсальный мастер-инструмент, а характер. Начните с малого Amount, сравните с обходом на равной громкости и проверьте, не стали ли низ и верх чрезмерными.', 'note': 'Amount 10–20%, лимитер по пикам. На мастере — только после баланса; сравнивать на равной громкости.'}, 'SausageFattener': {'description': 'SausageFattener — плагин с двумя ручками: Fatness добавляет жир и компрессию, Color — окраску. На малых значениях он работает как музыкальный компрессор, на больших превращает источник в агрессивный сатурированный слой. Это не прозрачный инструмент и не мастер-обработка по умолчанию: на мастере он быстро перегружает микс. Начните с малых значений и сравните с обходом.', 'note': 'Fatness 20–40%, Color 10–25%. На мастере — только чуть-чуть или на параллельной копии.'}, 'Endless Smile': {'description': 'Endless Smile создан для одного дела: сделать build-up. Он растягивает звук, добавляет движение и поднимает напряжение перед дропом, при этом остаётся простым в управлении. Это не реверб и не дилей общего назначения, а эффект перехода, который лучше ставить на отдельную копию или посыл, чтобы не портить основной источник. Начните с малого Amount и автоматизируйте его по секциям.', 'note': 'Отдельный посыл или копия. Amount автоматизировать к дропу; не оставлять включённым на всём треке.'}, 'Eternal Return': {'description': 'Eternal Return — райзер, который поднимает высоту и напряжение перед дропом. Он работает как отдельный эффект перехода: поставьте на копию или посыл, автоматизируйте Amount и уберите после перехода. Это не инструмент для постоянной обработки источника. Начните с малого Amount, проверьте, не конфликтует ли райзер с вокалом и не перегружает ли верх.', 'note': 'Только на переходе; автоматизировать Amount. После дропа выключить или убрать посыл.'}, 'Space In-Your-Face': {'description': 'Space In-Your-Face — ревербератор, у которого главная задача не «добавить комнату», а сделать источник шире и заметнее. Он подходит для вокала, синтов и переходов, где нужен большой пространственный слой. Это не нейтральная комната для акустической музыки: на плотном миксе легко перелить пространство. Начните с малого Mix, проверьте моно и уберите низ из посыла.', 'note': 'Mix 10–25%, срез низа 250–400 Гц. Проверить моно; не ставить на весь микс без нужды.'}, 'Wide Awake': {'description': 'Wide Awake превращает моно-источник в широкую стерео-картинку. Он полезен для синтов, гитар и подложек, которым не хватает объёма, но опасен на низах и на всём миксе: широкий низ теряет совместимость с моно. Начните с малого Amount, проверьте моно и не ставьте плагин на бас или бочку. Это не реверб и не хорус, а именно расширение.', 'note': 'Amount 10–30%, срез низа. Проверить моно; не использовать на басу и бочке.'}, 'Trash': {'description': 'Trash — многополосное искажение, которое умеет от лёгкого подогрева до полного разрушения звука. Внутри сотни типов искажения, модуль импульсов, многополосное управление и фильтры, поэтому один плагин может дать и агрессивный бас, и ло-фай-текстуру, и параллельный слой. Это не «сатуратор для мастера»: на сложном материале легко перегрузить середину. Начните с одной полосы и малого Drive.', 'note': 'Drive 20–40%, Mix 30–50%. Сначала одна полоса, потом многополосный режим; проверять низ и моно.', 'where': 'Барабаны, бас, синты, вокал, эффекты, создание звука'}, 'Vinyl': {'description': 'Vinyl — бесплатный ло-фай-эффект, который добавляет шум, щелчки, пыль, искажение скорости и ограничение полосы, как у старой пластинки. Он не восстанавливает повреждённую запись, а создаёт характер. На сэмплах и барабанах плагин даёт «пыльный» слой, на вокале — эффект старого радио. Начните с малого Amount и проверьте, не слишком ли сильно он съедает верх и динамику.', 'note': 'Amount 15–30%, Wear и Dust умеренно. Не использовать как шумодав — это эффект, не реставрация.'}, 'VocalSynth 2': {'description': 'VocalSynth 2 — вокальный процессор с несколькими движками: вокодер, Compuvox, Polyvox, Talkbox и Biovox, плюс набор эффектов. Он умеет делать роботизированные голоса, хоровые слои, токбокс и странные текстуры. Это не коррекция высоты и не замена обычному вокальному тракту: сначала чистый вокал, потом эффект. Начните с одного движка и малого Mix, иначе голос быстро теряет разборчивость.', 'note': 'Один движок, Mix 30–50%. Сначала чистый вокал, потом эффект; следить за разборчивостью.', 'where': 'Вокал, речь, сэмплы, эффекты, создание звука'}, 'Fury': {'description': 'Fury — полумодульный конструктор искажений: секции Drive, Distortion и Tone, несколько модулей и более сотни комбинаций. Он умеет от мягкого подогрева до жёсткого среза пиков и ло-фай-разрушения. Это не универсальный сатуратор для мастера, а творческий инструмент для барабанов, баса и синтов. Начните с одного модуля, малого Drive и проверьте, не потерялся ли низ.', 'note': 'Один модуль, Drive 20–40%, Mix 50%. Проверить низ и моно; на мастере — только параллельно.', 'where': 'Барабаны, бас, синты, гитары, эффекты, создание звука'}, 'Vast': {'description': 'Vast — свёрточный ревербератор для творческих задач: можно подгружать свои импульсы, строить необычные пространства, добавлять ритмические эхо и модуляцию. Это не нейтральная комната для акустики, а инструмент для текстур и переходов. На вокале и синтах он создаёт большой слой, на барабанах — странные хвосты. Начните с малого Mix и проверьте, не размывается ли сухой сигнал.', 'note': 'Mix 10–25%, срез низа 250 Гц. Сначала сухой сигнал, потом пространство; проверять моно.', 'where': 'Синты, вокал, барабаны, эффекты, создание звука'}, 'KClip 3': {'description': 'KClip 3 — клиппер: он мягко срезает короткие пики и добавляет плотность без явного сжатия. Внутри восемь режимов, до четырёх полос, обработка середины и сторон и передискретизация до 32x. На барабанах он делает удар плотнее, на басу — ровнее, на мастере снимает пики перед лимитером. Это не замена лимитера и не исправление плохого баланса: сначала микс, потом срез пиков. Начните с малого Drive и смотрите на форму волны.', 'note': 'Drive 1–3 дБ, Soft Clip, передискретизация 4x. На мастере — только после баланса; следить за искажениями на вокале.'}, 'Graillon 3': {'description': 'Graillon 3 — процессор высоты голоса: коррекция нот, форманты, три движка и режим жёсткой коррекции. Он умеет и мягко поправлять вокал, и делать явный эффект робота или «перетюненного» голоса. Это не замена ручной правке и не автотюн «из коробки»: сначала выберите, нужна ли прозрачная коррекция или характер. Начните с малой скорости и проверьте форманты, чтобы голос не стал неестественным.', 'note': 'Correction 30–60%, Formant 0, Speed умеренная. Для эффекта — Hard Tune, для правки — мягкий режим.'}, 'Glitch 2': {'description': 'Glitch 2 — секвенсор глитч-эффектов: на сетке шагов включаются повторы, остановки, реверсы, модуляция и другие эффекты. Это инструмент для ритмических сюрпризов и переходов, а не для постоянной обработки. На барабанах он делает повторы, на вокале — рубленые фразы, на синтах — движение. Начните с одного-двух шагов и синхронизации с темпом, иначе эффект съест грув.', 'note': 'Синхронизация включена, 1–2 шага, Mix 50–100%. Не включать на всём треке; автоматизировать по секциям.', 'where': 'Барабаны, синты, вокал, эффекты, переходы, IDM'}, 'Dehumaniser Simple Monsters': {'description': 'Dehumaniser Simple Monsters превращает голос в монстра. Внутри всего пять параметров, 35 пресетов и 48 встроенных звуков, поэтому результат слышен сразу. Это не инструмент для естественной обработки вокала, а творческий эффект для игр, кино и странных переходов. Начните с пресета, потом двигайте Pitch, Formant и Mix; следите, чтобы речь оставалась разборчивой, если это нужно.', 'note': 'Начать с пресета, Pitch и Formant умеренно. Для разборчивости — меньше Mix и меньше модуляции.', 'where': 'Вокал, речь, эффекты, игры, создание звука'}, 'Ablaze Screamer': {'description': 'Ablaze Screamer — вокальная канальная линейка с тремя секциями: Control (чистка и динамика), Thicken (плотность и сатурация) и Flavor (характер и воздух). Он сделан так, чтобы вокал сразу звучал собранно, без длинной цепи плагинов. Это не мастер-инструмент и не замена ручной автоматизации: на сложном вокале сначала исправьте проблемы, потом добавляйте характер. Начните с Control и малого Thicken.', 'note': 'Control 2–3 дБ снижения, Thicken 20–30%, Flavor по вкусу. Сравнить с обходом на равной громкости.'}, 'Scream': {'description': 'Scream — бесплатная реконструкция фильтра из Massive: один фильтр с драйвом и характером, который может быть и мягким подогревом, и агрессивным разрушением. Он не является полным синтезатором и не заменяет эквалайзер: это окрас и движение. На басу и синтах он добавляет злость, на барабанах — грязь, на вокале — эффект. Начните с малого Drive и проверьте, не пропал ли низ.', 'note': 'Drive 20–40%, Cutoff по вкусу, Mix 50–100%. Проверить низ и моно.'}, 'BESURE-N87': {'description': 'BESURE-N87 — эмуляция характера микрофона U87: мягкий верх, плотная середина и естественный низ. Это не корректор и не де-эссер, а окраска, которая делает источник ближе к «дорогой» записи. На вокале и речи она добавляет гладкость, на гитарах — тело. Начните с малого Amount и сравните с обходом: если источник стал мутным, обработка слишком сильная.', 'note': 'Amount 20–40%, выход выровнен по громкости. Это характер, а не лечение проблем записи.'}, 'FILTEQ': {'description': 'FILTEQ — параметрический эквалайзер с музыкальными полками и мягкой сатурацией. Он не пытается быть хирургическим инструментом: полосы широкие, движения плавные, поэтому плагин хорошо подходит для общего тона и склейки. На вокале он убирает жёсткость, на барабанах добавляет тело, на шине — вес. Начните с одного-двух широких движений и сравните с обходом.', 'note': 'Широкие полосы, ±1–3 дБ. Сначала убирать, потом добавлять; проверять уровень.'}, 'LCF': {'description': 'LCF — винтажный фильтр низких и высоких частот с мягким характером и нечётными гармониками. Он убирает гул и лишний верх, но делает это музыкально, а не хирургически. На вокале помогает убрать близость и бубнёж, на барабанах — лишний низ, на шине — мутность. Это не полноценный эквалайзер: сначала фильтры, потом точечные полосы.', 'note': 'Срез низа 60–100 Гц, срез верха 8–12 кГц. Слушать, не пропал ли низ и воздух.'}, 'N492ME': {'description': 'N492ME — четырёхполосный эквалайзер в духе Neumann с обработкой середины и сторон и мягкой ламповой окраской. Полосы музыкальные, поэтому плагин хорошо работает на шинах и мастере, где нужен общий тон, а не хирургия. На вокале он добавляет гладкость, на барабанах — тело, на миксе — цельность. Начните с малых движений и проверьте моно после обработки середины и сторон.', 'note': '±1–3 дБ, середина/стороны только при необходимости. Проверить моно и уровень.'}, 'NCAR': {'description': 'NCAR — восьмиканальный процессор суммирования: у каждого канала есть трёхполосный эквалайзер и панорама, а на выходе — ламповая окраска. Он нужен, когда хочется собрать несколько стемов в аналоговом духе и получить склейку без длинной цепи. Это не обычная канальная линейка на один источник и не мастер-обработка. Начните с умеренного Drive и проверьте баланс каналов.', 'note': 'Drive 20–30%, эквалайзер по задаче. Сначала выровнять уровни каналов, потом окрас.', 'where': 'Сведение стемов, барабаны, шины, аналоговая окраска'}, 'ROLLAMP': {'description': 'ROLLAMP — комбо-усилитель в духе VOX и Fender с двумя каналами и пружинным ревербератором. Он даёт не только искажение, но и характер кабинета: середину, компрессию и мягкий верх. На гитарах это готовый звук, на синтах и барабанах — грязный слой. Это не нейтральный сатуратор: окраска слышна сразу. Начните с малого Gain и проверьте, не потерялся ли низ.', 'note': 'Gain 20–40%, Tone по центру, Mix 50–100%. Проверить низ и моно.', 'where': 'Гитары, бас, синты, барабаны, ло-фай'}, 'VX-64 Vocal Strip': {'description': 'VX-64 Vocal Strip — вокальная канальная линейка: эквалайзер, компрессор, де-эссер, сатурация и выход. Он собран как быстрый вокальный тракт, но не заменяет ручную правку и автоматизацию. На ровном вокале он даёт собранность, на проблемном — сначала нужна чистка. Начните с де-эссера и компрессора, потом эквалайзер и сатурация; сравнивайте с обходом на равной громкости.', 'note': 'Де-эссер по шипящим, компрессор 2–3 дБ снижения, эквалайзер после. Не лечить этим дубли и шум.'}, 'Restoration Suite 3': {'description': 'Acon Restoration Suite 3 — набор для реставрации: DeNoise 3, DeHum 3, DeClick 3 и DeClip 3. DeNoise работает без профиля шума и умеет убирать фон, не съедая речь; DeHum давит гул, DeClick — щелчки, DeClip — перегрузку. Это не творческий эффект и не замена хорошей записи: сначала попробуйте переписать источник. Начните с малых значений и слушайте артефакты.', 'note': 'Малые значения, сначала DeHum и DeClick, потом DeNoise. Слушать артефакты и не пересушивать речь.'}}

for _p in NEW_EFFECTS_PLUGINS:
    _fix = PLAIN_REWRITE.get(_p['name'])
    if not _fix:
        continue
    for _field in ('description', 'where'):
        if _field in _fix:
            _p[_field] = _fix[_field]
    if 'note' in _fix:
        _p['note'] = f"Установленная версия {_p['version']}. {_fix['note']}"

# Точные формулировки, которые остались техническими в первом проходе.
_TEXT_TWEAKS = (
    ('гранулярный и fractal', 'гранулярный и фрактальный'),
    ('сделать build-up', 'сделать нарастание'),
    ('Эффект build-up.', 'Эффект нарастания.'),
    ('Переходы, build-up,', 'Переходы, нарастания,'),
    ('По длине build-up.', 'По длине нарастания.'),
    ('M/S позволяет', 'Режим «середина/стороны» позволяет'),
    ('M/S сохраняет', 'Режим «середина/стороны» сохраняет'),
    ('M/S только', '«Середина/стороны» только'),
    ('не съел ли он атаку', 'не съел ли он атаку'),
    ('эффект съест грув', 'эффект сломает ритм'),
    ('«перетюненного» голоса', 'голоса, перетянутого автотюном'),
    ('dry/wet', 'сухой/обработанный'),
    ('Инструмент build-up:', 'Инструмент нарастания:'),
    ('Райзер для build-up', 'Плавный подъём для переходов'),
    ('Реверб с акцентом на ширину', 'Ревербератор с акцентом на ширину'),
    ('Стерео-экспандер из моно', 'Расширитель стерео из моно'),
    ('Многополосный дисторшн с сотнями типов и IR', 'Многополосное искажение с сотнями типов и импульсами'),
    ('Полумодульный дизайнер дисторшна', 'Полумодульный конструктор искажений'),
    ('Питч-коррекция и форманты', 'Коррекция высоты и форманты'),
    ('Секвенсор глитча:', 'Секвенсор глитч-эффектов:'),
    ('Вокальный стрип без задержки', 'Вокальная канальная линейка без задержки'),
)
_KIND_WHERE_RU = {
    'Бесплатная 2-bus цепочка: vari-mu, сатурация и limiter': 'Бесплатная цепочка для шины: Vari-Mu, сатурация и лимитер',
    'Стерео-стрип: шестиполосный EQ и RMS bus-компрессор': 'Стерео-канальная линейка: шестиполосный эквалайзер и компрессор по средней громкости',
    'True-peak limiter с LUFS-метром и целевой громкостью': 'Лимитер истинного пика с измерителем LUFS и целевой громкостью',
    'Многоголовочный tape echo с независимым spring reverb': 'Многоголовочное ленточное эхо с отдельным пружинным ревербератором',
    'Делей-воркстейшн: девять движков и spectral ducker': 'Мастерская задержек: девять движков и спектральный подавитель',
    'Референс-анализ: спектр, matched EQ, бас, осциллограф, LUFS': 'Анализ референса: спектр, подогнанный эквалайзер, низ, осциллограф, LUFS',
    'Mix bus, master, контроль и сравнение с референсом': 'Микс-шина, мастер, контроль и сравнение с референсом',
    'Bus-компрессор с тремя характерами и tube/RSX-сатурацией': 'Компрессор для шины с тремя характерами и ламповой сатурацией Tube/RSX',
    'Drum bus, mix bus, instrument bus, premaster': 'Шина барабанов, микс-шина, шина инструментов, премастер',
    'Вокал, гитары, синты, pads, шины': 'Вокал, гитары, синты, подложки, шины',
    'Drum-bus процессор: сатурация, компрессия, harmonic EQ, parallel': 'Процессор шины барабанов: сатурация, компрессия, гармонический эквалайзер, параллельные слои',
    'Drum bus, отдельные барабаны, перкуссия, loops': 'Шина барабанов, отдельные барабаны, перкуссия, лупы',
    'Mix bus, master, drum bus, отдельные источники': 'Микс-шина, мастер, шина барабанов, отдельные источники',
    'Переходы, нарастания, FX, синты, вокал, барабаны': 'Переходы, нарастания, эффекты, синты, вокал, барабаны',
    'Синты, гитары, вокал, pads, FX, шины': 'Синты, гитары, вокал, подложки, эффекты, шины',
    'Ло-фай/винил: шум, щелчки, warp и tone': 'Ло-фай/винил: шум, щелчки, искажение скорости и тон',
    'Сэмплы, барабаны, вокал, FX, lo-fi обработка': 'Сэмплы, барабаны, вокал, эффекты, ло-фай-обработка',
    'Креативный convolution reverb с ритмическими эхо': 'Творческий свёрточный ревербератор с ритмическими эхо',
    'Клиппер с восемью режимами, multiband и mid/side': 'Клиппер с восемью режимами, многополосной обработкой и режимом «середина/стороны»',
    'Вокал, речь, сэмплы, бэки, FX': 'Вокал, речь, сэмплы, бэки, эффекты',
    'Реконструкция фильтра Massive: drive и характер': 'Реконструкция фильтра из Massive: драйв и характер',
    'Бас, синты, барабаны, вокал, FX': 'Бас, синты, барабаны, вокал, эффекты',
    'Параметрический EQ с музыкальными полками': 'Параметрический эквалайзер с музыкальными полками',
    'Neumann-подобный четырёхполосный EQ с mid/side': 'Четырёхполосный эквалайзер в духе Neumann с режимом «середина/стороны»',
    'Восьмиканальный summing с трёхполосным EQ на канал': 'Восьмиканальный сумматор с трёхполосным эквалайзером на канал',
    'Вокальный стрип: EQ, компрессор, де-эссер, сатурация': 'Вокальная канальная линейка: эквалайзер, компрессор, де-эссер, сатурация',
}
_DESC_GLOSS = (
    ('свой параллельный Mix', 'своя параллельная ручка Mix (доля обработанного сигнала)'),
    ('а Mix даёт', 'а ручка Mix даёт'),
    ('а Mix и Output помогают', 'а ручки Mix и Output помогают'),
    ('малого Mix', 'малого значения Mix'),
    ('Чем сильнее Gain', 'Чем сильнее усиление (Gain)'),
    ('при уменьшении Gain', 'при уменьшении усиления'),
    ('только Threshold', 'только порог (Threshold)'),
    ('малого Drive', 'малого драйва (Drive)'),
    ('малых Drive', 'малых значений драйва (Drive)'),
    ('малого Amount', 'малого значения Amount (количества обработки)'),
    ('умеренного Drive', 'умеренного драйва (Drive)'),
    ('малого Gain', 'малого усиления (Gain)'),
    ('Pitch, Formant и Mix', 'высоту (Pitch), форманты (Formant) и Mix'),
    ('Drive, Distortion и Tone', 'драйв (Drive), искажение (Distortion) и тон (Tone)'),
    ('Tape, 1/8, Feedback', 'Tape, 1/8, обратная связь (Feedback)'),
    ('Harmonics по вкусу', 'гармоники (Harmonics) по вкусу'),
    ('Cutoff по вкусу', 'срез (Cutoff) по вкусу'),
    ('меньше Mix', 'меньше Mix (доли обработанного)'),
)
_NOTE_GLOSS = (
    ('секции драйв (Drive), искажение (Distortion) и тон (Tone)', 'секции: драйв (Drive), искажение (Distortion) и тон (Tone)'),
    ('Drive 1–3 дБ', 'драйв (Drive) 1–3 дБ'),
    ('Drive 20–40%', 'драйв (Drive) 20–40%'),
    ('Drive 20–30%', 'драйв (Drive) 20–30%'),
    ('Drive 20–40%', 'драйв (Drive) 20–40%'),
    ('Gain 2–4 дБ', 'усиление (Gain) 2–4 дБ'),
    ('Gain 20–40%', 'усиление (Gain) 20–40%'),
    ('Tone по центру', 'тон (Tone) по центру'),
    ('Pitch и Formant умеренно', 'высоту (Pitch) и форманты (Formant) двигать умеренно'),
    ('Gain только после баланса', 'усиление (Gain) только после баланса'),
    ('Correction 30–60%, Formant 0, Speed умеренная', 'коррекция (Correction) 30–60%, форманты (Formant) 0, скорость (Speed) умеренная'),
)
for _p in NEW_EFFECTS_PLUGINS:
    for _field in ('description', 'note', 'kind', 'where'):
        _val = _p.get(_field)
        if not isinstance(_val, str):
            continue
        for _a, _b in _TEXT_TWEAKS:
            _val = _val.replace(_a, _b)
        if _field in ('kind', 'where'):
            _val = _KIND_WHERE_RU.get(_val, _val)
            _val = _val.replace('FX', 'эффекты')
        if _field in ('description', 'note'):
            for _a, _b in _DESC_GLOSS:
                _val = _val.replace(_a, _b)
        if _field == 'note':
            for _a, _b in _NOTE_GLOSS:
                _val = _val.replace(_a, _b)
            _val = re.sub(r'(?<=\. )([а-яё])', lambda m: m.group(1).upper(), _val)
        _p[_field] = _val

NEW_EFFECTS_FAMILIES = []

# Short plain-language layer. The build attaches these to autoCard/plainCards;
# the wording avoids jargon on purpose and answers four questions: what is it,
# why use it, what to listen for, and how it differs from a neighbour.
_PLAIN_NOTES = {
    "Alternate Timeline": ("Готовый характер эпохи для микса.", "Быстро делает звук цельным.", "Сравните с bypass: должно быть интереснее, но не громче."),
    "Fifth Order": ("Ламповый преамп с мягкой окраской.", "Добавляет тепла и плотности.", "Слушайте, не стал ли звук мутным."),
    "Iron Deck": ("Ленточная машина.", "Округляет атаку и склеивает шину.", "Сравните удар: он не должен исчезнуть."),
    "Magic Buss": ("Три компрессора для шины.", "Даёт плотность и клей.", "Проверьте, не пропала ли атака."),
    "Speaker Breaker": ("Следит за балансом низа.", "Низ переводится на других системах.", "Слушайте, не стал ли низ тонким."),
    "The Black Clamp": ("Быстрый FET-компрессор.", "Добавляет удар и плотность.", "Слушайте атаку и низ."),
    "The Mad Scientist": ("Ламповый параллельный компрессор.", "Делает звук плотным и тёплым.", "Проверьте, не перегружен ли низ."),
    "Thunderbuss Mix": ("Готовая цепочка для шины.", "Быстро собирает микс.", "Слушайте limiter: он не должен работать постоянно."),
    "Velvet Crush": ("Следит за балансом верха.", "Убирает резкость, не делая звук тусклым.", "Слушайте тарелки и «с»."),
    "Violet Crown": ("EQ и компрессор для шины.", "Быстро выравнивает и склеивает.", "Проверьте моно и уровень."),
    "Volume Dealer": ("Лимитер с LUFS-метром.", "Приводит громкость к цели.", "Слушайте, не съедены ли пики."),
    "Warm Repeats": ("Многоголовочное эхо.", "Даёт тёплые повторы с характером.", "Слушайте, не мылится ли вокал."),
    "Dagon": ("Убирает резонансы.", "Звук становится спокойнее.", "Слушайте, не пропали ли детали."),
    "Manta": ("Большой делей-воркстейшн.", "Повторы не конфликтуют с dry.", "Слушайте разборчивость вокала."),
    "Scepter": ("Анализатор для сравнения с референсом.", "Показывает перекос баланса.", "Слушайте, а не подгоняйте каждый пик."),
    "Vanguard": ("Компрессор для шины с окрасом.", "Даёт клей и характер.", "Сравните три характера на одном уровне."),
    "Yasha": ("Хорус с сохранением атаки.", "Делает звук шире и живее.", "Проверьте моно и низ."),
    "Orion": ("Процессор для drum bus.", "Добавляет вес и плотность барабанам.", "Слушайте, не пропал ли щелчок."),
    "The God Particle": ("Готовая мастер-цепочка.", "Быстро полирует микс.", "Сравните с bypass на равной громкости."),
    "SausageFattener": ("Жир и окрас в двух ручках.", "Быстро делает звук плотнее.", "Не перегрузите низ и мастер."),
    "Endless Smile": ("Эффект build-up.", "Поднимает напряжение перед дропом.", "Слушайте переход, а не весь трек."),
    "Eternal Return": ("Райзер для перехода.", "Ведёт к дропу.", "Уберите после перехода."),
    "Space In-Your-Face": ("Широкий реверб.", "Делает источник больше.", "Проверьте моно и низ."),
    "Wide Awake": ("Расширяет моно в стерео.", "Добавляет объём.", "Не ставьте на бас и бочку."),
    "Trash": ("Многополосный дисторшн.", "От подогрева до разрушения.", "Слушайте середину и низ."),
    "Vinyl": ("Ло-фай пластинки.", "Добавляет пыль и характер.", "Не используйте как реставрацию."),
    "VocalSynth 2": ("Вокальные эффекты и вокодер.", "Делает необычные голоса.", "Следите за разборчивостью."),
    "Fury": ("Дизайнер дисторшна.", "Много характера для барабанов и синтов.", "Проверьте низ и моно."),
    "Vast": ("Креативный convolution-реверб.", "Создаёт необычные пространства.", "Не размывайте dry."),
    "KClip 3": ("Клиппер.", "Убирает пики и добавляет плотность.", "Смотрите форму волны."),
    "Graillon 3": ("Питч-коррекция и форманты.", "Поправляет или меняет голос.", "Слушайте естественность."),
    "Glitch 2": ("Секвенсор глитча.", "Делает ритмические сюрпризы.", "Не включайте на весь трек."),
    "Dehumaniser Simple Monsters": ("Монстр-вокал.", "Превращает голос в монстра.", "Следите за разборчивостью."),
    "Ablaze Screamer": ("Вокальный стрип.", "Собирает вокал в одном окне.", "Сравните с bypass."),
    "Scream": ("Фильтр с драйвом.", "Добавляет характер и злость.", "Проверьте низ."),
    "BESURE-N87": ("Характер микрофона U87.", "Делает звук глаже и дороже.", "Не пересушите верх."),
    "FILTEQ": ("Музыкальный параметрический EQ.", "Даёт общий тон и вес.", "Сначала убирайте, потом добавляйте."),
    "LCF": ("Винтажный фильтр.", "Убирает гул и лишний верх.", "Слушайте, не пропал ли низ."),
    "N492ME": ("Четырёхполосный EQ с mid/side.", "Точно двигает тон шины.", "Проверьте моно."),
    "NCAR": ("Восьмиканальный summing.", "Собирает стемы с аналоговым окрасом.", "Сначала выровняйте уровни."),
    "ROLLAMP": ("Комбо-усилитель.", "Даёт готовый грязный характер.", "Проверьте низ и моно."),
    "VX-64 Vocal Strip": ("Вокальный стрип.", "Быстро собирает вокал.", "Сначала де-эссер, потом компрессор."),
    "Restoration Suite 3": ("Набор для реставрации.", "Убирает шум, гул, щелчки и клиппинг.", "Слушайте артефакты, не пересушивайте."),
}

_SENTENCE_SPLIT = re.compile(r"(?<=[.!?])\s+")


def _plain_what(p):
    parts = _SENTENCE_SPLIT.split(p["description"].strip())
    text = " ".join(parts[:2]).strip()
    return text if len(text) >= 80 else p["description"].strip()


def _plain_note(p):
    return re.sub(r"^Установленная версия \S+\.\s*", "", p["note"]).strip()


NEW_EFFECTS_CONTROLS = {p["name"]: p.pop("controls") for p in NEW_EFFECTS_PLUGINS}
NEW_EFFECTS_STARTERS = {p["name"]: p.pop("starter") for p in NEW_EFFECTS_PLUGINS}

_CONTROL_RU = {'Баланс dry/wet.': 'Баланс сухого и обработанного сигнала.', 'Параллельная смесь коррекции и dry.': 'Параллельная смесь коррекции и сухого сигнала.', 'EQ, tube, compressor, clipper, chorus для wet.': 'Эквалайзер, лампа, компрессор, клиппер и хорус для обработанного сигнала.', 'Fresh или Worn.': 'Свежая или изношенная лента.', 'IR-модуль.': 'Модуль импульсов.', 'LUFS и true-peak.': 'Громкость LUFS и истинный пик.', 'RMS bus-компрессор.': 'Компрессор шины по средней громкости.', 'Smart или фиксированный порог.': 'Умный режим или фиксированный порог.', 'VU или GR.': 'Стрелочный индикатор или снижение громкости.', 'Vocoder / Compuvox / Polyvox / Talkbox / Biovox.': 'Движки: вокодер, Compuvox, Polyvox, Talkbox и Biovox.', 'Входной уровень в limiter.': 'Входной уровень лимитера.', 'Гармоническая EQ-секция.': 'Секция гармонического эквалайзера.', 'Глубина vari-mu компрессии.': 'Глубина ламповой компрессии Vari-Mu.', 'Количество feedback.': 'Глубина обратной связи.', 'Компрессия drum bus.': 'Компрессия шины барабанов.', 'Мягкая RMS-компрессия.': 'Мягкая компрессия по средней громкости.', 'Параллельная смесь dry/wet.': 'Параллельная смесь сухого и обработанного сигнала.', 'Показывает Integrated / Short-term.': 'Показывает интегральную и кратковременную громкость.', 'Порог RMS-компрессора.': 'Порог компрессора по средней громкости.', 'Порядок EQ и компрессора.': 'Порядок эквалайзера и компрессора.', 'Потолок true-peak.': 'Потолок истинного пика.', 'Программно-зависимый release.': 'Автоматическое восстановление по программе.', 'Скорость LFO.': 'Скорость низкочастотного генератора.', 'Скорость восстановления limiter.': 'Скорость восстановления лимитера.', 'Сравнивает вход и выход по RMS.': 'Сравнивает вход и выход по средней громкости.', 'Считает gain по Integrated LUFS.': 'Считает усиление по интегральной громкости LUFS.', 'Трёхполосный EQ на канал.': 'Трёхполосный эквалайзер на канал.', 'Убирает конфликт wet с dry по полосам.': 'Убирает конфликт обработанного и сухого сигнала по полосам.', 'Фильтр низа в sidechain.': 'Срез низа в боковой цепи.', 'Финальный limiter.': 'Финальный лимитер.', 'Характер коррекции: Silk, Velvet, Air.': 'Характер коррекции: шёлк, бархат, воздух.', 'Характер коррекции: Warm, Neutral, Open.': 'Характер коррекции: тёплый, нейтральный, открытый.', 'Нужен для A/B.': 'Нужен для сравнения A/B.', 'Dry остаётся разборчивым.': 'Сухой сигнал остаётся разборчивым.', 'Link — стерео, M/S — раздельная обработка.': 'Link — стерео, середина/стороны — раздельная обработка.', 'Silk мягче, Air контролирует сильнее.': 'Шёлк мягче, воздух контролирует сильнее.', 'Smart реагирует на относительную громкость.': 'Умный режим реагирует на относительную громкость.', 'VU показывает пик, GR — работу компрессора.': 'Стрелка показывает пик, снижение громкости — работу компрессора.', 'Warm даёт низу больше свободы, Open — чище.': 'Тёплый даёт низу больше свободы, открытый — чище.', 'Worn — грязнее и темнее.': 'Изношенная лента — грязнее и темнее.', 'Больше — сильнее GR и окраска.': 'Больше — сильнее снижение громкости и окрас.', 'Ниже — больше GR.': 'Ниже — больше снижение громкости.', 'Нужна для A/B.': 'Нужна для сравнения A/B.', 'Нужна для честного A/B.': 'Нужна для честного сравнения A/B.', 'Одинаковые настройки L/R.': 'Одинаковые настройки левого и правого каналов.', 'Помогает не перегрузить sub.': 'Помогает не перегрузить саб.', 'Убирает 50/60 Hz и гармоники.': 'Убирает 50/60 Гц и гармоники.', 'Убирает реакцию на kick/bass.': 'Убирает реакцию на бочку и бас.', 'Level-match.': 'Выровнять громкость.', '±1–2 dB.': '±1–2 дБ.', 'On.': 'Вкл.', '1–2 dB GR.': 'Снижение 1–2 дБ.', '1–3 dB GR.': 'Снижение 1–3 дБ.', '2–3 dB GR.': 'Снижение 2–3 дБ.', '1–3 dB.': '1–3 дБ.', '250–400 Hz.': '250–400 Гц.', 'Auto.': 'Авто.', 'Off.': 'Выкл.', '±1 dB.': '±1 дБ.', '±1–3 dB.': '±1–3 дБ.', '1 dB GR.': 'Снижение 1 дБ.', '1.5–2.5 s.': '1.5–2.5 с.', '120–200 Hz.': '120–200 Гц.', '120–250 ms.': '120–250 мс.', '15 ips.': '15 ips.', '2–4 dB GR.': 'Снижение 2–4 дБ.', '2–4 dB.': '2–4 дБ.', '4x.': '4x.', '60–100 Hz.': '60–100 Гц.', '80–120 Hz.': '80–120 Гц.', '8–12 kHz.': '8–12 кГц.', 'Clean.': 'Чистый.', 'EQ → Comp.': 'Эквалайзер → компрессор.', 'Fresh.': 'Свежая.', 'GR при настройке.': 'Снижение при настройке.', 'HP 250 / LP 8k.': 'Срез низа 250 Гц / среза верха 8 кГц.', 'Integrated + Short-term.': 'Интегральная + кратковременная.', 'Internal.': 'Внутренний.', 'Level-match с bypass.': 'Выровнять громкость с обходом.', 'Low-pass.': 'Срез верха.', 'Modern или 1990s.': 'Современный или 1990-е.', 'Natural.': 'Естественный.', 'Neutral.': 'Нейтральный.', 'Off для правки.': 'Выкл. для правки.', 'Off или 2 band.': 'Выкл. или 2 полосы.', 'Off, если нет задачи.': 'Выкл., если нет задачи.', 'On для шины, Off для двух источников.': 'Вкл. для шины, выкл. для двух источников.', 'On для шины.': 'Вкл. для шины.', 'Short.': 'Короткий.', 'Silk.': 'Шёлк.', 'Small room или custom.': 'Малая комната или свой импульс.', 'Smart.': 'Умный режим.', 'Smooth или Tape.': 'Гладкий или лента.', 'Soft Clip.': 'Мягкий клип.', 'Stutter или Gate.': 'Заикание или гейт.', 'Tape.': 'Лента.', 'Vocoder.': 'Вокодер.', 'Начать с одного band.': 'Начать с одной полосы.', 'По GR 1–3 dB.': 'По снижению 1–3 дБ.', 'По длине build-up.': 'По длине нарастания.', 'По индикатору GR.': 'По индикатору снижения.', 'После стабилизации LUFS.': 'После стабилизации громкости LUFS.', '−5…−12 st.': '−5…−12 полутонов.', 'Product-specific curated map': 'Карта по конкретному продукту'}
for _cs in NEW_EFFECTS_CONTROLS.values():
    for _c in _cs:
        for _f in ('role', 'hear', 'start', 'evidence'):
            _v = _c.get(_f, '')
            if _v in _CONTROL_RU:
                _c[_f] = _CONTROL_RU[_v]


NEW_EFFECTS_PLAIN = {
    p["name"]: {
        "what": _plain_what(p),
        "why": _PLAIN_NOTES[p["name"]][1],
        "hear": _PLAIN_NOTES[p["name"]][2],
        "diff": f"Место в каталоге: {p['category']} → {p['family']}. {_plain_note(p)}",
        "sources": [p["developer"], p["link"]],
        "controls": [
            {
                "name": c["name"],
                "plain": c["role"],
                "turn": c["hear"],
                "start": c["start"],
                "tooFar": _plain_note(p),
            }
            for c in NEW_EFFECTS_CONTROLS[p["name"]]
        ],
    }
    for p in NEW_EFFECTS_PLUGINS
}

# Keep the catalogue payload identical in shape to the earlier vendor layers:
# control maps and starters live in their own dicts and are popped off the card
# before the build inserts it into the database.
_STARTER_RU = {
    '0 dB': '0 дБ', 'Center': 'По центру', 'Off': 'Выкл.', 'On': 'Вкл.',
    'Level-match': 'Выровнять громкость', 'Low': 'Низко', '2 dB': '2 дБ',
    'Auto': 'Авто', 'Medium': 'Средне', 'Smooth': 'Гладкий',
    'По GR': 'По снижению', 'Default': 'По умолчанию',
    'EQ + tube': 'Эквалайзер + лампа', 'EQ → Comp': 'Эквалайзер → компрессор',
    'GR': 'Снижение', 'Growl': 'Рычание', 'Light': 'Лёгкий',
    'Low-pass': 'Срез верха', 'Natural': 'Естественный', 'Neutral': 'Нейтральный',
    'Short': 'Короткий', 'Silk': 'Шёлк', 'Small room': 'Малая комната',
    'Smart': 'Умный режим', 'Soft Clip': 'Мягкий клип', 'Stutter': 'Заикание',
    'Tape': 'Лента', 'Vocoder': 'Вокодер', 'По build-up': 'По нарастанию',
    'После LUFS': 'После громкости LUFS', '−7 st.': '−7 полутонов',
    'HP 250 / LP 8k': 'Срез низа 250 Гц / среза верха 8 кГц',
    '1990s': '1990-е', 'Integrated': 'Интегральная',
}
for _name, _arr in NEW_EFFECTS_STARTERS.items():
    for _i, (_ctrl, _val) in enumerate(_arr):
        _v = _STARTER_RU.get(_val, _val)
        _v = re.sub(r'(\d+(?:[.,]\d+)?)\s*dB\s+GR', r'Снижение \1 дБ', _v)
        _v = re.sub(r'(?<![A-Za-zА-Яа-я])dB(?![A-Za-zА-Яа-я])', 'дБ', _v)
        _v = re.sub(r'(?<![A-Za-zА-Яа-я])Hz(?![A-Za-zА-Яа-я])', 'Гц', _v)
        _v = re.sub(r'(?<![A-Za-zА-Яа-я])kHz(?![A-Za-zА-Яа-я])', 'кГц', _v)
        _arr[_i] = (_ctrl, _v)

NEW_EFFECTS_MARKERS = {p["name"]: p.pop("markers") for p in NEW_EFFECTS_PLUGINS}
NEW_EFFECTS_USES = {
    p["name"]: [(u["source"], u["task"]) for u in p["uses"]]
    for p in NEW_EFFECTS_PLUGINS
}
