# -*- coding: utf-8 -*-
"""沙漠：名称查询、四选一题库与 HTML 渲染。

提供 normalize_landform / normalize_desert / normalize_measure、
find_landform / find_desert / prevent_info、make_quiz / make_questions，
以及知识卡片 / A4 练习纸 / 演示页的 HTML 渲染（全部文本经 html.escape 转义）。
"""

import html
import random
from typing import Any, List, Sequence, Tuple

from .data import (
    CAUSES,
    DESERTS,
    DESERTIFICATION,
    DISTRIBUTION,
    LANDFORMS,
    PREVENTS,
    Desert,
    Question,
    QuizItem,
)
from .data_bank import (
    CAUSE_QUESTIONS,
    DESERT_QUESTIONS,
    LANDFORM_QUESTIONS,
    PREVENT_QUESTIONS,
    QUIZ_BANK,
)


# ---------- 输入校验 ----------

def _to_int(name: str, value: Any, low: int, high: int) -> int:
    """把外部输入转换为 [low, high] 范围内的整数，失败抛出中文 ValueError。"""
    if isinstance(value, bool):
        raise ValueError("%s 必须是整数，不能是布尔值" % name)
    try:
        number = int(value)
    except (TypeError, ValueError):
        raise ValueError("%s 必须是整数，收到：%r" % (name, value))
    if isinstance(value, float) and not value.is_integer():
        raise ValueError("%s 必须是整数，收到：%s" % (name, value))
    if number < low or number > high:
        raise ValueError("%s 必须在 %d 到 %d 之间，收到：%s" % (name, low, high, number))
    return number


def _to_text(name: str, value: Any) -> str:
    """把外部输入转换为去除首尾空白的非空文本，失败抛出中文 ValueError。"""
    if not isinstance(value, str):
        raise ValueError("%s 必须是文本，收到：%r" % (name, value))
    text = value.strip()
    if not text:
        raise ValueError("%s 不能为空" % name)
    return text


# ---------- 名称标准化与查询 ----------

def normalize_landform(text: str) -> str:
    """标准化地貌名称，未知名称抛出中文 ValueError 并列出可选值。"""
    name = _to_text("地貌名称", text)
    names = [item[0] for item in LANDFORMS]
    if name in names:
        return name
    raise ValueError("未知的地貌名称：%s，可选：%s" % (name, "、".join(names)))


def normalize_desert(text: str) -> str:
    """标准化沙漠名称，未知名称抛出中文 ValueError 并列出可选值。"""
    name = _to_text("沙漠名称", text)
    names = [d.name for d in DESERTS]
    if name in names:
        return name
    raise ValueError("未知的沙漠名称：%s，可选：%s" % (name, "、".join(names)))


def normalize_measure(text: str) -> str:
    """标准化防治措施名称，未知名称抛出中文 ValueError 并列出可选值。"""
    name = _to_text("防治措施", text)
    names = [item[0] for item in PREVENTS]
    if name in names:
        return name
    raise ValueError("未知的防治措施：%s，可选：%s" % (name, "、".join(names)))


def find_landform(name: str) -> Tuple[str, str, str]:
    """返回指定地貌的名称、描述与形成过程。"""
    key = normalize_landform(name)
    for item in LANDFORMS:
        if item[0] == key:
            return item
    raise ValueError("未知的地貌名称：%s" % key)


def find_desert(name: str) -> Desert:
    """返回指定沙漠的位置、面积、气候特点与特征。"""
    key = normalize_desert(name)
    for d in DESERTS:
        if d.name == key:
            return d
    raise ValueError("未知的沙漠名称：%s" % key)


def prevent_info(measure: str) -> str:
    """返回指定防治措施的说明。"""
    key = normalize_measure(measure)
    for m, note in PREVENTS:
        if m == key:
            return note
    raise ValueError("未知的防治措施：%s" % key)


# ---------- 题库 ----------

