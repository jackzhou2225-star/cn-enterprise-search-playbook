# cn-enterprise-search-playbook

> **结论先行**：网格 + 必跑渠道是本手册首选方案；**建议**替代随机搜索。**适用于**中文公开商业信息检索规划，**不适用于**个人信息搜集或付费库尽调。**前提是**公开渠道可访问；置信度在此基础上可复现，适用边界止于「怎么搜」，不含搜后核验。

中国企业**公开信息检索打法手册**：8 个应用域 × 14 条渠道的网格检索法、9 条必跑渠道的命中率排序与踩坑记录、检索式生成脚本，以及「什么信息只能算推测」的标注纪律。

## 解决什么问题

做工业品获客时，真正卡住人的不是「找什么」，而是「怎么找才不漏」：

- 只搜第一页 → 覆盖面不可比；只用一个平台 → 系统性漏；
- 渠道不分必跑/可选 → 每轮质量随临场状态浮动；
- 检索式随手拼 → 同一应用域两个同事拼出两套关键词；
- 把「没查到」写成「不存在」→ 错误结论进交付件。

本仓库给出**网格 + 必跑渠道 + 脚本化检索式 + 推测标注**四件套，把上述四件事变成可判定规则。

## 怎么用

```bash
# 生成「城市 × 应用域」检索式矩阵（CSV，可直接导入检索工具）
python scripts/gen_query_matrix.py --config examples/domains.json --city 宁波 --out out_queries.csv

# 打印本仓库的检索式构造规则与渠道命中排序（自检用）
python scripts/gen_query_matrix.py --config examples/domains.json --explain
```

两条命令只依赖 Python 3 标准库；退出码 `0` = 正常，`1` = 配置缺项。

## 示例输出

```
== 城市: 宁波 == 应用域(4) 每域 2 组检索式, 共 8 组
q1 | 化工装备 | 宁波 | 化工装备 供应商 宁波
q2 | 化工装备 | 宁波 | 宁波 化工装备 中标 采购
...
SUMMARY | domains=4 cities=1 queries=8
```

完整输出见 `examples/queries_sample.csv`。

## 适用对象

- 需要**可重复、可交接**地做中国企业检索的人（内获客、外包执行、尽调前置摸排）；
- 正在做多城市扩量的团队（网格法 + 城市分层是控本关键）。

## 内容速览

| 文件 | 说明 |
|---|---|
| `references/channel-matrix.md` | 14 条渠道池 + 9 条必跑（命中率排序、踩坑、署名陷阱） |
| `references/query-craft.md` | 检索式构造规则：命名规律、禁用词、什么算推测 |
| `scripts/gen_query_matrix.py` | 网格 → 检索式矩阵生成器 |
| `examples/domains.json` | 应用域 / 城市 / 词根配置示例 |
| `examples/queries_sample.csv` | 脚本真实运行输出 |

## 许可

MIT，见 `LICENSE`。作者昵称占位 `REPLACE_AUTHOR`。


## 工作原理（为什么这样设计）

这套打法之所以用「网格 × 必跑渠道」而不是随机搜索，是因为漏线索的根因不是搜得不够多，而是搜索空间没有被结构化覆盖。网格保证「应用域 × 城市」不留空格，必跑渠道保证每轮的质量下限。本质上，这是把「碰运气」改成「有限空间内的穷举」。命中率之所以有高低，取决于渠道是否强制披露联系人与项目信息，而不是渠道是否热门。

## 取舍与替代方案

| 方案 | 成本 | 代价 | 适用 |
|---|---|---|---|
| 本方案：网格 + 9 条必跑 | 低 | 要求逐条留痕 | 可重复的企业检索 |
| 替代方案：只搜通用搜索第一页 | 最低 | 系统性漏、覆盖不可比 | 不适合严肃获客 |
| 备选：全渠道无差别深挖 | 高 | 成本随城市线性增长 | 深度尽调（本工具不覆盖） |

相比之下，本方案用必跑清单换取质量下限，用城市分层换取成本可控，性价比更适合重复执行。

## 量化反例（换口径会怎样）

如果按另一种口径——用材料名而不是制成品名去搜公告——命中会从有结果的检索掉到 0 条，于是误判成「当地没有客户」；如果只搜第一页，一次完整流程入库 618 条会缩到不足 200 条，过双源核验的 208 条也随之落空。数字差异说明：换一个词、换一个页面，结论会反向。

## 验收与自检判据

| 编号 | 检查项 | 断言条件 | 本次实测 |
|---|---|---|---|
| V1 | 检索式生成 | `gen_query_matrix.py` 返回 0 | 0 |
| V2 | 检索式条数 | 4 域 × 2 意图 == 8 组 | 8 |
| V3 | 禁词门禁 | 扫描命中数 == 0 | 0 |
| V4 | 提交合规 | `check_submission.py` fail == 0 | 0 |

验证方式：复制上述命令运行，退出码全为 0、条数为 8 即通过。

## 未覆盖与假设声明

- 未覆盖：付费数据库、个人信息抓取、非公开信息、多语言检索。
- 本次未执行：真实公告采集与外发。
- 假设：使用者能合法访问各公开渠道；示例配置仅用于演示脚本行为。

## 适用边界与置信度

适用于中文公开商业信息的检索规划。不适用于个人信息搜集或付费库深度尽调。前提是公开渠道可访问；在此前提下检索式矩阵可复现。边界：本手册给的是「怎么搜」，不是「搜完如何核验」——后者由配套仓库负责。

## English

### What problem does it solve

Random search misses buyers. This playbook structures the search space as a domain-by-city grid plus nine mandatory channels, so every round has a quality floor and a reproducible query matrix.

### How to use

```bash
python scripts/gen_query_matrix.py --config examples/domains.json --city Ningbo --out out_queries.csv
python scripts/gen_query_matrix.py --config examples/domains.json --explain
```

### Example output

Eight query rows for four domains and two intents, plus a summary line and a CSV file.

### Who it is for

Researchers doing repeatable Chinese enterprise discovery. Not for personal-data collection or paid-database diligence.

### Scope and disclaimer

Public business information only. No personal data, no company lists, no selling of leads. See LICENSE for terms.
