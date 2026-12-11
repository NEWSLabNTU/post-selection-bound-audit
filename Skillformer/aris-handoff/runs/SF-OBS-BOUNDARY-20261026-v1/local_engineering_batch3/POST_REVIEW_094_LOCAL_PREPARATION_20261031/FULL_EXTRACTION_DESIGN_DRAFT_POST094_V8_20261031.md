# D0/V0 与 A 输入全量提取设计草案 v8（094 后，不可执行）

状态：`DOCUMENT_ONLY / NOT_AN_EXECUTION_REQUEST / PENDING_CROSS_FAMILY_REVIEW`。

本稿继承 v7（SHA-256 `6076e993cfa509d725ab4ef087125aa919b0f16cb2a4a2755e9035197631b81e`），落实 cross-family 复审 094 的时钟与截止线两项 P3：把错误的 30 分钟文字改为代码已经固定的 48 分钟，并为服务器时钟约慢 4 分钟增加明确余量。旧稿原样保留。本稿不包含可执行批次请求，也不授权服务器连接、stat、地图、提取、loader、真实或 mini 数据、安装、GPU、模型或科学分析。

## 1. 已通过部分保持不变

`proc_io_supervisor_v5.py` 和 `formal_parent_receipt_v3.py` 已由复审 093 判 PASS。新父日志仍使用 supervisor v5、逐父日志 output cap 和 receipt v3；物理读盘及 rchar 公式不变。每个角色仍只有一本完整 ledger v2，只推进其中 `NOT_STARTED` 的父日志，任一失败立即停批且不重试、不清理。

## 2. 本机驱动固定为 Windows Python 3.9

驱动 v3 只能在 Windows CPython 3.9 运行，并且每个父日志只以 `shell=False` 启动：

```text
C:\Windows\System32\OpenSSH\ssh.exe
```

计划中的 argv[0] 必须与该绝对路径按 Windows 规范化后完全相同。Windows 分支不使用 `start_new_session`、`os.killpg` 或 POSIX signal；超时时调用 `process.kill()`，随后最多等待 10 秒。等待再次超时也必须形成失败记录并停批，不能无界等待。

单次 SSH 的本机上限固定为：

```text
1,800 秒远端启动闸等待 + 1,080 秒父任务上限 + 120 秒传输/清理余量 = 3,000 秒
```

远端内层提取仍为 `timeout -k 5 900`。本机 3,000 秒只负责覆盖同一 SSH 的完整生命周期，不放宽远端资源或提取时限。driver 测试必须在上述 Windows Python 3.9 上覆盖固定 ssh 路径、完整角色账本路径、`parents.csv` 路径门禁和 Windows 超时清理。

## 3. 远端 worker v2 的固定包装值

worker v2 除原有工具名称、fsize 和 output cap 绑定外，还必须拒绝下列值的任何偏差：

- `prlimit --as=8589934592`，恰好出现一次；
- 内层 `/usr/bin/timeout -k 5 900`，工具和三个参数均恰好匹配；
- supervisor v5 的 `--output-bytes-limit` 等于该父日志规划值。

服务器磁盘门禁统一采用“当前父日志 output cap + 固定 8 GiB reserve”。检查发生在启动闸通过之后、创建 attempt 目录和启动提取之前。因为并发固定为 1 且每个父日志开始前都重新检查，余量不足会保留既有结果、把当前批次关闭并等待用户决定；不预留整批最坏输出，也不因此重试或清理。设计和 worker 都使用这一口径。

## 4. stat 报告与地图报告的跨机传输

full-stat 的 canonical 报告按既有设计只回传本机，不写服务器；地图复查报告则产生在服务器。本机 driver 和服务器 worker 都需要各自本地可读、内容相同的证据，因此增加两个互相独立、都须用户单独批准的传输动作：

1. **stat-report-upload**：仅在 full-stat 验收 PASS 后，把已验收的 canonical stat 报告按原始字节上传到本线服务器的新 `.partial` 路径；finalize 校验完整 SHA、字节数、普通文件、非符号链接、单硬链接和 mode 400，再原子改名。本机报告 SHA、上传字节 SHA 和服务器回读 SHA 必须三者相同。不得重跑 stat。
2. **map-reports-readback**：对四城市已验收的固定地图报告做白名单只读回传；服务器脚本不得列目录或写文件，逐文件拒绝符号链接并限制大小。本机按原始字节保存，每份重新计算 SHA，并要求与服务器报告和原地图验收记录的 SHA 完全相同。不得重跑地图复查。

本机 batch plan 的 `stat_report` 和 `map_reports` pin 本机副本；每个远端 worker request pin 服务器副本。两侧路径可以不同，但同一证据的 SHA 必须完全相同。上述两个动作分别写请求、复审和用户批准；任何传输失败都不重试、不清理。

