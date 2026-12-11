# 把关记录：CL436 正式 WOMD 读取的终态交付（241，2026-12-06）

Tier 3 - 写错的代价是把一次不可重来的评估真值读取当成干净完成而接受，或漏掉一条冻结条文的违背；恢复途径是对照终态回执 [C02] 与冻结条文重核，读数在本记录的处置落定之前不打开。
Action: none
统筹「科研（3）」记于 2026-12-06 09:58，skills 发布 `T5\cl635_skills_release_active` [C01]。交付方：「AutoBot WOMD读真值审查」，终态报告 [C03]。

## 1 结论

执行本身按签署的计划完成，我接受：一次准入，三颗种子各一次读取，次序与签署的一致，三颗都绑定签发的放行与代码清单，退出码全为 0，启动前与 joint 之后两次 S4 都通过且观测摘要相同。

另有一处冻结条文没有满足，责任在统筹一方（含我），不在执行方：补充说明 05 第 4 节要求读取后脚本在读取器放行之前定稿并记下摘要 [C04]，这一步没有做。交接件把它写成"不挡正式读取" [C05]，我在启动前把关 CL970 [C06] 时没有把放行对照补充说明 05 核，签署的 WALK 里也没有这一项。处置见第 3 节；在负责人定之前，登记读数与种子产物都不打开、不取回。

## 2 核对表

| 项 | 来源 | 结果 |
|---|---|---|
| 交付文件摘要 | 终态报告声明块 C01–C12 逐个在设备上重算 | 12 个全符；报告的提交检查回执为 PASS，填时后摘要等于文件 [C03] |
| 终态回执是服务器原样输出 | SSH 记录 6087 的标准输出摘要 [C07] | 等于终态回执摘要 [C02] |
| 末次 S4 是服务器原样输出 | SSH 记录 6088 的标准输出摘要 [C08] | 等于末次 S4 回执摘要 [C09] |
| 准入一次、所用启动计划 | 终态回执 admission 与本机签发件 FORMAL_LAUNCH.json [C10] | 一次，real 模式；启动计划摘要相同 |
| 放行身份 | 三条访问记录的 release_sha256 与本机签发件 RELEASE.json [C11] | 三条都相同 |
| 代码清单 | 三颗种子的 manifest_match 与本机签发件 CODE_MANIFEST.json [C12] | 都相同；joint 没有这一项，控制器只对种子写它，joint 只要求 DONE 存在 [C13][C14] |
| 次序与串行 | 终态登记 phases 与各段起止时刻 | 20261006、20261007、20261008、joint；后一段的启动不早于前一段的退出 |
| 读取次数 | 三条访问记录 attempt 与 complete_records | 各为 1；每条读取时刻都落在本颗子进程的起止之间 |
| 退出与异常 | 终态回执 [C02] 的四段 exit_code、stderr 摘要、run/STOP.json、控制器输出 | 退出码全 0；四段 stderr 与控制器输出都为空；STOP.json 不存在 |
| 场景字节摘要在读取内复核 | 读取器在摘要不符时停止 [C15] | 三颗都以 complete、退出码 0 结束，即没有触发这一停止 |
| EVO 门槛 | 各段 override 与控制器的核对 [C16]；WALK 预算行 [C17] | 生效 20 GB、存档 70 GB，与签署的一致 |
| S4 两次 | 启动前回执 [C18] 与末次回执 [C09] | 都是 61 个锚点、5,867 个场景通过；S2 基线与观测摘要两次相同 |
| 06:33 起的 SSH 中断 | SSH 记录 6054–6085 | 只有状态读取请求，返回码 255；这段时间没有别的 CL436 请求；服务器上的 joint 于 07:35:57 自行结束 |
| 状态读取不输出读数内容 | 状态脚本只打印产物的路径、字节数与摘要 [C19] | 本机只有读数文件的身份，没有内容 |
| 同期 241 上的其他请求 | 不属于 CL436 的 SSH 请求正文 | 都不含 cl436 路径（Wayformer 06 打分、盲终拟合 W0–W2、MTR），对本次读取无写入 |
| S3 两条日志 | 签署 WALK 的 EVIDENCE 段 [C20] | 两条记为一次摘要计算，不占正式读取次数，与报告一致 |
| 补充说明 05 的读取后脚本 | 第 4 节 [C04] | 未满足：脚本没有在放行之前定稿、记摘要 |

## 3 补充说明 05 第 4 节：处置建议（统筹的意见，待负责人定）

