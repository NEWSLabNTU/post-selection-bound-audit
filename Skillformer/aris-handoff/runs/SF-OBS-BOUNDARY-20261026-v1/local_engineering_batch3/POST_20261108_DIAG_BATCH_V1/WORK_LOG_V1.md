# 诊断批次部署链：工作进度（持续更新）

## 已完成初版（尚未测试，尚未复审）

- `formal_training_run_v15.py`：由 `POST_20261108_STABILIZED_DEPLOY_V1/formal_training_run_v14.py` 打补丁生成，补丁脚本在 scratchpad 的 `run15patch.py`。改动：
  - 换用 trainer v6；
  - 请求带 `diagnostic` 块时创建记录器，键为 `DIAGNOSTIC_KEYS`；
  - 无论成功还是失败都关闭记录器；
  - provenance 的 `result.diagnostic_files` 写入诊断文件的字节数与 SHA。
- `formal_training_boundary_v15.py`：只改了 `TRAINING_FILES`（v15 闭包：run v15、native v4、trainer v6、recorder v1）。
- `formal_diag_calibration_run_v1.py`：诊断闸门。
  - 用途 `A4_stabilization_diagnostic_batch`，`calibration_stage="diagnostic"`；
  - B/L/Q 与 lr 绑定；种子 1001–1003；两个主臂；updates 19,200；
  - `a4_designated` 当且仅当 seed 1001；
  - `diagnostic` 块的数值固定为 100 / 100.0 / 10 / 960；cap 不小于 1 MiB。
- `a4_remote_stage_v17.py`：stage `diag_batch`，有两种模式。
  - `batch` 调度器：先对全部 18 条做闸门检查（`check_batch`）；再按准入条件启动子进程，准入条件是空闲显存减去在跑运行尚未分配的上限部分；最多 3 条并行；启动前因显存被拒的条目可以重新准入，最多 `max_admissions` 次；按进程组结束超时的子进程（只限我方）；状态写入 `batch_state.json` 和 `batch_result.json`。
  - `run-one`：单条路径，GPU 证据写入 `gpu_checks_a<k>`。
  - REVIEWED 中有 6 个占位符 `@...`，由 bundle 构建器填入已复审文件的 SHA。

## 还要做

1. supervisor v14：
   - 命令改为 stage v17 的 batch 模式；
   - 按条处理的 `finish_stage`；
   - 回传内容：gzip 压缩后 base64 编码的 steps/diagnostics 文件、前缀曲线、失败记录、日志和 provenance；不含 checkpoint 和快照；
   - 进入 RUNNING 状态的判定改为看 `batch_state.json`。
2. remote v8、accept v14、training_accept v9：按条验收。
3. 本地 common/gate/runner v23：新增 `diag_batch` 的 stage、入口和上限。
4. bundle 构建器与计划草案：
   - 18 份训练请求和 policy；
   - 共享的 freeze、parents、contract、prereg、old_assets；
   - 批次规格，含 plan pin、predecessor、`max_parallel` 3、`poll_seconds` 60、`max_admissions` 5、显存上限 8,192、每条 3 h、整批 40 h。
5. 执行驱动 v13 及其绑定。
6. 测试：调度器单元测试（假子进程），worker 到 acceptance 的端到端测试，用真实入口走一遍。
7. 服务器上的 sanity 小批次。
8. 送 Codex 复审。

## 已知要在自查时核对的点

- `run_scope` 要求 `attempt_id` 以 `run_id` 结尾，构建器要遵守这个约定。
- 调度器对每条运行都调用 `validate_plan`，即每次都重新 pin 计划，开销不大。
- `preexec_fn` 与 `start_new_session` 同时使用。
- 子进程的截止时间以 Unix 时间传递，在子进程内换算回 monotonic。

## 链路定位补充（2026-11-08 晚；原标题误写为 11-09 凌晨，已更正）

- detached 路径的远端模块：
  - `a4_detached_remote_v14.py`（349 行，负责 launch 与 readback 的远端部分）；
  - `a4_detached_supervisor_v13.py`（watchdog 加上 supervise，supervise 调 stage v16）；
  - `a4_detached_supervisor_scan_v1.py`；
  - `a4_detached_process_v3.py`；
  - `stabilization_artifacts_v5.py`（其中 `HEADS={"raw","output_only"}`，launch 的 stage 必须在 `HEADS` 里，要扩展为 `diag_batch`）。
- 本地端：
  - `a4_detached_accept_v13.py`（316 行）；
  - `a4_detached_training_accept_v8.py`（92 行）；
  - `a4_action_common_v20.py`（606 行，含 TASKS、READBACKS 映射，以及 `MAX_TASK_OUTPUT_BYTES`、`WIRE_CAP`）、gate v20、runner v20。
- 设计调整：supervisor 的 `result.json` 只写批次摘要，即每条的终态和文件哈希，不嵌入内容。逐条证据由一次 readback 读取，加 gzip 压缩、限定范围；readback 端要升到 remote v15 和 accept v14、v9。
- `a4_action_remote_v7` 是旧的同步路径（stage v6），detached 批次不用它。

## 进度（2026-11-08 晚，续；原标题误写为 11-09 凌晨，已更正）

- `a4_remote_stage_v17.py`：子进程改为在同一会话内各建进程组（`child_setup`：`setpgid` 加 `nice 10`），这样 supervisor 按 marker 核查进程时仍能看到它们。
- `a4_detached_supervisor_v14.py`（由 `sup14patch.py` 生成）：
  - `diag_batch` 时运行 stage v17 的 batch 模式；
  - 出现 `batch/batch_state.json` 即记为 RUNNING，此时 `startup=None`；
  - `finish_batch` 按条分类终态，结果只含每个文件的大小和 SHA（`file_pin`）。
- `stabilization_artifacts_v6.py`（由 `art6patch.py` 生成）：
  - 新增 `trainer6=True` 模式；
  - 训练器写出的失败记录必须恰为 v5 键加 `V6_KEYS`；
  - 新增 `step0_evaluation` 阶段；
  - run 层写出的失败记录仍必须恰为 v5 键。
- `a4_detached_remote_v15.py`（由 `rem15patch.py` 生成，之后手工改过）：
  - launch 时有 37 个控制文件，确认信号是 RUNNING；
  - readback 时按条回传 gzip 压缩的证据，每个文件都要和 supervisor 的 pin 一致；
  - provenance 改为回传摘要（`provenance_summary`，record_ids 换成每个角色的 count 和 SHA），并绑定完整文件的大小和 SHA。
- **trainer v6 第 4 版**（`POST_20261108_RAW_STAB_DIAG_V1`，第三次复审时的版本保留在 `REVIEWED_ATTEMPT3_FILES/`）：
  - 每步记录不再带 32 个 record_id，只保留下标；
  - step0 那一行写入 D0 record_ids 的 count 和 SHA（对 `json.dumps` 紧凑格式求 SHA）；
  - 失败现场仍然保留 record_id。
  - 这处改动必须写进下一次复审包，并交代清楚原因：原先每条运行的步骤日志约 48 MB。
- **尺寸估算：**
  - provenance 每份约 9.4 MB，gzip 后 5.2 MB，所以批次 readback 不回传完整 provenance；
  - 每条运行回传约 4 MB（gzip 后），18 条约 72 MB，base64 后约 96 MB；
  - 批次回传上限要单独定为约 192 MiB（`WIRE_CAP` 是 64 MiB，所以 common v23 要用自己的常量）。
- **本地落盘：** RETURNED 的路径要短（Windows 路径上限 260），run_id 不超过 9 个字符，例如 `braw1001`、`qout1003`，返回的文件名用扁平的短名。

## 服务器 sanity 第 1 轮与修复（2026-11-08 23:41–23:59）

- 第 1 轮 `s1108t2345`（探测 `sanity_20261108T2341`，CLEAR）：stage v17 batch 模式以 `batch output directory differs` 拒跑，退出码 2。原因是没有任何一方创建 `batch/` 目录，stage 却要求它已存在。没有子进程启动，没有训练，没有用 GPU。记录在 `SERVER_SANITY/s1108t2345/`。
- 修复（stage v17）：
  - batch 目录改由调度器自己创建：所有 run 过门之后才 `mkdir(exist_ok=False)`；`main` 要求父目录存在且该目录不存在，所以一个批次不会复用旧状态。
  - 子进程组收尾改为 `end_groups`：先向各组发 SIGTERM；用 `waitid(WNOWAIT)` 只观察、不回收组长，直到全部退出或共享宽限期结束；然后向各组发 SIGKILL；最后才回收组长。组长未回收前一直占着组号，所以发信号时组号不可能已被别的进程（包括同账号的另一主线）拿到。超时子进程宽限 10 s，批次截止 5 s（supervisor 只给调度器截止后 20 s）。
  - 批次截止时结束子进程后也写一次 `batch_state.json`，并补上最后一次 admission 的退出码和结束时间。
