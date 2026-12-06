# -*- coding: utf-8 -*-
"""desert：初中地理，沙漠。

提供沙漠成因与分布规律、沙漠地貌（沙丘/砾漠/绿洲/雅丹）、
世界著名沙漠（撒哈拉、阿拉伯、戈壁、塔克拉玛干、纳米布等）、
荒漠化成因与危害、防治措施，以及四选一练习题、知识卡片、
A4 练习纸与演示页的 HTML 渲染。
"""

from .core import (
    find_desert,
    find_landform,
    make_questions,
    make_quiz,
    normalize_desert,
    normalize_landform,
    normalize_measure,
    prevent_info,
    render_cards,
    render_demo,
    render_sheet,
)
from .data import (
    CAUSES,
    DESERTIFICATION,
    DESERTS,
    DISTRIBUTION,
    LANDFORMS,
    PREVENTS,
    Desert,
    Question,
    QuizItem,
)

__version__ = "0.1.0"

__all__ = [
    "CAUSES",
    "DESERTIFICATION",
    "DESERTS",
    "DISTRIBUTION",
    "LANDFORMS",
    "PREVENTS",
    "Desert",
    "Question",
    "QuizItem",
    "find_desert",
    "find_landform",
    "make_questions",
    "make_quiz",
    "normalize_desert",
    "normalize_landform",
    "normalize_measure",
    "prevent_info",
    "render_cards",
    "render_demo",
    "render_sheet",
    "__version__",
]
