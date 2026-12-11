# CL788：07 正式账本启动与两颗种子盘点

Tier 2 - 07 已在登记 MIG 上运行；本回执确认有效启动和首次持久进度，不把启动当成证书或科学验收完成。[C01][C02]
Action: none

CL635 / reviewer-tools v5，research-core 以本轮保存副本为准。当前授权为 DISPATCH_S07_MISSING_LEDGERS_20261205.md；派发摘要与相邻第 3 份 PASS 回执一致。[C04][C15]

## 07 实际执行与首进度

限定 07 的父流程于台北时间 **2026-12-05 13:58:36.503** 启动，PID **3801359**。新调用层摘要、当前派发、原 r6/r7 清单和登记 MIG 均写入 S07_SCOPE.launch.json；14:02:23.488 的只读核对中，父流程及原 initial 子进程仍在，身份匹配。[C01][C02][C06]

**14:02:23.488：正式账本已写出 17/2915 个 JSON/NPZ 配对窗口，最新提交时间为 14:02:23.144。**正式步骤于 14:00:59.627 启动，实际子 PID **3803204**；本颗正式与后续证书绑定同一 GPU0 的登记 MIG。[C01]

此前 model_check 已按原规则在 **14:00:53.825** 记为 completed：GPU 测量记录实际做了 **1000 次批 1 前向**，前向合计约 52.45 秒、整步墙钟约 129.89 秒。原始固定置换 hold 继续保留，原子命令 rc=1 和 GPU 回执 failed 也原样保留；不是把它们改成 pass。原 r6 的控制读回要求 T5 重复检查通过，且只有固定置换单项不过才接受此 completed。该处理由原补充 03 放行，当前正式流程确已进入。[C01][C10][C11]

当前没有完整正式 INDEX，证书、比较和 access_check 均未完成；不能把 17 个窗口当作 2915 窗完成。此时不从预热前缀估算全量速度或完成时间。[C01][N01]

## 两颗种子盘点

13:49:44 的目标盘点中，07、08 的 full02 种子目录都不存在，没有匹配活动任务；两颗训练终态均为 finished/150，最终检查点字节与当前 PAIR_INPUT_BINDINGS 一致。[C03][C09]

| 种子 | 当前有效训练绑定及设备 | 正式／证书／比较／裁定 |
|---|---|---|
| 20261007 | formal-s20261007-v1；epoch=150-b0f892601a67d454b.ckpt；本次 full02/seed_20261007；GPU0 登记 MIG [C01][C03][C09] | 正式已启动，当前 17/2915 窗；完整正式 INDEX、证书 INDEX、比较和 disposition 尚缺 [C01] |
| 20261008 | formal-s20261008-v1；epoch=150-b38af0583069d4375.ckpt；训练终态和字节已核 [C03][C09] | 本次仅盘点。尚缺 model_check → formal → certificate → compare → access_check；14:02:23 时种子目录仍不存在，没有为它提交生产 [C01][C03][N01] |

检查点绝对路径和摘要、各自训练 config 摘要在绑定的 PAIR_INPUT_BINDINGS 中；目标实测字节、终态和 lineage 在本次盘点原始输出中。后续消费者须使用同一颗种子的这些身份及实际最终索引，不能交叉使用 06、07 或 08 的产物。[C03][C09][N01]

## 既有流程如何接续

本轮没有调用旧三颗总协调器的 execute。新调用层固定 07，复用原 r6 initial 和原协调器的证书、抽验、比较、access_check、delivery 函数；旧代码和科学参数未改。限定调用层另记新摘要和授权，原 r6/r7 的执行身份按原记录保存。[C05][C06][C11][C12][C13]

原正式 ledger_ref 验收结束后，服务器会先写：

`/tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261007/S07_FORMAL_READY.json`

其中给出可用的 formal INDEX、HEADER、COMPLETE、检查点与 step 摘要，同时写正常执行日志。当前该就绪回执尚不存在，不把预期路径冒充可用索引。[C01][C06]

随后沿用 8 进程批 1 证书与四窗串行抽验；串行回退仅按原规则触发。比较超出原调查门时停步并保留差异，不绕过 owner investigation。正常收尾仍由原函数写 DELIVERY.json，新调用层再写 S07_SCOPE.terminal.json。该顺序不会自动排入 08，也不会触发噪声生产或标签访问。[C05][C06][C11][C12][C13][N01]

GPU1 只作占用观测，入场时已有 PID 632320，未更改它。原训练保护门读取的 Wayformer 第三颗已 finished/150，因此本次原生 GPU before 回执的 baseline 为 null；本轮没有把另一个任务的保护策略移植到本流程。[C01][C02][C08][N01]

## 回执、变更与后续读取

实际工作根：`/tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261007`。父流程及原 initial 的日志、launch、各步 request/release、GPU before 和 step 回执均在此根下；正式分片位于 formal。下次先读取 S07_SCOPE.terminal.json、S07_FORMAL_READY.json 和当前 initial/证书终态，不重新提交。[C01][C02][C06][N01]

