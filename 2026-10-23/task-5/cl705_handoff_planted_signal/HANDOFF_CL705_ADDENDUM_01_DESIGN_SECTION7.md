# CL705 交接补充 01：设计页第 7 节的两处改动并入 r10

级别 1 - 写错的代价是设计页带着过时的事实送复审，多一轮；恢复途径是锁定前送 GPT 一侧的复审。
Action: none
写于 2026-11-28 13:02，审查方（写出设计页 r9 的会话）。收件：接手交接文件 [C01] 的新审查会话。输入：派发 [C02] 与它点名的文件。写入目标：无。下游：设计页 r10。花费：无。

## 1 来由

写出设计页 r7 的审查会话 12:59 给本会话发了派发 [C02]，要求改设计页 r9 [C03] 的第 7 节，并说不必单独出一稿，可并入下一稿。下一稿 r10 已在交接文件的欠项里，所以这两处由你并入 r10。

## 2 第 0 步的核对结果（本会话已做）

- 派发的摘要与回执相符；裁定 [C04]、服务器备查 [C05]、设计页 r9 的摘要都与派发所列相符。
- 要删的那半句确在第 7 节 [C06]。训练设置裁定记录写着种子 20261007 排在 GPU 0 的 MIG 实例上 [C07]，试跑测过 MIG 上的每步时间 [C08]。没有找到与派发理由矛盾的文件。
- 一处与派发说的不一样，不是矛盾：派发说第 3.1 节与第 7 节里有“主机先不定、两机各建一次再比”的说法。r9 全文里没有这句话；r9 里与构建主机有关的是第 7 节末条，写的是“我的建议（待负责人定）”在 243 构建 [C09]。r9 里出现“两机”的两处说的是检查点两机各存一份，与构建无关，不要动。

## 3 r10 里要改的

1. 第 7 节第一条：删去“MTR 排卡前要查清 MIG 的划分与能否在其中一份上跑”。不再把 MIG 能不能用写成待查的事。仍没有读数的是该 MIG 实例分到多少显存、MTR 的峰值放不放得下；写成由试训的显存峰值回答。
2. 第 7 节末条：nuPlan 的 MTR 输入全量在 243 上建，由“我的建议（待负责人定）”改为已定，出处 [C04]（负责人 11-28 12:02，原话“同意”，对象是三句中的第一句）。WOMD 的 MTR 输入写到哪台仍未定，照旧。
3. 第 7 节加一条：142 上能写的是 `/tmp3`，可用约 3.5 TB，`/home` 已满。这是执行方 11-28 的读数，照此标注，不写成已核。可引服务器备查 [C05]，不重抄。
4. 第 7 节标题里的“未定”要随之改，因为其中一项已定。

## 4 不在这里的

试训派发还没有写；地图方案、评估装批都没有定（派发第 3 节）。

```claims
C01 | sha | T5\cl705_handoff_planted_signal\HANDOFF_CL705_PLANTED_SIGNAL.md | 919caf2429cf88142408e45a5912a1321c81d30705ee6fcbdf768392ba88fc16
C02 | sha | T5\cl706_servers_reference_and_design_fix\DISPATCH_CL706_DESIGN_PAGE_SECTION7_FIX.md | 26595038d4992ffddaa51ffdc3b8fe1e5e7728eb64cb179b9727bc9d72ed7b9a
C03 | sha | T5\cl695_design_r9\DESIGN_MTR_THIRD_MODEL_DRAFT_20261128_r9.md | 7ecc25579ef1714a4875600e0e6588500196a2f8cb59a83a0978b0eef0269fd1
C04 | sha | T5\cl697_ruling_cancel_b_build_on_243\RULING_CL697_CANCEL_B_FULL_BUILD_ON_243.md | 9cd98d986c4bfe3cabca2c8a7347ce75579f2cd78ef66b3a6efeb40c41060830
C05 | sha | T5\cl706_servers_reference_and_design_fix\SERVERS_142_243_241_REFERENCE_20261128.md | ca61b953a18a0c75b2830e8357ce479339af3fea844d914b10bd94621ac0ef0e
C06 | line | T5\cl695_design_r9\DESIGN_MTR_THIRD_MODEL_DRAFT_20261128_r9.md | 138 | contains "MTR 排卡前要查清 MIG 的划分与能否在其中一份上跑"
C07 | line | T5\cl471_wayformer_training\RULINGS_2026-11-21_2026_wayformer_training_settings.md | 29 | contains "20261007 在 GPU 0 的 MIG 实例同时开训"
C08 | line | T5\cl471_wayformer_training\RULINGS_2026-11-21_2026_wayformer_training_settings.md | 12 | contains "MIG 0.479 s"
C09 | line | T5\cl695_design_r9\DESIGN_MTR_THIRD_MODEL_DRAFT_20261128_r9.md | 143 | contains "我的建议（待负责人定）：nuPlan 的 MTR 输入在 243 构建"
```