## 5. 首个 D0 的非重跑导入

`2021.05.14.00.01.18_veh-30` 的既有 supervisor receipt 是 v4 schema，因此导入必须固定使用 `formal_parent_receipt_v2.py`（SHA-256 `7bf5f506e6e3a9d3666ca827ea80d89a791b11f45ce01861cb725b9ca2c51357`），不能使用只接受 supervisor v5 的 receipt v3。

导入仍绑定原 attempt `first_d0_extract_v1_20261031_attempt1`、request SHA `51a9eb19fca32dec6a3b79a1461e9a9e46e60540a08e460cf01a1a48b4f79e79`、policy SHA `f28110e5c29bffb055bcdba496df931324922188b2101c7e94dc97fc75ee3223` 和复审 086 SHA `267045c8c4c6c364f08774c6967fd8339debadb366a4d79430d55cd0d4031b44`。单独批准的 metadata-only 导入请求生成 v2 父级工程回执；回读后才可在本机账本依次写 `NOT_STARTED → RUNNING → ENGINEERING_ACCEPTED`。不打开数组、不运行 loader、不重跑提取。

## 6. finalizer 的跨机方案（仅设计）

权威 ledger 链留在本机，服务器输出和硬链接只在本线服务器上。正式 finalizer 分四个另审另批的阶段：

1. **本机冻结 finalization manifest**：本机用 ledger v2 从 revision 0 验证到终态，要求角色全集均为 `ENGINEERING_ACCEPTED`；逐项核对 ledger 中的父级回执副本及 SHA。随后生成 canonical manifest，pin 完整 ledger 链各 revision SHA、终态 ledger SHA、每个父日志的 attempt/request/policy/receipt SHA，以及服务器输出身份清单。此阶段不连接服务器。
2. **只上传验证材料**：经单独批准，把 manifest、ledger revision 文件和父级回执副本以原始字节上传到服务器本线的新只读 staging 目录；服务器逐项回读 SHA、mode 400、单硬链接。上传材料不是权威副本，权威链仍在本机。
3. **服务器 finalizer**：经另一批准，服务器重新验证上传的 ledger 链、manifest 和每个服务器原生父级回执 SHA；逐个核对源输出的 inode、size、mtime 和内容 SHA。全部通过后才在新的 pending 聚合目录建立硬链接，验证聚合集合等于冻结角色全集，再原子发布。失败保留 pending 和报告，不覆盖既有目录、不自动重试。
4. **报告回读与本机闭环**：服务器生成 canonical finalizer receipt，包含终态 ledger SHA、manifest SHA、角色全集计数、每个硬链接的源/目标 inode 与内容 SHA。经单独白名单只读批准回传本机；本机核对 SHA 后，把它作为独立审计记录与终态 ledger 关联。它不改写历史 ledger revision。

因此：ledger 链在本机生成并首次验证；服务器对上传副本再验证；父级回执由每次远端 worker 在服务器生成并由本机保存 canonical 副本；硬链接只由服务器 finalizer 在本线新目录生成和验证。任何阶段都不能把本机路径当作服务器路径。

## 7. 截止、断线与批准边界

一个父日志结束后至少冷却 60 秒；每次新 SSH 内仍需连续两次通过 PSI 启动闸。`stop_before_mainline_seconds` 保持代码中已经固定的 `2,880` 秒，即距另一主线 preflight/launch 至少 **48 分钟**时才允许启动新父日志。

服务器时钟曾测得比本机约慢 4 分钟。首个真实批次及以后每份批次请求必须同时记录：`server_clock_offset_seconds`（服务器减本机，现有证据约为 `-240`）和固定 `clock_safety_margin_seconds=300`。用户给出的真实 `start_deadline_utc` 与 `next_mainline_action_utc` 在写入服务器 worker request 前都减去 300 秒；driver 与 worker 内部的 `2,880` 秒规则不改。这样本机 driver 最晚在真实主线动作前 53 分钟停止启动，服务器即使仍慢约 4 分钟也会在真实主线动作前约 49 分钟停止启动，保留约 1 分钟额外余量。若批次前无法取得可信时钟偏差，或测得服务器慢时钟绝对值超过 300 秒，则不启动并交用户决定，不能静默扩大容差。

SSH 断线或本机 3,000 秒上限触发时，当前父日志记为 `FAILED_PRESERVED` 并停批；不得重连、清理或凭服务器文件存在猜测成功，后续只能另批白名单只读核查。

当前 driver v3、worker v2 和本稿只进入本地合成测试与 cross-family 复审。复审 PASS、证据传输方案和首个 D0 导入分别获批之前，不生成或执行真实批次请求。
