# Wayformer WOMD S2 定稿：142 两份设备的排卡（负责人 12-06 签）

Tier 1 - 若写错，WOMD 某颗会开在别人正用的设备上，或 MTR nuPlan 07/08 被放到 GPU1 上与 WOMD 相撞，代价是卡时与重开；恢复途径：开训前执行方核设备归属与独占，不符就不开。
Action: none
Kind: ruling

写于 2026-12-06 16:02，会话「Wayformer 装批修订审查（6）」。本文件照录负责人 12-06 第三条消息中关于 S1、S2 的部分 [C03]，把 S2 写成训练派发要照办的排卡规则，取代签字包 r3 第 3.4 节的甲、乙两案 [C04]。

- 输入：负责人消息原文 [C03]；签字包 r3 [C04]；排期表 [C05]；MTR nuPlan 06 的放行与启动器 [C10][C11]；CL829 补充 06 [C12]。写出：本文件。下游：负责人转发给 MTR nuPlan 的审查方（CL829 线）与 CL462 接续会话；审查方据此写 WOMD 训练派发。开销：本文件不触发执行。

## 0 负责人原话

- S1：“负责人签 S1（r3，第 9 条那句保留）。” [C01]
- S2：“S2 采用排期表乙案、CL807 在先：MIG 先完成 08 证书及审计、CL807 07/08 GPU 段，再接 WOMD 一颗；MTR nuPlan 06 训完后 GPU1 改派 WOMD，GPU1 先空出就先开 06，另一份空出接 07，08 接先空出的设备；MTR nuPlan 07/08 排在 WOMD 之后。” [C02]

## 1 排卡规则（进入 WOMD 训练派发）

1. 设备：142 的两份 A100 40 GB 级显存，即 GPU0 的 MIG 实例与 GPU1 整卡；一份一颗，不与其他作业同卡 [C06]。
2. MIG 的次序：先是 Wayformer nuPlan 08 证书，及其后的四窗串行审计、比对与 access_check [C07]；再是 CL807 07、08 的 GPU 段，这一段绑在 MIG 上 [C08]；之后接 WOMD 一颗 [C02]。这一次序不改 MIG 上已有工作的任何安排。
3. GPU1：MTR nuPlan 06 是一次四十轮的运行 [C09]，训完后 GPU1 改派 WOMD [C02]。MTR nuPlan 07、08 排在 WOMD 之后 [C02]：GPU1 上最后一颗 WOMD 训完之前，GPU1 不给 MTR nuPlan 07、08 [N01]。
4. 种子与设备：WOMD 三颗按 20261006、20261007、20261008 的顺序开训 [C13]。照负责人原话“GPU1 先空出就先开 06，另一份空出接 07，08 接先空出的设备” [C02]，两份设备中先空出的开 06，另一份空出时开 07，08 开在此后先空出的那份上。
5. 原话没有覆盖的一种情形：GPU1 训完 06 时 MIG 仍没空出。审查方的读法：07 开在先空出的设备上，即 GPU1 接着开 07，不空等 MIG；08 仍开在此后先空出的那份上 [N02]。负责人若要 07 一定等 MIG，转发前改这一条。
6. 开训前提（照 r3，不因本定稿放宽）[C04]：训练登记 v1.0 冻结件与开训前绑定表已就绪，缓存获审查方接受，训练派发过开训前闸；每颗开训前，执行方核该设备的归属、MIG 实例与独占 [C06]，不以旧快照放行。
7. GPU1 的空闲：MTR nuPlan 06 训完到 WOMD 能开训之间，GPU1 不排 MTR nuPlan 07 [C02]。这段空闲的长短取决于缓存交付与冻结，估不了 [N01]。

## 2 时间（推断，下界）

- GPU1：MTR nuPlan 06 按首轮速度推断约 12-08 09:49 训完 [C14]。
- MIG：只计证书不早于 12-07 22:06 [C15]，再加审计与 CL807 07、08 的 GPU 段，后两项的时长估不了 [N01]。按此，WOMD 06 多半开在 GPU1 上，但以实际空出的先后为准。
- 每颗的推断时长与上下界见排期表第 3 节 [C05]；两颗并跑时每颗变慢，那张表的乙案已按并跑计 [C05]。

## 3 各方要做的

