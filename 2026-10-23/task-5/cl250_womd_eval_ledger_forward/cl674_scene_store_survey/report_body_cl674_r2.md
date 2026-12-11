# CL674 报告：WOMD 转换场景库现状的只读摸查

派发 `cl674_survey_ruling_design_r4_womd_survey\DISPATCH_CL674_WOMD_SCENE_STORE_SURVEY.md`（`45a49ff75b45943023dec071c6c54e0f45478c62f971a20209f972db576c4a1d`）。执行于 2026-11-27 22:32–22:5x（UTC+08:00）。

241 上做了两次只读列名：SSH 记录 #117（22:43:28）与 #118（22:47:32），没有打开任何文件，没有写入。另做了本线记录的本机检索与原文核对。用户在对话中说"NO workflow or sub-agents"，本任务未用工作流或子代理（派发虽允许）。范围上有两次用户裁定，见第 2 节。交付后停下。

## 结论一览

1. **训练一侧（V1）：** 现存的转换场景在 `/mnt/evo/thsxw/womd_train/converted_v2/`，共 100 个分片目录，名字就是分片号（00008、00020……）。
   - 这 100 个分片与 CL211 的逐分片表、正式训练（CL213 运行配置的 100 个根）一一对应。
   - `converted_v1` 已不在，CL211 记它已删。
   - 分片 00008 目录下直接是 472 个场景 `.pkl` 加 summary、mapping、身份与统计文件。
   - **发现：** 训练配置里写的 `train_data_path`（`converted_v2/training-XXXXX/cache_v2`）在盘上不存在：`converted_v2` 下没有 `training-*` 这一层，00008 下也没有 `cache_v2`。所以第一次按配置路径定的期望名 100 行全部不符（第 3 节）。是不是曾经改过名，看不出来。
2. **评估一侧（V2）：** `/mnt/evo/thsxw/womd_eval/formal_v1/converted` 在，有 20 个分片目录，名字与登记的 20 个分片号一致。只列了目录名，没有打开其中任何文件。
3. **转换器（V3）：**
   - 评估转换（CL250 A2）与 CL208 的训练门测试都记为 `env_stage0_py39_plan2`、Python 3.9.23；该环境里 ScenarioNet 0.0.1 的提交、MetaDrive、TensorFlow 的版本见 CL196。
   - 正式训练数据的转换（CL211）在 CL211 报告里**没写**环境名与包版本。所以训练与评估两侧是否同一转换器版本，凭本线记录（含 CL211、CL196 报告）不能确认。
   - 已记录的一处写盘差别：CL211 在转换写盘前删去 `metadata.tracks_to_predict`；CL250 的评估转换写明保留全部源字段。
4. **构建耗时与体积（V4）：** 均抄自记录，不是新测量。
   - CL211 只给出门分片 00008 的单分片实测：转换 23.84 s、28.30 s；写出 172.77 s；缓存 3.23 GB；转换目录 0.33 GB。
   - 全量合计：控制器活动 9,440 s，最初最多 8 个分片并行；`cache_v2` 333.08 GB；`converted_v2` 33.92 GB。
   - 其余 99 个分片的逐分片用时，CL211 报告写明在 `final_aggregate.json`，本任务未获准打开，所以记为"报告未写"。
5. **磁盘（V5）：** `/mnt/evo` 在 22:43:28 时可用 50,157,445,120 B，已用 98%。

## 1 第 0 步（纪律 v4 C）

脚本 `s00_step0_claims.py`（`267c9c86…8176`，运行前后不变），输出 `records\s00_step0_claims_run1.txt`。

- 派发实测 SHA-256 等于收到的 `45a49ff7…a1d`。
- CLAIMS 文件存在，最后一行为 `RESULT: PASS`，所记摘要与之相同。
- C01–C04、C06–C08 由脚本从派发自身的 claims 段解析出对照值并重核，全部吻合；C05 是服务器断言，由第 3–7 节核实。共 11 项比较，全部吻合。

**对审查方理由的核对：** 下面两条与现状不符，均有文件或读数为据。按纪律 C 第 0 步，它们属"能给出具体文件的矛盾"。由于它们只影响去哪里列名，处理方式是提问而不是停下。用户的裁定见第 2 节。

