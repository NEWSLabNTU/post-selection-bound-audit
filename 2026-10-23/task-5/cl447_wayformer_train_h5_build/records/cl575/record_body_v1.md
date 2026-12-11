# CL447 (e)：memwatch 只读查询与记录补全

写前读钟：2026-11-24 11:48（UTC+08:00，本机）。执行方。依据：裁定 CL575（`T5\cl575_cl447_final20_gate\RULING_CL447_FINAL20.md`，`{{sha:../cl575_cl447_final20_gate/RULING_CL447_FINAL20.md}}`）第 2、5、6 条。上一份交付是 `REPORT_CL447_FINAL20_20261123_1255.md`（`{{sha:REPORT_CL447_FINAL20_20261123_1255.md}}`）。本记录没有改任何已交付文件。本轮没有使用子代理或工作流。

## 1. (e) memwatch 只读查询（第 2 条）

- **结果：** 采样器 pid 1615651 已不在，本用户名下命令行含 `memwatch` 的进程 0 个。它是自己结束的；具体什么时候结束，这次查询看不出，我也没有去读它的日志。
- **查询时 243 的时钟：** 11-24 11:34:26，已过 11:20，所以脚本做了检查，没有走 `TOO_EARLY` 分支。
- **没有做的事：** 没有发 `s_d13`，没有发任何信号，243 上没有写入。本轮对 243 只有这一次请求。
- **发送前核对**（本机 11:37:12）：两份文件的摘要都相符。
  - `remote/s_d14_memwatch_check.sh` = `{{sha:remote/s_d14_memwatch_check.sh}}`
  - 原始封装 `..\cl131_post_seed2_tools\phase_b\ssh_log.py` = `{{sha:../cl131_post_seed2_tools/phase_b/ssh_log.py}}`
- **发送：** 只发了一次，命令第一行单独写 `set -C`。没有用 `--allow-term-own`，没有重试。返回 rc 0，stderr 文件 0 字节。

```
python -B ../cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.243 --script remote/s_d14_memwatch_check.sh --timeout 90 > records/final20/d14_20261124T113723.out.txt 2> records/final20/d14_20261124T113723.err.txt
```

- **封装日志第 2725 条**（`phase_b\ssh_log\index.jsonl` 中的那一行，按条号取出，原样）：

```
{{file:records/cl575/ssh_log_index_2725.txt}}
```

- **原始输出**（`records/final20/d14_20261124T113723.out.txt`，原样）：

```
{{file:records/final20/d14_20261124T113723.out.txt}}
```

  第一行是脚本按服务器规矩先跑的 `nvidia-smi`（GPU 序号、已用显存），原样列出，不作解读。

## 2. `print_cited_lines_v1.py` 在新建与重写之间有没有运行过（第 6 条）

**一句话：** 从新建（2026-11-23T04:44:54Z）到重写（04:53:44Z），`code/final20/print_cited_lines_v1.py` 没有作为程序运行过。这段时间里唯一碰过它的，是 04:46:08Z 那次只做 ast 解析的语法检查，输出 `records/final20/syntax_check_bindings.txt` 记下了旧摘要 `e5297119…`。依据是 `records/cl575/window_calls_v1.out.txt`，它从会话记录里列出了窗口内的全部调用。

**依据怎么来的：**
- 脚本 `code/cl575/window_calls_v1.py`（`{{sha:code/cl575/window_calls_v1.py}}`）读本会话的记录，连同子代理的记录。运行前固定了摘要，只运行一次，rc 0，运行后摘要不变。
- 窗口不手输，取自记录本身：起点是这个路径第一次 Write 的发出时间，终点是第二次 Write 的结果返回时间。
- 窗口内共 24 次调用，包括这两次 Write；子代理只有一次，是 SubagentHandback。
- 输入里出现这个路径的只有两次：
  - **04:46:08.692Z：** `python -B code/cl556/syntax_check_v1.py code/final20/code_bindings_v1.py code/final20/print_cited_lines_v1.py`。`syntax_check_v1.py`（`{{sha:code/cl556/syntax_check_v1.py}}`）只用 `ast.parse` 解析文本，不导入、不执行，也不写字节码。
  - **04:49:24.122Z：** Write 报告草稿 `records/final20/report_body_final_v1.md`，只是正文里提到了这个文件名。
- 在窗口开始之前发出、结果到窗口内才返回的调用：0 次。
- 会话里带 `run_in_background` 的 Bash 调用共 42 次，最晚一次发出于 2026-11-22T23:57:24Z，在这个文件新建之前。它们的输入里都没有这个路径。
- 输出由 Windows 重定向写出，编码是 cp936。

摘录（WRITE、IN_WINDOW、WINDOW 三类行，原样；完整输出另含 MENTION 与 BACKGROUND 行）：

```
{{file:records/cl575/window_calls_v1_excerpt.txt}}
```

**CL571 草稿边界的补充披露：**
- 04:53:44Z 那次整份重写越过了草稿边界：
  - 摘要在那之前已经记下（04:46:08Z，`syntax_check_bindings.txt`）；
  - 文件名在那之前已被引用：04:42:38Z 写的范围记录 `records/final20/agent_stops_scope.md` 第 8 行（写于文件新建之前），以及 04:49:24Z 的报告草稿。
  - 按 CL571，它应当另存新文件名。
