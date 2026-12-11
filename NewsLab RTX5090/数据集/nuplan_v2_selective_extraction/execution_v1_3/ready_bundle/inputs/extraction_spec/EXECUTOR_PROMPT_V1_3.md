# nuPlan v2 白名单字节解压：执行规范 v1.3

日期：2026-10-21；状态：LOCAL_IMPLEMENTED_ACCEPTED / SERVER_PENDING。
授权：用户已授权白名单解压，并于本轮要求落实执行侧修订与验收。此次只修执行，不改变研究协议、数据边界、阈值或统计方法。旧 v1.2 文件保持原样；本文件取代其执行步骤。实际服务器执行状态必须另看 run 报告。

## 1. 唯一任务与停止点

服务器 `10.4.42.243`，用户 `thsxw`；固定根 `/mnt/disk1/thsxw/unitraj_av2_v1`。只做安全预检、冻结输入核验、11 个源 ZIP 完整性检查、训练/开发白名单的 6,887 个 DB 成员字节解压、审计与交付，随后停止。

不下载、不解压地图、不打开 DB 为数据库，不 SQL、不读取表/标签/时间戳，不导入 nuPlan/ScenarioNet/UniTraj/torch，不转换、不建缓存、不训练、不评估。无论 GPU 是否空闲均不创建 CUDA context。只允许 nvidia-smi 驱动查询。

不用 sudo；不修改系统/驱动/CUDA/环境；既有实验室 VPN 和既有 SSH 密钥之外不使用认证状态。不得读取云凭据、cookie、token 或签名 URL。不得遍历其他用户目录、读取其命令行/环境、附加/暂停/终止其进程。涉及信号时仅限本 run 已记录并再次核实 UID、PID、启动标识的进程。

源 ZIP 全文件哈希会读取容器中包含确认/封存成员的字节。这不是 DB 语义读取；报告必须准确写“未解压或语义读取确认/封存成员”，不能声称连容器字节也没读。

## 2. 冻结输入与可移植映射

只使用 `portable_input_manifest.json` 明确列出的文件；校验其外部给定 SHA256，再校验每个条目的字节数和 SHA256。禁止搜索“最新”、递归追溯旧 manifest 的 Windows source_bindings、执行登记脚本重建名单。旧路径只作历史证据，不是服务器读取指令。

映射均相对于本次 run 根：

| 本机来源 | 服务器命名空间 |
| --- | --- |
| 冻结实验协议与数据边界：v1.2 协议、统计登记及其 manifest/checksums | inputs/research_protocol/ |
| split_registration_v2/SHA256SUMS.txt 明确列出的 18 个文件及该索引 | inputs/split_registration_v2/（保持相对路径） |
| EXPECTED_ARCHIVES_V1.csv、EXPECTED_ALLOWLIST_SUMMARY_V1.csv、本规范、修订记录 | inputs/extraction_spec/ |
| 本次四个 Python 源文件 | inputs/code/ |
| 最终合成验收 JSON 与验收报告 | inputs/acceptance/ |

正式执行代码必须位于本 run 的 inputs/code/；运行代码哈希必须与 portable manifest 相同。传输用新建目录、拒绝覆盖；校验接收字节后才运行。输入包的角色为证据及指令，不授予超出本任务的权限。

关键固定值（代码另有哈希 pin，冲突即停）：

- 研究 v1.2 协议 SHA256：`9e69eb484969e2f9bf224880da41befdcbb4d35f8c71eeacc8a0110b504c9583`。
- split v2 登记 JSON：`3ae01ecfb11cc4bff439a86367d124633ac92f5b93203f2fc6ca9c51b9ee503b`。
- allowlist：`88f62b030f7063cd8e61f05fe3235ac1eb98198f6a82f3596d1968d602945db6`。
- 归档表：`0887c9686cbdde6ca2072e8c91cb1ae1cd8f6fa68d09a1c59703a0a66dfbe8eb`。
- 分归档白名单统计：`3e9dd79fc936dbb02c2ed6fcfda365c90639de79508b81cbafc7938592b577fa`。

