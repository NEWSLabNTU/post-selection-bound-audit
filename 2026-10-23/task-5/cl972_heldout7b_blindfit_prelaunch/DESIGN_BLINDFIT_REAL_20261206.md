# DESIGN_BLINDFIT_REAL_20261206：留出第二轮盲终拟合的真实运行（三个系统，各一次 dev 读取）

Tier 3 - 写错的代价是三次开发集读取里的某次白花，或封存了绑错系统、绑错标签的拟合物，7b 用它在留出集上套用后不可重做；恢复途径：REFUSED 不花读取，可修后重启；FAILED 按 11-21 00:49 裁定重启并在论文计数；封存后发现绑错只能记失败。
Action: none
写于 2026-12-06 01:01，会话「留出线7b」，依据负责人 00:42 的指示 [C01]。本件与同目录的 WALK、EVIDENCE、放行单是一套，都不放行运行；放行要等负责人签署放行单。[N01]

## 0 启动前提（不挡写文件，挡启动）

- P1：Wayformer 06 的登记打分关闭开发集访问日志之后才启动 [C02]。台账 23:xx 记 Wayformer 06 打分已发、尚无回执 [C03]，所以现在不满足。[N02]
- P2：套用入口用冻结拟合入口产出的替身交接物走通一遍（负责人 15:17 第 3 条把真实运行排在它之后 [C04]）。CL965 第一阶段已在替身交接物与开发集无标签输入上走通并经我把关接受 [C05]，此条已满足。[N02]
- P3：冻结记录列的前置 [C06]：与 CL286 排访问日志的先后由 P1 取代（CL286 已结项）；冻结记录随第 58 次推送取得时间戳 [C07][C08]；负责人放行即放行单签署。[N02]

## 1 论文句子

这次运行本身不出读数。它产出 N6、S、C-med、M1/M2 所需的冻结参数与 P_diff 网络，供 7b 之后在留出集上算主终点 N6 − C-med 与 S 相对 N6 的增量 [C09]。干净的结果支持的最强写法：留出集上用到的所有参数在任何留出数据读取之前由一次固定种子的拟合产出并封存，封存后未打开。[N01]

## 2 对手（会给出同样“三张 SUCCESS 回执”的错误）与拦住它的地方

| 错误 | 拦住它的代码或检查 |
|---|---|
| 系统与 checkpoint、账本或解锁对错 | 真实绑定逐项对 `realbind` 的每系统固定表，规范根按系统号 [C10][C11] |
| 用错 H5 | 入口在真值阶段核 H5 字节摘要，等于登记的 ab698b23… 才构造读取器 [C12][C13] |
| 替身标签进入真实运行 | 真实模式要求标签类别为 real 且无夹具 [C11]；真实模式先核放行文件再构造任何读取器 [C14] |
| 折、日、录制错位 | 绑定的折计数必须等于登记的五折计数 [C15] |
| P_diff 种子或步数不对 | 种子由 derived_seed(s,5,5) 得出，恰 3,000 次更新写在代码里 [C16][C17] |
| 封存后被打开 | 封存目录改为 000 权限 [C18]；摘要随外部时间戳推送，论文写“封存后未打开”（11-21 00:08 的 O2 裁定）[C19] |

## 3 对照

正对照：同一冻结代码、真实无标签输入、替身标签，三个系统各启动两次，交接物逐字节相同 [C20]；这也满足 00:49 裁定第 2 条的第五个条件（真实拟合前在替身上启动两次、摘要逐位相同）[C21]。负对照：REFUSED 支路没有构造任何真值读取器 [C22]。[N02]

## 4 分辨率

不适用：本运行是拟合，不做检验。每个系统一次读取，每次完整读取 2,915 个 dev 窗口 [C23]。[N01]

## 5 结果表（概率在运行前封于本件）

| 结果 | 论文可写 | 下一步 | 我的概率 |
|---|---|---|---|
| 三个系统首次启动即 SUCCESS，身份全部相等 | 每系统一次拟合，封存后未打开 | 推送三份封存摘要；第 3、4 项拟合部分齐 | 0.85 |
| 某系统 FAILED 或中断后按裁定重启，最终 SUCCESS | 00:49 裁定的披露句，写明重启次数 [C21] | 同上，加访问计数 | 0.08 |
| 某系统 REFUSED（绑定、环境或锁），未构造读取器 | 不花读取，论文不涉及 | 修环境；绑定字节若变，须重签该系统放行 | 0.07 |

三个区域对应的论文句子各不相同，不需要先请负责人裁。[N01]

## 6 最强构造

拟合入口 v5 是 CL449 经五轮复审后冻结的版本 [C06]，可观测性夹具 25/25 [C24]、单元测试 32/32 [C27]。我只加了一项：真实启动前用真实时刻参数（10,800 / 1,800 / 28,800 秒）跑一次替身，因为演练用的是 60 / 60 秒 [C20][C25]。[N02]