- FINAL20 的扫描小结（`records/final20/scan_summary.txt`）写的是“在它第一次运行之前整份重写过一次”。这一句属实，但没有说这次重写越过了边界。
- 唯一一次运行用的是重写后的版本，即现在的 `{{sha:code/final20/print_cited_lines_v1.py}}`，运行前已固定在 `records/final20/print_cited_lines_v1.before.sha256`。已交付文件不改。

## 3. 扫描 v11（第 5 条）

`code/cl575/scan_destructive_v11.py`（`{{sha:code/cl575/scan_destructive_v11.py}}`）。v10（`{{sha:code/watch_v8/scan_destructive_v10.py}}`）留在 `code/watch_v8/`，没有改。v11 用 `cp -n` 复制成新文件名，首次运行之前改了五处。全部差别见 `records/cl575/scan_v10_to_v11.diff`，理由见 `records/cl575/scan_v11_reason.txt`（写于运行之前）。

1. **无时间戳的重复记录：** v10 遇到起点之后、没有时间的 `api-request-blob` 副本时，会把其中起点之前的调用计为空时间，“最早时间”于是印成空（CL551 那份报告里披露过）。v11 改为按每次调用在整个记录里第一份带时间的副本计时。这些调用照样扫描，只是多扫；头部另印一行，写出有几次、时间是什么。
2. **重算清单：** 内置的已交付清单新增 7 份，即 CL551、0017、0018、0019 RELEASE、BUILD_END、CL556、FINAL20。
3. **扫描目录：** 新增 `code/cl556`、`code/final20`、`code/cl575`。

模式、命中种类和逐条列出的格式都没有变。

`scan_v11_reason.txt` 最后一行写的起点（2026-11-24T03:30Z）是错的：用它会漏掉 11-23 FINAL20 最终扫描之后的调用。我没有改那个文件，另写了更正 `records/cl575/scan_v11_reason_correction.txt`。两次运行都用 `since:2026-11-23T04:56:00.000Z`，与 FINAL20 的最终扫描（止于 04:56:37Z）有重叠。

## 4. 破坏性命令扫描（纪律第 12 条）

记录之前的扫描存在 `records/cl575/scan_v11_before_record.txt`（v11，运行前后摘要相同，rc 0）。头部原样：

```
{{file:records/cl575/scan_v11_before_record_head.txt}}
```

- **没有执行任何删除、移动或信号。** REMOVE 3 与 SIGNAL 12 都在脚本文本里，没有一处来自本轮的调用：
  - 两份守卫核对脚本里的模式；
  - `gen_delete_for_review_v1.py`；
  - `wf_driver_v3g.py`；
  - `s_d13` 留档的那一行。
  MOVE 0。
- **已交付文件：** 内置清单里的 2,163 个已交付文件全部重算，没有变化，也没有缺失。新加的 7 份清单都在内。
- **调用层面的命中：**
  - APPEND 3 与 EDIT_IN_PLACE 1：11-23 的会话记忆追加，以及 `MEMORY.md` 索引的编辑，都不在任务目录里。
  - WRITE_NEW_FILE 1：`code/cl575/window_calls_v1.py`。
  - COPY 1：用 `cp -n` 建 v11。
  - EDIT_IN_PLACE 5：v11 首次运行之前的五处修改。
  - NO_RESULT_RECORDED 2：call 57 是正在运行扫描的那次调用；call 25 其实有结果，它的结果是我 `cat` 出的 v10 源码，里面恰好有扫描用来判断的那句字样，所以被误判。
- **脚本文本里的命中，本轮都没有运行：**
  - REDIRECT_WITHOUT_NOCLOBBER 20：全在 `code/watch_v8/` 的旧 shell 脚本里；
  - OVERWRITE_FORM 5：在旧测试脚本 `make_test_v3.py` 与 `test_release_v2.py` 里；
  - APPEND 2：在 `append_access_log_v1.py` 与 `wf_driver_v3g.py` 里。
- **重定向：** 本轮每一处重定向所在的命令，第一行都单独写了 `set -C`。
- **多写的一个文件：** `records/cl575/ssh_log_index_last_line.txt` 是我先按“最后一行”取的封装索引。那时最后一行已是别的会话的第 2728 条（241），不是本任务的。它没有被使用，也不在本清单里；我没有删它。
- **后台检索：** 本轮早些时候，为了找“无时间戳”问题的出处，在本会话记录上跑过一次只读的 `grep`，它被移到了后台。写这份记录时它还没有输出，也没有收到结束通知；我没有停它。出处后来改用 `grep -n -F` 找到了。
- **检索范围（纪律第 13 条）：** 本轮的内容检索只对这些做过，没有递归遍历目录：
  - 本会话记录及其子代理记录；
  - 任务目录里的 `REPORT_CL447_*.md`（查 `.pyc` 是否已披露）；
  - `records/final20/agent_stops_scope.md`；
  - 本轮自己在 `records/cl575/` 的输出；
  - 封装索引 `..\cl131_post_seed2_tools\phase_b\ssh_log\index.jsonl`（单个文件，用 `grep -F` 按条号取第 2725 条）。
- **最终扫描：** 记录与 SHA 清单写完之后，再用 v11 做一次最终扫描，存 `records/cl575/scan_v11_final.txt`。它不在本清单里，摘要另报。

## 5. 文件与 SHA-256

清单与本记录在同一目录，文件名是把本记录名中的 `REPORT_CL447_E_MEMWATCH_` 换成 `SHA256SUMS_E_MEMWATCH_`，只列任务目录内的文件。

## 6. 未完成

本线只剩 R4 地图次序对照，等 seed 2 之后另行派发。