**我的做法：** 在读取后脚本定稿之前，任何人不打开、不取回 joint 的读数与种子产物。按第 4 节写脚本，先在演练 A 的产物上跑通第 4 节四项核对，记下摘要并推送打时间戳，再取回登记读数、在正式产物上运行脚本。披露写明：脚本定稿晚于读取器放行，但早于任何人看到任何读数，并附本记录。

**理由：** 第 4 节要求放行之前定稿，是为了让脚本在读数存在之前固定。读数现在已经在 241 上，但还没有人看过，本机只有身份与摘要。只要定稿发生在任何人看读数之前，这层保护的实质还在；一旦先看了 W1、W2 或主读数，补充说明 05 的量就再也说不上是事先固定的。

**主要风险：** 推迟看结果的时间，等于写脚本并在演练 A 上跑通的用时。这个用时我还没有估。另外，演练 A 的产物或正式产物里，第 2 节所需的逐场景文件与原预测账本是否还在 241 上，我没有核。这是执行方第 1 步要只读核的前提；如果已经不在，第 4 节在正式产物上就做不成，到时另报。

**会让我改主意的情况：** 负责人认为补充说明 05 只是描述量，不值得为它推迟主读数。

**备选：** 先打开主读数，脚本交一个看不到读数的会话写。不选的原因是我把关脚本时会知道读数，隔离做不到。

```claims
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C02 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\FORMAL_TERMINAL_241.json | 200b13d1eb4fd3d6e5d7e47302a5520fb40b588459da1b5f718215eab781ac43
C03 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\REPORT_CL436_FORMAL_TERMINAL_241.md | 7c1ff9448c66de5898f047ae386c90504ecad3e912967f6f192b777c8ecd831a
C04 | line | T5\cl909_keyan2_womd_addendum05_freeze\WOMD_REGISTRATION_ADDENDUM_05_FROZEN.md | 63 | contains "脚本在读取器放行之前定稿并记下摘要"
C05 | line | T5\cl969_handoff_keyan_3\HANDOFF_CL969_KEYAN_3.md | 131 | contains "它不挡正式读取"
C06 | sha | T5\cl970_keyan3_gate_womd_formal_presign\GATE_CL970_WOMD_FORMAL_PRESIGN.md | 4c9dd931f11ac4b736608d02fd0676af3ff67724ebe9201734dc13687dd42268
C07 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6087_10.4.42.241\meta.json | cea8b3519d1dc0d87984931166f795cd51a7f1499a4a268add019643bcefb62a
C08 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6088_10.4.42.241\meta.json | fb16aa4f6a03f14125b75ad7267f2d9e7a229179595622ff834706dcb1b18619
C09 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\FORMAL_S4_POST_241.json | b4d8c58afb80ec3ac0849b196631c6fb9df4ee2afb180f97489b6e6c40e6c374
C10 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\issued_20261206\FORMAL_LAUNCH.json | fa845cb56cb66b898b756263cedd42ecd04251f6a061ce3ca109cce5261eccd2
C11 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\issued_20261206\RELEASE.json | 6477f2e2a488012f1b903c19820f81a4f8c277b2538e10da66bfc8ec9e607588
C12 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\issued_20261206\CODE_MANIFEST.json | c5b0a5cacfd94e18d1373f7d57d777783b05312c3140e1c4f0c87b9f39d25987
C13 | line | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_evo_short\formal_serial_controller.py | 139 | contains "require((run/'joint/DONE').is_file(), 'joint_done')"
C14 | line | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_evo_short\formal_serial_controller.py | 146 | contains "append(log, 'match_manifest_evidence', phase=label"
C15 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\provider.py | 292 | contains "raise Stop('source_authentication', 'converted scenario digest mismatch')"
C16 | line | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_evo_short\formal_serial_controller.py | 134 | contains "'effective_evo_reserve_bytes': 20_000_000_000"
C17 | line | T5\cl893_autobot_rehearsal_result_review\formal_presign\FINAL_WALK_EVIDENCE_AND_UNSIGNED_SHEET.md | 16 | contains "每个子进程的 EVO 门槛 20,000,000,000 字节"
C18 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\FORMAL_PRELAUNCH_241.json | b6c6dd0919b7ba1dca20cb5d2e17d606644224bd6464b18db8f576efb63b6d3d
C19 | line | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\READ_CL436_FORMAL_STATUS_241.sh | 125 | contains "out['products']={key:ref(R/key) for key in receipts}"
C20 | line | T5\cl893_autobot_rehearsal_result_review\formal_presign\FINAL_WALK_EVIDENCE_AND_UNSIGNED_SHEET.md | 32 | contains "该次摘要计算不占正式读取次数"
```
