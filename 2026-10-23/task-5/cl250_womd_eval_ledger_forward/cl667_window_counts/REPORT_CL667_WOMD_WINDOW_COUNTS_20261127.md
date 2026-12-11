# CL667 报告：241 上 WOMD 评估窗口的逐窗对象数计数

派发 `cl667_cl665_revisions_and_two_dispatches\DISPATCH_CL667_241_WOMD_WINDOW_COUNTS_r2.md`（`deab664d881a07105535b35c8a81325f7a69aeb30b74e94a320711f332694ed7`）。执行于 2026-11-27 21:23–21:35（UTC+08:00）。

在 241 上只读了三个点名文件（SSH 记录 #116，21:30:33–21:30:37），计数在本机由存成文件的脚本完成。W1、W2、W3 全部通过，7 个验收用例全部按预期，另加的三条工具检查也通过。用户在对话中说"NO workflow or sub-agents"，本任务未用工作流或子代理（派发虽允许）。交付后停下。

## 主要结果（S1）

N 为窗口中前 21 帧至少一帧有效、去掉自车后的对象数（定义见第 2 节）。L_K = max(N − K, 0)。分位数只在 L_K > 0 的窗口上取，线性插值。

**保留的窗口（5,858 个，即三颗种子账本所用的窗口）**

| K | N > K 的窗口（占比） | N = K | N < K | ΣL_K | L_K 的 25 / 50 / 75 / 90 分位数 | L_K 最大值 |
|---:|---:|---:|---:|---:|---|---:|
| 14 | 4,972（84.88%） | 90 | 796 | 167,450 | 13 / 26 / 46 / 71 | 256 |
| 31 | 3,247（55.43%） | 82 | 2,529 | 96,660 | 9 / 21 / 40 / 69 | 239 |
| 63 | 1,084（18.50%） | 37 | 4,737 | 31,877 | 8 / 20 / 42.25 / 67.7 | 207 |

**全部窗口（5,867 个，含 9 个排除的窗口）**

| K | N > K 的窗口（占比） | N = K | N < K | ΣL_K | L_K 的 25 / 50 / 75 / 90 分位数 | L_K 最大值 |
|---:|---:|---:|---:|---:|---|---:|
| 14 | 4,979（84.86%） | 91 | 797 | 167,854 | 13 / 26 / 46 / 71 | 256 |
| 31 | 3,250（55.39%） | 82 | 2,535 | 96,994 | 9 / 21 / 40 / 69 | 239 |
| 63 | 1,086（18.51%） | 37 | 4,744 | 32,135 | 8 / 20 / 43 / 68 | 207 |

- 两组的 N 都在 1 到 270 之间。
- 9 个排除窗口中，N > 14 的 7 个，N > 31 的 3 个，N > 63 的 2 个（两组之差）。
- 占比为 N > K 的窗口数除以组内窗口数；表中百分数取两位小数，原值见 `records\case_real_real.txt`。

## 1 第 0 步（纪律 v4 C）

脚本 `s00_step0_claims.py`（`cc1a336a…c6f5`，运行前后不变），输出 `records\s00_step0_claims_run1.txt`。

- 派发文件实测 SHA-256 等于收到的 `deab664d…94ed7`。
- 旁边的 CLAIMS 文件存在，最后一行为 `RESULT: PASS`，所记的"draft sha256 after fill"等于同一摘要。
- 15 条断言由脚本从派发自身的 claims 段解析出对照值并逐条重核：C01–C06、C08–C15 全部吻合；C07 是服务器断言，由第 2 节核实。共 18 项比较，全部吻合。（S2）

**对审查方理由的核对：**

- 没有找到与之矛盾的文件或状态。
- N 的定义（C14、C15）与本机副本 `window_candidates_cl250.py` 第 82、93 行一致；同一脚本第 179–180 行写出 `context_occupancy=min(n,14)`、`L=max(n-14,0)`、`context=objects[:14]`、`outside=objects[14:]`，与第 3 节 W2 的式子一致。
- 第 3 节未作验收的那项比较，在代码层面已有答案：`prepare_inputs_cl250.py` 第 196 行对每个保留窗口写 `replacement=14*w['L']`，所以两数按代码必然相等。这是补充信息，不是矛盾；实测见第 4 节。

## 2 第 2 节的回报（服务器事实）