- 第 2 节写训练根目录下有 `cache_v1`、`converted_v1`（C06 引 CL208 第 186 行）。本线记录 `REPORT_CL211.md` 第 65、73 行记二者已在 CL211 中删除，正式训练用的是 `cache_v2`、`converted_v2`（CL213 派发第 8 行，运行配置 `train_roots`）。#117 读到 `converted_v1` 不存在。
- 第 1 节第 3 条点名的转换目录是 `converted_v1` 或 `converted`，不含正式训练实际使用的 `converted_v2`。

## 2 范围与两次用户裁定

- **登录：** SSH 包装器与主机照本线记录：CL250 主派发第 34 行写明"SSH 经 `phase_b/ssh_log.py`"，即 `T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log.py`（`56b7c1ee…222a`），主机 10.4.42.241，用户 thsxw，`BatchMode=yes`。本任务的调用为 #117、#118。
- **第一次裁定**（`RULING_2026-11-27_cl674_scope.md`）：
  - 准许把 `converted_v2` 也列一层。
  - 准许读 CL211 报告：用一次不递归的 `T5\cl211_*` 通配找目录，只打开 SHA 为 `61e3335c…` 的那一个文件。
  - 准许读 CL196 最终报告：先核 SHA `ac6088c9…`。
  - 两份报告的 SHA 都已核对一致。通配只得到 `cl211_womd_train_repilot` 一个名字；那个目录里没有列名，只按名打开了 `REPORT_CL211.md`。
- **第二次裁定**（`RULING_2026-11-27_cl674_v1_rerun.md`）：
  - 第一次 V1 的不符保留为发现，r2 作为另加的一项比较并列报出，对照值来源注明是看过结果之后换的。
  - r2 只在已存输出上跑一次，不再向 241 发送。
  - 另准许对 `converted_v2/00008` 列一层，用来分清是嵌套还是改过名。
- **时刻更正：** 两份裁定记录文件里写的"约 22:40""约 22:50"不准。按会话记录，两份记录分别写于 22:37:16 与 22:47:13（扫描第 019、046 条），都在相应的读取之前（#117 于 22:43:22 开始，#118 于 22:47:31 开始）。记录文件的摘要已经记下，所以不改文件，在此更正。

## 3 V1：训练一侧的转换场景

**241 读数（#117，22:43:28）：**

- `/mnt/evo/thsxw/womd_train` 这一层有 7 项：`cache_v2`（符号链接；没有读它指向哪里，不在点名范围内）、`cl208_logs`、`cl211_logs`、`cl268_trbias`、`converted_v2`、`raw`、`repilot_a`。
- `converted_v1`：不存在（U1，与 CL211 记录一致）。
- `converted_v2`：100 项，全为目录，名字为分片号。

**第一次比较（冻结的对照值，按计划）：失败。**

- 期望名取自 CL213 运行配置 `restart_v2/config_actual_20261006.json`（`9dd4e6ea…`）各根 `train_data_path` 中 `converted_v2/` 后的一段，即 `training-XXXXX`。
- 结果：100 行中 0 行在盘上找到，盘上 100 个名字都不在期望表内（`records\case_v_real_real.txt`）。
- 诊断（只打印原始值，`diag_v1_names.py`，`626c6ff2…f3f7`，`records\diag_v1_names_run1.txt`）：盘上 100 个名字与 CL211 逐分片表的 100 个分片号作为集合、作为排序列表都相同；盘上没有以 `training-` 开头的项。
- **这是一条发现：训练配置里的路径名与盘上一层目录名不符。不是工具故障。**

**分片 00008 一层（#118，22:47:32）：**

- 477 项全为文件，没有子目录，没有符号链接；`training-00008` 不存在，`cache_v2` 不存在。
- 文件按扩展名分：`.pkl` 474、`.jsonl` 2、`.json` 1。按名列出的 5 个是 `conversion_failures.jsonl`、`conversion_stats.json`、`dataset_mapping.pkl`、`dataset_summary.pkl`、`raw_identity.jsonl`。其余 472 个只计数、不列名，因为这些名字含场景标识，CL211 也未把场景标识清单导出到本机。472 与 CL211 表中 00008 的场景数 472 相同。
- **据此可以写明的关系：**
  - 配置的 `train_data_path`（`/mnt/evo/thsxw/womd_train/converted_v2/training-00008/cache_v2`）在盘上不存在，因为 `converted_v2` 下没有 `training-00008` 这一项。
  - 也不是嵌套：00008 下没有 `training-00008` 或 `cache_v2`。
  - 分片 00008 的转换场景直接放在 `converted_v2/00008/`。
  - 这个路径名是否曾经存在、后来改过名：**看不出来**。没有再往下列。