- MTR nuPlan 的审查方（CL829 线）：MTR nuPlan 的放行按种子单发，06 的放行只放 06 一次尝试 [C10]，启动器只认 06 [C11]，07、08 要各自另行放行 [C12]。照本定稿，07、08 的放行在 GPU1 上最后一颗 WOMD 训完之前不指定 GPU1 [C02]；何时、在哪份设备上开，由 MTR 线届时另行放行 [N01]。
- MTR nuPlan 06 的执行方：照原放行做完 06 [C10]，不需要新动作 [N01]。
- MIG 上的线（Wayformer nuPlan 08 证书与审计、CL807 07/08，属 CL462 接续会话一侧）：次序不变，照旧做 [C07][C08]。
- WOMD 训练执行方：审查方在冻结件、绑定表与缓存交付齐后写训练派发，写入第 1 节的规则 [N01]。

## 4 S1

S1 已由负责人签在 r3 上 [C01][C04]，第 9 条那句保留 [C01]。缓存规格即 r3 第 1.4 节第 3–6 条，S3 派发里“S1 改了缓存规格就不自动进训练”的那句条件不再触发 [C16][C01]。下一步：审查方照 r3 第 1.4 节写训练登记 v1.0 冻结件，附 WALK/EVIDENCE 并推送取时间戳 [N01]。

```claims
C01 | ruling | T5\cl992_wayformer_womd_training_package\records\OWNER_MESSAGE_2026-12-06_3.txt | 3 | contains "负责人签 S1（r3，第 9 条那句保留）。"
C02 | ruling | T5\cl992_wayformer_womd_training_package\records\OWNER_MESSAGE_2026-12-06_3.txt | 3 | contains "S2 采用排期表乙案、CL807 在先：MIG 先完成 08 证书及审计、CL807 07/08 GPU 段，再接 WOMD 一颗；MTR nuPlan 06 训完后 GPU1 改派 WOMD，GPU1 先空出就先开 06，另一份空出接 07，08 接先空出的设备；MTR nuPlan 07/08 排在 WOMD 之后。"
C03 | sha | T5\cl992_wayformer_womd_training_package\records\OWNER_MESSAGE_2026-12-06_3.txt | 35cada5631bbba4ac8f1866e5000cd887e3d9f64122772b365255a69dbce5aa3
C04 | sha | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_PACKAGE_20261206_r3.md | 1ade79da6afde119f66dad306c8e112977e8009f6744ff08813df966c4714d69
C05 | sha | T5\cl992_wayformer_womd_training_package\SCHEDULE_WAYFORMER_WOMD_20261206.md | 35f28d5eff4b49c4fc25a6dc5a1052c56ce95f46f584feca954ad0ff46be31fd
C06 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_PACKAGE_20261206_r3.md | 95 | contains "一份一颗，不与其他作业同卡；开训前执行方核设备归属、MIG 实例与独占，不以旧快照放行"
C07 | line | T5\cl788_wayformer_ledger_stage_b\REPORT_S07_DISPOSITION_AND_S08_CERTIFICATE_LAUNCH_20261206.md | 31 | contains "four-window serial audit, comparison and access_check"
C08 | line | T5\cl992_wayformer_womd_training_package\records\LEDGER_SNAPSHOT_20261206_2.txt | 3854 | contains "CL807 GPU 段只用 GPU 0 MIG"
C09 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\formal_06\RELEASE_NUPLAN_06_NAS.md | 2 | contains "One forty-epoch A100 run"
C10 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\formal_06\RELEASE_NUPLAN_06_NAS.md | 5 | contains "Release the single registered nuPlan seed 20261006 attempt a0001"
C11 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\formal_06\launch_06_nas.py | 12 | contains "ID = 'cl829-mtr-nuplan-s20261006'"
C12 | line | T5\cl829_mtr_formal_training_entry\SUPPLEMENT_06_CL829_NUPLAN_07_08_STORAGE.md | 12 | contains "launch authority comes from the corresponding seed release"
C13 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_PACKAGE_20261206_r3.md | 94 | contains "种子：20261006、20261007、20261008，按此顺序开训"
C14 | output | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_MTR_142_01.txt | regex ^ESTIMATE seed06_end at epoch1 pace 2026-12-08 09:49$ | exactly 1
C15 | output | T5\cl992_wayformer_womd_training_package\records\SCHEDULE_TIMES_01.txt | regex ^PLAN_A start_lb 2026-12-07 22:06 \(MIG, certificate end only\)$ | exactly 1
C16 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 13 | contains "If the S1 text finally signed changes the cache specification, a cache built under this dispatch does not enter training automatically"
N01 | nocode | 排卡规则、各方动作或估不了的说明，不是对现有代码行为的断言
N02 | nocode | 审查方对原话未覆盖情形的读法，待负责人转发时确认；不是对代码的断言
```
