# 执行任务 CL v0.83.4 只读预检（preflight 模式，一次 SSH；不部署、不启动）

状态：DRAFT_FOR_REVIEW。启动粘贴行：「批准 CL v0.83.4 只读预检：preflight」——必须与 `cl83_4_c2_tools\run_c2_v4_1.py` 中的授权行逐字相同。用户的批准原文另存为批准附言并绑定；本提示与附言冲突处以附言为准。建议在一个新的本地会话中执行。阶段 C（launch）另批，且 launch 会重新检查全部判据，不复用本次结论。

当前登记状态（用户 23:26 定性）：代码与配置已部署并核验，启动预检未通过，C-2 尚未启动。本次 preflight 的作用是在 v0.83.4 判据下重新观测服务器当前状态。

依据（执行方先核全 SHA，任一不符即停，不 SSH）：
- `cl83_4_c2_tools\`：`REPORT.md` 37d7f214c5b7d99e31be7d002c8bbd27eb14e30e63a9cde2d1d588282896abca；`remote_c2_v4_1.py` f5b7dc5f3660a08d0b71839d8bb6fed42387ed2d38b6a00860c14ced719f8b5f；`run_c2_v4_1.py` fd62e9aba6fd92d8b70eba86043442e02d120fbadf80fcc06c95c72da0208e7c；`poll_c2.py` 543a7eb793450c89c6c57826b65354ed21c69e79167597482c7e1d540a6c0d21；`PROMPT_CL_v0_83_4_c2_tools_patch_local.md` 36e515f631232d6c2830efa4b782cf1428be811cf05b7d61bd6743e76a94059e；`APPROVAL_NOTE_CL_v0_83_4.md` 3d07b2147dceb6acb920419aa48a150896d0bbfec4b52183b70ad9daf4ad69ba。
- `cl83_3_stage_b\`：`STAGE_B_REPORT.md` c22a1792e8357546d5f2e47087ee5f26672dbb98b4964ae8610900bd85a77039；`APPROVAL_NOTE_CL_v0_83_3_stage_B.md` 6ba7c266e76798786cc76f7cff93f57f988151907316e0b17ac354b7a0f4a0f3（其中会前确认方式、VPN 一项的分量与「不处理任何进程」等执行要求，对本次同样适用）。
- 出处文件 `cl81_c2_resume\SERIAL_CONFIG_C2_DRAFT.json` 3dd2951a84c232734089dbebca2e3cf3191df9198894a6a68e730009ed536a02；配置 `cl83_driver_v4_1\config\SERIAL_CONFIG_C2_v4_1_DRAFT.json` b8515647266b414ea9187e349760f9d7c1661baf90eb123cac81ebe6e58c451f。两段旧历史的登记值以 runner 中的 `PRIOR_ATTEMPT`、`V833_ATTEMPT` 为准。
- `cl83_4_c2_tools\REPORT.md` §4.2 所列、按当前绑定文件算出的 preflight stdin SHA：cfa5b97a7206000c67ff53c1a24526042a47f56ee5d77ea6bca8ef65b27c9839（99,736 B）。

## 0. 边界
- 只做一次：在 `D:\Codex\2026-10-23\task-5\cl83_4_c2_tools` 下运行 `python -B run_c2_v4_1.py preflight "批准 CL v0.83.4 只读预检：preflight"`。runner 在 SSH 之前依次做出处核验（D-q）、两段历史核验（D-r）与本版本闸门；远端脚本第一步执行 nvidia-smi；SSH 参数由工具给出（`-i`、`BatchMode=yes`、`StrictHostKeyChecking=yes`）。
- SSH 之前：本地重算 preflight 的 stdin SHA（用工具自身的 `build_payload` 与 `script_for`，不发任何连接），须等于上面的 cfa5b97a…9839；不符即停。确认 `cl83_4_c2_tools\evidence\` 下尚无 `preflight\`、`launch\` 尝试目录；若已存在，停止并报告，不推断。
- SSH 前的会前确认（同 v0.83.3 阶段 B 附言的审查方附注）：完成上述核验后，只读列出本机与服务器连接相关的进程（不联网、不动进程），交用户，并请用户在本会话中确认其他 SSH / 项目会话、tmux 与空闲 shell 已处理、VPN 可用；得到明确确认才运行，否则停在 SSH 前报告。
- 不运行 deploy 或 launch，不轮询，不另开 SSH；不改工具、配置、驱动、裁定记录、清单、任何旧证据与服务器文件；不 sudo、不 kill、不向任何已有终端输入。
- 无论结果如何，一次调用后即停止并报告，不重跑：
  - runner 在 SSH 前拒绝（出处、历史或闸门）：报告拒绝原文后停。
  - 退出码 0：35 项判据全部成立——报告后停，不启动。
  - 退出码 3：判据不全——报告全部原文后停。
  - 退出码 255、本地超时、输出缺终态或无法判定——报告后停，不当作「从未连上」。
- 措辞：只写本次观测到的结果。preflight 全部成立只说明这次观测时成立，不代替 launch 时的重新检查；不写「服务器、数据都没有问题」之类超出观测的结论。

## 1. 交付
`cl83_4_preflight\PREFLIGHT_REPORT.md`：
- 提示、附言与实际运行的绑定关系；SSH 前重算的 stdin SHA；会前确认的进程列表与用户确认原话；runner 写入 `PAYLOAD.json` 的 `provenance_check`、`prior_version_check`、`v0833_history_check`、`history_state`；实际命令行、起止时刻、退出码。
- 35 项判据全表（每项成立 / 不成立与细节）；`bound_files`：168 项服务器绑定的逐项结果、`non_absolute` 列表、出处项记录（`looked_up_on_server: false`）。
- 进程扫描全文（每次扫描）：`own_session_confirmation`；`user_manager_companion` 的全部 14 项 `checks`、`failed`、父进程原始 exe、`exe_form`、`exe_stat` 或 `exe_stat_error`；`unreadable_same_account`、`project_processes`、`references`、`blind_spots_other_users`、`exited_during_scan`、账本守护进程识别结果。
- 账本 RPC status 摘要、dev-v1 残留树（记录值与实测值分列；注明是 stat 遍历）、控制目录与期望状态的差异、四闸读数、`start_problems` 的问题与 evidence、各段耗时；与 v0.83.3 阶段 B 观测相比有变化的项单独列出。
- 证据目录 `cl83_4_c2_tools\evidence\preflight\attempt_01\` 中全部文件的 SHA；`cl83_2_c2_tools\evidence\`、`cl83_3_c2_tools\evidence\` 运行前后未变的核对。
交付后停。阶段 C（launch 与只读轮询）另批。