**r2 比较（另加；对照值来源是看过结果之后换的：CL211 逐分片表的分片号）：**

- 脚本 `build_expected_r2.py`（`c951a3f7…ccad`）只替换期望名，其余与第一次相同。
- 在同一份已存输出上跑一次：100 行全部找到，盘上没有多余的名字（`records\case_v_r2_real.txt`）。
- 这一项与第一次的不符并列，不替代它。

**正式训练用了哪些分片：**

- CL213 派发与报告写明 100 个根（q18–q21）。
- 运行配置 `train_roots` 恰有 100 项，与 CL211 表的 100 个分片号相同。
- 两边逐分片的 H5 SHA 与样本数相同（U2）。
- 20261007 的运行配置路径列表与 20261006 相同。

逐分片表（出处行号由 `build_expected.py` 从记录读出；241 名字来自 #117）：

__V1TABLE__

## 4 V2：评估一侧的转换场景

- **`formal_v1` 这一层（#117）：** 共 46 项。其中目录有 `cache`、`cl279_port`、`converted`、`mplconfig`、`phase_b_r2`、`phase_b_r3`、`phase_b_s3`、`stage0`、`tmp`、`xdg_cache`，其余为文件。
- **`converted` 这一层：** 20 项，全为目录：`00000`、`00003`、`00005`、`00016`、`00019`、`00026`、`00040`、`00049`、`00053`、`00057`、`00071`、`00074`、`00078`、`00081`、`00098`、`00124`、`00128`、`00133`、`00135`、`00143`。
- **对照：** 与 `convert_shards_cl250.py` 第 25 行的 20 个分片号按第 36 行 `'%05d'` 格式化后的名字逐个相同，没有多余项（`records\case_v_real_real.txt`、`records\case_v_r2_real.txt`）。
- 没有打开 `converted` 之下的任何文件或目录。

## 5 V3：两处转换各自是哪次转换产出的

原文见第 10 节，每条都由 `check_quotes.py` 与记录原行及本报告逐字比对。

| 场景库 | 产出的转换 | 环境 / 包 | 转换时间 | 出处 |
|---|---|---|---|---|
| 评估 `formal_v1/converted` | CL250 阶段 A 的 A2，用 CL196 的三支脚本，`convert_shards_cl250.py` 直接调用固定提交的转换器并保留全部源字段 | `env_stage0_py39_plan2`、Python 3.9.23；该环境的 ScenarioNet 0.0.1（提交 `d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170`）、MetaDrive 0.4.3、TensorFlow CPU 2.12.0 见 CL196 | 记录有用时 423.64 s；起止钟点本线记录未写。用这些转换产物生成窗口的进程于 2026-11-17 23:48:20 启动（`WOMD_EVAL_TRUTH_ACCESS_LOG.md` 第 19 行） | q01–q08、q36 |
| 训练 `converted_v2`（正式训练所用） | CL211 全量处理，100/100 分片 | 报告只写转换与 writer 的解释器由 `run_repilot.sh` 启动并设 `PYTHONHASHSEED=0`；**环境名与包版本 CL211 报告未写** | 2026-11-15 13:34 启动，16:25 左右处理完毕（同日 15:36:28 改线） | q12–q15、q17 |
| 训练 `converted_v1`（已删，未被正式训练使用） | CL208 门测试，只有分片 00008 | `env_stage0_py39_plan2`、Python 3.9.23；与 CL206 pilot 同一转换环境 | 00008 于 12:36:37 启动，12:38:38 结束（同报告第 242 行的 df 时间为 2026-11-15） | q09–q11、q24 |

**两侧是否同一转换器版本：**

- 评估一侧与 CL208 的训练门测试记录了同一个环境名。
- 正式训练数据（CL211）的转换环境在本线记录里没写，所以不能确认与评估一侧相同。
- 已记录的写盘内容差别：CL211 转换写盘前只删除 `metadata.tracks_to_predict`（q16），而评估转换写明保留全部转换源字段（q08）。

## 6 V4：AutoBot 的 WOMD 训练输入构建耗时与体积（抄自记录）

