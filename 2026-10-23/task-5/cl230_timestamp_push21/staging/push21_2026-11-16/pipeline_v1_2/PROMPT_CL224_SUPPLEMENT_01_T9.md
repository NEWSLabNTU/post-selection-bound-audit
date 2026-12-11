# CL224 补充 01：加测试 T9（变体运行只跑 G_direct），更新冻结记录候选

审查方，2026-11-16。前提：REPORT_CL224.md（8a1e5e720ca88650f788855143ec7fe21d9ff020313bec038c749e664eb2e410）第 1.3 节第 1 条的问题，用户选择变体运行只跑 G_direct。

## 只做下面这些

1. **不改 v1.2 的流程代码**（`core.py`、`run_pipeline.py`、`label_variants.py` 及其余文件保持 CL224 交付的字节）。只在 `tests/test_cl224.py` 增加 T9；若发现必须改流程代码才能让 T9 通过，停下报告，不要改。
2. **T9（夹具，同 T1–T8 的 `make_fixture`）**：对 `additive`、`loso_mean` 各做一次：
   - (a) 完整模式：`--label-variant <v>`，不限策略（即 CL224 已测的方式）；
   - (b) 只跑 G_direct：`--label-variant <v> --policies G_direct`；
   - 断言：(b) 的 `--diag-out` 全部文件与 (a) 的 `--diag-out` 逐字节相同；(b) 的 `--out` 中主 G_direct 的 `actions/G_direct_s*.csv` 与 `selection/G_direct_s*.json`，与 (a) 及 `own` 完整运行中的对应文件逐字节相同；(b) 运行 rc = 0。
   - 列出 (b) 的 `--out` 中实际生成了哪些文件（只记录，不断言其余报告的内容）。
3. 在本机与 241 各跑一次 `tests/test_cl224.py` 全部测试（T1–T9），两边都通过。
4. 重新打部署 tar（只多了测试文件的改动），更新 `FREEZE_RECORD_v1_2_CANDIDATE.md`：
   - 新的 tar SHA、`test_cl224.py` SHA；流程代码文件 SHA 不变（逐一列出以证明）；
   - 写明真实运行的方式：主结果只取 `--label-variant own` 的完整运行；V-add、V-loso 各以 `--policies G_direct` 运行；每次变体运行后核对其 `--out` 中主 G_direct 的动作与选择文件与 own 运行逐字节相同，不同就停，不在几份结果之间选择。
5. 更新 `SHA256SUMS_CL224.txt`，在 `REPORT_CL224.md` 末尾追加"补充 01"一节（T9 做法与结果、新 SHA）。

## 约束

同 CL224：不读、不解锁真实标签，不签发解锁文件，不做本文以外的测试。

## 回报

回复里给出：T9 结果；更新后的 `REPORT_CL224.md`、`FREEZE_RECORD_v1_2_CANDIDATE.md`、部署 tar、`SHA256SUMS_CL224.txt` 的完整 SHA-256。
