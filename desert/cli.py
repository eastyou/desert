# -*- coding: utf-8 -*-
"""命令行入口：初中地理，沙漠。

子命令：cause / landform / show / desertification / prevent / quiz / cards / sheet / demo。
"""

import argparse
import sys
from typing import Optional, Sequence

from .core import (
    find_desert,
    find_landform,
    make_questions,
    make_quiz,
    prevent_info,
    render_cards,
    render_demo,
    render_sheet,
)
from .data import CAUSES, DESERTIFICATION, DISTRIBUTION


def _ensure_utf8_console() -> None:
    """尝试把 stdout / stderr 调整为 UTF-8 编码，失败则忽略。"""
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure is None:
            continue
        try:
            reconfigure(encoding="utf-8")
        except ValueError:
            pass
        except OSError:
            pass


def _write_file(path: str, content: str) -> None:
    """以 UTF-8 编码写文件，失败转成中文 ValueError。"""
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
    except OSError as exc:
        raise ValueError("无法写入文件 %s：%s" % (path, exc))


def build_parser() -> argparse.ArgumentParser:
    """构建命令行参数解析器。"""
    parser = argparse.ArgumentParser(
        prog="desert",
        description="初中地理：沙漠（成因、地貌、著名沙漠、荒漠化与防治）",
    )
    sub = parser.add_subparsers(dest="command", required=True, metavar="子命令")

    sub.add_parser("cause", help="输出沙漠形成的主要原因与分布规律")

    landform_p = sub.add_parser("landform", help="查看沙漠地貌")
    landform_p.add_argument("--name", required=True, help="地貌名称：沙丘/砾漠/绿洲/雅丹")

    show_p = sub.add_parser("show", help="查看著名沙漠资料")
    show_p.add_argument("--name", required=True, help="沙漠名称，如 撒哈拉")

    sub.add_parser("desertification", help="输出荒漠化成因与危害")

    prevent_p = sub.add_parser("prevent", help="查看荒漠化防治措施")
    prevent_p.add_argument("--measure", required=True, help="防治措施名称，如 植树造林")

    quiz_p = sub.add_parser("quiz", help="生成四选一练习题")
    quiz_p.add_argument("--count", default="10", help="题目数量（1~30），默认 10")
    quiz_p.add_argument("--seed", default="1", help="随机种子（0~2147483647），默认 1")

    cards_p = sub.add_parser("cards", help="生成知识卡片 HTML")
    cards_p.add_argument("-o", "--output", default="cards.html", help="输出文件，默认 cards.html")

    sheet_p = sub.add_parser("sheet", help="生成 A4 练习纸 HTML")
    sheet_p.add_argument("--count", default="8", help="题目数量（1~30），默认 8")
    sheet_p.add_argument("--seed", default="1", help="随机种子（0~2147483647），默认 1")
    sheet_p.add_argument("-o", "--output", default="sheet.html", help="输出文件，默认 sheet.html")
    sheet_p.add_argument("--answers", action="store_true", help="附带参考答案页")

    demo_p = sub.add_parser("demo", help="生成演示页 HTML")
    demo_p.add_argument("-o", "--output", default="demo.html", help="输出文件，默认 demo.html")

    return parser


def _run(args: argparse.Namespace) -> int:
    """执行子命令，返回退出码。"""
    command = args.command
    if command == "cause":
        print("沙漠形成的主要原因：")
        for i, cause in enumerate(CAUSES, 1):
            print("%d. %s" % (i, cause))
        print(DISTRIBUTION)
        return 0
    if command == "landform":
        name, desc, form = find_landform(args.name)
        print("地貌：%s" % name)
        print("描述：%s" % desc)
        print("形成：%s" % form)
        return 0
    if command == "show":
        d = find_desert(args.name)
        print("沙漠：%s" % d.name)
        print("位置：%s" % d.location)
        print("面积：%s" % d.area)
        print("气候：%s" % d.climate)
        print("特征：%s" % d.feature)
        return 0
    if command == "desertification":
        print("荒漠化成因与危害：")
        for i, (reason, harm) in enumerate(DESERTIFICATION, 1):
            print("%d. %s" % (i, reason))
            print("   %s" % harm)
        return 0
    if command == "prevent":
        note = prevent_info(args.measure)
        print("防治措施：%s" % args.measure.strip())
        print("说明：%s" % note)
        return 0
    if command == "quiz":
        items = make_quiz(args.count, args.seed)
        for i, item in enumerate(items, 1):
            print("%d. %s" % (i, item.question))
            for j, option in enumerate(item.options):
                print("   %s. %s" % (chr(ord("A") + j), option))
            print("   答案：%s" % chr(ord("A") + item.answer_index))
        return 0
    if command == "cards":
        _write_file(args.output, render_cards())
        print("已生成：%s" % args.output)
        return 0
    if command == "sheet":
        questions = make_questions(args.count, args.seed)
        _write_file(args.output, render_sheet(questions, args.answers))
        print("已生成：%s" % args.output)
        return 0
    if command == "demo":
        _write_file(args.output, render_demo())
        print("已生成：%s" % args.output)
        return 0
    raise ValueError("未知子命令：%s" % command)


def main(argv: Optional[Sequence[str]] = None) -> int:
    """命令行入口：成功返回 0，输入非法或写文件失败返回 2。"""
    _ensure_utf8_console()
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return _run(args)
    except (TypeError, ValueError) as exc:
        print("错误：%s" % exc, file=sys.stderr)
        return 2
