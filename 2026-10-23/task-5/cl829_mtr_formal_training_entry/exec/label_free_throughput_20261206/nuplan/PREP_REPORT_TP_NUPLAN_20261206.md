# CL829 nuPlan 无标签账本吞吐实测：开测前就绪报告
Tier 1 - 若写错，06 终态后会用错误权重、错误入口或越过45分钟的流程占用 GPU1；恢复途径：准入在开卡前逐项核对，失败即不启动，原件全部保留在 142 任务根与本目录。
Action: none

本件回报派单 DISPATCH_CL829_FIRST_CHECKPOINT_LABELFREE_THROUGHPUT.md 的 nuPlan 主机段准备结果 [C01]。真实 GPU 测量尚未开始，GPU1 仍由 06 训练进程占用；开测触发仍是 06 完成第40轮且终态/归档回执齐备 [C01]。

## 1 现状

- 06 最近一次只读观测（142 记录 2173，2026-12-06 09:11 UTC）：谱系中 28 行 checkpoint_complete，28 份源/副本回执齐，runner 与 trainer 仍活 [C02]。本件不重估 06 结束时间，沿用交接件的估计。
- 准备工作全部完成，早于派单的 12-07 15:38 就绪目标。到开测为止只剩：06 终态后发送 launch_tp_a1.sh，按状态脚本读进度，CHAIN_DONE 后取回、验收、交卡记录、正式报告 [C17]。

## 2 第0步

派单与相邻 PASS 回执、C02–C09 及输入/入口文件的摘要核对全部一致，TOTAL diff=0 [C03]。

## 3 派生文件与适配

复用 C04 entry.py 与 C05 mtr_adapter.py，派生文件放在 derived_r2/，C04/C05 原件不改。相对 C04 新增 330 行、删 3 行 [C04]；相对 C05 新增 40 行、删 6 行 [C05]。适配只涉及派单第3节点名的几类：

1. 正式 checkpoint 容器与模型构建：formal_model_tp.py 按 a0002 自己的入口建 MTR（入口文件摘要按 formal config 的 entry_code_sha256 核对，再 load_runtime、resolve_model_config、build_model），checkpoint 取谱系中第40行，文件 SHA、cl89_meta 的轮次与 run_id 都须一致，state_dict 以 strict=True 加载 [C18]。
2. 固定单窗循环与分段计时：每段按计划目标时长重复同一窗口，计时含编辑、前向、写出；到全局停止时刻不再开新批，未完成轮只计前向速率。
3. 噪声构造：N1、N1b、N2 的替身构造，见第7节限制。
4. 总时限：停止新批在 GPU 初始化后 2400 s 或进程启动后 2580 s，取早者；进程外层 timeout 2670 s 加 15 s 宽限。
5. 重试预算起点：--budget-origin-unix 让同一45分钟预算内的重试沿用首次 GPU 初始化时刻 [C06]。

r1 包在 142 的 CPU 干检失败：formal config 的 mtr 块被一起送进 entry_config.resolve，被拒为未知顶层键 [C07]。train_entry 在 resolve 前先分离 mtr 块；r2 照此修正，改动为新增 2 行、删 1 行 [C08]。r1 文件保留不改，修正写进新目录 derived_r2/。

## 4 本地排练（合成替身，CPU，不是速度读数）

包 r2 的三次排练都在 rehearsal_2/：R1 五段各完成一轮，读回 all_match true [C09]；R2 在 formal 第5轮中途触发全局停止，其余段跳过，读回 all_match true [C10]；R3 用排练计划加一个已过去的预算起点，停止时刻在启动后 17 s 内生效，读回 all_match true [C11]。验收读取脚本在 R1 替身上的失败行只有合成替身应失败的三行 [C12]。

## 5 142 部署与 CPU 干检

- 包 r2 以 base32 部署到 /tmp3/thsxw_mtr_formal/throughput06_20261206/tree_2，tar 与 MANIFEST 全部 OK（记录 2171）[C13]。
- CPU 干检（CUDA 不可见，记录 2172）：DRY_RC=0 [C14]；正式路线建模并以 strict=True 加载当时最新的第28轮 checkpoint，missing 与 unexpected 均为空，矩阵乘法精度为 formal config 的 medium [C15]。真实运行用同一函数，只是轮次固定为40并要求谱系恰好40行。
- 准入探针（只读，记录 2173）：在 06 第28轮时运行与 launch 相同的准入文本，按预期拒绝，五条理由齐 [C16]。

## 6 开测流程（06 终态后）

1. observe.sh 按需读一次，确认终态（不另起轮询进程）。
2. 发送 derived_r2/launch_tp_a1.sh [C17]：首条 nvidia-smi；准入核 GPU1 身份与空闲、无其他吞吐进程、06 终态与40份发布、余量；通过后以独立会话启动链：timeout 下的 GPU 进程、退出码、nvidia-smi 释放证据、无 GPU 的读回、CHAIN_DONE.json。
3. 用 status_tp_a1.sh 按需读进度。
4. CHAIN_DONE 后发送 fetch_tp_a1.sh 取回小文件（分片载荷留在 142），unpack_fetch.py 解包，accept_tp_r2.py 按验收计划出 T1–T4。
5. 先写交卡记录（GPU1 已空出的证据与时刻），再整理正式报告与卡时换算。

