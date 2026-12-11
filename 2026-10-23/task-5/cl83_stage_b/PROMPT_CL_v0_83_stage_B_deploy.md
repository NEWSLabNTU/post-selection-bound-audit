# 执行任务 CL v0.83 阶段 B：v4.1 部署（deploy 模式，一次 SSH；不启动）

状态：DRAFT_FOR_REVIEW。启动粘贴行：「批准 CL v0.83.2 阶段 B：deploy」——必须与 `cl83_2_c2_tools\run_c2_v4_1.py` 中的授权行逐字相同。用户的批准原文另存为批准附言并绑定；本提示与附言冲突处以附言为准。建议在一个新的本地会话中执行（与此前「CL v0.76.2 阶段 B 部署」同法）；阶段 C 另批。

依据（执行方先核全 SHA，任一不符即停，不 SSH）：
- `cl83_2_c2_tools\`：`REPORT.md` d77ed128c28d58e9f0ed38ccf9685a3c73040bd9978382808f9c86a871bf8cbc；`remote_c2_v4_1.py` 98b5b31dc78b7c80a648ed3ffd9d3bdec25520e511edc4a8de9892804e44d907；`run_c2_v4_1.py` 6940244a76497206ebbc9db1cc16314a4dd1bbd701cccd27b6a9955af0cd238c；`poll_c2.py` 543a7eb793450c89c6c57826b65354ed21c69e79167597482c7e1d540a6c0d21；`PROMPT_CL_v0_83_2_c2_tools_patch_local.md` a527f3de…；`APPROVAL_NOTE_CL_v0_83_2.md` 437fb9e6…。
- `cl83_1_c2_tools\`：`PROMPT_CL_v0_83_1_c2_tools_local.md` 70e83812…；`APPROVAL_NOTE_CL_v0_83_1.md` 1693fc8c…；`APPROVAL_NOTE_CL_v0_83_1_SUPP1.md` 4daae3a5…（进程扫描规则 1–5，继续有效）。
- `cl83_driver_v4_1\`：`serial_driver.py` 4ef75682…；`config\SERIAL_CONFIG_C2_v4_1_DRAFT.json` b8515647…；`PAYLOAD_MANIFEST_v4_1_DRAFT.json` 4e340c5c…；`ruling\RESUME_EXCEPTION_RULING_dev-v1.json` 790968ed…。
- 报告 §4.2 所列、按当前绑定文件算出的 deploy stdin SHA：8c8a0d224ecaaab9f101605d51d2fba891c8c6345640903d313d9119f131395f。

## 0. 边界
- 只做一次：在 `D:\Codex\2026-10-23\task-5` 下运行 `python -B cl83_2_c2_tools/run_c2_v4_1.py deploy "批准 CL v0.83.2 阶段 B：deploy"`。工具的远端脚本第一步执行 nvidia-smi；SSH 参数由工具给出（`-i`、`BatchMode=yes`、`StrictHostKeyChecking=yes`）。
- SSH 之前：本地重算 deploy 的 stdin SHA（用工具自身的 `build_payload` 与 `script_for`，不发任何连接），须等于上面的 8c8a0d22…；不符即停。
- 不运行 preflight、launch 或轮询；不另开 SSH；不改工具、配置、驱动、裁定记录与清单；不 sudo、不 kill、不向任何已有终端输入。
- 用户在批准时确认已完成会前准备：本账号其他 SSH 登录已退出，tmux 与空闲 shell 已处理（不在项目目录下、不用项目 Python 环境），没有其他作业在用项目目录。工具不会处理这些进程；扫描若仍发现，按设计停止并列出 PID 与命中项。
- 无论结果如何，一次调用后即停止并报告，不重试：
  - 退出码 3：部署前判据被拒，什么都没写——报告全部原文后停；是否重试由用户另批（带次数的授权行）。
  - 退出码 4：写入失败，现场保留——不删除、不补传，报告后停。
  - 退出码 5：已部署，但部署后判据不全——报告后停。
  - 退出码 0：已部署且全部判据成立——报告后停，不启动。
  - 退出码 255、本地超时、输出缺终态或无法判定——报告后停，不当作「从未连上」，不重跑。

## 1. 交付
`cl83_stage_b\STAGE_B_REPORT.md`：
- 提示、附言与实际运行的绑定关系；SSH 前重算的 stdin SHA；实际命令行、起止时刻、退出码。
- 部署前 6 项判据原文；若已部署：14 个文件与配置的 SHA 与 mode、`deploy_verified` 原文、35 项判据全表（每项成立 / 不成立与细节）。
- 进程扫描全文（每次扫描）：`own_session_confirmation`；`user_manager_companion` 的全部 `checks`、`failed`、父进程信息（exe、cmdline、PPID、start_ticks、cgroup、不可读项）、子进程 cgroup、与 10/24 身份的对照；`unreadable_same_account`、`project_processes`、`references`、`blind_spots_other_users`、`exited_during_scan`、账本守护进程识别结果。
- 账本 RPC status 摘要、dev-v1 残留树（记录值与实测值分列）、控制目录与期望状态的差异、四闸读数、`start_problems` 的问题与 evidence、各段耗时。
- 证据目录 `cl83_2_c2_tools\evidence\deploy\attempt_01\` 中全部文件的 SHA。
交付后停。阶段 C（launch 与只读轮询）另批。
