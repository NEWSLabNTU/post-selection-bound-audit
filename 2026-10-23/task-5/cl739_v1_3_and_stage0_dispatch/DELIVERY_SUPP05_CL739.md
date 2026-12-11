# CL739 r2 补充 05 交付

- 补充 `PROMPT_CL739_r2_SUPPLEMENT_05.md`（2f1dfa29…）：回执以 `RESULT: PASS` 结尾、记的摘要等于收到的字节。第 0 步：C03 报告 5fd725ff…、C04 把关记录 2cb2388f…、C05 候选包 dcddc905…、C06 `planted.py:318`、C07 `core.py:767`、C08 可行性记录 5edaea1e…（其旁 CLAIMS 回执 PASS），全部相符。有据的矛盾：无。没有读任何收益；没有第二族运行。
- 已交付的 `v1_3/` 树、`V1_3_PACKAGE_CL739_candidate.tar` 与 `FREEZE_RECORD_v1_3_CANDIDATE.md` 都没改；改动在新树与新文件名里。

## 改动的文件

| 文件 | SHA-256 | 说明 |
|---|---|---|
| `v1_3_r2/code/cl162/run_planted.py` | 4284b00de341d3b4c036205d7d67557d815d1620f11391726d7c2d60ea4db4bb | 加 `grid_check`（第 128 行），`pre_checks` 第一句调用（第 162 行）；r1 为 eccbdbde… |
| `v1_3_r2/code/inputs/FEASIBILITY_RECORD_MACHINE.md` | 5edaea1e2f6d9986d04e4fdba5b53221ffa41a23168bcd09a9e5c38a577fb5c9 | 审查方文件的逐字节副本 |
| `v1_3_r2/code/tests/test_cl739_supp05.py` | 8717da3d05d703f494ac3149b25e1e576d2624ba347519d8c3af3efa8507167d | P18、P19 |
| `V1_3_PACKAGE_CL739_candidate_r2.tar` | 4b45573bd61a2d9a95ab36d1ca39ea082e1feca40e9c9f6830ab91ffc1a994dc | 41 个文件，v1.2 的打包方法 |
| `FREEZE_RECORD_v1_3_CANDIDATE_r2.md` | 见 `SHA256SUMS_CL739_SUPP05.txt` | 取代 r1 候选；加补充 05 一节（网格检查、可行性记录、P05.gate 已知缺陷）；仍不定稿 |
| `ACCEPTANCE_PLAN_CL739_SUPP03.md` | f733ce6d7a81ac3d4d827bc878c1cf89da1bc0907b7571c688af73e0d04474c7 | 验收计划补充（P18、P19、P03 照跑），运行前记摘要：`records/acceptance_plan_digest_r4.txt`（23:20:09） |
| `tools/grid_check_real.py` | cc8dff737b62c7c8306a4bfbbaee1cad93134a9bafb51ade92de3585ec629464 | 在真实特征表上跑一次 `grid_check`（无标签） |

## 测试输出

| 地点 | 命令 | 结果 | 原始输出 |
|---|---|---|---|
| 本机 | `python -B -m unittest -v tests.test_cl739_supp05 tests.test_cl739_r2.P03FamilyOne`（`v1_3_r2/code`） | 9 项全部通过，rc 0 | `records/local_tests_supp05_run1.out` |
| 241 #3119（新子目录 `planted_signal_cl739/code_r2`，tar SHA 核对相同） | 同上，CPU | 9 项全部通过，rc 0 | `records/supp05_tests_241.out`；241 `logs/tests_supp05.log`（41735e30…） |

- P18：夹具通过（99 个可替换窗口，组 rc 0）；一窗内交换 (o=1,i=0)/(o=2,i=0) → `Refused: grid check: window 1 (…): index_oi rows are not the o-major 14 x 3 grid`；删去一行 → `Refused: grid check: index_oi has shape (3485, 4), need (3486, >=3)`；两种情形 `--out` 都没有建。
- P19：解析 {G_direct: 不可行, P_del: 不可行}；两项策略的第二族组都 `Refused`；第一族零档 rc 0；某行重复或缺失都拒绝。
- P03：v1.2 与 v1.3 r2 的 `run_pipeline` 在 `own`、`additive`、`loso_mean` 下 202 个文件逐字节相同。
- 真实特征表：`grid_check` 通过 2,455 个窗口（#3119）。
- P05.gate：照审查方的决定，不改、不重跑，冻结记录候选 r2 写为已知缺陷。

停下（补充 07 的实现另有补充）。
