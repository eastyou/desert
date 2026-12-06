# -*- coding: utf-8 -*-
"""沙漠知识数据：成因、地貌、著名沙漠、荒漠化与防治措施。

模块加载时执行数据校验：沙漠名称、地貌名称、防治措施名称互不重复，
所有字段非空，否则抛出中文 ValueError。
"""

from dataclasses import dataclass
from typing import List, Tuple

from .data_bank import (
    CAUSE_QUESTIONS,
    DESERT_QUESTIONS,
    LANDFORM_QUESTIONS,
    PREVENT_QUESTIONS,
    QUIZ_BANK,
)


@dataclass
class Desert:
    """一座著名沙漠的知识条目。"""

    name: str
    location: str
    area: str
    climate: str
    feature: str


@dataclass
class QuizItem:
    """一道四选一选择题。"""

    question: str
    options: List[str]
    answer: str
    answer_index: int


@dataclass
class Question:
    """练习纸上的一道题。"""

    qtype: str
    stem: str
    answer: str


# ---------- 沙漠成因与分布规律 ----------

CAUSES: List[str] = [
    "气候干旱：降水量稀少，年降水量多在 250 毫米以下，难以维持植被生长。",
    "蒸发强烈：太阳辐射强、气温高，水分蒸发旺盛，土壤水分入不敷出。",
    "风力强劲：大风天气频繁，风蚀作用强烈，细粒物质被吹蚀搬运，留下粗砂与砾石。",
    "植被稀少：降水少使天然植被稀疏，地面失去固定沙土的能力，沙源不断活化。",
    "地势与环流：位于大陆内部或受副热带高压控制，暖湿气流难以到达，降水稀少。",
]

DISTRIBUTION: str = (
    "分布规律：世界沙漠多位于南北回归线附近的大陆内部与大陆西岸，"
    "如撒哈拉、阿拉伯、纳米布、阿塔卡马等；此外，远离海洋的大陆内部也易形成沙漠。"
)

# ---------- 沙漠地貌 ----------

LANDFORMS: List[Tuple[str, str, str]] = [
    (
        "沙丘",
        "沙丘是由风力搬运的沙子堆积形成的小丘状地貌，常见的新月形沙丘迎风坡缓、背风坡陡。",
        "干旱区风力强劲，沙子被风搬运，遇到障碍或风速减弱时堆积；随盛行风向移动，形成连绵沙丘。",
    ),
    (
        "砾漠",
        "砾漠又称戈壁，地表以砾石和粗砂为主，细粒物质已被风搬运走，地面平坦开阔。",
        "风力将细沙吹蚀搬运后，留下较粗的砾石和砂砾覆盖地表，长期风蚀作用下形成砾漠。",
    ),
    (
        "绿洲",
        "绿洲是沙漠中水源充足、植物繁茂、适合人居住的肥沃地区，多分布在沙漠边缘或河流沿岸。",
        "高山冰雪融水、地下水或河流水补给充足，水分条件好，植被生长旺盛，形成绿洲。",
    ),
    (
        "雅丹",
        "雅丹是风蚀作用形成的垄槽相间地貌，垄脊与沟槽平行排列，形态奇特。",
        "干旱区湖泊沉积物或地层在干裂后被强风吹蚀，松软部分被侵蚀成槽，坚硬部分残留成垄。",
    ),
]

# ---------- 世界著名沙漠 ----------

DESERTS: List[Desert] = [
    Desert(
        name="撒哈拉沙漠",
        location="非洲北部，横跨阿尔及利亚、利比亚、埃及等十多个国家",
        area="约 906 万平方千米，是世界上面积最大的热带沙漠",
        climate="热带沙漠气候，极端干旱炎热，年降水量不足 100 毫米",
        feature="沙丘连绵，沙漠边缘分布绿洲；地下石油与天然气资源丰富",
    ),
    Desert(
        name="阿拉伯沙漠",
        location="亚洲西南部的阿拉伯半岛上",
        area="约 233 万平方千米",
        climate="热带沙漠气候，炎热干燥，降水稀少，昼夜温差大",
        feature="石油资源极为丰富，骆驼是当地传统交通工具，绿洲沿地下水分布",
    ),
    Desert(
        name="戈壁沙漠",
        location="中国北部与蒙古国南部，横跨两国边境",
        area="约 130 万平方千米",
        climate="温带大陆性气候，冬冷夏热，降水少且集中",
        feature="以砾石与砂质荒漠为主，大风频繁，是我国沙尘暴的重要沙源地",
    ),
    Desert(
        name="塔克拉玛干沙漠",
        location="中国新疆维吾尔自治区塔里木盆地中部",
        area="约 33 万平方千米，是中国最大的沙漠",
        climate="温带大陆性干旱气候，降水极少、蒸发强烈，冬季寒冷",
        feature="以流动沙丘为主，被称为「死亡之海」；盆地边缘有绿洲，油气资源丰富",
    ),
    Desert(
        name="纳米布沙漠",
        location="非洲西南部，纳米比亚大西洋沿岸",
        area="约 8 万平方千米，是世界上最古老的沙漠之一",
        climate="受沿岸寒流影响，异常干燥少雨，多雾",
        feature="沙丘高大呈红色，沿海雾中生存有奇特动植物，如千岁兰",
    ),
    Desert(
        name="卡拉哈里沙漠",
        location="非洲南部，覆盖博茨瓦纳、纳米比亚等国",
        area="约 90 万平方千米",
        climate="半干旱气候，降水有季节性，夏季较热",
        feature="以沙质平原为主，局部为草原与灌木，栖息着众多野生动物",
    ),
    Desert(
        name="维多利亚大沙漠",
        location="澳大利亚中西部内陆",
        area="约 35 万平方千米",
        climate="热带沙漠气候，高温干燥，降水稀少",
        feature="以红褐色沙丘与平顶山为特色，人烟稀少",
    ),
    Desert(
        name="阿塔卡马沙漠",
        location="南美洲智利北部，安第斯山脉与太平洋之间",
        area="约 18 万平方千米",
        climate="极为干旱，是世界上降水最少的沙漠，年降水量不足 15 毫米",
        feature="部分地区数十年无降水；是天文观测的理想之地，蕴藏丰富锂矿",
    ),
    Desert(
        name="莫哈韦沙漠",
        location="美国西南部，加利福尼亚州与内华达州境内",
        area="约 12.4 万平方千米",
        climate="沙漠气候，昼夜温差大，降水稀少",
        feature="以约书亚树和干涸湖床闻名，包含著名的死亡谷",
    ),
    Desert(
        name="卢特沙漠",
        location="亚洲伊朗东南部",
        area="约 5.2 万平方千米",
        climate="极端炎热干旱，曾测到地球表面最高气温纪录",
        feature="拥有大片盐漠与雅丹风蚀地貌，沙丘色彩多变",
    ),
]

