# 执行任务 CL v0.83.3：C-2 工具补丁——user manager 可执行文件的「(deleted)」形态与跨版本尝试记录（只本地；不连服务器）

状态：DRAFT_FOR_REVIEW。启动粘贴行：「批准 CL v0.83.3：C-2 工具补丁本地实现与测试」。用户对 D-k、D-l 的裁定与批准原文另存为批准附言并绑定；本提示与附言冲突处以附言为准。可在新的本地会话或此前 v0.83.2 的执行会话中进行，仍只本地。

背景：CL v0.83 阶段 B 的 deploy 第 1 次（v0.83.2，attempt_01）在部署前被拒，未写入。唯一不成立的是 (sd-pam) 例外中的 `parent_exe_is_system_systemd`：服务器上父进程 1722553 的 `readlink /proc/1722553/exe` 为 `/usr/lib/systemd/systemd (deleted)`，不在 D-g 的两条字面路径内；其余 12 项条件全部成立，扫描中 `project_processes` 与 `references` 为空。

依据（执行方先核全 SHA，任一不符即停）：
- `cl83_2_c2_tools\`：`REPORT.md` d77ed128c28d58e9f0ed38ccf9685a3c73040bd9978382808f9c86a871bf8cbc；`remote_c2_v4_1.py` 98b5b31dc78b7c80a648ed3ffd9d3bdec25520e511edc4a8de9892804e44d907；`run_c2_v4_1.py` 6940244a76497206ebbc9db1cc16314a4dd1bbd701cccd27b6a9955af0cd238c；`poll_c2.py` 543a7eb793450c89c6c57826b65354ed21c69e79167597482c7e1d540a6c0d21；`PROMPT_CL_v0_83_2_c2_tools_patch_local.md` a527f3deef3c7e3fa45990c6ee323795f247fdc9a1dd2fc6baccf7109d96232d；`APPROVAL_NOTE_CL_v0_83_2.md` 437fb9e66d52283f81d34d80fcd22c5a9fee53b87e13344fa89c3f430347902e。
- `cl83_1_c2_tools\`：`PROMPT_CL_v0_83_1_c2_tools_local.md` 70e838128f257b9d3923a38425050da5db1e48aa25f1e0eaf48a2cc132716d8e；`APPROVAL_NOTE_CL_v0_83_1.md` 1693fc8c53a4992c447770ef778506857b117bf669998a62e1ec1e971f700b38；`APPROVAL_NOTE_CL_v0_83_1_SUPP1.md` 4daae3a5f78a882b8bbfe134db3e469f28377b3e44712a6576c7f0f652fc0ae4。v0.83.1 与 v0.83.2 的提示和附言继续有效，本任务只在其上做 §1 的改动。
- `cl83_stage_b\`：`PROMPT_CL_v0_83_stage_B_deploy.md` 29c20e0c26a8a74fe808f130097ee3a018a677578f662b2545ded34dbbe0ccb2；`APPROVAL_NOTE_CL_v0_83_stage_B.md` 770191ec4761ef00e0dfabee08a0251bc61a85170f33eceb7d0151411fb74a90；`STAGE_B_REPORT.md` 01a31cd619d2b0da970f870c631c9884c0ac7e2543c6cce35e53e84a6e6b903d；`STAGE_B_process_scan_pre_deploy.jsonl` ca1b65e475caff46d237b46613232b784d26964fa5a0eaada209482d06092ee3。
- `cl83_2_c2_tools\evidence\deploy\attempt_01\`：`PAYLOAD.json` a2ab1dc24076c44a1555ad93e71f84a06e062f74a5de94523457ccd6547cda42；`SSH_EXIT.json` 7bb5f0eeb0099c1cb42acbabbbebdfe659fc2c947f52fa2292445d436cf4881e；`attempt.json` 03d0363a1a09dc49cd4aa944568ab58332a0851c2206b6c8ce14e8cc9f1adfbd；`stderr.raw` e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855；`stdin.sha256` be18e3d38d0aa49f487445e4fdb97806bfa9af40d1b300fa41c577e1c323b7f1；`stdout.jsonl` d3e0826efba7752a91b7bd4b921347144c506bb4b0c51b081e46f842ba220510。该次的 stdin SHA：8c8a0d224ecaaab9f101605d51d2fba891c8c6345640903d313d9119f131395f。

## 0. 边界
- 只本地：不 SSH、不部署、不启动。
- 新目录 `cl83_3_c2_tools\`：工具由 `cl83_2_c2_tools\` 复制后修改。`cl83_2_c2_tools\`（含 `evidence\deploy\attempt_01\`）、`cl83_1_c2_tools\`、`cl83_stage_b\` 中已有文件一个不改；涉及这些证据的测试只在临时副本上做。
- 只做 §1 的改动；其余判据、扫描规则（v0.83.1 补充附言 1–5；v0.83.2 的 (sd-pam) 其余 12 项条件、「至多一个」、可读内容命中目标或项目根仍停）、deploy 重试闸门、v4 / v4.1 驱动、配置、裁定记录、PAYLOAD 清单一律不改。给出相对 v0.83.2 的 diff 全文。
- 若发现 §1 的条件在本地无法可靠实现，报告具体阻点，不自行添加其他例外。

## 1. 改动
(a) D-k：(sd-pam) 例外中「父进程可执行文件是系统 systemd」改为同时满足两条：
  1. `parent_exe_is_system_systemd`：`readlink /proc/<ppid>/exe` 恰为以下 4 个字符串之一——`/usr/lib/systemd/systemd`、`/lib/systemd/systemd`、`/usr/lib/systemd/systemd (deleted)`、`/lib/systemd/systemd (deleted)`。后缀为一个半角空格加半角括号的 `(deleted)`，前后不得再有任何字符。
  2. 新增 `parent_exe_target_root_owned`：对 `/proc/<ppid>/exe` 做 stat（跟随链接，即正在运行的那个文件），stat 成功且 `st_uid == 0`。两种形态都要求此条。stat 失败或 `st_uid != 0` 即不成立。
  另记录（只作观察，不作条件）：匹配到的形态（plain / deleted），以及该 stat 的 `st_nlink`、`st_ino`、`st_dev`、`st_size`、`st_mode`。服务器上这些值从未实测；若部署前检查因此不成立，按设计停止并报告，不现场放宽。
(b) D-l：跨版本尝试记录。v0.83.3 的 runner 在任何模式下、发出 SSH 之前，先只读核对 `cl83_2_c2_tools\evidence\`：
  - `deploy\` 下恰有 `attempt_01` 一个尝试目录，其中 6 个文件的 SHA 与上面的绑定值逐一相等；按 v0.83.2 的判定函数 `deploy_attempt_problems`（以 stdin SHA 8c8a0d22…395f）复核返回空。v0.83.3 中该函数须与 v0.83.2 逐字相同（AST 核对），否则改为从已绑定的 v0.83.2 runner 只读载入后调用。
  - 不存在 `launch\`、`preflight\` 或其他任何尝试目录；本地测试证据（`local\`、`regression\`、`regression_v0831\`、`wsl\`、`untouched_check.json`）不计。
  任一不满足即拒绝该模式并报告。v0.83.3 自己的尝试记在 `cl83_3_c2_tools\evidence\`，编号从 1 开始；v0.83.3 的第 1 次 deploy 在证据与报告中注明「总第 2 次 deploy 尝试；前次为 v0.83.2 attempt_01，部署前拒绝」。v0.83.3 自身的重试闸门不变；launch 一次性按两个版本合计——任一版本存在 launch 尝试目录即拒绝。
(c) 版本号与授权行：工具版本 `cl-v0.83.3`；授权行「批准 CL v0.83.3 阶段 B：deploy」「批准 CL v0.83.3 只读预检：preflight」「批准 CL v0.83.3 阶段 C：launch」；deploy 重试为「批准 CL v0.83.3 阶段 B：deploy 第 n 次」，n 为 v0.83.3 内的序号。v0.83.2 自此停用，不再发出 v0.83.2 的授权行。

## 2. 测试（全部本地；结论只写「夹具测试 / 快照演练通过」）
- 服务器实测形态：用 `STAGE_B_process_scan_pre_deploy.jsonl` 中的父子值构造夹具（父 exe `/usr/lib/systemd/systemd (deleted)`、cmdline `["/lib/systemd/systemd","--user"]`、PPID 1、父子 cgroup 同为 `/user.slice/user-1000090.slice/user@1000090.service/init.scope`、start_ticks 529841778 / 529841779），stat `st_uid` 取 0 → 豁免成立，扫描通过。另以相同值但 `st_uid` 非 0 → 不成立。
- 以下各自不成立并停止：后缀变体（`systemd(deleted)` 无空格、尾随空格、`(deleted)` 重复两次、全角括号、大写 `(DELETED)`）；其他路径加 ` (deleted)`（`/home/…`、`/tmp/…`、`/usr/lib/systemd/systemd-x (deleted)`、`/usr/local/lib/systemd/systemd (deleted)`）；stat 失败；4 个字符串正确但其余 12 项中任一不满足（至少逐项覆盖 PPID、`--user`、cgroup、父子关系变化）；可读内容命中目标或项目根。
- 真实内核（WSL，不用 sudo）：把一个本用户可执行文件复制到临时目录，运行后删除该文件，记录 readlink（应以 ` (deleted)` 结尾）与 stat 的实测 `st_uid`、`st_nlink`；新规则应因路径与 `st_uid` 均不符而拒绝。若 WSL 中有本用户的 `systemd --user`，对其只读做同样两项检查并记录结果；没有就写明没有。
- 跨版本：真实的 `cl83_2_c2_tools\evidence\`（只读）→ 放行；在临时副本上分别做：改动 attempt_01 任一文件、增加 `deploy\attempt_02`、增加 `launch\`、增加 `preflight\` → 各自拒绝。v0.83.3 自身已有 launch 尝试目录 → launch 拒绝。
- 回归：v0.83.2 的全部测试在新工具上重跑（进程扫描 42 例、判据 6 组、编排重试 17 例、WSL W0–W10，及 v0.83.1 原测试），结果逐项列出；期望改变只限 D-k、D-l 相关用例，逐例给依据。与 v0.83.2 共用、未改的函数做逐字比较（AST）。

## 3. 交付
`cl83_3_c2_tools\REPORT.md`：新文件 SHA；相对 v0.83.2 的 diff 全文；改动与附言条款的对应；测试结果；三种模式的本地命令、远端命令与按当前绑定文件算出的 stdin SHA；未改动核对（`cl75_driver_v4\` 共 138 个文件，其中含勘误 `ERRATUM_SERIAL_RUN_REPORT_v4_r1.md` ad8b49f5b0c039a95a23017fe297125ef48592d8e772530f08dfc24a240c1016；`cl83_driver_v4_1\`；`cl81_c2_resume\`；`cl83_1_c2_tools\`；`cl83_2_c2_tools\`，含 `evidence\deploy\attempt_01\`；`cl83_stage_b\`）；未决项。交付后停。v0.83.3 的阶段 B（deploy）与阶段 C（launch 加只读轮询）各自另批。
