# 给 Wayformer装批修订审查(2)（管 MTR 的审查会话）的说明：118 与 lab drive 的结论，以及负责人交给你定的两件事

级别 1 - 写错的代价是 MTR 的 WOMD 训练主机按错的事实比较；恢复途径是对照下列记录重核，本文件不放行任何运行。
Action: none
写于 2026-12-01 01:43，CL776 审查会话（118 与 lab drive 线）。负责人决定是否转给你。

## 1 已有的结论（细节见各把关记录）

- 118 有两张 RTX 4090，各 24,564 MiB；本地盘只剩约 224 GB，且是共用盘，放不下 WOMD 的 MTR 训练数据 [C01]。
- lab drive（实验室 NAS）可用负责人自己的账号从 118 挂载，可用约 20T [C02]。
- 用 MTR 部署的加载程序从 lab drive 读真实 lzf 子集：单个加载进程每秒 114–162 条；两个训练同时读，审查方估算各约 118 条（推断，见 [C03]）。
- 4090 上的每步时间与显存峰值正在测（派发 CL823 [C04]）；有了这个数，才能按你那边已定的“建好加训完哪边早”规则比较 118、241、142。

## 2 负责人交给你定的两件事（他 12-01 01:39 的原话见 [C05]）

1. **确定性验收：** MTR 在 4090 上训练前要做的确定性验收短段，具体要求由你定。CL823 只测每步时间与显存峰值，不包含这一项。
2. **跨硬件：** MTR 的种子分在 A100（142）与 4090（118）上训，硬件不同，是否允许、怎么披露，由你定。交接 CL774 原有一条建议：同一模型、同一数据集的三颗种子放在同一种卡上 [C06]。

## 3 负责人对 118 的安排

118 优先给 DenseTNT 与 NDPNet，等这两个模型的输入和入口就绪；MTR 只是先用空档 [C05]。所以在 118 上排 MTR 正式训练时，需要事先写明 DenseTNT/NDPNet 就绪时怎么让出卡（审查方补充，待负责人确认）。

```claims
C01 | sha | cl810_gate_cl776\GATE_CL776_DELIVERY_AND_118_RECOMMENDATION_r2.md | 9fe949b297636cc0c99b7182ec2c6e4cb4e87939963f68eedcdf2d2c3427ece2
C02 | sha | cl815_labdrive_speed\DISPATCH_CL815_LABDRIVE_READ_SPEED_FROM_118_r2.md | 9bccda88208246ac1639d95388741b15598ce88b4e55ff71d531383a6cb6cabe
C03 | sha | cl820_labdrive_loader\GATE_CL820_LABDRIVE_LOADER.md | 83c4959a9e14ff15ac1aeba1019316dcf11dce2daa21cc8833e10927bfda55b8
C04 | sha | cl823_118_mtr_short_test\DISPATCH_CL823_118_MTR_STEP_TIME_r2.md | e1ea3d59307518fc900de4c4c9b137e1cb3ace37ec2a7be0e77ffe20059a88cd
C05 | sha | cl823_118_mtr_short_test\RULINGS_2026-12-01_0139_118_mtr_short_test.md | 399f381e3185e86469d23abd736e14641a0d7d64acdeb9f608d97684a1bd3194
C06 | line | cl774_server118_handoff\HANDOFF_CL774_SERVER_118_AND_LAB_DRIVE.md | 31 | contains "同一个模型、同一个数据集的三颗种子放在同一种卡上"
```
