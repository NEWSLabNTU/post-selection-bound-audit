# CL108：重排后 v3 冻结前的跨家族复审（组包 + 一次 API 调用）

工作目录：`D:\Codex\2026-10-23\task-5`。新建 `cl108_cross_review\`，所有新文件放在这里。只做本地工作和一次 OpenAI API 调用，不连服务器，不改 `cl104_repack\`、`cl107_formal_v3\`、`cl98_server_test_d0_tools\` 下的任何文件，只读它们。

## 0. 前置条件（不满足就停下报告，不组包）
1. `cl107_formal_v3\FINAL_SHA_CL107.txt` 列出的每个文件逐个复算 SHA，全部一致。
2. `cl107_formal_v3\EQUIVALENCE_TABLE.json` 中没有任何「待填」或 `__CL107_PENDING` 占位，20 根齐全；`T8_ROOTS_V3.json` 中除 `basis` 的签字版 SHA 外没有占位。
3. 补充草稿中的全量 order-only 结论栏已按剩余阶段终态填写，并引用终态证据（`terminal.json` 的路径与 SHA）。
以上三条由用户告知可以开始时才检查；如果 CL107 尚未补齐，就停下，不要自行生成或补数。

## 1. 组包：`CROSS_REVIEW_PACKET_v6.md`（英文）
结构如下。凡是「全文」都原样贴入，并在标题行写 SHA-256；不得删节、改写或摘要代码。

**A. 背景（自写，约 1 页，只陈述事实，每条事实标出处文件）**
- 项目：AutoBot 在全量 nuPlan 上的正式训练，20 个训练根，705,832 个样本。数据盘是机械盘，按样本随机读成为瓶颈，所以按训练顺序重写各根 `0.h5`，内容等价，物理顺序改变；改完从头训练，不续跑。
- 重排与核对：每根 `verify_repack.py --root` 加上同一组输入的 `--order-only`；试点 0007 吞吐 146.70 对 37.30 样本/s；全部根已 COMMITTED（账本只代表空间）。
- 服务器 HDF5 为 2.0.0（h5py 读出），本地测试为 1.10.7。
- 用户的既有裁定（逐字引用）：`RULINGS_2026-11-06_1157_repack.md` 原文；B.2 选 a（新根表）；配对写 (COMMITTED, COMMITTED)、basis 指向签字版补充；`load_num_workers` 2→4，以预跑测量确认。

**B. 全文附件**
1. `cl107_formal_v3\FREEZE_EQUIVALENCE_ADDENDUM_v0_DRAFT.md`
2. `cl107_formal_v3\EQUIVALENCE_TABLE.md`
3. `cl107_formal_v3\make_addendum.py`
4. `cl104_repack\verify_repack.py`
5. `cl104_repack\repack_h5.py`
6. `cl104_repack\compare_manifest_identity.py`
7. `cl107_formal_v3\T8_ROOTS_V3.json`
8. `cl98_server_test_d0_tools\tpack_t8r2\T8_ROOTS_FINAL.json`（v2 旧根表，对照用）
9. `cl107_formal_v3\DIFF_run_formal_v2_to_v3.diff`
10. `cl107_formal_v3\CONFIG_DIFF_v2_TO_v3.json`
11. `cl107_formal_v3\FORMAL_RUN_APPLICATION_v3_DRAFT.md`
12. `cl107_formal_v3\job_prerun.py`、`run_prerun_start.py`、`PRERUN_REQUEST_DRAFT.md`
13. 摘录（注明文件、行号和文件 SHA）：
    - `cl98_server_test_d0_tools\cl99_formal\rev10\src\entry_samples.py` 第 1–100 行；
    - `cl98_server_test_d0_tools\cl99_formal\rev10\src\train_entry.py` 中写 `sample_manifest.jsonl` 的函数和 `build_loader` 全文；
    - `run_t8.py` 中根表检查函数全文（含第 191 行的配对规则）；
    - UniTraj `base_dataset.py` 中 `__getitem__` 及其调用到的、可能含随机性的函数（路径与 SHA 取自 `cl82_dev_v1_evidence\CL82_REPORT.md` 第 106 行的绑定；若本地没有这份源码，就写明「未附」，不要猜）。
14. 评估侧三项的依据摘录：`cl70_stage2_protocol\STAGE2_PROTOCOL_OF_RECORD_v0_70_DRAFT.md` 第 15–30、55–80 行；`plan_2026-10-31_first_training\RULINGS_2026-11-01_1614_F2_T7_values.md` 中「一、F2 的有效措辞」一节；`plan_2026-10-31_first_training\RESEARCH_CLAIM_FRAMEWORK_v1.md` 中含 `HEADROOM_ORDINAL_VALIDITY` 的段落。

**C. 请复审回答的问题（原样写入包中）**

> You are an independent reviewer from a different model family. Be concrete: every finding must cite file + line from the material above, and be labelled [BLOCKER] (must fix before the equivalence addendum is signed or v3 is started), [MAJOR], or [MINOR]. Do not restate what is correct unless asked.
>
> Q1 Equivalence claim. Does the evidence (verify --root per root, order-only on the same inputs, the table) actually support the addendum's definition of equivalence (same group set and keys; per dataset identical dtype, shape and bytes; identical root attrs; file_list.pkl same keys and key order, only h5_path differs)? Name any property the addendum claims but verify_repack.py does not check, and any wording that overstates. Is the HDF5 2.0.0 (server) vs 1.10.7 (local tests) difference a risk to the claim or to training reads?
>
> Q2 Acceptance chain in v3. v3 binds new roots with (ledger COMMITTED, acceptance COMMITTED) and basis = the user-signed addendum, keeping each root's original basis (18 batch receipts; 0001 and 0008 originally CLOSED_RESIDUAL accepted by ruling) as a column in the addendum. Is any check that v2 enforced weakened or bypassed in v3 (compare entry_samples.py, the run_t8 root-table check, T8_ROOTS_V3 vs T8_ROOTS_FINAL)? Is the chain from original acceptance → equivalence → signature sound?
>
> Q3 Config v2→v3. Are all differences in CONFIG_DIFF_v2_TO_v3.json limited to: root paths/SHAs/file_list SHAs, load_num_workers 2→4, run identity/exp_name/output paths, and derived SHAs? Does load_num_workers 2→4 change anything scientific: sample order seen by the optimizer (sampler, DataLoader in_order behaviour), per-sample values (any randomness in __getitem__ seeded per worker), or determinism/resume guarantees? If the getitem source is not attached, say what must be checked.
>
> Q4 Prerun. Does job_prerun.py prove, on the same code path and config the formal v3 run will use, that the training sample sequence (root_id, h5_name, record_key) equals the old run's manifest (SHA a5a28b88…)? Any way it could pass while the formal run reads a different order or different files? Is the workers-4 decision rule (confirm iff samples/s(4) ≥ samples/s(2) and peak PSS ≤ M; residency ≥10% → inconclusive; fixed order 2 then 4) adequate, and what is its main weakness?
>
> Q5 Three optional evaluation-side additions, to be decided before formal training starts (F2: method spec and validation plan frozen before training; nothing may be chosen after seeing D2/dev results). For each, answer ADD / DO NOT ADD with reasons, and if ADD, the minimal wording:
> (a) report, per vehicle-day and descriptively only, the worst achievable loss L_d next to oracle headroom H_d, and the correlation of H_d with L_d, in the unfrozen HEADROOM amendment — motivation: in an exploratory side study with two weak predictors, ~60% of scenes had best gain < worst loss, suggesting headroom may partly measure symmetric sensitivity to any swap;
> (b) a descriptive learning curve for G_direct on dev (20/30/40 vehicle-days, fixed-seed repeated subsampling), explicitly not usable to argue "more data would make it significant";
> (c) pin the dev OOF grouping unit for G_direct (threshold selection, precision screen, positive control) to vehicle-day — all windows and all actions of one vehicle-day in one fold — since the protocol says "grouped OOF" without naming the unit; the side study saw action-level random splits inflate AUC from ~0.58 to ~0.96.
>
> End with: a list of BLOCKERs only (or "none"), then a one-paragraph overall judgement on whether the user can sign the addendum and proceed to the prerun.

## 2. 发送
- 与 `cl104_repack\cross_review_05\request_meta.json` 完全相同的方式：模型 `gpt-6-astra`，Responses API，`reasoning.effort = xhigh`，一条 user 消息，内容为包全文，不加 system 或 instructions。
- API key 只从环境变量读取；不打印、不写入任何文件，也不出现在日志里。
- 只调用一次。失败（非 200 或超时）就记录后停下，不重试，等用户批准再发。
- 发送前在本地算出包的 SHA-256，写入 `request_meta.json`（字段同 cross_review_05）。

## 3. 存档到 `cl108_cross_review\cross_review_06\`
`request_meta.json`、`response_raw.json`、`response.md`（只提取正文文本，不改写）、`SHA.txt`；包本身另存为 `cl108_cross_review\CROSS_REVIEW_PACKET_v6.md`。

## 4. 交回
- 包的 SHA 和大小，以及附件清单（每项的文件名和 SHA）。
- `response.md` 原文。不要总结、改写或筛选，由审查方自己读。
- `request_meta.json` 原文。
- 若有未附的材料（例如 getitem 源码），逐项列出并说明原因。

不做任何修复，不改任何被复审的文件。