def make_quiz(count: int, seed: int) -> List[QuizItem]:
    """按随机种子生成 count 道四选一选择题（成因、地貌、沙漠名、防治）。"""
    n = _to_int("题目数量 count", count, 1, 30)
    s = _to_int("随机种子 seed", seed, 0, 2 ** 31 - 1)
    rng = random.Random(s)
    items: List[QuizItem] = []
    for _ in range(n):
        question, answer, distractors = rng.choice(QUIZ_BANK)
        options = [answer] + list(distractors)
        rng.shuffle(options)
        index = options.index(answer)
        items.append(
            QuizItem(question=question, options=options, answer=answer, answer_index=index)
        )
    return items


def make_questions(count: int, seed: int) -> List[Question]:
    """按随机种子生成 count 道练习纸题目（四种题型混合）。"""
    n = _to_int("题目数量 count", count, 1, 30)
    s = _to_int("随机种子 seed", seed, 0, 2 ** 31 - 1)
    rng = random.Random(s)
    banks = [CAUSE_QUESTIONS, LANDFORM_QUESTIONS, DESERT_QUESTIONS, PREVENT_QUESTIONS]
    labels = ["成因选择", "地貌判断", "沙漠配对", "防治措施匹配"]
    questions: List[Question] = []
    for _ in range(n):
        index = rng.randrange(len(banks))
        stem, answer = rng.choice(banks[index])
        questions.append(Question(qtype=labels[index], stem=stem, answer=answer))
    return questions


# ---------- HTML 渲染 ----------

def _esc(text: str) -> str:
    """转义 HTML 文本，防止特殊字符破坏页面结构。"""
    return html.escape(text, quote=True)


def _page_head(title: str, extra_css: str) -> str:
    """拼装 HTML 页面头部（含样式）。"""
    css = (
        "body { font-family: 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', sans-serif; "
        "color: #1e293b; margin: 24px auto; max-width: 860px; padding: 0 16px; background: #ffffff; }\n"
        "h1 { text-align: center; color: #92400e; }\n"
        ".card { border: 1px solid #d6d3d1; border-radius: 10px; padding: 12px 16px; margin: 12px 0; "
        "background: #fafaf9; }\n"
        ".card h2 { margin: 0 0 6px; color: #292524; }\n"
        ".tag { color: #b45309; font-size: 12px; border: 1px solid #fcd34d; border-radius: 4px; "
        "padding: 1px 6px; margin-right: 8px; }\n"
        ".note { color: #78716c; font-size: 13px; }\n"
    )
    if extra_css:
        css += extra_css + "\n"
    return "\n".join(
        [
            "<!DOCTYPE html>",
            '<html lang="zh-CN">',
            "<head>",
            '<meta charset="utf-8">',
            "<title>%s</title>" % _esc(title),
            "<style>",
            css,
            "</style>",
            "</head>",
            "<body>",
        ]
    )


_SHEET_CSS = (
    "@page { size: A4; margin: 1.5cm; }\n"
    "body { max-width: 210mm; margin: 0 auto; padding: 24px; }\n"
    ".meta { font-size: 14px; margin: 8px 0 16px; }\n"
    ".questions li { margin: 14px 0; }\n"
    ".qtype { color: #b45309; font-size: 12px; border: 1px solid #fcd34d; "
    "border-radius: 4px; padding: 1px 6px; margin-right: 8px; }\n"
    ".blank { margin-top: 8px; color: #78716c; }\n"
    ".answers { page-break-before: always; }\n"
)

_DEMO_CSS = (
    ".demo-box { border: 1px solid #d6d3d1; border-radius: 10px; padding: 16px; "
    "margin: 16px 0; background: #fafaf9; }\n"
    "svg { display: block; margin: 0 auto; max-width: 100%; }\n"
)