- 调度器测试 `test_stage17_scheduler_wsl_v1.py`（WSL，假子进程）6/6 通过，结果在 `TEST_STAGE17_SCHEDULER_RESULT_V1.txt`。覆盖：并行上限、训练前被拒后的重新准入、准入次数用完、开训后失败不重跑、超时子进程连同忽略 SIGTERM 的孙进程一起结束、子进程与调用者同会话但各自领组、批次截止前停止准入、截止时结束运行中的子进程（20 s 内）、组长本身忽略 SIGTERM、已存在的 batch 目录被拒。
- 反证：同一套测试对修复前的 stage 跑，忽略 SIGTERM 的孙进程存活（`[88] != []`），截止时 state 与 result 不一致；两项都失败，说明测试确实能抓到这两处缺陷。
- 第 2 轮 `s1108t2359`（探测 `sanity2_20261108T2358`，CLEAR；上一轮没有残留进程；GPU 约 11.6 GB 空闲）已启动。

## 2026-11-09 00:05–00:35（本地）

- 执行驱动 v13：由 `derive_executor_v13.py` 从已审的 v12 生成，15 处替换，每处必须恰好命中一次。改动：
  - 换成链 v23；
  - 三个批次动作；
  - CL107 白名单对三个动作都生效；
  - launch 不再要求探测时有空闲显存（由服务器端逐条准入）；
  - launch 的服务器到期时间取 18 条共用的授权到期时间；
  - 依据记录改为用户对诊断批次的原话决定（文件 `USER_DIAG_BATCH_DECISIONS_VERBATIM_V1.md` 待写）。
  - 已确认能正常导入。
- 冻结脚本 `freeze_stage17_closure_v1.py` 与 DRAFT builder `prepare_diag_batch_v1.py` 已写，未运行。
- 曾在 stage v17 里按"另一主线的其他任务出现时停下"加了停批检查。用户 00:25 澄清："我不是说可以共卡跑吗，底线是不kill掉另一主线的进程就行"。那句话是 Claude 写的选项说明，不是用户要求，所以检查已删除（还原到加检查前的文件）。澄清原话已记入 AMENDMENT_REQUEST.md。
- supervisor v14 `classify_run`：从未准入的 run 没有目录，`iterdir()` 会抛 FileNotFoundError，整批收尾因此失败（sanity 第 1 轮报告中的 classify_error 就是这个）。已修：没有目录的 run 必须是未启动类且没有文件，否则拒绝。测试 3/3 通过，结果在 `TEST_SUPERVISOR14_CLASSIFY_RESULT_V1.txt`。

## 2026-11-09 00:40–00:55（本地）用户重申底线

- 原话："我再重新重申一遍，后续所有的任务只要不kill另一主线的进程就行，这几天另一主线上只有一个进程。我们这边可以挤占资源，不kill就行。"已记入 AMENDMENT_REQUEST.md（"用户重申"一节）、`USER_DIAG_BATCH_DECISIONS_VERBATIM_V1.md` 和长期记忆。
- 绑定文件：`POST_20261108_CL107_COEXISTENCE/OTHER_MAINLINE_COEXISTENCE_DECISION_V3.json`（`82fded74…`，另一主线回复文件不变）。原话记录在同目录 `USER_NO_KILL_BOTTOM_LINE_VERBATIM_20261109_V1.md`。
- 执行驱动 v13 的推导改为 16 处替换：
  - 命令行包含 `/mnt/disk1/thsxw/unitraj_av2_v1` 的同账号进程一律视为另一主线，不使动作停下，也可以占着 GPU；
  - 不再使用 CL107 进程白名单文件；
  - 既不是我们的、又不在 ALLOWED 里、也不属于另一主线的进程，仍然在动作开始前停下，交给用户（可能是我们自己遗留的进程）。
- 用今晚的真实探测输出核对：CL107 共 7 行、10,228 MiB 被接受；加入一个另一主线的新 GPU 任务后仍被接受；加入一个我们自己的遗留进程（无论是否在 GPU 上）被拒绝。
- 保留空闲显存准入余量（上限 + 2,048 MiB）：另一主线因 OOM 崩溃就等于被我们打断，而这条余量只决定我们何时开新的一条，不会让任何人让出资源。

## 服务器 sanity 第 2 轮结果（`SERVER_SANITY/s1108t2359/`，服务器时间 15:56–16:21 UTC）

- 调度器正常退出（exit 0，stderr 为空），机制部分都按设计工作：
  - braw1001 15:56:19 准入（空闲 11,926 MiB ≥ 10,240）。之后的检查都是 WAIT：braw 正在加载数据、还没分配显存，按 8,192 MiB 预留计算，剩余不够。
  - 16:06:21 别人释放显存，空闲达到 21,844 MiB，lraw1001 准入。同时跑 2 条，第 3 条按预留等待。
  - braw1001 与 lraw1001 都在 900 s（sanity 时限）到点时被 bounded worker 结束，stderr："extraction time budget exceeded; child terminated"，exit 2，状态 CHILD_FAILED。两条都只有 `gpu_checks_a1/startup.json`，没有 post_load，说明数据加载 900 s 内没有完成。
  - qraw1001、qout1001 在批次截止前剩余时间不足一条的时限时，按规则记为 NOT_STARTED_DEADLINE，从未准入。
- harness 报告里两条未准入的 run 出现 `classify_error`（FileNotFoundError）。这正是今晚已修的 supervisor v14 `classify_run` 缺陷，上传的是修复前的版本。
- 15:56 到 16:21 期间，探测看到我们的 worker 处于 `D` 状态（等磁盘），CL107 的 4 个数据 worker 也都是 `D`。对比：11-08 早上 GPU 和磁盘空闲时，同一步骤（startup 到 post_load）只用了 2.5 分钟。
- 结论：链路机制正常；共卡期间读盘被严重挤压，每条加载 D0/V0 超过 15 分钟，具体多久未测出。正式批次每条 3 h 的时限、批次总时长，都要按实测重新确定。
- 数据规模（manifest）：D0 60,830 条记录、174 个父日志；V0 78,437 条、133 个父日志，每个父日志有多个数组文件。加载时会逐个读完并核对 SHA，训练时再按 mmap 随机读取。
- 下一步：只读 IO 实测 `run_server_io_probe_v1.py`（探测 `io_20261109T0028`，CLEAR），测 du、内存与页缓存、df、diskstats，以及两遍"读完并核对 SHA"的计时。

## 2026-11-09 00:40–01:00（本地）通宵授权、IO 实测、sanity 第 3 轮、测试移到服务器

- 用户通宵授权、预先回答、VPN 重连许可，原话见 `USER_OVERNIGHT_DELEGATION_VERBATIM_20261109_V1.md`，也已记入修订申请。common v23：`MAX_BATCH_SECONDS` 改为 72 h，新增 `MAX_RUN_SECONDS` 6 h，并在导入时检查。
- 只读 IO 实测 `SERVER_SANITY/io_t0029`（00:29 起）：第一遍"读完并核对 SHA"跑了 29 分钟仍在 D0 里，预计到 2,400 s 超时也做不完第二遍。共卡期间读盘极慢，这本身就是结论。
- sanity 第 3 轮 `s1109t0049`：后台分离运行，2 条（lraw1001、qout1001），每条 3,600 s，探测 `sanity3_20261109T0048`。另外两位同学的显存已释放，两条同时准入，都在加载数据（`D` 状态）。
- 闭包冻结：`FREEZE_RECORDS/`，六个占位符已填入实际 SHA，stage SHA `15f10d3d…`。
- 试做 DRAFTS_T1/T2、BINDINGS_T2：链自己的计划校验全部通过（含 18 条的完整 task_config）。T1 因链文件改动后 chain SHA 不符被拒，说明这项校验在起作用。
- 服务器实走工具 `server_walk_v1.py`、`walk_patch_v1.py`、`walk_gate_v1.py`：用测试入口名 `a4_diagt_*`、每条 60 s 时限，在策略副本上让真实执行驱动、gate、runner 和服务器端代码走完 upload → launch → readback。本地准备已通过（`test-evidence/walk_w0047/`）。执行驱动在服务器上有我们自己的测试进程时会拒绝动作（这是正确行为），所以要等 sanity 第 3 轮和 IO 实测结束后再走。
- 用户 00:58 原话："不要用本机来跑测试，这样子电脑散热会很大声，吵到我睡觉，测试请全部移步到服务器上面！"本机的 trainer 测试立即停掉，`POST_20261108_RAW_STAB_DIAG_V1/TEST_RESULT_V4.txt` 是被中断的不完整输出，作废但保留。之后所有测试都在服务器上跑：`run_server_tests_v1.py`（只传代码，镜像项目相对路径，nice 10）。trainer、scheduler、classify 三套已在服务器上启动（探测 `tests_20261109T0057`，CLEAR）。
- IO 实测结果（`SERVER_SANITY/io_t0029`，在 2,400 s 时超时，exit 124）：
  - 数据量：D0 10.4 GB（2,964 个文件），V0 13.4 GB（2,267 个文件），合计约 24 GB；
  - 内存：63 GB，可用 42.8 GB，页缓存 41 GB；
  - 磁盘：/mnt/disk1 共 15.9 TB，剩余 6.7 TB，存储不是问题。
  - 共卡期间（CL107 的数据 worker，加上 sanity 第 3 轮同时在读），读完一遍 D0+V0 并核对 SHA 超过 40 分钟，第一遍没有读完。
  - 每条 run 加载时读 24 GB；每次验证要过一遍 V0（13.4 GB），共 20 次。这些读能否命中页缓存，决定每条 run 的耗时。24 GB 放得进可用内存，具体以 sanity 第 3 轮的实测为准。

