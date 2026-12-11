# CL417 本地 A/B 检查器复审
Tier 1 - 离线取证范围可以复核，误用于现场将影响首次启动判断。
Action: none

接收本地交付 r2 [C01]。统筹独立重跑点名的离线检查器，十例、失败零，静态绑定二十四项、缺失零、现场验收零，与留存的运行汇总一致 [C02]。覆盖模拟记录的拒绝和回执缺失时的 UNKNOWN。生产 HOLD；A1–A4 和 B1–B3 仍开放。
现场转换时尤其核对设备身份。A2 在三层快照之间比较 UUID；B1 检查入口记录的 CUDA 逻辑设备与张量一致 [C03]。现场观察器须用实际启动进程、设备可见性及映射，将该逻辑设备与 A 的物理 UUID 连起来。隔离内编号可以重排，不能靠相同编号认定同卡。
下一决策输入是具体实验室场地和可用时段、专用隔离及退出操作者、输出盘余量，以及合成 H5 与真实 loader 的契约、影子包和现场观察器的可复核身份 [C04]。在这些前提和证据范围明确后提交单次实验室演练审批。本裁定没有预约、现场执行或生产授权；不消耗尝试。C 留在 M_Y 节点。
```claims
C01 | sha | cl417_exposure_retraining/checks/20261124_v3_ab_local_bindings/REVIEW_CL417_V3_AB_LOCAL_BINDINGS_r2.md | 28b4086995bb8aa67e6e0ffe31973416e43d2a5d31d77ad56a1edeb207125437
C02 | sha | cl417_exposure_retraining/checks/20261124_v3_ab_local_bindings/records/offline_checks.jsonl | 5621389f73487332dc5b4389f792c87e703e908e162685d5d06638d4bdc4b1d6
C03 | sha | cl417_exposure_retraining/checks/20261124_v3_ab_local_bindings/rehearsal/judge_ab.py | c51b2ea0f184e4f5c888fcca14820fda9d82868882dc0664e271e71ce89f970c
C04 | sha | cl417_exposure_retraining/checks/20261124_v3_ab_local_bindings/shadow_config.json | 2d816d6980c4a00c36a904e5b77528ee75e1c49f885ac0fdf0833bbb236a6363
```