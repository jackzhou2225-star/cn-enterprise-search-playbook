#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""按「城市 × 应用域 × 意图」生成检索式矩阵。

用法：
  python gen_query_matrix.py --config examples/domains.json --city 宁波 --out out_queries.csv
  python gen_query_matrix.py --config examples/domains.json --explain
退出码：0 = 正常；1 = 配置缺项；2 = 用法或读取错误
"""
import argparse
import csv
import json
import os
import sys


def explain():
    print("== 检索式构造规则 ==")
    print("槽位: [应用域词] + [城市词] + [意图词] + [限定词]")
    print("每域意图组: q1供给侧 / q2采购侧 / q3资质侧 / q4关系侧 / q5研发侧")
    print("禁用词: 材料名与产品内部代号、项目代号、价格类交易词")
    print("结论状态: 已证实(可核对出处) / 推测(【推测·待查证】+依据+检索线索)")
    print("空结果写法: 本轮未检索到可公开核实的联系方式（检索结论，非事实断言）")
    print("必跑渠道排序（实测命中率）: 环评公示 > 上市公司公开信息 > 招投标公告")
    print("   > 协会/展会名录 > 官网分机 > 招聘 > 专利发明人 > 行业平台 > 主管部门")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--city", default="")
    ap.add_argument("--out", default="")
    ap.add_argument("--explain", action="store_true")
    a = ap.parse_args()
    if a.explain:
        explain()
        return 0
    if not os.path.exists(a.config):
        print("找不到配置: " + a.config)
        return 2
    with open(a.config, "r", encoding="utf-8") as fh:
        cfg = json.load(fh)
    domains = cfg.get("domains") or []
    cities = cfg.get("cities") or []
    intents = cfg.get("intents") or []
    if not domains or not cities or not intents:
        print("配置缺项：需要 domains / cities / intents")
        return 1
    city = a.city or cities[0]
    rows = []
    print("== 城市: %s == 应用域(%d) 每域 %d 组检索式, 共 %d 组"
          % (city, len(domains), len(intents), len(domains) * len(intents)))
    for d in domains:
        for it in intents:
            words = it.get("words") or []
            q = " ".join([d, city] + list(words))
            rows.append({"query_id": "%s-%s" % (it.get("key", "q"), d),
                         "domain": d, "city": city, "query": q})
            print("%s | %s | %s | %s" % (it.get("key", "q"), d, city, q))
    print("SUMMARY | domains=%d cities=1 queries=%d" % (len(domains), len(rows)))
    if a.out:
        with open(a.out, "w", encoding="utf-8-sig", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=["query_id", "domain", "city", "query"])
            w.writeheader()
            for r in rows:
                w.writerow(r)
        print("WROTE " + a.out + " rows=" + str(len(rows)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