| 项 | 数 | 出处 |
|---|---|---|
| 门分片 00008（CL211）转换 | A 23.836760 s；B 28.298304 s | q26 |
| 门分片 00008 写出（CL211 B） | 写出 172.774190 s；读取核对 0.036041 s；writer 总时长 178.188450 s | q26 |
| 门分片 00008 体积（CL211） | 缓存 3,233,006,171 B（H5 3,231,078,608 B；file_list 1,927,563 B）；转换目录 331,901,757 B | q25 |
| 全量 100 分片体积（CL211） | `cache_v2` 333,082,318,989 B；`converted_v2` 33,920,809,078 B；合计 367,003,128,067 B | q27 |
| 全量用时（CL211） | 三次控制器活动合计 9,440.017 s（不含等待空间与人工核对）；最初最多 8 个分片并行，后来串行 | q28、q31 |
| 事前外推（CL211，不是实测） | 串行约 5.736 小时；8 并行理想值约 0.717 小时 | q30 |
| 其余 99 个分片的逐分片用时 | CL211 报告未写，报告写明在 `final_aggregate.json`；本任务未获准打开 | q29 |
| CL208 门测试 00008（`converted_v1`，已删，目标选择不同） | 转换 25.569228 s；原生写出及 file_list 69.636413 s；新缓存 1,232,664,001 B；新转换目录 332,076,272 B | q32–q35 |
| 评估一侧（CL250，参考） | 20 片转换产物 4,119,691,181 B、用时 423.64 s；原生输入用时 1,553.81 s | q36、q37 |

## 7 V5：`/mnt/evo` 的 df

#117，22:43:28.47，`df -B1 /mnt/evo`：

```text
Filesystem         1B-blocks          Used   Available Use% Mounted on
/dev/nvme1n1p1 1967846068224 1897667870720 50157445120  98% /mnt/evo
```

解析：2 行，6 列，挂载点 `/mnt/evo`；可用 50,157,445,120 B。作为参照：CL211 的 AutoBot 输入（`cache_v2`）为 333,082,318,989 B，前期 WOMD 任务用过 70 GB 的停止线。这里只报读数，不作 MTR 体积估计。

## 8 另加的两条

- **U1：** `converted_v1` 不在。与 CL211 第 65、73 行一致。
- **U2：** 100 个分片上，CL211 表的 H5 SHA 等于运行配置的 `artifact_sha256`，样本数等于 `h_count`；样本合计 486,484，等于 CL211 第 9 行。两次运行均通过。

## 9 验收计划与用例

计划 `PLAN_CL674_ACCEPTANCE.md`（SHA-256 `d68e7816572e59191defe69d9013d41309f90c4f84a7a7aef98348d6bdb1d7ee`），在第一次真实运行前写定，摘要记在 `records\plan_and_script_shas_before_real_run.txt`（22:43:14）。

| 运行 | 结果 |
|---|---|
| 演练（合成输入） | v 6 项、q 2 项预期全部满足 |
| 真实，第一次（冻结对照值），`records\run_cases_v_real.txt` | 6 项中 1 项未满足：真实读数上 V1 失败（第 3 节的发现）。V2、V5、U1、U2 通过；`m_v2`、`m_v5` 按预期失败。`m_v1` 的 V1 失败、但不是只报一行，因为对照值本身全不符 |
| 真实，r2（裁定后另加），`records\run_cases_v_r2.txt` | 6 项全部满足：V1–V5、U1–U2 通过；`m_v1` 恰报 00008 一行；`m_v2`、`m_v5` 按预期失败 |
| 引文，`records\run_cases_q_final.txt` | 见下 |

r2 的用例运行在同一份已存输出上跑了一次真实检查，在三份本地变异拷贝上各跑一次。没有再向 241 发送。

__QCASES__

## 10 原文引文（由 `make_quotes.py` 按起止标记从记录行截取，未手抄）

__QUOTES__

## 11 自己的失误与偏差

1. **一次多余的内联 Python。** 22:3x 查看绑定文件的一条命令里夹带了 `python -I -B -c "pass"`。它不做任何事，`-B` 不写字节码，但违反核对纪律"不用内联代码"的写法规定，在此单列。见扫描记录。
2. **期望名取错来源。** 第一次 V1 的对照值取自训练配置路径，与盘上不符。按纪律停下提问，按裁定处理（第 2、3 节）。
3. **`converted_v1`、`cache_v1` 与派发第 2 节的旧位置不同。** 已在第 1 节列为与审查方理由矛盾的事实。

## 12 前提文件节

