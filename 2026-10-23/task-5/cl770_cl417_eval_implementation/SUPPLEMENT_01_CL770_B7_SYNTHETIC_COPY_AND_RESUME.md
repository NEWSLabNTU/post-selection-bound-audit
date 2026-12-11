# CL770 补充 01：对停点报告的把关与裁定——B7 改用 synthetic 台账副本；A 部分即刻继续

级别 2 - 写错的代价是演练走的接口与真实评估不同而漏掉真实路径上的缺陷，或 241 卡 1 的台账运行再被耽搁；恢复途径是本补充全程不读 dev 标签，台账可同机续建，真实解锁前审查方按真实代码重写走查、标出未演练的行。
Action: launch
写于 2026-11-29 10:30，CL417 审查会话，skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]。收件：交付了 `T5\cl770_cl417_eval_implementation\REPORT_CL770_STEP0_AND_B7_STOP.md` [C02] 的会话。补充（不取代）CL770 派发 [C03]；派发里未在此提到的条文照旧。负责人发出本文件即为批准第 2 节的做法。

## 审查方的错

CL770 第 2 节 B7 要求“在两臂真实的无标签台账上，用合成真值（`DictTruth` 的 `synthetic` 分区）”演练。`scoring.py` 第 139–140 行在读任何分片之前先比较台账头的分区与真值源的分区 [C04]，真实台账头的分区是 dev，所以这条要求不可能执行。我在走查第 8 行引过这两行 [C05]，写 B7 时没有拿它对照。归类：写出的预期没有对照代码（已有规则，TALLY +1）。你按停止条款停下是对的。

## 1 停点报告的把关

| 项 | 来源 | 结果 |
|---|---|---|
| 报告与回执 | [C02]；回执 [C06] | 本机摘要 fcfb2cc0… 等于回执记录值，`RESULT: PASS` |
| 守卫拒绝 | 脚本 [C07] 全文与首次输出 [C08]；`scoring.py` 第 139–140 行 [C04]；`cl149_gate.py` 第 263 行 [C09] | 成立：脚本只读一份正式台账头（已核摘要），用空的合成表和不存在的路径调用，三处拒绝都发生在打开任何分片、cache 或 H5 之前；F3 入口把真值源写死为 dev |
| 历史调用与耗时 | `s7_launch.sh` 第 1–30 行 [C10]；CL135 报告第 295、300 行 [C11] | 成立：批 128、highest、CUBLAS、GPU1 总线核对；首遍台账 35:47、12,452,154,388 B |
| 正对照可行性 | 报告第 28 行 [C02] | 收到：现有 P2 表给不出按 dev ego 口径的训练窗口数，要先做覆盖计数 |

## 2 裁定

1. **A 部分（A0–A4）现在就做**，台账用已登记的 `cl131.ledger` [C15]。 它们不依赖 B7。CL770 里没有写明 B 停下时 A 是否继续，这是派发的缺口，不是你的错。
2. **B1–B6 照 CL770 实现。**
3. **B7 改为：**
   - 在一次性的演练根下，为每臂建一份 synthetic 台账副本：`HEADER.json` 只把 `split` 改为 `synthetic`，并加一栏记下真实台账头的摘要；`LEDGER.jsonl` 与全部分片和真实台账逐字节相同（链接或复制由你定，逐件核摘要）。
   - 合成真值走与真实运行相同的读取类 `H5Truth`：用 `synthetic` 分区，读一份你在演练根里写的合成 H5，组名取自真实 cache 元数据里的 `h5_group`（cache_build.py 第 209 行 [C12]），形态与真实一致（含 30 帧不全有效的窗口、整日无共同窗的日）。不用 `DictTruth`，因为它绕过了 H5 组的映射。
   - 全量打分照原命令行运行（`cl131.scoring` 的主函数按台账头的分区构造真值源 [C13]，不需要解锁）。
   - F3 的入口把真值源写死为 dev [C09]，所以演练改为在外层子进程里调用同一模块的 `assemble` 与 `run_gate`，传入 synthetic 的 `H5Truth`。这一段不是对 `cl149_gate.py` 主函数第 259–270 行的演练，交付里如实写成“未演练”，连同你已有的拒绝证据 [C08] 一起交回。我会在重写走查时决定它在真实运行前怎样补核。
   - 其余照 CL770 第 2 节 B7：真实顺序、独立子进程、负例预写分支。
