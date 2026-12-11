# 执行任务 CL v0.83.3 阶段 B：v4.1 部署（deploy 模式，一次 SSH；累计第 2 次 deploy 尝试；不启动）

状态：DRAFT_FOR_REVIEW。启动粘贴行：「批准 CL v0.83.3 阶段 B：deploy」——必须与 `cl83_3_c2_tools\run_c2_v4_1.py` 中的授权行逐字相同。用户的批准原文另存为批准附言并绑定；本提示与附言冲突处以附言为准。建议在一个新的本地会话中执行；阶段 C 另批。v0.83.2 已停用，它的任何授权行（含「第 2 次」）都不使用。

依据（执行方先核全 SHA，任一不符即停，不 SSH）：
- `cl83_3_c2_tools\`：`REPORT.md` 76e78c94f6bba6d3d69e3550b89afb8279340f436aff6988bb236770ac548dc9；`remote_c2_v4_1.py` a74baa8d86fcb4ab26342bb363eb1346246f4c7d2e921e7da98ef5dc66333dda；`run_c2_v4_1.py` fd78d1d8f92e4bb28f0f721fa54e6044a66bbeb8157b010629f4c5229137b5a8；`poll_c2.py` 543a7eb793450c89c6c57826b65354ed21c69e79167597482c7e1d540a6c0d21；`PROMPT_CL_v0_83_3_c2_tools_patch_local.md` 78dc6b2772dfd6fc991b4a1649ba715750a259f4a9f4059c60bd22102f30d4f1；`APPROVAL_NOTE_CL_v0_83_3.md` b5b25c960935cf77cca5e2dc3da83007b847d42fed16f2ab0ed85e5453fcffc3。
- `cl83_stage_b\`（第 1 次 deploy，v0.83.2）：`PROMPT_CL_v0_83_stage_B_deploy.md` 29c20e0c26a8a74fe808f130097ee3a018a677578f662b2545ded34dbbe0ccb2；`APPROVAL_NOTE_CL_v0_83_stage_B.md` 770191ec4761ef00e0dfabee08a0251bc61a85170f33eceb7d0151411fb74a90；`STAGE_B_REPORT.md` 01a31cd619d2b0da970f870c631c9884c0ac7e2543c6cce35e53e84a6e6b903d。其提示与附言中的执行要求（全 SHA、只调用一次、不处理进程、结果不明不重试、「未进入写入」须由完整日志证明、部署前即停则后续标「未运行」）对本次同样适用。
- `cl83_1_c2_tools\`：`PROMPT_CL_v0_83_1_c2_tools_local.md` 70e838128f257b9d3923a38425050da5db1e48aa25f1e0eaf48a2cc132716d8e；`APPROVAL_NOTE_CL_v0_83_1.md` 1693fc8c53a4992c447770ef778506857b117bf669998a62e1ec1e971f700b38；`APPROVAL_NOTE_CL_v0_83_1_SUPP1.md` 4daae3a5f78a882b8bbfe134db3e469f28377b3e44712a6576c7f0f652fc0ae4。`cl83_2_c2_tools\APPROVAL_NOTE_CL_v0_83_2.md` 437fb9e66d52283f81d34d80fcd22c5a9fee53b87e13344fa89c3f430347902e。
- `cl83_driver_v4_1\`：`serial_driver.py` 4ef75682df94664a36b240d25438eba19868f3da462b02ad60da1b2997d4fd70；`config\SERIAL_CONFIG_C2_v4_1_DRAFT.json` b8515647266b414ea9187e349760f9d7c1661baf90eb123cac81ebe6e58c451f；`PAYLOAD_MANIFEST_v4_1_DRAFT.json` 4e340c5c3054299192ab6f12d4dc059add9c1387ae8a56e6f38562283ca6ca79；`ruling\RESUME_EXCEPTION_RULING_dev-v1.json` 790968edfb041654115b2aabc2b6454abe0a433ecac21092aa5b7db2ced12d87。
- `cl83_3_c2_tools\REPORT.md` §4.2 所列、按当前绑定文件算出的 deploy stdin SHA：6e750e276177bf2b1c30f9bd83ba192324282aaec28cfbfb05927a6948de524e（776,783 B）。

## 0. 边界
- 只做一次：在 `D:\Codex\2026-10-23\task-5` 下运行 `python -B cl83_3_c2_tools/run_c2_v4_1.py deploy "批准 CL v0.83.3 阶段 B：deploy"`。runner 在 SSH 之前先只读核对 v0.83.2 的尝试历史（D-l），再走本版本闸门；远端脚本第一步执行 nvidia-smi；SSH 参数由工具给出（`-i`、`BatchMode=yes`、`StrictHostKeyChecking=yes`）。
- SSH 之前：本地重算 deploy 的 stdin SHA（用工具自身的 `build_payload` 与 `script_for`，不发任何连接），须等于上面的 6e750e27…524e；不符即停。确认 `cl83_3_c2_tools\evidence\deploy\` 不存在（本次为 v0.83.3 的第 1 次、累计第 2 次）；若已存在，停止并报告，不推断。
- 不运行 preflight、launch 或轮询；不另开 SSH；不改工具、配置、驱动、裁定记录、清单与任何旧证据；不 sudo、不 kill、不向任何已有终端输入；不重启或 reexec user manager。
- 用户在批准时确认会前准备：本机没有连接服务器的窗口，本账号其他 SSH 登录、tmux 与空闲 shell 已处理。工具不处理这些进程；扫描若发现，按设计停止并列出 PID 与命中项。
- 无论结果如何，一次调用后即停止并报告，不重试：
  - runner 因 v0.83.2 历史核对或本版本闸门拒绝（未 SSH）：报告拒绝原文后停。
  - 退出码 3：部署前判据被拒——报告全部原文后停；是否在 v0.83.3 内重试由用户另批（带次数的 v0.83.3 授权行）。
  - 退出码 4：写入失败，现场保留——不删除、不补传，报告后停。
  - 退出码 5：已部署，但部署后判据不全——报告后停。
  - 退出码 0：已部署且全部判据成立——报告后停，不启动。
  - 退出码 255、本地超时、输出缺终态或无法判定——报告后停，不当作「从未连上」，不重跑。
- 「未进入写入」只能在完整日志证明部署前拒绝时写（首行 nvidia_smi、末行 done、`deployed=false`、无写分支事件，并经工具自身 `deploy_attempt_problems` 复核），不能只凭退出码 3。部署前即停时，后续未执行项标「未运行」，不为补报告再连服务器。部署前检查通过不等于全量预检通过；只有部署后的全部判据逐项成立，才能写「部署后判据全部成立」。

## 1. 交付
`cl83_3_stage_b\STAGE_B_REPORT.md`：
- 提示、附言与实际运行的绑定关系；SSH 前重算的 stdin SHA；runner 记录的 `prior_version_check`（问题列表、所用 judge、旧 stdin SHA）与 `deploy_attempt_over_versions` / `over_versions_note`；实际命令行、起止时刻、退出码。
- 部署前 6 项判据原文；若已部署：14 个文件与配置的 SHA 与 mode、`deploy_verified` 原文、35 项判据全表（每项成立 / 不成立与细节）。
- 进程扫描全文（每次扫描）：`own_session_confirmation`；`user_manager_companion` 的全部 14 项 `checks`、`failed`、父进程信息（原始 exe 字符串、`exe_form`、`exe_stat` 六个字段或 `exe_stat_error`、cmdline、PPID、start_ticks、cgroup、不可读项）、子进程 cgroup、与 10/24 身份的对照；`unreadable_same_account`、`project_processes`、`references`、`blind_spots_other_users`、`exited_during_scan`、账本守护进程识别结果。
- 账本 RPC status 摘要、dev-v1 残留树（记录值与实测值分列）、控制目录与期望状态的差异、四闸读数、`start_problems` 的问题与 evidence、各段耗时。
- 证据目录 `cl83_3_c2_tools\evidence\deploy\attempt_01\` 中全部文件的 SHA；`cl83_2_c2_tools\evidence\` 运行前后未变的核对。
交付后停。阶段 C（launch 与只读轮询）另批。
