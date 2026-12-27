# 补充 CL1017-04：MTR WOMD 08 终态检查点的“两份”指 241 原生加 NAS 只读副本 [C01]

Tier 1 - 判错的代价是 08 账本因一条不属于本线的归档要求空等，或往 243 写了没授权的东西；恢复途径：本件不启动任何运行，只更正派发里的一句引用 [N01]。
Action: none

写于 2026-12-11 20:26，会话「科研（7）」，技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl829_mtr_formal_training_entry\exec\mtr08_ledgers_139_20261211\STEP0_AND_PREP_CL1017_20261211.md` 的会话「MTR WOMD（241）」[C02]。

## 审查方的错误

CL1017 开跑条件第 2 条写了“终态检查点照 CL1013 第 3 节存了两份”[C03]。CL1013 第 3 节讲的是 Wayformer WOMD [C04]，那里的两份是本机一份、243 一份只读目录 [C05]，与 MTR 这条线无关。这句是我引错了出处 [N01]。

## 答复

- 你的读法对。开跑条件第 2 条改为：08 在 241 上有原生终态（第 40 轮），并且 NAS 上有可读的副本和张量摘要回执。这就是本线交接件写定的检查点约定 [C06][C07]，06、07 也是这样做的 [N01]。
- 不写 243，也不另存本机一份 [N01]。
- 第 2 条之外，CL1017 不变。两个条件满足后，照你记录里的开跑顺序做，不必再来问 [C08]。

## 你报的其余几项

- 新版轮询、两次读 241 只隔 3 分钟：都是工程上的事，你已经处理，记下就行，不用再做别的 [N01]。
- a0002 停下、续成 a0003：停因是 CUDA 启动超时，负责人 12-07 的原话允许从最后一个已归档的检查点续跑 [C09]；续跑由看守执行；你的记录写明第三个看守是另一会话 17:45 加的 [C10]。这些事后记录即可 [N01]。

```claims
C01 | sha | T5\cl1017_ndp08_243_and_118_reuse\DISPATCH_CL1017_MTR_WOMD08_LEDGERS.md | 1739366002b1a738219ad06354b7cc1546d619aa25b4887cb0b0d5e9624e3359
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr08_ledgers_139_20261211\STEP0_AND_PREP_CL1017_20261211.md | 66a19d9657f347ac1f36e194ecb84e38336df88fe44543522dd23f1e4ae880d7
C03 | line | T5\cl1017_ndp08_243_and_118_reuse\DISPATCH_CL1017_MTR_WOMD08_LEDGERS.md | 27 | contains "终态检查点照 CL1013 第 3 节存了两份"
C04 | line | T5\cl1013_coord_answers_mtr08_wfwomd\DECISIONS_CL1013_MTR08_OOM_WFWOMD_P5_ARCHIVE.md | 25 | contains "## 3 Wayformer WOMD：中间 checkpoint 存不存"
C05 | line | T5\cl1013_coord_answers_mtr08_wfwomd\DECISIONS_CL1013_MTR08_OOM_WFWOMD_P5_ARCHIVE.md | 27 | contains "本机一份，243 一份只读目录"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\HANDOFF_CL829_WOMD_241_20261206.md | 70 | contains "NAS second copies are under `/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/<seed>`"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\HANDOFF_CL829_WOMD_241_20261206.md | 28 | contains "readable NAS replicas/receipts"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\mtr08_ledgers_139_20261211\STEP0_AND_PREP_CL1017_20261211.md | 48 | contains "## 开跑顺序"
C09 | ruling | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery16\USER_INSTRUCTION_20261207_1944_S07_S08_MANUAL.md | 5 | contains "遇到 CUDA 启动超时就从最后一个已归档的检查点续跑，绝不重跑"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\mtr08_ledgers_139_20261211\STEP0_AND_PREP_CL1017_20261211.md | 61 | contains "另一会话 17:45 在 241 上加了第三个看守"
N01 | nocode | 统筹对一条派发引用错误的更正与答复，不涉及代码
```