# ---------- 荒漠化成因与危害 ----------

DESERTIFICATION: List[Tuple[str, str]] = [
    (
        "人为原因：过度放牧，牲畜大量啃食并踩踏植被，草地严重退化。",
        "危害：植被破坏后地表裸露，风蚀加剧，土地生产力明显下降。",
    ),
    (
        "人为原因：过度开垦，在干旱半干旱地区盲目开荒种粮。",
        "危害：土壤失去植被保护，肥力迅速下降，最终弃耕退化为荒漠。",
    ),
    (
        "人为原因：过度砍伐，滥伐森林与灌木用作燃料或开垦用地。",
        "危害：水土流失与风蚀加剧，沙丘活化，绿洲面积不断缩小。",
    ),
    (
        "自然原因：气候干旱，降水稀少且年际变率大。",
        "危害：在干旱条件下，脆弱的生态环境一旦被破坏就难以自然恢复。",
    ),
    (
        "自然原因：大风频繁，风力强劲，风蚀与沙埋作用强烈。",
        "危害：风蚀带走表层沃土，沙丘前移掩埋农田、道路与村庄。",
    ),
]

# ---------- 荒漠化防治措施 ----------

PREVENTS: List[Tuple[str, str]] = [
    ("植树造林", "在沙漠边缘与沙化土地营造防护林带，提高植被覆盖率，用树木根系固定沙土、降低风速。"),
    ("退耕还林还草", "把不适宜耕种的沙化耕地退出来，恢复林草植被，让土地休养生息。"),
    ("合理放牧", "控制载畜量，实行轮牧、休牧与围栏封育，防止草场超载退化。"),
    ("节水灌溉", "推广滴灌、喷灌等节水技术，提高水资源利用率，减少灌溉用水浪费。"),
    ("工程固沙", "用草方格、石方格、黏土沙障等工程措施固定流动沙丘，为植被恢复创造条件。"),
    ("风沙源治理", "针对沙尘暴与风沙的主要源头地区，实施封沙育林育草、营造防护林等综合治理。"),
    ("封沙育林育草", "对沙化严重区域实行封禁，依靠自然恢复与人工促进相结合，逐步恢复植被。"),
    ("调整产业结构", "发展节水农业、特色林果与生态旅游，减少对土地资源的过度索取。"),
]

# ---------- 模块加载校验 ----------

def _validate_data() -> None:
    """校验内置数据：名称互不重复且字段非空，违规抛出中文 ValueError。"""
    desert_names = [d.name for d in DESERTS]
    if len(desert_names) != len(set(desert_names)):
        raise ValueError("内置沙漠名称存在重复")
    for d in DESERTS:
        for field in (d.name, d.location, d.area, d.climate, d.feature):
            if not field.strip():
                raise ValueError("内置沙漠数据存在空字段：%s" % d.name)
    landform_names = [item[0] for item in LANDFORMS]
    if len(landform_names) != len(set(landform_names)):
        raise ValueError("内置地貌名称存在重复")
    for name, desc, form in LANDFORMS:
        if not (name.strip() and desc.strip() and form.strip()):
            raise ValueError("内置地貌数据存在空字段：%s" % name)
    measure_names = [item[0] for item in PREVENTS]
    if len(measure_names) != len(set(measure_names)):
        raise ValueError("内置防治措施名称存在重复")
    for name, note in PREVENTS:
        if not (name.strip() and note.strip()):
            raise ValueError("内置防治措施数据存在空字段：%s" % name)
    for cause in CAUSES:
        if not cause.strip():
            raise ValueError("内置沙漠成因存在空条目")
    if not DISTRIBUTION.strip():
        raise ValueError("内置沙漠分布规律为空")
    for reason, harm in DESERTIFICATION:
        if not (reason.strip() and harm.strip()):
            raise ValueError("内置荒漠化数据存在空字段")
    for question, answer, distractors in QUIZ_BANK:
        options = [answer] + list(distractors)
        if len(options) != len(set(options)):
            raise ValueError("四选一题库选项存在重复：%s" % question)
        if not question.strip() or not answer.strip():
            raise ValueError("四选一题库存在空字段")
    for bank in (CAUSE_QUESTIONS, LANDFORM_QUESTIONS, DESERT_QUESTIONS, PREVENT_QUESTIONS):
        for stem, answer in bank:
            if not stem.strip() or not answer.strip():
                raise ValueError("练习纸题库存在空字段")


_validate_data()
