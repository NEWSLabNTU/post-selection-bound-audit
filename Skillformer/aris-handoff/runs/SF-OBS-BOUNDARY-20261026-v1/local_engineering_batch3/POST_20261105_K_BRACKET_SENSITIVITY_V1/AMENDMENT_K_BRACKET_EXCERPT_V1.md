# AMENDMENT 摘录：K 冻结前的方案 B 有界夹逼敏感性

来源：`aris-handoff/AMENDMENT_REQUEST.md` 第 558–582 行。此摘录只用于跨家族只读复审，不替代原文件。

## 用户决定（2026-11-05）

用户原文：

> 批准按方案 B 做有界夹逼敏感性检查；不改变注册 K 规则，检查通过后仍须由我明确冻结 K。

本决定采纳 read2 后 fresh Claude Opus 5.5 方法学咨询 review216 的方案 B，但不修改合同、预注册或已登记 K 规则：

1. 注册分支仍只使用固定 lidar 时间线得到的 future-complete proxy A 占用；候选 `K_E=[4,6,8,12,16]`、`K_M=[2,3,4]`、`K_N=[2,3]`、`n_min=30`、seeds 0–4、固定 seed0 中心、1000 轮、父 cell 等权 ARI、含空 cell 的 90% 占用与最小候选退路均不变。
2. 诊断上界使用同一批已验收 A input-only arrays 中的全部记录。每个候选、每层、每个父 cell 的两个人口都分配到同一次 D0 拟合产生的完全相同中心；上界不成为新规则，也不能替代注册分支。
3. 诊断必须报告两个人口的逐候选 cell 计数、`>=30` cell 数、占用比例，以及距 30 条阈值 `-3..+3` 的 cell 数。若某层所选 K 不同或最小候选无效，立即以 `STOP_REQUIRES_USER` 结束，不由执行者改人口、改候选或重选。
4. 只有以下条件全部满足，才可报告 `GO_REQUIRES_USER`：E/M/N 三层所选 K 完全一致；missing-ego-pose 固定报告为 0；不存在由诊断人口引入的新无效候选原因。`GO` 仍不冻结 K；`actual_K_frozen` 必须保持 false，须用户另作明确冻结决定。
5. 当前 A input-only 精确工程计数为 17,620，来自 read2 固定 `reason_counts.json`；先前约 17,501 是未复审规划脚本按已存分段边界作出的近似量，不是本次任一人口的权威计数。本检查从同一实际 A input stream 同时导出完整人口和 proxy 子集，以实际逐行判定为准；旧近似仅作历史披露，不参与 GO/STOP。
6. read2 的 28,209 条 reason-only 差异继续作为分类/报告局限披露，不因本检查而消失；本检查只回答注册 proxy 与完整 A input-only 上界是否改变 K 选择。
7. 本决定授权本地版本化实现、合成测试和复审准备；不自动授权连接服务器、读取真实数组、写 policy、上传、运行检查、冻结 K、启动 A4、GPU 或训练。任何真实 upload/read 仍须逐动作批准。

review216 原件为 `POST_20261105_READ2_MATERIALITY_REVIEW_V1/CALL1/REVIEW_RESPONSE.md`，SHA-256 `807c937b78db9d2817cffd6a485b170da94d928c31322aedc14174d2180ed345`。该咨询为 fresh single-turn、Claude Opus 5.5 / Anthropic / cross-family，结论 PASS、0 blocking，但只支持方法学建议，不构成 K 冻结或执行授权。

## V1 复审 BLOCK 后的证据补充

fresh native Codex `/root/k_bracket_sensitivity_review`（OpenAI GPT-6 家族；same-family provisional；实际 served model/effort无独立回执）对本地 V1 判 `BLOCK`、scope complete，提出两项 blocking：无效 D0 候选会使近阈值占用断言抛错；旧 17,501 的来源未固定。

本地修复不改变上述用户决定：无效候选的未拟合 cell 现在明确标为 unavailable，不伪造零占用；GO/STOP 均仍 `actual_K_frozen=false`。旧人口来源固定在 `A_POPULATION_COUNT_PROVENANCE_RECONCILIATION_V1.md`：旧脚本输出的 17,501 明确等于理想 5 秒网格和分段边界口径下的 17,245 future-complete 加 256 history-complete/future-incomplete；当前 17,620 来自 read2 已验收 A input-only records。两者差 119，但旧证据没有保存逐条候选 ID，故不能逐条重建或声称差异已解释。

该补充只记录实现与证据边界；未授权真实 upload/read、policy、K 冻结、A4、GPU 或训练。