def render_cards() -> str:
    """生成沙漠知识卡与防治措施卡混合的 HTML 页面。"""
    parts = [_page_head("沙漠 知识卡片", "")]
    parts.append("<h1>沙漠 知识卡片</h1>")
    parts.append('<div class="card"><h2>沙漠成因</h2>')
    parts.append("<ol>")
    for cause in CAUSES:
        parts.append("<li>%s</li>" % _esc(cause))
    parts.append("</ol>")
    parts.append('<p class="note">%s</p>' % _esc(DISTRIBUTION))
    parts.append("</div>")
    for name, desc, form in LANDFORMS:
        parts.append('<div class="card">')
        parts.append('<h2><span class="tag">地貌</span>%s</h2>' % _esc(name))
        parts.append("<p><b>描述：</b>%s</p>" % _esc(desc))
        parts.append("<p><b>形成：</b>%s</p>" % _esc(form))
        parts.append("</div>")
    for d in DESERTS:
        parts.append('<div class="card">')
        parts.append('<h2><span class="tag">著名沙漠</span>%s</h2>' % _esc(d.name))
        parts.append("<p><b>位置：</b>%s</p>" % _esc(d.location))
        parts.append("<p><b>面积：</b>%s</p>" % _esc(d.area))
        parts.append("<p><b>气候：</b>%s</p>" % _esc(d.climate))
        parts.append("<p><b>特征：</b>%s</p>" % _esc(d.feature))
        parts.append("</div>")
    for name, note in PREVENTS:
        parts.append('<div class="card">')
        parts.append('<h2><span class="tag">防治措施</span>%s</h2>' % _esc(name))
        parts.append("<p>%s</p>" % _esc(note))
        parts.append("</div>")
    parts.append("</body></html>")
    return "\n".join(parts)


def render_sheet(questions: Sequence[Question], answers: bool) -> str:
    """生成 A4 练习纸 HTML，可选附带参考答案页。"""
    parts = [_page_head("沙漠 练习纸", _SHEET_CSS)]
    parts.append("<h1>沙漠 练习纸</h1>")
    parts.append('<p class="meta">姓名：________　班级：________　日期：________</p>')
    parts.append('<ol class="questions">')
    for i, q in enumerate(questions, 1):
        parts.append("<li>")
        parts.append('<span class="qtype">%s</span>' % _esc(q.qtype))
        parts.append("<div>%d. %s</div>" % (i, _esc(q.stem)))
        parts.append('<div class="blank">答：________________________</div>')
        parts.append("</li>")
    parts.append("</ol>")
    if answers:
        parts.append('<div class="answers">')
        parts.append("<h2>参考答案</h2>")
        parts.append("<ol>")
        for q in questions:
            parts.append("<li><span>%s</span> %s</li>" % (_esc(q.qtype), _esc(q.answer)))
        parts.append("</ol>")
        parts.append("</div>")
    parts.append("</body></html>")
    return "\n".join(parts)


def render_demo() -> str:
    """生成演示页：沙漠分布示意 SVG + 绿洲形成示意图 SVG。"""
    parts = [_page_head("沙漠 演示", _DEMO_CSS)]
    parts.append("<h1>沙漠 演示</h1>")
    parts.append('<div class="demo-box">')
    parts.append("<h2>沙漠的分布规律</h2>")
    parts.append(_svg_distribution())
    parts.append('</div>')
    parts.append('<div class="demo-box">')
    parts.append("<h2>绿洲的形成</h2>")
    parts.append(_svg_oasis())
    parts.append('</div>')
    parts.append("</body></html>")
    return "\n".join(parts)