读取时刻取自服务器的打印，SSH 记录为 `phase_b\ssh_log\0116_10.4.42.241\`，本机副本 `records\s01_out_run1.txt`。与本机 11-17 至 11-20 的记录一致，没有不符项。（S3）

| 文件（根目录 `/mnt/evo/thsxw/womd_eval/formal_v1`） | 字节 | SHA-256 | 行数 | 修改时间 | 读取时刻 |
|---|---:|---|---:|---|---|
| `stage0/windows.jsonl` | 46,591,890 | `968ef87069c6d46ab80eb243a2455bc9d039feb2e36bc44fff555be407f15bac` | 5,867 | 2026-11-17 23:50:34 | 21:30:35.568–35.628 |
| `EXCLUDED_INPUT_WINDOWS.jsonl` | 3,084 | `ae4127bfed3b81f47ea854a3d04efeae5c83fdc7f4dcc147f2329000dd9b7d7d` | 9 | 2026-11-18 00:27:26 | 21:30:35.947–35.950 |
| `INPUT_SUMMARY.json` | 805 | `d8d296a4f9be277f2e770b1f6d69db1a2cf19258087444eb2a5cb78c9fc43471` | 30 | 2026-11-18 00:28:00 | 21:30:35.951 |

- **逐窗索引：** 5,867 行全部可解析，每行字段恰好是 `L`、`N`、`context`、`context_occupancy`、`outside`、`scenario_id`、`sdc_id`、`superset_index`，与 `REPORT_CL250.md` 第 45 行相同。
- **排除清单：** 9 行，字段为 `exception_type`、`file`、`function`、`line`、`message`、`scenario_id`、`superset_index`。9 行的取值相同：`IndexError`，`unitraj/datasets/common_utils.py` 第 197 行，`<listcomp>`，"index 0 is out of bounds for axis 0 with size 0"。
- **输入汇总：** 由脚本从输出读出 `windows_before` 5867、`windows_after` 5858、`actions.replacement` 2344300（另有 `native` 5858、`deletion` 77678、`order` 77678、`excluded_empty_masks` 9）。其 SHA-256 与本机副本及 `deploy_phase_b_s3_241.sh` 第 14 行绑定的值相同（U1）。
- **N 的定义：** 本任务没有、也不应从场景重算 N。W2 核实的是：索引里存的 L、`context_occupancy` 与两个列表的长度，都与同一行存的 N 一致。

## 3 W1–W3 的结果

检查脚本 `cl667_checks.py`（`393cb458…c4d5`），真实输出上的结果文件为 `records\case_real_real.txt`。

| # | 比较项（观察值 / 对照值） | 结果 |
|---|---|---|
| W1 | 索引行数 5,867 / `windows_before` 5,867；排除行数 9 / 两数之差 9；索引 − 排除 5,858 / `windows_after` 5,858；9 条排除按 (`superset_index`, `scenario_id` 的 SHA-256) 全部在索引中找到，键不重复 | 通过（S4） |
| W2 | 5,867 行 × 4 项（L、`context_occupancy`、`len(context)`、`len(outside)`）与按 N 算出的值不符的行：0 | 通过（S5） |
| W3 | 两组各 3 个 K：N>K、N=K、N<K 三数之和 = 组内窗口数（6 项）；自写线性插值与 numpy `method='linear'` 一致（6 项）；K=14 时 N>K = 存的 L>0 的行数：保留 4,972 / 4,972，全部 4,979 / 4,979 | 通过（S6） |

**未列的性质（另加）：**

| # | 比较项 | 结果 |
|---|---|---|
| U1 | 241 上 `INPUT_SUMMARY.json` 的 SHA-256 = `deploy_phase_b_s3_241.sh` 第 14 行绑定值 `d8d296a4…` | 通过 |
| U2 | 字段名全行一致（0 行不同）；`superset_index` = 行号（0 行不同）；5,867 个键各不相同；投影行数 = 换行数（两个文件）；无解析失败、无缺文件 | 通过 |
| U3 | 保留窗口 5,858 = `actions.native`；保留窗口 `context_occupancy` 之和 77,678 = `actions.deletion` = `actions.order` | 通过（S7） |

**核对范围：**

- 比较了 W1 5 项、W2 4 × 5,867 项、W3 14 项、U1 1 项、U2 6 项、U3 3 项。
- 没有比较的：
  - 对象清单的内容（只比了长度）；
  - 场景本身（不允许打开）；
  - `stage0/windows.jsonl` 与 stage A 时的 SHA 是否相同（本机记录里没有该文件的摘要，只能报出这次的观察值）。

## 4 比较（不作验收）

保留窗口上 14 × ΣL = 14 × 167,450 = 2,344,300；输入汇总的 `actions.replacement` = 2,344,300。两数相等。按代码也必然相等，见第 1 节。（S8）

## 5 验收计划与用例

- 计划 `PLAN_CL667_ACCEPTANCE.md`（SHA-256 `cd3440c7e89bd384edb25a08fa0d934b0b3a8b95368e45d3bb6861cf4b26641a`），在第一次真实运行前写定并记下摘要（`records\plan_and_script_shas_before_real_run.txt`，21:30:24）。计划随本交付一起回来。
- 用例由 `make_mutations.py`（`4b6bba90…eb4a3`）生成，由 `run_cases.py`（`eef8a76d…c452c`）运行与判定，结果在 `records\run_cases_real.txt`。7 项预期全部满足：

| 用例 | 只改的一处 | 预期 | 观察 |
|---|---|---|---|
| 真实输出 | — | W1、W2、W3、U1、U2、U3 全部通过 | 全部通过 |
| `m1_delete_row` | 删去第一个保留窗口（第 0 行）的投影行 | W1 失败 | W1 失败 |
| `m2_n_plus_1` | 第 0 行 N 60 → 61 | W2 失败，且恰好报第 0 行 | W2 失败，不符行 [0] |
| `m3_n_gt63_to_0` | 第 14 行（保留窗口，N = 82）N → 0 | W3 失败；两组 K=63 的 N>K 各少 1 | W3 失败；保留 1,083（原 1,084），全部 1,085（原 1,086） |

- 拷贝与改动都在本机 `drafts\real_mutations\` 中，241 上没有做任何改动。
- 工具演练：先在合成输出上（`make_standin.py`，`20a4db9a…452c`）跑通全部用例，7 项全满足（`records\run_cases_standin.txt`），然后才读 241。
- 计划与全部脚本在真实运行前后 SHA 不变，见第 6 节 r2 的 7 项。

## 6 自己工具的一次修正（纪律 E）

完整性记录脚本 `s90_final_integrity.py`（`9641db5a…01f6f`）第一次运行，14 项中 1 项不符：

- **首次输出：** `records\s90_final_integrity_run1.txt`。"#116 `request.txt` 与 s01 脚本逐字节相同"为 False，而同一记录里 `request_sha256` 与 s01 的摘要相同。
- **诊断（只打印原始值）：** `s91_diag_request_bytes.py`（`9a779cf1…ca84`），输出 `records\s91_diag_request_bytes_run1.txt`。
  - `request.txt` 2,758 字节，57 个 CRLF；s01 脚本 2,701 字节，57 个 LF。
  - 第 10 字节起不同；把 CRLF 换成 LF 后完全相同。
  - `ssh_log.py` 用 `write_text` 写这个文件。
- **原因：** 包装器在 Windows 上以文本方式写 `request.txt`，换行被改成 CRLF。实际发往服务器的字节及其摘要与 s01 相同。这一项只判断我自己的完整性记录工具，不判断交付物或远端状态。
- **修正：** 另存 `s90_final_integrity_r2.py`（`9b8bbd32…8bf`），文件开头写明原因。这一项改为比较换行规范化后的字节，其余 13 项不动，预期值不动，只重跑一次：`records\s90_final_integrity_r2_run1.txt`，14 项全部吻合（S9）。新旧脚本的 diff 在 `records\diff_s90_r1_to_r2.patch`（`e88f6690…7c97`）。

## 7 数据处理与约束

- **只读了三个文件：** 241 上只读了第 2 节点名的三个文件，各顺序读一遍。
  - 未列目录、未做 `du`、未搜索。
  - 未打开场景、缓存张量、账本、分数、标签或标注，未调用模型。
  - 未写文件，未向任何进程发信号，首条命令 `nvidia-smi`。（S10）
- **没有离开 241 的数据：** 逐窗的对象清单与原始场景编号没有离开 241。本机只有逐行投影：字段名、计数、列表长度、`scenario_id` 的 SHA-256；排除清单另有异常的类型、消息与代码位置。报告里只有汇总数。
- **访问日志：** 这次读取不属于访问日志 [C06] 所记的那一类，没有往访问日志里写。读了哪三个文件与读取时刻见第 2 节。
- **未改动的文件：** 本机没有删除、移动或覆盖任何已有文件；新建的文件都在 `cl667_window_counts\` 下。

## 8 前提文件节

底单来自 `records\scan_session_cl667_run1.txt`（共用扫描 `T5\cl637_reviewer_tools_v4\scan_session.py`，`9b46d340…ec03`；起点标记为本任务第一次工具调用的文字 "Verify dispatch SHA and read it"），补上扫描之后的调用。

**前提**

| 文件 / 读数 | 支撑 |
|---|---|
| 241 `stage0/windows.jsonl`、`EXCLUDED_INPUT_WINDOWS.jsonl`、`INPUT_SUMMARY.json`（#116，21:30:35 读取） | 它们不同，S1、S3–S8 都不成立 |
| `records\s01_out_run1.txt`（#116 输出副本） | 它与包装器记录不同，S1、S3–S8 不成立；一致性见 S9 |
| `cl667_window_counts\s01_read_three_files_241.sh` | 它读的若不是这三个文件，S3、S10 不成立 |
| `cl667_window_counts\cl667_checks.py`、`make_mutations.py`、`run_cases.py` | 它们算错，S1、S4–S8 不成立 |
| `T5\cl667_…\DISPATCH_CL667_241_WOMD_WINDOW_COUNTS_r2.md`、`CLAIMS_DISPATCH_CL667_241_WOMD_WINDOW_COUNTS_r2.txt` | 它们不同，S2 不成立 |
| `deploy_phase_b_s3_241.sh`（第 14 行） | 它不同，U1 不成立 |
| `REPORT_CL250.md`（第 45 行） | 它不同，U2 的字段名对照不成立 |

**背景**

| 文件 | 支撑 |
|---|---|
| `window_candidates_cl250.py`（第 22、82、93、179–180 行）、`prepare_inputs_cl250.py`（第 170–206 行）、`input_exclusion.py` | 第 1 节对定义与第 196 行的说明；它们不同，第 1、4 节的代码说明不成立，计数本身不受影响 |
| `INPUT_SUMMARY.json`（本机副本） | C11–C13；与 241 上的同一 SHA |
| `T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md` | 本任务遵循的纪律 |
| `GATE_CL665_DELIVERY_r2.md`、`GATE_CL649_REPORT_r2.md`、`HANDOFF_THIRD_MODEL_LINE_20261127.md`、`collect_stage_a_241.sh`、`REPORT_CL250_SEED3.md` | 只经 s00 核对 C01–C10 |
| `SHA256SUMS_CL250.txt`、`RUNTIME_BINDINGS.json`、`FINAL_EVIDENCE_CL250.json`（本任务目录） | 查找索引文件的旧摘要，没有找到 |
| 本人的记忆文件（扫描第 005 行读 9 个规则文件；第 008 行读 1 个，并在记忆目录内按名搜 `scan_session`） | 记录的工作规则；共用扫描的位置 |

**工具**

`s00_step0_claims.py`、`make_standin.py`、`s90_final_integrity.py`、`s90_final_integrity_r2.py`、`s91_diag_request_bytes.py`、`T5\cl637_reviewer_tools_v4\scan_session.py`、`phase_b\ssh_log.py`（`56b7c1ee…222a`）。

**应有却不存在**

纪律 v4 C 节写的 `reviewer_tools\scan_session.py` 不存在，共用扫描实际在 `cl637_reviewer_tools_v4\`。列目录命令与输出见 `records\absent_reviewer_tools_path.txt`（21:33:49）。

**服务器读数**

只有 #116 一次（21:30:33–21:30:37）。扫描里另两条标为 ssh 的（第 005、015 行）只是命令文字中出现了 `ssh_log` 文件名，不是远端调用。

## 9 破坏性命令扫描

扫描输出原样在 `records\scan_session_cl667_run1.txt`。范围：本会话记录中自起点标记起的 32 次工具调用（至扫描本身），无子代理记录。标记了 13 次，逐个说明：

| 扫描序号 | 标记 | 实际内容 |
|---|---|---|
| 013、031 | `cmd:>/` | `2>/dev/null`，丢弃 grep / ls 的错误输出 |
| 017、019–023、026 | `write:` | 新建本任务脚本与计划（`s00`、`s01`、`cl667_checks`、`make_mutations`、`run_cases`、`make_standin`、`PLAN`） |
| 024 | `cmd:> /`、`cmd:> r` | 新建 `records\script_shas_before_standin.txt`；`> /dev/null` |
| 028 | `cmd:> c` | 新建 `records\s01_out_run1.txt` |
| 029 | `cmd:> r` | 新建 `records\make_mutations_real.txt` |
| 030 | `cmd:>K` | grep 模式里的文字 `N>K`，不是重定向 |

扫描之后的调用由手工补齐，同样没有删除、移动、覆盖或信号：

- 新建 `s90_final_integrity.py`、`s91_diag_request_bytes.py`、`s90_final_integrity_r2.py` 并各运行一次；
- 新建 `records\diff_s90_r1_to_r2.patch`、`records\absent_reviewer_tools_path.txt`；
- 写本报告与 `SHA256SUMS_CL667_20261127.txt`。

未覆盖的范围同扫描所述：其他会话、Codex，以及 SSH 包装器内的输出范围（#116 的全部输出即 `stdout.txt` 整个文件，见第 2 节）。

## 10 停在哪里

全部完成，交付后停下。没有遇到停下的类别。只有第 6 节那一项属于纪律 E 允许自行处理的工具问题，已单列。

## 11 文件

均在 `T5\cl250_womd_eval_ledger_forward\cl667_window_counts\` 下：

- 脚本：`s00`、`s01`、`cl667_checks.py`、`make_mutations.py`、`run_cases.py`、`make_standin.py`、`s90`（r1、r2）、`s91`。
- 计划：`PLAN_CL667_ACCEPTANCE.md`。
- 记录：`records\`。
- 草稿：`drafts\`（合成输出与变异拷贝）。

全部 SHA 见 `SHA256SUMS_CL667_20261127.txt`。
