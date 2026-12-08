# 示例输出（脚本真实运行结果）

```
$ python scripts/gen_query_matrix.py --config examples/domains.json --city 宁波 --out examples/queries_sample.csv
== 城市: 宁波 == 应用域(4) 每域 2 组检索式, 共 8 组
q1 | 化工装备 | 宁波 | 化工装备 宁波 供应商 厂家
q2 | 化工装备 | 宁波 | 化工装备 宁波 中标 采购
q1 | 食品包装机械 | 宁波 | 食品包装机械 宁波 供应商 厂家
q2 | 食品包装机械 | 宁波 | 食品包装机械 宁波 中标 采购
q1 | 新能源电池材料 | 宁波 | 新能源电池材料 宁波 供应商 厂家
q2 | 新能源电池材料 | 宁波 | 新能源电池材料 宁波 中标 采购
q1 | 半导体设备 | 宁波 | 半导体设备 宁波 供应商 厂家
q2 | 半导体设备 | 宁波 | 半导体设备 宁波 中标 采购
SUMMARY | domains=4 cities=1 queries=8
WROTE examples/queries_sample.csv rows=8
```

退出码: 0