## 2026-11-09 01:10–01:40（本地）服务器测试结果；共卡 GPU 检查的两个缺陷与修复

- 服务器测试 `SERVER_TESTS/t0058`：classify 3/3、scheduler 6/6、trainer 19/19（不跳过，含 CUDA，1,704 s）全部通过。
- 复审第 1 轮已发出：`REVIEW_PACKAGE_1`，gpt-6-astra xhigh，约 36.7 万字符；绑定是试做版，时限为临时值。
- sanity 第 3 轮暴露出两个问题：
  - 16:46 准入时空闲 21.8 GB，两条都按规则准入；加载 18.7 分钟期间别的用户回来了，post_load 时空闲只剩 9.1 GB（< 10.24 GB），两条都被拒，18 分钟的加载白费。qout1001 重新准入后从头加载，第二次通过了检查。
  - 由此看出一个竞态：我们的两条 run 如果在差不多同一时刻加载完，会各自拿同一份空闲显存做检查，两条都可能通过，然后一起把卡分配超。下一个申请显存的进程可能 OOM，可能是别的用户，也可能是 CL107，这会触碰底线。
- 修复（run v15 第 2 版、stage v17）：
  - stage 把 `gpu_lock_path`（batch 目录里的锁文件）传给 worker；
  - worker 持锁期间：等待显存足够（每 60 s 查一次，最多 30 min；每次不足记入 `post_load_waits.jsonl`；UNKNOWN 仍立即拒绝），`post_load.json` 只写一次；然后初始化 CUDA、设上限、通过缓存分配器预留 6,144 MiB，之后才释放锁，下一条检查时就能看到这部分已被占用；
  - 预留之后重置峰值计数。
- 新测试 `test_run15_gpu_wait_v1.py` 在服务器上 5/5 通过（`SERVER_TESTS/t0134`），scheduler 6/6 同时重跑通过。闭包已重新冻结。

## 2026-11-09 01:40–02:00（本地）复审第 1 轮的修复与自查

- 修复见 `REVIEW1_FIXES_V1.md`。服务器测试：scheduler 9/9（`t0143`，新增：组长退出时把仍在跑的 worker 一并结束；三个超时且忽略 SIGTERM 的组长共用一次宽限，8.7 s；日志限 1 MiB 并附截断说明）、classify 3/3、gpuwait 5/5、accept 5/5（`t0145`）。accept 第一次失败（`t0143`），原因是测试上传漏了 `BINDINGS_V3/raw_task_spec.json`（common v23 导入时要读这个已审 spec），补上目录后通过。
- 按缺陷类别自查：
  - B1 类（`-I` 下先导入后加路径）：stage 中所有 bundle 导入都在 `load_closure` 之后（run_scope 只会经 check_batch 或 run_one 进入，两者都先调 load_closure）；supervisor 依旧沿用生产上验证过的写法。
  - B3 类（依赖 JSON 字典顺序）：remote v15 只有一处 `next(iter(sessions))`，作用在最多一个元素的集合上，没有问题。
  - B5 类（无上限的写入方）：每条 run 根目录下的写入方都已计入；batch 目录只多一个锁文件（0 字节）。
- 服务器实走工具已按当前代码重新准备（`test-evidence/walk_w0153`）。sanity 第 3 轮结束后再走（执行驱动在服务器上看到我们自己的测试进程时会拒绝动作）。
- sanity 第 3 轮：每条 3,600 s 时限放不下 21 次 V0 评估（每次约 3.4 分钟），两条预计都会到点结束；这样时限路径也顺带测到了。正式批次每条时限定为用户允许的上限 6 h。

## sanity 第 3 轮结果（`SERVER_SANITY/s1109t0049`，3_read2_stdout.txt 为完整报告）

- **lraw1001：COMPLETE。** 第二次准入 17:32:20–18:23:24；数据热缓存加载 26 s；200 步加 21 次 V0 评估；training_seconds 2,819。父进程验收通过，supervisor 分类 COMPLETE，两道门都通过：step-0 V0 12.68，最后 5 次中位数 2.02，重缩放 0 次。峰值显存：已分配 5,605 MiB，已保留 6,570 MiB（上限 8,192）。最佳 V0 1.89（第 180 步）。D0 record_ids count 60,830，SHA `3ba5ef7b…`。
- **qout1001：UNKNOWN。** 第一次冷加载 22.6 分钟后，在 post_load 被拒（别人占了显存，这正是 run v15 第 2 版要修的问题）；第二次在 sanity 的 3,600 s 时限到点时被结束，结束前已训练到约第 100 步、做了 10 次评估。stderr 只有一条 PyTorch nested-tensor 警告，外加 bounded worker 的时限说明。
- 计时：共卡期间每次 V0 评估约 2.2–3.7 分钟，200 个训练步只占一小部分。正式一条 run 约为：21 次评估（约 1.2 h）+ 19,200 步（每步 0.17–0.5 s，约 0.9–2.7 h）+ 加载，合计约 2.5–4 h。每条时限取用户允许的上限 6 h（21,600 s）。

## 2026-11-09 02:30–03:50（本地）服务器实走通过；最终时限与回传上限；复审第 2 轮已发

- 服务器实走 `test-evidence/walk_w0153`：在策略副本上用真实执行驱动、gate、runner、SSH，测试入口为 a4_diagt_*，每条 60 s。
  - upload PASS；
  - launch LAUNCHED：真实 supervisor 用生产命令 `python -I` 启动了 stage，B1 修复在生产入口上成立；
  - 18 条 run 都在 60 s 时到点结束；期间别的用户占着显存时调度器按规则等待；
  - readback READBACK_PASS，reconcile COMMITTED_RELEASED，launch 条目释放，结局 COMPLETE，18 条都分类为 UNKNOWN，选择结果为无。
  - 每个动作前都单独做了只读探测和 VPN 检查。其中一次 `rasdial` 是在开始记录之前执行的（我把目录写错了），不作为证据，随后按正确顺序重做。
- 用真实文件实测回传量：steps 压缩 2.6×，diagnostics 压缩 4.3×，每条定时诊断行约 79 KB。稳定的完整 run 回传约 7–8 MB（gzip 后），18 条约 180 MB（base64 后），太贴近原上限 192 MiB；不稳定的 run 还可能写到记录器上限，而原来单个诊断文件只允许 64 MiB，超出会让整批 readback 失败。已改：
  - steps 和 diagnostics 的回传上限 = 记录器上限 320 MiB；
  - 批次回传上限 512 MiB；
  - readback 时长 1,800 s；
  - 验收模块导入时检查回传上限不小于记录器上限。
- 最终时限：每条 21,600 s（6 h），批次 72 h（`LAUNCH_SECONDS`，local_hard 259,775 s），run 授权到期 2026-11-12T06:00Z，落在"至少4天"的安静窗口内（到 11-12 10:15Z）。最晚须在约 11-09 05:50Z 前 launch；时钟记录有效到 11-09 09:37Z。
- 最终 DRAFTS_V1（manifest `757b553d…`）与 BINDINGS_V1：upload `5b05f76e…`、launch `3e379c2d…`、readback `be477b2a…`、texts `1514e02b…`。
- 改完常量后，accept 和 classify 两套测试在服务器上重跑通过（`t0340`）。
- 复审第 2 轮已发：`REVIEW_PACKAGE_2`，51 个文件，约 53 万字符。包内含执行驱动、gate、runner 的完整文件和全部绑定文件，执行驱动要求复审记录列出这些文件。
- 复审第 2 轮第一次发送：OpenAI 返回 429 `credit_balance_exhausted`，请求未被处理（`API_REVIEW_ATTEMPT2`，只有请求记录）。按用户指示改用 Claude API 的 `claude-fable-5-1`：同家族临时复审，在 REQUEST_RECORD 和 REVIEWER_IDENTITY.json 里记录复审者身份。参数：effort xhigh、流式、max_tokens 64,000；启用服务器端拒答回退（fallbacks "default"），实际作答的模型会记下来。
- Fable 第一次复审（`API_REVIEW_ATTEMPT3`）：effort xhigh、max_tokens 64,000，输入 240,384 token。64,000 个输出 token 全部用在思考上，stop_reason 为 max_tokens，没有写出任何结论，结果不可用。这次花费约 5–6 美元。重发时改为 max_tokens 128,000（模型上限）、effort high，给作答留出空间。这与 ARIS 的 xhigh 设定不同，原因已记录。

## 2026-11-09 04:00–04:20（本地）复审第 2 轮 PASS；正式 upload PASS、launch LAUNCHED

