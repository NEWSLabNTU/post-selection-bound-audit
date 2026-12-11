# CL108b：针对 CL107 r5 修正的定向跨家族复审（组包 + 一次 API 调用）

工作目录：`D:\Codex\2026-10-23\task-5\cl108_cross_review\`。所有新文件都放在这个目录里。
范围：只做本地工作，外加一次 OpenAI API 调用。不连服务器。被审文件只读，不做任何修改。

## 0. 前置核对（任一项不符就停下报告）
- `cl107_formal_v3\FINAL_SHA_CL107.txt` 的 SHA-256 应为 `76f06f22738d20d18749978623c4c777dd353b1cf171df32248bac1a9b196716`；清单里列出的文件逐个复算，必须全部一致。
- 上一轮复审原文 `cross_review_06\response.md` 的 SHA 应为 `1360a2c7…`（逐字核对完整值）。
- 用户裁定文件 `plan_2026-10-31_first_training\RULINGS_2026-11-08_0030_eval_side.md` 的 SHA 应为 `bba0e6359c84243d2f8267942c06f31d729b06ce9da30040d4532d8588449f1d`。

## 1. 组包：`CROSS_REVIEW_PACKET_v7.md`（英文）
**全文附件**原样贴入，标题行写上该文件的 SHA；**摘录**按 v6 的格式加 `NNNNN| ` 行号前缀，并在包内说明这是唯一的改动。

1. 开头说明（自写，不超过 15 行）：这是对 v6 复审的定向复核；v6 的全部 findings 列在后面；作者已按 v6 修改；另外，审计中 (i) 那一项被用户放行，放行推理已写进 `SOURCE_AUDIT_C1_P1.md`。
2. v6 复审原文（全文）：`cross_review_06\response.md`。
3. 本轮 diff（全文）：`cl107_formal_v3\DIFF_CL107_r4_to_r5.diff`。
4. 改动后的文件（全文）：
   - `job_prerun.py`
   - `make_addendum.py`
   - `check_launch_vs_prerun.py`
   - `SOURCE_AUDIT_C1_P1.md`
   - `FREEZE_EQUIVALENCE_ADDENDUM_v0_DRAFT.md`
   - `EVAL_SIDE_REGISTRATION_ADDENDUM_v0_DRAFT.md`
   - `PRERUN_REQUEST_DRAFT.md`
   - `FORMAL_RUN_APPLICATION_v3_DRAFT.md`
   - `tests/test_cl107.py`
5. 用户裁定原文（全文）：`RULINGS_2026-11-08_0030_eval_side.md`。
6. 评估侧对照摘录（与 v6 包相同）：
   - `STAGE2_PROTOCOL_OF_RECORD_v0_70_DRAFT.md`：第 15–30 行、第 55–80 行；
   - `RULINGS_2026-11-01_1614_F2_T7_values.md`：第 13–19 行；
   - `RESEARCH_CLAIM_FRAMEWORK_v1.md`：第 78–89 行。
   另外，在 `plan_2026-10-31_first_training\PRETRAINING_DECISION_PACK_v6.md` 和 `RESEARCH_CLAIM_FRAMEWORK_v1.md` 中搜索 headroom（H_d / oracle headroom）的定义段落，有就加入摘录；**找不到就写明「未找到」，不要自己补写定义。**
7. 摘录 `train_entry.py`（rev10）第 655–690 行，即模型构建与数据装配的顺序。

**问题**（原样写入包中）：

> You are re-checking your own v6 review. Cite file + line for every statement; label new findings [BLOCKER]/[MAJOR]/[MINOR].
> R1. For each v6 finding (E1, E2, E3, A1, C1, P1, P2, P3, P4, V1, V2, V3): FIXED / PARTLY FIXED / NOT FIXED / NOT APPLICABLE, one sentence each with evidence.
> R2. P3 specifically: can workers4_confirmed now be produced when PSS sampling raised, stopped early, had any incomplete sample, or covered too little of the timed interval? Is expected_min_samples = max(3, floor(wall_s/interval) − 1) reasonable?
> R3. P1(1): the model is built before the dataset shuffle (train_entry.py:673→674). The authors argue the prerun (which skips model construction) can then only fail falsely (identity_mismatch), never pass falsely, and that formal v3 and the old run share the same rev10 path so model construction affects both identically. Is this reasoning correct? Any path where the prerun passes yet formal v3's optimizer-facing order differs from the old run?
> R4. check_launch_vs_prerun.py: does it bind the launch to what the prerun actually tested, allowing only the signed basis SHA and the start-made frozen fields? Any way a stale or different config/root/source binding passes?
> R5. EVAL_SIDE_REGISTRATION_ADDENDUM: is the (a) L_d definition consistent with how H_d / oracle headroom is defined in the supplied protocol excerpts (same action set, loss, population, weighting)? If H_d's definition is not in the excerpts, say exactly what must be pinned before freezing. Is (c) consistent with protocol §1 dependence handling and F2?
> R6. Equivalence addendum: after E1/E2/A1, is the signed-version wording now appropriately scoped?
> End with: BLOCKERs for (i) starting the prerun, (ii) signing the equivalence addendum, (iii) freezing the eval-side registration — each "none" or a list.

## 2. 发送与存档
发送方式与 v6 完全相同：
- 模型 `gpt-6-astra`，Responses API，`reasoning.effort = xhigh`；
- 一条 user 消息，内容就是包的全文；
- API key 只从环境变量读取，不打印、不写入任何文件。

只调用一次；失败就停下，不重试。
存档放在 `cl108_cross_review\cross_review_07\`，文件与 cross_review_06 相同：`request_meta.json`、`response_raw.json`、`response.md`、`SHA.txt`。

## 3. 交回
- 包的 SHA 和附件清单；
- `request_meta.json` 原文；
- `response.md` 原文，不要总结，也不要筛选。

不做任何修复。