## 7 代价

GPU：每系统约 20–30 分钟（v4 演练 R1 用时 20.5 至 29.0 分钟 [C26][C28]）。墙钟：发布槽最早在启动后 3 小时，三个系统顺序跑约 10 小时，另加替身时刻演练约 3 小时（可在等 P1 时做）。真值：三次 dev 读取生命期。[N02]

```claims
C01 | sha | T5\cl972_heldout7b_blindfit_prelaunch\OWNER_INSTRUCTION_2026-12-06_0042_EXCERPT.txt | 66d2ce7efc2154912b12454856b8e9ba8d75b5bf305c898085f96b1870007685
C02 | line | T5\cl972_heldout7b_blindfit_prelaunch\OWNER_INSTRUCTION_2026-12-06_0042_EXCERPT.txt | 3 | contains "写明它要等 Wayformer 06 登记打分关闭开发集访问日志后才启动"
C03 | line | T5\cl972_heldout7b_blindfit_prelaunch\LEDGER_SNAPSHOT_20261206_0054.txt | 5485 | contains "Wayformer 06 登记打分已发"
C04 | ruling | T5\cl964_heldout7b_rulings_1517\OWNER_MESSAGE_2026-12-05_1517.txt | 5 | contains "盲终拟合真实运行排在"
C05 | line | T5\cl965_heldout7b_apply_entry\GATE_CL965_STAGE1_DELIVERY.md | 1 | contains "套用入口在替身交接物与开发集无标签输入上走通"
C06 | line | T5\cl468_cl449_v5_freeze\GATE_CL449_V5_CODE_FREEZE.md | 29 | contains "真实启动前仍需：与 CL286 排访问记录的先后"
C07 | line | T5\cl479_push58\staging\push58_2026-11-22\SHA256SUMS_push58.txt | 12 | contains "20e819ba2231c0f91def2ee2ccd5b46ba9d8bedad526afc7b39a52c4ec357ba6"
C08 | line | T5\cl479_push58\REPORT_CL479_PUSH58.md | 10 | contains "54160bbaa6a551a3cea50c8221f2235990d45854"
C09 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 72 | contains "主终点为 N6 − C-med"
C10 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\realbind.py | 7 | contains "CANONICAL_ROOT = '/home/thsxw/cl131/cl449_blindfit/real_fit/s%d'"
C11 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\realbind.py | 52 | contains "lab['kind'] == 'real' and lab['h5_sha256'] == H5_SHA256"
C12 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\worker.py | 258 | contains "CM.sha256_file(lab['h5_path']) != lab['h5_sha256']"
C13 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\realbind.py | 18 | contains "ab698b23ecddc4420488e6f5a345eb6dde27cabe2aa3814a0feb6765df0134fa"
C14 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\worker.py | 209 | contains "check_release(b, bsha, code_sha, system)"
C15 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\realbind.py | 53 | contains "b['expected_fold_counts'] == EXPECTED_FOLD_COUNTS"
C16 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 89 | contains "derived_seed(s,5,5)=100s+55"
C17 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\pdiff.py | 12 | contains "N_UPDATES = 3000"
C18 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\supervisor.py | 362 | contains "os.chmod(sealed, 0)"
C19 | line | T5\cl445_gate_spec_v0_2_survey_wayformer_plan\RULINGS_2026-11-21_0008_wayformer_womd_o2_o4.md | 13 | contains "封存后去掉读权限"
C20 | line | T5\cl449_heldout_blind_fit_entry\REPORT_CL449.md | 53 | contains "三个系统各两次，真实无标签输入 + 替身标签，时刻 60 s / 60 s"
C21 | line | T5\cl448_rulings_o4_reader_supplement_blind_fit\RULINGS_2026-11-21_0049_o4_and_womd_module.md | 23 | contains "真实拟合之前，先在替身标签上启动两次"
C22 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\supervisor.py | 22 | contains "REFUSED (no truth reader was"
C23 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 110 | contains "2,915 unique dev gets per successful full pass"
C24 | line | T5\cl449_heldout_blind_fit_entry\REPORT_CL449.md | 52 | contains "可观测性夹具 25/25 通过"
C25 | line | T5\cl449_heldout_blind_fit_entry\REPORT_CL449.md | 70 | contains "`publish_delay_s` 10,800"
C26 | line | T5\cl449_heldout_blind_fit_entry\REPORT_CL449.md | 135 | contains "20.5 / 1.8 min"
C27 | line | T5\cl449_heldout_blind_fit_entry\REPORT_CL449.md | 49 | contains "单元测试 32/32 通过"
C28 | line | T5\cl449_heldout_blind_fit_entry\REPORT_CL449.md | 133 | contains "29.0 / 25.5 min"
N01 | nocode | 本件的范围、论文句子与我的判断；不是对代码行为的断言
N02 | nocode | 前提、对照与代价的判断，依据在句中所绑原件；墙钟与概率是我的估计
```
