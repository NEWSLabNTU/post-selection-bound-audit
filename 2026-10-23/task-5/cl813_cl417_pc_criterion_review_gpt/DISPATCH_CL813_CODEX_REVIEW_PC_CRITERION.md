# CL813 派发：GPT 一侧终审——CL417 正对照修订稿 r2 的判据与构造（在任何训练窗口读数之前，给 Codex）

级别 1 - 写错的代价是正对照按一条有缺陷的判据放行或挡住两臂各一次的 dev 解锁；恢复途径是本审阅在任何训练窗口打分之前完成，判据可在读数前改。
Action: read-only
写于 2026-11-30 23:13，CL765 M_Y terminal originals handoff 会话（负责 CL417 审查），skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]，提交检查 v5。收件：新开的 Codex 会话。写入目标：只新建 `T5\cl813_cl417_pc_criterion_review_gpt\REVIEW_CL813_CODEX.md`。

发送条件：负责人把本派发发给你，即批准你照做。

## 0 背景（自足）

- CL417 检验的是：从训练池联合删去一组车辆编号及其 dev 日期后，同一批 dev 窗口上的原生 Top-1 ADE（J）与事后可改善空间（H、Hdel）怎样变化。两臂同种子，只差删表：M_X 删 X 块，M_Y 删 Y 块 [C02][N01]。
- 正对照（修订稿 r2 [C03]）：在被删车日自己的训练窗口上，X 块 M_Y 见过、M_X 没见过，Y 块反之，用与 dev 相同的配对、权重与 D5 构造算 e_X、e_Y、e、δ [C04]。判读只看 J。通过要同时满足：e(J) 的 D5 带下端严格大于 0；e_X(J) 与 e_Y(J) 两个点值都严格大于 0 [C05]。不通过就不开任何 dev 解锁 [N01]。
- 训练窗口规模：X 19 车日、57 录制、6,270 窗；Y 20 车日、69 录制、6,670 窗 [C06]。
- 窗口与台账正在由执行方建（CL799 派发与补充 01、验收计划）[C07][C08][C09][C10][C11][C12]。判据在签字前保持盲态，台账建成后才用训练标签打分 [N01]。
- 审查方的封存判断已在送审前写定，摘要前 12 位 `25143dd2ac12`；它不在本派发列出的路径里，不必找。

## 1 要读的

修订稿 r2 [C03] 全文；冻结设计 [C02] 全文（重点第 120–188 行）；负责人裁定与补充 [C13][C05]；CL770 报告的 C 部分 [C06]；D5 实现 [C14] 与 `metrics.py` [C15]；CL799 派发、补充 01 与四份验收计划 [C07]–[C12]。第 0 步核本派发旁原名回执以 `RESULT: PASS` 结尾、记的是收到的字节，并核各摘要；不符就停下。不读任何标签、打分输出或台账内容；不打开目录名以 `_s` 结尾或含 `judgement` 的目录。

## 2 要回答的

1. 除了暴露，还有什么能让 e_X(J) 与 e_Y(J) 同时大于 0？对每个给出机制与能区分它的观察 [N01]。
2. 判据能挡住哪些管线错误、挡不住哪些？至少逐一判断：块映射整体写反、单块写反、Y 块未取负、同日内窗口配对错位、窗口放错块、两臂身份互换。挡不住的，指出现有的哪一步（若有）能挡。
3. 训练窗口上 c 与 c − δ 记 NA、不设负对照（r2 第 3 节的论证）是否成立。
4. 判据作为"能开 dev 解锁"的前提，太松或太严？若要改，给出带推导的具体改法。
5. 回答时缺了什么事实。

## 3 交付

`REVIEW_CL813_CODEX.md`（英文，不超过约 500 词，第一行 `ACCEPT` 或 `REVISE`），REVISE 逐条给文件与行；然后停下。不提新议题，不建议防御性改动或新增读数，除非它直接回答第 2 节的问题。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C03 | sha | T5\cl799_cl417_positive_control\DESIGN_CL417_POSITIVE_CONTROL_20261130_r2.md | 832c0e1dfcefd2707e16c80f73e50b4ad7ff87930541cd3c7b9991876ab91727
C04 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 126 | contains "对每个 Q ∈ {J,H,Hdel}"
C05 | sha | T5\cl770_cl417_eval_implementation\RULING_CL770_GATE_FOLLOWUP_20261130_ADDENDUM_01.md | 7a8964b80fd7a509d5af20e8fd60205e2c3bdd79093878b4de43f7ef8dcbc903
C06 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\REPORT_CL770_B_AND_C.md | 29 | contains "3,632,776"
C07 | sha | T5\cl799_cl417_positive_control\DISPATCH_CL799_TRAIN_WINDOW_LEDGERS_20261130.md | 3a564d3803b1d0afbb85440ed72fea9fcdc606cc2d0b2118554922d2d887dce2
C08 | sha | T5\cl799_cl417_positive_control\SUPPLEMENT_01_CL799_P4_CORRECTION.md | e22056973da81c964d2297eca8d82425d5f54be8c73f898e2fb1013f9abd62a1
C09 | sha | T5\cl799_cl417_positive_control\cl799_build_01\resume_supp01\ACCEPTANCE_CL799_SELECTION.md | df0341d78f0f8e0989dbe67cc2d2c31d01db5998b99019b3a67eb2072c94e5c5
C10 | sha | T5\cl799_cl417_positive_control\cl799_build_01\resume_supp01\ACCEPTANCE_CL799_MEMBERSHIP.md | 1b37e212d21a3948307a9abd315dab0c44ec7343d676b4a8fcff12faeac0a245
C11 | sha | T5\cl799_cl417_positive_control\cl799_build_01\resume_supp01\ACCEPTANCE_CL799_CACHE.md | 321a581c4e7f5f532fcd69e9708f28a6b796fbab7e2eb60f12cddc8bb1a0a886
C12 | sha | T5\cl799_cl417_positive_control\cl799_build_01\resume_supp01\ACCEPTANCE_CL799_LEDGERS.md | 253bc6e5c584832d273d654772eb25cbae651c0a58fdaf55b62fbcaf7fb87a6d
C13 | sha | T5\cl770_cl417_eval_implementation\RULING_CL770_GATE_FOLLOWUP_20261130.md | 38584c6955df4124c34496c9188cddbf73e5a3aa67893cd6762ed478ac0bcaab
C14 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5.py | acaa60645b0fdd740daf49e351d5a66aacf7c1a4cc370f110eecc2d569e78268
C15 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\metrics.py | 98ee4f8f029aa2a451be0ddc4fece1442c09d9c23b49883dd0bc4f4c655562e4
N01 | nocode | background and questions for the reviewer restating the design and rulings; asserts nothing about what code does
```