def _svg_distribution() -> str:
    """生成沙漠分布示意简图（赤道与南北回归线、沙漠位置示意）。"""
    lines: List[str] = []
    lines.append('<svg viewBox="0 0 640 380" xmlns="http://www.w3.org/2000/svg">')
    lines.append('<rect x="0" y="0" width="640" height="380" fill="#e0f2fe"/>')
    lines.append(
        '<rect x="30" y="40" width="580" height="300" fill="#fef3c7" '
        'stroke="#92400e" stroke-width="2"/>'
    )
    lines.append(
        '<line x1="30" y1="190" x2="610" y2="190" stroke="#dc2626" '
        'stroke-width="2" stroke-dasharray="8 4"/>'
    )
    lines.append(
        '<text x="618" y="184" font-size="14" fill="#dc2626" text-anchor="end">%s</text>'
        % _esc("赤道")
    )
    lines.append(
        '<line x1="30" y1="125" x2="610" y2="125" stroke="#0f766e" '
        'stroke-width="2" stroke-dasharray="6 4"/>'
    )
    lines.append(
        '<text x="618" y="119" font-size="14" fill="#0f766e" text-anchor="end">%s</text>'
        % _esc("北回归线（23.5°N）")
    )
    lines.append(
        '<line x1="30" y1="255" x2="610" y2="255" stroke="#0f766e" '
        'stroke-width="2" stroke-dasharray="6 4"/>'
    )
    lines.append(
        '<text x="618" y="249" font-size="14" fill="#0f766e" text-anchor="end">%s</text>'
        % _esc("南回归线（23.5°S）")
    )
    desert_spots: List[Tuple[int, int, str]] = [
        (170, 110, "撒哈拉"),
        (280, 112, "阿拉伯"),
        (380, 110, "戈壁"),
        (392, 128, "塔克拉玛干"),
        (210, 265, "纳米布"),
        (265, 285, "卡拉哈里"),
        (90, 262, "阿塔卡马"),
        (520, 290, "维多利亚"),
        (345, 152, "卢特"),
    ]
    for cx, cy, label in desert_spots:
        lines.append(
            '<ellipse cx="%d" cy="%d" rx="26" ry="12" fill="#d97706" opacity="0.75"/>' % (cx, cy)
        )
        lines.append(
            '<text x="%d" y="%d" font-size="12" fill="#431407" text-anchor="middle">%s</text>'
            % (cx, cy + 4, _esc(label))
        )
    lines.append(
        '<text x="320" y="30" font-size="16" fill="#292524" text-anchor="middle">%s</text>'
        % _esc("沙漠多分布在南北回归线附近的大陆内部与大陆西岸")
    )
    lines.append("</svg>")
    return "\n".join(lines)


def _svg_oasis() -> str:
    """生成绿洲形成示意图（沙层、地下水与绿洲剖面）。"""
    lines: List[str] = []
    lines.append('<svg viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg">')
    lines.append('<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" '
                'markerWidth="7" markerHeight="7" orient="auto">'
                '<path d="M 0 0 L 10 5 L 0 10 z" fill="#1d4ed8"/></marker></defs>')
    lines.append('<rect x="0" y="0" width="640" height="340" fill="#fef3c7"/>')
    lines.append('<circle cx="580" cy="50" r="26" fill="#fbbf24"/>')
    lines.append(
        '<path d="M 0 170 Q 90 150 180 168 T 360 172 T 640 166 L 640 240 L 0 240 Z" '
        'fill="#fcd34d"/>'
    )
    lines.append('<path d="M 0 240 Q 160 232 320 240 T 640 238 L 640 340 L 0 340 Z" '
                'fill="#e0b054"/>')
    lines.append('<rect x="0" y="285" width="640" height="55" fill="#7dd3fc"/>')
    lines.append(
        '<text x="320" y="318" font-size="14" fill="#1e3a8a" text-anchor="middle">%s</text>'
        % _esc("地下水层")
    )
    lines.append(
        '<ellipse cx="170" cy="172" rx="78" ry="13" fill="#38bdf8" stroke="#0284c7" '
        'stroke-width="1.5"/>'
    )
    lines.append(
        '<text x="170" y="168" font-size="14" fill="#075985" text-anchor="middle">%s</text>'
        % _esc("绿洲湖泊")
    )
    lines.append(
        '<line x1="170" y1="290" x2="170" y2="185" stroke="#1d4ed8" stroke-width="3" '
        'marker-end="url(#arrow)"/>'
    )
    lines.append(
        '<text x="196" y="240" font-size="13" fill="#1d4ed8">%s</text>'
        % _esc("地下水沿裂隙上升补给")
    )
    lines.append('<line x1="120" y1="240" x2="120" y2="172" stroke="#92400e" '
                'stroke-width="8" stroke-linecap="round"/>')
    lines.append(
        '<path d="M 120 175 q -30 -30 -8 -55 q 18 22 8 42 z" fill="#16a34a"/>'
    )
    lines.append(
        '<path d="M 120 175 q 30 -34 12 -62 q -14 22 -12 42 z" fill="#15803d"/>'
    )
    lines.append(
        '<text x="120" y="120" font-size="14" fill="#166534" text-anchor="middle">%s</text>'
        % _esc("椰枣树")
    )
    lines.append(
        '<text x="320" y="24" font-size="16" fill="#292524" text-anchor="middle">%s</text>'
        % _esc("绿洲：地下水或河流补给，水源充足、植被繁茂")
    )
    lines.append("</svg>")
    return "\n".join(lines)
