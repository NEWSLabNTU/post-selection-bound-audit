# 报告 CL966 第 1 步：只读查找 D2 输入，结论为停下（逐车日 θ 只能经真实标签表复算）

Tier 1 - 写错的代价是把关会话按错误的输入现状决定是否请负责人放行一次真值访问；恢复途径是按本报告所列的已存输出与代码行重核。本件不读真值、不请求任何运行，只报告第 1 步。
Action: none
写于 2026-12-05 15:45，执行会话「D2诊断」（Claude Code），交「留出线7b」把关。派发 `T5\cl966_heldout7b_d2_dev_dependence\DISPATCH_CL966_D2_DEV_DEPENDENCE.md`，本机实测摘要与收到的一致 [C01]。

## 结论

1. 派发要求的输入（开发集 40 个车日、每个系统的四维日级收益向量）在点名的两处都不存在，也不能由已存逐窗收益复算，因为逐窗收益本身就没有存 [C05][C06][C07][C08]。
2. CL231 的报告代码在内存里算过逐日序列（键名 `_days`），写 JSON 时由 `strip_private` 丢掉；`report_P7.json` 里只有 θ1–θ4 的汇总值与带 [C09][C10][C11]。
3. 由已存的动作文件复算逐窗分量要读标签数组 D 与 Gdel [C12][C13][C14]，它们在真实标签表 `/home/thsxw/cl131/cl183_seed1/table_real` 里 [C15][C16]，要经解锁文件打开 [C17]。这是一次真值访问。按派发第 1 步的停止条件，我停在这里，没有读 [C04]。
4. 没有进入第 2 步，没有写验收计划，没有算任何 SE、方差比或留一范围；开发集真值访问日志没有追加（理由见第 4 节第 3 条）。

## 1 缺的是哪一层、需要读哪张表

- 缺的层：每个系统（s20261006/7/8）在 40 个车日上的四条日级序列。按冻结代码的对应关系，θ1、θ2 取 P_del 的 `4_theta1`（即 U）与 `4_theta2`，θ3、θ4 取 G_direct 的 `4_F_excess` 与 `4_F` [C11]。每条日级序列由逐窗分量经 `agg3`（窗口先在 recording 内平均，再在车日内平均）得到 [C18][C19]。
- 逐窗分量由 `core.components` 从动作与标签数组算出：U 取 `lab['D']`（补入）或 `lab['Gdel']`（删除），F、F_excess、theta2 项另用 Gdel 的整行或 D 的行均值 [C12][C13][C14]。
- 已有的部分：动作文件在本机（`results/runs/own/actions/` 下 P_del 与 G_direct 各 3 个 CSV），列为 `window_id,fold,replaceable,act,o,i,score,tau,T,pred_mm`，没有收益列 [C06]。窗口到 recording、车日的映射在特征目录 `policy_pipeline_v1_0/features`（不是真值）。
- 要读的表：241 `/home/thsxw/cl131/cl183_seed1/table_real` 的 `D.npy` 与 `Gdel.npy`（CL231 记 D 120beefd…、Gdel a0503572…，表头 `HEADER.json` 851b774a…）[C15][C16]，经 `REAL_LABEL_UNLOCK_v1.json`（ca2992db…）打开 [C17]。派发访问块把 `table_real` 与 `policy_real_cl231/unlock` 列为 FORBID，我两处都没有进入 [C20]。
- 一个可行的走法，供把关时参考，不是我的决定：一个进程按 CL231 的同一动作文件与同一解锁文件打开标签表，只复算这四条逐窗分量并按 `agg3` 聚合，落盘 3 个系统 × 40 车日 × 4 列的日级表，同时复现 `report_P7.json` 的四个 θ 点值作第 2 节正对照。是否放行须负责人另行决定；放行后由把关会话另出派发。
- 范围之外未查：别的任务（例如做过标签复算的后续 CL）是否存过逐日 θ，不在本派发点名的范围内，我没有查，其中一些目录名带受保护词。

## 2 查找记录（查了哪些路径、找到什么）