- 复审第 2 轮：`API_REVIEW_ATTEMPT4`，claude-fable-5-1，effort high，**VERDICT: PASS**（同家族临时复审，输入 240k + 输出 47k token）。逐项处理见 `REVIEW2_DISPOSITION_V1.md`。
  - 第 1 项（完成的 run 从未用真实训练输出走过验收）：launch 前已在服务器上用 sanity lraw1001 的真实文件按 accept_runs 的调用顺序走通（`SERVER_TESTS/t0450`）：分类 COMPLETE，门槛通过，没有 evidence_failure，代码未改。
  - 其余各项都作为已知残余风险记录在案。
- 正式 upload：探测 `diagb_upload_20261109T0411`（CLEAR），VPN `diagb_upload_vpn_20261109T0412`，时钟 `scaleout_clock_remeasure_rb1108a`。结果 **PASS**，final check PASS，bundle 根目录 `a4_diagb_bundle_1109`。控制台记录 `EXECUTION_UPLOAD_CONSOLE.txt`。
- 正式 launch：探测 `diagb_launch_20261109T0412`（CLEAR），VPN `diagb_launch_vpn_20261109T0415`。结果 **LAUNCHED**，final check PASS。task 根目录 `a4_diagb_task_1109`，marker `a4_diagb_task_1109:1:cf0be3a4…`，plan `3e379c2d…`。控制台记录 `EXECUTION_LAUNCH_CONSOLE.txt`。
- 服务器状态：supervisor 显示 RUNNING，18 条都在 PENDING。另外两位用户占着约 12.6 GB，空闲 9.6 GB，低于 10.2 GB 的准入线，调度器按规则等待，每 60 s 查一次。
- 批次窗口 72 h（从 launch 起算）；run 授权到期 2026-11-12T06:00Z。readback 需要在批次结束后进行，届时需要新的时钟测量（现有时钟记录在 11-09 09:37Z 失效）。
- 05:00（本地）检查（探测 `diagb_watch_20261109T0459`）：调度器（pid 4003916）已运行 47 分钟，18 条仍为 PENDING。另外两位用户占 6.1 + 7.1 GB，CL107 占 10.2 GB，空闲 9.0 GB，低于 10.24 GB 的准入线，按规则等待；WAIT 只在下次状态变化时才写入 state 文件，属正常。第一条真实 run 首次走新的 post_load 锁与预留路径时，需要确认它能进入训练。
- 06:00（本地）检查：两次只读探测 SSH 都超时（exit 255），ping 100% 丢包，但 Windows 显示 VPN 仍为"已连接"，隧道已失效。按用户许可在两次动作之间重连（`rasdial NEWSLAB442 /disconnect` 后 `rasdial NEWSLAB442`，使用已保存凭据，未输入密码）。重连后 ping 约 6 ms，探测 `diagb_watch_20261109T0600c` 正常完成。批次在服务器上独立运行，没有受影响。
- 第一条 run **braw1001** 于 21:44:12（服务器时间）准入，当时空闲 16.2 GB，startup 检查通过，正在加载数据。在此之前调度器按规则等了约 93 分钟（共 94 次检查，空闲最低降到 7.0 GB）。

## 2026-11-09 06:20–06:40（本地）第一条正式 run 太慢：数据读取被磁盘拖住

- braw1001：post_load PASS（22:03:04，加载 18.6 分钟），22:03:10 开始训练，worker 占用 6.9 GB 显存。新的加锁与预留路径在真实训练里走通。
- 速度：steps.jsonl 在 60 s 内从 450 行增至 500 行，约 1.2 s/步。11 次采样 worker 都处于 D 状态。30 次 wchan 采样中有 22 次是 `folio_wait_bit_common`（在等页缓存读盘），约每秒 7 次 major page fault，60 s 内 read_bytes 增加 11.6 MB，都是小块随机读。GPU 总利用率 95%。
- 结论：D0 的 agents/matrix 采用 mmap，训练时每个 batch 随机读取 32 条记录。CL107 的数据 worker 把磁盘读满，并把我们的页从页缓存挤出去，于是大部分 batch 读都要落到磁盘上，每一步约有 3/4 的时间在等磁盘。
- 影响：19,200 步 × 1.2 s ≈ 6.4 h，加 21 次评估约 0.8 h，约 7.2 h，超过每条 6 h 的时限。当前批次的每条 run 大约会在第 16,000–17,000 步被时限结束，拿不到门槛结果，也就选不出候选。
- 对策思路（run v15 第 3 版）：加载完成后把 D0 的 agents/matrix 拷进进程内存（每条约 10 GB），随机读不再碰磁盘；V0 仍用 mmap（评估是顺序读，预读能顶住）。为免挤压主机内存（另一主线若被 OOM 杀掉就触碰了底线），拷贝在锁内进行，并且只有在 MemAvailable ≥ 所需 + 16 GiB 时才做，否则保持 mmap（只会变慢，不会更危险）。
- 正在服务器上跑只读基准 `bench_d0_access_v1.py`，比较 mmap 与内存两种方式下每个 batch 的读取时间，以及拷贝耗时。
- 基准结果（`SERVER_TESTS/b0626`）：D0 映射数组共 10.2 GB（174 个父日志）。随机读一个 32 条的 batch：mmap 下 56 ms（基准每条只取前几个值，比 trainer 整条解包的实际成本低得多），内存中 1.8 ms。共卡期间把 10.2 GB 全部拷进内存用了 1,403 s（约 7 MB/s）。
- 基准把 D0 整读一遍后，braw1001 提速到约 0.6 s/步（60 s 内 1,650 → 1,750 行），但 wchan 仍有 23/30 次在 folio_wait，约每秒 5.6 次 major fault：缓存已部分预热，但还在流失。按 0.6 s/步算，这条 run 从准入起约 4.8 h 跑完，可以落在 6 h 以内，前提是速度保持得住。
- 已启动只读的 D0 页缓存预热进程 `d0_cache_warm_v1.py`（标签 w0658，探测 `warm_20261109T0654` CLEAR）：
  - 服务器 PID 4096789（timeout 包装），目录 `selftests/d0warm_w0658`；
  - 每 120 s 把所有父日志的 agents.npy/matrix.npy 读一遍到 /dev/null，nice 10，ionice best-effort 7，最长 72 h；
  - 只占可回收的页缓存，不写任何文件，不发信号，与已审的链和 run 的文件都没有交集；
  - 正式 readback 之前必须先停掉它（`d0_cache_warm_v1.py stop w0658`），否则执行驱动会在探测时停下。
- 07:20（本地）预热效果：D0 预热进程第一遍用了 268 s，之后每遍约 1 s，说明 D0 已全部驻留缓存。braw1001 的 30 次采样都在运算（R），10 s 内 major fault 新增 0 次；训练速度约 0.3–0.4 s/步（原为 1.2）。第 4,800 步的验证正常完成，60 s 内至少推进 150 步。按此估计 braw1001 再约 2 h 跑完，总计约 3.7 h，在 6 h 以内。
- 07:28（本地）启动 V0 预热进程 `v0_cache_warm_v1.py`（标签 w0728，PID 4114459，目录 `selftests/v0warm_w0728`，探测 `warm_20261109T0725` CLEAR）。它覆盖 V0 角色根目录下的全部文件（13.4 GB），让后续每条 run 的加载校验和每次 V0 评估都走缓存，每条预计省约 20 分钟加载和 21 次评估中的部分时间。启动前 MemAvailable 约 39 GB。
- **readback 前必须停掉两个预热进程**：`d0_cache_warm_v1.py stop w0658` 和 `v0_cache_warm_v1.py stop w0728`。
- 08:15（本地）检查：
  - V0 预热第一遍 192 s，之后每遍 1–2 s。
  - braw1001 已到第 8,000 步；最近 60 s 推进 100 步（约 0.6 s/步）。自上次检查以来平均约 0.9 s/步，其中包括 3 次评估。wchan 30/30 次为 R，没有新增 major fault，所以不是读盘问题。
  - nvidia-smi pmon：另一位实验室用户的 CarlaUE4 仿真器（PID 4081291，C+G）占用 48–97% 的 SM，我们的 worker 只分到 12–24%，属于 GPU 分时。我们不会对它做任何处理。
  - 按 0.6 s/步估计，braw1001 从准入到结束约 5 h，在 6 h 以内，前提是争用不再加重。
- 批次层面的风险（需要用户知道）：
  - spec 中 run 的顺序是 B（对照，永远不会被选中）→ L → Q。
  - 别的用户占着显存和 GPU 时，我们大多只能同时跑 1 条，每条约 4–5 h。这样 6 条 B 要 24–30 h，L 约在第 55–60 h 跑完（72 h 窗口内，但余量不大），Q 可能跑不完。
  - 能否选出候选，取决于 L 的 6 条能否全部跑完并通过门槛。

## 2026-11-09 08:36（本地）braw1001 训练失败（B 对照，负结果，完整保留）

