#!/usr/bin/env python3
"""Vector figures for the user guide: interface schematics and mixing diagrams.

SVG is generated in code so the figures stay in sync with the app's palette,
weigh a few kilobytes each and scale without blur.
"""

from __future__ import annotations

from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "current" / "img"

BG = "#0c111b"
PANEL = "#121a28"
PANEL2 = "#172235"
LINE = "#26344a"
TEXT = "#eef4ff"
MUTED = "#9dadc3"
BLUE = "#5b8cff"
CYAN = "#32c6d4"
GREEN = "#59d68b"
YELLOW = "#f7c65c"
PURPLE = "#b48cff"
RED = "#ff7b83"

FONT = 'Inter, "Segoe UI", Arial, sans-serif'


def rect(x, y, w, h, fill=PANEL, stroke=LINE, rx=12, sw=1, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def text(x, y, value, size=15, fill=TEXT, weight=400, anchor="start", extra=""):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" '
            f'text-anchor="{anchor}" {extra}>{escape(value)}</text>')


def chip(x, y, label, color=BLUE, size=12, right=False):
    width = int(len(label) * size * 0.58) + 22
    if right:
        x = x - width
    return (rect(x, y, width, 26, fill="none", stroke=color, rx=13)
            + text(x + 11, y + 18, label, size, color, 600))


def sidebar(active="dashboard", items=None):
    items = items or [("ПОДГОТОВКА", None), ("Главная", "dashboard"), ("Сессия", "session"),
                      ("Подобрать цепочку", "wizard"), ("КАТАЛОГ", None), ("Каталог", "plugins"),
                      ("ЦЕПИ", None), ("Моя цепочка", "builder"), ("ПОМОЩНИК", None),
                      ("ИИ-помощник", "ai"), ("ЕЩЁ", None), ("Словарь", "glossary")]
    out = [rect(0, 0, 232, 760, fill="#0f1724", stroke="none", rx=0),
           rect(0, 0, 232, 760, fill="none", stroke=LINE, rx=0),
           rect(18, 18, 40, 40, fill=BLUE, stroke="none", rx=11),
           text(33, 45, "PN", 15, "#0b1220", 700),
           text(68, 38, "Plugin Navigator", 15, TEXT, 700),
           text(68, 56, "справочник и цепочки", 12, MUTED),
           ]
    y = 96
    for label, key in items:
        if key is None:
            out.append(text(20, y + 2, label, 10, "#6f829e", 700))
            y += 26
            continue
        on = key == active
        if on:
            out.append(rect(12, y - 18, 208, 36, fill=PANEL2, stroke="none", rx=10))
        out.append(text(30, y + 4, ("● " if on else "○ ") + label, 13, TEXT if on else MUTED, 600 if on else 400))
        y += 38
    return "".join(out)


def topbar(caption):
    return (rect(232, 0, 968, 64, fill="#0d1521", stroke="none", rx=0)
            + rect(232, 63, 968, 1, fill=LINE, stroke="none", rx=0)
            + rect(256, 14, 520, 36, fill=PANEL, rx=10)
            + text(272, 37, "Поиск: FET, plate, Pro-Q…", 13, "#6f829e")
            + chip(1160, 19, caption, MUTED, 11, True))


def wrap(value, width):
    words, lines, line = value.split(), [], ""
    for word in words:
        candidate = (line + " " + word).strip()
        if len(candidate) > width and line:
            lines.append(line)
            line = word
        else:
            line = candidate
    lines.append(line)
    return lines


def paragraph(x, y, value, width=52, size=13, fill=MUTED, lead=18, weight=400):
    return "".join(text(x, y + i * lead, part, size, fill, weight) for i, part in enumerate(wrap(value, width)))


def frame(name, title, subtitle, body, note=None, height=760):
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 {height}" font-family=\'{FONT}\' role="img" aria-label="{escape(title)}">',
           rect(0, 0, 1200, height, fill=BG, stroke="none", rx=0),
           sidebar(body.get("active", "dashboard")),
           topbar(body.get("caption", "ПРОСТОЙ РЕЖИМ")),
           text(264, 118, title, 26, TEXT, 700)]
    if subtitle:
        svg.append(paragraph(264, 146, subtitle, 78, 14, MUTED))
    svg.append(body["svg"])
    if note:
        svg.append(paragraph(264, height - 42, note, 96, 12, "#7f91a8"))
    svg.append("</svg>")
    (OUT / name).write_text("\n".join(svg), encoding="utf-8")


