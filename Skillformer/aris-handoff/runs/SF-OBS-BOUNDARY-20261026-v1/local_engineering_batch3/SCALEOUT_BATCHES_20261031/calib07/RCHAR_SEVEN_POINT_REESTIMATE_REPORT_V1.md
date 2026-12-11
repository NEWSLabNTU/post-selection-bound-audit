# calib07 后七点 rchar 风险重估

结论：这是本地规划证据，不是科学结论，也不修改当前 rchar 公式。加入 calib07 后，三个描述性模型仍明显不稳定；其中最简单的 `const+records` 模型留一误差反而显著增大。因此不能据此选择模型，或把任一单点外推当作安全保证。

## 范围和运行记录

- 固定公式仍为 `4 * (shard_bytes + map_bytes) + 512 MiB`；`formula_modified=false`、`model_selected=false`。
- 输入只包括七份已工程验收的本地 `parent_receipt.json`、冻结 `parents.csv` 和此前保存的四份 timeline capture。
- 没有连接服务器，没有打开 DB、地图、排除 JSON 或 `.npy`，没有运行 loader、模型或 GPU。
- 解释器：`C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`，Python 3.9.13，NumPy 2.0.2。
- 脚本一次成功，exit 0；没有改公式或重试。

## 第七点与汇总

- 新点：V0 `2021.06.12.11.48.53_veh-35`，1,022 条记录，`rchar=8,600,393,467 B`，固定上限比例 `0.5618969294`，每条记录 `8,415,257.80 B`。
- 七点每条记录 rchar 范围为 `4,762,147.74–12,387,396.86 B`，中位数 `5,774,485.56 B`，聚合 `sum(rchar)/sum(records)=7,106,849.42 B`。这些量包含每个父日志的固定启动和读取成本。
- 七点留一最大绝对相对误差：`const+records` 158.85%，`const+records+shard` 38.36%，`records+shard` 47.92%。对应六点值是 51.60% / 66.31% / 73.98%；变化方向不一致，说明七点仍不足以稳定决定模型。

## 352 个 D0/V0/A 父日志的规划投影

以下只是两个记录数代理场景；A 的代理不等于正式 A 输入候选数。

| 记录数代理 | 模型 | 比例 > 0.8 | 比例 > 1.0 | 最大比例 |
|---|---|---:|---:|---:|
| 全角色 `valid_anchors_provisional` | `const+records` | 140 | 69 | 1.578 |
| 全角色 `valid_anchors_provisional` | `const+records+shard` | 46 | 5 | 1.072 |
| 全角色 `valid_anchors_provisional` | `records+shard` | 50 | 6 | 1.100 |
| A 用 `grid_points`，D0/V0 用 `valid_anchors_provisional` | `const+records` | 155 | 85 | 1.943 |
| A 用 `grid_points`，D0/V0 用 `valid_anchors_provisional` | `const+records+shard` | 49 | 9 | 1.245 |
| A 用 `grid_points`，D0/V0 用 `valid_anchors_provisional` | `records+shard` | 54 | 10 | 1.284 |

三个模型对高风险父日志数量的分歧很大，且新点使最简单模型的结果发生大幅变化。本结果只继续支持“现公式可能阻挡一部分全量提取”的风险提示；不决定新公式系数，不改变用户已经采纳的方向 2，不解锁 calib04，也不授权后续服务器动作。

## 产物

- `rchar_seven_point_reestimate_v1.py`：SHA `b2ce3a1f52d81f3fa732ce7d02526f2ae5ea4452dfa7edc37c88a4f4332f987e`。
- `RCHAR_SEVEN_POINT_REESTIMATE_V1.json`：SHA `3fbc19cc5935baeb3c4c5ffb435903f4eb739f4ea63f46ce257f8bd8cad935e4`。
- `RCHAR_SEVEN_POINT_POINTS_V1.csv`：SHA `4f22333023ab74bfff3ad4905e427c59b162ed095cccccb0e964aa72ee659541`。
