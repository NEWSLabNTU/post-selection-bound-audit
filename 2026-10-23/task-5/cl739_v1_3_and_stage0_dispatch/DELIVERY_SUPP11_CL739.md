# CL739 r2 补充 11 交付：最终部署包与正式冻结记录（未签）

## 第 0 步

- 补充 11 `cl782_cl739_final_package_dispatch\PROMPT_CL739_r2_SUPPLEMENT_11_FINAL_PACKAGE.md`（85ec88de…）：原名回执以 `RESULT: PASS` 结尾，记的摘要等于收到的字节。C01–C12 我逐个核过，都相符。
- 有据的矛盾：无。
- 注意一处（不停）：合成表上读数的 `binding` 字段是固定文字 “synthetic table: package copy inputs/addendum07_bound.md (test value until the frozen addendum 07 is bound)”，不含摘要，所以换入 07 后读数只差 `addendum07_sha256` 一处，与第 1 节第 2 条一致。这段文字在最终包里仍写 “test value”；补充 11 只许改注释那一行，我没有改它，请审查方知悉。
- 没有读任何真实收益或标签表；驱动、读数模块、读数比较脚本、判据、读数、登记计数都没改；r5 及更早的树和包都没动。没有用子代理或工作流。

## 验收计划

`ACCEPTANCE_PLAN_CL739_SUPP11.md`（49633cba…），摘要 `records/acceptance_plan_digest_r12.txt`（01:11:50）。所有检查脚本的 SHA 都在首次运行前记下。

## 结果

| 性质 | 检查 | 结果 |
|---|---|---|
| 1 只差两个文件、语法树相等、07 副本正确 | `tools/check_final_package.py`，`records/check_final_package_run1.out` | 差异文件恰为 `cl162/run_planted.py` 与 `inputs/addendum07_bound.md`（49 对 49 个文件）；`ast.dump` 相等；只有第 48 行不同，行数 572 对 572；07 副本 = cc02811c…。必须失败三例（改一个记号、07 改一个字节、第三个文件多一个字节）都照预期失败 |
| 2a 241 测试（真实链启动方式，`SigIgn 0x7`，#3243） | 补充 09 r3 第二次运行跑过的各项，其中 P34 换成包外的 P34F | 30 项 `OK`（`fetch_final/files/logs/tests_supp11.log`）。P33：r5 两例按时结束，两例必须失败照旧不结束。P34F：两项策略都只差 `.addendum07_sha256`，值为 cc02811c…，r4 一侧是测试值；两例必须失败照预期失败 |
| 2b 恒等组 | 241 上的 `cmp05_*` 与 `cmp07_*`；本机 `tools/check_readings_final_vs_r5b.py`（`records/check_readings_final_vs_r5b_run1.out`） | 05 输出对 r2 两项都 `RESULT=SAME`（17 个文件逐字节相同，含 `DONE.json`）；读数对 `s09_r5b_*` 两项都只差 `.addendum07_sha256`，值 = cc02811c…；必须失败两例（另改一个字段；仍是测试值）照预期失败。没有残留的看门狗进程 |
| 3 正式冻结记录的改动范围 | `tools/scope_freeze_record_v1_3.py`，`records/scope_freeze_record_v1_3_run1.out` | 只改了三处：标题（“定稿，待签”）、第 2 行后插入的 10 行取代说明、勘误行的最后一句（“已在最终部署包里改正”，附证明文件）；必须失败一例（多一个字符）照预期失败 |

- 本机另把测试清单完整预演了一遍（`records/local_tests_supp11_run1.out`）：30 项 OK，P33 因只适用于 posix 而跳过。
- 241 部署前的只读核对（#3241）：`code_r2`、`code_r4`、`code_r5b`、`runs/s09_r5b_*`、`runs/s07_r2_*` 都在，新路径都不在。

第 48 行的新注释由 `tools/make_final_tree.py` 从 `records/s3_durations_run1.out` 读出后写入（`records/make_final_tree_run1.out`）：

`S07_TIMEOUT_S = 3600      # basis: section-3 duration of the identity runs on 241, supp 07-09 (tools/s3_durations.py): G_direct max 214.5 s, P_del max 33.3 s; 3600 s = 16.8x the max`

## 一处取舍

- 修订的 P34（P34F，`tools/test_cl739_supp11_p34.py`）放在包外：性质 1 只许包里两个文件不同，把它放进包就成了第三个。
- 241 上它放在 `tools_final/`，运行时以 `code_final` 为工作目录、加进 PYTHONPATH。
- 包内原来的 `P34NormalCaseVsR4` 不改、不运行，按设计它现在会因 07 摘要不同而失败。

## 交付物

| 文件 | SHA-256 / 说明 |
|---|---|
| `V1_3_PACKAGE_CL739_final.tar` | dc4a9af0c9d3e683737b0d536a19f673a8968393fd2ada54c096c5db471c5c48，49 个文件；241 上 `code_final.tar` 相同 |
| `v1_3_final/code/`、`V1_3_FINAL_FILE_SHA.txt`、`records/compare_r5_final.out` | 与 r5 的差异只有两行：`run_planted.py` 439c69eb → 711fa069，`addendum07_bound.md` ece1c6bb → cc02811c |
| `FREEZE_RECORD_v1_3.md` | 8a1c184de41084ff45b148ae89246b21a2f9ec5125af566fce270ee8342a7449；对定稿稿的 diff 见 `records/FREEZE_RECORD_v1_3_vs_FINAL_DRAFT.diff`；未签 |
| 241 原始输出 | `fetch_final/`（取回 #3248，34 个文件与服务器端 sha256 全部相符）；部署 `remote/s_final_deploy_01.sh`（2e7d7f8a）、`remote/run_final.sh`（c74bc688） |
| 会话扫描 | `records/scan_session_supp11.md`（起点为本补充的文件名，33 次工具调用）。标记项只有写新文件的重定向；没有 rm、mv、kill。另有一条我的 `sed` 在第三个表达式处报错（未终止的 s 命令）：前两个表达式已建好未发送的草稿 `remote/run_final.sh`，第三处改动随后用 Edit 补上 |

## 前提文件

- 07 冻结候选（cc02811c）：包内副本的摘要必须等于它。
- r5 包与树（d22ab0cc）：差异范围的基准。
- `records/s3_durations_run1.out`（9837efdf）：注释里的数从它读出。
- 定稿稿（96ff3a33）：正式记录由它改出。
- 241 上的 `code_r2`、`code_r4`、`runs/s07_r2_*`、`runs/s09_r5b_*`：第 2 条比较的基准。
