# 执行提示词：nuPlan v2 白名单选择性解压 v1.2（已授权规范）

日期：2026-10-21（Asia/Shanghai）
状态：`AUTHORIZED_SPECIFICATION`。用户已批准相关修订，并指示“OK，开始执行吧”。本规范的授权范围为本批预检、完整性检查和训练/开发白名单解压；实际执行状态以run报告为准。
父版本：EXECUTOR_PROMPT_NUPLAN_V2_SELECTIVE_EXTRACTION_V1_1.md。旧文件保持不变。

## 1. 任务与不可越过的边界

连接 `10.4.42.243`，用户 `thsxw`，只用既有实验室VPN及既有SSH密钥。只做预检、冻结输入核验、6887个白名单成员的字节解压与完整性记录，然后停止。研究协议中的转换、数据资格检查、7a、7b等均不在本任务执行范围。

不使用sudo；不修改系统、驱动、CUDA或环境；不读取云凭据/cookie/token/签名URL，不下载任何对象。不遍历其他用户目录，不检查其命令参数，不暂停、附加或终止其进程。只允许停止本run实际启动且台账记录了PID与启动身份的任务进程；不能只凭旧PID文件发信号。

无论GPU空闲与否，本任务都不创建CUDA context、不分配显存、不运行GPU代码。允许nvidia-smi驱动查询。不得把DB作为数据库打开，不导入SQLite/nuPlan/ScenarioNet/UniTraj，不SQL、不读表/标签/时间戳。允许解压字节流和CRC32，不解压地图及白名单外成员。

11个ZIP容器的哈希和中央目录检查会读取包含confirmation/sealed成员的归档字节；这属于已授权的容器完整性检查。不得解压或解释那些成员载荷。报告应写“未解压/语义读取confirmation及sealed成员”，不能写成连容器字节也从未读取。

## 2. 权威输入