| 位置 | 方式 | 找到 |
|---|---|---|
| 本机 `T5\cl231_policy_stage_real_run\results\`（全部 99 个文件） | `exec\step1_find_local.py`（5d344d62…，前后摘要不变）：列文件、大小、SHA；CSV 只读表头行；JSON 只列键名，不打印值；输出 `exec\records\step1_find_local.txt` | 逐日序列键只有两个诊断目录的 `3_paired_U_minus_G_direct/day_series`（V-add、V-loso 相对主 G_direct 的 U 配对差，不是 θ）；`report_P7.json` 没有 `_days` 键；CSV 没有收益列 [C05][C06][C07] |
| 241 `/home/thsxw/cl131/policy_real_cl231/runs` | `exec\remote\s01_find_241.sh`（f66ac79a…），ssh #5820，rc 0：列名字与大小 [C21] | 157 个文件；本机没有的 82 个是 `.npy` 打分数组（Esel、Eprox，模型分数）、`final/` 权重与标准化文件、变体主流程的 `report_P7/P8.json` 与 forced 动作；没有逐日或逐窗收益文件 [C08] |
| 241 `/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code` | 同一调用列名字；`exec\remote\s02_code_confirm_241.sh`（174528f8…），ssh #5821，rc 0：三份代码的 SHA 与 grep [C22] | 部署的 `report.py` 与本机 `cl162_policy_pipeline_code` 的副本逐字节相同；`core.py`、`run_pipeline.py` 的前缀与 CL231 报告第 0 节一致；报告经 `strip_private` 写出 [C09][C10][C23] |

汇总脚本 `exec\step1_summarize.py`（3cff18cd…，前后摘要不变）只读上面三份已存输出与本机 `report.py`，16 项检查逐项打印观察值与期望值，全部 OK，FAIL 为 0 [C24]。原始输出：`exec\records\step1_find_local.txt`、`s01_find_241.out`、`s02_code_confirm_241.out`、`step1_summary.txt`。

241 读数（15:40:14，#5820）：GPU0 已用 16466 MiB、GPU1 已用 20936 MiB，均有别的进程在用；内存 total 125 G、available 81 G。本任务没有在 241 写入，`/home/thsxw/cl131/cl966_d2` 不存在，也没有创建 [C25][C26]。

## 3 第 0 步

- CLAIMS 文件：`CLAIMS_DISPATCH_CL966_D2_DEV_DEPENDENCE_2.txt` 存在，末行 `RESULT: PASS`，记录的摘要等于收到的派发 [C02][C03]。同目录另有较早的 `CLAIMS_DISPATCH_CL966_D2_DEV_DEPENDENCE.txt`，它记的是另一摘要的稿子、结果为 REFUSE（C13 解析错误）；与收到的字节无关，不构成停下的理由。
- 对派发各条理由：没有找到与之矛盾的文件或状态。第 1 步写的“找到……就进入第 2 步”是条件句，本次条件不成立，按同段停止条件处理 [C04]。CL231 报告所记“241 只写这个目录”与我在 `runs` 下看到的结构一致。

## 4 工作记录与偏差

1. 用时：15:37 收到并核对派发，15:43 查找结论，之后写本报告；没有长时间运行。
2. SSH：只连 241，两次，都是只读，首条命令 `nvidia-smi`，另读 `free -g` [C21][C22]。没有 sudo、信号、写入。没有用 `ssh_log_cl447_s15.py`。
3. 开发集真值访问日志没有追加。理由：派发把追加与“读这类由开发集真值得出的已存结果”以进入第 2 步联在一起；本次只读了键名、CSV 表头与文件名，没有打印或使用任何收益值，也没有进入第 2 步。`report_P7.json` 曾被脚本整份解析以列键名，值没有输出。备选是为这次键名扫描也追加一条；是否需要，请把关会话裁定。日志文件我没有打开 [N01]。
4. 本机范围外的写入（我自己的偏差，单列）：15:40 我在一条内联命令里把两份文件名清单写进了 Git Bash 的 `/tmp`，即 `C:\Users\12254\AppData\Local\Temp\cl966_r.txt` 与 `cl966_l.txt`（只含文件名，没有数值）。这不在访问块的 WRITE 目标内。那次比较的结论已由脚本 `step1_summarize.py` 的 R1 节重做，报告用的是脚本输出。两个文件原样留着，没有删除，等把关会话决定 [N02]。
5. 内联检查（单列）：查找过程中我用 `head -1` 看过三份 CSV 的表头、用 `grep`/`comm` 看过已存输出；这些都是探查，写进报告的每一项都来自上面的脚本输出。另有一次误操作：用 `sed` 修改本报告草稿的那条命令开头带了一个空的 `python -` heredoc（内容为空，什么也没执行，没有产生文件），属于纪律禁止的内联 python，在此披露 [N02]。
6. 没有用子代理或工作流。受保护名字的文件或文件夹没有打开、列出或 grep；递归列名只在点名的 `results\` 与 241 两个 READ 目录内做，加了 timeout [N02]。

## 5 前提文件节

底单由共用扫描脚本 `T5\cl637_reviewer_tools_v4\scan_session.py`（9b46d340…）从本会话记录生成：`exec\records\scan_session_01.txt`，起点标记为派发文件名，43 次工具调用，子代理 0；脚本说明它不覆盖 ssh 包装器输出的行范围与 shell 展开的路径，下面手工补齐。

| 文件或命令 | 标记 | 支撑 |
|---|---|---|
| `DISPATCH_CL966_D2_DEV_DEPENDENCE.md` 与 CLAIMS_2 | 前提 | 第 3 节；若不同，结论 3 的停止依据不成立 |
| `cl231_policy_stage_real_run\results\`（99 个文件，经 `step1_find_local.py`） | 前提 | 结论 1、2；若其中有逐日 θ，结论 1 不成立 |
| `exec\records\s01_find_241.out`（#5820，`ssh_log\5820_10.4.42.241\stdout.txt`，全部内容） | 前提 | 结论 1 中 241 一半 [N03] |
| `exec\records\s02_code_confirm_241.out`（#5821，`ssh_log\5821_10.4.42.241\stdout.txt`，全部） | 前提 | 结论 2、3（部署代码与本机副本一致、写出时丢 `_days`） [N03] |
| `cl224_policy_label_variants\v1_2\code\cl162\core.py` | 前提 | 结论 3（components 读 D、Gdel） |
| `cl162_policy_pipeline_code\code\cl162\report.py` | 前提 | 结论 2（`strip_private`、`mean_q` 的 `_days`） |
| `REPORT_CL231.md` | 前提 | 第 1 节的表路径与摘要前缀 |
| `F1_SPEC_v1.md`、`RULINGS_2026-11-02_1440_D1_D2.md` | 背景 | 输入的定义；本次没有用到计算部分 [N03] |
| `DISPATCH_CHECK_DISCIPLINE_v4.md`、`ENVIRONMENT.md`、`HANDOFF_CL962…`、`OWNER_MESSAGE_2026-12-05_1517.txt` | 背景 | 工作规则、受保护名字 |
| `cl162_policy_pipeline_code\code\cl162\run_pipeline.py`（本机 v1.0 副本） | 背景 | 本机副本与部署版不同（bc484b34… 对 421fc9a4…）；θ 映射以 #5821 读到的部署版为准 |
| `ssh_log.py`、`step1_*.py`、`s0*_*.sh`、`scan_session.py`、提交检查工具与说明 | 工具 | — |
| 记忆文件（`cl231-policy-real-run-done.md` 等 12 份） | 背景 | 只作导引，结论不依赖它们 |

应有却不存在：241 上逐日或逐窗收益文件（`s01_find_241.out` 的 `runs` 列表，命令 `find /home/thsxw/cl131/policy_real_cl231/runs -maxdepth 6`）；`report_P7.json` 中的 `_days` 键（`step1_find_local.txt`）[C07][C08]。

## 6 破坏性命令扫描

原样见 `exec\records\scan_session_01.txt` 的 destructive-command 节。被标的调用都是写入或重定向到本任务 `exec\` 下的新文件、Edit 本会话未交付的草稿 `s01_find_241.sh`，以及第 4 节第 4 条的 `/tmp` 写入（#032）；#027 的标记来自 `sed` 表达式里的 `>#`，不是重定向。没有 rm、mv、kill 或覆盖已有文件 [N04]。