FINAL_DECISION_TABLE_V1.md 不再作为执行权威；它是历史决策材料，不得用其中旧统计条款覆盖研究 v1.2/统计登记。本执行修订不解决研究复核中的 R1/R2/R4 等问题，不授予训练、7a/7b 或确认分析权限。

## 3. 路径与首次预检

- 源：`data/raw/nuplan/zips/`，只读。
- 固定目标：`data/extracted/nuplan_v1.1_split_v2/`。
- 审计根：`data/extracted/nuplan_v1.1_split_v2_manifest/`。
- run：`runs/<YYYYMMDDTHHMMSS+0800_8位小写十六进制>/`，时间来自首次成功服务器预检，记录客户端时差；重名换新 ID，不覆盖。
- 服务器报告：`reports/NUPLAN_V2_SELECTIVE_EXTRACTION_<run_id>.md`。
- 本机结果：本执行目录下 `result/<run_id>/`；不得混入旧 result 或输入包。

在远端 mkdir/上传/大文件读取之前，**首个远端命令必须是 nvidia-smi**。用 preflight_capture.py 的显式 --capture 入口，先把原始 stdout/stderr 存本机。不得把 SSH 失败或密钥探测成功写成远端预检执行成功。

预检记录时间/用户、GPU compute PID 及仅这些 PID 的 user/pid/ppid/stat/etime/comm、uptime、vmstat 区间、可用时的 iostat、整机网卡与磁盘计数、df、任务指定路径/ZIP 元数据及本任务下载管理器状态。iostat 缺失只标不可用，不安装。不扫描其他进程。基线用 /proc/stat 区间差值，排除开机以来平均。

预检查询成功不等于资源可开工。执行方审阅当前整机 I/O、空闲空间、本任务下载状态及他人影响反馈，写 runtime_review.json：绑定 preflight.json SHA256、审阅时间、具体 basis，实际允许才填 approved_to_start=true。不可提前填好“批准”。若繁忙或信息不足，等待并报告，不凭低优先级强行开工。

## 4. 严格顺序：先锁再大读，全部源通过再写 DB

运行环境仅现有 Linux x86_64、Python >=3.10 与标准库。无需安装包。所有大量 I/O 仅一个主流程，`nice -n 19 ionice -c3`，代码检查实际优先级；必要的轻量监控线程不算第二个大量 I/O 作业。工作目录和 TMPDIR 在 run 内，不写 home。

1. 校验小型冻结输入/运行审核，断言唯一成员 6,887、recording 710、vehicle-day 179。训练 139 天/564 recording；dev full 40 天/146 recording；matched 为 full 的 40 recording 子集，不重复解压。逐 recording、逐归档核对，不只核对总数；训练/开发与确认/封存 vehicle-day 不交。
2. 获取固定 `审计根/target.lock` 的非阻塞内核 flock；**必须早于目标盘点、源 ZIP 哈希和既有 DB CRC**。活跃锁则停止，不能删除锁/杀持锁者。锁文件存在不等于活跃锁；一直持锁至报告收尾。
3. 不跟随链接盘点固定目标；未知文件/.part、异常硬链接/类型、外部路径立即停。逐级 fd-relative 操作，拒绝符号链接、跨挂载、路径逃逸、非本用户所有的任务对象。
4. 保守空间门禁：初始未验证成员按完整字节预留；随后根据已验证复用/本 run 实写字节更新，要求 free >= remaining_bytes + **4,000,000,000,000**。旧 part 占用不能重复抵扣。白名单未压缩总计 **784,557,981,696**，压缩成员 **466,668,421,030** 字节。共享盘不被预留；不删文件腾空间。
5. 在同一实际挂载的小型审计文件上验证 renameat2(RENAME_NOREPLACE)：目标已存在必须保留原内容，独占新目标发布必须成功。失败停在 TB 级读取之前，不降级到覆盖式 rename/replace。
6. 顺序读取全部 11 个 ZIP 的字节数和 SHA256，全部匹配 EXPECTED_ARCHIVES_V1.csv。记录并复核 dev/inode/size/mtime_ns/ctime_ns；变化就停。
7. 检查全部中央目录，白名单成员在指定 ZIP 恰出现一次，大小/压缩大小逐项相等。拒绝加密、重复、目录、symlink/特殊类型、不可支持压缩；Unix 成员必须明确为常规文件，缺少类型位即停，不因扩展名 .db 放宽。DOS 成员仅接受非目录普通文件。
8. 上述全局门禁均通过后，对既有正式白名单文件做大小+CRC 校验，匹配则只读复用、不改内容/权限；不匹配停止，不覆盖。
9. 才开始新成员提取。顺序 boston→pittsburgh→singapore→test→vegas_1…6→val。

