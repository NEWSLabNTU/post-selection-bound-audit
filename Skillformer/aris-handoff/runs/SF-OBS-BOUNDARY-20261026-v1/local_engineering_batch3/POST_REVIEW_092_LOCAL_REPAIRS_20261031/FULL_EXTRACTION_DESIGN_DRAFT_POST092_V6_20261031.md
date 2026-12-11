# D0/V0 与 A 输入全量提取设计草案 v6（092 后，不可执行）

状态：`DOCUMENT_ONLY / NOT_AN_EXECUTION_REQUEST / PENDING_CROSS_FAMILY_REVIEW`。

本稿继承 v5（`FULL_EXTRACTION_DESIGN_DRAFT_POST090_V5_20261031.md`，SHA-256 `108c8def3f0a9339f4ad4c37d7e64cefe7f6023968c19aadf20eca3af88b26c4`）的冻结角色门禁、资源公式、四城市地图门禁、stat 白名单、标定顺序、另一主线隔离规则、父级回执、显式重跑和 finalizer 边界。本稿只修订 Claude 复审 092 指出的规模化监督器、账本、worker 和本机/服务器职责。

本稿不含服务器命令、批次计划或可执行请求，不授权连接服务器、stat、地图复查、提取、loader、真实/mini 数据读取、安装、GPU、模型或科学分析。

## 1. 监督器 v5：输出上限必须逐父日志传入

`proc_io_supervisor_v5.py` 保留 v4 的 subreaper、`waitid(WNOWAIT)`、预先打开的 `/proc/PID/io`、`wait4` 交叉核对、有界 TERM/KILL、`group_clear` 和 PID 复用披露。唯一资源语义变化是：

- 增加必选 `--output-bytes-limit`；必须是正整数；
- `read_bytes = S_i + M_i + 2 GiB` 与 `rchar = 4(S_i + M_i) + 512 MiB` 不变；
- 输出上限仍由 `grid_points + max(8, ceil(5%))` 和角色单记录规划字节数推导，但现在由批次计划逐父日志传给监督器，不再固定 64 MiB；
- v5 写 `skillformer_proc_io_supervisor_receipt_v5`。`formal_parent_receipt_v3.py` 接受该格式；父级工程回执的数据结构仍为 v2，因而账本 v2 的终态校验不变。

## 2. 每个角色只有一本完整账本

每个角色只初始化一次 ledger v2，revision 0 的父日志必须精确等于冻结 `parents.csv` 中该角色全集：D0 174、V0 133、A 45。批次不再创建子集账本。

每个批次计划必须 pin 当前 ledger 的绝对路径和 SHA-256。驱动在创建批次输出前验证完整 SHA 链、冻结 SHA、parents SHA、角色和父日志全集；计划中的每个父日志必须处于 `NOT_STARTED`。批次只在同一本账上追加 revision：

1. `NOT_STARTED → RUNNING`；
2. 成功时 `RUNNING → ENGINEERING_ACCEPTED`，终态 pin 本机保存的 canonical 父级回执；
3. 任一失败时 `RUNNING → FAILED_PRESERVED` 并立刻停批；
4. 失败后的重跑仍须单独 pin 用户批准记录，不能自动重试或覆盖历史。

批次完成只表示本批计划父日志接受；只有角色全集全部为 `ENGINEERING_ACCEPTED`，全角色 finalizer 才可能运行。ledger 与 policy 的权威副本留在本机。未来 finalizer 的跨主机 staging 必须另写、另审、另批；本稿不把本机路径假装成服务器路径，也不授权 finalizer。

## 3. 首个已验收 D0 如何进入同一本账

父日志 `2021.05.14.00.01.18_veh-30` 不重跑。它以已有工程提取目录标签 `first_d0_extract_v1_20261031_attempt1` 作为待批准的 ledger `attempt_id` 候选，并绑定原 request SHA `51a9eb19fca32dec6a3b79a1461e9a9e46e60540a08e460cf01a1a48b4f79e79`、原 policy SHA `f28110e5c29bffb055bcdba496df931324922188b2101c7e94dc97fc75ee3223`、086 回复 SHA `267045c8c4c6c364f08774c6967fd8339debadb366a4d79430d55cd0d4031b44`。

