# 稳定化方案 · 预注册写入包 V1（实现者：Claude Opus 5.5）

状态：**草案，需先经跨家族复审，再由用户另行批准写入**。真实预注册目前仍为 `b321a1e4…`。

## 内容

| 文件 | SHA-256 |
|---|---|
| `prereg_stabilization_write_v2.py` | `64099bb6…` |
| `test_prereg_stabilization_write_v2.py` | `f28ab925…` |
| `verdict_cases_v1.py`（35 个对抗用例） | `f9b72996…` |
| 副本测试结果 `test-evidence/T20261107T134121308974Z/CLI_RESULTS.json` | `b137fa47…`，PASS（18 项检查） |
| 字节源：候选预注册 `../PREREGISTRATION_CANDIDATE_V1.json` | `0fa06289…` |
| 依据记录 `../REVIEW2_FIXES_V1.md` | `4d44166d…` |

## 工具说明

工具由已复审、并已真实执行过的 `prereg_nonfinite_write_v1.py` 派生，以下机制原样沿用：

- 独占锁；
- 带时间戳的原始快照；
- 字段核验文件；
- 准备审计与提交审计；
- 原子替换前再次核对原件；
- 写后复验；
- 批准原文逐字比对。
- 复审结论门禁收紧（依据写入包复审 `API_WRITE_REVIEW_ATTEMPT1`）：复审文件中必须**恰好有一行**判定行，且整行就是 `VERDICT: PASS`。带条件的 PASS、跨行写的 PASS、BLOCK、出现多个判定行，一律拒绝。原工具 v1 的正则过宽，会把这些情况误判为通过，这个问题是从 v1 继承来的。

只有渲染方式改了：不再插入一段新文本，而是直接取用固定 SHA 的候选文件作为写入字节。核验时要求同时满足：

- 只有 `decision` 中的 4 个键发生变化（`initialization`、`nonfinite_step_handling`、`updates_U`、`validation`），其中 `initialization` 原先不存在；
- `decision` 之外的 JSON 完全相同；
- 字节差异只落在 `nonfinite_step_handling` 到 `seed_and_selection_controls` 之间；
- 全文只使用 CRLF 行尾。

## 写入后报错的处理

如果在原子替换**之后**报 REFUSED（发生在写后复验，或写 `AUDIT_COMMITTED.json` 的时候），目标文件可能已经是候选内容。这时不能假定没有写入，应当：

1. 把目标文件的 SHA 与 BEFORE（`b321a1e4…`）、AFTER（`0fa06289…`）分别比对；
2. 检查 `AUDIT_PREPARED.json` 和快照；
3. 把结果交给用户决定。

## 副本测试（Windows Python 3.9，`-I -B`）

- 通过的检查：prepare、verify candidate、副本写入、写后复验。写入后副本的 SHA 为 `0fa06289…`。
- 均被拒绝的情况（每一项都核对了 stderr 中的拒绝原因）：批准原文被改动；复审结论为带条件的 PASS；在测试模式下指向真实文件；基线不符；对同一副本重复写入。
- 判定行门禁采用通用规则，见 `WRITE_REVIEW3_FIXES_V1.md`，并用 35 个对抗用例验证（应判为通过 9 例、应判为不通过 26 例），结果全部符合预期。另有 2 例 CLI 端到端测试：PASS 加上加粗 BLOCK、PASS 加上列表加粗 BLOCK，都被拒绝，且副本不变。还检查了审计文件内容，确认写入后不残留临时文件，并验证 `os.replace` 失败时会自动清理。
- 测试中途出错时，也会写出 CLI_RESULTS.json。
- 真实预注册在测试前后保持不变。

## 批准文本草案（复审通过后由用户发出，`<REVIEW_SHA>` 填入写入包复审文件的 SHA）

```text
I authorize one local write to aris-handoff/config/preregistration.json within SF-OBS-BOUNDARY-20261026-v1, from SHA-256 b321a1e4452d4c37160fe56ab17607cc62368e0ab1a423e277081961bf1171b6 to 0fa062897fdfd933505f752da2fa477f4b3a55de3ed55aba5c1ad6bb6ae71524, using the reviewed candidate and write-package review SHA-256 <REVIEW_SHA>. Change only initialization, nonfinite_step_handling, updates_U and validation under /unresolved/training_updates_optimizer_scheduler_precision/decision, and preserve CRLF. I confirm no other preregistration writer will run during this edit.
```

复审文件应命名为 `WRITE_PACKAGE_REVIEW_V1.md`，放在本目录下。全文只允许出现一行判定，且这一行就是 `VERDICT: PASS`。判定行的识别规则：先去掉行首所有非文字字符，之后以 VERDICT 或"结论"开头的行算判定行；行内出现 "verdict:" 或"结论："的行也算判定行。
