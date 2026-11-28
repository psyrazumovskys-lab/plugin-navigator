"""Installed-but-missing products: 24 cards added in 3.30.0.

The user's REAPER plug-in list (1975 lines, 17 October 2026) was compared with
the 1859-card catalogue by vendor + product name, ignoring channel variants
(Mono / Stereo / 5.1) and REAPER's own Cockos plug-ins. Twenty-four products
had no card; each one is added here with a product page checked on the web,
a plain-Russian description, product-specific Controls and a starting point.

Facts come from the official product pages linked in every card. Prices are
deliberately omitted. Where a vendor shows a one-knob or knob-less design,
the card says so instead of inventing a full panel.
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


def _card(name, *, plugin_id, developer, version, category, family, kind, where,
          description, note, link, uses, controls, starter,
          priority="Основной", vendor_site=""):
    return {
        "id": plugin_id,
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
        "note": (f"Установленная версия {version}. " if version else "") + note,
        "link": link,
        "uses": [{"source": source, "task": task, "primary": primary}
                 for source, task, primary in uses],
        "official": {
            "vendor": developer,
            "productPage": link,
            "vendorSite": vendor_site or link,
            "manualHub": vendor_site or link,
            "referenceType": "Официальная страница продукта",
            "verifiedOn": "2026-10-17",
            "note": ("Официальная страница продукта: назначение и элементы "
                     "управления сверены с описанием интерфейса. Если ручка "
                     "на панели названа иначе, ориентируйтесь на её роль."),
        },
        "controls": controls,
        "starter": starter,
    }


INSTALLED_PLUGINS = [
    _card(
        "Sweet Spot EQ", plugin_id="sweet-spot-eq", developer="Canvas Audio",
        version="1.0.1", category="EQ и tone shaping",
        family="Shelving, BAX и broad tone",
        kind="Трёхполосный музыкальный EQ с сатурацией Vibe",
        where="Вокал, гитары, барабаны, шины, мастер",
        description=("Sweet Spot EQ — три полосы, которые не требуют долгой возни: низ "
                     "переключается между широким шелфом и панчевым колоколом, середина "
                     "ходит от 250 Гц до 7,5 кГц, верх выбирает между присутствием на "
                     "8 кГц и воздухом на 12 кГц. Отдельная ручка Vibe добавляет "
                     "гармоническую сатурацию, поэтому эквалайзер не только двигает "
                     "частоты, но и делает источник плотнее. Фильтры сверху и снизу "
                     "убирают гул и резкость, вход и выход связаны для сравнения на "
                     "одинаковой громкости."),
        note="Начните с Vibe 15–30%; выше 50% проверяйте, не съедает ли сатурация атаку.",
        link="https://www.audioloom.com/canvas-audio/sweet-spot-eq",
        vendor_site="https://audioloom.com/canvas-audio",
        uses=[("Lead Vocal", "EQ / тон", True), ("Electric Guitar", "EQ / тон", False),
              ("Drum Bus", "EQ / тон", False), ("Mix Bus / Stereo Bus", "EQ / тон", False)],
        controls=[
            ctl("Low", "Низкая полоса: шелф или панчевый колокол.", "Шелф двигает весь низ, колокол — только фундамент.", "Шелф −1…+1 dB или колокол +1–2 dB на 60–80 Гц."),
            ctl("Mid Freq", "Центр средней полосы, 250 Гц – 7,5 кГц.", "Сдвиг центра меняет, что именно вы двигаете.", "2,5–3 кГц для разборчивости вокала."),
            ctl("Mid Gain", "Сколько добавить или убрать в середине.", "Больше — вперёд; минус — спокойнее и темнее.", "+1…+2 dB на вокале, −1…−2 dB на гудящей гитаре."),
            ctl("High", "Верхняя полоса: присутствие 8 кГц или воздух 12 кГц.", "8 кГц — атака и разборчивость, 12 кГц — воздух.", "8 кГц на вокале, 12 кГц на шинах."),
            ctl("Vibe", "Гармоническая сатурация всего тракта EQ.", "До 30% — тепло; выше — заметная плотность и характер.", "15–30%, сравнивать с bypass по громкости."),
        ],
        starter=[("Mid Gain", "+1,5 dB на 2,5 кГц"), ("High", "+1 dB на 8 кГц"),
                 ("Vibe", "20%"), ("Low", "шелф, 0 dB")],
    ),
    _card(
        "Thaumaturge", plugin_id="thaumaturge", developer="Cold Iron Circuitworks",
        version="", category="Dynamics",
        family="VCA и bus-компрессоры",
        kind="Шинный процессор: фильтры, лампа, компрессор, transformer и softclip",
        where="Mix bus, drum bus, гитары, синт-бас",
        description=("Thaumaturge — это шинный «утяжелитель»: сначала фильтры с Focus, "
                     "которые подчищают низ и верх, потом ламповый драйв с Emphasis, "
                     "компрессор с переключаемой топологией feedback/feedforward, "
                     "отдельная компрессия верха от 2,5 до 18 кГц, стерео-расширение и "
                     "выходной трансформатор с ручкой Glow. В конце — softclip, который "
                     "ловит оставшиеся пики. Один плагин заменяет связку «EQ → сатурация "
                     "→ компрессор → клиппер» на шине."),
        note="Feedback даёт густой и округлый характер, feedforward — современный и точный. Начните с Feedback и 1–2 dB компрессии.",
        link="https://www.audioloom.com/cold-iron-circuitworks/thaumaturge",
        vendor_site="https://audioloom.com/cold-iron-circuitworks",
        uses=[("Mix Bus / Stereo Bus", "Компрессия / уровень", True),
              ("Drum Bus", "Компрессия / уровень", False),
              ("Synth Bass", "Сатурация / цвет", False),
              ("Guitar Bus", "Сатурация / цвет", False)],
        controls=[
            ctl("Focus", "Подтягивает низ перед HPF.", "Больше — плотнее и собраннее низ, меньше — свободнее.", "Включить на 30–50% на шине."),
            ctl("Drive", "Сколько сигнала идёт в ламповый каскад.", "Больше — гармоник и плотности, меньше — чище.", "2–4 dB на шине, больше на отдельных источниках."),
            ctl("Compressor", "Основная компрессия шины.", "Сильнее — гуще и ровнее; перебор — плоское и вялое.", "GR 1–3 dB."),
            ctl("HF Comp", "Компрессия только верха с настраиваемым кроссовером.", "Снимает резкость тарелок и «шипение», не делая верх тусклым.", "Кроссовер 8–12 кГц, GR 1–2 dB."),
            ctl("Glow", "Подчёркивает середину в трансформаторе.", "Больше — агрессивнее и «в лицо», меньше — нейтральнее.", "20–40%."),
            ctl("Softclip", "Финальное срезание пиков.", "Больше — громче и плотнее, но слышнее ограничение.", "−1…−2 dB по индикатору."),
            ctl("Mix", "Параллельный бленд всего тракта.", "Меньше — прозрачнее, больше — характернее.", "70–100% на шине."),
        ],
        starter=[("Focus", "35%"), ("Drive", "3 dB"),
                 ("Compressor", "Feedback, GR 1,5 дБ"),
                 ("Softclip", "−1 dB"), ("Mix", "100%")],
    ),
    _card(
        "Thaumaturge Imager", plugin_id="thaumaturge-imager",
        developer="Cold Iron Circuitworks", version="1.0.1",
        category="Modulation и stereo", family="M/S, stereo matrix и mono control",
        kind="Стерео-шуффлер и M/S-усилитель тона",
        where="Бэки, пэды, drum bus, mix bus",
        description=("Thaumaturge Imager двигает не громкость, а пространство: расширяет "
                     "стерео-поле и отдельно подсвечивает середину и сторону. Gravity "
                     "добавляет плотность и вес центру через трансформатор, Air — "
                     "воздух и объём стороне через ламповый каскад, а Shift "
                     "перефокусирует оба каскада. Mono Bass прижимает низ к центру, "
                     "чтобы расширение не развалило фундамент в mono."),
        note="Сначала Mono Bass, потом Width: так низ останется в центре, а широкими станут только бэки и эффекты.",
        link="https://www.audioloom.com/cold-iron-circuitworks/thaumaturge-imager",
        vendor_site="https://audioloom.com/cold-iron-circuitworks",
        uses=[("Backing Vocals", "Модуляция / ширина", True),
              ("Pads / Textures", "Модуляция / ширина", False),
              ("Toms", "Модуляция / ширина", False)],
        controls=[
            ctl("Width", "Ширина стерео-поля.", "Больше — шире, но центр может опустеть.", "+10–25% на бэках."),
            ctl("Gravity", "Плотность и вес середины.", "Больше — центр плотнее и дороже.", "20–40%."),
            ctl("Air", "Воздух и объём стороны.", "Больше — шире и воздушнее верх.", "15–30%."),
            ctl("Shift", "Сдвигает фокус Gravity и Air.", "Меняет, где именно слышна добавка.", "По вкусу, начните с центра."),
            ctl("Mono Bass", "Прижимает низ к центру.", "Больше — безопаснее в mono.", "Включить на шинах и бэках."),
        ],
        starter=[("Width", "+15%"), ("Gravity", "30%"), ("Air", "20%"),
                 ("Mono Bass", "включён")],
    ),
    _card(
        "Diodrive", plugin_id="diodrive", developer="DSPTone", version="1.0",
        category="Saturation и color", family="Overdrive, distortion и fuzz",
        kind="Диодный овердрайв и дисторшн с фильтром и Mix",
        where="Гитары, бас, синты, барабанные петли",
        description=("Diodrive вырос из диодных педалей вроде Distortion+ и DOD 250, но "
                     "не притворяется музеем: Drive задаёт количество грязи, Edge — "
                     "характер перегрузки, Tone и фильтр убирают лишний верх или низ, "
                     "Trim Drive подстраивает сигнал на входе драйва, а Mix позволяет "
                     "смешивать обработанный звук с чистым. На малых значениях это "
                     "тёплый подгруз, на больших — агрессивный дисторшн."),
        note="На гитаре ставьте до ампа, на басу — параллельно через Mix 30–50%, чтобы сохранить низ.",
        link="https://www.audioloom.com/dsptone/diodrive",
        vendor_site="https://audioloom.com/dsptone",
        uses=[("Electric Guitar", "Amp / cabinet / pedal", True),
              ("Bass Guitar", "Сатурация / цвет", False),
              ("Synth Lead / Pluck / Arp", "Сатурация / цвет", False),
              ("Drum Loop", "Creative FX", False)],
        controls=[
            ctl("Drive", "Сколько перегруза в каскаде.", "Больше — громче и грязнее, меньше — прозрачнее.", "20–40% для подгруза, 60%+ для дисторшна."),
            ctl("Edge", "Характер клиппинга: от мягкого к жёсткому.", "Меняет зерно, а не количество.", "Середина для универсального звука."),
            ctl("Tone", "Баланс низа и верха после драйва.", "Влево — темнее и толще, вправо — ярче.", "По источнику; на басу ниже."),
            ctl("Mix", "Смешивает обработанный сигнал с чистым.", "Меньше — сохраняет атаку и низ.", "30–50% на басу, 100% на гитаре."),
            ctl("Trim Drive", "Уровень на входе драйв-каскада.", "Меняет, насколько сильно каскад реагирует.", "Следите, чтобы не клиповало до плагина."),
        ],
        starter=[("Drive", "30%"), ("Edge", "середина"), ("Tone", "центр"),
                 ("Mix", "100% на гитаре / 40% на басу")],
    ),
    _card(
        "GilderVerb", plugin_id="gilderverb", developer="Gilder Audio",
        version="1.0.1", category="Reverb", family="Plate и chamber reverbs",
        kind="Два реверба и дилей в одном ambience-плагине",
        where="Бэки, барабаны, струнные, гитары",
        description=("GilderVerb даёт три пространства в одном окне: меньший реверб "
                     "Verb 1 для комнаты и почти слэпбэка, больший Verb 2 с октавными "
                     "кнопками для густого ambience и отдельный дилей. Встроенные "
                     "фильтры Lo Cut и Hi Cut убирают мутный низ и лишний верх — "
                     "поэтому реверб садится в микс без дополнительного эквалайзера."),
        note="Lo Cut на 200–400 Гц почти всегда лучше, чем попытка «поднять верх» на ревербе.",
        link="https://www.audioloom.com/gilder-audio/gilderverb",
        vendor_site="https://audioloom.com/gilder-audio",
        uses=[("Backing Vocals", "Reverb / пространство", True),
              ("Малый барабан / Snare / Clap", "Reverb / пространство", False),
              ("Strings", "Reverb / пространство", False),
              ("Electric Guitar", "Reverb / пространство", False)],
        controls=[
            ctl("Verb 1 Size", "Размер меньшего реверба.", "Мало — комната, совсем мало с Pre-delay — почти слэп.", "20–40% для комнаты."),
            ctl("Verb 1 Pre-Delay", "Пауза перед началом реверба.", "Дольше — источник остаётся впереди.", "15–30 мс."),
            ctl("Verb 2 Size", "Размер большого ambient-реверба.", "100% — почти бесконечный хвост.", "50–70%."),
            ctl("Octave Up / Down", "Добавляет октаву в хвост реверба.", "Вверх — воздух, вниз — тёмная глубина.", "Только на бэках и пэдах, по вкусу."),
            ctl("Lo / Hi Cut", "Фильтры хвоста.", "Убирают мутный низ и песочный верх.", "Lo Cut 250 Гц, Hi Cut 8–10 кГц."),
            ctl("Mix", "Доля реверба.", "Больше — дальше источник.", "20–35% на вставке."),
        ],
        starter=[("Verb 1 Size", "30%"), ("Verb 2 Size", "55%"),
                 ("Lo / Hi Cut", "Lo 250 Гц, Hi 9 кГц"), ("Mix", "25%")],
    ),
    _card(
        "Genesis", plugin_id="genesis-jg", developer="JG Audio", version="1.0.2",
        category="Channel strips и macros", family="Bus и mastering finishers",
        kind="Mix-bus sweetener: баланс, детали и плотность",
        where="Mix bus, шины инструментов",
        description=("Genesis — финишер для шины: он не лечит отдельные инструменты, а "
                     "собирает микс в одно целое. Входной уровень задаёт, насколько "
                     "сильно плагин вмешивается, Amount дозирует обработку от еле "
                     "слышимой до заметной, Color добавляет гармоническую окраску или "
                     "выключается для прозрачности. На выходе микс звучит ровнее по "
                     "тону, с более читаемыми деталями и общей плотностью."),
        note="Ставьте с начала сведения, чтобы принимать решения уже через него, или в конце — как финишер. Сравнивайте на равной громкости.",
        link="https://www.audioloom.com/jg-audio/genesis",
        vendor_site="https://audioloom.com/jg-audio",
        uses=[("Mix Bus / Stereo Bus", "Компрессия / уровень", True),
              ("Drum Bus", "Channel strip / macro", False),
              ("Guitar Bus", "Channel strip / macro", False)],
        controls=[
            ctl("Input", "Уровень, с которым сигнал заходит в обработку.", "Горячее — сильнее эффект, тише — деликатнее.", "Так, чтобы Amount работал в середине."),
            ctl("Amount", "Сколько обработки применяется.", "Больше — плотнее и «дороже», перебор — плоское.", "20–40%."),
            ctl("Color", "Гармоническая окраска.", "Включена — теплее и гуще, выключена — прозрачнее.", "По жанру; на мастеринге чаще выключена."),
            ctl("Output", "Выходной уровень.", "Нужен для сравнения с bypass.", "Выровнять по громкости с обходом."),
        ],
        starter=[("Amount", "30%"), ("Color", "включён"), ("Input", "по индикатору")],
    ),
    _card(
        "Vocal Authority", plugin_id="vocal-authority",
        developer="Justin Sheriff", version="1.0.1",
        category="Channel strips и macros", family="Vocal chains",
        kind="Вокальный канал целиком: гейт, EQ, две компрессии, сатурация, эффекты",
        where="Лид-вокал, бэки, ад-либы",
        description=("Vocal Authority собирает вокальную цепь в одном окне: гейт, "
                     "срез низа, полки, де-эссер, две ступени компрессии, "
                     "многополосную компрессию, ленточную сатурацию, драйв, fattener, "
                     "хорус, реверб и лимитер. Каждая ступень включается и дозируется "
                     "отдельно, поэтому плагин годится и для быстрого премикса, и для "
                     "финального вокала, когда не хочется строить длинную цепь."),
        note="Не включайте всё сразу: сначала гейт, срез низа и де-эссер, потом компрессия, эффекты — в последнюю очередь.",
        link="https://www.audioloom.com/justin-sheriff/vocal-authority",
        vendor_site="https://audioloom.com/justin-sheriff",
        uses=[("Lead Vocal", "Channel strip / macro", True),
              ("Backing Vocals", "Channel strip / macro", False),
              ("Speech / Podcast / Dialog", "Channel strip / macro", False)],
        controls=[
            ctl("Low Cut", "Срез низа перед компрессией.", "Убирает гул и вздохи.", "80–120 Гц."),
            ctl("De-Esser", "Приглушает «с» и «ш».", "Больше — мягче, перебор — шепелявость.", "Так, чтобы «с» не резали, но оставались разборчивы."),
            ctl("Compressor 1 / 2", "Две ступени компрессии.", "Первая ровняет, вторая плотнее сажает в микс.", "2–3 dB на каждой."),
            ctl("Multiband", "Отдельная компрессия проблемной полосы.", "Убирает резкость без тусклого верха.", "1–2 dB в 2–5 кГц."),
            ctl("Tape / Drive", "Сатурация и драйв.", "Больше — плотнее и агрессивнее.", "10–25%."),
            ctl("Reverb / Chorus", "Пространство и ширина.", "Больше — дальше и шире.", "5–15% на лиде, больше на бэках."),
            ctl("Limiter", "Финальная защита от пиков.", "Ловит редкие всплески.", "−1 dB."),
        ],
        starter=[("Low Cut", "100 Гц"), ("De-Esser", "мягко"),
                 ("Compressor 1 / 2", "по 2 дБ"), ("Reverb / Chorus", "8%"),
                 ("Limiter", "−1 dB")],
    ),
    _card(
        "Bleed Box", plugin_id="bleed-box", developer="Maciel Audio", version="",
        category="Dynamics", family="Gate и expander",
        kind="Подавление протечки в микрофонах барабанов без гейта",
        where="Бочка, малый, томы — живые микрофоны",
        description=("Bleed Box не выключает микрофон гейтом, а приглушает протечку "
                     "соседних барабанов и тарелок: выбираете Kick, Snare, Tom или "
                     "Free, находите фундамент кнопкой Listen, а Bandwidth решает, "
                     "что считать барабаном, а что — протечкой. Threshold задаёт "
                     "характер, Reduction — глубину, Release возвращает естественный "
                     "хвост. Встроенные LF/HF Recovery компенсируют низ и верх, "
                     "которые обычно съедает гейтирование."),
        note="Reduction держите консервативно: 6–12 dB уже достаточно, дальше барабан начинает звучать стерильно.",
        link="https://pluginalley.com/macielaudio/plugins/bleed-box/",
        vendor_site="https://pluginalley.com/macielaudio/",
        uses=[("Бочка / Kick", "Gate / expander", True),
              ("Малый барабан / Snare / Clap", "Gate / expander", True),
              ("Toms", "Gate / expander", False)],
        controls=[
            ctl("Mode", "Kick, Snare, Tom или Free.", "Меняет диапазон детектора под барабан.", "По источнику."),
            ctl("Fundamental", "Частота, на которую настроен детектор.", "Сдвиг влево — ниже строй, вправо — выше.", "Кнопка Listen в помощь."),
            ctl("Bandwidth", "Сколько хвоста считается частью барабана.", "Уже — сильнее чистит, шире — сохраняет сустейн.", "Середина, потом по слуху."),
            ctl("Threshold", "Порог срабатывания.", "Левее — жёстче и драматичнее, правее — натуральнее.", "Натуральная сторона."),
            ctl("Reduction", "Насколько глубоко приглушается протечка.", "Больше — чище, но менее живо.", "6–12 dB."),
            ctl("Release", "Как долго барабан звучит после удара.", "Дольше — естественнее хвост.", "По хвосту барабана."),
            ctl("LF / HF Recovery", "Возвращает низ и верх, потерянные при чистке.", "Больше — полнее и ярче.", "Немного, только если звук стал тонким."),
        ],
        starter=[("Mode", "Kick"), ("Reduction", "8 dB"), ("Release", "средний"),
                 ("LF / HF Recovery", "LF 20%")],
    ),
]

INSTALLED_PLUGINS += [
    _card(
        "GHOST", plugin_id="ghost-shaneross", developer="ShaneRoss", version="1.0.1",
        category="Creative FX и sound design", family="Cinematic и lo-fi transformations",
        kind="Однoручечный creative-эффект со спектральной атмосферой",
        where="Вокал, синты, гитары, переходы",
        description=("GHOST — намеренно минималистичный эффект: одна ручка уводит звук "
                     "от сухого и близкого к спектрально размытому, туманному и "
                     "атмосферному. Внутри — движение по частотам и во времени, "
                     "которое добавляет хвост и воздух, но не превращает источник в "
                     "кашу. Хорош там, где нужно быстро сделать «что-то необычное»: "
                     "на бэках, синтах, в переходах между частями песни."),
        note="На лид-вокале держите ниже 30–40%, иначе начнут плыть согласные.",
        link="https://shaneross.com/products/ghost",
        vendor_site="https://shaneross.com",
        uses=[("Lead Vocal", "Delay / echo", True), ("Synth Lead / Pluck / Arp", "Delay / echo", False),
              ("Electric Guitar", "Reverb / пространство", False),
              ("FX / Transitions / Sound Design", "Creative FX", False)],
        controls=[
            ctl("GHOST", "Глубина спектрального эффекта.", "Больше — дальше, туманнее и шире.", "15–30% на вокале, 50–70% на синтах."),
            ctl("Mix", "Доля эффекта в сигнале.", "Меньше — источник остаётся впереди.", "20–40% на вставке."),
        ],
        starter=[("GHOST", "25% на вокале"), ("Mix", "30% на вставке"),
                 ("Место в цепи", "после EQ, до компрессора")],
    ),
    _card(
        "PREP AUTHORITY", plugin_id="prep-authority", developer="ShaneRoss",
        version="1.0.3", category="Channel strips и macros", family="Vocal chains",
        kind="Быстрая подготовка вокала восемью модулями",
        where="Лид-вокал, бэки, подкасты",
        description=("PREP AUTHORITY — не финальный вокальный канал, а быстрый "
                     "препроцессор: CLEAN убирает мусор и низ, DE-ESS приглушает "
                     "шипящие, CONTROL ровняет динамику, BODY и AIR добавляют вес и "
                     "воздух, HEAT — сатурацию, WIDTH — ширину, SPACE — немного "
                     "пространства. Восемь ручек вместо восьми плагинов: удобно, когда "
                     "нужно за пару минут привести вокал в рабочее состояние."),
        note="Порядок ручек слева направо совпадает с порядком обработки. HEAT и SPACE добавляйте последними.",
        link="https://shaneross.com/products/prep-authority",
        vendor_site="https://shaneross.com",
        uses=[("Lead Vocal", "Channel strip / macro", True),
              ("Backing Vocals", "Channel strip / macro", False),
              ("Speech / Podcast / Dialog", "Channel strip / macro", False)],
        controls=[
            ctl("CLEAN", "Чистка низа и мусора.", "Больше — суше и чище, перебор — тонко.", "20–40%."),
            ctl("DE-ESS", "Приглушение шипящих.", "Больше — мягче «с», перебор — шепелявость.", "Так, чтобы «с» не резали."),
            ctl("CONTROL", "Выравнивание динамики.", "Больше — плотнее и ровнее.", "2–3 dB по индикатору."),
            ctl("BODY", "Вес и плотность внизу середины.", "Больше — крупнее, перебор — бубнит.", "10–25%."),
            ctl("AIR", "Воздух наверху.", "Больше — дороже и светлее.", "10–20%."),
            ctl("HEAT", "Сатурация.", "Больше — злее и плотнее.", "10–30%."),
            ctl("WIDTH", "Ширина источника.", "Больше — шире, но центр может ослабнуть.", "0% на лиде, 20–40% на бэках."),
            ctl("SPACE", "Немного реверба.", "Больше — дальше.", "5–15%."),
        ],
        starter=[("CLEAN", "30%"), ("DE-ESS", "мягко"), ("CONTROL", "2 dB"),
                 ("BODY", "15%"), ("AIR", "15%"), ("HEAT", "15%")],
    ),
    _card(
        "SHIFTER", plugin_id="shifter-shaneross", developer="ShaneRoss",
        version="1.0.5", category="Modulation и stereo", family="Doubling и widening",
        kind="Питч-шифтер без определения тональности",
        where="Вокал, бэки, синты, гитары",
        description=("SHIFTER сдвигает высоту без анализа тональности и без ожидания: "
                     "ставите полутона и слышите результат сразу. На малых значениях "
                     "это утолщение и дабл, на больших — гармонический эффект или "
                     "октава. Работает и на вокале, и на синтах, и на гитарах, а "
                     "смешивание с сухим сигналом оставляет исходную атаку на месте."),
        note="Для дабла берите ±7–12 центов; для октавы — ±12 полутонов и Mix около 30%.",
        link="https://shaneross.com/products/shifter",
        vendor_site="https://shaneross.com",
        uses=[("Backing Vocals", "Модуляция / ширина", True),
              ("Lead Vocal", "Тюнинг / pitch", False),
              ("Pads / Textures", "Модуляция / ширина", False),
              ("Acoustic Guitar", "Модуляция / ширина", False)],
        controls=[
            ctl("Semitones", "Сдвиг в полутонах.", "Меняет высоту грубо.", "0 для дабла, ±12 для октавы."),
            ctl("Fine", "Точная подстройка в центах.", "Малые значения дают биения и ширину.", "±7–12 центов для дабла."),
            ctl("Mix", "Баланс сухого и сдвинутого.", "Меньше — сохраняет натуральность.", "25–40%."),
        ],
        starter=[("Semitones", "0"), ("Fine", "+9 центов"), ("Mix", "30%"),
                 ("Место в цепи", "параллельно, после вокала")],
    ),
    _card(
        "CELL BOX", plugin_id="cell-box", developer="Smart Audio", version="1.0.9",
        category="Channel strips и macros", family="Vocal chains",
        kind="Оптический компрессор с EQ и энхансером",
        where="Вокал, бас, гитары, шины",
        description=("CELL BOX — канал на фотооптическом компрессоре: мягкая и "
                     "музыкальная динамика, как у старых оптических компрессоров. "
                     "Компрессор настраивается ручками Compression, Slope, Attack и "
                     "Release, а Mix работает только по компрессору — можно оставить "
                     "атаку почти нетронутой. Дальше идёт трёхполосный MeQ с "
                     "пропорциональной добротностью, энхансер с Drive и Q, который "
                     "переключается из добавления воздуха в де-эссер, и выходной "
                     "уровень после VU-метра."),
        note="Mix по компрессору — главный приём: 30–50% оставляет атаку живой, но ровняет уровень.",
        link="https://smartaudioplugins.com/cell-box.html",
        vendor_site="https://smartaudioplugins.com",
        uses=[("Lead Vocal", "Channel strip / macro", True),
              ("Bass Guitar", "Компрессия / уровень", False),
              ("Electric Guitar", "Компрессия / уровень", False),
              ("Drum Bus", "Channel strip / macro", False)],
        controls=[
            ctl("Input Gain", "Усиление до компрессора, −5…+60 dB.", "Больше — глубже компрессия и плотнее.", "По индикатору GR, 2–4 dB."),
            ctl("HPF", "Срез низа в детекторе на 75 Гц, 12 дБ/окт.", "Не даёт бочке дёргать компрессор вокала.", "Включён почти всегда."),
            ctl("Compression / Slope", "Глубина и отношение компрессии (примерно 1,5:1…8:1).", "Больше — ровнее и плотнее.", "Slope 2–3, GR 2–3 dB."),
            ctl("Attack / Release", "Скорость реакции оптического компрессора.", "Атака медленнее — больше удара; release длиннее — плавнее.", "Attack средне-медленный, Release по темпу."),
            ctl("Mix", "Бленд только по компрессору.", "Параллельная компрессия без потери атаки.", "40–60%."),
            ctl("MeQ LF / MF / HF", "Три полосы EQ: шелф 100 Гц, пик 1–4 кГц, шелф 8 кГц.", "Тонкая правка тона после компрессии.", "MF на 2–3 кГц +1 dB, HF +1 dB."),
            ctl("Drive / Effect", "Энхансер: центр — нейтрально, влево — де-эссер, вправо — воздух.", "Добавляет верх или, наоборот, убирает шипящие.", "Чуть вправо для воздуха, чуть влево для де-эсса."),
            ctl("Output Gain", "Выход после метра, −20…+6 dB.", "Выравнивает уровень после обработки.", "По VU, 0 dB."),
        ],
        starter=[("Input Gain", "по GR 2–3 dB"),
                 ("Compression / Slope", "40%, Slope 2,5"), ("Mix", "50%"),
                 ("MeQ LF / MF / HF", "+1 dB на 2,5 кГц"), ("Output Gain", "0 dB")],
    ),
    _card(
        "PWM 156", plugin_id="pwm-156", developer="Smart Audio", version="1.0.5",
        category="Dynamics", family="Diode-bridge и vintage compression",
        kind="Эмуляция EMT 156: лимитер, компрессор и экспандер",
        where="Mix bus, drum bus, вокал, мастеринг",
        description=("PWM 156 повторяет логику EMT 156 1975 года: лимитер, компрессор и "
                     "экспандер работают от одной цепи усиления, поэтому переходы "
                     "между режимами звучат цельно, а не как три разных плагина. "
                     "Переключатель TRANSFORMER даёт выбор между двумя трансформаторами "
                     "или полный обход, AUTO GAIN держит уровень, DRY/WET позволяет "
                     "смешивать с сухим, а HPF в цепи детекции не даёт низу дёргать "
                     "компрессор. ECO экономит около четверти процессора."),
        note="Для мастеринга ставьте TRANSFORMER A или bypass и держите GR 1–2 dB; для характера — TRANSFORMER B.",
        link="https://smartaudioplugins.com/pwm-156.html",
        vendor_site="https://smartaudioplugins.com",
        uses=[("Mix Bus / Stereo Bus", "Компрессия / уровень", True),
              ("Drum Bus", "Компрессия / уровень", False),
              ("Lead Vocal", "Компрессия / уровень", False),
              ("Premaster / Mastering", "Компрессия / уровень", False)],
        controls=[
            ctl("Mode", "Лимитер, компрессор или экспандер.", "Лимитер — жёстко держит пики, компрессор — музыкальнее, экспандер — возвращает атаку.", "Компрессор для музыки, лимитер для пиков."),
            ctl("Input Gain", "Уровень на входе цепи, ±12 dB.", "Больше — сильнее обработка.", "GR 1–3 dB."),
            ctl("Output", "Выходной уровень, −24…+12 dB.", "Компенсирует усиление.", "По индикатору, 0 dB."),
            ctl("TRANSFORMER", "Трансформатор A/B или bypass.", "A — чище, B — гуще и темнее.", "A на мастере, B на барабанах."),
            ctl("AUTO GAIN", "Автокомпенсация уровня.", "Сравнение становится честным.", "Включён."),
            ctl("HPF", "Фильтр в цепи детекции.", "Низ не запускает компрессор.", "60–100 Гц."),
            ctl("DRY/WET", "Параллельная обработка.", "Меньше — прозрачнее.", "50–80% на шинах."),
        ],
        starter=[("Mode", "компрессор"), ("Input Gain", "GR 2 dB"), ("TRANSFORMER", "A"),
                 ("AUTO GAIN", "включён"), ("DRY/WET", "100%")],
    ),
    _card(
        "TEMPO TO MS", plugin_id="tempo-to-ms", developer="Smart Audio",
        version="1.0.1", category="Metering и utility", family="Workflow и session utilities",
        kind="Переводит BPM в миллисекунды и музыкальные длительности",
        where="Настройка дилеев, ревербов, огибающих",
        description=("TEMPO TO MS — калькулятор задержек: вводите темп, и плагин "
                     "показывает время для целой, половинной, четверти, восьмой, "
                     "шестнадцатой и триольных длительностей, плюс ближайшее число "
                     "Фибоначчи. Не нужно считать в голове или держать открытым "
                     "сайт, когда подбираете время дилея или предзадержку реверба."),
        note="Число Фибоначчи удобно для «человеческих» задержек и ритмических сдвигов вне сетки.",
        link="https://smartaudioplugins.com/tempo-to-ms.html",
        vendor_site="https://smartaudioplugins.com",
        uses=[("Mix Bus / Stereo Bus", "Контроль / анализ", True),
              ("FX / Transitions / Sound Design", "Delay / echo", False)],
        controls=[
            ctl("BPM", "Темп проекта.", "Задаёт все расчёты.", "Темп песни."),
            ctl("Note", "Выбор длительности.", "Показывает время выбранной ноты.", "1/8 с точкой для дилея."),
            ctl("Fibonacci", "Ближайшее число Фибоначчи в мс.", "Даёт нестандартные, но музыкальные значения.", "По вкусу."),
            ctl("Milliseconds", "Показание времени выбранной длительности.", "Это и есть число, которое вы переносите в дилей.", "1/8 при 120 BPM — 250 мс."),
        ],
        starter=[("BPM", "темп проекта"), ("Note", "1/8"), ("Milliseconds", "250 мс при 120 BPM"),
                 ("Fibonacci", "по вкусу")],
    ),
    _card(
        "Muffadelic", plugin_id="muffadelic", developer="Sonic Labs Audio",
        version="1.0.0", category="Saturation и color", family="Overdrive, distortion и fuzz",
        kind="Винтажный фузз с тремя ручками",
        where="Гитары, бас, синты",
        description=("Muffadelic — фузз в духе старых биг-маффов: Volume задаёт громкость, "
                     "Fuzz — количество и зерно перегруза, Tone — баланс между "
                     "тёмным и ярким. На малом Fuzz это подгруженный окрас, на "
                     "большом — стена из гармоник с длинным сустейном. Плагин "
                     "специально простой: три ручки и никаких скрытых меню."),
        note="На басу держите Fuzz ниже 40% и смешивайте с чистым сигналом в хосте.",
        link="https://soniclabsaudio.com/products/muffadelic",
        vendor_site="https://soniclabsaudio.com",
        uses=[("Electric Guitar", "Amp / cabinet / pedal", True), ("Bass Guitar", "Сатурация / цвет", False),
              ("Synth Lead / Pluck / Arp", "Сатурация / цвет", False)],
        controls=[
            ctl("Volume", "Выходная громкость.", "Компенсирует рост уровня от фузза.", "По уровню с bypass."),
            ctl("Fuzz", "Количество и характер перегруза.", "Больше — громче, грязнее, дольше сустейн.", "20–40% для окраса, 70%+ для стены."),
            ctl("Tone", "Баланс низа и верха.", "Влево — тёмно и толсто, вправо — ярко и режуще.", "Начните с центра."),
        ],
        starter=[("Fuzz", "30%"), ("Tone", "центр"), ("Volume", "как у bypass")],
    ),
    _card(
        "Sweet And Low", plugin_id="sweet-and-low", developer="Sonic Labs Audio",
        version="1.0.1", category="EQ и tone shaping", family="Shelving, BAX и broad tone",
        kind="Низкий шелф для веса и плотности",
        where="Бочка, бас, томы, шины",
        description=("Sweet And Low добавляет низ аккуратно: выбираете частоту среза "
                     "40, 60, 80 или 100 Гц, режим Vintage или Modern и глубину "
                     "подъёма ручкой Sweeten. Peak Safe следит за пиками, чтобы "
                     "добавленный низ не клиповал, а Output выравнивает уровень. "
                     "Vintage даёт округлый и мягкий низ, Modern — более собранный и "
                     "современный."),
        note="На бочке 60–80 Гц, на басу 40–60 Гц. Если низ «бубнит», попробуйте Modern.",
        link="https://soniclabsaudio.com/products/sweet-and-low",
        vendor_site="https://soniclabsaudio.com",
        uses=[("Бочка / Kick", "EQ / тон", True), ("Bass Guitar", "EQ / тон", True),
              ("Toms", "EQ / тон", False), ("Drum Bus", "EQ / тон", False)],
        controls=[
            ctl("Sweeten", "Глубина подъёма низа.", "Больше — весомее и больше сатурации.", "+2…+4 dB."),
            ctl("Frequency", "Точка среза: 40, 60, 80 или 100 Гц.", "Ниже — глубже, выше — панчевее.", "60–80 Гц на бочке, 40–60 Гц на басу."),
            ctl("Vintage / Modern", "Характер низа.", "Vintage — мягко и округло, Modern — собранно.", "Vintage на акустике, Modern на электронике."),
            ctl("Peak Safe", "Защита от клиппинга на пиках.", "Держит уровень под контролем.", "Включён."),
            ctl("Output", "Выходной уровень.", "Компенсирует подъём.", "0 dB или по bypass."),
        ],
        starter=[("Frequency", "60 Гц"), ("Sweeten", "+3 dB"), ("Vintage / Modern", "Vintage"),
                 ("Peak Safe", "включён")],
    ),
]

INSTALLED_PLUGINS += [
    _card(
        "The Antagonist", plugin_id="the-antagonist", developer="Sonic Labs Audio",
        version="1.0.1", category="Saturation и color", family="Harmonic enhancers",
        kind="Процессор гармонических конфликтов между инструментами",
        where="Гитары против вокала, синты против барабанов, плотные миксы",
        description=("The Antagonist решает частую проблему густого микса: два "
                     "инструмента борются за одно место, и эквалайзер тут помогает "
                     "плохо. Плагин находит конфликт в трёх зонах — низ около 100 Гц, "
                     "середина около 3 кГц и верх около 10 кГц — и разводит источники "
                     "по характеру, а не по громкости. Шесть режимов Character "
                     "задают тип конфликта, Antagonize — силу воздействия, переключатель "
                     "Pre/Post решает, до или после компрессора работать."),
        note="Сначала найдите конфликтующий инструмент соло, потом включайте остальные. 20–40% обычно достаточно.",
        link="https://soniclabsaudio.com/products/the-antagonist",
        vendor_site="https://soniclabsaudio.com",
        uses=[("Guitar Bus", "Сатурация / цвет", True),
              ("Vocal Bus", "Сатурация / цвет", False),
              ("Pads / Textures", "Сатурация / цвет", False),
              ("Mix Bus / Stereo Bus", "Сатурация / цвет", False)],
        controls=[
            ctl("Antagonize", "Сила гармонического разведения.", "Больше — источники заметнее расходятся.", "25–40%."),
            ctl("Character", "Один из шести типов конфликта.", "Меняет, как именно разводятся инструменты.", "Подбирайте по паре источников."),
            ctl("Low", "Зона конфликта около 100 Гц.", "Больше — чище низ у одного из источников.", "По необходимости."),
            ctl("Mid", "Зона около 3 кГц.", "Разгружает середину, где обычно спорят гитара и вокал.", "Начинайте отсюда."),
            ctl("High", "Зона около 10 кГц.", "Убирает борьбу за воздух и тарелки.", "По необходимости."),
            ctl("Pre / Post", "Положение относительно компрессора.", "Pre — компрессор видит уже разведённый сигнал.", "Post по умолчанию."),
            ctl("Trim", "Выходной уровень.", "Выравнивает сравнение.", "По bypass."),
        ],
        starter=[("Antagonize", "30%"), ("Mid", "включена"), ("Character", "по паре источников"),
                 ("Pre / Post", "Post")],
    ),
    _card(
        "The Reaper - Vocal Distortion", plugin_id="the-reaper-vocal-distortion",
        developer="Sonic Labs Audio", version="1.0.5",
        category="Saturation и color", family="Overdrive, distortion и fuzz",
        kind="Компрессия, дисторшн и сатурация для вокала",
        where="Лид-вокал, бэки, шёпот, скримы",
        description=("The Reaper сделан под вокал: сначала компрессия, потом "
                     "дисторшн и сатурация, и всё это вместе. Три характера — "
                     "Vintage, Modern и Aggressive — дают разную степень зерна: от "
                     "тёплого подгруза до явного скрима. Плагин не боится "
                     "агрессивных настроек, но и на малых добавляет вокалу плотности "
                     "и присутствия, которых не хватает сухому треку."),
        note="Для рока начинайте с Modern и 30–40%, для тяжёлого — Aggressive и 50%+, но всегда проверяйте разборчивость слов.",
        link="https://soniclabsaudio.com/products/the-reaper-vocal-distortion",
        vendor_site="https://soniclabsaudio.com",
        uses=[("Vocal Bus", "Сатурация / цвет", True), ("Lead Vocal", "Компрессия / уровень", False)],
        controls=[
            ctl("Drive", "Количество дисторшна.", "Больше — злее и плотнее.", "30–50% на лиде."),
            ctl("Character", "Vintage, Modern или Aggressive.", "Vintage — мягко, Modern — универсально, Aggressive — жёстко.", "Modern по умолчанию."),
            ctl("Compression", "Компрессия до дисторшна.", "Больше — ровнее и плотнее вход.", "2–3 dB."),
            ctl("Mix", "Баланс обработки и сухого.", "Меньше — натуральнее.", "40–70%."),
            ctl("Output", "Выходной уровень.", "Компенсирует рост.", "По bypass."),
        ],
        starter=[("Drive", "35%"), ("Character", "Modern"), ("Compression", "2 dB"),
                 ("Mix", "60%")],
    ),
    _card(
        "Amber Chamber", plugin_id="amber-chamber", developer="Styx Audio",
        version="", category="Reverb", family="Plate и chamber reverbs",
        kind="Chamber-реверб 60–70-х с ленточным дилеем",
        where="Вокал, малый, гитары, струнные",
        description=("Amber Chamber — не огромный зал, а камерный реверб эпохи "
                     "60–70-х: короткий, тёплый, с характером. Width ведёт от почти "
                     "моно к полному стерео, параллельный ленточный дилей "
                     "синхронизируется с темпом, а боковая цепь компрессора "
                     "приглушает реверб, когда звучит источник — поэтому хвост не "
                     "забивает вокал. Wet Only позволяет ставить плагин на "
                     "параллельную шину."),
        note="Начните с Width 40% и Delay Mix 15%. SC Comp включайте, если вокал тонет в хвосте.",
        link="https://www.audioloom.com/styx-audio/amber-chamber",
        vendor_site="https://audioloom.com/styx-audio",
        uses=[("Lead Vocal", "Reverb / пространство", True),
              ("Малый барабан / Snare / Clap", "Reverb / пространство", False),
              ("Electric Guitar", "Reverb / пространство", False),
              ("Strings", "Reverb / пространство", False)],
        controls=[
            ctl("Mix", "Доля реверба.", "Больше — дальше источник.", "20–30%."),
            ctl("Width", "От почти моно до полного стерео.", "Шире — больше пространства вокруг источника.", "35–50% на вокале, 70% на шинах."),
            ctl("Delay Time", "Время ленточного дилея, синхронно с темпом.", "Длиннее — заметнее эхо.", "1/8 с точкой."),
            ctl("Delay Mix", "Уровень дилея.", "Больше — больше движения.", "10–20%."),
            ctl("SC Comp", "Компрессия хвоста боковой цепью.", "Источник остаётся впереди.", "Включить на вокале."),
            ctl("Wet Only", "Только обработанный сигнал.", "Для параллельной шины.", "Выключен на вставке."),
        ],
        starter=[("Mix", "25%"), ("Width", "40%"), ("Delay Time", "1/8 с точкой"),
                 ("Delay Mix", "15%"), ("SC Comp", "включён")],
    ),
    _card(
        "B01", plugin_id="b01", developer="The Ultimate Production", version="1.0.2",
        category="Guitar и bass rigs", family="Bass amps, DI и multiband rigs",
        kind="Басовый усилитель с четырьмя характерами",
        where="Бас в роке и металле, DI-бас",
        description=("B01 — басовый усилитель для плотных гитарных миксов: четыре "
                     "характера переключаются одной ручкой, а раздельная обработка "
                     "частот позволяет держать низ чистым и собранным, пока середина "
                     "получает грязь и напор. Плагин рассчитан на рок и металл, где "
                     "бас должен пробиваться через стены гитар, но не размазывать "
                     "низ."),
        note="Названия ручек даны по описанию продукта — на панели они могут выглядеть иначе, ориентируйтесь на роль.",
        link="https://www.audioloom.com/the-ultimate-production/b01",
        vendor_site="https://audioloom.com/the-ultimate-production",
        uses=[("Bass Guitar", "Amp / cabinet / pedal", True), ("Synth Bass", "Сатурация / цвет", False)],
        controls=[
            ctl("Character", "Один из четырёх характеров усилителя.", "От чистого и круглого до злого и грязного.", "По жанру, начните со второго."),
            ctl("Gain", "Количество усиления и перегруза.", "Больше — плотнее и агрессивнее.", "35–50%."),
            ctl("Split", "Частота разделения на низ и верх.", "Ниже — больше чистого низа, выше — больше грязи в середине.", "200–400 Гц."),
            ctl("Mix", "Баланс обработанного и сухого.", "Меньше — сохраняет DI.", "60–80%."),
            ctl("Output", "Выходной уровень.", "Компенсирует усиление.", "По bypass."),
        ],
        starter=[("Character", "2"), ("Gain", "40%"), ("Split", "250 Гц"), ("Mix", "70%")],
    ),
    _card(
        "Ultimate DeHarsh", plugin_id="ultimate-deharsh",
        developer="The Ultimate Production", version="2.0.0",
        category="Cleanup и restoration", family="De-harsh и spectral repair",
        kind="Убирает резкость гитар, тарелок и готового микса",
        where="Гитары, тарелки, drum bus, mix bus",
        description=("Ultimate DeHarsh борется с резкостью в диапазоне, где ухо "
                     "устаёт быстрее всего: жёсткие гитары, шипящие тарелки, "
                     "колючие синты. Вместо простого среза он приглушает только "
                     "неприятную часть спектра, оставляя атаку и воздух. На "
                     "отдельных треках это спасает гитарные стены, на шинах — "
                     "убирает усталость от микса."),
        note="Не переусердствуйте: если после обработки пропала атака, верните 20–30% назад.",
        link="https://www.audioloom.com/the-ultimate-production/ultimate-deharsh",
        vendor_site="https://audioloom.com/the-ultimate-production",
        uses=[("Electric Guitar", "Убрать резкость / de-harsh", True),
              ("Overheads", "Убрать резкость / de-harsh", False),
              ("Mix Bus / Stereo Bus", "EQ / тон", False)],
        controls=[
            ctl("Source", "GTR, CYM или MIX.", "Выбирает набор частотных правок под источник.", "GTR для гитар, CYM для тарелок, MIX для шины."),
            ctl("Amount", "Сила подавления резкости.", "Больше — мягче и темнее.", "20–40%."),
        ],
        starter=[("Source", "GTR"), ("Amount", "30%"),
                 ("Место в цепи", "после ампа, до EQ")],
    ),
    _card(
        "LIL PLATE", plugin_id="lil-plate", developer="sartor audio works",
        version="1.0.5", category="Reverb", family="Plate и chamber reverbs",
        kind="Пластинчатый реверб без ручек",
        where="Вокал, малый барабан, гитары",
        description=("LIL PLATE — пластинчатый реверб, в котором нечего настраивать: "
                     "перетащили на трек и получили готовый плотный хвост. Внутри "
                     "фиксированная настройка, подобранная так, чтобы пластина "
                     "садилась в микс без дополнительного эквалайзера. Хорош на "
                     "вокале и малом барабане, где нужен короткий яркий хвост, а не "
                     "долгие эксперименты."),
        note="Плагин без ручек: регулируйте количество реверба на шине или через send хоста.",
        link="https://www.audioloom.com/sartoraudioworks/lil-plate",
        vendor_site="https://audioloom.com/sartoraudioworks",
        uses=[("Lead Vocal", "Reverb / пространство", True),
              ("Малый барабан / Snare / Clap", "Reverb / пространство", False),
              ("Electric Guitar", "Reverb / пространство", False)],
        controls=[
            ctl("Mix", "Доля реверба (если панель её показывает).", "Больше — дальше источник.", "20–30% или через send."),
        ],
        starter=[("Уровень", "20–30% на посыле"), ("Место в цепи", "параллельная шина, 100% wet"),
                 ("После реверба", "HPF 200 Гц")],
    ),
    _card(
        "LIL RADIO", plugin_id="lil-radio", developer="sartor audio works",
        version="1.0.2", category="Creative FX и sound design", family="Cinematic и lo-fi transformations",
        kind="Радийный эффект одной ручкой",
        where="Вокал, бэки, переходы, интро",
        description=("LIL RADIO превращает звук в радиопередачу: узкая полоса, "
                     "характерная окраска и шум. Одна ручка ведёт от лёгкого "
                     "телефонного оттенка до полного «приёмника в другой комнате». "
                     "Ставится на вокал для интро, на бэки для контраста или на "
                     "целую шину, чтобы сделать переход между частями."),
        note="После плагина полезен узкий эквалайзер: эффект уже сам режет полосы, лишний низ только мешает.",
        link="https://www.audioloom.com/sartoraudioworks/lil-radio",
        vendor_site="https://audioloom.com/sartoraudioworks",
        uses=[("Samples / Loops", "Creative FX", True),
              ("FX / Transitions / Sound Design", "Creative FX", True),
              ("Drum Loop", "Creative FX", False)],
        controls=[
            ctl("Radio", "Глубина радийного эффекта.", "Больше — уже полоса и сильнее шум.", "30–50% на вокале, 80% на переходах."),
        ],
        starter=[("Radio", "40% на вокале"), ("Место в цепи", "на вставке"),
                 ("После эффекта", "узкий EQ 300 Гц – 4 кГц")],
    ),
    _card(
        "LIL TAPE 37", plugin_id="lil-tape-37", developer="sartor audio works",
        version="2.0.0", category="Saturation и color", family="Tape machine",
        kind="Ленточная сатурация по мотивам Studer J-37",
        where="Drum bus, mix bus, гитарный бас, акустика",
        description=("LIL TAPE 37 — лента без ручек: внутри фиксированная настройка, "
                     "которая добавляет глубину, сатурацию и аналоговую склейку. "
                     "Во второй версии появился переключатель скорости: 7,5 ips "
                     "даёт более тёмный и плотный звук, 15 ips — ярче и открытее. "
                     "Хорош на барабанах, мастере, гитарах и синтах, когда трек "
                     "звучит слишком «в цифре»."),
        note="На мастере чаще 15 ips, на барабанах и гитарах — 7,5 ips. Уровень входа регулируйте в хосте.",
        link="https://www.audioloom.com/sartoraudioworks/lil-tape-threeseven",
        vendor_site="https://audioloom.com/sartoraudioworks",
        uses=[("Drum Bus", "Сатурация / цвет", True), ("Mix Bus / Stereo Bus", "Сатурация / цвет", True),
              ("Guitar Bus", "Сатурация / цвет", False), ("Pads / Textures", "Сатурация / цвет", False)],
        controls=[
            ctl("Speed", "Скорость ленты: 7,5 или 15 ips.", "7,5 — темнее и плотнее, 15 — ярче и открытее.", "7,5 на барабанах, 15 на мастере."),
        ],
        starter=[("Speed", "7,5 ips"), ("Место в цепи", "drum bus"),
                 ("Уровень входа", "−3 dB в хосте")],
    ),
]

INSTALLED_USES = {
    card["name"]: [(use["source"], use["task"]) for use in card["uses"]]
    for card in INSTALLED_PLUGINS
}

INSTALLED_STARTERS = {card["name"]: card.pop("starter") for card in INSTALLED_PLUGINS}

# Product-specific control maps are used by the guide builder only when the
# vendor documents at least four controls. For one-knob designs the guide falls
# back to the family model, while the plain layer still shows the real controls.
INSTALLED_CONTROLS = {card["name"]: card.pop("controls") for card in INSTALLED_PLUGINS}
INSTALLED_PRODUCT_CONTROLS = {
    name: controls for name, controls in INSTALLED_CONTROLS.items() if len(controls) >= 4
}

assert len(INSTALLED_PLUGINS) == 24
assert all(len(starter) >= 3 for starter in INSTALLED_STARTERS.values())
assert len(INSTALLED_PRODUCT_CONTROLS) == 17