导入前仍需一份单独批准的 metadata-only 请求：在原运行目录上用已验收白名单证据、stat/map 报告和已登记 stderr 判断生成父级回执；只 stat manifest 所列数组身份，不打开数组，不运行 loader，不重跑提取。回读 canonical 回执后，本机依次写 `NOT_STARTED → RUNNING → ENGINEERING_ACCEPTED` 两个 transition，均使用上述原 attempt/request/policy 身份。任一 SHA、inode/size/mtime、manifest 或身份不符即停止，D0 条目保持 `NOT_STARTED`；不得改成新 attempt、不得自动重跑。候选 attempt ID 和该导入请求仍需用户明确批准，本稿本身不执行导入。

## 4. 本机驱动与单次 SSH worker

`formal_scaleout_driver_v2.py` 在本机 WSL 运行，不读取本机 `/proc` 冒充服务器压力。每个父日志只启动一个绝对路径 `ssh` 进程，`shell=False`；同一时间最多一个。policy、批次摘要和权威 ledger 全部留在本机。

SSH 内运行 `formal_scaleout_remote_worker_v1.py`：

- 读取 SHA-pinned、canonical 的单父日志 remote request；核对 driver 传入的所有逐父日志上限；
- 在服务器读取 load1、MemAvailable、I/O PSI；硬闸保持 load1≤24、MemAvailable≥8 GiB、some avg60≤10、full avg60≤5；启动闸保持连续两次 some avg60≤2、full avg60≤1，间隔 30 秒，最长等 1,800 秒；
- 核对距离下一主线动作的固定停止线和“单父日志输出 cap + 8 GiB”磁盘余量；
- 按固定包装链运行 supervisor v5，父任务总等待上限 1,080 秒，内层提取仍由 900 秒 timeout 兜底；
- 不重试、不清理失败目录。

worker 成功后只向 SSH stdout 返回一个 canonical envelope；SSH stderr 成功时必须为空。本机驱动验证 envelope、服务器闸门、回执身份和控制 SHA，保存 canonical 回执副本后才推进账本。

## 5. stderr 自动判定的唯一白名单

提取 stderr 只允许两种情形：空文件，或首个 D0 已回读的两行 warning block 的整数次逐字重复。该 block 包含完整环境路径、`utils.py:413`、warning 文本、源码行、空格和换行；本地回归已核实首个 D0 恰为 76 次重复。

空文件写 `EMPTY`；精确重复写 `REVIEWED_NONFATAL` 和次数。多一个/少一个字节、不同路径/行号、额外 warning、traceback 或任意其他 stderr 都拒绝生成接受回执，写失败记录并停批。这个自动判断只是工程白名单，不是科学分析。

## 6. 冷却、截止与断线

- 一个父日志终止后，本机至少等 60 秒才允许下一个；真正能否启动仍由下一次 SSH 内的两次服务器 PSI 读数决定；
- 到 start deadline，或距离另一主线 preflight/launch 的停止线后，不再启动新父日志；另一主线动作前至少 30 分钟必须没有本线新任务启动，已有父任务按既定边界结束；
- 本机必须在线。SSH 断线只影响当前父日志：本机将其记为 `FAILED_PRESERVED` 并停批；不重连、不清理、不自动判成功；
- 远端 supervisor/内层 timeout 提供 900/1,080 秒有界收敛。断线后若结果未知，必须另批只读残留/证据核查，不能依据本机 SSH 返回值猜测成功。

## 7. 首批与后续门槛

前 10 个父日志仍按“小到大、先覆盖四城、最后最大”的标定顺序，并包含每个角色的大父日志；每城地图复查仍用该城 D0 中等父日志。标定报告逐条记录 rchar、物理读盘、输出字节、最大 RSS、墙钟、启动/提取阶段可分离部分和 PSI 冷却。

当前实现和 39 项合成测试只证明工程路径可进入复审。fresh/cross-family 复审 PASS、工具重新 SHA-pinned、首个 D0 导入方案和实际批次请求分别获用户批准之前，不得上传新工具、生成可执行全量请求或运行任何真实父日志。
