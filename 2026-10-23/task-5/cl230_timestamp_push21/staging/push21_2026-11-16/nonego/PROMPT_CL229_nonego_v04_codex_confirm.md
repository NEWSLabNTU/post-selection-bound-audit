# CL229：非自车登记草稿 v0.4 的跨家族确认（只读，本机）

执行方：**Codex**（新会话；不要使用做过 CL227 的会话，也不要由 Claude 会话代做——上一轮 CL228 由 Claude 会话完成，不算跨家族）。审查方派发，2026-11-16；用户同日 13:1x 要求冻结前再做一轮 Codex 确认。

`T5` = `D:\Codex\2026-10-23\task-5\`。只写 `T5\cl229_nonego_v04_codex_confirm\`。

## 输入（先逐个重算 SHA，不符就停）

| 文件 | SHA-256 |
|---|---|
| 待确认：`T5\cl225_nonego_feasibility\NONEGO_ORACLE_REGISTRATION_v0_4_DRAFT.md` | `8c32ba1e0ebaa18f092674dca001c3066aa24ca8c8a8f49f4a6e95ac4cc9c22b` |
| 上一版：`T5\cl225_nonego_feasibility\NONEGO_ORACLE_REGISTRATION_v0_3_DRAFT.md` | `a3e903d08ca13911cfcc2cff0fef42ee991b8662922913beda6495c6c752e5c1` |
| 跨家族复审：`T5\cl227_nonego_registration_cross_review\REVIEW_CL227.md` | `cbbc43acc32a609190fb272182a68140ee7fb1f9f372e8700bdcb8f261bbb8e7` |
| 确认复审（Claude 会话）：`T5\cl228_nonego_v03_confirm\REVIEW_CL228.md` | `1a80180746300943914b0064ef58fd538f521f0069b580d568f9ebdef8d2ecce` |

需要时可打开 v0.4 第 2 节列出的任何本机文件（重算 SHA），以及 `cl131` 工具包、`wrap_cl168.py`、`wrap_cl176.py`、`cl172_run.py`、写入器 `base_dataset_provenance_cl133.py` 的源码。

## 只回答这四个问题

1. **v0.3 → v0.4 的 8 处改动**：逐处核对是否准确落实了 REVIEW_CL228 的甲-A、甲-B 与四项乙，且与所引代码行为一致（`wrap_cl168.py` 的 `--m-mm`；`wrap_cl176.py` 对 B7 逐窗表的需求；`cl172_run.py` 与 `cl172_sampler.py`；写入器 `tracks_to_predict` 分支对键的处理；第 7A.4 / 7.5 条的分界；`SHA256SUMS_NONEGO_STAGE.txt` 与"恰好一次"；第 5.3 条的零扩展）。列出 v0.3 → v0.4 的全部改动行，确认没有别的改动。
2. **CL228 本身的结论**：CL228 判定 CL227 的 23 项"全部已落实"、第 2 节 36 个 SHA 全部一致。请独立抽查：至少逐项核对 CL227 的 6 项甲在 v0.4 中的落实，并重算第 2 节两张表中全部能在本机重算的 SHA。
3. **新矛盾**：v0.4 内部是否还有执行方需要自行选择、可事后挑选或无法计算之处（只看实施所需，不提新的分析或规则）。
4. **规则组合**：确认 R1、E-c、T-b、V-a、历史照收、阈值 2,400 与 v0.2 起所定一致。

## 分级、格式与约束

- 甲：会导致实施分歧、可事后挑选或无法计算；乙：文字不清但不改变结果；丙：无法确认。甲、乙附原文与替换文字。
- 只读本机文件；不联网，不连接服务器，不运行任何训练、前向、账本或评分代码；不读真值或真实标签；不修改任何已有文件。

## 回报

写 `T5\cl229_nonego_v04_codex_confirm\REVIEW_CL229.md`：一页结论（可冻结 / 改后可冻结）、四个问题的逐项结果、读过的文件及 SHA。回复里给出该文件的完整 SHA-256，并写明执行会话是 Codex。
