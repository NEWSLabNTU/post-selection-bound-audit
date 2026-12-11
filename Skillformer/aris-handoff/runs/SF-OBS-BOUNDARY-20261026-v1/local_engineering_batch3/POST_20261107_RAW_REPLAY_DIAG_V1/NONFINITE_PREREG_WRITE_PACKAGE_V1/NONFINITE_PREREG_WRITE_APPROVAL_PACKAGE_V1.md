# 非有限步方案 A · 预注册写入批准包

**待 Claude 复审和用户另行批准写入。** 用户已选择在 `SF-OBS-BOUNDARY-20261026-v1` 内采用已复审的规则文本。复审依据是 [方案 A 交付复审](../CLAUDE_NONFINITE_ALIGN_REVIEW_V1.md)，SHA-256 `892379917fe5c5aea96688a6a3e6b6726bbede71cbb6baf5faf88749bd7bdeb9`。该决定与实际写入授权分开。

| 字节绑定 | SHA-256 |
| --- | --- |
| 真实预注册基线 | `d9d617a75a55c6161451d46f799bd632b14bcb7080d90b3b821051d6fff99809` |
| [已复审的 diff](../NONFINITE_ALIGN_PREREG_DIFF_DRAFT_V1.patch) | `3714a3f82b02f5629ae1a628f785f5e1c6cd14148d2f9e8a72c9a0a00dbe9e0e` |
| [精确候选副本](test-evidence/t18e5b0b2f2638284/PREPARED_CANDIDATE/PREREGISTRATION_CANDIDATE.json) | `b321a1e4452d4c37160fe56ab17607cc62368e0ab1a423e277081961bf1171b6` |

## 字段核验与 N14

唯一变更是在 `/unresolved/training_updates_optimizer_scheduler_precision/decision/nonfinite_step_handling` 新增对象。七个叶字段此前均不存在。其值来自固定 SHA 的已复审 diff。

| 叶字段 | 新值 |
| --- | --- |
| `rule_id` | `LIGHTNING_TOTAL_NORM_OVERFLOW_V1` |
| `nonfinite_loss` | `FAIL_STOP` |
| `nonfinite_gradient_element` | `FAIL_STOP_BEFORE_CLIP` |
| `all_elements_finite` | `clip_grad_norm_(params, 5.0, error_if_nonfinite=False)` |
| `positive_infinite_total_norm` | `ZERO_GRADIENTS_AND_ADVANCE_OPTIMIZER_AND_SCHEDULER` |
| `zeroed_step_evidence` | `update, preclip total norm, top 10 preclip parameter L2 norms, final count` |
| `scope` | `all S6 grid arms and future registered norm-5 training, including A4 raw and output_only` |

工具以二进制读入原件，在 `gradient_clip` 后把 diff 的 9 条新增行接上 CRLF 插入。旧字节原样拼接，829 个 CRLF 增至 838 个，全文件无单独 LF 或 CR。工具从候选 JSON 删除唯一新增对象后与原 JSON 全量比对，并逐字节比对插入前缀和后缀。包括 K、U、学习率、裁剪阈值、精度、batch、checkpoint 选择和现有条目状态在内的其余字段均通过核验。详见 [字段和字节证明](test-evidence/t18e5b0b2f2638284/RECORD/FIELD_CHECK.json)。GNU `patch` 会改变候选字节，执行链使用本包的二进制插入。

## 用户写入批准文本草案

请将本批准包独立复审回复存为同目录的 `CLAUDE_NONFINITE_PREREG_WRITE_PACKAGE_REVIEW_V1.md`，以独立行 `Verdict: PASS` 或 `结论：PASS` 记录结论，并记录审查者身份、模型家族及是否 fresh。用回复的实际 SHA 替换下面的占位。只有收到用户对这项本地写入的明确批准后，才把 [审批 JSON 草案](USER_NONFINITE_PREREG_WRITE_APPROVAL_V1_DRAFT.json) 另存为 `USER_NONFINITE_PREREG_WRITE_APPROVAL_V1.json`，记录原文、批准的 UTC 时间和回复路径/SHA，将 `decision` 设为 `AUTHORIZED`。候选字节由 diff 决定，批准原文保存在审批和审计中。

> I authorize one local write to aris-handoff/config/preregistration.json within SF-OBS-BOUNDARY-20261026-v1, from SHA-256 d9d617a75a55c6161451d46f799bd632b14bcb7080d90b3b821051d6fff99809 to b321a1e4452d4c37160fe56ab17607cc62368e0ab1a423e277081961bf1171b6, using patch SHA-256 3714a3f82b02f5629ae1a628f785f5e1c6cd14148d2f9e8a72c9a0a00dbe9e0e and write-package review SHA-256 <CLAUDE_WRITE_PACKAGE_REVIEW_SHA256>. Insert only /unresolved/training_updates_optimizer_scheduler_precision/decision/nonfinite_step_handling and preserve CRLF. I confirm no other preregistration writer will run during this edit.

## 获批后的写入与审计

参照 K 写入先例。先核审批 SHA 和真实预注册基线 SHA，确保其它 writer 停止。工具取独占锁并以独占方式创建 `WRITE_RECORD_V1`。它保存 UTC 时间戳原始快照、字段证明和准备审计，核对同目录 pending 候选，在原子替换前复查真实原件，再用快照复验写回字节。最后以独占方式保存提交审计。旧 writer 无此锁，执行时仍须按批准原文和其它 writer 错开。准备审计存在而提交审计缺失时，应核对真实文件 SHA 和已有证据，再由用户决定。

```powershell
python.exe -I -B <包目录>/prereg_nonfinite_write_v1.py apply --target D:/Codex/Skillformer/aris-handoff/config/preregistration.json --record <包目录>/WRITE_RECORD_V1 --approval <包目录>/USER_NONFINITE_PREREG_WRITE_APPROVAL_V1.json --approval-sha256 <批准记录SHA>
python.exe -I -B <包目录>/prereg_nonfinite_write_v1.py verify --baseline <独占原始快照> --actual D:/Codex/Skillformer/aris-handoff/config/preregistration.json
```

验证通过后登记 tracker 和 AMENDMENT，记录快照、两份审计、真实写回 SHA 与 verify 退出码。此批准范围限预注册插入，hold 继续有效。

## 本地副本证据

- Windows Python 3.9.13 `-I -B` 通过 12 次 CLI 检查。包括 `prepare`、候选 `verify`、原子替换副本、对写回副本重新 `verify`，以及拒绝混用 LF、其它字段变化、错误基线、未批准草案、BLOCK、改写批准原文、真实路径和再次应用。[命令与结果](test-evidence/t18e5b0b2f2638284/CLI_RESULTS.json)
- [准备审计](test-evidence/t18e5b0b2f2638284/RECORD/AUDIT_PREPARED.json) 与 [提交审计](test-evidence/t18e5b0b2f2638284/RECORD/AUDIT_COMMITTED.json) 是副本测试的原件。审批为 `test_only=true`，正式审批尚未生成。Windows 下为测试快照选用了短目录名，正式固定快照路径为 235 字符。
- 请重点复核固定字节插入、CRLF、前后 SHA、字段核验，以及独立批准门禁。交付文件 SHA 见 `NONFINITE_PREREG_WRITE_MANIFEST_V1.json`。
