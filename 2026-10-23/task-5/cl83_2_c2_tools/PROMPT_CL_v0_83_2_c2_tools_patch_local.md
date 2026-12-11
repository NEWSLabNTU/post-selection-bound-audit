# 执行任务 CL v0.83.2：C-2 工具补丁——(sd-pam) 例外与 deploy 重试条件（只本地；不连服务器）

状态：DRAFT_FOR_REVIEW。启动粘贴行：「批准 CL v0.83.2：C-2 工具补丁本地实现与测试」。用户对 (sd-pam) 的处理方式、deploy 重试条件、`cl83_1_c2_tools\REPORT.md` §10 D-a 至 D-f 的裁定，与批准原文一起存为批准附言并绑定；本提示与附言冲突处以附言为准。建议在 CL v0.83 / v0.83.1 的同一执行会话中继续，仍只本地。

依据（执行方先核全 SHA，任一不符即停）：
- `cl83_1_c2_tools\`：`REPORT.md` 29e6b165bbf28a46a2fc765dc659ccf235476c541bfcfccbe2f85279ea472f2f；`remote_c2_v4_1.py` 0946bd5c7c534b27ad19ce072d46fd1d582c64e1d5f93225d0c835ef41792c44；`run_c2_v4_1.py` d32b5a68cf70290b6e0d609fdc60f09476f4972282e6be62c0726200d63d1e0b；`poll_c2.py` 08bd66276f4fda1ad1845dda73e834e8c4a2aa19dbedf6168e0029f7e2c95224；`PROMPT_CL_v0_83_1_c2_tools_local.md` 70e838128f257b9d3923a38425050da5db1e48aa25f1e0eaf48a2cc132716d8e；`APPROVAL_NOTE_CL_v0_83_1.md` 1693fc8c53a4992c447770ef778506857b117bf669998a62e1ec1e971f700b38；`APPROVAL_NOTE_CL_v0_83_1_SUPP1.md` 4daae3a5f78a882b8bbfe134db3e469f28377b3e44712a6576c7f0f652fc0ae4。上述提示与两份附言（含补充附言 1–5）继续有效，本任务只在其上做 §1 的改动。
- 10/24 的 (sd-pam) 服务器证据：`task_D_v0_40_c110_real_acceptance\PREFLIGHT_BLOCKER.md` 84a7753ad2818105f3b8c4d4588d63173708f86c4758618db4a5eebcac44aa19；`PROC_PREFLIGHT_RAW.json` b34a0ad6d878b42310c6221065a8bbb4abe1b4245596c8a7b3ed7b7fbb64bd38。

## 0. 边界
- 只本地：不 SSH、不部署、不启动。
- 新目录 `cl83_2_c2_tools\`：工具由 `cl83_1_c2_tools\` 复制后修改；`cl83_1_c2_tools\` 中已有文件（含其 `evidence\`）一个不改。
- 只做 §1 的改动；其余判据、补充附言 1–5 的扫描规则、v4 / v4.1 驱动、配置、裁定记录、PAYLOAD 清单一律不改。给出相对 v0.83.1 的 diff 全文。
- 若发现 §1 的条件在本地无法可靠实现，报告具体阻点，不自行添加其他例外。

## 1. 改动
(a) (sd-pam) 例外（默认按结构认定；若批准附言改为按 PID 与启动时刻绑定，按附言）：本账号进程同时满足以下三条时，视为 user manager 的配套进程，不算「另一个作业」，其 fd、cwd 等读不到时记录即可：
  1. cmdline 恰为 `(sd-pam)`；
  2. 父进程（PPID）是本账号的 user manager：该父进程可读，有效 UID 为本账号，可执行文件为 systemd（记录实际路径），命令行含 `--user`；
  3. 父、子两个进程的启动标识（start_ticks）在扫描前后不变。
  任一条不满足，按补充附言第 4 条停止并报告。至多豁免一个这样的进程，出现第二个同形态进程即停止并报告。10/24 记录的身份（PID 1722555、start_ticks 529841779、PPID 1722553）只记录作比对，不作条件，比对结果写进扫描输出。
(b) deploy 重试条件（本地编排）：只有此前每一次 deploy 尝试都满足以下各条，才允许再跑 deploy——远端输出完整，`pre_deploy_verdict` 不成立，`done` 为 `deployed=false`，且没有 `code_deployed`、`config_written`、`deploy_failed` 事件。每次再跑须一条新的、带次数的授权行（例：「批准 CL v0.83.2 阶段 B：deploy 第 2 次」），次数须等于实际尝试序号，授权行与次数写入证据。其他任何情况（远端退出码 0、4、5，输出不完整或无法判定）仍拒绝。launch 仍为一次性，preflight 仍可重复。
(c) 版本号与授权行：工具版本标为 v0.83.2；授权行改为「批准 CL v0.83.2 阶段 B：deploy」「批准 CL v0.83.2 只读预检：preflight」「批准 CL v0.83.2 阶段 C：launch」，deploy 重试见 (b)。

## 2. 测试（全部本地；结论只写「夹具测试 / 快照演练通过」）
- (sd-pam)：三条都满足 → 通过并记录（含与 10/24 身份的比对结果）。以下各自停止：命令行不同；父进程不是本账号；父进程不可读；父进程可执行文件不是 systemd，或命令行不含 `--user`；父或子的启动标识在扫描中改变；出现第二个同形态进程。本账号另一个不可读进程（如另一 SSH 会话）仍停止。v0.83.1 中期望随新规则改变的用例，逐例列出依据。
- deploy 重试：部署前被拒后，凭次数正确的授权行可以再跑；以下情况拒绝：远端退出码 0、4、5，输出缺 `done`，含写入事件，授权行次数不对。launch 仍一次性。
- 回归：v0.83.1 的全部测试在新工具上重跑（进程扫描、判据与启动边界、WSL W0–W8），结果逐项列出；期望改变的只限 (sd-pam) 相关用例，逐例给依据。与 v0.83.1 共用、未改的函数做逐字比较。

## 3. 交付
`cl83_2_c2_tools\REPORT.md`：新文件 SHA；相对 v0.83.1 的 diff 全文；改动与附言条款的对应；测试结果；三种模式的本地命令、远端命令与按当前绑定文件算出的 stdin SHA；未改动核对（`cl75_driver_v4\` 共 138 个文件，其中含勘误 `ERRATUM_SERIAL_RUN_REPORT_v4_r1.md` ad8b49f5b0c039a95a23017fe297125ef48592d8e772530f08dfc24a240c1016；`cl83_driver_v4_1\`；`cl81_c2_resume\`；`cl83_1_c2_tools\`）；未决项。交付后停。阶段 B（deploy）与阶段 C（launch 加只读轮询）各自另批。