def screen_dashboard():
    cards = [("Сессия", "порядок, фаза, уровни", CYAN), ("Подобрать цепочку", "99 готовых цепочек", BLUE),
             ("Каталог", "1543 плагина", PURPLE), ("ИИ-помощник", "разбор и советы", GREEN)]
    out = []
    for i, (title, sub, color) in enumerate(cards):
        x = 264 + (i % 2) * 462
        y = 196 + (i // 2) * 122
        out.append(rect(x, y, 434, 104, fill=PANEL, rx=14))
        out.append(rect(x, y, 5, 104, fill=color, stroke="none", rx=3))
        out.append(text(x + 22, y + 40, title, 18, TEXT, 700))
        out.append(text(x + 22, y + 66, sub, 13, MUTED))
        out.append(text(x + 390, y + 58, "→", 22, color, 700, "end"))
    out.append(rect(264, 456, 896, 236, fill=PANEL2, rx=16))
    out.append(text(288, 492, "5 минут до первой цепочки", 18, TEXT, 700))
    steps = ["Отметьте уровень и монтаж в «Сессии»", "Выберите источник — например, Lead Vocal",
             "Возьмите готовую цепочку и уберите лишнее", "Перенесите порядок и стартовые настройки в DAW"]
    for i, step in enumerate(steps):
        y = 528 + i * 38
        out.append(rect(288, y - 20, 26, 26, fill="none", stroke=BLUE, rx=13))
        out.append(text(301, y - 1, str(i + 1), 12, BLUE, 700, "middle"))
        out.append(text(328, y, step, 14, "#d2dbea"))
    frame("screen-start.svg", "Главная — с чего начать",
          "Четыре входа соответствуют этапам работы: подготовка, подбор, каталог и разбор с ИИ.",
          {"svg": "".join(out), "active": "dashboard", "caption": "ПРОСТОЙ РЕЖИМ"},
          "Схема экрана: расположение блоков совпадает с приложением, пропорции упрощены.")


def screen_session():
    out = [rect(264, 190, 896, 64, fill="rgba(247,198,92,.08)", stroke="#6b5a2a", rx=12)]
    out.append(paragraph(284, 214, "Это чеклист подготовки, не рецепт микса. Плагины — после того, как песня читается на фейдерах.", 74, 14, YELLOW))
    steps = ["Собрать", "Послушать", "Прибрать", "Фаза", "Фейдеры", "Headroom", "Референс", "Моно"]
    for i, step in enumerate(steps):
        out.append(chip(264 + i * 112, 276, f"{i + 1} {step}", CYAN, 11))
    rows = [("1", "БАЗА", "Сессия собрана: порядок и рабочий уровень", True),
            ("2", "БАЗА", "Порядок дорожек: ударные → низ → гармония → вокал", True),
            ("3", "ЖДЁТ", "Clip Gain: ровный вход, пики не выше −6 dBFS", False),
            ("4", "УСЛОВНЫЙ", "Фаза и полярность многомикрофонных источников", False)]
    y = 326
    for num, status, title, done in rows:
        out.append(rect(264, y, 896, 82, fill=PANEL, rx=12))
        out.append(rect(282, y + 20, 24, 24, fill=GREEN if done else "none", stroke=GREEN if done else LINE, rx=6))
        if done:
            out.append(text(294, y + 38, "✓", 14, "#0b1220", 700, "middle"))
        out.append(text(322, y + 30, num, 12, "#6f829e", 700))
        out.append(chip(340, y + 13, status, GREEN if done else MUTED, 10))
        out.append(text(322, y + 58, title, 15, TEXT, 600))
        out.append(text(1120, y + 44, "Не нужно", 12, MUTED, 400, "end"))
        y += 96
    frame("screen-session.svg", "Сессия — до плагинов",
          "Восемь шагов подготовки, у каждого — статус и объяснение, зачем он нужен.",
          {"svg": "".join(out), "active": "session", "caption": "ПРОСТОЙ РЕЖИМ"})


def screen_chain():
    out = [rect(264, 186, 300, 508, fill=PANEL, rx=14), text(288, 220, "Источник", 12, MUTED, 700)]
    out.append(text(288, 248, "Lead Vocal", 18, TEXT, 700))
    out.append(rect(286, 268, 256, 34, fill=PANEL2, stroke=BLUE, rx=9))
    out.append(text(302, 290, "Вокал и речь", 13, TEXT))
    out.append(text(288, 338, "Результат", 12, MUTED, 700))
    for i, (label, on) in enumerate([("Прозрачный вокал", True), ("Плотный вокал", False), ("Вокал в миксе", False)]):
        y = 356 + i * 44
        out.append(rect(286, y, 256, 36, fill=PANEL2 if on else "none", stroke=BLUE if on else LINE, rx=9))
        out.append(text(302, y + 23, label, 13, TEXT if on else MUTED))
    out.append(text(288, 512, "Что показывает шаг", 12, MUTED, 700))
    out.append(paragraph(288, 536, "что делает этап, когда включать, когда пропускать, с чего начать и что слушать", 34, 12, MUTED))
    steps = [("1", "Чистка", "убрать шум и щелчки", CYAN), ("2", "Деэссер", "только резкие «с»", CYAN),
             ("3", "Компрессор", "2–4 dB GR", BLUE), ("4", "Эквалайзер", "убрать mud, добавить воздух", BLUE),
             ("5", "Сатурация", "лёгкий характер", YELLOW), ("6", "Send на реверб", "пространство", PURPLE)]
    y = 186
    for num, name, sub, color in steps:
        out.append(rect(588, y, 572, 70, fill=PANEL, rx=12))
        out.append(rect(588, y, 4, 70, fill=color, stroke="none", rx=2))
        out.append(text(610, y + 30, num, 12, "#6f829e", 700))
        out.append(text(636, y + 30, name, 16, TEXT, 700))
        out.append(text(636, y + 52, sub, 12, MUTED))
        out.append(chip(1042, y + 22, "включён", GREEN, 10))
        y += 78
    frame("screen-chain.svg", "Подобрать цепочку",
          "Слева — источник и результат, справа — этапы с пояснением и статусом.",
          {"svg": "".join(out), "active": "wizard", "caption": "ПОДБОР ЦЕПОЧКИ"})


def screen_card():
    out = [text(264, 190, "FabFilter Pro-Q 4", 24, TEXT, 700)]
    out.append(chip(264, 206, "ЭКВАЛАЙЗЕР", BLUE, 10) + chip(400, 206, "Средний", YELLOW, 10) + chip(508, 206, "Золотой стандарт", GREEN, 10))
    out.append(rect(264, 250, 434, 190, fill=PANEL, rx=14))
    out.append(text(288, 282, "Куда ставить", 12, CYAN, 700))
    out.append(paragraph(288, 308, "В разрыв дорожки или шины: первым после чистки, до компрессора.", 40, 14, "#d2dbea"))
    out.append(text(288, 372, "Как подключить", 12, PURPLE, 700))
    out.append(paragraph(288, 398, "Insert. Для динамической коррекции — до деэссера.", 40, 14, "#d2dbea"))
    out.append(rect(714, 250, 446, 190, fill=PANEL, rx=14))
    out.append(text(738, 282, "Для чего подходит", 12, GREEN, 700))
    out.append(paragraph(738, 308, "Ведущий вокал, акустическая гитара, шина микса, мастеринг.", 48, 14, "#d2dbea"))
    out.append(text(738, 392, "Совет", 12, YELLOW, 700))
    out.append(paragraph(738, 416, "Сначала уберите проблему узким вырезом, красьте — после.", 48, 13, MUTED))
    out.append(rect(264, 458, 896, 210, fill=PANEL, rx=14))
    out.append(text(288, 490, "С чего начать", 12, MUTED, 700))
    for i, (control, start) in enumerate([("HPF", "24–48 Hz, только по делу"), ("Low shelf", "−1…−3 dB на 120–200 Hz"),
                                          ("Bell cut", "−3…−6 dB, Q 4–8"), ("High shelf", "+1…+2 dB после 8 кГц")]):
        y = 516 + i * 36
        out.append(text(288, y, control, 13, TEXT, 600))
        out.append(text(520, y, start, 13, MUTED))
        out.append(rect(288, y + 8, 848, 1, fill=LINE, stroke="none", rx=0))
    frame("screen-card.svg", "Карточка плагина",
          "Сверху — маркеры, затем «Куда ставить» и «Как подключить», ниже — стартовые настройки.",
          {"svg": "".join(out), "active": "plugins", "caption": "КАРТОЧКА"})


def screen_builder():
    out = [rect(264, 186, 896, 60, fill=PANEL2, rx=12), text(288, 222, "Вокал — рок · 6 этапов · lane: insert", 15, TEXT, 600),
           chip(1054, 202, "+ Добавить плагин", BLUE, 10)]
    rows = [("1", "Чистка", "RX 11 De-noise", "insert"), ("2", "Деэссер", "Soothe2", "insert"),
            ("3", "Компрессор", "Pro-C 3", "insert"), ("4", "Эквалайзер", "Pro-Q 4", "insert"),
            ("5", "Реверберация", "Pro-R 2", "send"), ("6", "Лимитер", "Pro-L 3", "master")]
    y = 264
    for num, stage, plugin, lane in rows:
        out.append(rect(264, y, 896, 66, fill=PANEL, rx=12))
        out.append(text(288, y + 40, num, 12, "#6f829e", 700))
        out.append(text(316, y + 28, stage, 12, MUTED, 700))
        out.append(text(316, y + 50, plugin, 15, TEXT, 600))
        color = PURPLE if lane == "send" else (YELLOW if lane == "master" else CYAN)
        out.append(chip(960, y + 20, lane, color, 10))
        out.append(text(1128, y + 40, "⋮", 18, MUTED, 700, "end"))
        y += 76
    frame("screen-builder.svg", "Моя цепочка",
          "Каждый шаг показывает этап, плагин и маршрут: insert, send или master.",
          {"svg": "".join(out), "active": "builder", "caption": "КОНСТРУКТОР"})


def screen_ai():
    out = [rect(264, 186, 354, 508, fill=PANEL, rx=14)]
    out.append(text(288, 216, "ДВИЖОК ИИ", 10, "#6f829e", 700))
    out.append(rect(286, 228, 310, 38, fill=PANEL2, stroke=BLUE, rx=9))
    out.append(text(300, 252, "Google Gemini", 13, TEXT))
    out.append(text(288, 294, "Модель", 12, MUTED, 700))
    out.append(chip(286, 304, "Экономный · Flash-Lite", BLUE, 10))
    out.append(chip(286, 338, "Умный · Flash", MUTED, 10))
    out.append(rect(286, 376, 310, 38, fill=PANEL2, stroke=LINE, rx=9))
    out.append(text(300, 400, "gemini-3.5-flash-lite · ≈500/день", 12, TEXT))
    out.append(paragraph(288, 438, "Бесплатный тариф: Flash-Lite ≈ 500 запросов в день, Flash ≈ 20. Один разбор тратит 2–4 запроса.", 34, 11, MUTED))
    out.append(rect(286, 520, 310, 150, fill="rgba(247,198,92,.06)", stroke="#6b5a2a", rx=10))
    out.append(text(300, 546, "Приватность", 12, YELLOW, 700))
    out.append(paragraph(300, 568, "На бесплатном тарифе Google может использовать запросы для обучения; на платном — нет.", 32, 11, MUTED))
    out.append(rect(638, 186, 522, 508, fill=PANEL, rx=14))
    out.append(rect(660, 208, 330, 74, fill=PANEL2, stroke="none", rx=12))
    out.append(text(676, 230, "ВЫ", 10, BLUE, 700))
    out.append(paragraph(676, 250, "Разбери мою вокальную цепочку: что лишнее?", 44, 12, "#d2dbea"))
    out.append(rect(660, 298, 460, 150, fill="#101b2c", stroke=LINE, rx=12))
    out.append(text(676, 320, "ИИ GEMINI · РЕКОМЕНДАЦИЯ", 10, PURPLE, 700))
    out.append(paragraph(676, 342, "В цепочке два компрессора подряд: первый почти не работает (0,5 dB GR). Оставьте Pro-C 3 после эквалайзера.", 52, 12, "#d2dbea"))
    out.append(chip(676, 412, "Применить правку", GREEN, 10))
    out.append(rect(660, 470, 478, 66, fill=PANEL2, stroke=LINE, rx=12))
    out.append(text(676, 496, "Ваш вопрос", 12, MUTED, 700))
    out.append(text(676, 520, "Например: почему деэссер стоит до компрессора?", 12, "#6f829e"))
    out.append(chip(660, 552, "Отправить", BLUE, 12))
    frame("screen-ai.svg", "ИИ-помощник",
          "Движок, модель и её дневной лимит видны сразу; ответ опирается на карточки каталога.",
          {"svg": "".join(out), "active": "ai", "caption": "ИИ"})


def fig_routing():
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 470" font-family=\'{FONT}\' role="img" aria-label="Insert, send и parallel">',
           rect(0, 0, 1200, 470, fill=BG, stroke="none", rx=0)]
    rows = [
        ("INSERT", "Весь сигнал проходит через плагин", CYAN, "insert"),
        ("SEND / RETURN", "Копия уходит на обработку", PURPLE, "send"),
        ("PARALLEL", "Обработанная копия подмешивается", GREEN, "parallel"),
    ]
    y = 54
    for title, sub, color, mode in rows:
        svg.append(text(40, y + 8, title, 14, color, 700))
        svg.append(text(40, y + 30, sub, 12, MUTED))
        svg.append(rect(430, y - 12, 96, 44, fill=PANEL2, stroke=LINE, rx=9))
        svg.append(text(478, y + 15, "дорожка", 12, TEXT, 600, "middle"))
        svg.append(f'<line x1="526" y1="{y + 10}" x2="620" y2="{y + 10}" stroke="{color}" stroke-width="2"/>')
        svg.append(rect(586, y - 12, 168, 44, fill=PANEL, stroke=color, rx=9))
        svg.append(text(670, y + 15, {"insert": "плагин", "send": "плагин на возврате", "parallel": "плагин на копии"}[mode], 12, color, 700, "middle"))
        svg.append(f'<line x1="754" y1="{y + 10}" x2="846" y2="{y + 10}" stroke="{color}" stroke-width="2"/>')
        svg.append(rect(846, y - 12, 96, 44, fill=PANEL2, stroke=LINE, rx=9))
        svg.append(text(894, y + 15, "шина", 12, TEXT, 600, "middle"))
        if mode == "send":
            svg.append(f'<path d="M500 {y + 10} C530 {y + 74}, 790 {y + 74}, 900 {y + 44}" fill="none" stroke="{color}" stroke-width="2" stroke-dasharray="6 5"/>')
            svg.append(text(700, y + 84, "посыл с копией возвращается в шину", 12, color))
        elif mode == "parallel":
            svg.append(f'<path d="M560 {y + 10} C600 {y + 74}, 760 {y + 74}, 860 {y + 44}" fill="none" stroke="{color}" stroke-width="2" stroke-dasharray="6 5"/>')
            svg.append(text(710, y + 84, "копия обрабатывается параллельно", 12, color))
        y += 140
    svg.append(text(40, 448, "Один и тот же плагин звучит по-разному в зависимости от маршрута.", 12, "#7f91a8"))
    svg.append("</svg>")
    (OUT / "fig-routing.svg").write_text("\n".join(svg), encoding="utf-8")