本机研究规范目录：
`D:\Codex\NewsLab RTX5090\冻结实验协议与数据边界\`

- `EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md` SHA256：
  `9e69eb484969e2f9bf224880da41befdcbb4d35f8c71eeacc8a0110b504c9583`。
- 本版研究 `FROZEN_MANIFEST_V1_2.json` 及 `FROZEN_SHA256SUMS_V1_2.txt`，以及STAT_INFERENCE_REGISTRATION_V1.md；用户批准记录见本次授权报告。统计实现验证仍待完成，不阻塞纯字节解压。
- 沿用 `FINAL_DECISION_TABLE_V1.md`；对统计实现是否完成以v1.2第7.3节及统计补登记为准，不用旧表绕过其门槛。

数据根：
`D:\Codex\NewsLab RTX5090\数据集\split_registration_v2\`

- 登记JSON SHA256：`3ae01ecfb11cc4bff439a86367d124633ac92f5b93203f2fc6ca9c51b9ee503b`。
- `splits/train_development_full_db_extraction_allowlist.csv` SHA256：
  `88f62b030f7063cd8e61f05fe3235ac1eb98198f6a82f3596d1968d602945db6`。
- 逐项核对该目录既有SHA256SUMS，禁止运行register_split_v2.py重新生成或“修正”名单。

本提示词同目录：

- `EXPECTED_ARCHIVES_V1.csv` SHA256 `0887c9686cbdde6ca2072e8c91cb1ae1cd8f6fa68d09a1c59703a0a66dfbe8eb`。
- `EXPECTED_ALLOWLIST_SUMMARY_V1.csv` SHA256 `3e9dd79fc936dbb02c2ed6fcfda365c90639de79508b81cbafc7938592b577fa`。
- 本提示词、提取规范 `FROZEN_MANIFEST_V1_2.json` 及 `FROZEN_SHA256SUMS_V1_2.txt`。

机器表是逐归档大小/哈希的唯一数值源，不再复制一张易漂移的手写表。任何表、登记或哈希冲突立即停止，不能择一继续。传输前本机先验证，服务器接收后再验证。

## 3. 路径、run ID和输入复制

服务器任务根：`/mnt/disk1/thsxw/unitraj_av2_v1`。

- ZIP：`data/raw/nuplan/zips/`（只读）。
- 固定解压目标：`data/extracted/nuplan_v1.1_split_v2/`。
- 审计根：`data/extracted/nuplan_v1.1_split_v2_manifest/runs/<run_id>/`。
- 报告：`reports/NUPLAN_V2_SELECTIVE_EXTRACTION_<run_id>.md`。
- 本机交付：`D:\Codex\NewsLab RTX5090\数据集\nuplan_v2_selective_extraction\result\<run_id>\`。

run_id由首次服务器预检的时间换算Asia/Shanghai后生成，格式 `YYYYMMDDTHHMMSS+0800_<8位随机十六进制>`。记录原服务器时间/时区与客户端时间差。若目录名存在则重新生成未用ID，不覆盖。DB目标不含run ID，以便核验后复用。

CSV的member_path已经包含 `data/cache/<archive>/<filename>.db`。最终路径严格为 `target_root/member_path`，不得再次添加archive前缀，也不得扁平化。所有源和目标须lstat/逐级解析，拒绝符号链接、越出任务根、异常硬链接写入目标或不同挂载文件系统。以目标所在挂载的可用空间为准，同时确认与/mnt/disk1相同；不遍历任务根外的链接。临时文件、TMPDIR、工作目录都在本run目录/固定目标内，不写home。

inputs分开保存：
```text
inputs/research_protocol/
inputs/split_registration_v2/
inputs/extraction_spec/
```
复制各manifest明确列出的文件及需要的清单；保持原相对路径，先独占临时名，核验后无覆盖发布。不要对整个父目录递归拷贝以带入无关文件。两个FROZEN_MANIFEST放在各自命名空间，不能覆盖彼此。只有新副本验证通过后才可改为文件0444/目录0555，不能修改旧输入或源文件权限。代码必须显式使用本次已验证路径，不搜索“最新”文件。

## 4. 第一动作和安全预检

首次服务器命令先运行nvidia-smi，再运行以下轻量查询；在创建远端目录、上传文件或大文件读取之前，把SSH stdout/stderr先捕获到本机的预检记录。预检完成后才能创建run目录并传入原始记录。若连预检都失败，就在本机报告，不强行创建远端目录。

依次记录：

1. nvidia-smi；date（含时区）、hostname、id、pwd；
2. GPU compute PID列表，仅对这些PID查user/pid/ppid/stat/etime/comm，不查完整cmdline或环境；
3. uptime、vmstat 1 5、iostat -xz 1 5；iostat缺失只记不可用，不安装；
4. 网卡汇总、df -B1与df -h /mnt/disk1；
5. 本任务既有下载管理器PID/完成状态，旧runner已停止不算失败；只读，不发送信号；
6. 本任务ZIP/目标/审计目录元数据，不扫描别人目录。

GPU占用只是记录项；本任务没有GPU负载。预检I/O明显繁忙时记录并等待另行安排，不能以nice/ionice为理由忽略共享资源影响。基线采样排除vmstat/iostat第一条“开机以来平均”，统一用后续区间的iowait平均；采样口径写入日志。

本任务从大ZIP哈希、预存在DB的CRC检查到解压，全程只有一个大量I/O作业，用nice -n 19 ionice -c3。先确认priority已实际生效，不以提权解决失败。实时采样和日志小进程可并存；“单进程”限制针对大量读取/解压工作，不应禁止必要监控。

## 5. 本地脚本审查与全局门禁

先保存实际脚本、版本和SHA256；运行后不可改写。脚本必须区分preflight/validate/extract/report阶段。执行前在本机临时的合成ZIP上测试路径逃逸、重复成员、CRC错误、既有目标/符号链接、空间不足和中断恢复；测试用假字节，不用任何真实DB。此为执行阶段的代码验收要求，本次规范冻结不代表这些测试已完成；必须有实际验收记录才可运行真实提取。

在读取第一个真实ZIP载荷作提取前，必须全部通过：

1. 本机与远端冻结输入哈希、显式执行授权版本一致。
2. 白名单表头严格为 `split,vehicle_day,recording_id,archive,member_path,uncompressed_db_bytes,compressed_member_bytes`。
3. 6887行/唯一成员、710 recording、179 vehicle-day；split仅train_pool_v2或development_v2_full；逐recording成员/字节等于两个recording清单的并集，不仅比较总数。
4. 所有路径规范相对、.db结尾，无绝对路径、空组件、点组件、反斜杠、NUL；member前缀、recording、vehicle-day推导与CSV逐项一致。
5. train/dev与confirmation、sealed的vehicle-day均不交；matched只作为dev full子集，不重复解压。
6. 未压缩总计784,557,981,696字节，压缩成员466,668,421,030字节；逐归档全部等于EXPECTED_ALLOWLIST_SUMMARY_V1.csv；TOTAL行不当作归档。
7. 顺序流式计算全部11个ZIP的大小和SHA256，全部匹配EXPECTED_ARCHIVES_V1.csv后才能进入提取。记录读取前后device/inode/size/mtime_ns/ctime_ns；任何文件正在变化则停止。
8. 读取全部11个ZIP的中央目录：白名单成员在指定ZIP恰存在一次；大小、压缩大小一致；不接受目录、symlink或特殊成员；记录CRC32、压缩方式、header offset与类型信息。属性不足以判定类型时停止，不凭扩展名猜测。
9. 对固定目标做不跟随链接的元数据盘点。多余.db、未知.part、异常链接/类型在提取前停止，不先解压到结尾才发现目录无法通过完成核验。
10. 整个任务获得固定目标的单实例锁，锁放在任务审计根；已有活跃锁则停止，不杀持锁PID。不把“锁文件存在”当活跃，也不凭PID号判断归属。
11. 计算可复用成员后通过空间门禁。

首次执行前7和8是全局门禁。其失败状态为NOT_STARTED_GATE_FAILED，即未开始任何DB成员写出；允许已有审计日志。恢复run已存在的正式DB不是本run新写出，不改历史状态。

## 6. 既有文件、空间与共享I/O

既有正式白名单DB只按低优先级流式CRC32、字节数核验，匹配本次已通过SHA的ZIP中央目录才复用；不打开为数据库，不写它的内容/权限。记录inode和时间元数据并在结束时复核，任一不匹配停止。

`remaining_bytes` = 尚未验证为正式完成的全部白名单成员的完整未压缩字节之和。旧.part已占的空间由df扣除；不把其字节当作可免费续传容量，保守按完整成员预留。

要求可用字节 `>= remaining_bytes + 4,000,000,000,000`；4 TB为十进制保留余量，不是本任务配额。每个归档、每个成员开始前，以及运行中至少每60秒检查。运行中可从当前成员完整大小扣除本run已写的字节来更新remaining，但不得扣除未校验的其他.part。门槛失守立即停止写入并报告；检查间隙他人占盘仍有竞态，不能承诺共享盘空间被预留。不删除任何文件腾空间。

大量哈希/CRC/提取阶段至少每60秒记录整机iowait/磁盘/网卡与本任务进度；连续3次区间iowait比预检基线高>10个百分点则停止本任务工作。该阈值是保守操作触发器，不证明负载由本任务造成；收到他人影响反馈立即停止，不等3次。停机校验UID、PID和启动身份，保留日志与未完成文件，不碰其他PID。

## 7. 成员提取和无覆盖发布

只使用Python标准库zipfile或等价单流实现，按白名单精确路径和顺序提取。归档顺序：boston、pittsburgh、singapore、test、vegas_1至6、val。单次读写缓冲不超过8 MiB，不把整个DB/ZIP载入内存。所有ZIP只读打开，不能用通配符或extractall。

每个成员：

1. 写入前复核ZIP元数据、目标父目录和空间；把PID/进程启动标识、归档、成员、目标、开始时间及期望大小/CRC写入持久化事件台账。
2. 新文件用 `<member>.part.<run_id>.<pid>`，独占创建且不跟随符号链接。若已存在不覆盖。
3. 流式写入，累计实际字节与CRC32；完整读到成员EOF使ZIP库也完成CRC验证。flush、fsync并关闭后才能发布。
4. 只有实际大小及CRC匹配才发布为正式.db。必须是“目标若存在就失败”的原子发布，不能用会覆盖已有文件的os.replace/普通rename冒充。可使用已在合成测试验证的renameat2(RENAME_NOREPLACE)或同文件系统link+移除本任务临时名方案；后者仅在发布成功后移除该任务临时目录项，记录事件并同步父目录。
5. 发布与事件写入之间若中断，恢复时重新核验正式文件及台账，不只凭“完成”字样跳过。

中断不能从压缩成员中段续传。仅在明确授权恢复、同一成员与ZIP哈希一致、原.part的run/PID/inode/路径可追溯且不再有活跃写入者时，才可从开头重写该任务原.part；记录原长度和恢复run链接。新run无需强行更名旧.part；原始唯一文件名与跨run台账共同证明归属。陌生.part/正式文件冲突停止，禁止自动删除。已经通过核验的正式DB不重复写。

任一CRC、大小、路径、权限、IO、资源或来源变化错误发生后，停止本run的后续提取并报告，不自动继续别的归档。已完成文件保留；未完成文件保留。这样避免旧稿“只停该归档”与“后续不启动”的歧义。

## 8. 完成核验与证据强度

用元数据与本次实际校验结果核对：6887正式.db、相对路径恰等于白名单、710 recording/179日、总字节784,557,981,696，逐归档/逐recording统计一致；无额外.db、无残留.part、无symlink；空间≥4 TB。发现任何非本任务额外文件也不能删除以凑完成状态。

新输出依据源ZIP SHA256、成员大小/CRC与提取流CRC；既有输出依据大小/CRC复验。CRC32用于意外损坏检查，不是每个DB的抗恶意篡改证明；本阶段明确不逐DB算SHA256。fsync降低未落盘风险，但流式CRC不能证明写出后永不损坏。

末尾复核源ZIP的device/inode/size/mtime_ns/ctime_ns，与哈希时一致；有变化则停止，不能称来源未变。v1末尾“SHA仍一致”若要求新观测就需再读1.21 TB；v1.1不默认重复一遍。报告分别标出“本次开始前实测SHA”与“结束时元数据稳定检查”，不能声称做过未执行的结束SHA。这一节的取舍已随修订稿获批；若用户以后要求双次SHA，另登记额外IO成本后实施。

## 9. 报告、复制与停止

审计目录至少包含：

- preflight原始记录；三类inputs；脚本与代码哈希；合成ZIP验收结果；
- authorization_record（批准所执行规范的消息摘要、文件哈希、时间；不能自行伪造批准）；
- archive_prechecks（11个ZIP SHA/元数据/中央目录检查）；
- member_results（逐成员期望/实际大小/CRC、复用或提取、路径/PID/时间）；
- append-only events与PID启动身份；resource_samples；final_inventory；ASSERTIONS；
- run状态、异常/偏离、来源/输出完整性证据边界。

报告最终状态仅COMPLETED、INCOMPLETE_STOP或NOT_STARTED_GATE_FAILED，写明最小观测空闲空间、读取/写出总量和阶段耗时。提取前失败的报告允许部分字段为NOT_RUN，不能补假值。未做的完整性检查写明NOT_RUN。

停止工作进程并关闭日志后再对小型审计文件和报告生成SHA256SUMS，排除校验和文件自身与其他自引用项；文件列表相对于本run根，报告可复制一份到run根并核对一致。后续补充另建文件，不能改已哈希日志。把报告及小型审计目录复制到本机result/run_id，核对远端与本机每个小文件哈希，并给出本机报告与SHA256SUMS自身哈希。传输失败保留服务器证据并报告，不宣称本机交付成功。

完成或停机报告后立即停止。不得执行地图解压、DB schema检查、时间戳统计、转换pilot、缓存生成、7a、训练、评估或confirmation/sealed成员读取。每个后续阶段按其具体范围另行授权。
