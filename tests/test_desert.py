# -*- coding: utf-8 -*-
"""desert 单元测试：知识数据、名称查询、题库、HTML 渲染与命令行。"""

import html.parser
import io
import os
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from typing import List, Tuple

from desert import (
    CAUSES,
    DESERTIFICATION,
    DESERTS,
    DISTRIBUTION,
    LANDFORMS,
    PREVENTS,
    Desert,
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
from desert.cli import main


def run_main(argv: List[str]) -> Tuple[int, str, str]:
    """运行 main 并捕获 stdout 与 stderr。"""
    out = io.StringIO()
    err = io.StringIO()
    with redirect_stdout(out), redirect_stderr(err):
        code = main(argv)
    return code, out.getvalue(), err.getvalue()


def check_parseable(text: str) -> None:
    """用 html.parser 解析文本，若不可解析则抛出异常。"""
    parser = html.parser.HTMLParser()
    parser.feed(text)
    parser.close()


def quiz_signature(count: int, seed: int) -> List[Tuple[str, Tuple[str, ...], int]]:
    """生成 quiz 的稳定签名（题目、选项元组、答案下标）。"""
    items = make_quiz(count, seed)
    return [
        (item.question, tuple(item.options), item.answer_index) for item in items
    ]


class TestCauses(unittest.TestCase):
    """沙漠成因与分布规律数据。"""

    def test_causes_count(self) -> None:
        self.assertGreaterEqual(len(CAUSES), 4)

    def test_causes_items_nonempty(self) -> None:
        for cause in CAUSES:
            self.assertTrue(cause.strip())

    def test_causes_mention_drought(self) -> None:
        text = "".join(CAUSES)
        self.assertIn("干旱", text)
        self.assertIn("降水", text)

    def test_causes_mention_evaporation(self) -> None:
        text = "".join(CAUSES)
        self.assertIn("蒸发", text)

    def test_distribution_nonempty(self) -> None:
        self.assertTrue(DISTRIBUTION.strip())
        self.assertIn("分布规律", DISTRIBUTION)
        self.assertIn("回归线", DISTRIBUTION)


class TestLandforms(unittest.TestCase):
    """沙漠地貌数据与查询。"""

    def test_landforms_count_at_least_3(self) -> None:
        self.assertGreaterEqual(len(LANDFORMS), 3)

    def test_landforms_required_names(self) -> None:
        names = [item[0] for item in LANDFORMS]
        for required in ("沙丘", "砾漠", "绿洲"):
            self.assertIn(required, names)

    def test_landforms_names_unique(self) -> None:
        names = [item[0] for item in LANDFORMS]
        self.assertEqual(len(names), len(set(names)))

    def test_landforms_fields_nonempty(self) -> None:
        for name, desc, form in LANDFORMS:
            self.assertTrue(name.strip())
            self.assertTrue(desc.strip())
            self.assertTrue(form.strip())

    def test_find_landform_dune(self) -> None:
        name, desc, form = find_landform("沙丘")
        self.assertEqual(name, "沙丘")
        self.assertIn("堆积", form)

    def test_find_landform_gobi(self) -> None:
        name, desc, form = find_landform("砾漠")
        self.assertEqual(name, "砾漠")
        self.assertIn("戈壁", desc)

    def test_find_landform_oasis(self) -> None:
        name, desc, form = find_landform("绿洲")
        self.assertEqual(name, "绿洲")
        self.assertIn("水源", desc)

    def test_find_landform_all(self) -> None:
        for name, _, _ in LANDFORMS:
            self.assertEqual(find_landform(name)[0], name)

    def test_find_landform_unknown(self) -> None:
        with self.assertRaises(ValueError) as cm:
            find_landform("冰斗")
        self.assertIn("可选", str(cm.exception))

    def test_normalize_landform_strip(self) -> None:
        self.assertEqual(normalize_landform(" 沙丘 "), "沙丘")

    def test_normalize_landform_unknown(self) -> None:
        with self.assertRaises(ValueError) as cm:
            normalize_landform("火山")
        self.assertIn("可选", str(cm.exception))

    def test_normalize_landform_empty(self) -> None:
        with self.assertRaises(ValueError):
            normalize_landform("   ")

    def test_normalize_landform_none(self) -> None:
        with self.assertRaises(ValueError):
            normalize_landform(None)  # type: ignore[arg-type]


class TestDeserts(unittest.TestCase):
    """著名沙漠数据与查询。"""

    def test_deserts_count_at_least_8(self) -> None:
        self.assertGreaterEqual(len(DESERTS), 8)

    def test_deserts_required_names(self) -> None:
        names = [d.name for d in DESERTS]
        for required in ("撒哈拉沙漠", "阿拉伯沙漠", "戈壁沙漠", "塔克拉玛干沙漠", "纳米布沙漠"):
            self.assertIn(required, names)

    def test_deserts_names_unique(self) -> None:
        names = [d.name for d in DESERTS]
        self.assertEqual(len(names), len(set(names)))

    def test_deserts_fields_nonempty(self) -> None:
        for d in DESERTS:
            for field in (d.name, d.location, d.area, d.climate, d.feature):
                self.assertTrue(field.strip(), "沙漠 %s 存在空字段" % d.name)

    def test_find_desert_sahara(self) -> None:
        d = find_desert("撒哈拉沙漠")
        self.assertIsInstance(d, Desert)
        self.assertIn("非洲", d.location)
        self.assertIn("面积", d.area)

    def test_find_desert_taklamakan(self) -> None:
        d = find_desert("塔克拉玛干沙漠")
        self.assertIn("塔里木盆地", d.location)
        self.assertIn("中国最大", d.area)

    def test_find_desert_namib(self) -> None:
        d = find_desert("纳米布沙漠")
        self.assertIn("非洲", d.location)

    def test_find_desert_all(self) -> None:
        for d in DESERTS:
            self.assertEqual(find_desert(d.name).name, d.name)

    def test_find_desert_unknown(self) -> None:
        with self.assertRaises(ValueError) as cm:
            find_desert("塔克拉玛干")
        self.assertIn("可选", str(cm.exception))

    def test_normalize_desert_strip(self) -> None:
        self.assertEqual(normalize_desert(" 戈壁沙漠 "), "戈壁沙漠")

    def test_normalize_desert_unknown(self) -> None:
        with self.assertRaises(ValueError) as cm:
            normalize_desert("罗布泊沙漠")
        self.assertIn("可选", str(cm.exception))

    def test_normalize_desert_empty(self) -> None:
        with self.assertRaises(ValueError):
            normalize_desert("")

    def test_normalize_desert_none(self) -> None:
        with self.assertRaises(ValueError):
            normalize_desert(None)  # type: ignore[arg-type]


class TestDesertification(unittest.TestCase):
    """荒漠化成因与危害数据。"""

    def test_desertification_count(self) -> None:
        self.assertGreaterEqual(len(DESERTIFICATION), 4)

    def test_desertification_fields_nonempty(self) -> None:
        for reason, harm in DESERTIFICATION:
            self.assertTrue(reason.strip())
            self.assertTrue(harm.strip())

    def test_desertification_has_human(self) -> None:
        text = "".join(reason for reason, _ in DESERTIFICATION)
        self.assertIn("人为", text)
        self.assertIn("放牧", text)
        self.assertIn("开垦", text)
        self.assertIn("砍伐", text)

    def test_desertification_has_nature(self) -> None:
        text = "".join(reason for reason, _ in DESERTIFICATION)
        self.assertIn("自然", text)
        self.assertIn("干旱", text)

    def test_desertification_has_harm(self) -> None:
        text = "".join(harm for _, harm in DESERTIFICATION)
        self.assertIn("危害", text)


class TestPrevents(unittest.TestCase):
    """荒漠化防治措施数据与查询。"""

    def test_prevents_count_at_least_6(self) -> None:
        self.assertGreaterEqual(len(PREVENTS), 6)

    def test_prevents_required_measures(self) -> None:
        names = [item[0] for item in PREVENTS]
        for required in ("植树造林", "退耕还林还草", "合理放牧", "节水灌溉", "工程固沙", "风沙源治理"):
            self.assertIn(required, names)

    def test_prevents_names_unique(self) -> None:
        names = [item[0] for item in PREVENTS]
        self.assertEqual(len(names), len(set(names)))

    def test_prevents_fields_nonempty(self) -> None:
        for name, note in PREVENTS:
            self.assertTrue(name.strip())
            self.assertTrue(note.strip())

    def test_prevent_info_tree(self) -> None:
        note = prevent_info("植树造林")
        self.assertIn("防护林", note)

    def test_prevent_info_all(self) -> None:
        for name, _ in PREVENTS:
            self.assertTrue(prevent_info(name).strip())

    def test_prevent_info_unknown(self) -> None:
        with self.assertRaises(ValueError) as cm:
            prevent_info("填海造陆")
        self.assertIn("可选", str(cm.exception))

    def test_normalize_measure_strip(self) -> None:
        self.assertEqual(normalize_measure(" 工程固沙 "), "工程固沙")

    def test_normalize_measure_unknown(self) -> None:
        with self.assertRaises(ValueError) as cm:
            normalize_measure("围湖造田")
        self.assertIn("可选", str(cm.exception))

    def test_normalize_measure_empty(self) -> None:
        with self.assertRaises(ValueError):
            normalize_measure("   ")


class TestQuiz(unittest.TestCase):
    """四选一练习题生成。"""

    def test_quiz_default_count(self) -> None:
        self.assertEqual(len(make_quiz(10, 1)), 10)

    def test_quiz_count_one(self) -> None:
        self.assertEqual(len(make_quiz(1, 1)), 1)

    def test_quiz_count_max(self) -> None:
        self.assertEqual(len(make_quiz(30, 1)), 30)

    def test_quiz_same_seed_reproducible(self) -> None:
        self.assertEqual(quiz_signature(10, 1), quiz_signature(10, 1))

    def test_quiz_different_seed_differs(self) -> None:
        self.assertNotEqual(quiz_signature(30, 1), quiz_signature(30, 2))

    def test_quiz_options_length_four(self) -> None:
        for item in make_quiz(10, 1):
            self.assertEqual(len(item.options), 4)

    def test_quiz_options_distinct(self) -> None:
        for item in make_quiz(10, 1):
            self.assertEqual(len(set(item.options)), 4)

    def test_quiz_contains_correct_answer(self) -> None:
        for item in make_quiz(10, 1):
            self.assertIn(item.answer, item.options)

    def test_quiz_answer_index_matches(self) -> None:
        for item in make_quiz(10, 1):
            self.assertEqual(item.options[item.answer_index], item.answer)

    def test_quiz_answer_index_in_range(self) -> None:
        for item in make_quiz(10, 1):
            self.assertGreaterEqual(item.answer_index, 0)
            self.assertLess(item.answer_index, 4)

    def test_quiz_question_nonempty(self) -> None:
        for item in make_quiz(10, 1):
            self.assertTrue(item.question.strip())

    def test_quiz_count_zero(self) -> None:
        with self.assertRaises(ValueError):
            make_quiz(0, 1)

    def test_quiz_count_negative(self) -> None:
        with self.assertRaises(ValueError):
            make_quiz(-3, 1)

    def test_quiz_count_over_max(self) -> None:
        with self.assertRaises(ValueError):
            make_quiz(31, 1)

    def test_quiz_count_nonnumeric(self) -> None:
        with self.assertRaises(ValueError):
            make_quiz("abc", 1)

    def test_quiz_count_bool(self) -> None:
        with self.assertRaises(ValueError):
            make_quiz(True, 1)

    def test_quiz_seed_min(self) -> None:
        self.assertEqual(len(make_quiz(5, 0)), 5)

    def test_quiz_seed_max(self) -> None:
        self.assertEqual(len(make_quiz(5, 2 ** 31 - 1)), 5)

    def test_quiz_seed_over_max(self) -> None:
        with self.assertRaises(ValueError):
            make_quiz(5, 2 ** 31)

    def test_quiz_seed_negative(self) -> None:
        with self.assertRaises(ValueError):
            make_quiz(5, -1)

    def test_quiz_seed_bool(self) -> None:
        with self.assertRaises(ValueError):
            make_quiz(5, True)


class TestQuestions(unittest.TestCase):
    """练习纸题目生成。"""

    def test_questions_count(self) -> None:
        self.assertEqual(len(make_questions(8, 1)), 8)

    def test_questions_same_seed(self) -> None:
        q1 = [(q.qtype, q.stem, q.answer) for q in make_questions(8, 1)]
        q2 = [(q.qtype, q.stem, q.answer) for q in make_questions(8, 1)]
        self.assertEqual(q1, q2)

    def test_questions_types_valid(self) -> None:
        valid = {"成因选择", "地貌判断", "沙漠配对", "防治措施匹配"}
        for q in make_questions(12, 3):
            self.assertIn(q.qtype, valid)

    def test_questions_stem_nonempty(self) -> None:
        for q in make_questions(12, 3):
            self.assertTrue(q.stem.strip())

    def test_questions_answer_nonempty(self) -> None:
        for q in make_questions(12, 3):
            self.assertTrue(q.answer.strip())

    def test_questions_count_min(self) -> None:
        self.assertEqual(len(make_questions(1, 1)), 1)

    def test_questions_count_max(self) -> None:
        self.assertEqual(len(make_questions(30, 1)), 30)

    def test_questions_count_zero(self) -> None:
        with self.assertRaises(ValueError):
            make_questions(0, 1)

    def test_questions_count_over_max(self) -> None:
        with self.assertRaises(ValueError):
            make_questions(31, 1)

    def test_questions_seed_over_max(self) -> None:
        with self.assertRaises(ValueError):
            make_questions(4, 2 ** 31)

    def test_questions_seed_negative(self) -> None:
        with self.assertRaises(ValueError):
            make_questions(4, -1)

    def test_questions_count_bool(self) -> None:
        with self.assertRaises(ValueError):
            make_questions(True, 1)


class TestRender(unittest.TestCase):
    """HTML 渲染。"""

    def test_render_cards_contains_title(self) -> None:
        self.assertIn("知识卡片", render_cards())

    def test_render_cards_contains_desert_names(self) -> None:
        html_text = render_cards()
        for d in DESERTS[:4]:
            self.assertIn(d.name, html_text)

    def test_render_cards_contains_measures(self) -> None:
        html_text = render_cards()
        for name, _ in PREVENTS:
            self.assertIn(name, html_text)

    def test_render_cards_contains_landform(self) -> None:
        html_text = render_cards()
        for name, _, _ in LANDFORMS:
            self.assertIn(name, html_text)

    def test_render_cards_parseable(self) -> None:
        check_parseable(render_cards())

    def test_render_sheet_parseable(self) -> None:
        check_parseable(render_sheet(make_questions(8, 1), True))

    def test_render_sheet_contains_stem(self) -> None:
        questions = make_questions(8, 1)
        html_text = render_sheet(questions, False)
        self.assertIn(questions[0].stem, html_text)

    def test_render_sheet_answers_included(self) -> None:
        questions = make_questions(8, 1)
        html_text = render_sheet(questions, True)
        self.assertIn("参考答案", html_text)
        self.assertIn(questions[0].answer, html_text)

    def test_render_sheet_no_answers(self) -> None:
        html_text = render_sheet(make_questions(8, 1), False)
        self.assertNotIn("参考答案", html_text)

    def test_render_sheet_empty_questions(self) -> None:
        html_text = render_sheet([], False)
        self.assertIn("练习纸", html_text)
        check_parseable(html_text)

    def test_render_demo_contains_svg(self) -> None:
        self.assertIn("<svg", render_demo())

    def test_render_demo_contains_oasis(self) -> None:
        html_text = render_demo()
        self.assertIn("绿洲", html_text)
        self.assertIn("分布", html_text)

    def test_render_demo_parseable(self) -> None:
        check_parseable(render_demo())


class TestCli(unittest.TestCase):
    """命令行冒烟与错误处理。"""

    def test_main_cause_success(self) -> None:
        code, out, err = run_main(["cause"])
        self.assertEqual(code, 0)
        self.assertIn("沙漠形成的主要原因", out)
        self.assertIn("分布规律", out)

    def test_main_landform_success(self) -> None:
        code, out, err = run_main(["landform", "--name", "沙丘"])
        self.assertEqual(code, 0)
        self.assertIn("地貌：沙丘", out)
        self.assertIn("形成", out)

    def test_main_landform_strip(self) -> None:
        code, out, err = run_main(["landform", "--name", " 绿洲 "])
        self.assertEqual(code, 0)
        self.assertIn("地貌：绿洲", out)

    def test_main_show_success(self) -> None:
        code, out, err = run_main(["show", "--name", "撒哈拉沙漠"])
        self.assertEqual(code, 0)
        self.assertIn("沙漠：撒哈拉沙漠", out)
        self.assertIn("位置", out)
        self.assertIn("面积", out)

    def test_main_desertification_success(self) -> None:
        code, out, err = run_main(["desertification"])
        self.assertEqual(code, 0)
        self.assertIn("荒漠化成因与危害", out)
        self.assertIn("人为", out)
        self.assertIn("自然", out)

    def test_main_prevent_success(self) -> None:
        code, out, err = run_main(["prevent", "--measure", "植树造林"])
        self.assertEqual(code, 0)
        self.assertIn("防治措施：植树造林", out)
        self.assertIn("说明", out)

    def test_main_quiz_success(self) -> None:
        code, out, err = run_main(["quiz", "--count", "3", "--seed", "1"])
        self.assertEqual(code, 0)
        self.assertIn("1.", out)
        self.assertIn("答案：", out)

    def test_main_quiz_seed_reproducible(self) -> None:
        code1, out1, err1 = run_main(["quiz", "--count", "5", "--seed", "7"])
        code2, out2, err2 = run_main(["quiz", "--count", "5", "--seed", "7"])
        self.assertEqual(code1, 0)
        self.assertEqual(code2, 0)
        self.assertEqual(out1, out2)

    def test_main_cards_writes_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "cards.html")
            code, out, err = run_main(["cards", "-o", path])
            self.assertEqual(code, 0)
            self.assertTrue(os.path.exists(path))
            with open(path, "r", encoding="utf-8") as f:
                check_parseable(f.read())

    def test_main_sheet_writes_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "sheet.html")
            code, out, err = run_main(["sheet", "--count", "6", "--seed", "2", "-o", path])
            self.assertEqual(code, 0)
            self.assertTrue(os.path.exists(path))

    def test_main_sheet_answers_writes_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "sheet.html")
            code, out, err = run_main(
                ["sheet", "--count", "6", "--seed", "2", "--answers", "-o", path]
            )
            self.assertEqual(code, 0)
            with open(path, "r", encoding="utf-8") as f:
                self.assertIn("参考答案", f.read())

    def test_main_sheet_no_answers(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "sheet.html")
            code, out, err = run_main(["sheet", "--count", "6", "-o", path])
            self.assertEqual(code, 0)
            with open(path, "r", encoding="utf-8") as f:
                self.assertNotIn("参考答案", f.read())

    def test_main_demo_writes_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "demo.html")
            code, out, err = run_main(["demo", "-o", path])
            self.assertEqual(code, 0)
            self.assertTrue(os.path.exists(path))
            with open(path, "r", encoding="utf-8") as f:
                check_parseable(f.read())

    def test_main_unknown_landform_returns_2(self) -> None:
        code, out, err = run_main(["landform", "--name", "冰斗"])
        self.assertEqual(code, 2)
        self.assertIn("错误：", err)
        self.assertIn("可选", err)

    def test_main_unknown_desert_returns_2(self) -> None:
        code, out, err = run_main(["show", "--name", "罗布泊"])
        self.assertEqual(code, 2)
        self.assertIn("错误：", err)
        self.assertIn("可选", err)

    def test_main_unknown_measure_returns_2(self) -> None:
        code, out, err = run_main(["prevent", "--measure", "围湖造田"])
        self.assertEqual(code, 2)
        self.assertIn("错误：", err)
        self.assertIn("可选", err)

    def test_main_invalid_count_returns_2(self) -> None:
        code, out, err = run_main(["quiz", "--count", "31", "--seed", "1"])
        self.assertEqual(code, 2)
        self.assertIn("错误：", err)

    def test_main_invalid_seed_returns_2(self) -> None:
        code, out, err = run_main(["sheet", "--count", "4", "--seed", "-1", "-o", "x.html"])
        self.assertEqual(code, 2)
        self.assertIn("错误：", err)

    def test_main_write_failure_returns_2(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "no_dir", "cards.html")
            code, out, err = run_main(["cards", "-o", path])
            self.assertEqual(code, 2)
            self.assertIn("错误：", err)

    def test_main_unknown_command_exits_2(self) -> None:
        with self.assertRaises(SystemExit) as cm:
            main(["bogus"])
        self.assertEqual(cm.exception.code, 2)

    def test_main_missing_argument_exits_2(self) -> None:
        with self.assertRaises(SystemExit) as cm:
            main(["landform"])
        self.assertEqual(cm.exception.code, 2)

    def test_main_help_exits_0(self) -> None:
        with self.assertRaises(SystemExit) as cm:
            main(["--help"])
        self.assertEqual(cm.exception.code, 0)


if __name__ == "__main__":
    unittest.main()