- braw1001（B：lr 3e-4、标准注意力、raw 头，即对照组）在第 10,570 步出现非有限梯度（failure_record：phase training，last_completed_update 10,569，gradient_norm_rescaled_count 61）。NaN 出现在 roadgraph 编码器第一层自注意力（in_proj、out_proj、linear1/2）和 projection2，与此前三次 raw 失败定位的位置一致。
- 失败前最后一次诊断：注意力 logit 最大绝对值约 44，最小熵约 7e-8（注意力塌缩）。
- 验证曲线：960:2.11，1920:1.08，2880:0.73，3840:0.99，4800:0.65，5760:0.48，6720:0.58，7680:0.454（最佳），8640:3.00，9600:0.49，10560:1.88。最佳前缀 checkpoint 为 u7680。
- 链路按设计处理：写出 failure record，保留 failure snapshot、rolling snapshot、steps/diagnostics 和前缀曲线；调度器记为 CHILD_FAILED 后继续，下一条 braw1002 在等显存（空闲 8.6 GB < 10.24 GB）。
- 这是第 3.4 节门槛下 B 对照的一条失败观察，属于诊断观测，只按事先写定的门槛判读，不做其他解读。
- 耗时：从准入到失败约 4.9 h（加载 18.6 分钟，0–10,570 步）。

## 2026-11-09 上午 用户决定（原话）

> 1.同意readback 前必须先停掉两个预热进程并重测时钟。
> 2.别人不会一直占着卡，等carla这些进程结束后显存会空余很多，到时候就可以趁机加速跑。

- 落实：当前批次保持原顺序继续运行，不重新 launch。readback 前先停掉两个预热进程（`d0_cache_warm_v1.py stop w0658`、`v0_cache_warm_v1.py stop w0728`），再重测时钟。
- 别的用户释放显存后，调度器会自动多开：按"上限 + 2,048 MiB"的准入规则，CL107 在卡上时我们最多同时跑 2 条，不需要人工干预。

## 2026-11-09 10:15–10:40（本地）braw1002 在等显存；准备 readback 之后的 U 计算工具

- 状态（探测 `diagb_watch_20261109T1020`、`tests_20261109T1030`）：braw1001 CHILD_FAILED；braw1002 于 01:53:43（服务器时间）准入，当时空闲 15.6 GB，startup 检查通过，数据加载走缓存，很快完成；其余 16 条 PENDING。
- braw1002 加载完成后进入 post_load 等待：另一位实验室用户新开了一个 CarlaUE4（PID 14660，约 6–7.6 GB），加上该用户的 python（6.7 GB）和 CL107（10.2 GB），空闲只有 7.2–9.5 GB，低于 10,240 MiB 的门槛，每 60 s 记一次 INSUFFICIENT。按 run v15 rev2 的设计，最多等 30 分钟；仍不够就写 post_load.json（INSUFFICIENT）并以 exit 3 退出，调度器在显存够时重新准入（每条最多 5 次）。不需要人工处理。
- 新工具 `compute_u_v1.py`（只读输入，写一个新文件，不改合同、预注册或任何 policy 条目）：
  - 输入：readback 的 ATTEMPT 目录（SUMMARY.json + RETURNED/<run>/prefix_curve.json）；
  - 取 readback 机械选择出的候选中 seed 1001 的 raw 与 output_only 两条作为 A4 校准运行（事先登记的复用）；
  - 核对：READBACK_PASS、outcome COMPLETE、两条都 COMPLETE 且门槛通过、无 evidence_failure、prefix curve 的 SHA 与 readback 的 pin 一致、960 步完整网格到 19,200、ADE 有限且为正、与 readback 行的 validations 相等；
  - 按登记的 U 规则逐字计算：t_k ∈ {3,840, 7,680, 11,520, 15,360, 19,200}，两条都满足 (ADE(0.75t_k) − ADE(t_k)) / ADE(0.75t_k) < 0.01（严格小于，用存储的浮点数，不取整）才合格；负的改善算合格，但单列出来供披露；
  - "stage-2 预算内最小的合格 t_k"中的预算尚未由用户决定，所以只报告合格集合和不受预算约束时最小的 t_k，final_U 留空，标记为等待用户的预算决定；没有合格的 t_k 时状态为 U_UNDETERMINED。
- 测试 `test_compute_u_v1.py` 在服务器上运行（`SERVER_TESTS/u1031`，suite computeu）：16 项，15 项通过，1 项跳过（测试上传不含 config/）。规则原文与 preregistration.json 中 updates_U 逐字一致，已在本地用一次字符串比较核对（轻量读取，不是测试运行）。
- 10:42（本地）检查：只读 SSH 超时（exit 255），Windows 显示 VPN 已连接，但服务器 ping 不通，又是隧道失效。在两次动作之间重连（`rasdial NEWSLAB442 /disconnect` 后 `rasdial NEWSLAB442`，已保存凭据，未输入密码），之后 ping 约 10 ms。批次在服务器上独立运行，不受影响。
- braw1002 第 1 次准入的结果：等满 30 分钟（02:08:23–02:37:27，服务器时间），空闲显存在 7.2–9.5 GB 之间，始终低于 10,240 MiB，写出 post_load.json（INSUFFICIENT）后在训练前退出。调度器记为 PENDING_READMISSION_GPU_REFUSED_BEFORE_TRAINING，按设计等显存够时重新准入（每条最多 5 次）。02:37:50 的准入检查：空闲 9,227 MiB，WAIT。
- 显存占用：CL107 10.2 GB，另一位用户的 python 6.7 GB 和 CarlaUE4 约 6.1 GB，共约 23 GB。我们差约 1 GB 才够一条。余量按用户决定保持"上限 + 2,048 MiB"不变，不重新 launch。

## 2026-11-09 12:58（本地）检查：braw1002 第 2 次准入后训练失败；braw1003 正在训练

- 探测 `diagb_watch_20261109T1258`。批次状态：CHILD_FAILED 2（braw1001、braw1002），RUNNING 1（braw1003），PENDING 15。
- **braw1002**（B 对照，seed 1002）：
  - 第 2 次准入 03:30:57（服务器时间），post_load PASS 03:43:57；
  - 04:23:39 在第 7,517 步出现非有限梯度元素（rescaled 55，ordinary clip 4,760），子进程 exit 2，调度器记 CHILD_FAILED；
  - NaN 出现在 roadgraph 第 0 层（self_attn in_proj/out_proj、linear1/2、norm1/2）、roadgraph.projection、projection2，以及 encoder blocks.0 的 self_attn，位置与 braw1001 和此前 raw 失败一致；
  - 失败时 lr 2.875e-4，β1 0.854，loss 1.425；
  - V0 曲线：960:3.06，1920:1.16，2880:0.90，3840:0.597，4800:0.558，5760:0.462，6720:0.377（最佳，前缀 checkpoint u6720）；
  - failure_record、failure/rolling snapshot、steps/diagnostics 均保留在服务器上，作为 B 对照的负结果，等 readback。
- **braw1003**（B 对照，seed 1003）：
  - 04:25:04 准入（空闲 10,434 MiB），post_load PASS 04:30:27（加载约 5 分钟，走缓存）；
  - 04:57:09 已到第 4,700 步，最近 60 s 推进 350 步（约 0.17 s/步）；
  - V0：960:2.03，1920:1.34，2880:0.92，3840:0.596。
- GPU：CL107 10.2 GB，另一位用户的 python 6.7 GB 和 CarlaUE4 5.9 GB，我们的 worker 6.9 GB，共用约 29.9 GB，利用率 84–92%。目前放不下第二条。
- spec 顺序：braw1001–1003 → bout1001–1003 → L（raw、out 各 3 条）→ Q（raw、out 各 3 条）。braw1003 之后还有 15 条。

## 2026-11-09 14:43（本地）检查：braw1003 失败，B raw 三条全部失败；下一条 bout1001 在等显存

- 探测 `diagb_watch_20261109T1443`。批次状态：CHILD_FAILED 3（braw1001–1003），PENDING 15，当前没有我们的 run 在训练。
- **braw1003**（B 对照，seed 1003）：
  - 04:25:04（服务器时间）准入，post_load PASS 04:30:27；
  - 05:13:54 在第 7,739 步出现非有限梯度元素（rescaled 38），子进程 exit 2，05:15:10 调度器记 CHILD_FAILED；
  - 失败时 lr 2.842e-4，β1 0.855，loss 0.745；NaN 位置与 braw1001/1002 相同（projection2、roadgraph 第 0 层自注意力等）；
  - V0 曲线：960:2.03，1920:1.34，2880:0.93，3840:0.596，4800:0.590，5760:0.515（最佳，前缀 checkpoint u5760），6720:0.667，7680:2.79（失败前已开始发散）；
  - 平均约 0.33 s/步（含评估）。
- **B raw 小结**：三个种子全部在训练中途非有限梯度失败（第 10,570、7,517、7,739 步），位置一致。作为第 3.4 节的 B 对照负结果完整保留；B 不参与选择。
- 调度器：braw1003 结束后一直按规则等待。state 文件只在状态变化时写入，admission_log 只保留最近 500 条（stage v17 的设计），所以 05:14 之后的 WAIT 尚未写入文件。当前 GPU：CL107 10.2 GB，另一位用户的 python 6.7 GB 和 CarlaUE4 7.6 GB，空闲约 7.9 GB，低于 10,240 MiB；下一条是 bout1001。

