# 执行任务 CL v0.83.4 阶段 C：C-2 启动（launch 模式，一次 SSH，三个版本合计只此一次）与只读轮询

状态：DRAFT_FOR_REVIEW。启动粘贴行：「批准 CL v0.83.4 阶段 C：launch」——必须与 `cl83_4_c2_tools\run_c2_v4_1.py` 中的授权行逐字相同。用户的批准原文另存为批准附言并绑定；本提示与附言冲突处以附言为准。建议在一个新的本地会话中执行，该会话在整个轮询期间保持存在。

当前登记状态：代码与配置已部署并核验（v0.83.3 阶段 B）；v0.83.4 只读预检于 2026-10-30 08:10–08:38（服务器时钟）观测时 35 项判据全部成立；C-2 尚未启动。launch 会重新检查全部 35 项判据，不复用预检结论。

依据（执行方先核全 SHA，任一不符即停，不 SSH）：
- `cl83_4_c2_tools\`：`REPORT.md` 37d7f214c5b7d99e31be7d002c8bbd27eb14e30e63a9cde2d1d588282896abca；`remote_c2_v4_1.py` f5b7dc5f3660a08d0b71839d8bb6fed42387ed2d38b6a00860c14ced719f8b5f；`run_c2_v4_1.py` fd62e9aba6fd92d8b70eba86043442e02d120fbadf80fcc06c95c72da0208e7c；`poll_c2.py` 543a7eb793450c89c6c57826b65354ed21c69e79167597482c7e1d540a6c0d21；`APPROVAL_NOTE_CL_v0_83_4.md` 3d07b2147dceb6acb920419aa48a150896d0bbfec4b52183b70ad9daf4ad69ba。
- `cl83_4_preflight\`：`PROMPT_CL_v0_83_4_preflight.md` 95bc2a8a486027d28c665cac414985623430d766ca652125b524e1bfdb5932c8；`APPROVAL_NOTE_CL_v0_83_4_preflight.md` 7b684d8cda700d0d7aa7ced223b222e0c6c166d9ba19fec8faa09047df99a94b；`PREFLIGHT_REPORT.md` 3637b805697602b44c91c639b7c784440d7c8cb988adb8700bb27bd01f2c5c27。预检附言中的会前确认方式继续适用。
- `cl83_4_c2_tools\evidence\preflight\attempt_01\`：`stdout.jsonl` 40fd17581f75829bfbc6319217e1b187e28fb75721d94f209f77f06cccbdd69c；`attempt.json` 9337713ca617a9370c1f9fe42f419cbcfc4d73a5a6572a91461ab335841dfc5b。
- 驱动与配置（服务器上已部署，本地原件不改）：`cl83_driver_v4_1\serial_driver.py` 4ef75682df94664a36b240d25438eba19868f3da462b02ad60da1b2997d4fd70；`cl83_driver_v4_1\config\SERIAL_CONFIG_C2_v4_1_DRAFT.json` b8515647266b414ea9187e349760f9d7c1661baf90eb123cac81ebe6e58c451f。
- 轮询基线：`cl75_driver_v4\stage_c\evidence\receipt_reads\progress.jsonl.server` 074964ee202192bac5ab7e54b964793cbbdf4e1b7b2f2b250930880c276f72f0，13 行（第 9–20 批 batch_end 与 dev-v1）；预检观测中服务器上 `progress.jsonl` 的 SHA 与此相同（stdout 第 6 行 control_listing）。
- `cl83_4_c2_tools\REPORT.md` §4.2 所列、按当前绑定文件算出的 launch stdin SHA：6da702c877ad9228d37b1342de5508c36cc65ea7d085d027c4e76e1f572ed154（99,732 B）。

## 0. 边界
- launch 只做一次，三个版本（v0.83.2、v0.83.3、v0.83.4）合计只此一次：在 `D:\Codex\2026-10-23\task-5\cl83_4_c2_tools` 下运行 `python -B run_c2_v4_1.py launch "批准 CL v0.83.4 阶段 C：launch"`。runner 在 SSH 之前依次做出处核验、两段历史核验与本版本闸门；远端脚本第一步执行 nvidia-smi，随后重新观测全部 35 项判据；任一不成立即不启动（退出码 3）；全部成立时调用驱动恰好一次，参数固定 `launch <config> b8515647… train-s02-batch-0002 train-s02-batch-0001`（退出码 0 = 已启动，5 = 启动命令失败）。
- SSH 之前：本地重算 launch 的 stdin SHA（用工具自身的 `build_payload` 与 `script_for`，不发任何连接），须等于上面的 6da702c8…d154；不符即停。确认 `cl83_4_c2_tools\evidence\launch\` 不存在，`cl83_2_c2_tools\evidence\`、`cl83_3_c2_tools\evidence\` 下没有 `launch\`；任一存在即停止并报告，不推断。
- SSH 前的会前确认（同预检）：完成上述核验后，只读列出本机与服务器连接相关的进程与 VPN 状态（不联网、不动进程），交用户，并请用户在本会话中确认 (a) 其他 SSH / 项目会话、tmux 与空闲 shell 已处理，(b) VPN 当前可用；得到明确确认才运行，否则停在 SSH 前报告。整个轮询期间 VPN 与本机须保持可用；若中途断开，轮询会在该次只读 SSH 失败后按其规则停止，不重试。
- 不运行 deploy 或 preflight；不改工具、配置、驱动、裁定记录、清单、任何旧证据与服务器文件；不 sudo、不 kill、不向任何已有终端输入、不向驱动发送任何信号；轮询只读取，不写入服务器。
- launch 这一次 SSH 的结果，无论如何，先交付启动报告（§1 第一份）再继续或停止，不重试：
  - runner 在 SSH 前拒绝：报告拒绝原文后停。
  - 退出码 3（判据不全，未启动）：报告全部原文后停；launch 的一次性已用掉，后续由用户另行裁定。
  - 退出码 5（启动命令失败）：报告 `launch_command` / `launch_failed` 原文后停，不重跑。
  - 退出码 255、本地超时、输出缺终态或无法判定：报告后停，不当作「从未连上」，不重跑；是否已启动须另批一次只读核查（v0.83.4 的 preflight 模式在 launch 尝试之后仍可运行，其进程判据会列出驱动进程）。
  - 退出码 0（`driver_started`）：进入轮询。
- 轮询（只读）：在同一目录下运行 `python -B poll_c2.py 1800 6 13`（每 1800 s 一次只读 SSH；6 h 上限；基线 13 行）。每次轮询退出时：
  - 因 `progress.jsonl` 新增一行退出：报告该批的 `batch_end` 行与 BATCH_RECEIPT 的 measured / status / ledger_state 原文。若该批 COMMITTED 且驱动仍存活，以基线加 1 再次运行轮询（14、15、16、17），直至第 1 批结束；任一批不是 COMMITTED（CLOSED_RESIDUAL、HELD、FAILED 或其他），报告后停，不再轮询、不干预驱动。
  - 因驱动不存在退出：报告最后一次观测（进度、日志尾部、stderr、账本 status）后停。
  - 因 6 h 上限退出（期间无新行）：报告后停，不自动续跑；是否继续轮询由用户另批。
  - 轮询本身的 SSH 失败（255、超时）：报告后停，不重试。
- 第一次轮询的结果（启动后约 30 min）单独立即报告：驱动自身的启动检查是否通过、第 2 批是否已开始（账本中本次 token 是否 ACTIVE、产品目录是否出现）。

## 1. 交付
两份报告，都放在 `cl83_4_stage_c\`：
- `STAGE_C_LAUNCH_REPORT.md`（launch 这一次 SSH 结束后立即交付，无论退出码）：提示、附言与实际运行的绑定关系；SSH 前重算的 stdin SHA；会前确认的进程列表与用户确认原话；runner 写入 `PAYLOAD.json` 的 `provenance_check`、`prior_version_check`、`v0833_history_check`、`history_state`、`launch_attempt_over_versions`；实际命令行、起止时刻、退出码；35 项判据全表；`bound_files` 168 项结果与出处项记录；进程扫描全文（每次扫描，含 `user_manager_companion` 全部 14 项与父进程 exe、`exe_form`、`exe_stat`）；账本 RPC status 摘要、dev-v1 残留树（记录值与实测值分列）、控制目录差异、四闸读数、`start_problems`；`launch_command`、`driver_started`（pid、start_ticks、ppid_is_1、own_session、cmdline、logs、log_heads、control_listing）与 `loginctl_after` 原文；与预检观测相比有变化的项；证据目录 `cl83_4_c2_tools\evidence\launch\attempt_01\` 全部文件的 SHA；两个旧证据目录运行前后未变的核对。
- `STAGE_C_RUN_REPORT.md`（轮询结束后交付；期间每次轮询退出都在会话中先报一次）：每次轮询的时刻、退出原因、驱动存活状态；每批的 `batch_end` 行、BATCH_RECEIPT 的 measured / status / verification_status / ledger_state 原文、产品目录清单；账本 status 中本次各 token 的状态变化；驱动日志非心跳尾部与 stderr 大小；dev-v1 残留目录每次观测未变；`evidence\polls\poll_NNN.json` 全部文件的 SHA；停止原因。
- 措辞：只写观测到的结果。各批 COMMITTED 以 BATCH_RECEIPT 与账本 status 为准；不写「C-2 完成」以外的推论，训练集冻结另行审查。
交付后停。
