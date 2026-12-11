# CL829 nuPlan 08 MIG 验收与 07/08 配置：准备状态（中间记录）
Tier 1 - 若写错，MIG 窗口内会带着错的设备绑定或归档路径开短段，或 07/08 候选缺字段；恢复途径：候选与差异均为本地文件，窗口前可重建，未占用任何 GPU。
Action: none

本件记录修正件 AMEND_CL824_CL829_NUPLAN_08_MIG.md 的准备进度 [C01]，不是该件要求的合并交付；MIG 验收只能在 S2 最后一颗 MIG WOMD 交卡后、MTR08 之前进行 [C01]，本会话未在 GPU0 上运行任何东西。

## 1 07/08 候选配置 r1（已生成）

生成器 tools/build_0708_candidates.py 以各自 LANDED 为底，套用已放行 06 a0002 的预算字段、mounted 实验室盘副本块与申请/登记文件形状，副本路径为 /home/thsxw/labdrive_home/mtr_formal/nuplan/<seed> [C02]。产物在 configs/r1/，摘要见生成记录 [C03]。相对 a0002 配置，08 候选只差种子、身份、次序/成员清单、控制路径与设备标记，共 22 处 [C04]。

待定字段：

1. 两颗的 first_seed_lineage_sha256：等 06 终态后用其 RUN_LINEAGE.jsonl 的摘要填写 [C03]。
2. 08 的 CUDA_VISIBLE_DEVICES 与 gpu_bus_id：写成现场标记，按交卡当场的 nvidia-smi 记录填 MIG UUID；父卡 PCI 在 torch 下的读法由 MIG 验收确认 [C03]。
3. 两颗都需要各自放行、绑定该配置的启动器与现场准入；07 等 GPU1 上最后一颗 S2 WOMD 交卡 [C01]。
4. 申请文件沿用 a0002 的 stage_name 字段原值，未改动。

## 2 MIG 验收工具的改动清单（尚未派生）

源工具在 nuplan_142_short_20261202_a，以下按文件列出必须改的位置；算子、比较含义与训练配方不改 [C01]：

1. admission.py、run.py、closeout.py、target.py 的设备查询都写死 nvidia-smi -i 1 与整卡准入串（UUID、00000001:01:00.0、Disabled）[C05]；改为父卡 GPU0 的 MIG 模式、nvidia-smi -L 中现场 MIG UUID、GPU0 上无计算进程，CUDA_VISIBLE_DEVICES 取现场 MIG UUID。
2. assemble.py 的臂目录在 nuplan_short_20261202_a 下，副本走 PC 端 attached_pc_archive；改为验收根 /tmp3/thsxw_mtr_formal/mig08_acceptance_20261206 与 NAS 子目录 mig08_acceptance_20261206 下的 mounted 副本块（a0002 形状），身份名改为 mig08 前缀。
3. fit.py 为 PC 接收端轮询循环；mounted 模式下无 PC 接收，改为等待运行结束并按原样采样负载。
4. resume.py、compare.py、collect.py 只改根路径；sequence.py 的起始记录号写死为旧日志 0005，改为本次日志。
5. 只读复用：已落地的 nuplan_short_20261202_a 次序、入口与 bindings，正式训练输入只读 [C01]。

窗口前要核的三个事实：mounted 副本模式在 acceptance 用途下的行为；torch 在 MIG 设备上报告的 PCI 字段；S1 工具（check_attention_s1_real.py）内部有无整卡假设 [C06]。

```claims
C01 | sha | cl858_handoff_wayformer_review_4/schedule_20261206/AMEND_CL824_CL829_NUPLAN_08_MIG.md | f675e90ee2c2e11dab22f530102eb7e4b748b82b107bd1bd24b53da50b63c866
C02 | sha | cl829_mtr_formal_training_entry/exec/nuplan_mig08_acceptance_20261206/tools/build_0708_candidates.py | d2e7e174f4bb8b8a6eba5223e95564a1bc1a5e75206c248ee99f318ce478ca23
C03 | sha | cl829_mtr_formal_training_entry/exec/nuplan_mig08_acceptance_20261206/records/build_0708_r1.txt | c173e4e65d642eeb742b115ffcf069aad7ab3212f656f587a88af834cab92971
C04 | line | cl829_mtr_formal_training_entry/exec/nuplan_mig08_acceptance_20261206/records/diff_a0002_vs_cand08_r1.txt | 25 | contains "TOTAL differing_paths=22"
C05 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_short_20261202_a/run.py | e5cc654eb4204b5f9c5ef1b70ad819ae00988c5d786df381f6e73f19eeabe392
C06 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_short_20261202_a/s1/check_attention_s1_real.py | 78952aff544537aaaba0534492c6c9cd95a22fa01a246c04634fc84532cbdefc
```