## 2026-11-09 18:44（本地）检查：bout1001、bout1002 失败；bout1003 在跑

- 探测 `diagb_watch_20261109T1844`。批次状态：CHILD_FAILED 5（braw1001–1003、bout1001–1002），RUNNING 1（bout1003），PENDING 12。
- bout1001（B，output_only，seed 1001）：06:50:25 准入（服务器时间），第 7,973 步非有限梯度（rescaled 35），08:13:34 结束。V0：960:0.629，1920:0.692，2880:0.583，3840:0.579，4800:0.927，5760:0.405（最佳），6720:2.11，7680:0.484。
- bout1002（B，output_only，seed 1002）：08:13:35 准入，第 9,574 步非有限梯度（rescaled 74），09:27:43 结束。V0：960:0.937 … 7680:0.387（最佳），8640:0.444。
- B 对照 6 条中已有 5 条失败（raw 3/3，output_only 2/2），都是中途非有限梯度。作为负结果保留，不参与选择。
- bout1003：10:13:52 准入，post_load PASS 10:31:03。12 分钟后 steps.jsonl 和 diagnostics.jsonl 仍为空，worker 处于 R 状态，在 GPU 上运行（SM 约 27%，Carla 约 40%）。判断仍在第 0 步的 FLOPs 测量和 V0 评估中，因 GPU 争用变慢（bout1002 从准入到失败共约 74 分钟），下次检查时确认。
- GPU：CL107 10.2 GB、另一位用户的 python 6.7 GB 和 Carla 5.9 GB、我们的 6.8 GB，共用 29.8 GB，利用率 97%。

## 2026-11-09 20:05（本地）检查：bout1003 被磁盘拖慢

- bout1003 于 10:13:52（服务器时间）准入，post_load 通过时间为 10:31。到 12:05 只走到第 5,550 步，平均约 1 s/步。V0：960:0.606，1920:0.784，2880:0.520，3840:0.452，4800:0.416。
- worker 处于 D 状态，wchan 为 `folio_wait_bit_common`，读盘约 1.7 MB/s，最后一次写步数记录是 3 分钟前。
- 原因：I/O 压力 some avg10 约 60%、full 约 55%，内存压力约 15%。另一位用户（aeon）在做 Rust 编译（clippy、sccache），CL107 持续读数据，我们的 D0 页面被挤出缓存。
- 预热进程跟不上：D0 预热最近几遍分别用了 159 s、847 s、1,503 s（正常约 1 s），V0 预热最近一遍用了 966 s。
- 处理：没有改动任何东西。这是其他用户的负载，属于共享条件。bout1003 的 6 h 上限到 16:13（服务器时间）。如果别人的负载一直持续，L 的 run 也会变慢。继续监控。
- 20:30（本地）：bout1003 在 12:05–12:29（服务器时间）之间只推进了 200 步（5,550 → 5,750，约 7 s/步）；I/O 压力 some avg10 约 42%。照这个速度，它会在 16:13 的 6 h 上限之前跑不完，并因时限结束（B 对照，不参与选择），L 的开始也会随之推后。两个预热进程在缓存不断被挤出时，自己也在从磁盘重读（D0 一遍约 25 分钟），可能反而加重了 I/O。没有做任何改动；是否提前停掉 V0 预热进程，交用户决定。

## 2026-11-09 20:40（本地）停掉 V0 预热进程（用户原话："v0停不停由你决定"）

- 依据（只读测得）：
  - 磁盘是机械盘（rotational=1），调度器为 mq-deadline，ionice 的优先级不起作用，预热进程的顺序读与训练的随机读互相抢寻道；
  - 内存 63 GB，文件缓存约 29 GB，D0 加 V0 共 23.6 GB 留不住；
  - D0 预热每遍 1,503–1,544 s，V0 每遍 966–2,160 s，都在不断从磁盘重读；
  - bout1003 在 12:29–12:37 之间一步都没走（停在第 5,750 步），worker 一直处于 D 状态（folio_wait）。
- 决定：停掉 V0 预热进程（V0 只在评估时顺序读），保留 D0 预热进程（训练的随机读是关键路径）。
- 执行：
  - 探测 `v0stop_20261109T204052`（CLEAR），然后 `warm_stop_v3.py stop w0728`，结果 STOPPED_AND_RESCAN_EMPTY，记录在 `SERVER_SANITY/warmstop3_stop_w0728_v0stop_20261109T204052/`；
  - 独立探测 `v0stopchk_*`：v0warm 的进程为 0 条，d0warm 仍在；
  - 注：warm_stop_v3 的 Codex 第 3 轮复审尚未返回；它已在服务器上自测 8 项，全部符合预期。
- readback 前仍须停掉 D0 预热进程（w0658）。V0 预热进程不会重启，除非另行决定（重启会改变 PID，需要新的固定值）。
- 21:00（本地）停掉 V0 预热进程之后的观察：
  - D0 预热每遍仍需约 1,625 s，I/O 压力约 29%，没有明显改善。
  - bout1003 的 steps.jsonl 是分批写盘的：最后一次写入在 12:25（服务器时间），到第 5,750 步，所以行数只是粗略的进度。diagnostics.jsonl 在 12:52 写出了第 5,760 步的验证（V0 0.374）。也就是说，12:25–12:52 之间只走了约 10 步，外加一次 V0 评估；V0 预热停掉后，这次评估改从磁盘读。
  - 结论：瓶颈在其他用户的 I/O，停 V0 预热进程既没有看到收益，也没有看到明显损失。V0 预热进程保持停止，不重启：重启会产生新的 PID，需要新的固定值并经复审。D0 预热进程保持运行。
  - bout1003 不可能在 16:13（服务器时间）的 6 h 上限之前跑完 19,200 步，届时会因时限结束。B 是对照，结果照实记录。之后调度器在显存够时开始 L。
- 21:00 warm_stop_v4 对真实 D0 预热进程做了只读核对：IDENTITY_VERIFIED（探测记录核对通过，探测已被单次占用）。
- 22:16（本地）上传扫描器左右边界的修复：
  - `run_server_tests_v1.py`：`SCAN_EXEMPT` 改为左右两边都要求非密钥字符；
  - `test_upload_scan_v1.py`：5 项测试，包括穷举对照和变异检查。
  - 探测 `pu8_2216` 为 CLEAR；服务器测试 `u8d2216` 共 18 项通过。
  - `warm_stop_v7.py` 没有改动。
- 22:30（本地）第 8 轮复审 PASS（存档于 `CODEX_REVIEW_ATTEMPT9`）。上传器可以继续使用；warm_stop_v7 已在第 7 轮关闭。非阻断备注：替换成空格可能造成私钥头误报，只会多拒，暂不改动。
- 约 22:35（本地）：用户委托 Claude 批准停止 D0 预热进程，以及随后的 readback（原话见 `POST_20261109_STEP2_PREP_V1/USER_DELEGATION_READBACK_V1.md`）。每小时检查一次批次状态（cron `77fdef49`，只读）；批次结束后按 READBACK_CHECKLIST_V7 执行。
- 23:37（本地）每小时检查（只读）：bout1003 在 15:28:38Z 以 CHILD_FAILED（exit 2）结束，原因是第 7,297 步出现非有限的 S6 梯度（grad_norm 为 +inf），没有等到 6 h 上限。最佳 V0 为 0.3723（第 6,720 步）。至此 B 的 6 个 run 全部失败，作为负结果保留。调度器在 15:28:40Z 放行 lraw1001：放行时空闲显存 10,954 MiB，门槛 10,240 MiB。其余 11 个 run 为 PENDING，距 72 h 窗口结束约 52.5 h。
- 00:37（本地，11-10）每小时检查（只读）：lraw1001 第 1 次放行在训练前被显存检查拒绝，状态变为 PENDING_READMISSION_GPU_REFUSED_BEFORE_TRAINING（exit 3），等待调度器再次放行。过程：15:29Z 启动检查通过；数据加载约 20 分钟，15:49Z 读完；之后每分钟检查一次空闲显存，一直低于门槛 10,240 MiB，等满 30 分钟后于 16:18Z 拒绝，最后一次空闲为 7,592 MiB。这属于登记流程内的拒绝，不是训练失败，没有任何干预。距 72 h 窗口结束约 51.5 h。
- 01:58（本地，11-10）每小时检查（只读）：lraw1001 于 17:38:58Z 第 2 次放行，当时空闲显存 15,598 MiB，门槛 10,240 MiB；状态回到 RUNNING，正在加载数据。第 1 次放行在 16:20Z 因训练前显存不足退回。其余 11 个 run 仍为 PENDING，距 72 h 窗口结束约 50.4 h。
- 约 02:24–03:58（本地，11-10）：SSH 多次超时，期间 ping 一直正常。03:58 整点检查时，用 `rasdial` 重连一次 VPN，随即恢复。批次进程完好，服务器没有重启；lraw1001 正常训练，19:34Z 已到第 2,300 步。这段时间对批次没有做任何操作。
- 08:37（本地，11-10）每小时检查（只读）：
  - lraw1001 于 23:39:58Z 以 CHILD_FAILED（exit 2）结束。原因是第 2 次放行跑满 6 h 单条上限，worker 被时间预算结束，stderr 为 "extraction time budget exceeded; child terminated"，没有写出失败记录。
  - 已提交的前缀曲线到第 9,600 步，最佳点就是 u9600，V0 为 0.4588。各验证点：1,920 步 1.609；3,840 步 0.763；6,720 步 0.461；7,680 步 0.593；8,640 步 0.481；9,600 步 0.459。全程没有发散。
  - 速度：后段多数时候约 1.2–2.5 s/步，22:31–23:31Z 只走了约 300 步。
  - 按 §3.4，这条 run 没有完成 19,200 步，过不了数值门。L 已不可能凑齐六条全部通过。
  - lraw1002 第 1 次放行在训练前被显存检查退回（空闲 8,585 MiB），状态为 PENDING_READMISSION。
