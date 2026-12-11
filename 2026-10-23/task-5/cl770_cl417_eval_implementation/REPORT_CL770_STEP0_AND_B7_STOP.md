# CL770 第 0 步与 B7 停点

Tier 1
Action: read-only
Written 2026-11-29 10:27 UTC+08

1. 现行派发 SHA 与相邻 `_2` 回执一一对应，末行为 PASS。无后缀回执绑定旧稿并拒收。用本机原件重核 38 条派发 claims、CL131 包聚合摘要、CL237 本机 staging 七件的 SHA、CL135 缓存和台账头，均匹配。首次本地核对在打印 C36 的 Unicode 减号时遇到 GBK 编码错误。保留首次输出，仅以 Python `-X utf8` 执行同字节脚本，完成检查 [C01][C02][C03][C04][C05][C06][C18][C19][C24][C25]。
2. **B7 现行接法在正式台账上不可运行。** 台账头从真实 cache 继承 `split=dev`，`DictTruth("synthetic", …)` 的 gate 为 `synthetic`。评分函数先比较 split，再检查 dev unlock。用已登记的正式种子台账头、空合成表和不存在的输入路径调用原函数，原样返回 `ledger split dev != truth gate split synthetic`。F3 和全量打分的现有命令行入口均构造 `H5Truth`，无真实解锁的构造器反例也按设计拒绝。试验未打开 H5。未改台账头、工具和守卫 [C07][C08][C09][C10][C11][C12][C25]。
3. 需要审查方裁定 B7 接口：是否允许在独立演练根用真实台账的已核预测分片建立带血缘的 **synthetic 台账副本**，用外部子进程接合成输入，并分别保留原 CLI 的拒绝证据和内部评分函数演练证据。这个方案验证后续流程，不构成对真实 dev CLI 解锁路径的成功演练。等裁定前按派发停止条款保留现场。尚未发送 SSH、建台账或运行 241 自检 [C01][C08][C09][C10][C11][C12][C29]。

## 历史调用表（A1 本机依据）

下表用 CL135 的 `C=/home/thsxw/cl131/formal_s20261007`。这是历史调用核对，当前 241 条件尚待实测 [C13][C14][C15][C17]。

| 项目 | 实际历史调用或绑定 | 出处 |
|---|---|---|
| 全量台账 | `python -B -m cl131.ledger --cache $C/cache_v2 --out $C/ledger --unitraj-root $UR --bound-json bound_seed2.json --checkpoint $CK --checkpoint-sha256 $CS --device cuda:0 --matmul-precision highest --batch-size 128 --store full`。首次建 2,915 窗、1,688,922 动作，第二次同参核验后跳过既有分片 | `s7_launch.sh` 第 10–26 行、CL135 报告 §7 [C13][C14] |
| 主机和环境 | GPU1 BDF `00000000:04:00.0`、`CUDA_VISIBLE_DEVICES=1`、`CUBLAS_WORKSPACE_CONFIG=:4096:8`、`PYTHONPATH=$C/code`、`MPLCONFIGDIR=$C/work/mpl`，确定性开启，Python 为 `/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python` | `s7_launch.sh` 第 3–20 行、CL135 报告 §7 [C13][C14] |
| UniTraj 原件 | `UR=/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch`，现用指令从 `$C/code/bound_seed2.json` 读取绑定 | `s7_launch.sh` 第 11–16 行 [C14] |
| T1/T2/T4 与模型自检 | `cl135_steps.py check --cache $C/cache_v2 --windows THROUGHPUT_7bT_WINDOWS.txt` 核 100 窗的全部动作。原入口 `-m cl131.invariants` 在同 100 窗核 T3/T5、置换及翻转，带相同模型参数和 `highest`。容差沿设计 P4 读值 | `s4.sh` 第 10–20 行、CL135 报告 §4 [C13][C15][C20] |
| T3 补充 | `cl143_t3.py --cache $C/cache_v2 --list-csv $C/inplace_equiv/THROUGHPUT_7bT_WINDOWS.csv` 加相同模型绑定及 `--device cuda:0`，核原 423 个窗口及 1,400 个删除状态和重复对照 | CL143 报告 §2，`s_run.sh` 第 10–22 行 [C16][C17] |
| 输入出处 | CL135 的 `s3_launch_v2.sh` 提供 A3 dev H5、full 窗口表和 CL133 原生写入器的绑定。场景清单全长 SHA 见 `s2_sevena.sh`。matched 名单及 cache 头全长 SHA 见 CL149 `s_a1.sh`。本机 cache 头已逐字节核验 | [C06][C21][C22][C23][C24] |