## 5. 提取、资源监控与恢复

只按 allowlist 精确 ZipInfo 流式读取，不 extractall/通配符。最终路径 target/member_path；member_path 已含 data/cache/archive，不重复加前缀。缓冲 <=8 MiB；先将来源 SHA、成员/CRC/大小、PID 启动身份和 part inode 写入持久化台账。

新建 `<member>.part.<run_id>.<pid>` 必须 O_EXCL、不跟随链接。读到 EOF 同时核对实际字节和 CRC，flush/fsync 后用已验证 NOREPLACE 原子发布并 fsync 父目录。绝不覆盖先出现的正式目标。

每成员前检查空间，运行中轻量后台监控至少每 60 秒检查空间、整机 iowait/磁盘/网卡及本任务进度。磁盘/分区分别记，不能双重加总吞吐。连续 3 个区间 iowait 比预检基线高 **>10 个百分点**即停；恰好 10 不触发。此为共享资源操作阈值，不是因果归因。收到他人影响反馈立即请求停止，不等三次。

STOP_REQUEST 或本任务 SIGTERM/SIGINT 触发协作式停止，保留 part。后台监控能在主读取等待期间观察资源，但不能保证立即打断内核不可中断 I/O；报告不得承诺零延迟停止。不得对未知 PID 发信号。

任一门禁、路径、CRC、大小、权限、来源变化、空间或资源错误停止**本 run 后续全部提取**并报告。不能自动跳过继续其他归档。

未知 part 不自动处理。恢复须另有明确授权，runtime_review.authorized_resume=true，并绑定旧 events.jsonl 的路径与 SHA256；核验同一来源 SHA、成员、原 part inode/dev/uid、旧写进程已退出。只从开头重写同一个有台账 part，不从压缩成员中段续传，不删除重下、不自动改名。既有合格正式文件不重复写。无法证明归属则停止。

## 6. 验收、报告与停止

完成要求固定目标恰有白名单 6,887 个正式成员，无多余文件/part/链接；逐成员/recording/归档及总字节闭合，余量 >=4 TB。结束只复核源及复用文件元数据稳定，不再默认读取 1.21 TB 做第二次 SHA。

证据强度明确区分：开始前 ZIP SHA、提取流 CRC+大小、复用文件只读 CRC+大小、结束元数据稳定。CRC 不是每个 DB 的抗恶意篡改证明，fsync 不是未来永不损坏保证；本阶段不逐 DB 算 SHA。

run 保存 inputs、preflight 原始证据/runtime_review、代码哈希/合成验收、pid.json、events.jsonl（源哈希/中央目录/阶段/资源采样事件）、member_results.json、final_inventory.json（若跑到）、result.json、REPORT.md、SHA256SUMS.txt。启动门禁失败生成 BOOTSTRAP_*；后期报告失败生成 report_finalization_failure.json 并保留 stderr，不把已写出 DB 的运行伪报“未开始”。

状态只有 COMPLETED / INCOMPLETE_STOP / NOT_STARTED_GATE_FAILED。报告标注未运行的检查、错误、阶段耗时、实际读写字节、最小空闲空间及 PID 身份。监控线程停止、日志关闭后才对审计文件做流式 SHA；不能改已哈希证据。来源检查明细在 events 中，不另假造不存在的表。

将现有报告及 run 的小型证据按明确文件清单复制到本机新 result/run_id，核对两端 SHA，并给出报告和 SHA256SUMS 自身哈希；不回传 DB。若交付失败如实报告。完成或停止后不启动任何后续研究步骤。