def fig_chain_map():
    nodes = [("источник", "вокал / бас", CYAN), ("чистка", "шум, щелчки", CYAN), ("динамика", "компрессор", BLUE),
             ("тон", "эквалайзер", BLUE), ("характер", "сатурация", YELLOW), ("пространство", "send + реверб", PURPLE),
             ("шина", "группа", GREEN), ("мастер", "лимитер", RED)]
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 300" font-family=\'{FONT}\' role="img" aria-label="Карта цепочки">',
           rect(0, 0, 1200, 300, fill=BG, stroke="none", rx=0)]
    x = 26
    for i, (name, sub, color) in enumerate(nodes):
        width = 128 if i not in (5, 7) else 132
        svg.append(rect(x, 86, width, 92, fill=PANEL, stroke=color, rx=12))
        svg.append(text(x + 14, 118, name, 14, TEXT, 700))
        svg.append(text(x + 14, 142, sub, 11, MUTED))
        if i < len(nodes) - 1:
            svg.append(f'<line x1="{x + width + 2}" y1="132" x2="{x + width + 20}" y2="132" stroke="#3b4d68" stroke-width="2"/>')
        x += width + 22
    svg.append(f'<path d="M700 178 C720 232, 760 232, 780 178" fill="none" stroke="{PURPLE}" stroke-width="2" stroke-dasharray="6 5"/>')
    svg.append(text(700, 252, "send уходит с дорожки и возвращается в шину", 12, PURPLE))
    svg.append(text(26, 60, "Порядок слева направо: сначала убрать проблему, потом добавлять характер", 13, MUTED))
    svg.append("</svg>")
    (OUT / "fig-chain-map.svg").write_text("\n".join(svg), encoding="utf-8")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    screen_dashboard()
    screen_session()
    screen_chain()
    screen_card()
    screen_builder()
    screen_ai()
    fig_routing()
    fig_chain_map()
    print("figures:", len(list(OUT.glob("*.svg"))))


if __name__ == "__main__":
    main()
