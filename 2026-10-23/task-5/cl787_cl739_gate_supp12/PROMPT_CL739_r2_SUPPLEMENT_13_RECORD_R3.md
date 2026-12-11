# CL739 r2 补充 13：冻结记录 r3（按 final2 字节重生成代码行引用、恢复取代说明里的现状三句）；241 只读核对残留看门狗

级别 1 - 写错的代价是签字的冻结记录引错代码行或漏掉解锁要求；恢复途径是签字之前改，本补充不改包、不在 241 上运行任何测试。
Action: run [final2 包 C03，本补充不运行它，只读它的字节]
写于 2026-11-30 02:37，审查方。skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C04]，照附。收件：交付了 `DELIVERY_SUPP12_CL739.md` [C02] 的会话（CL739 执行方）。负责人发出本文件即批准第 2 节第 2 条在 241 上的只读核对。

## 0 判定

- 补充 12 的代码与 241 验收接受，final2 包 [C03] 不再改。核对见把关记录 [C01]。
- 冻结记录 r2 [C05] 不接受：正文的代码行引用仍是最终包的行号，而 final2 的 `run_planted.py` 多了 10 行、`s07_watchdog.py` 也变了；取代说明删掉了 v1_3 版的整段，连同其中三句现状（把关记录核对表 #11、#12）。
- 审查方的错：补充 12 没有把“代码行引用按新字节重生成”写进性质。

## 1 要满足的性质（写法由你定）

1. **`FREEZE_RECORD_v1_3_r3.md` 里每一处代码行引用都指向 final2 字节里的那一行。** 范围：取代说明与各版原文里，形如“文件名加冒号加行号”和“冒号加行号”的引用，凡指 `run_planted.py`、`s07_watchdog.py` 的，都由脚本按 final2 树重新定位后写入，并输出“旧号、新号、该行内容”的对照表；其余文件（驱动、读数模块等）在 final2 里字节未变，原引用保留，脚本照样核一遍。
   - 必须失败的情形：把任一引用改回最终包的旧行号，核对脚本报不符。
2. **取代说明写现状，并保留历史。**
   - 新的取代说明除 r2 已写的内容外，写明：真实运行时解锁的 `addendum07_sha256` 要等于包内 07 副本 cc02811c… 的摘要；下面各版原文里“仍是测试值”“冻结时把该文件换成冻结版 07”一类句子由本条取代；07 在签字前若再改，只换包内副本并重跑相关检查。
   - v1_3 版（`FREEZE_RECORD_v1_3.md` [C06]）的取代说明整段保留在新说明之下，与 r5 及更早各版原文一样不改。
   - 必须失败的情形：上面三句任一缺失，或 v1_3 版那段与原文不逐字相同，范围检查报不合。
3. **“补充 09”一节写 final2 的证据。** 在原有 r5 证据之后加 final2 在 241 上的数：P33 两例的结束时间、写记录报错与阻塞两种注入的结束时间、两份文件发布中断的结果；每个数由脚本从补充 12 的原始日志读出，不手抄。
4. **其余各节逐字不变。** 范围检查给出 r3 对 r2 的 diff 只落在上面三处。

## 2 你要做的

1. 第 0 步：核本补充与 [C01]–[C08] 的摘要、本补充旁原名回执以 `RESULT: PASS` 结尾且记的是收到的字节；不符就停下。
2. 241 只读：列出本账号下命令行含 `s07_watchdog` 的进程（按代码不会有；若有，只记录 pid、启动时间与命令行，不结束它，停下报告）。原始输出由 SSH 记录保留。
3. 写 `FREEZE_RECORD_v1_3_r3.md`（放在 `v1_3_final2\attempt2\` 下，与 r2 并列；未签）、行号对照表与核对输出、范围检查与 diff。

## 3 停下报告的情形

- 需要改 final2 包里的任何字节。
- 任何一步会打开真实收益或标签表。
- 241 上发现残留的看门狗进程。
- 检查第二次不过：不为通过而改检查，存原始输出，停下。

## 4 交付

`FREEZE_RECORD_v1_3_r3.md`、它对 r2 的 diff、行号对照表、各项核对的原始输出、241 只读核对的 SSH 记录编号；会话扫描。然后停下。

```claims
C01 | sha | T5\cl787_cl739_gate_supp12\GATE_CL787_SUPP12_DELIVERY_r3.md | 8d31c2f58e7538434b03dfe0e281d65a97f2a9bf0c9bc75d223389e477e7244e
C02 | sha | T5\cl739_v1_3_and_stage0_dispatch\DELIVERY_SUPP12_CL739.md | 8ad598ca7e8fd2f0f1b203ded1ce88c7dd6349a2d1ddad2629ff06098dd91ecd
C03 | exec | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\V1_3_PACKAGE_CL739_final2.tar | 4fda9784756124002c99c0132b473213a7e7ded36f09ee6549d95b571c62933a
C04 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C05 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\FREEZE_RECORD_v1_3_r2.md | 0e4c5fd107a50551ffb35d8039b69755209e52b07398fea9c35b78dd5b8ff832
C06 | sha | T5\cl739_v1_3_and_stage0_dispatch\FREEZE_RECORD_v1_3.md | 8a1c184de41084ff45b148ae89246b21a2f9ec5125af566fce270ee8342a7449
C07 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\fetch_final2\faults.log | 3fa746d41cdf5dcf29110974ed6c1dce334e81fc68992adee5b0e07f61128418
C08 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\fetch_final2\tests_supp11.log | bd0ca9bd6dbc4f6234c1ff2da5324b08e93d6f4634a3ec704407fede56241b1d
```
