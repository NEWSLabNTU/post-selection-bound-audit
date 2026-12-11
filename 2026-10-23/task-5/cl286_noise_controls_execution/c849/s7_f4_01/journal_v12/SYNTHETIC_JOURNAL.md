# Synthetic S7 access journal; no operational records

## 第 1 条（CL286 修订 04，BASE1，synthetic）

CL286-amendment04/0000000000000000000000000000000000000000000000000000000000000000/BASE1

上条 0，追加前 SHA-256 184bea4fce36108e6aad180ec915283cea0881a913153666faf0c001b7f813f8。

控制端追加时间：synthetic-baseline-clock

范围：N2 打分（ε = None m，幅度序号 None）。用途：N2 相对自身 S0′ 打分；解锁用途 scoring。
依据：

- 修订 04 冻结：None；SHA-256 0000000000000000000000000000000000000000000000000000000000000000；签署时间 None。
读取路径：241，None；驱动 SHA-256 None。
H5Truth(None, None, None, 'scoring', unlock)。
unlock：None；SHA-256 None。check_split 返回：null。
H5 期望 SHA-256：None；实测：本角色不重复核验；以 A1 为准或尚未取得。
本角色输入路径与 SHA：{}；绑定文件 SHA-256 None。
读取对象：ego 的 center_gt_trajs 与 center_gt_trajs_mask；坐标与逐帧误差向量仅在内存。
计划打开 1 次、逐窗 get 一次，共 None 窗；实际打开 None 次、尝试 get None 次、成功唯一窗口 None、关闭 None 次。
产物：{}
产物处置：未生成或待核；清点错误：无。
开始：None；结束：None；服务器时钟并注明时区：None。
状态：synthetic_baseline；错误：无；读取状态：见实际计数。
其余数据集未访问。追加时汇总尚未查看。

JSON 回执原文：
{"freeze_sha256": "0000000000000000000000000000000000000000000000000000000000000000", "role": "BASE1", "seed": "synthetic", "status": "synthetic_baseline"}

## 第 2 条（CL286 修订 04，BASE2，synthetic）

CL286-amendment04/0000000000000000000000000000000000000000000000000000000000000000/BASE2

上条 1，追加前 SHA-256 8267c657c00512beea50ef85d64e968ce9c57d2610f94bd178502746020429d9。

控制端追加时间：synthetic-baseline-clock

范围：N2 打分（ε = None m，幅度序号 None）。用途：N2 相对自身 S0′ 打分；解锁用途 scoring。
依据：

- 修订 04 冻结：None；SHA-256 0000000000000000000000000000000000000000000000000000000000000000；签署时间 None。
读取路径：241，None；驱动 SHA-256 None。
H5Truth(None, None, None, 'scoring', unlock)。
unlock：None；SHA-256 None。check_split 返回：null。
H5 期望 SHA-256：None；实测：本角色不重复核验；以 A1 为准或尚未取得。
本角色输入路径与 SHA：{}；绑定文件 SHA-256 None。
读取对象：ego 的 center_gt_trajs 与 center_gt_trajs_mask；坐标与逐帧误差向量仅在内存。
计划打开 1 次、逐窗 get 一次，共 None 窗；实际打开 None 次、尝试 get None 次、成功唯一窗口 None、关闭 None 次。
产物：{}
产物处置：未生成或待核；清点错误：无。
开始：None；结束：None；服务器时钟并注明时区：None。
状态：synthetic_baseline；错误：无；读取状态：见实际计数。
其余数据集未访问。追加时汇总尚未查看。

JSON 回执原文：
{"freeze_sha256": "0000000000000000000000000000000000000000000000000000000000000000", "role": "BASE2", "seed": "synthetic", "status": "synthetic_baseline"}

## Pending synthetic receipts

## Notes

## 第 3 条（CL286 修订 04，A1，synthetic）

CL286-amendment04/1111111111111111111111111111111111111111111111111111111111111111/A1

上条 2，追加前 SHA-256 b44ad76d5248a1af9dbd6519b2305ce5072465a4060defeef58c032a8d334024。

控制端追加时间：2026-12-01T20:36:09+08:00

范围：N1+N1b 四幅度共读。用途：N1/N1b 打分；解锁用途 scoring。
依据：

- 修订 04 冻结：None；SHA-256 1111111111111111111111111111111111111111111111111111111111111111；签署时间 None。
读取路径：241，None；驱动 SHA-256 None。
H5Truth(None, None, None, 'scoring', unlock)。
unlock：None；SHA-256 None。check_split 返回：null。
H5 期望 SHA-256：None；实测：本角色不重复核验；以 A1 为准或尚未取得。
本角色输入路径与 SHA：{}；绑定文件 SHA-256 None。
读取对象：ego 的 center_gt_trajs 与 center_gt_trajs_mask；坐标与逐帧误差向量仅在内存。
计划打开 1 次、逐窗 get 一次，共 1 窗；实际打开 1 次、尝试 get 1 次、成功唯一窗口 1、关闭 1 次。
产物：约简标量接续文件保存在绑定 DATA/continuation；WORK 只含路径与摘要元数据。逐次收益文件：未尝试（角色未完成或约简结果未落盘）
产物处置：未生成或待核；清点错误：无。
开始：None；结束：None；服务器时钟并注明时区：None。
状态：completed；错误：无；读取状态：见实际计数。
其余数据集未访问。追加时汇总尚未查看。

JSON 回执原文：
{"closes": 1, "freeze_sha256": "1111111111111111111111111111111111111111111111111111111111111111", "gets": 1, "opens": 1, "planned_windows": 1, "role": "A1", "seed": "synthetic", "status": "completed", "unique_windows": 1}
