# calib06 后六点 rchar 风险重估

结论：这是本地规划证据，不是科学结论，也不修改当前 rchar 公式。加入 calib06 后，三个描述性模型仍有很大的留一误差，不能据此选择模型或把任何单点外推当作安全保证。

## 范围和运行记录

- 固定公式仍为 `4 * (shard_bytes + map_bytes) + 512 MiB`；`formula_modified=false`、`model_selected=false`。
- 输入只包括六份已工程验收的本地 `parent_receipt.json`、冻结 `parents.csv` 和此前保存的四份 timeline capture。
- 没有连接服务器，没有打开 DB、地图、排除 JSON 或 `.npy`，没有运行 loader、模型或 GPU。
- 解释器：`C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`，Python 3.9.13，NumPy 2.0.2。
- 脚本第一次本地运行被继承五点模块的“必须恰好 5 份回执”保护条件拒绝，exit 1；当时脚本 SHA 为 `ca6af5e93c6233f3be41c966d4d10d530cf916edd266a3a5d19f3cd5ec5f88ae`，没有生成 JSON/CSV。随后只修正六点装载逻辑，公式和模型定义不变；成功版本 SHA 为 `e5908698ed158993dd1e1ac635447fdac99deea7f3088327361352855dd5f60f`。

## 第六点与汇总

- 新点：D0 `2021.09.28.08.05.03_veh-53`，436 条记录，`rchar=2,301,273,344 B`，固定上限比例 `0.8205075101`，每条记录 `5,278,149.87 B`。
- 六点每条记录 rchar 范围为 `4,762,147.74–12,387,396.86 B`，中位数 `5,526,317.72 B`，聚合 `sum(rchar)/sum(records)=5,654,956.53 B`。这些量包含每个父日志的固定启动和读取成本。
- 六点留一最大绝对相对误差：`const+records` 51.60%，`const+records+shard` 66.31%，`records+shard` 73.98%。虽然较五点的 63.80% / 71.20% / 80.34% 有所下降，误差仍然很大。

## 352 个 D0/V0/A 父日志的规划投影

以下只是两个记录数代理场景；A 的代理不等于正式 A 输入候选数。

| 记录数代理 | 模型 | 比例 > 0.8 | 比例 > 1.0 | 最大比例 |
|---|---|---:|---:|---:|
| 全角色 `valid_anchors_provisional` | `const+records` | 41 | 3 | 1.041 |
| 全角色 `valid_anchors_provisional` | `const+records+shard` | 55 | 7 | 1.112 |
| 全角色 `valid_anchors_provisional` | `records+shard` | 91 | 11 | 1.155 |
| A 用 `grid_points`，D0/V0 用 `valid_anchors_provisional` | `const+records` | 45 | 9 | 1.292 |
| A 用 `grid_points`，D0/V0 用 `valid_anchors_provisional` | `const+records+shard` | 60 | 11 | 1.248 |
| A 用 `grid_points`，D0/V0 用 `valid_anchors_provisional` | `records+shard` | 102 | 13 | 1.265 |

六点加入后，三个模型对高风险父日志数量仍明显分歧；不同模型相对五点结果也并非同向变化。因此本结果只强化“现公式可能阻挡一部分全量提取”的风险提示，不决定新公式系数，不解锁 calib04，也不授权后续服务器动作。

## 产物

- `RCHAR_SIX_POINT_REESTIMATE_V1.json`：SHA `cb89fc876c3d54297345189d5e16e143a18cbe49d8a7590784bdc5c27e597984`。
- `RCHAR_SIX_POINT_POINTS_V1.csv`：SHA `51a696f19d32b71f6b657eb77ec14dd62078291e8ac3431e937cb30ad00d8d53`。

