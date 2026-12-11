# CL807 06 同次恢复现场与资源阻断回执

Tier 1 - 错把占用资源当作可用会触发原准入拒绝；本轮停在一次只读现场，保留原运行与失败证据。[C01]
Action: none

CL635 / reviewer-tools v5。按本轮转达的负责人授权：符合原条件即恢复同一 06；不重跑已完成份、不覆盖证据；有具体阻断则交付。本轮没有发起续跑，不增加测试、守护或根因调查。[C01][N01]

## 一次现场结果

#1983，台北时间 **2026-12-04 15:10:28.823**：[C01][C06]

- **MTR 计时已恢复**：绑定身份核对通过，原计时流最新 60 行在 epoch 13；中位 batch_s 为 0.8060276443138719，相对原固定基线比值 1.018471243067454，策略仍为 record_only。固定基线与原首份准入回执逐值相同，没有重采基线。[C01]
- 原 06 入口进程已退出，原退出记录仍为 1；9 份已收尾，N1b_a0_S 有 **524 个完整 JSON/NPZ 配对**，没有未配对文件；原 `_resume` 四个独占回执路径均未占用。原 release、入口/控制/NAS 模块字节相符，NAS 来源可用。[C01]
- 证书无占用，任务盘可用 2,835,338,514,432 字节。[C01]
- **唯一当前阻断：登记 GPU0 MIG 有 PID 1091219 占用 3,966 MiB。** 原准入函数报 `ValueError: GPU 0 MIG is occupied`，因此当前不符合原 r4 资源条件。该判断按是否存在 GPU0/MIG 计算进程作出，未把 3,966 MiB 解释为显存不足。[C01][C03]

## 最小可行处置

待登记 MIG 归还后，再按已授权的同次恢复路径接回：沿用原 r4 release、固定基线、NAS 输入与预测根；直接调用原 share/manifest 入口，跳过已有 9 份，从 N1b_a0_S 接续后续份，以独立启动日志保存本次恢复证据。当前现有 `_resume` 机制能为失败份选择独立回执名；已提交窗口由原 Share 路径校验后复用，不重新前向。[C04][C05][N01]

本轮没有核该占用进程的内部信息或干预它，没有反复探测，没有重新调用首次提交脚本或原 parent。现场和原失败记录保持不变。因为资源条件尚未满足，没有“恢复后超过 524 窗”的实际提交，也不提供新的完成时间。[C01][N01]

前提闭合：本轮条件恢复授权、一次现场原始输出、原 r4 读取/份额/回执消费者；工具为已保存并在执行前记录摘要的只读脚本。未重验 524 个分片的全部载荷，未读标签或 MTR checkpoint，未变更 MTR 进程。配对检查不是声称续跑已实际执行。[C01][C02][N01]

```claims
C01 | output | cl807_wayformer_noise_production/records/CL807_S06_RESUME_PREFLIGHT_01_RAW.txt | regex CL807_S06_RESUME_PREFLIGHT_01 | exactly 1
C02 | exec | cl807_wayformer_noise_production/records/preflight_s06_resume_01_142.sh | e0827497791bc6be196b3b596ceaa3bb1ab32bf33e49a0a4d8b353bbc090ac8a
C03 | line | cl788_wayformer_ledger_stage_b/code/gpu_rehearsal_r4.py | 54 | contains "if any(row['uuid'] in (MIG_PARENT, MIG_UUID) for row in apps):"
C04 | line | cl807_wayformer_noise_production/code/cl807_gpu_admission.py | 123 | contains "else purpose + '_resume'"
C05 | line | cl807_wayformer_noise_production/code/cl807_artifacts.py | 168 | contains "return record, True"
C06 | sha | cl807_wayformer_noise_production/records/CL807_S06_RESUME_PREFLIGHT_01_RAW.txt | 7c82f31738fb0115379354d0efa0ebe24ac1a0a0c6e0e49bd79773f7e58266bc
N01 | nocode | 记录本轮条件恢复授权、一次现场后阻断交付与未来资源归还后的最小处置，不是新的准入放宽、实际启动或新的根因调查。
```