- 约 09:00（本地）用户选择 "a"：批次照常运行，由 Claude 起草方案。方案见 `OPTIONS_AFTER_LRAW1001_V1.md`，共 4 个：
  - 1 按登记跑完；
  - 2 修订，把时限截断与不稳定分开（推荐）；
  - 3 改用前缀做选择（不推荐）；
  - 4 停掉当前批次、重新设计后再跑。
  需要用户决定。批次没有任何改动。
- 约 09:25（本地）用户："同意2，复审派发文本要给我可以直接复制的"。修订草案已追加到 `AMENDMENT_REQUEST.md` 第 1056 行起（文件 SHA `db432759…e0cb`）。内容：时限截断的认定条件 (a)–(c)；以原身份重跑一次，单条 16 h；只重跑可能影响选择结果的 run；候选中还有 run 未完成时暂不选择。§3.4 门槛不变。复审派发文本：`CODEX_REVIEW_DISPATCH_TIMELIMIT_V1.md`。
- 约 09:40（本地）每小时检查（只读）：lraw1002 于 01:12:14Z 第 2 次放行，当时空闲显存 14,016 MiB；状态回到 RUNNING，正在加载数据。第 1 次放行 23:40:01Z 开始，00:30:07Z 在训练前因显存不足退回（exit 3）。按 6 h 上限，这次放行最晚在约 07:12Z（本地 15:12）结束。距 72 h 窗口结束约 42.5 h。
- 09:43（本地）时限修订第 1 轮复审：Codex gpt-6.1-sol xhigh，BLOCK，4 项。回复原文存于 `CODEX_REVIEW_TIMELIMIT_ATTEMPT1`。已改为 v2（`AMENDMENT_REQUEST.md` 第 1056 行起，文件 SHA `8b84bc80…f79e`；v1 原文另存于 `TIMELIMIT_AMENDMENT_DRAFT_V1.md`），改动如下：
  - 认定改为 A–E 五项，并把未观测的尾段写明；
  - 已核实的确定失败优先于待定的 run；
  - 写明这是一次性的诊断例外，并划清批准边界；
  - U 只能通过单独复审的交接工具得出；
  - 补全披露。
  自查表 `SELF_CHECK_TIMELIMIT_V2.md`，第 2 轮派发文本 `CODEX_REVIEW_DISPATCH_TIMELIMIT_V2.md`。
- 09:51（本地）时限修订第 2 轮复审：BLOCK，3 项（第 1 轮第 3、4 项及披露已关闭）。原文存于 `CODEX_REVIEW_TIMELIMIT_ATTEMPT2`。已改为 v3（文件 SHA `41e1ef74…56bd`；v2 原文存于 `TIMELIMIT_AMENDMENT_DRAFT_V2.md`）：
  - 训练前截断要有正面证据；
  - 先查确定失败，再判定是否截断；记录器的 failure 行只用来印证预算报错；新增条件 F，要求确未跑完 H；
  - 每次尝试都用它自己的 readback 和时限判定，并把"用尽"写进选择表；
  - 写明未观测尾段的后果。
  自查表为 `SELF_CHECK_TIMELIMIT_V3.md`，第 3 轮派发文本为 `CODEX_REVIEW_DISPATCH_TIMELIMIT_V3.md`。
- 09:57（本地）时限修订第 3 轮复审：BLOCK，2 项。训练前截断和"用尽"两项已关闭。原文存于 `CODEX_REVIEW_TIMELIMIT_ATTEMPT3`。已改为 v4（文件 SHA `f4d238b9…0ff6`；v3 原文存于 `TIMELIMIT_AMENDMENT_DRAFT_V3.md`）：
  - 用全部进度证据区分"H 已达到 / 可证明未完成 / 无法确定"，判定顺序分成四支；
  - 记录一致性 G 适用于所有截止路径；
  - 尾段措辞与 D3 对齐；
  - "没有 training/ 目录"须由 readback 正面记载。
  自查表 `SELF_CHECK_TIMELIMIT_V4.md`，派发文本 `CODEX_REVIEW_DISPATCH_TIMELIMIT_V4.md`。