底单来自 `records\scan_session_cl674_run1.txt`（共用扫描 `T5\cl637_reviewer_tools_v4\scan_session.py`，`9b46d340…ec03`；起点标记为本任务第一次工具调用的文字 "Verify CL674 dispatch SHA and read it"），补上扫描之后的调用。

**前提**

| 文件 / 读数 | 支撑 |
|---|---|
| 241 #117（22:43:28）五个目录一层与 df；#118（22:47:32）`converted_v2/00008` 一层 | 不同则结论 1、2、5 与第 3、4、7 节不成立 |
| `records\s01_out_run1.txt`、`records\s02_out_run1.txt` | 同上 |
| `T5\cl211_womd_train_repilot\REPORT_CL211.md`（`61e3335c…`） | 不同则结论 1、3、4 与 V1 表、U2 不成立 |
| `T5\cl213_womd_training\restart_v2\config_actual_20261006.json`（`9dd4e6ea…`）、`config_actual_20261007.json` | 不同则第 3 节第一次比较与"正式训练用了哪些分片"不成立 |
| `T5\cl213_womd_training\PROMPT_CL213_womd_training.md`、`REPORT_CL213_START.md`、`REPORT_CL213_RESTART.md` | q18–q21 |
| `T5\cl196_womd_probe_stage0\REPORT_CL196_FINAL.md`（`ac6088c9…`） | 不同则结论 3 中的包版本不成立 |
| `T5\cl250_womd_eval_ledger_forward\REPORT_CL250.md`、`convert_shards_cl250.py`、`WOMD_EVAL_TRUTH_ACCESS_LOG.md` | 结论 2、3 与第 4、5 节评估一侧 |
| `T5\cl208_womd_train_full_data\REPORT_CL208.md` | 第 5、6 节 CL208 行 |
| `check_v.py`、`build_expected.py`、`build_expected_r2.py`、`check_quotes.py`、`make_quotes.py`、`make_cases.py`、`run_cases.py`、`make_v1_table.py` | 它们算错则各结论不成立 |

**背景**

- 派发与 CLAIMS 文件、`RULINGS_2026-11-27_2223_mtr_slots_map_intention.md`（第 11 行）、`GATE_CL649_REPORT_r2.md`（第 9 行）、`DISPATCH_CHECK_DISCIPLINE_v4.md`、`REPORT_CL250_SEED3.md`：经 s00 核对。
- `T5\cl208_womd_train_full_data\` 的目录列名、`local_bindings.json`、`writer_bindings.json`：查找转换器信息，未用作结论。
- `T5\cl213_womd_training\` 内的按名检索（`converted_v1`、`womd_train`、`converted_v2`、`scenarionet`）与 `data_gate.json`。
- `T5\cl250_womd_eval_ledger_forward\` 内 `RUNTIME_BINDINGS.json`、`PROMPT_CL250_womd_eval_ledger_forward.md` 第 24、34、54 行。
- 两份用户裁定记录。

**工具**

`s00_step0_claims.py`、`make_standin.py`、`diag_v1_names.py`、`s90_final_integrity.py`、`T5\cl637_reviewer_tools_v4\scan_session.py`、`phase_b\ssh_log.py`。

**应有却不存在**

`/mnt/evo/thsxw/womd_train/converted_v1`（#117 报不存在；CL211 记其删除）。纪律 v4 C 节写的 `T5\reviewer_tools\scan_session.py` 不存在，CL667 已记录（`cl667_window_counts\records\absent_reviewer_tools_path.txt`），共用扫描实际在 `cl637_reviewer_tools_v4\`。

**服务器读数**

只有 #117、#118 两次，均为只读列名与 df。扫描中命令文字含 `ssh` 字样而非远端调用的条目，在第 13 节说明。

## 13 破坏性命令扫描

__SCAN__

## 14 停在哪里

全部完成，交付后停下。途中按纪律停下提问两次：范围一次，V1 不符一次，均已按用户裁定处理。服务器上没有构建、拷贝、搬运、删除、启动或停止任何东西。本机只删过三次本会话自己未交付的报告草稿，见第 13 节。

## 15 文件

均在 `T5\cl250_womd_eval_ledger_forward\cl674_scene_store_survey\` 下：

- 脚本：见第 12 节。
- 计划：`PLAN_CL674_ACCEPTANCE.md`。
- 两份裁定记录。
- 记录：`records\`。
- 草稿：`drafts\`（合成输入与变异拷贝）。

全部 SHA 见 `SHA256SUMS_CL674_20261127.txt`。