首次尝试若在45分钟内因工程错误失败，用 make_launch_tp.py 生成 a2，起点取 a1 EVENTS 中的 gpu_init_begin 时刻；剩余不足 300 s 则不再启动。到第45分钟不再修补或重试 [C01]。

## 7 未闭合与限制

1. 噪声段是替身构造：N1、N1b、N2 按签字候选 v2 的文字实现，登记的随机编号与幅度（cl275/cl337 一线）未读取，三路读数只描述替身构造的成本；如需登记构造，请审查方点名可读文件。
2. 单窗循环：只有已验收的单窗包，读数是单窗热缓存估计，不代表全量供数。
3. 真实模式代码路径需要 CUDA，06 结束前不能在 GPU1 上预演；首次真实执行就是这次测量，故准备了预算内重试。
4. GPU1 在 06 之后没有串行队列文件：a0002 启动器只跑 06，S2 的 WOMD 需要自己开训；本件没有改任何队列控制文件，交卡以释放证据和交卡记录完成。
5. 测量与交卡后的通知：S2 执行方要从交卡记录得知 GPU1 已空出，本会话没有直达该会话的通道。

```claims
C01 | sha | cl858_handoff_wayformer_review_4/schedule_20261206/DISPATCH_CL829_FIRST_CHECKPOINT_LABELFREE_THROUGHPUT.md | 9b8671ff4480568bd95f50f3dd45e557bd7b67a46820896bf1238af096bd0694
C02 | line | cl829_mtr_formal_training_entry/exec/label_free_throughput_20261206/nuplan/records/probe_adm06_a1_out.txt | 4 | contains ""completed_epochs": 28"
C03 | line | cl829_mtr_formal_training_entry/exec/label_free_throughput_20261206/nuplan/records/step0_throughput_1.txt | 27 | contains "TOTAL diff=0"
C04 | line | cl829_mtr_formal_training_entry/exec/label_free_throughput_20261206/nuplan/records/make_diffs_r2_1.txt | 1 | contains "DIFF_C04_entry_vs_entry_tp_r2 added 330 removed 3"
C05 | line | cl829_mtr_formal_training_entry/exec/label_free_throughput_20261206/nuplan/records/make_diffs_r2_1.txt | 2 | contains "added 40 removed 6"
C06 | line | cl829_mtr_formal_training_entry/exec/label_free_throughput_20261206/nuplan/records/make_diffs_r2_1.txt | 3 | contains "DIFF_entry_tp_r1_vs_r2 added 9 removed 3"
C07 | line | cl471_wayformer_training/remote/ssh142_log/2170_10.2.15.142/stdout.txt | 17 | contains "unknown top-level keys: ['mtr']"
C08 | line | cl829_mtr_formal_training_entry/exec/label_free_throughput_20261206/nuplan/records/make_diffs_r2_1.txt | 4 | contains "DIFF_formal_model_tp_r1_vs_r2 added 2 removed 1"
C09 | line | cl829_mtr_formal_training_entry/exec/label_free_throughput_20261206/nuplan/records/rehearsal2_R1_1.txt | 74 | contains ""all_match": true"
C10 | line | cl829_mtr_formal_training_entry/exec/label_free_throughput_20261206/nuplan/rehearsal_2/runs/R2/EVENTS.jsonl | 7 | contains ""stop":"global_stop_mid_repetition""
C11 | line | cl829_mtr_formal_training_entry/exec/label_free_throughput_20261206/nuplan/rehearsal_2/runs/R3/EVENTS.jsonl | 4 | contains ""kind":"deadline_set""
C12 | line | cl829_mtr_formal_training_entry/exec/label_free_throughput_20261206/nuplan/records/accept_r2_standin_R1.txt | 20 | contains "fail=['T1.1', 'T1.4', 'T2.plan']"
C13 | line | cl829_mtr_formal_training_entry/exec/label_free_throughput_20261206/nuplan/records/deploy_tp_2_out.txt | 75 | contains "DEPLOY_DONE"
C14 | line | cl829_mtr_formal_training_entry/exec/label_free_throughput_20261206/nuplan/records/dry_tp_2_out.txt | 7 | contains "DRY_RC=0"
C15 | line | cl829_mtr_formal_training_entry/exec/label_free_throughput_20261206/nuplan/records/dry_tp_2_out.txt | 10 | contains ""strict_load": {"missing": [], "unexpected": []}"
C16 | line | cl829_mtr_formal_training_entry/exec/label_free_throughput_20261206/nuplan/records/probe_adm06_a1_out.txt | 6 | contains "ADM06_RC 1"
C17 | sha | cl829_mtr_formal_training_entry/exec/label_free_throughput_20261206/nuplan/derived_r2/launch_tp_a1.sh | c231dfd2ac580c38d8192f9f40c6096241972f8276813dae29508da04a558d0c
C18 | sha | cl829_mtr_formal_training_entry/exec/label_free_throughput_20261206/nuplan/derived_r2/formal_model_tp.py | 25c3b171d70254ceb9b99a5981f697acf7560fcfca2a307e2e54837f03256bc5
```