4. **正对照覆盖计数（只计数，不打分）：** 准许读训练分区的数据（训练标签不受保护 [C14]），为 X、Y 两块的训练车日各数出能按 dev ego 口径取出的窗口：ego 为预测对象、锚点与 21 帧历史齐、51 帧有效性与时间戳齐，按块报车日、录制、窗口数，并按正式台账的每窗动作量估卡时与盘量。不建 cache、不建台账、不打分。

## 3 不变的约束

CL770 第 3 节全部照旧：不读任何 dev、确认集、封存或留出的标签；不生成真实解锁文件；不写访问日志；不改任何绑定工具的字节。synthetic 副本与合成 H5 只在演练根里，不得放到真实台账或真实 dev H5 的路径上。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl770_cl417_eval_implementation\REPORT_CL770_STEP0_AND_B7_STOP.md | fcfb2cc0ed72ada24a69fc94fadc3793196bf61a98f39cc1471d57bfcb7c1564
C03 | sha | T5\cl770_cl417_eval_implementation\DISPATCH_CL770_CL417_EVAL_IMPLEMENTATION.md | e399490e1ffe884b16f50d84cb9357eb0cdd7f8105c796a8391d1665acc82427
C04 | line | T5\cl131_post_seed2_tools\tools\cl131\scoring.py | 140 | contains "raise BlindRefused('ledger split %s != truth gate split %s'"
C05 | line | T5\cl768_cl417_eval_prelaunch\WALK_CL417_EVAL_20261129.md | 19 | contains "台账与真值的 split 不符即拒绝（第 139–142 行）"
C06 | output | T5\cl770_cl417_eval_implementation\CLAIMS_REPORT_CL770_STEP0_AND_B7_STOP.txt | regex draft sha256 after fill: fcfb2cc0ed72ada24a69fc94fadc3793196bf61a98f39cc1471d57bfcb7c1564 | exactly 1
C07 | sha | T5\cl770_cl417_eval_implementation\check_cl770_b7_guard_contract.py | 1ce0afbdb82f1544ccd74b633e110fd44c51157ec2d141b40cc9380d37fdb1e1
C08 | sha | T5\cl770_cl417_eval_implementation\check_cl770_b7_guard_contract_first.txt | 0a0e4bd5a594265dbb72b8b8b49dfc8e3f81dcee94646d3aaa36a2667d43d3fc
C09 | line | T5\cl149_seed2_usability_gate\cl149_gate.py | 263 | contains "truth = H5Truth('dev', a.h5, a.cache, PURPOSE, unlock)"
C10 | sha | T5\cl135_seed2_formal_labelfree\s7_launch.sh | 09ac2d64e1c359c4cf416605ccfc8e64fcd75315e1d3b3a0dfa6417f363810a7
C11 | line | T5\cl135_seed2_formal_labelfree\REPORT_CL135.md | 300 | contains "35:47"
C12 | line | T5\cl131_post_seed2_tools\tools\cl131\cache_build.py | 209 | contains "meta.update(h5_group=line['group_name']"
C13 | line | T5\cl131_post_seed2_tools\tools\cl131\scoring.py | 193 | contains "truth = H5Truth(header['split'], a.h5, a.cache, 'scoring', unlock)"
C15 | exec | T5\cl131_post_seed2_tools\tools\cl131\ledger.py | 45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5
C14 | line | T5\cl131_post_seed2_tools\tools\cl131\common.py | 33 | contains "SPLITS_OPEN = ('synthetic', 'train')"
```
