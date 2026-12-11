
## 4 运行与墙钟

| 步 | 回执 | 服务器时间 | 读数 |
|---|---|---|---|
| 部署与自检 | #3066（包装器 600 s 超时）、#3068–#3071（只读查询） | 13:34–13:48 | 部署的两个文件摘要 MATCH；A 段四个输入摘要与阶段报告相同；自检 rc 0 |
| 冒烟（前 5 个场景，只作演练） | #3072 启动，#3073–#3081 查询，#3082 取回 | 13:48:50–14:06:11 | 墙钟 1,040.6 s，rc 0，U4 0 不符 / 219 个样本 |
| 全量 | #3083 启动，#3084–#3097 查询，#3098 取回 | 14:09:26–15:16:15 | 墙钟 4,009.4 s；CPU user 168.09 s、sys 14.28 s；峰值 RSS 3,972,044 kB；nice 19，ionice best-effort prio 7；1 个计数进程；timed_out false；exit 0 |

- **全量记录：** `cl711/fetched_out/rec_out/measure.json`（`32cc1b50…`）、`samples.jsonl`（`a0d7c0ec…`）。
- **原生日志：** `out/cl711_native_log.txt` 有 16,803 行，全是 “object type in data is not a selected type”，与 A 段构建的警告行数相同。只取回了它的摘要 `1dbdaec4…`，没有取回全文。
- **耗时：** 冒烟和自检里，Python 导入花了约 9 分钟，进程退出又花了约 1.5 分钟，当时磁盘很忙。
- **回执号：** #3067 发往 241，不是本任务的调用，没有打开。

## 5 偏差与自行处理的工具问题（分开列）

1. **自检在前台跑，碰到包装器超时（#3066，`--timeout 600`）。** 这正是派发第 4 节第 (9) 条要防的情况。
   - 没有丢输出：自检的输出写在服务器文件里，进程自己跑完了，13:48 返回码 0。
   - 自检的后半段不在包装器会话里，是靠短的只读查询（#3068–#3071）看到它结束的。之后的冒烟与全量一开始就脱离会话运行。
2. **解析冒烟取回文件时，5 个文件都报 `NOT_LISTED`（纪律 E）。**
   - 原因：诊断脚本 `cl711/code/diag_argv.py`（`8f0eb17f…`，输出 `records/diag_argv_out.txt`）查明，Git Bash 把参数 `/mnt/disk1/...` 改写成了 `C:/Program Files/Git/mnt/...`。
   - 处理：原因先写在 `records/split_smoke_fix_reason.md`。脚本 `split_files_cl711.py`（`936acc7c…`）不改，加 `MSYS_NO_PATHCONV=1`，在同一份已存输出上重跑一次，5 个全部 MATCH。
   - 保留两份输出：`fetched_smoke/` + `records/split_smoke_out.txt`，以及 `fetched_smoke_r2/` + `records/split_smoke_r2_out.txt`。
   - 这个脚本是 CL680 `code/split_files.py`（`2800452b…`）的副本，只把根路径改成参数，diff 见本会话记录。
3. **内联代码：** 看冒烟结果的格式时，我用了一次内联 `python -c`，只用于显示，不是核对；报告里的数都来自上面那份存成文件的渲染脚本。
4. **文件位置：** `code/extract_deployed_base_dataset.py` 放在了 CL680 的 `code/` 下，不在 `cl711/code/` 下。没有移动。
5. **没有被拒的命令。** 包装器没有拒绝过任何命令，服务器上没有删除、移动或发信号，本机也没有删除或改名。

## 6 前提文件

扫描：`scan_session.py`（`9b46d340…`），从标记 `DISPATCH_CL711_MTR_MAP_SEGMENT_COUNTS_243` 起，输出 `cl711/records/scan_session_cl711_20261128.txt`（85 次工具调用，无子代理）。分类：`cl711/records/scan_labels_cl711_20261128.txt`。下面的读取包括扫描底单列出的，以及经 Bash（cat/sed/grep）读的，后者我手工补齐。

| 文件 | 标 | 支撑哪一条 |
|---|---|---|
| 派发 CL711 与 CLAIMS | 前提 | 全部 |
| 部署版 base_dataset c190bd89（取自 cl471 #0158） | 前提 | 第 1 节的行号与核对；Q1–Q4 的定义 |
| types.py、common_utils.py、MTR_dataset.py（本机上游，LF 化后与服务器逐位相同，见 CL680 `records/crlf_digests.txt`） | 前提 | 类型列含义、0.5 m 步长、MTRDataset 没有覆盖地图函数 |
| `code/mtr_read_config.json` c8e7364b（经 plan_a 38fbdbe7） | 前提 | 断开阈值、每段点数、上限、前移量、车道点数上限 |
| CL447 `wayformer_read_config.json` e53e3ffa | 前提 | Q2 的方框 |
| `code/mtr_build.py` 88bea126、`code/p5_count.py` 535c8904 | 工具 | 读场景与导入方式沿用 A 段 |
| `code/run_measured.py` 19f78dad | 工具 | 3 h 上限与优先级记录 |
| 检查纪律 v4、裁定 CL707、把关记录 CL707、提议 CL708 与意见 CL710（只核了摘要） | 背景 | — |

服务器读数的观察时间见第 4 节。应有却不存在的文件：无。

## 7 破坏性命令扫描

- **本会话：** 标出的候选共 7 条（041、053、066、081）。`kill`、`rm` 都出现在我 grep 拒绝词时写的正则里，或在 grep run_measured.py 的 `SIG|kill` 里，不是被执行的命令。
- **远端脚本：** 全部 11 个远端脚本逐个 grep 过删除、移动、发信号的词，0 处命中（`cl711/records/remote_scripts_destructive_grep_cl711.txt`）。
- **本机：** 本任务没有删除、改名或覆盖文件。

## 8 243 上新留下的文件

`/mnt/disk1/thsxw/cl680_mtr_pilot/cl711/`：21 个文件，共 1,593,271 B（`du -sb`）。逐文件见 `cl711/records/files_on_243_cl711_20261128.txt`（#3098）：
- code/cl711_map_counts.py
- inputs/wayformer_read_config.json
- selftest/ 3 个文件
- smoke/ 3 个、rec_smoke/ 3 个
- out/ 3 个、rec_out/ 3 个
- 两个 launch log、两个 pid 文件

`/mnt/disk1` 可用 5,192,649,949,184 B。#3098 时本任务没有进程在运行。A 段的产物与代码没有动过；部署时核对了其中四个文件的摘要，没有重新核对全部文件。多余的文件都留着。

## 9 本机交付

`cl711/` 下：code、remote、raw、records、fetched_smoke、fetched_smoke_r2、fetched_out，以及本报告。校验清单是同目录的 `SHA256SUMS_CL711_20261128.txt`。交付后停下。