- 10:02（本地）时限修订第 4 轮复审：BLOCK，1 项。进度规则 (ii) 差一步：训练器先把一步记为完成，再把它的行放入缓冲，所以未写出的已完成步最多有 50 步。原文存于 `CODEX_REVIEW_TIMELIMIT_ATTEMPT4`。已改为 v5（文件 SHA `2608d408…f4d1`；v4 原文存于 `TIMELIMIT_AMENDMENT_DRAFT_V4.md`）：(ii) 改用 N_s + 50 < H；文件干净地停在 19,150 步的情形判为"无法确定"；E 同步修改；自查表更正了 v4 中的错误一行。派发文本为 `CODEX_REVIEW_DISPATCH_TIMELIMIT_V5.md`。
- 2026-11-10 10:4x（本地）监控：lraw1002 第 2 次放行在训练前因显存不足被退回（exit 3，状态 PENDING_READMISSION_GPU_REFUSED_BEFORE_TRAINING），已用 2/5 次放行；最近一次准入判断空闲 8,431 MiB < 需要 10,240 MiB，等待中。
- 2026-11-10 12:01（本地）监控：lraw1002 第 3 次放行，状态 RUNNING（前两次在训练前因显存不足退回）；其余 10 条排队，7 条 CHILD_FAILED（6 条 B 和 lraw1001）。
- 2026-11-10 13:49 每小时监控：lraw1003 PENDING -> RUNNING（L 运行开始）；计数 CHILD_FAILED 7 / PENDING 9 / RUNNING 2；距 72 h 窗口结束约 38.3 h。
- 2026-11-10 14:37 每小时监控：lraw1003 RUNNING -> PENDING_READMISSION_GPU_REFUSED_BEFORE_TRAINING（exit 3，训练前因显存不足拒绝，等待重新准入）；lraw1002 运行中 update 2550；距窗口结束约 37.5 h。
- 2026-11-10 18:37 每小时监控：lraw1002 RUNNING -> CHILD_FAILED（exit 2）。最后一次读数为 update 4150（09:24Z），时间和 6 h 上限（约 09:56Z）吻合，原因要到 readback 才能确认。现在没有运行中的 run；计数 CHILD_FAILED 8 / PENDING 9 / 等待重新准入 1；距 72 h 窗口结束约 33.5 h。
- 2026-11-10 21:00 每小时监控：lraw1003 PENDING_READMISSION_GPU_REFUSED_BEFORE_TRAINING -> RUNNING（L 运行重新放行，约 11:42Z 起）。12:54Z 读到 update 5950，第 5760 步的 V0_ADE 为 0.80。计数 CHILD_FAILED 8 / PENDING 9 / RUNNING 1；距 72 h 窗口结束约 31.2 h。
- 2026-11-10 22:00 每小时监控：lraw1003 RUNNING -> CHILD_FAILED（exit 2）。最后读数是 12:54Z 的 update 5950；13:40Z 的探针里已经没有它的 run-one 进程。原因要到 readback 才能确认。现在没有运行中的 run，最近一次准入判断是 13:18:58Z 的 WAIT（GPU 空闲 2,570 MiB，需要 10,240 MiB）。计数 CHILD_FAILED 9 / PENDING 9；距 72 h 窗口结束约 30.3 h。
- 2026-11-11 00:35 决定（用户："清不清我听你的"）：243 上遗留的 walk3 测试 watchdog（PID 1448653，标记 a4_dr_qout1003_k3:1:d7e0…，修复前的 supervisor）不动它，让它到时自行退出。只读核对结果：origin 421739.78，remote_hard 72960，按服务器单调时钟还剩约 10.4 h，预计北京时间 11-11 10:57 前后到 term 后退出，远早于批次窗口结束（11-12 04:10），不会影响届时的 readback 探针。它退出后，核对身份再清理测试根目录 a4_dr_qout1003_k3 和 a4_dr_bundle（243），放在 11:00 后的第一次每小时检查时做。
- 2026-11-11 10:08 监控（上一次每小时检查之后，我连续工作了很长时间，中间漏掉了几次每小时检查；这次补做）：lout1001 PENDING -> CHILD_FAILED（exit 2）；lout1002 PENDING -> RUNNING（01:58Z 时 update 250）。lout1001 是在两次检查之间被放行并结束的，具体原因要等 readback。计数 CHILD_FAILED 10 / RUNNING 1 / PENDING 7；距 72 h 窗口结束约 18.0 h。
- 2026-11-11 04:2xZ 清理 243 上 walk3 的测试遗留：只读探针 s243p_cl3t1 检查为 CLEAR（看门狗 1448653 已不在）；cleanup_walk3_243_v1.py 只运行一次。没有任何进程带该标记，收据、目录身份和 launch 标记全部一致，已删除 a4_dr_qout1003_k3、a4_dr_bundle 和该次 replay 的收据，没有发任何信号。报告存于 POST_20261110_FORMAL_CHAIN_V1/CLEANUP_WALK3_243_v1_REPORT.txt。
- 2026-11-11T07:37Z 每小时检查：lout1002 RUNNING → CHILD_FAILED（exit 2），lout1003 PENDING → RUNNING。计数 CHILD_FAILED 11、RUNNING 1、PENDING 6；距 72 h 窗口结束约 12.5 h。
- 2026-11-11T08:37Z 每小时检查：lout1003 RUNNING → PENDING_READMISSION_GPU_REFUSED_BEFORE_TRAINING（exit 3，训练开始前因显存不足退回，等待重新准入）。最近一次准入判断 07:39:49Z 为 WAIT：可用 9,519 MiB，需要 10,240 MiB。计数 CHILD_FAILED 11、待重新准入 1、PENDING 6；距窗口结束约 11.5 h。
- 2026-11-11T09:37Z 每小时检查：lout1003 重新准入，PENDING_READMISSION_GPU_REFUSED_BEFORE_TRAINING → RUNNING（09:34Z）。计数 CHILD_FAILED 11、RUNNING 1、PENDING 6；距窗口结束约 10.5 h。
- 2026-11-11T10:37Z 每小时检查：qraw1001 PENDING → RUNNING，与 lout1003（update 6700）同时运行。计数 CHILD_FAILED 11、RUNNING 2、PENDING 5；距窗口结束约 9.5 h。
- 2026-11-11T13:05Z 每小时检查（12:3xZ 那次因会话忙被跳过，13:0xZ 补跑）：lout1003 RUNNING → CHILD_FAILED（exit 2）；qraw1001 RUNNING → CHILD_EXIT0（exit 0，本批第一条正常结束）；qraw1002、qraw1003 PENDING → RUNNING。计数 CHILD_FAILED 12、CHILD_EXIT0 1、RUNNING 2、PENDING 3；距窗口结束约 7.1 h。监控在 13:01Z、13:02Z 各跑了一次（第二次是我误触发，只读，两次结果一致）。
- 2026-11-11T14:15Z（台北 22:15）10 分钟检查：qout1001、qout1002、qout1003 PENDING → NOT_STARTED_DEADLINE（准入截止已过，调度器当场标记）。qraw1002（update 10550）和 qraw1003 仍在运行；它们结束后批次即进入终态。距窗口结束约 5.9 h。
- 2026-11-11T14:27Z（台北 22:27）10 分钟检查 SSH 失败（exit 255）：VPN 显示已连接，但 243 和 241 都 ping 不通（隧道失效）。执行 rasdial NEWSLAB442 /disconnect 后重连，两台恢复可达，随即重跑只读监控。
- 2026-11-11T14:48Z（台北 22:48）提前完成 READBACK_CHECKLIST_V7 第 1 步（停止 D0 预热 w0658）。
  - 用户批准原话（约 22:47 台北时间）："可以"。
  - 原因：243 读盘争用（io full avg60 约 20%，可用内存约 500 MB，交换区已满），qraw1002/1003 降到每分钟约 10 步；另一主线 seed1 的 4 个数据进程从 13:39Z 起在读盘。
  - 过程：VPN 记录 wsv7a 通过；探测 s243p_ws7a 结论为 CLEAR，INSPECTION 已写；warm_stop_v7.py stop w0658 s243p_ws7a 结果为 STOPPED_AND_RESCAN_EMPTY（stop 0，独立复扫 0）。记录在 SERVER_SANITY/warmstop7_stop_w0658_s243p_ws7a。
  - 独立探测 s243p_ws7b：预热进程及其子进程都已退出；其余进程与另一主线 PID 集合不变。
  - **readback 时第 1 步已经完成，不再重复，从第 2 步（重测时钟）开始。**
- 2026-11-11T18:13Z（台北 02:13）10 分钟检查：qraw1002 RUNNING → CHILD_FAILED（exit 2），时间与其 6 h 上限（约 18:09Z）吻合。qraw1003 仍在运行（update 10650，上限约 18:24Z）。计数 CHILD_FAILED 13、NOT_STARTED_DEADLINE 3、CHILD_EXIT0 1、RUNNING 1。
- 2026-11-11T18:37Z（台北 02:37）每小时检查：qraw1003 RUNNING → CHILD_FAILED（exit 2，到 6 h 上限）。**BATCH_TERMINAL**：CHILD_FAILED 14、NOT_STARTED_DEADLINE 3、CHILD_EXIT0 1，没有 PENDING 或 RUNNING。开始委托的 readback；第 1 步（停 D0 预热）已于 11-11 14:4xZ 完成，从第 2 步做起。
- 2026-11-11T18:38Z（台北 02:38）第 0 步：batch_state 已无 PENDING/RUNNING，但探测 s243p_rb0 看到我们批次的 watchdog（PID 4003914，supervisor v14 watchdog）仍在。v14 的 watchdog 在终态后的那次清点若不确定，会一直睡到 term 截止（约等于窗口结束 20:10Z，台北 04:10）才做最后一次检查并退出；这正是 v15 修复的行为。按清单第 0 步继续等待，不发任何信号。计划 04:15 起每 10 分钟查一次，watchdog 退出后即做第 2 步。
- 2026-11-11T23:58Z（台北 07:58）补充说明：02:38 之后计划的检查都没有触发（会话停了约 5 小时），07:54 恢复后接着做。第 0 步：探测 s243p_rb0b 确认我们批次的进程全部退出（看门狗已在 term 截止后自行退出）。第 2 步：时钟条目 scaleout_clock_remeasure_rb1112a。preparer v5、gate v7 init/open、runner v8（一次 SSH，exit 0，stderr 0 B）、close；验收：偏移 -165 s，往返 0.562 s，-196 ≥ -300 通过；record-result PASS，策略 SHA 7642fbff…01ae0。审批字段按委托填写，并写明不是用户的再次确认。VPN 记录 rbclk1，探测 clock_20261112T0758 为 CLEAR。
- 2026-11-12T00:01Z（台北 08:01）第 3、4 步：VPN 记录 rbrd1；探测 s243p_rbrd1 为 CLEAR；执行器 v13 readback（API_REVIEW_ATTEMPT4，时钟 rb1112a）跑完全程，一次 SSH，exit 0。**停止条件触发**：
  - verified.outcome = **UNRESOLVED**（不是 COMPLETE）；reconcile_state = **NOT_COMMITTED**；目标仍是 LAUNCHED，没有释放。
  - 服务器端 state.status 为 COMPLETE，18 条 run 的证据都已返回（run_evidence 18 条，batch_result.json 也在），但 completion_absent=true、watchdog=null；readback 自己的清点结果为 unknown=2。
  - 按委托：不重试、不清理，保留现场，通知用户。执行记录在 EXECUTION_V13/a4_diagb_readback_1109/R20261111T235854597_363e，日志 READBACK_RUN_20261112.log。
- 2026-11-12T00:16Z（台北 08:16）修订 v5.4（用户授权"1"；之后"要，请你自主推进，不用问我"）：
  - 只读排查：watchdog.json 在服务器上不存在。v14 看门狗到 term 截止后，写入时限已过，没能写出记录。
  - 新增 original_certification_v1：用 readback 之后新做的探测 s243p_cert1，代替看门狗记录和清点为空这两项证明；验收器 COMPLETE 路径的其余检查原样执行。认证记录 a84c8379…1d47。
  - 第一版的错误：分类器拿不到验收器生成的逐条核验行，曾一度得出 STOP_3_4_3（保留为 STATE1_BEFORE_FIX.json）。改为 certified_acceptance 后结果正常。
  - 原批次分类（经原站点进程，结果 COMPLETE，已认证）：
    - B 组 6 条为 DEFINITE_FAIL（非有限梯度）；
    - L：lraw1001/1002、lout1001/1002 为第一类（被自身上限截断）；lraw1003 为 DEFINITE_FAIL（第 6,978 步非有限梯度）；lout1003 为 DEFINITE_FAIL（超出训练输出预算，另有 9,600 步的退化警报）；
    - Q：qraw1001 PASS；qraw1002/1003 为第一类；qout1001–1003 为第三类（未启动）。
  - 真实混合站点 amended_state（实时策略，不做 mock）：L 出局，Q 待定，**NEXT_ATTEMPT(qraw1002, 1)**。
  - v5.4 已交 fable-5.2（API）复审。
