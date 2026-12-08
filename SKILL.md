---
name: cn-enterprise-search-playbook
display_name: 中国企业检索打法
description: A practical playbook for finding Chinese enterprises from public sources: an 8-domain by 14-channel search grid, nine mandatory channels ranked by hit rate, query rules, strict labeling of inference.
description_zh: 中国企业公开信息检索打法手册：8 应用域 × 14 渠道网格、9 条必跑渠道命中率排序、检索式构造规则与推测标注纪律。
description_en: Practical playbook for Chinese enterprise discovery from public sources: domain-by-channel grid, ranked mandatory channels, query rules, and evidence labeling.
version: 1.0.0
author: REPLACE_AUTHOR
category: sales-research
examples_zh:
  - 给我一套检索式，把某城市的某类企业捞出来
  - 哪个渠道最容易拿到能打通的联系人
  - 搜不到的信息能不能写进结论
---

# 中国企业检索打法

## 核心结构：网格 + 必跑

**网格**：应用域（8 个）× 城市。网格扫描**不允许留空格**——留空即等于放弃该类买家。
**必跑渠道**：渠道池 14 条，其中 9 条设为必跑，每轮跑完并在交付件留痕「命中/未命中 + 结论 + 出处」。

## 六条纪律

1. **不只搜第一页**：单一搜索结果页的覆盖面无法支撑任何「最全」结论；
2. **不用归类标签充当来源**：来源必须可核对到具体页面/公告/编号；
3. **没查到 ≠ 不存在**：写「未检索到」，不写「没有」；
4. **推测必须标注**：写「最合理推测 + 依据 + 检索线索」并标【推测 · 待查证】，宁可标推测，绝不编事实；
5. **联系人角色要标**：技术口/采购口/人事口不能混；人事口排位压到最后；
6. **成本随城市数线性增长**：做城市分层（主城深、周边浅），不分层就是纯线性烧。

## 检索式构造（脚本化）

```bash
python scripts/gen_query_matrix.py --config examples/domains.json --city 宁波 --out out_queries.csv
```

每组检索式 = 域词 × 城市词 × 意图词（供应商 / 中标 采购 / 环评 公示 / 会员 名录 / 专利 发明人）。

## 与其它仓库的关系

- 口径（产品画像、应用域、必跑渠道、交付字段）配置化：`industry-lead-config`；
- 检索结果的多源核验与打分：`b2b-lead-verify`。

本仓库只讲**怎么搜**，不讲**搜完之后怎么核**。
