# -*- coding: utf-8 -*-
"""Основы сведения: 14 гайдов одним списком."""

from guide_content_a import GUIDES as A
from guide_content_b import GUIDES as B

GUIDES = A + B

LEVELS = ("Новичок", "Средний", "Продвинутый")
TOPICS = ("Тон", "Динамика", "Пространство", "Уровни", "Финиш")


def _validate() -> None:
    ids = set()
    for g in GUIDES:
        assert g["id"] not in ids, g["id"]
        ids.add(g["id"])
        assert g["level"] in LEVELS, g["id"]
        assert g["topic"] in TOPICS, g["id"]
        for key in ("title", "summary", "why"):
            assert g[key].strip(), (g["id"], key)
        for key in ("hear", "steps", "controls", "table", "mistakes", "quiz", "terms"):
            assert len(g[key]) >= 3, (g["id"], key)
        assert len(g["categories"]) >= 1, (g["id"], "categories")
        assert len(g["steps"]) >= 5, g["id"]
        assert len(g["table"]) >= 4, g["id"]


_validate()