按历史正式种子一次 ledger 35:47、整组不变量运行窗口 38 秒、T3 补充 48.5 秒，估算两臂合计约 **75 分钟 GPU 时段**，不含排队和其它核对。每臂 ledger 历史大小 12,452,154,388 B，两臂约 **24.9 GB**。这些是同规模历史估算。双臂未来启动的科学参数沿冻结设计，另改模型身份与各自写入根。241 上的 P4 文件、部署工具包、GPU1 资源和 P6 实测尚未核 [C13][C14][C16][C18][C20]。

## 正对照可行性已核代码

原 cache 入口用 recording 与实际锚点时间匹配场景，从场景的 `sdc_id` 对照 H5 provenance 查唯一 ego 行，再用历史输入重建 S0。资格路径另需 51 帧有效性与时间戳，包含 21 历史帧及 30 评估帧。现有 P2 表的车日、录制和 H5 样本数没有给出按此口径且落在 X/Y 训练交叉对照中的 ego 窗数。当前无法据该表给出两块匹配车日或窗口数，需用有锚点、ego 身份和可验证输入口径的训练窗口索引先做覆盖核对；得到每窗动作量后才可按正式 ledger 的实测做卡时与盘量估算。此次未建训练 cache 或读取训练标签 [C12][C13][C20][C26][C27]。

## 前提和未核

- 前提。现行派发、绑定相合的回执和本地复核输出支撑第 1 条；旧回执作为背景 [C01][C02][C03][C04][C05][C06]。
- 前提。守卫反例脚本、首次输出及原 scorer/ledger/F3 入口支撑第 2、3 条。反例预期是拒绝，实际拒绝发生在分片、cache 或 H5 之前 [C07][C08][C09][C10][C11][C12]。
- 前提。CL135、CL143 登记历史及 CL237 本机原表用于 A1、历史估计及本机 P6 核对。243 与私库来自 CL237 历史凭证，本轮未重采 [C13][C14][C15][C16][C17][C18][C19]。
- 工具和范围。共享扫描底单由实际 Codex 工具项投影到扫描器接受的格式，另附 Codex 来源和覆盖说明。未触发网络、远端写入、训练控制或子代理。快照之后只生成审计与本地交付文件 [C28][C29][C30]。

A2–A4、B1–B7 全流程和三种正式种子 B3 对账尚未运行。第 4 节的整体验收计划尚未冻结。本轮没有读取保护标签、生成真实解锁或打开评估结果。

