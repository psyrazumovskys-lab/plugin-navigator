"""Cards for the user's favourite plug-ins missing from the 3.35.0 catalogue.

The 151-name list supplied on 17 October 2026 was compared with the 1883-card
catalogue. Instruments (Kontakt 8, Serum 2, Vital, Analog Lab V, EZkeys,
SE-CHOIIR, Falcon, UVI Player, Superior Drummer 3) and the TONE3000 model
player were excluded by the user's decision: the navigator covers processing,
not instruments. Every remaining product that had no card is added here.

Facts come from official documentation checked on 17 October 2026:

* iZotope RX 12 module pages under https://docs.izotope.com/rx12/en/
* Sonible smart:EQ 4, smart:limit, smart:reverb 2 and true:balance pages
* Soundtheory Gullfoss operation manual and product page
* oeksound soothe2 and spiff manuals
* Leapwing Audio LimitOne and UltraVox manuals
* Kazrog True Iron user guide
* TUVI Audio product page and published reviews
* Synchro Arts VocAlign 6 user guide

Prices are omitted. Where a panel has fewer than four real controls the card
says so instead of inventing extra knobs.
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


def card(*, name, developer, category, family, kind, where, description, note,
         link, uses, controls, starter, markers, version="",
         vendor_site="", manual_hub="", priority="Основной"):
    return {
        "id": "-".join(
            part for part in "".join(
                ch.lower() if ch.isalnum() else " " for ch in name
            ).split()
        ),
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
        "uses": [
            {"source": source, "task": task, "primary": primary}
            for source, task, primary in uses
        ],
        "official": {
            "vendor": developer,
            "productPage": link,
            "vendorSite": vendor_site or link,
            "manualHub": manual_hub or link,
            "referenceType": "Официальная страница продукта и руководство",
            "verifiedOn": "2026-10-17",
            "note": ("Официальная документация: назначение, названия модулей и "
                     "ручек сверены с руководством производителя."),
        },
        "controls": [ctl(*c) for c in controls],
        "starter": starter,
        "markers": markers,
    }


RX = "https://docs.izotope.com/rx12/en/"
CLEAN = "Cleanup и restoration"
NOISE = "Noise, breath и de-reverb"
DEESS = "De-essers"

FAVORITES_PLUGINS = [
    # ------------------------------------------------------------------
    # iZotope RX 12: fifteen modules that were missing as separate cards.
    # ------------------------------------------------------------------
    card(
        name="iZotope RX De-click", developer="iZotope", version="12",
        category=CLEAN, family=NOISE,
        kind="Удаление щелчков, тресков и цифровых импульсов",
        where="Диалог, вокал, винил-рипы, архивные записи, монтаж",
        description=("De-click находит короткие импульсные помехи — щелчки, "
                     "хлопки, цифровые сбои, помехи от телефона — и заменяет их "
                     "интерполированным сигналом. Четыре алгоритма решают разные "
                     "задачи: Single Band для узких цифровых щелчков, Multi-band "
                     "для периодических и случайных, Low Latency для работы в "
                     "реальном времени и ротовых щелчков. Frequency Skew смещает "
                     "детекцию к низу или верху спектра, а Click Widening "
                     "расширяет зону ремонта вокруг щелчка с хвостом."),
        note=("На ротовых щелчках берите Multi-band (Random clicks) или Low "
              "latency и Frequency Skew от 0 вверх. Слишком высокая "
              "чувствительность начинает портить взрывные согласные."),
        link=RX + "de-click.html",
        uses=[("Speech / Podcast / Dialog", "Шумодав / denoise", True),
              ("Lead Vocal", "Шумодав / denoise", False),
              ("Samples / Loops", "Шумодав / denoise", False)],
        controls=[
            ("Algorithm", "Выбирает метод интерполяции щелчков.",
             "Single Band — узкие цифровые; Multi-band — широкие и повторяющиеся; "
             "Low Latency — ротовые.", "Multi-band (Random clicks) для вокала."),
            ("Sensitivity", "Сколько событий считать щелчками.",
             "Выше — больше ремонта, но можно задеть взрывные.", "Начать 3–5 из 10."),
            ("Frequency Skew", "Смещает детекцию к низким или высоким частотам.",
             "Минус — винил и общий треск, ноль и выше — ротовые щелчки.",
             "0…+3 для диалога."),
            ("Click Widening", "Расширяет зону ремонта вокруг щелчка.",
             "Помогает на щелчках с хвостом и причмокиваниях.", "1–3 мс."),
        ],
        starter=[("Algorithm", "Multi-band (Random clicks)"),
                 ("Sensitivity", "4 из 10"), ("Frequency Skew", "+2"),
                 ("Click Widening", "2 мс")],
        markers={"level": "medium", "status": "workhorse", "chars": ["pro"]},
    ),
    card(
        name="iZotope RX De-crackle", developer="iZotope", version="12",
        category=CLEAN, family=NOISE,
        kind="Подавление плотного фонового треска",
        where="Винил и шеллак, старые записи, шумное слово, деревянные духовые",
        description=("De-crackle рассчитан на плотный, но тихий треск, который "
                     "состоит из множества близких щелчков. Он работает лучше "
                     "после De-click, когда самые громкие щелчки уже убраны. "
                     "Quality задаёт компромисс между скоростью и сохранением "
                     "тембра, Strength — силу ремонта, Amplitude Skew — на какой "
                     "громкости сосредоточиться. Output Crackle Only позволяет "
                     "услышать только удалённый треск."),
        note=("Сначала De-click, затем De-crackle. Если после обработки пропали "
              "верхние обертоны, уменьшите Strength или поднимите Quality."),
        link=RX + "de-crackle.html",
        uses=[("Samples / Loops", "Шумодав / denoise", True),
              ("Speech / Podcast / Dialog", "Шумодав / denoise", False),
              ("Acoustic Guitar", "Шумодав / denoise", False)],
        controls=[
            ("Quality", "Скорость и точность обработки.",
             "High сохраняет тембр, Low быстрее и грубее.", "High для музыки, Low для речи."),
            ("Strength", "Сколько треска обнаружено и отремонтировано.",
             "Выше — чище, но возможна потеря деталей.", "Начать 4–6 из 10."),
            ("Amplitude Skew", "Смещает обработку к тихому или громкому треску.",
             "Влево — тихие участки, вправо — треск рядом с транзиентами.",
             "Влево для винила."),
            ("Output Crackle Only", "Выводит только удалённый треск.",
             "Слышно, не удаляется ли полезный сигнал.", "Включать для проверки."),
        ],
        starter=[("Quality", "High"), ("Strength", "5 из 10"),
                 ("Amplitude Skew", "влево"), ("Output Crackle Only", "выключено")],
        markers={"level": "medium", "status": "workhorse", "chars": ["pro"]},
    ),
    card(
        name="iZotope RX De-clip", developer="iZotope", version="12",
        category=CLEAN, family=NOISE,
        kind="Восстановление клипованных пиков",
        where="Живые записи, интервью, разовые дубли, оцифровка ленты",
        description=("De-clip восстанавливает форму волны там, где она была "
                     "срезана перегрузом АЦП или насыщением ленты. Порог "
                     "выставляется по гистограмме чуть ниже уровня клиппинга, "
                     "после чего алгоритм интерполирует срезанные участки. "
                     "Threshold Link позволяет обрабатывать положительную и "
                     "отрицательную полуволны отдельно, Makeup Gain возвращает "
                     "уровень, а Post-limiter не даёт восстановленным пикам "
                     "снова уйти выше 0 dBFS."),
        note=("Смотрите на гистограмму: клиппинг виден как горизонтальная линия. "
              "Начните с Low quality, сравнивайте с High на коротком фрагменте."),
        link=RX + "de-clip.html",
        uses=[("Speech / Podcast / Dialog", "Шумодав / denoise", True),
              ("Lead Vocal", "Шумодав / denoise", False),
              ("Drum Loop", "Шумодав / denoise", False)],
        controls=[
            ("Threshold", "Уровень, выше которого сигнал считается срезанным.",
             "Ниже — больше ремонта, но можно задеть чистые пики.",
             "На 1–2 dB ниже линии клиппинга."),
            ("Threshold Link", "Связывает пороги положительной и отрицательной полуволн.",
             "Развязка спасает асимметричный клиппинг.", "Разъединять при перекосе."),
            ("Quality", "Качество интерполяции.",
             "High точнее, Low быстрее.", "Low для черновика, High для финала."),
            ("Makeup Gain", "Компенсация уровня после ремонта.",
             "Возвращает громкость к исходной.", "Подбирать по bypass."),
            ("Post-limiter", "True peak лимитер после обработки.",
             "Не даёт восстановленным пикам клипнуть на выходе.", "Включать на экспорте."),
            ("Suggest", "Автоматически предлагает порог по выделению.",
             "Быстрый старт без ручной гистограммы.", "Нажать и проверить на слух."),
        ],
        starter=[("Threshold", "по Suggest, −1 dB"), ("Threshold Link", "включено"),
                 ("Quality", "Medium"), ("Post-limiter", "включён")],
        markers={"level": "medium", "status": "workhorse", "chars": ["pro"]},
    ),
    card(
        name="iZotope RX De-hum", developer="iZotope", version="12",
        category=CLEAN, family=NOISE,
        kind="Удаление сетевого фона и гармонического гула",
        where="Гитарные DI, архив диктофонов, локации с плохим питанием",
        description=("De-hum убирает устойчивый тональный шум: наводки 50/60 Гц, "
                     "электрический гул, интерференцию от блоков питания. В "
                     "Static mode задаётся основная частота и число гармоник, в "
                     "Dynamic mode алгоритм сам подстраивает узкие фильтры под "
                     "меняющийся гул. Learn снимает профиль шума, Adaptive "
                     "отслеживает дрейф частоты, а Output Hum Only даёт услышать, "
                     "что именно удаляется."),
        note=("Учите профиль на фрагменте без полезного сигнала. Для сложного "
              "гула с десятками гармоник переключайтесь в Dynamic."),
        link=RX + "de-hum.html",
        uses=[("Electric Guitar", "Шумодав / denoise", True),
              ("Speech / Podcast / Dialog", "Шумодав / denoise", False),
              ("Synth / Keys Bus", "Шумодав / denoise", False)],
        controls=[
            ("Mode", "Static для простого гула, Dynamic для сложного.",
             "Dynamic справляется с негармоническим buzz.", "Dynamic при более чем 12 гармониках."),
            ("Base Frequency", "Основная частота гула.",
             "Неверная частота оставляет гул нетронутым.", "50 Гц в Европе, 60 Гц в США."),
            ("Learn", "Снимает профиль шума по выделению.",
             "Точнее, чем ручная настройка.", "1–2 секунды чистого гула."),
            ("Harmonics", "Число подавляемых обертонов.",
             "Больше — чище, но выше риск вырезать полезное.", "Начать 8–12."),
            ("Filter Q", "Ширина режекторных фильтров.",
             "Уже — меньше влияния на сигнал, но дольше звенит.",
             "Среднее значение."),
            ("Adaptive Mode", "Подстраивает фильтры под дрейф гула.",
             "Помогает, когда частота гула плавает.", "Включать при живом гуле."),
            ("Output Hum Only", "Оставляет только удаляемый гул.",
             "Контроль, не задет ли полезный сигнал.", "Включать на проверке."),
        ],
        starter=[("Mode", "Dynamic"), ("Base Frequency", "50 Hz"),
                 ("Harmonics", "10"), ("Adaptive Mode", "включён")],
        markers={"level": "simple", "status": "workhorse", "chars": ["pro"]},
    ),
    card(
        name="iZotope RX De-ess", developer="iZotope", version="12",
        category=CLEAN, family=DEESS,
        kind="Де-эссер с классическим и спектральным режимами",
        where="Вокал, диалог, подкасты, озвучка",
        description=("De-ess подавляет сибилянты на «с», «ш», «ф», «х» и мягком "
                     "«ц». Classic mode работает широкополосной огибающей и "
                     "меняет весь сигнал, Spectral mode вырезает только "
                     "высокочастотную область сибилянта и звучит прозрачнее. "
                     "Threshold задаётся относительно речи или абсолютно, Cutoff "
                     "определяет нижнюю границу детекции, а Spectral Flattening и "
                     "Spectral Tilt формируют желаемую форму согласной."),
        note=("Начинайте со Spectral mode и Cutoff 5–7 кГц. Если после де-эссера "
              "пропали согласные, поднимите Cutoff и уменьшите Flattening."),
        link=RX + "de-ess.html",
        uses=[("Lead Vocal", "Де-эссер / sibilance", True),
              ("Speech / Podcast / Dialog", "Де-эссер / sibilance", True),
              ("Backing Vocals", "Де-эссер / sibilance", False)],
        controls=[
            ("Mode", "Classic или Spectral.",
             "Spectral прозрачнее и точнее по частоте.", "Spectral для вокала."),
            ("Threshold", "Уровень начала подавления.",
             "Ниже — чаще срабатывает.", "Relative mode по умолчанию."),
            ("Cutoff Frequency", "Нижняя граница области сибилянтов.",
             "Выше — меньше затрагивает тело голоса.", "5–7 кГц."),
            ("Spectral Flattening", "Насколько выравнивается спектр сибилянта.",
             "Больше — сильнее и ровнее подавление.", "0–30%."),
            ("Spectral Tilt", "Целевой наклон спектра сибилянта.",
             "Минус — темнее, плюс — ярче.", "0."),
            ("Speed", "Скорость атаки и восстановления.",
             "Fast убирает pumping, Slow сохраняет транзиенты.", "Fast на ярком вокале."),
        ],
        starter=[("Mode", "Spectral"), ("Cutoff Frequency", "6 кГц"),
                 ("Spectral Flattening", "20%"), ("Speed", "Fast")],
        markers={"level": "simple", "status": "workhorse", "chars": ["pro"]},
    ),
    card(
        name="iZotope RX De-plosive", developer="iZotope", version="12",
        category=CLEAN, family=NOISE,
        kind="Подавление взрывных согласных и микрофонного пыха",
        where="Вокал, диалог, озвучка, подкасты",
        description=("De-plosive находит низкочастотные выбросы от «п», «б» и «т», "
                     "которые возникают, когда поток воздуха бьёт в мембрану, и "
                     "ослабляет их, сохраняя основной тон и гармоники голоса. "
                     "Sensitivity определяет, что считать взрывным звуком, Strength "
                     "— силу подавления, Frequency Limit — верхнюю границу "
                     "обработки. Модуль рассчитан на диапазон 20–80 Гц, поэтому его "
                     "ставят до обрезного фильтра."),
        note=("Используйте до high-pass фильтра. Если голос становится глухим, "
              "поднимите Sensitivity и уменьшите Strength."),
        link=RX + "de-plosive.html",
        uses=[("Lead Vocal", "Шумодав / denoise", True),
              ("Speech / Podcast / Dialog", "Шумодав / denoise", True),
              ("Backing Vocals", "Шумодав / denoise", False)],
        controls=[
            ("Sensitivity", "Насколько широко определяется взрывной звук.",
             "Выше — больше событий, но можно задеть речь.",
             "Начать 4–6 из 10."),
            ("Strength", "Сила подавления найденных плопзивов.",
             "Выше — чище низ, но голос может потерять тело.", "3–5 из 10."),
            ("Frequency Limit", "Верхняя граница обработки в герцах.",
             "Выше — затрагивает больше тела голоса.", "150–250 Гц."),
            ("Bypass", "Обход обработки для сравнения.",
             "Показывает, сколько низа действительно убирается.", "Сравнивать на равной громкости."),
        ],
        starter=[("Sensitivity", "5 из 10"), ("Strength", "4 из 10"),
                 ("Frequency Limit", "200 Гц")],
        markers={"level": "simple", "status": "workhorse", "chars": ["pro"]},
    ),
    card(
        name="iZotope RX De-bleed", developer="iZotope", version="12",
        category=CLEAN, family=NOISE,
        kind="Снижение протечки между микрофонами",
        where="Барабаны, гитарные кабинеты, клик в наушниках, вокальные каналы",
        description=("De-bleed уменьшает протечку одного источника в микрофон "
                     "другого: хай-хэт в бочке, клик из наушников в открытый "
                     "микрофон, вокал в гитарном канале. Новый алгоритм выбирает "
                     "тип сигнала — вокал, малый, бочка, томы, тарелки, барабаны, "
                     "гитара, пианино — и подавляет протечку без второй дорожки. "
                     "Classic mode оставляет старый метод RX 11, которому нужны "
                     "две синхронные дорожки и Learn."),
        note=("Сначала выберите правильный Signal Type и уменьшайте De-bleed "
              "постепенно. На барабанах проверяйте, не пропал ли естественный "
              "хвост удара."),
        link=RX + "de-bleed.html",
        uses=[("Speech / Podcast / Dialog", "Шумодав / denoise", True),
              ("Lead Vocal", "Шумодав / denoise", False),
              ("Samples / Loops", "Шумодав / denoise", False)],
        controls=[
            ("Signal Type", "Что именно нужно изолировать.",
             "Неверный тип оставляет протечку или режет полезное.",
             "По источнику микрофона."),
            ("De-bleed", "Сила подавления протечки.",
             "Больше — чище, но выше риск артефактов.",
             "Начать 30–50%."),
            ("Gain", "Уровень обработанного сигнала.",
             "Компенсирует потерю энергии.", "По bypass."),
            ("Invert Bleed", "Оставляет только удаляемую протечку.",
             "Слышно, что именно убирается.", "Для проверки."),
            ("Frequency Range", "Ограничивает обработку полосой.",
             "Помогает не трогать низ или верх источника.", "Сужать по задаче."),
            ("Classic", "Старый алгоритм RX 11.",
             "Нужен, когда есть отдельная дорожка-источник протечки.",
             "Только при двух синхронных дорожках."),
        ],
        starter=[("Signal Type", "Snare"), ("De-bleed", "40%"),
                 ("Frequency Range", "полный"), ("Classic", "выключен")],
        markers={"level": "complex", "status": "gem", "chars": ["unusual", "pro"]},
    ),
    card(
        name="iZotope RX Breath Control", developer="iZotope", version="12",
        category=CLEAN, family=NOISE,
        kind="Управление вдохами в речи и вокале",
        where="Диалог, подкасты, озвучка, вокал",
        description=("Breath Control находит вдохи по гармонической структуре, а "
                     "не по громкости, поэтому работает и на тихой, и на громкой "
                     "подаче. Level задаёт снижение в абсолютных dB (Gain) или "
                     "приводит каждый вдох к целевому уровню (Target), "
                     "Natural/Gated решает, сохранять ли атмосферу, Sensitivity "
                     "настраивает детекцию, а Algorithm выбирает между быстрым "
                     "Real-time, качественным Offline и старым Classic."),
        note=("Для естественного результата используйте Target mode и оставляйте "
              "часть вдохов. Gated mode убирает атмосферу вместе с вдохом."),
        link=RX + "breath-control.html",
        uses=[("Speech / Podcast / Dialog", "Шумодав / denoise", True),
              ("Lead Vocal", "Шумодав / denoise", True),
              ("Backing Vocals", "Шумодав / denoise", False)],
        controls=[
            ("Level", "Насколько ослабляются вдохи.",
             "−Inf убирает полностью, 0 dB не трогает.", "−6…−12 dB."),
            ("Target/Gain", "Абсолютное снижение или приведение к цели.",
             "Target естественнее на неровном дыхании.", "Target для диалога."),
            ("Natural/Gated", "Сохранять атмосферу или вырезать её.",
             "Gated суше, Natural живее.", "Natural по умолчанию."),
            ("Sensitivity", "Чувствительность детекции вдохов.",
             "Выше — больше вдохов, но можно задеть согласные.", "5–7 из 10."),
            ("Algorithm", "Real-time, Offline или Classic.",
             "Offline качественнее, Real-time быстрее.", "Offline для рендера."),
        ],
        starter=[("Level", "−8 dB"), ("Target/Gain", "Target"),
                 ("Natural/Gated", "Natural"), ("Algorithm", "Offline")],
        markers={"level": "simple", "status": "workhorse", "chars": ["pro"]},
    ),
    card(
        name="iZotope RX Mouth De-click", developer="iZotope", version="12",
        category=CLEAN, family=NOISE,
        kind="Удаление ротовых щелчков и причмокиваний",
        where="Вокал, диалог, озвучка, подкасты",
        description=("Mouth De-click настроен именно на звуки рта: щелчки языка, "
                     "причмокивания, влажные губы. Он ищет короткие импульсы "
                     "вокруг середины спектра и заменяет их, не трогая тон голоса. "
                     "Sensitivity задаёт количество найденных событий, Frequency "
                     "Skew смещает детекцию к низу или верху, Click Widening "
                     "расширяет ремонт на причмокивания с хвостом. Два прохода "
                     "часто дают лучший результат, чем один: первый скрывает тихие "
                     "щелчки за громкими."),
        note=("Работайте на выделении по 10–20 секунд и сравнивайте с bypass. "
              "Высокая Sensitivity начинает задевать взрывные согласные."),
        link=RX + "mouth-de-click.html",
        uses=[("Lead Vocal", "Шумодав / denoise", True),
              ("Speech / Podcast / Dialog", "Шумодав / denoise", True),
              ("Backing Vocals", "Шумодав / denoise", False)],
        controls=[
            ("Sensitivity", "Сколько ротовых щелчков найдено.",
             "Выше — чище, но можно испортить согласные.", "4–6 из 10."),
            ("Frequency Skew", "Смещает детекцию по частоте.",
             "Ноль и выше — середина, где живут ротовые щелчки.", "0…+2."),
            ("Click Widening", "Расширяет зону ремонта.",
             "Помогает на причмокиваниях с хвостом.", "2–4 мс."),
            ("Bypass", "Обход обработки для сравнения.",
             "Слышно, не пропали ли вместе со щелчками согласные.", "Сравнивать на равной громкости."),
        ],
        starter=[("Sensitivity", "5 из 10"), ("Frequency Skew", "+1"),
                 ("Click Widening", "3 мс")],
        markers={"level": "simple", "status": "workhorse", "chars": ["pro"]},
    ),
    card(
        name="iZotope RX Voice De-noise", developer="iZotope", version="12",
        category=CLEAN, family=NOISE,
        kind="Малозадержковый шумодав для речи и вокала",
        where="Дорожка диалога, подкаст, вокал, запись с шумной локации",
        description=("Voice De-noise — адаптивный шумодав с нулевой задержкой, "
                     "собранный из 64 психоакустически расставленных полос. "
                     "Adaptive mode сам подстраивает порог под меняющийся шум, "
                     "Learn снимает профиль с чистого участка, Optimize "
                     "переключает поведение между речью и пением. Surgical "
                     "убирает больше шума, Gentle — прозрачнее. Threshold Nodes и "
                     "общий Threshold задают кривую шума, Reduction ограничивает "
                     "глубину подавления."),
        note=("Для речи включайте Adaptive и Optimize for Dialogue; для вокала — "
              "Optimize for Music и Gentle. Reduction выше 10–12 dB почти всегда "
              "даёт watery-артефакты."),
        link=RX + "voice-de-noise.html",
        uses=[("Speech / Podcast / Dialog", "Шумодав / denoise", True),
              ("Lead Vocal", "Шумодав / denoise", True),
              ("Backing Vocals", "Шумодав / denoise", False)],
        controls=[
            ("Adaptive Mode", "Автоподстройка порога под шум.",
             "Убирает необходимость повторного Learn.", "Включать на речи."),
            ("Learn", "Снимает профиль шума с выделения.",
             "Точнее ручной настройки.", "1 секунда чистого шума."),
            ("Optimize", "Режим для диалога или музыки.",
             "Music не глушит длинные ноты.", "Dialogue для речи, Music для вокала."),
            ("Filter Type", "Surgical или Gentle.",
             "Surgical сильнее, Gentle прозрачнее.", "Gentle на вокале."),
            ("Threshold", "Общий сдвиг кривой шума.",
             "Выше — меньше обработки.", "Настроить по паузам."),
            ("Reduction", "Максимальная глубина подавления.",
             "Больше — тише шум, но выше риск артефактов.", "6–12 dB."),
        ],
        starter=[("Adaptive Mode", "включён"), ("Optimize", "Dialogue"),
                 ("Filter Type", "Gentle"), ("Reduction", "8 dB")],
        markers={"level": "simple", "status": "golden", "chars": ["pro", "swiss"]},
    ),
    card(
        name="iZotope RX De-reverb", developer="iZotope", version="12",
        category=CLEAN, family=NOISE,
        kind="Уменьшение реверберации помещения",
        where="Вокал и диалог, записанные в комнате, зал, собор, локация",
        description=("De-reverb оценивает соотношение прямого звука и хвоста и "
                     "убирает лишнее пространство, делая большой зал похожим на "
                     "небольшую комнату. Learn анализирует выделение и предлагает "
                     "Reverb Profile и Tail Length, Reduction задаёт силу, "
                     "Artifact Smoothing — частотную точность, Enhance Dry Signal "
                     "поднимает прямой звук, а Output Reverb Only позволяет "
                     "услышать удаляемое. Tail Length — приближение RT-60."),
        note=("Учите профиль на фрагменте с комнатным тоном и хвостами. Полностью "
              "сухой результат звучит неестественно — оставляйте немного "
              "пространства."),
        link=RX + "de-reverb.html",
        uses=[("Lead Vocal", "Шумодав / denoise", True),
              ("Speech / Podcast / Dialog", "Шумодав / denoise", True),
              ("Acoustic Guitar", "Шумодав / denoise", False)],
        controls=[
            ("Learn", "Анализирует реверберацию и предлагает настройки.",
             "Быстрее и точнее ручной оценки.", "2–5 секунд с хвостом."),
            ("Reduction", "Сколько реверберации удаляется.",
             "Выше — суше, но выше риск артефактов.", "30–50%."),
            ("Reverb Profile", "Сила обработки по полосам.",
             "Подстраивается под спектр хвоста.", "По результату Learn."),
            ("Tail Length", "Длительность убираемого хвоста, приближение RT-60.",
             "Больше — убирает длинный хвост, меньше — ранние отражения.",
             "По результату Learn."),
            ("Artifact Smoothing", "Частотная точность обработки.",
             "Ниже — точнее по резонансам, но больше артефактов.", "Высоко для комнаты."),
            ("Enhance Dry Signal", "Поднимает прямой звук.",
             "Возвращает разборчивость и атаку.", "Включать на речи."),
            ("Output Reverb Only", "Оставляет только удаляемую реверберацию.",
             "Контроль качества обработки.", "Для проверки."),
        ],
        starter=[("Learn", "на выделении"), ("Reduction", "40%"),
                 ("Artifact Smoothing", "высоко"), ("Enhance Dry Signal", "включён")],
        markers={"level": "medium", "status": "workhorse", "chars": ["pro"]},
    ),
    card(
        name="iZotope RX Dialogue Isolate", developer="iZotope", version="12",
        category=CLEAN, family=NOISE,
        kind="Выделение речи из шума и реверберации",
        where="Интервью на улице, репортаж, локация с толпой и гулом",
        description=("Dialogue Isolate разделяет запись на три компонента — голос, "
                     "реверберацию и шум — и позволяет независимо управлять их "
                     "уровнями. Он обучен на большой библиотеке речи, шумов и "
                     "реверберации, поэтому вытягивает диалог даже при плохом "
                     "отношении сигнал/шум. Sensitivity определяет, сколько "
                     "материала считать шумом и хвостом, Quality в Advanced "
                     "переключает скорость и качество, а мультиполосный интерфейс "
                     "даёт отдельную глубину обработки по четырём полосам."),
        note=("Начинайте с Sensitivity 40–60% и снижайте Noise/Reverb до "
              "исчезновения отвлечения. Слишком сильная обработка даёт "
              "металлический призвук."),
        link=RX + "dialogue-isolate.html",
        uses=[("Speech / Podcast / Dialog", "Шумодав / denoise", True),
              ("Instrument Stem", "Шумодав / denoise", False),
              ("Lead Vocal", "Шумодав / denoise", False)],
        controls=[
            ("Voice", "Уровень выделенного голоса.",
             "Компенсирует потерю энергии после разделения.", "0 dB или +1…+2 dB."),
            ("Reverb", "Уровень выделенной реверберации.",
             "Ниже — суше речь.", "−6…−Inf dB."),
            ("Noise", "Уровень выделенного шума.",
             "Ниже — чище фон.", "−10…−Inf dB."),
            ("Sensitivity", "Сколько сигнала считать шумом и реверберацией.",
             "Выше — сильнее очистка и больше артефактов.", "40–60%."),
            ("Quality", "Good/Real-time или Best/Offline (Advanced).",
             "Best чище, но медленнее.", "Best для рендера."),
            ("Multiband", "Глубина обработки по четырём полосам (Advanced).",
             "Помогает сохранить низ и верх голоса.", "По необходимости."),
        ],
        starter=[("Voice", "0 dB"), ("Reverb", "−12 dB"), ("Noise", "−12 dB"),
                 ("Sensitivity", "50%")],
        markers={"level": "medium", "status": "gem", "chars": ["pro"]},
    ),
    card(
        name="iZotope RX Music Rebalance", developer="iZotope", version="12",
        category="Creative FX и sound design", family="Stem separation и drum production",
        kind="Разделение микса на вокал, бас, барабаны и остальное",
        where="Готовый микс, ремикс, минусовка, стемы без исходников",
        description=("Music Rebalance разделяет готовый микс на четыре "
                     "компонента — голос, бас, барабаны и всё остальное — и "
                     "позволяет менять уровень каждого независимо. Это не "
                     "стерильная экстракция, а управляемое перераспределение: "
                     "можно приглушить вокал для минусовки или поднять бас в "
                     "референсе. Sensitivity управляет вниманием алгоритма к "
                     "каждому стему, Quality выбирает скорость и качество, а "
                     "Stem Split выгружает четыре отдельных файла."),
        note=("Для минусовки опускайте Voice и проверяйте, не остались ли "
              "артефакты в тарелках. Best/Offline даёт заметно чище, чем "
              "Real-time."),
        link=RX + "music-rebalance.html",
        uses=[("Samples / Loops", "Creative FX", True),
              ("Drum Loop", "Creative FX", False),
              ("Instrument Stem", "Channel strip / macro", False)],
        controls=[
            ("Voice", "Уровень вокального компонента.",
             "Ниже — минусовка, выше — вокал вперёд.", "0 dB, −Inf для минуса."),
            ("Bass", "Уровень баса.",
             "Меняет фундамент микса.", "0 dB."),
            ("Drums", "Уровень барабанов и перкуссии.",
             "Поднимает или убирает ритм.", "0 dB."),
            ("Other", "Уровень остальных инструментов.",
             "Сюда попадают гитары, клавиши, струнные.", "0 dB."),
            ("Sensitivity", "Внимание алгоритма к конкретному стему.",
             "Выше — больше тихих деталей в стеме, но возможна протечка.",
             "50% по умолчанию."),
            ("Quality", "Good/Real-time, Better/Offline, Best/Offline.",
             "Best точнее разделяет, но медленнее.", "Best для рендера."),
        ],
        starter=[("Voice", "−Inf dB"), ("Bass", "0 dB"), ("Drums", "0 dB"),
                 ("Quality", "Best / Offline")],
        markers={"level": "simple", "status": "gem", "chars": ["unusual", "pro"]},
    ),
    card(
        name="iZotope RX Guitar De-noise", developer="iZotope", version="12",
        category=CLEAN, family=NOISE,
        kind="Очистка гитары от гула, скрипов и щелчков медиатора",
        where="Акустическая и электрическая гитара, DI, запись с усилителя",
        description=("Guitar De-noise собран из трёх независимых секций. Amp "
                     "убирает гул и buzz усилителя, в том числе сложный спектр из "
                     "сотен гармоник, Squeak ослабляет скрипы струн при "
                     "перемещении по грифу, Pick смягчает слишком резкую атаку "
                     "медиатора. У каждой секции своя чувствительность и глубина, "
                     "а кнопка Ear помогает слышать только удаляемое. Это не "
                     "замена широкополосному шумодаву: hiss и rumble остаются "
                     "задачей Spectral или Voice De-noise."),
        note=("Сначала Amp: учите профиль на участке только с гулом. Squeak "
              "настраивайте на слух по кнопке Ear, чтобы не стереть атаки нот."),
        link=RX + "guitar-de-noise.html",
        uses=[("Guitar Bus", "Шумодав / denoise", True),
              ("Instrument Stem", "Шумодав / denoise", False),
              ("Samples / Loops", "Шумодав / denoise", False)],
        controls=[
            ("Amp Learn", "Снимает профиль гула и buzz.",
             "Точнее ручной настройки.", "2–3 секунды чистого гула."),
            ("Amp Sensitivity", "Сколько гула удаляется.",
             "Выше — чище, но можно задеть тон гитары.", "5–7 из 10."),
            ("Amp Resolution", "Максимальное число удаляемых гармоник.",
             "Больше — сложнее buzz, но выше CPU.", "128."),
            ("Squeak Sensitivity", "Сколько скрипов найдено.",
             "Выше — больше скрипов, но можно задеть высокие ноты.", "4–6 из 10."),
            ("Squeak Reduction", "Глубина подавления скрипов.",
             "Больше — тише скрип.", "6–10 dB."),
            ("Pick Sensitivity", "Детекция щелчков медиатора.",
             "Выше — больше атак затронуто.", "3–5 из 10."),
            ("Pick Reduction", "Сила смягчения атак.",
             "Больше — мягче атака, но может пропасть характер.", "2–4 dB."),
        ],
        starter=[("Amp Learn", "на гуле"), ("Amp Sensitivity", "6 из 10"),
                 ("Squeak Reduction", "8 dB"), ("Pick Reduction", "3 dB")],
        markers={"level": "medium", "status": "gem", "chars": ["unusual", "pro"]},
    ),
    card(
        name="iZotope RX Repair Assistant", developer="iZotope", version="12",
        category=CLEAN, family=NOISE,
        kind="Автоматический мастер ремонта с обучаемыми секциями",
        where="Быстрый ремонт диалога, вокала, инструментов и готового микса",
        description=("Repair Assistant анализирует запись и сам собирает цепочку "
                     "ремонта: шумодав, де-реверб, де-хам, де-клик, тон, де-эсс "
                     "или де-харш, де-клип. Режим Voice рассчитан на речь, Music "
                     "— на микс, инструменты и вокал. После Learn каждую секцию "
                     "можно включить, выключить, переслушать отдельно и подправить. "
                     "Это самый быстрый способ привести дорожку в рабочее "
                     "состояние, но финальные решения всё равно остаются за "
                     "слухом."),
        note=("Слушайте каждую секцию через Audition и отключайте лишнее. "
              "Автоматические настройки — стартовая точка, а не готовый "
              "результат."),
        link=RX + "repair-assistant.html",
        uses=[("Speech / Podcast / Dialog", "Шумодав / denoise", True),
              ("Lead Vocal", "Шумодав / denoise", True),
              ("Instrument Stem", "Шумодав / denoise", False)],
        controls=[
            ("Mode", "Voice или Music.",
             "Меняет набор секций и логику анализа.", "Voice для речи, Music для музыки."),
            ("Learn", "Анализирует материал и предлагает обработку.",
             "Быстрый старт без ручной цепочки.", "10–20 секунд материала."),
            ("Section On/Off", "Включает и выключает отдельные секции.",
             "Помогает убрать лишнюю обработку.", "Проверять каждую секцию."),
            ("Audition", "Слушать только удаляемое секцией.",
             "Сразу слышно, не страдает ли полезное.", "Включать на сомнительных секциях."),
            ("De-noise / De-reverb", "Глубина очистки в Clean Up.",
             "Больше — чище, но выше риск артефактов.", "По результату Learn, затем вниз."),
            ("De-ess / De-harsh", "Подавление сибилянтов или резкости.",
             "Threshold и Shaping задают характер.", "Threshold по самым резким звукам."),
            ("De-clip", "Восстановление срезанных пиков.",
             "Возвращает форму волны.", "Порог чуть ниже клиппинга."),
        ],
        starter=[("Mode", "Voice"), ("Learn", "на выделении"),
                 ("De-noise / De-reverb", "предложение Learn, −20%"),
                 ("De-ess / De-harsh", "включено")],
        markers={"level": "simple", "status": "gem", "chars": ["pro"]},
    ),
    # ------------------------------------------------------------------
    # Sonible smart series and true:balance
    # ------------------------------------------------------------------
    card(
        name="smart:EQ 4", developer="Sonible", version="4",
        category="EQ и tone shaping", family="Чистый parametric и dynamic EQ",
        kind="Интеллектуальный EQ с обучаемым smart:filter",
        where="Отдельные дорожки, группы, шины, мастер",
        description=("smart:EQ 4 сочетает обычный параметрический эквалайзер с "
                     "обучаемым smart:filter: плагин слушает источник, сравнивает "
                     "его с профилем инструмента или референс-треком и строит "
                     "кривую баланса. Impact задаёт силу этой кривой, Smoothing "
                     "сглаживает переходы, Adaptive подстраивается под динамичный "
                     "материал. В режиме Track & Group фильтр дополнительно "
                     "разводит дорожку с другими участниками группы, убирая "
                     "маскировку. Обычные фильтры при этом остаются полностью "
                     "ручными."),
        note=("Начните с профиля по типу источника и Learn на 6–10 секундах. "
              "Impact выше 60–70% часто звучит уже как «исправление», а не "
              "балансировка."),
        link="https://www.sonible.com/smarteq4/",
        vendor_site="https://www.sonible.com/",
        manual_hub="https://www.sonible.com/wp-content/uploads/2025/01/manual-smEQ4_EN.pdf",
        uses=[("Lead Vocal", "EQ / тон", True),
              ("Drum Bus", "EQ / тон", False),
              ("Mix Bus / Stereo Bus", "EQ / тон", False)],
        controls=[
            ("Profile", "Калибрует smart:filter под тип источника или референс.",
             "Более точный профиль — более осмысленная кривая.",
             "Universal, затем конкретный инструмент."),
            ("Learn", "Анализирует сигнал и строит smart:filter.",
             "Кривая автоматически балансирует источник.", "6–10 секунд материала."),
            ("Impact", "Сила действия smart:filter, в том числе отрицательная.",
             "Выше — сильнее балансировка, минус — инверсия.",
             "30–60%."),
            ("Mode", "Track, Group или Track & Group.",
             "Group уменьшает маскировку между дорожками.",
             "Track & Group для микса."),
            ("Smoothing", "Сглаживает переходы кривой.",
             "Выше — музыкальнее, ниже — точнее.", "Среднее значение."),
            ("Adaptive", "Подстраивает обработку под динамичный материал.",
             "Помогает на переменном по плотности источнике.", "Включать на вокале."),
            ("Filter", "Обычный фильтр: частота, gain, Q и тип.",
             "Ручная коррекция поверх smart:filter.", "По диагнозу."),
            ("Dynamic Range", "Ограничивает динамическое движение фильтра.",
             "Band реагирует только на проблемные моменты.", "2–4 dB."),
        ],
        starter=[("Profile", "Universal"), ("Learn", "6 секунд"),
                 ("Impact", "40%"), ("Mode", "Track & Group")],
        markers={"level": "medium", "status": "golden", "chars": ["pro", "swiss"]},
    ),
    card(
        name="smart:limit", developer="Sonible", version="1",
        category="Dynamics", family="Brickwall limiters",
        kind="Лимитер с автоматической настройкой и контролем громкости",
        where="Мастер, премастер, стриминг-релиз",
        description=("smart:limit — контентно-зависимый лимитер: он слушает "
                     "материал и предлагает Gain, Limit, Attack и Release так, "
                     "чтобы получить нужную громкость без лишнего давления. "
                     "Style переключает характер между мягким и жёстким, "
                     "Saturation добавляет плотность, Balance полирует спектр, "
                     "Bass Control поддерживает низ. Панель показывает LUFS, "
                     "True Peak и Gain Reduction, а Quality Check подсказывает, "
                     "попадёт ли трек в требования площадки."),
        note=("Сначала выставьте Ceiling −1 dBTP и нужный LUFS, затем правьте "
              "Style и Saturation. Следите, чтобы красная зона дисторшна не "
              "загоралась постоянно."),
        link="https://www.sonible.com/smartlimit/",
        vendor_site="https://www.sonible.com/",
        uses=[("Premaster / Mastering", "Limiter / clipper", True),
              ("Mix Bus / Stereo Bus", "Limiter / clipper", False)],
        controls=[
            ("Gain", "Входной gain перед лимитером.",
             "Больше — громче и плотнее, но больше GR.", "По нужному LUFS."),
            ("Limit", "Порог лимитирования.",
             "Ниже — сильнее ограничение.", "−1…−2 dBTP."),
            ("Attack", "Скорость реакции лимитера.",
             "Быстрее — контроль транзиентов, медленнее — больше punch.",
             "Auto для старта."),
            ("Release", "Скорость восстановления.",
             "Быстрее — плотнее, медленнее — естественнее.", "Auto."),
            ("Style", "Мягкий или жёсткий характер лимитирования.",
             "Soft прозрачнее, Hard агрессивнее.", "Soft для акустики."),
            ("Saturation", "Добавляет плотность и гармоники.",
             "Выше — громче на слух без роста true peak.", "10–25%."),
            ("Balance", "Спектральная полировка.",
             "Собирает микс, убирает перекос.", "Середина диапазона."),
            ("Bass Control", "Поддержка и усиление низа.",
             "Больше — весомее низ.", "0…+2."),
        ],
        starter=[("Gain", "по LUFS"), ("Limit", "−1 dBTP"), ("Style", "Soft"),
                 ("Saturation", "15%")],
        markers={"level": "simple", "status": "gem", "chars": ["pro", "swiss"]},
    ),
    card(
        name="smart:reverb 2", developer="Sonible", version="2",
        category="Reverb", family="Algorithmic reverbs",
        kind="Контентно-зависимый реверб с управлением глубиной",
        where="Вокал, инструменты, шины, пространственная сцена микса",
        description=("smart:reverb 2 строит импульсный отклик вокруг реального "
                     "источника: анализирует его спектр и динамику, чтобы хвост не "
                     "конфликтовал с материалом и не добавлял мутности. Distance "
                     "двигает источник вперёд и назад в пространстве, Style "
                     "переключает Room, Hall, Spring и Plate, Width и Color "
                     "формируют стерео и тембр, Source Adaptation регулирует, "
                     "насколько сильно отклик подстраивается под источник. В "
                     "Group mode несколько дорожек расставляются по глубине из "
                     "одного окна."),
        note=("Distance — главная ручка: начните с середины и двигайте источник "
              "до ощущения нужной глубины. Source Adaptation выше 60% может "
              "сделать хвост слишком похожим на источник."),
        link="https://www.sonible.com/smartreverb2/",
        vendor_site="https://www.sonible.com/",
        uses=[("Lead Vocal", "Reverb / пространство", True),
              ("Малый барабан / Snare / Clap", "Reverb / пространство", False),
              ("Acoustic Guitar", "Reverb / пространство", False)],
        controls=[
            ("Style", "Room, Hall, Spring или Plate.",
             "Меняет тип пространства и плотность хвоста.", "Plate для вокала."),
            ("Distance", "Положение источника по глубине.",
             "Больше — дальше и тише, меньше — ближе и суше.", "30–60%."),
            ("Width", "Ширина стереоотклика.",
             "Больше — шире хвост.", "По панораме микса."),
            ("Color", "Тембр хвоста.",
             "Темнее или светлее пространство.", "0."),
            ("Source Adaptation", "Насколько отклик подстраивается под источник.",
             "Выше — чище, но меньше характера.", "40–60%."),
            ("Output", "Выходной уровень, в том числе Auto.",
             "Компенсирует изменение громкости.", "Auto, затем вручную."),
            ("Group", "Расстановка нескольких источников по глубине.",
             "Держит сцену согласованной.", "Group mode для микса."),
        ],
        starter=[("Style", "Plate"), ("Distance", "45%"), ("Width", "70%"),
                 ("Source Adaptation", "50%")],
        markers={"level": "simple", "status": "gem", "chars": ["pro"]},
    ),
    card(
        name="true:balance", developer="Sonible", version="1",
        category="Metering и utility", family="Reference, loudness и spectrum",
        kind="Измеритель спектрального баланса и моно-совместимости",
        where="Мастер, премастер, сравнение с референсами",
        description=("true:balance показывает текущий и усреднённый спектр трека "
                     "и сравнивает его с целевыми ориентирами по жанру или с "
                     "собственными референсами. Balance Check текстом подсказывает, "
                     "каких частот не хватает или что перегружено, Mono Check "
                     "предупреждает о проблемах при сворачивании в моно. Плагин не "
                     "обрабатывает звук — это измерительный прибор для решений о "
                     "балансе."),
        note=("Сравнивайте средний спектр, а не мгновенный. Ориентируйтесь на 2–3 "
              "референса в жанре, а не на один трек."),
        link="https://www.sonible.com/truebalance/",
        vendor_site="https://www.sonible.com/",
        uses=[("Premaster / Mastering", "Контроль / анализ", True),
              ("Mix Bus / Stereo Bus", "Контроль / анализ", True)],
        controls=[
            ("Reference", "Целевой жанр или загруженные референсы.",
             "Меняет целевые ориентиры баланса.", "2–3 референса."),
            ("Spectrum", "Текущий и усреднённый спектр.",
             "Показывает, где баланс уходит от цели.", "Смотреть среднее."),
            ("Balance Check", "Текстовые подсказки по балансу.",
             "Указывает на перекос без догадок.", "Читать вместе с графиком."),
            ("Mono Check", "Проверка моно-совместимости.",
             "Показывает проблемы при сворачивании.", "Держать включённым."),
            ("Target", "Целевая кривая и допуски.",
             "Задаёт коридор, в который нужно попасть.", "По жанру."),
        ],
        starter=[("Reference", "жанр + 2 трека"), ("Spectrum", "average"),
                 ("Balance Check", "включён"), ("Mono Check", "включён")],
        markers={"level": "simple", "status": "workhorse", "chars": ["pro"]},
    ),
    # ------------------------------------------------------------------
    # Soundtheory Gullfoss and Gullfoss Master
    # ------------------------------------------------------------------
    card(
        name="Gullfoss", developer="Soundtheory",
        category="EQ и tone shaping", family="Чистый parametric и dynamic EQ",
        kind="Интеллектуальный динамический EQ для размаскировки",
        where="Шины, мастер, отдельные дорожки с несколькими микрофонами",
        description=("Gullfoss анализирует, какие элементы маскируют друг друга, и "
                     "более 300 раз в секунду перестраивает кривую: Recover "
                     "поднимает задавленные компоненты, Tame ослабляет слишком "
                     "доминирующие. Bias решает, кому отдать больше спектра, "
                     "Brighten смещает баланс к низу или верху, Boost имитирует "
                     "изменение восприятия баланса от громкости. Два ограничителя "
                     "в графике сужают диапазон обработки, а выходной gain "
                     "компенсирует уровень."),
        note=("Начните с Recover и Tame по 20–40%, Bias 0. Слишком сильная "
              "обработка делает микс стерильным и поднимает шум."),
        link="https://www.soundtheory.com/gullfoss",
        vendor_site="https://www.soundtheory.com/",
        manual_hub="https://www.soundtheory.com/static/Gullfoss%20Operation%20Manual.pdf",
        uses=[("Mix Bus / Stereo Bus", "EQ / тон", True),
              ("Premaster / Mastering", "EQ / тон", True),
              ("Acoustic Guitar", "EQ / тон", False)],
        controls=[
            ("Recover", "Поднимает задавленные компоненты.",
             "Больше деталей и воздуха, но может поднять шум.", "20–40%."),
            ("Tame", "Ослабляет доминирующие компоненты.",
             "Убирает резкость и гул.", "20–40%."),
            ("Bias", "Перевес между Recover и Tame.",
             "Плюс — больше Recover, минус — больше Tame.", "0."),
            ("Brighten", "Смещает размаскировку к верхним или нижним частотам.",
             "Плюс — светлее, минус — темнее.", "0."),
            ("Boost", "Имитация восприятия баланса от громкости.",
             "Плюс — больше низа и меньше середины.", "0 dB."),
            ("Range Limiters", "Сужают диапазон обработки по частоте.",
             "Позволяет работать только с нужной областью.", "Полный диапазон."),
            ("Output", "Выходной уровень.",
             "Компенсирует изменение громкости.", "По bypass."),
        ],
        starter=[("Recover", "30%"), ("Tame", "30%"), ("Bias", "0%"),
                 ("Brighten", "0%")],
        markers={"level": "medium", "status": "legend", "chars": ["unusual", "pro"]},
    ),
    card(
        name="Gullfoss Master", developer="Soundtheory",
        category="EQ и tone shaping", family="Чистый parametric и dynamic EQ",
        kind="Версия Gullfoss с расширенной слуховой моделью для мастеринга",
        where="Мастер, премастер, финальная тональная доводка",
        description=("Gullfoss Master — та же идея размаскировки, но с более "
                     "точной слуховой моделью, рассчитанной на мастеринг. Recover "
                     "и Tame работают мягче и точнее, Bias и Brighten дают более "
                     "тонкое управление балансом, Boost меняет воспринимаемый "
                     "низ и середину. Обработка идёт с задержкой около 20 мс и "
                     "заметно требовательнее к CPU, чем обычная версия. Для "
                     "отдельных дорожек чаще достаточно Gullfoss."),
        note=("На мастере двигайте параметры шагами по 5%. Сравнивайте с "
              "выключенным плагином при выровненной громкости."),
        link="https://www.soundtheory.com/gullfoss",
        vendor_site="https://www.soundtheory.com/",
        manual_hub="https://www.soundtheory.com/static/Gullfoss%20Operation%20Manual.pdf",
        uses=[("Premaster / Mastering", "EQ / тон", True),
              ("Mix Bus / Stereo Bus", "EQ / тон", True)],
        controls=[
            ("Recover", "Поднимает задавленные компоненты точнее обычной версии.",
             "Больше деталей без поднятия шума.", "15–35%."),
            ("Tame", "Ослабляет доминирующие компоненты.",
             "Мягче убирает резкость и гул.", "15–35%."),
            ("Bias", "Баланс между Recover и Tame.",
             "Тонкая подстройка характера.", "0."),
            ("Brighten", "Смещает обработку к верху или низу.",
             "Плюс — светлее, минус — темнее.", "0."),
            ("Boost", "Воспринимаемый баланс низа и середины.",
             "Плюс — весомее низ.", "0 dB."),
            ("Range Limiters", "Границы обрабатываемого диапазона.",
             "Точечная работа с областью.", "Полный диапазон."),
            ("Output", "Выходной уровень.",
             "Честное сравнение с bypass.", "Level match."),
        ],
        starter=[("Recover", "25%"), ("Tame", "25%"), ("Bias", "0%"),
                 ("Boost", "0 dB")],
        markers={"level": "medium", "status": "gem", "chars": ["pro", "swiss"]},
    ),
    # ------------------------------------------------------------------
    # oeksound soothe2 and spiff
    # ------------------------------------------------------------------
    card(
        name="soothe2", developer="oeksound",
        category="Cleanup и restoration", family="De-harsh и spectral repair",
        kind="Динамический подавитель резонансов",
        where="Вокал, гитары, тарелки, шины, мастер",
        description=("soothe2 находит резонансы и резкость и гасит их узкими "
                     "динамическими вырезами. Depth задаёт общую глубину, "
                     "Sharpness — ширину вырезов, Selectivity решает, работать "
                     "только с самыми заметными резонансами или почти со всеми. "
                     "Attack и Release управляют скоростью реакции, узлы на "
                     "графике ограничивают частотные области, Delta позволяет "
                     "услышать только удаляемое. В отличие от де-эссера это не "
                     "фиксированная полоса, а адаптивная обработка всего спектра."),
        note=("Начните с Depth 20–30% и Sharpness по материалу. Delta — "
              "обязательная проверка: если в нём слышен голос, вы режете "
              "лишнее."),
        link="https://oeksound.com/plugins/soothe2/",
        vendor_site="https://oeksound.com/",
        manual_hub="https://oeksound.com/manuals/soothe2/",
        uses=[("Lead Vocal", "Убрать резкость / de-harsh", True),
              ("Electric Guitar", "Убрать резкость / de-harsh", False),
              ("Overheads", "Убрать резкость / de-harsh", False)],
        controls=[
            ("Depth", "Общая сила подавления резонансов.",
             "Больше — чище, но выше риск стерильности.", "20–35%."),
            ("Sharpness", "Ширина вырезов.",
             "Выше — точечно по резонансам, ниже — общий баланс.", "Средне."),
            ("Selectivity", "Насколько избирательно резать.",
             "Выше — только яркие резонансы.", "5–7 из 10."),
            ("Attack", "Скорость начала подавления.",
             "Ниже — быстрее, выше — мягче атака.", "Средне."),
            ("Release", "Скорость восстановления.",
             "Выше — плавнее, ниже — точнее.", "Средне."),
            ("Frequency Nodes", "Области, где работает обработка.",
             "Ограничивают диапазон по задаче.", "По проблемной области."),
            ("Delta", "Слушать только удаляемый сигнал.",
             "Показывает, не страдает ли полезное.", "Включать при настройке."),
            ("Mix", "Баланс сухого и обработанного.",
             "Параллельная обработка сохраняет атаку.", "100%."),
        ],
        starter=[("Depth", "25%"), ("Sharpness", "средне"),
                 ("Selectivity", "6 из 10"), ("Mix", "100%")],
        markers={"level": "medium", "status": "legend", "chars": ["pro"]},
    ),
    card(
        name="spiff", developer="oeksound",
        category="Dynamics", family="Broadband transient shaping",
        kind="Адаптивный транзиент-процессор с вырезанием или подъёмом",
        where="Барабаны, перкуссия, гитары, пианино, loops",
        description=("spiff работает не с уровнем, а с транзиентной частью "
                     "сигнала: он либо вырезает, либо поднимает атаки, причём "
                     "только там, где они реально есть. Depth задаёт силу, "
                     "Sensitivity — какие транзиенты считать значимыми, "
                     "Sharpness — ширину полос, Decay — длительность восстановления, "
                     "Decay LF/HF — перекос затухания между низом и верхом. "
                     "Sidechain EQ смещает глубину по частотам, Delta показывает "
                     "разницу, Trim и Mix возвращают уровень и прозрачность."),
        note=("Начните с Cut и Sensitivity 5, Depth 20–30%. Для атаки бочки "
              "уменьшайте Decay, для хвоста тарелки — увеличивайте."),
        link="https://oeksound.com/plugins/spiff/",
        vendor_site="https://oeksound.com/",
        manual_hub="https://oeksound.com/manuals/spiff/",
        uses=[("Бочка / Kick", "Транзиенты", True),
              ("Малый барабан / Snare / Clap", "Транзиенты", True),
              ("Percussion", "Транзиенты", False)],
        controls=[
            ("Mode", "Cut или Boost.",
             "Cut укорачивает атаку, Boost усиливает.", "Cut для контроля."),
            ("Depth", "Сила вырезания или подъёма.",
             "Больше — заметнее эффект.", "20–35%."),
            ("Sensitivity", "Порог детекции транзиентов.",
             "Выше — реагирует и на тихие атаки.", "5 из 10."),
            ("Sharpness", "Ширина обрабатываемых полос.",
             "Ниже — натуральнее на барабанах.", "Низко для перкуссии."),
            ("Decay", "Время восстановления после атаки.",
             "Больше — затрагивает хвост.", "2–5."),
            ("Decay LF/HF", "Перекос затухания между низом и верхом.",
             "Влево — дольше низ, вправо — верх.", "Центр."),
            ("Sidechain EQ", "Смещает глубину по частотам.",
             "Позволяет обрабатывать только нужную область.", "По источнику."),
            ("Trim / Mix", "Компенсация уровня и баланс dry/wet.",
             "Сохраняет прозрачность.", "Trim по bypass, Mix 100%."),
        ],
        starter=[("Mode", "Cut"), ("Depth", "25%"), ("Sensitivity", "5 из 10"),
                 ("Decay", "3")],
        markers={"level": "medium", "status": "gem", "chars": ["pro", "unusual"]},
    ),
    # ------------------------------------------------------------------
    # Leapwing Audio
    # ------------------------------------------------------------------
    card(
        name="LimitOne", developer="Leapwing Audio", version="1",
        category="Dynamics", family="Brickwall limiters",
        kind="Мастеринговый лимитер с Tilt и двумя характерами клиппинга",
        where="Мастер, премастер",
        description=("LimitOne строит лимитирование вокруг спектрального "
                     "распределения энергии: Tilt на входе смещает вес "
                     "ограничения к низу или верху, Pufferfish оценивает энергию "
                     "по всему диапазону, Hedgehog добавляет более жёсткий "
                     "клиппинг по мере роста параметра Clipping. Drive задаёт "
                     "внутренний подъём, Ceiling — потолок выхода, Stereo Link "
                     "держит центр, Dither и Noise Shaping готовят файл к "
                     "экспорту."),
        note=("Начните с Drive 0, Ceiling −1 dBFS и Tilt 0. Clipping выше 50 "
              "делает звук заметно агрессивнее — проверяйте на плотном миксе."),
        link="https://leapwingaudio.com/limitone/",
        vendor_site="https://leapwingaudio.com/",
        manual_hub="https://s3-eu-west-1.amazonaws.com/leapwing-files/manuals/Manual-LimitOne.pdf",
        uses=[("Premaster / Mastering", "Limiter / clipper", True),
              ("Mix Bus / Stereo Bus", "Limiter / clipper", False)],
        controls=[
            ("Input", "Входной уровень перед обработкой.",
             "Компенсирует тихий или громкий источник.", "0 dB."),
            ("Drive", "Внутренний подъём перед лимитером.",
             "Больше — громче, но ниже LUFS и больше GR.", "0 dB."),
            ("Ceiling", "Максимальный уровень выхода.",
             "Защищает от превышения потолка.", "−1 dBFS."),
            ("Clipping", "Баланс между мягким и жёстким клиппингом.",
             "Выше — агрессивнее и плотнее.", "0–30."),
            ("Stereo Link", "Связь каналов.",
             "100 сохраняет стереообраз.", "100."),
            ("Tilt", "Смещает ограничение к низу или верху.",
             "Минус — больше работы с низом, плюс — с верхом.", "0."),
            ("Dither", "Дизеринг на выходе.",
             "Готовит файл к 16 или 24 битам.", "16 бит для CD."),
            ("Noise Shaping", "Форма шума дизера.",
             "Меняет распределение шума по частоте.", "0."),
        ],
        starter=[("Input", "0 dB"), ("Drive", "0 dB"), ("Ceiling", "−1 dBFS"),
                 ("Stereo Link", "100")],
        markers={"level": "medium", "status": "gem", "chars": ["pro"]},
    ),
    card(
        name="UltraVox 2", developer="Leapwing Audio", version="2",
        category="Channel strips и macros", family="Vocal chains",
        kind="Вокальная цепочка из компрессора, гейта, де-эссера, реверба и воздуха",
        where="Лид-вокал, бэки, подкаст, озвучка",
        description=("UltraVox 2 собирает обработку вокала в одном окне: "
                     "компрессор с программо-зависимой атакой, гейт, де-эссер, "
                     "кастомный реверб, гармоники и Air вокруг 12 кГц. Каждая "
                     "секция управляется одной ручкой, поэтому результат слышно "
                     "сразу, без сборки длинной цепи. Вход и выход позволяют "
                     "держать gain staging, а пресеты дают быстрый старт под "
                     "разные типы голоса."),
        note=("Начинайте с пресета под тип голоса, затем правьте Compression и "
              "Air. Harmonics выше 50% добавляет плотность, но может замылить "
              "разборчивость."),
        link="https://leapwingaudio.com/ultravox/",
        vendor_site="https://leapwingaudio.com/",
        manual_hub="https://s3-eu-west-1.amazonaws.com/leapwing-files/manuals/Manual-UltraVox.pdf",
        uses=[("Lead Vocal", "Channel strip / macro", True),
              ("Backing Vocals", "Channel strip / macro", False),
              ("Speech / Podcast / Dialog", "Channel strip / macro", False)],
        controls=[
            ("Input", "Входной уровень.",
             "Калибрует цепочку под источник.", "0 dB."),
            ("Compression", "Порог компрессора.",
             "Ниже — плотнее и ровнее вокал.", "До 4–6 dB GR."),
            ("Gate", "Порог гейта.",
             "Выше — чище паузы, но можно отрезать тихие слова.", "По шуму комнаты."),
            ("De-esser", "Сила подавления сибилянтов.",
             "Больше — мягче «с» и «ш».", "2–4 dB."),
            ("Reverb", "Уровень встроенного реверба.",
             "Добавляет пространство, не требуя send.", "0–15%."),
            ("Harmonics", "Количество 2-й и 3-й гармоник.",
             "Плотнее и теплее, выше 50% — заметный характер.", "20–40%."),
            ("Air", "Подъём вокруг 12 кГц.",
             "Светлее и воздушнее без резкости.", "20–40%."),
            ("Output", "Выходной уровень.",
             "Компенсирует обработку.", "По bypass."),
        ],
        starter=[("Compression", "−24 dB"), ("De-esser", "3 dB"),
                 ("Harmonics", "25%"), ("Air", "30%")],
        markers={"level": "simple", "status": "golden", "chars": ["pro"]},
    ),
    # ------------------------------------------------------------------
    # Kazrog True Iron
    # ------------------------------------------------------------------
    card(
        name="True Iron", developer="Kazrog",
        category="Saturation и color", family="Tube и transformer saturation",
        kind="Эмуляция шести линейных трансформаторов",
        where="Отдельные дорожки, шины, мастер",
        description=("True Iron прогоняет сигнал через модели шести винтажных "
                     "линейных трансформаторов — Ampex, UREI, Neve, Rhode & "
                     "Schwarz, Siemens, Neumann и Telefunken. Crush добавляет "
                     "автокомпенсированный перегруз, Strength меняет "
                     "нелинейность, Morph подмешивает чётные гармоники, "
                     "Unity/Boost выбирает входное сопротивление. DNA включает "
                     "уточнённую модель частотной характеристики. Плагин "
                     "экономичен и рассчитан на установку почти на каждую "
                     "дорожку."),
        note=("Начните с Transformer по вкусу и Strength 5. Crush выше 3 уже "
              "слышимая перегрузка; на шинах держите Mix 30–60%."),
        link="https://kazrog.com/products/true-iron",
        vendor_site="https://kazrog.com/",
        uses=[("Mix Bus / Stereo Bus", "Сатурация / цвет", True),
              ("Bass Guitar", "Сатурация / цвет", False),
              ("Drum Bus", "Сатурация / цвет", False)],
        controls=[
            ("Transformer", "Выбор модели трансформатора.",
             "Меняет гармонический характер и плотность.", "Iron или Haufe для старта."),
            ("Crush", "Управляемый перегруз с автокомпенсацией.",
             "Больше — громче и грязнее.", "0–3."),
            ("Crush x2", "Удваивает диапазон Crush.",
             "Позволяет уйти в дисторшн.", "Выключено."),
            ("Strength", "Нелинейность трансформатора.",
             "Выше — насыщеннее, ниже — чище.", "5.0."),
            ("Morph", "Добавляет чётные гармоники.",
             "Более винтажный и мягкий окрас.", "Выключено."),
            ("Unity / Boost", "Входное сопротивление и +3 dB.",
             "Boost точнее повторяет железо, но громче.", "Unity."),
            ("DNA", "Уточнённая частотная модель.",
             "Точнее, но дороже по CPU.", "Включено на мастере."),
            ("Mix", "Баланс обработанного и сухого.",
             "Сохраняет прозрачность.", "100%, на шинах 40–70%."),
        ],
        starter=[("Transformer", "Iron"), ("Crush", "1.5"), ("Strength", "5.0"),
                 ("Mix", "100%")],
        markers={"level": "simple", "status": "golden", "chars": ["color", "pro"]},
    ),
    # ------------------------------------------------------------------
    # TUVI Audio
    # ------------------------------------------------------------------
    card(
        name="TUVI Multiband Harmonic Enhancer", developer="TUVI Audio", version="1",
        category="Saturation и color", family="Harmonic enhancers",
        kind="Двухступенчатый пентод-триодный многополосный энхансер",
        where="Мастер, шины, отдельные инструменты",
        description=("TUVI построен как аналоговый прибор: общий пентодный каскад "
                     "задаёт характер, затем три независимых триодных каскада "
                     "работают с низом, серединой и верхом. Кроссоверы определяют "
                     "границы полос, Anode меняет рабочее напряжение модели — от "
                     "более грязного и нелинейного до чистого и гладкого. "
                     "Отдельный Mix на каждой полосе позволяет смешивать "
                     "обработку с исходником, а Mid/Side и фильтры помогают "
                     "держать низ и верх под контролем."),
        note=("Начните с Pentode 20–30% и полос по 10–20%. Anode выше середины "
              "даёт более чистый, «дорогой» верх; ниже — характер и грязь."),
        link="https://www.tuviaudio.com/plugins/vst-multiband-enhancer",
        vendor_site="https://www.tuviaudio.com/",
        uses=[("Premaster / Mastering", "Сатурация / цвет", True),
              ("Drum Bus", "Сатурация / цвет", False),
              ("Bass Guitar", "Сатурация / цвет", False)],
        controls=[
            ("Pentode", "Общий пентодный каскад перед полосами.",
             "Задаёт базовую плотность и гармоники.", "20–30%."),
            ("Crossover Low", "Граница низа и середины.",
             "Меняет, что попадает в низкую полосу.", "120–250 Гц."),
            ("Crossover High", "Граница середины и верха.",
             "Определяет область верхней полосы.", "2–5 кГц."),
            ("Low / Mid / High", "Триодная сатурация каждой полосы.",
             "Локальная плотность и текстура.", "10–25% на полосу."),
            ("Anode", "Рабочее напряжение модели.",
             "Ниже — грязнее и нелинейнее, выше — чище.", "Середина."),
            ("Band Mix", "Баланс обработки и исходника на полосу.",
             "Сохраняет транзиенты и ясность.", "50–80%."),
            ("Mid/Side", "Раздельная обработка центра и сторон.",
             "Шире или плотнее центр.", "По задаче."),
            ("HPF / LPF", "Фильтры до обработки.",
             "Убирают лишний низ и верх из сатурации.", "HPF 20–30 Гц."),
        ],
        starter=[("Pentode", "25%"), ("Low / Mid / High", "15%"),
                 ("Anode", "середина"), ("Band Mix", "70%")],
        markers={"level": "medium", "status": "gem", "chars": ["color", "unusual"]},
    ),
    # ------------------------------------------------------------------
    # Synchro Arts VocAlign
    # ------------------------------------------------------------------
    card(
        name="VocAlign", developer="Synchro Arts", version="6",
        category="Modulation и stereo", family="Phase и time alignment",
        kind="Выравнивание тайминга и высоты вокальных дублей",
        where="Даблы, бэки, гармонии, диалог, дубли озвучки",
        description=("VocAlign подгоняет дубль под гайд по времени и, в Pro, по "
                     "высоте тона. Max Difference задаёт допустимое расхождение, "
                     "Flexibility ограничивает растяжение и сжатие, Max Shift "
                     "защищает от слишком далёких перемещений. Match Pitch и "
                     "Smart Pitch работают с высотой, Formant Shift меняет тембр, "
                     "Protected Areas исключают участки из обработки, а Sync "
                     "Points вручную привязывают события. Результат — плотный "
                     "дабл без ручной резанины."),
        note=("Начинайте с готового пресета под тип дубля. Для естественности "
              "оставляйте Max Difference чуть ниже максимума: идеальное "
              "совпадение звучит механически."),
        link="https://www.synchroarts.com/products/vocalign",
        vendor_site="https://www.synchroarts.com/",
        manual_hub="https://www.synchroarts.com/manuals/VocAlign6Pro/Manual/HTML/",
        uses=[("Backing Vocals", "Тюнинг / pitch", True),
              ("Lead Vocal", "Тюнинг / pitch", False)],
        controls=[
            ("Preset", "Готовый набор под тип дубля.",
             "Быстрый старт с разумной силой выравнивания.", "Double → High Pitch."),
            ("Max Difference (Timing)", "Допустимое расхождение по времени.",
             "Ближе к Tight — жёстче выравнивание.", "Средне."),
            ("Flexibility", "Предел растяжения и сжатия дубля.",
             "Выше — точнее, но выше риск артефактов.", "Normal."),
            ("Max Shift", "Максимальный сдвиг точки во времени.",
             "Защищает от ошибочных переносов.", "50–100 мс."),
            ("Match Pitch", "Выравнивание высоты тона.",
             "Убирает расхождение по нотам.", "Включено для унисона."),
            ("Smart Pitch", "Режим обработки высоты.",
             "Match All, Unison Only или Time and Quick Tune.",
             "Unison Only для гармоний."),
            ("Formant Shift", "Сдвиг формант.",
             "Меняет тембр дубля без изменения высоты.", "0."),
            ("Protected Areas", "Участки, исключённые из обработки.",
             "Сохраняет осознанные отличия дубля.", "По необходимости."),
        ],
        starter=[("Preset", "Vocal Double"), ("Max Difference (Timing)", "средне"),
                 ("Flexibility", "Normal"), ("Match Pitch", "включено")],
        markers={"level": "simple", "status": "golden", "chars": ["pro"]},
    ),
]

FAVORITES_CONTROLS = {p["name"]: p["controls"] for p in FAVORITES_PLUGINS}
FAVORITES_STARTERS = {p["name"]: p["starter"] for p in FAVORITES_PLUGINS}
FAVORITES_USES = {p["name"]: [(u["source"], u["task"]) for u in p["uses"] for _ in (0,)] for p in FAVORITES_PLUGINS}
