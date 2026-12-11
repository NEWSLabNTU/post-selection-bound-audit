## 第 4 条（一次性元数据日志）

## 第 5 条（CL286 修订 04，A1，synthetic）

CL286-amendment04/b362fcb8289f077d53fec0c2db6f801c79b40f40eef37800d8531e52d9a4fe39/A1

上条 4，追加前 SHA-256 d0870f02227d266c22683a05aa4f5584e6c8222c085717384ecf5c68a45d0b57。

控制端追加时间：2026-01-02T03:04:05+08:00

范围：N1+N1b 四幅度共读。用途：N1/N1b 打分；解锁用途 scoring。
依据：

- 修订 04 冻结：None；SHA-256 b362fcb8289f077d53fec0c2db6f801c79b40f40eef37800d8531e52d9a4fe39；签署时间 None。
读取路径：241，None；驱动 SHA-256 None。
H5Truth(None, None, None, 'scoring', unlock)。
unlock：None；SHA-256 None。check_split 返回：null。
H5 期望 SHA-256：None；实测：本角色不重复核验；以 A1 为准或尚未取得。
本角色输入路径与 SHA：{}；绑定文件 SHA-256 0209f478c1b9aa7b6d868c62a9a2c26c255a646ce1ba3f5c9726eeb788c2f758。
读取对象：ego 的 center_gt_trajs 与 center_gt_trajs_mask；坐标与逐帧误差向量仅在内存。
计划打开 1 次、逐窗 get 一次，共 0 窗；实际打开 None 次、尝试 get None 次、成功唯一窗口 None、关闭 None 次。
产物：约简标量接续文件保存在绑定 DATA/continuation；WORK 只含路径与摘要元数据。
产物处置：未生成或待核；清点错误：无。
开始：None；结束：None；服务器时钟并注明时区：None。
状态：stopped；错误：无；读取状态：可能已打开，次数不明。
其余数据集未访问。追加时汇总尚未查看。

JSON 回执原文：
{"access_uncertain": true, "closes": null, "freeze_sha256": "b362fcb8289f077d53fec0c2db6f801c79b40f40eef37800d8531e52d9a4fe39", "gets": null, "opens": null, "planned_windows": 0, "products": {}, "read_state": "可能已打开，次数不明", "role": "A1", "seed": "synthetic", "source_sha256": "0209f478c1b9aa7b6d868c62a9a2c26c255a646ce1ba3f5c9726eeb788c2f758", "status": "stopped"}