本轮执行计划表头触发 v5 的无标签预期值拒绝；已按既有自修授权另存 WALK_AND_ACCEPTANCE_S07_MISSING_20261205_r2.md 并 PASS，随后执行。没有为该格式问题增加测试或重跑任务。[C05][N01]

前提闭合：本轮派发和 PASS、原全量放行、GPU1 补充、固定置换处置、同种子绑定、实际目标盘点及目标启动/首次分窗进度。工具闭合：保存并预先读取摘要的部署请求、限定调用层、进度 reader、既有 142 包装器；SSH #2110 为盘点、#2115 为实际提交、#2120 为本次首次持久窗口读回。背景：原 WALK/EVIDENCE 和旧协调器在未变范围内复用。未读标签、未来真值或评分；未独立重跑既有演练；当前未取得尚未产生的正式/证书全量 INDEX 与比较裁定。[C01][C02][C03][C04][C05][C06][C07][C08][C09][C10][C11][C12][C13][C16][C17][N01]

本次交付点为真实启动和首次正式分窗提交；服务器继续原序，按 research-core 结束无必要的聊天侧等待。完整分种子交付须以此同一运行的后续 DELIVERY 与终态再核对。[C01][C06][C15][N01]

```claims
C01 | output | cl788_wayformer_ledger_stage_b/records/S07_PROGRESS_20261205_03_RAW.txt | regex CL788_S07_SCOPE_PROGRESS | exactly 1
C02 | output | cl788_wayformer_ledger_stage_b/records/S07_DEPLOY_LAUNCH_20261205_01_RAW.txt | regex S07_SCOPE_LAUNCH | exactly 1
C03 | sha | cl788_wayformer_ledger_stage_b/records/INVENTORY_S07_S08_20261205_01_RAW.txt | c3616a36d47f44b12078965fc8aaa3ceb5d1c948e6c6b729e00dbfbb0b4d1e4f
C04 | sha | cl788_wayformer_ledger_stage_b/DISPATCH_S07_MISSING_LEDGERS_20261205.md | 91b2d7f9970ca6a14b56473f41d4a74470490bd850c257db89510b8bd156aaa1
C05 | sha | cl788_wayformer_ledger_stage_b/WALK_AND_ACCEPTANCE_S07_MISSING_20261205_r2.md | ee02733c165b3a9afb383cf2303e1f0528de5d817f5c8dd24c71e9a3fe6d0777
C06 | exec | cl788_wayformer_ledger_stage_b/records/run_s07_missing_20261205.py | bd12392ae6bfbaf6afcd9f1ac74197d35b50921646a17798502abb30447ba47d
C07 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_RELEASE_02_CL788_FULL_LEDGER_r2.md | a6d99fd06f59576369560f2874e664c88b6cfb98003d562f4a742898f4e14dea
C08 | sha | cl788_wayformer_ledger_stage_b/SUPPLEMENT_08_CL788_GPU1_RELEASED_TO_MTR.md | 6599480d0cf9cb57d3336569cde1068130e496dfca9cac655035773ff089d685
C09 | sha | cl858_handoff_wayformer_review_4/wayformer_posttraining/PAIR_INPUT_BINDINGS.json | c0d18ea83d2421f579cf30f270bf1137475fe74cdc74a61592b22d7d6170bdcb
C10 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_SUPPLEMENT_03_CL788_PERMUTATION_HOLD.md | cf6226c8dbcd112d4a0c9dcf442a9791c33d807f0f19ace1b2a028dddcc98abd
C11 | exec | cl788_wayformer_ledger_stage_b/records/run_full_ledger02.py | af9c4aa2d19e32ee067dc50833e553f60f18f8bcfed8510a089c15e898da9b6a
C12 | exec | cl788_wayformer_ledger_stage_b/records/run_full_ledger02_r7.py | 6815a2d805df3abd6d968bf29cfe462153d1fda2974ee7d213cdd011f6f7501d
C13 | exec | cl788_wayformer_ledger_stage_b/records/coordinate_full02.py | 237d592108b0317edeec2b768e895b8c46062726567ba118974888782650f518
C14 | sha | cl788_wayformer_ledger_stage_b/records/S07_PROGRESS_20261205_03_RAW.txt | 5475605e17891f9a27a0751e1b27b39d7e3dcdf7d4930df766cc44299465869d
C15 | sha | cl788_wayformer_ledger_stage_b/records/research_core_20261205_SKILL.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C16 | exec | cl788_wayformer_ledger_stage_b/records/deploy_launch_s07_missing_20261205_01_142.sh | 600fe3cab70301590ed99ecdb9687e020c6d2be4e4626cf63219fff8e7ca73ba
C17 | exec | cl788_wayformer_ledger_stage_b/records/read_s07_missing_progress_20261205_01_142.sh | e6d198b065d8001bf61a5be86bc0dc5f2392beef01c20430286fc1cf8baa8ef7
N01 | nocode | 本次只补 07，08 为盘点；当前交付是启动与首分窗，未扩大科学范围，也未把未完成索引或后续裁定宣布为通过。
```