```claims
C01 | sha | T5\cl966_heldout7b_d2_dev_dependence\DISPATCH_CL966_D2_DEV_DEPENDENCE.md | 5058c8f3048dd75e3a2c8f106f54a37fa9109e9ca39bcb34181d4d8895451202
C02 | line | T5\cl966_heldout7b_d2_dev_dependence\CLAIMS_DISPATCH_CL966_D2_DEV_DEPENDENCE_2.txt | 32 | contains "RESULT: PASS"
C03 | line | T5\cl966_heldout7b_d2_dev_dependence\CLAIMS_DISPATCH_CL966_D2_DEV_DEPENDENCE_2.txt | 2 | contains "draft sha256 after fill: 5058c8f3"
C04 | line | T5\cl966_heldout7b_d2_dev_dependence\DISPATCH_CL966_D2_DEV_DEPENDENCE.md | 18 | contains "若只有读真实标签表（经解锁）才能得到它，停下报告"
C05 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\step1_summary.txt | regex ^OK   L3 per-day series keys belonging to theta1-4 | exactly 1
C06 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\step1_summary.txt | regex ^OK   L2 CSV headers with a theta / gain column | exactly 1
C07 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\step1_summary.txt | regex ^OK   L4 "_days" keys in own/report_P7.json | exactly 1
C08 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\step1_summary.txt | regex ^OK   R3 241 file names suggesting per-day | exactly 1
C09 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\s02_code_confirm_241.out | regex json\.dump\(RP\.strip_private\(obj\) | exactly 1
C10 | line | T5\cl162_policy_pipeline_code\code\cl162\report.py | 414 | contains "if not str(k).startswith('_')"
C11 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\s02_code_confirm_241.out | regex 'theta3': m_gd\.get\('4_F_excess'\), 'theta4': m_gd\.get\('4_F'\) | exactly 1
C12 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\core.py | 272 | contains "u[on] = lab['D'][s, mi, acts.row[on]]"
C13 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\core.py | 283 | contains "G = lab['Gdel'][s, 0]"
C14 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\core.py | 291 | contains "D = lab['D'][s, 0]"
C15 | line | T5\cl231_policy_stage_real_run\REPORT_CL231.md | 46 | contains "--labels /home/thsxw/cl131/cl183_seed1/table_real"
C16 | line | T5\cl231_policy_stage_real_run\REPORT_CL231.md | 25 | contains "120beefd… / a0503572…"
C17 | line | T5\cl231_policy_stage_real_run\REPORT_CL231.md | 23 | contains "ca2992db…9342"
C18 | line | T5\plan_2026-10-31_first_training\F1_SPEC_v1.md | 18 | contains "窗口差值先在 recording 内平均"
C19 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\core.py | 184 | contains "window -> recording -> vehicle-day"
C20 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\s01_find_241.out | regex policy_real_cl231/unlock\|cl183_seed1 | exactly 0
C21 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5820_10.4.42.241\meta.json | regex "rc": 0, | exactly 1
C22 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5821_10.4.42.241\meta.json | regex "rc": 0, | exactly 1
C23 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\step1_summary.txt | regex ^OK   K1 report\.py SHA 241 v1\.2 deployed == local | exactly 1
C24 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\step1_summary.txt | regex ^FAIL | exactly 0
C25 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\s01_find_241.out | regex cl966_d2 absent | exactly 1
C26 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\s01_find_241.out | regex ^Mem:\s+125\s | exactly 1
N01 | nocode | 执行方对自己读了什么及访问日志处置的陈述，不是对代码行为的断言
N02 | nocode | 执行方自己的偏差与操作披露，不是对代码行为的断言
N03 | nocode | 前提文件节的行分类，不是对代码行为的断言
N04 | nocode | 对扫描记录中被标调用的说明，原文见 scan_session_01.txt
```
