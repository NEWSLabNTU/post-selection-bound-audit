# MTR 训练校正收货与资源交还

2026 年 12 月 20 日，台北时间。241 原端 MT-CL1308-a02 已完成。此记录更新 [CL1330 第五版](../REPORT_CL1330_r5.md) 中该项进度。

| 种子 | 预测结束 | 独立配对结束 | 校正表 |
|---|---|---|---|
| 06 | [13:49:33](../../cl131_post_seed2_tools/phase_b/ssh_log/10159_10.4.42.241/stdout.txt#L2) | [14:19:14](../../cl131_post_seed2_tools/phase_b/ssh_log/10175_10.4.42.241/stdout.txt#L2) | 通过 |
| 07 | [16:32:09](../../cl131_post_seed2_tools/phase_b/ssh_log/10214_10.4.42.241/stdout.txt#L2) | [17:08:55](../../cl131_post_seed2_tools/phase_b/ssh_log/10225_10.4.42.241/stdout.txt#L2) | 通过 |
| 08 | [18:46:28](../../cl131_post_seed2_tools/phase_b/ssh_log/10238_10.4.42.241/stdout.txt#L2) | [19:25:04](../../cl131_post_seed2_tools/phase_b/ssh_log/10243_10.4.42.241/stdout.txt#L2) | 通过 |

六份回执均为 CLOSED，所有父子进程退出码均为 0。科研（10）核过六份回执与各自日志、阶段票摘要。三份配对票的 `prediction_close` 均与同颗预测闭合摘要一致。每颗 36,854 行指原始名单，拟合实际纳入数未导出。原端在[同一数据流](../../cl829_mtr_formal_training_entry/exec/cl1309_mt_a02_bound/code/calibration.py#L76)中[独立核算](../../cl829_mtr_formal_training_entry/exec/cl1309_mt_a02_bound/code/check_train.py#L11)并按[零容差要求核收](../../cl829_mtr_formal_training_entry/exec/cl1330_mt/training/receipt_stage.py)。未重读校正表、统计或残差。

从 08 配对交还起，校正主存 8 GiB 和显卡承诺均归零，已退进程驻留抵扣一并取消。[19:25:37 现场](../../cl131_post_seed2_tools/phase_b/ssh_log/10243_10.4.42.241/stdout.txt#L10)扣除 K6 未体现的需求后余 26,536,685,040 字节，约 24.71 GiB。GPU0 当时无计算进程，可用 32,132 MiB。后续排程按届时实量计算。

训练校正已验收。三颗正式科学读取仍按[原裁定](DECISION_07B.md#L7)锁定。[06 三例诊断](../../cl131_post_seed2_tools/phase_b/ssh_log/10235_10.4.42.241/stdout.txt#L2)仅支持第二层动态地图候选变化对这三例偏差的放大作用。
