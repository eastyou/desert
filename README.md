# desert

[![CI](https://github.com/eastyou/desert/actions/workflows/ci.yml/badge.svg)](https://github.com/eastyou/desert/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.9%2B-brightgreen.svg)](pyproject.toml)

desert 是面向初中地理的「沙漠」命令行工具与库。它内置沙漠形成的主要原因与分布规律、沙漠地貌（沙丘、砾漠、绿洲、雅丹）、世界著名沙漠（撒哈拉、阿拉伯、戈壁、塔克拉玛干、纳米布等 10 座，各含位置、面积、气候特点与特征）、荒漠化的成因与危害，以及 8 种防治措施，可生成四选一练习题、知识卡片、A4 练习纸与演示页。

## 特性

- 输出沙漠形成的主要原因（气候干旱、蒸发强烈等）与分布规律（多位于南北回归线附近的大陆内部与大陆西岸）。
- 内置 4 种沙漠地貌（沙丘、砾漠、绿洲、雅丹），每种含描述与形成过程。
- 内置 10 座世界著名沙漠（撒哈拉、阿拉伯、戈壁、塔克拉玛干、纳米布、卡拉哈里、维多利亚、阿塔卡马、莫哈韦、卢特），各含位置、面积、气候与特征。
- 输出荒漠化成因（人为：过度放牧、开垦、砍伐；自然：气候干旱、大风）与危害。
- 内置 8 种防治措施（植树造林、退耕还林还草、合理放牧、节水灌溉、工程固沙、风沙源治理等）。
- 生成四选一练习题（成因、地貌、沙漠名、防治），选项互不相同且含正确答案，同一随机种子结果一致。
- 生成沙漠知识卡与防治措施卡混合的知识卡片 HTML、A4 练习纸 HTML（可选答案页）与含沙漠分布、绿洲形成 SVG 的演示页。
- 模块加载时校验内置数据（名称互不重复、字段非空），全部输入做合法性校验，非法输入输出中文错误信息并返回退出码 2。
- 零第三方依赖，仅用 Python 标准库，兼容 Python 3.9 及以上版本。

## 安装

```bash
pip install .
```

也可以不安装，直接在仓库目录运行：

```bash
python3 -m desert --help
```

## 使用

```bash
$ python3 -m desert cause
沙漠形成的主要原因：
1. 气候干旱：降水量稀少，年降水量多在 250 毫米以下，难以维持植被生长。
2. 蒸发强烈：太阳辐射强、气温高，水分蒸发旺盛，土壤水分入不敷出。
3. 风力强劲：大风天气频繁，风蚀作用强烈，细粒物质被吹蚀搬运，留下粗砂与砾石。
4. 植被稀少：降水少使天然植被稀疏，地面失去固定沙土的能力，沙源不断活化。
5. 地势与环流：位于大陆内部或受副热带高压控制，暖湿气流难以到达，降水稀少。
分布规律：世界沙漠多位于南北回归线附近的大陆内部与大陆西岸，如撒哈拉、阿拉伯、纳米布、阿塔卡马等；此外，远离海洋的大陆内部也易形成沙漠。

$ python3 -m desert landform --name 沙丘
地貌：沙丘
描述：沙丘是由风力搬运的沙子堆积形成的小丘状地貌，常见的新月形沙丘迎风坡缓、背风坡陡。
形成：干旱区风力强劲，沙子被风搬运，遇到障碍或风速减弱时堆积；随盛行风向移动，形成连绵沙丘。

$ python3 -m desert show --name 撒哈拉沙漠
沙漠：撒哈拉沙漠
位置：非洲北部，横跨阿尔及利亚、利比亚、埃及等十多个国家
面积：约 906 万平方千米，是世界上面积最大的热带沙漠
气候：热带沙漠气候，极端干旱炎热，年降水量不足 100 毫米
特征：沙丘连绵，沙漠边缘分布绿洲；地下石油与天然气资源丰富

$ python3 -m desert desertification
荒漠化成因与危害：
1. 人为原因：过度放牧，牲畜大量啃食并踩踏植被，草地严重退化。
   危害：植被破坏后地表裸露，风蚀加剧，土地生产力明显下降。
2. 人为原因：过度开垦，在干旱半干旱地区盲目开荒种粮。
   危害：土壤失去植被保护，肥力迅速下降，最终弃耕退化为荒漠。
3. 人为原因：过度砍伐，滥伐森林与灌木用作燃料或开垦用地。
   危害：水土流失与风蚀加剧，沙丘活化，绿洲面积不断缩小。
4. 自然原因：气候干旱，降水稀少且年际变率大。
   危害：在干旱条件下，脆弱的生态环境一旦被破坏就难以自然恢复。
5. 自然原因：大风频繁，风力强劲，风蚀与沙埋作用强烈。
   危害：风蚀带走表层沃土，沙丘前移掩埋农田、道路与村庄。

$ python3 -m desert prevent --measure 植树造林
防治措施：植树造林
说明：在沙漠边缘与沙化土地营造防护林带，提高植被覆盖率，用树木根系固定沙土、降低风速。

$ python3 -m desert quiz --count 3 --seed 1
1. 沙漠中水分收支失衡的主要原因是？
   A. 降水少而蒸发弱
   B. 气温低而降水多
   C. 降水多而蒸发强
   D. 降水少而蒸发强
   答案：D
2. 中国最大的沙漠是？
   A. 塔克拉玛干沙漠
   B. 腾格里沙漠
   C. 毛乌素沙地
   D. 科尔沁沙地
   答案：A
3. 地表以砾石和粗砂为主、细粒物质被风搬走的荒漠叫做？
   A. 绿洲
   B. 盐湖
   C. 沙丘
   D. 砾漠（戈壁）
   答案：D

$ python3 -m desert cards -o cards.html
已生成：cards.html

$ python3 -m desert sheet --count 8 --seed 1 -o sheet.html --answers
已生成：sheet.html

$ python3 -m desert demo -o demo.html
已生成：demo.html
```

### 参数

| 子命令 | 参数 | 说明 | 范围 |
| --- | --- | --- | --- |
| cause | 无 | 输出沙漠成因与分布规律 | - |
| landform | --name | 地貌名称 | 沙丘/砾漠/绿洲/雅丹 |
| show | --name | 沙漠名称 | 内置 10 座著名沙漠 |
| desertification | 无 | 输出荒漠化成因与危害 | - |
| prevent | --measure | 防治措施名称 | 内置 8 种措施 |
| quiz | --count | 题目数量 | 1~30，默认 10 |
| quiz | --seed | 随机种子 | 0~2147483647，默认 1 |
| cards | -o, --output | 输出文件 | 默认 cards.html |
| sheet | --count | 题目数量 | 1~30，默认 8 |
| sheet | --seed | 随机种子 | 0~2147483647，默认 1 |
| sheet | --answers | 附带参考答案页 | 开关 |
| sheet | -o, --output | 输出文件 | 默认 sheet.html |
| demo | -o, --output | 输出文件 | 默认 demo.html |

未知的 --name 或 --measure 会抛出中文 ValueError 并列出可选值。

### 退出码

| 退出码 | 含义 |
| --- | --- |
| 0 | 成功 |
| 2 | 输入非法或写文件失败（同时向 stderr 输出「错误：…」） |

## 作为库使用

```python
import desert
from desert import Desert, QuizItem

# 查询地貌与著名沙漠
landform = desert.find_landform("绿洲")          # (名称, 描述, 形成)
sahara: Desert = desert.find_desert("撒哈拉沙漠")
print(sahara.location)                            # 非洲北部，横跨阿尔及利亚…

# 查询防治措施
print(desert.prevent_info("工程固沙"))

# 生成练习题（同一 seed 结果一致）
items: List[QuizItem] = desert.make_quiz(count=10, seed=1)
questions = desert.make_questions(count=8, seed=1)

# 渲染 HTML
cards_html = desert.render_cards()
sheet_html = desert.render_sheet(questions, answers=True)
demo_html = desert.render_demo()
```

## 开发与测试

仓库使用 Python 标准库与内置 unittest，零第三方依赖：

```bash
python3 -m unittest discover -s tests -v
```

共 114 个测试用例，覆盖知识数据校验（名称互不重复、字段非空）、正常值与边界（0、负数、超范围、空输入、未知名称）、
main 返回 2 且 stderr 含「错误：」、HTML/SVG 可被 html.parser 解析、
随机种子可复现以及全部 9 个子命令。已在 Python 3.9.6 与 3.15.2 两个解释器上通过。

## License

[MIT](LICENSE) © 2026 eastyou