```claims
C01 | sha | cl770_cl417_eval_implementation/DISPATCH_CL770_CL417_EVAL_IMPLEMENTATION.md | e399490e1ffe884b16f50d84cb9357eb0cdd7f8105c796a8391d1665acc82427
C02 | sha | cl770_cl417_eval_implementation/CLAIMS_DISPATCH_CL770_CL417_EVAL_IMPLEMENTATION_2.txt | 123b1cb33fed1118b9deebfaeceb05f564084b88388c72135034c998ac2682d4
C03 | sha | cl770_cl417_eval_implementation/CLAIMS_DISPATCH_CL770_CL417_EVAL_IMPLEMENTATION.txt | b4d7817b578f253a2b2ca8263b71d0dd20d14a7afe5e1757c692840db377b369
C04 | exec | cl770_cl417_eval_implementation/check_cl770_step0_local.py | 51a878824de053b5209e969b482ae26714f995458a3f102ecbc249f1fbab869d
C05 | sha | cl770_cl417_eval_implementation/check_cl770_step0_local_first.txt | 93d62acea7f2efd31d21cbe25c7f5c17df98c1c31cb69063ba9fcb21222a5465
C06 | sha | cl770_cl417_eval_implementation/check_cl770_step0_local_utf8.txt | a8147c407fcfb2fbf9ec1d59b948bb26cb4c76bdaab1c627abc25a9d996ade47
C07 | exec | cl770_cl417_eval_implementation/check_cl770_b7_guard_contract.py | 1ce0afbdb82f1544ccd74b633e110fd44c51157ec2d141b40cc9380d37fdb1e1
C08 | sha | cl770_cl417_eval_implementation/check_cl770_b7_guard_contract_first.txt | 0a0e4bd5a594265dbb72b8b8b49dfc8e3f81dcee94646d3aaa36a2667d43d3fc
C09 | sha | cl131_post_seed2_tools/tools/cl131/ledger.py | 45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5
C10 | sha | cl131_post_seed2_tools/tools/cl131/scoring.py | 3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231
C11 | sha | cl131_post_seed2_tools/tools/cl131/common.py | 26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa
C12 | sha | cl149_seed2_usability_gate/cl149_gate.py | 3233149544f42ee7047c720ef71b353b2bee778d127dec928b7281f836de45f8
C13 | sha | cl135_seed2_formal_labelfree/REPORT_CL135.md | 0f5ac15aa2dfee736d65f3f20d948a76fdbc5445ab0cfb9ba13969dd08a5d974
C14 | sha | cl135_seed2_formal_labelfree/s7_launch.sh | 09ac2d64e1c359c4cf416605ccfc8e64fcd75315e1d3b3a0dfa6417f363810a7
C15 | sha | cl135_seed2_formal_labelfree/s4.sh | d5f0f820d1cfcfd8e6fec298f88f163ad0b6ae50f628d80d2720878552296e63
C16 | sha | cl143_t3_supplement/REPORT_CL143.md | 6a2ae48c39c67c12c285e8dd8f2cd1a412d4046e1d06d067614f0967207fecfe
C17 | sha | cl143_t3_supplement/s_run.sh | e56a4f2b7e7239517c99b8e367ac58437bbb51826e02fc162b9628121fbce105
C18 | sha | cl237_checkpoint_backup/REPORT_CL237.md | cbc98d511c543afb364e5802f98e953f4555a280f99d240eea415ef6488fdc44
C19 | sha | cl237_checkpoint_backup/staging/SHA256SUMS.txt | 9321b734a1670f9a879ae1ced8cd4cfaeefa8367e45d4b148f53a0b4050b886f
C20 | sha | cl410_rulings_1539_freeze_exposure/EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C21 | sha | cl135_seed2_formal_labelfree/s3_launch_v2.sh | fec89576ea4d7740c5aaec720a807d8d07e9f69a9d284279a59daa352b9840ab
C22 | sha | cl149_seed2_usability_gate/s_a1.sh | 5d711d65ec00a50edaedd5646b45b4c4f6fc40ecfe918775b38dadcd00cc64a0
C23 | sha | cl135_seed2_formal_labelfree/s2_sevena.sh | e3bb590d7f4430429a27002dd40d6663fbaddb6c1c7bf5268635718186ef1369
C24 | sha | cl135_seed2_formal_labelfree/results/s7/cache_v2/HEADER.json | b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002
C25 | sha | cl135_seed2_formal_labelfree/results/s7/ledger/HEADER.json | 26583fe3d872db747cfec75e6160f8425368aad8641c2e1b19f713a80b71192e
C26 | sha | cl131_post_seed2_tools/tools/cl131/cache_build.py | b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3
C27 | sha | cl417_exposure_retraining/lists/P1_P2_RESULT.json | 3012b9d0b12479edce7cc24c6979d44719cb14564dc1169c60038ee531fb467d
C28 | sha | cl770_cl417_eval_implementation/scope_codex_projected_CL770.jsonl | 542fa09ba977e7b747ec41ad086e5abdc00ae0c0ebf7aaa4115f008912d57510
C29 | sha | cl770_cl417_eval_implementation/scope_codex_CL770.txt | 65bc0b941c10efda46c39beb04874744127f7af150fa3b2b4f23afbcc7f8c9ab
C30 | sha | cl770_cl417_eval_implementation/scope_shared_CL770.txt | 6f1e3438aad463be0e660f9206c4c2c2fab1ab20d1415c23c7d12f649f1def6f
```
