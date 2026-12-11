# 执行提示词：nuPlan v2 白名单选择性解压（冻结版）

状态：`APPROVED_SPEC_AWAITING_EXECUTION`。用户已批准本规范，但尚未授权本轮连接服务器或实际执行解压。  
冻结时间：2026-10-20T22:26:19+08:00（Asia/Shanghai）  
批准事项：固定解压目标路径；解压前重算全部11个ZIP的SHA256；预存在DB仅在字节数与CRC32均一致时复用；不逐DB计算SHA256，以来源ZIP SHA256、成员CRC32及成员字节数构成完整性证据链。

---

你是本任务执行方。连接实验室服务器 `10.4.42.243`，用户 `thsxw`，只使用现有实验室VPN和既有SSH密钥。本任务只做：安全预检、冻结输入核验、按`split_registration_v2`白名单选择性解压、完整性核对和报告。不得进行ScenarioNet转换、UniTraj缓存生成、训练、GPU测试、数据库查询或任何后续实验。

## 一、优先级与安全边界

1. 已冻结协议为唯一研究边界：
   - 本机：`D:\Codex\NewsLab RTX5090\冻结实验协议与数据边界\EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1.md`
   - 期望SHA256：`884d89a8101213c8174cf2de335b8645af9abb5502247112bc0fdfe0e2e57bb3`
   - 冻结manifest：`D:\Codex\NewsLab RTX5090\冻结实验协议与数据边界\FROZEN_MANIFEST_V1.json`
   - 冻结manifest SHA256：`b568694d85bc85fb83eee185d6bb73c73f7d7e3bff1fa82a71a4799f03d8344e`
2. 数据名单只能使用：
   - 本机目录：`D:\Codex\NewsLab RTX5090\数据集\split_registration_v2\`
   - `split_registration_v2.json` SHA256：`3ae01ecfb11cc4bff439a86367d124633ac92f5b93203f2fc6ca9c51b9ee503b`
   - 解压白名单：`splits/train_development_full_db_extraction_allowlist.csv`
   - 白名单SHA256：`88f62b030f7063cd8e61f05fe3235ac1eb98198f6a82f3596d1968d602945db6`
   - ZIP期望清单：本提示词同目录`EXPECTED_ARCHIVES_V1.csv`，SHA256 `0887c9686cbdde6ca2072e8c91cb1ae1cd8f6fa68d09a1c59703a0a66dfbe8eb`
   - 白名单分归档汇总：本提示词同目录`EXPECTED_ALLOWLIST_SUMMARY_V1.csv`，SHA256 `3e9dd79fc936dbb02c2ed6fcfda365c90639de79508b81cbafc7938592b577fa`
3. 不使用`sudo`，不修改驱动、系统CUDA或系统Python。不登录任何云服务，不读取或复用gcloud/AWS/cookie/token/签名URL等认证状态；除既有实验室SSH密钥外不使用新凭据。不发起任何互联网下载。
4. 不查看、暂停、终止、附加或修改其他用户的进程。只允许停止本任务启动且已写入PID台账的进程。不得遍历其他用户home或私有目录。
5. 本任务完全不需要GPU。无论GPU是否空闲，都不得导入CUDA运行时、创建CUDA context、分配显存或运行GPU测试。
6. 不打开任何`.db`作为SQLite数据库；不得使用`sqlite3`、nuPlan devkit、SQL、ORM、数据库驱动或任何会解析DB页/表/时间戳/标签的代码。解压时只把ZIP成员字节流写出；允许ZIP库在解压流中校验中央目录记录的CRC32，但不得做语义读取。
7. 不解压地图包，不解压白名单外成员，不接触confirmation或sealed20的DB内容。confirmation和sealed名单只可作为字符串集合做“不相交”断言。

任何指令冲突时，采用更严格的“不执行/停止报告”解释。

## 二、固定路径

服务器任务根：

`/mnt/disk1/thsxw/unitraj_av2_v1`

只读ZIP来源：

`/mnt/disk1/thsxw/unitraj_av2_v1/data/raw/nuplan/zips/`

本次唯一解压目标根：

`/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2/`

必须保留ZIP内部相对层级，因此DB最终位于：

`.../nuplan_v1.1_split_v2/data/cache/<archive>/<member>.db`

服务器审计目录：

`/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2_manifest/`

服务器报告：

`/mnt/disk1/thsxw/unitraj_av2_v1/reports/NUPLAN_V2_SELECTIVE_EXTRACTION_2026-10-20.md`

本机交付目录：

`D:\Codex\NewsLab RTX5090\数据集\nuplan_v2_selective_extraction\result\`

不得写入`/home/thsxw`、`/mnt/disk1`顶层或上述任务根之外。开始前对所有目标路径做`realpath`/父目录解析断言，确保都位于任务根内且不是符号链接逃逸路径。

## 三、第一动作：服务器安全预检

连接后，在创建目录、传文件、计算大文件哈希或解压之前，先运行并保存：

1. `date --iso-8601=seconds`、`hostname`、`id`、`pwd`；
2. `nvidia-smi`；
3. `nvidia-smi --query-compute-apps=pid,process_name,used_memory --format=csv,noheader`；只对这里列出的GPU PID用`ps -o user=,pid=,ppid=,stat=,etime=,cmd= -p PID`确认所有者，不扩大查看其他进程；
4. `uptime`；
5. `vmstat 1 5`；
6. `iostat -xz 1 5`（若未安装，记录“不可用”，不得安装）；
7. 只读取整机网卡汇总和`df -B1 /mnt/disk1`、`df -h /mnt/disk1`；
8. 只检查本任务已记录的下载/管理器PID文件是否仍存活；旧PID或已完成状态不视为失败，不发送信号；
9. 只盘点任务根、ZIP目录、目标根和审计目录，不遍历其他用户目录。

把原始输出写入审计目录的`preflight/`。预检本身只用轻量命令，不等待GPU空闲，因为本任务不用GPU。

若发现整机明显处于高I/O压力，或有人反映本任务影响共享服务器，则不要开始解压，保存预检并停止报告。

## 四、把冻结输入复制到服务器并核验

1. 先在本机重新计算冻结协议、`FROZEN_MANIFEST_V1.json`和整个`split_registration_v2`目录中`SHA256SUMS.txt`列出的文件哈希；任何不一致立即停止，不能传输。
2. 用既有SSH连接，把以下内容复制到服务器审计目录的`inputs/`，先写临时名，传完核验SHA256后原子改名：
   - 冻结协议、最终决策表、`FROZEN_MANIFEST_V1.json`、`FROZEN_SHA256SUMS_V1.txt`；
   - `split_registration_v2`完整登记目录。
   - `EXPECTED_ARCHIVES_V1.csv`和`EXPECTED_ALLOWLIST_SUMMARY_V1.csv`。表内数值必须与本提示词表格及v2登记机械一致；不一致时停止，不自行选择其中一个版本。
3. 服务器端重新计算并逐项核对哈希。不得修改这些副本；核验后把`inputs/`设为只读权限（仅对本任务新建副本，不修改本机源文件或既有服务器文件）。
4. 若服务器上已有同名输入目录，不覆盖。先核验：完全一致则复用并记录；任一文件不一致则停止，由用户决定新目录名。

## 五、白名单机械门禁

在读取ZIP中央目录之前，白名单必须同时满足：

- 表头严格为：`split,vehicle_day,recording_id,archive,member_path,uncompressed_db_bytes,compressed_member_bytes`；
- 行数：`6,887`；
- 唯一recording：`710`；
- 唯一vehicle-day：`179`；
- split只能是`train_pool_v2`或`development_v2_full`；
- 唯一member_path数为`6,887`，无重复；
- 所有member_path均以`.db`结尾，均为规范相对路径，不含绝对路径、空组件、`.`、`..`、反斜杠或NUL；
- 未压缩字节合计：`784,557,981,696`；
- 压缩成员字节合计：`466,668,421,030`；
- 与confirmation和sealed20的vehicle-day集合均不相交；
- 与`split_registration_v2.json`中的集合统计完全一致。

逐归档期望值：

| archive | DB成员 | recording | vehicle-day | 未压缩字节 | 压缩字节 |
|---|---:|---:|---:|---:|---:|
| test | 477 | 46 | 11 | 72,183,099,392 | 42,529,596,450 |
| train_boston | 747 | 108 | 26 | 30,636,261,376 | 17,075,450,379 |
| train_pittsburgh | 817 | 116 | 25 | 30,967,283,712 | 17,015,918,998 |
| train_singapore | 831 | 120 | 27 | 21,757,730,816 | 12,132,189,517 |
| train_vegas_1 | 1,024 | 61 | 22 | 149,307,953,152 | 90,647,208,886 |
| train_vegas_2 | 568 | 29 | 8 | 75,551,899,648 | 45,451,512,803 |
| train_vegas_3 | 613 | 29 | 9 | 83,303,710,720 | 50,551,856,731 |
| train_vegas_4 | 239 | 26 | 7 | 62,916,759,552 | 37,471,195,263 |
| train_vegas_5 | 114 | 17 | 7 | 49,178,185,728 | 29,083,467,484 |
| train_vegas_6 | 76 | 16 | 5 | 46,216,224,768 | 27,753,100,647 |
| val | 1,381 | 142 | 32 | 162,538,872,832 | 96,956,923,872 |

任一断言失败即停止；不得为“凑齐数字”修改名单。

## 六、ZIP来源核验

只能使用下表11个ZIP。开始每个归档前，用`nice -n 19 ionice -c3`重新计算该ZIP的SHA256并核对文件大小；不一致则只停止该归档并报告，但由于白名单交付要求完整，本任务最终状态记为`INCOMPLETE_STOP`，不得用其他地址或重新下载。

| archive | ZIP文件 | 字节数 | SHA256 |
|---|---|---:|---|
| train_boston | `nuplan-v1.1_train_boston.zip` | 38,161,149,300 | `444cdb40bfb8490839e3d2d50fb6519622e1e7094be805456cada46301d53690` |
| train_pittsburgh | `nuplan-v1.1_train_pittsburgh.zip` | 30,620,248,893 | `70bfb1fd12e41726e4c64f8565f29211ef7bd25374dc12b3b4a1afd01af8593e` |
| train_singapore | `nuplan-v1.1_train_singapore.zip` | 34,959,594,178 | `fd29dc9fd4933718df24ed89c6e19f8fb99c7ba5e220ea8cf976da5955c4cdea` |
| train_vegas_1 | `nuplan-v1.1_train_vegas_1.zip` | 154,406,370,335 | `17b29418e98a9d8214786e25c345a81d1196bb0e25f14ea6f4d3e1b9201282fb` |
| train_vegas_2 | `nuplan-v1.1_train_vegas_2.zip` | 152,025,130,331 | `1112ed436ce34c0e90a6c7535de89489ada83c71031466b18ad5dccf0977121f` |
| train_vegas_3 | `nuplan-v1.1_train_vegas_3.zip` | 151,596,886,608 | `0a5f74f7ee7f28cd3dfe1a98e47a4d8219c567679c45f401099e32bd1eb1dc11` |
| train_vegas_4 | `nuplan-v1.1_train_vegas_4.zip` | 143,595,811,311 | `56dce8a573feee1303e8b23b255b0031af948cf90c81a2a2ab0226759463d968` |
| train_vegas_5 | `nuplan-v1.1_train_vegas_5.zip` | 136,371,675,016 | `d932fb24a56116ec33388e4fefa5b6cf1d95837ee57f93f906f7f78681e0904c` |
| train_vegas_6 | `nuplan-v1.1_train_vegas_6.zip` | 175,541,219,902 | `f570a52a31a45c584d12a1e5dae9e55cc6265bf4772c03e6db3585ab8a0c6982` |
| test | `nuplan-v1.1_test.zip` | 95,919,476,643 | `8e1424069ca71db1053da10feadff390ad7400823badf6dc1587cede2c634a2a` |
| val | `nuplan-v1.1_val.zip` | 96,957,279,835 | `95681241f950aed0826fdef220ed529f3daffdcea09cb93c9cd977b8e9c86e4e` |

对每个ZIP只读中央目录，逐条断言：

1. 白名单member_path在对应ZIP中恰好存在一次；
2. 中央目录未压缩/压缩字节与CSV完全一致；
3. 成员类型是普通文件，不是目录、符号链接或特殊文件；
4. 规范化目标路径仍在固定目标根内；
5. 不把ZIP中任何非白名单成员加入提取队列。

禁止使用shell通配符选择成员。

## 七、磁盘门禁

协议中的4 TB按十进制定义为`4,000,000,000,000`可用字节。

1. 解压开始前，计算目标根中已通过本任务完整验证、可复用的白名单成员；其余成员的未压缩字节之和记为`remaining_bytes`。
2. 必须满足：`df --output=avail -B1 /mnt/disk1 >= remaining_bytes + 4,000,000,000,000`。
3. 每个归档开始前重新计算同一门禁；不得假设共享盘空间仍与上次相同。
4. 若不满足，立即停止，不删除任何文件腾空间。

## 八、解压实现与资源限制

1. 先把完整解压脚本保存到审计目录`code/`并计算SHA256，再运行；运行中不得修改脚本。
2. 使用Python标准库`zipfile`或等价的单流ZIP读取方式，严格按CSV分组；不得调用nuPlan、ScenarioNet、SQLite或数据库库。
3. 全程单归档、单进程、单数据流；命令用`nice -n 19 ionice -c3`。不得并行解压，不得使用多连接/多线程加速工具。
4. 每个成员先写为同目录下仅本任务使用的`.part`，同步关闭后核对实际字节数；ZIP库必须完成CRC32校验。通过后才原子改名为正式`.db`。
5. 每开始一个成员前，将归档、member_path、目标、PID、开始时间写入append-only事件日志；完成后记录结束时间、字节、中央目录CRC32和状态。
6. 进程中断时只保留该任务记录的`.part`。重启不能从ZIP成员中间续传；只有确认`.part`属于本任务台账中的未完成成员后，才可重新从该成员开头覆盖这个`.part`。不得删除或覆盖任何非本任务文件。
7. 若正式目标文件在任务开始前已经存在：
   - 不覆盖；
   - 只在固定目标根内核对路径、大小，并以低优先级流式计算CRC32；
   - 与对应ZIP中央目录完全一致才可标为`PREEXISTING_VERIFIED`并跳过；否则停止该成员并报告。
8. 每5分钟记录一次整机`vmstat`/`iostat`汇总和本任务进度，不读取其他用户的文件或扩大进程检查。若iowait连续3次比预检基线高超过10个百分点，优雅停止本任务自己的解压进程，保留`.part`并报告。收到他人影响反馈时立即停止本任务自己的进程。
9. 任何CRC、大小、路径、权限或读取错误只停止有问题的归档；其他尚未开始的归档不再自动启动，任务转入报告阶段。不得自动删除重试。

建议按归档顺序：`train_boston → train_pittsburgh → train_singapore → test → train_vegas_1…6 → val`。顺序只用于审计，不改变白名单。

## 九、完成核验

全部归档处理结束后，只用文件系统元数据和本任务记录的CRC结果核对：

1. 正式`.db`文件恰好6,887个；
2. 相对路径集合与白名单member_path集合完全相同，无多余、无缺失；
3. 总字节恰好784,557,981,696；
4. 唯一recording 710、vehicle-day 179；
5. 各归档成员数和字节与第五节表完全一致；
6. 成功状态下无`.part`、无白名单外`.db`、无符号链接；
7. `df -B1 /mnt/disk1`可用字节不少于4,000,000,000,000；
8. 源ZIP的大小、mtime和SHA256与开始前一致；
9. 没有使用DB库，没有SQL，没有ScenarioNet/UniTraj导入，没有CUDA调用。

不要为每个DB另算SHA256而再次读取784 GB；ZIP SHA256、中央目录大小/CRC32和解压流CRC验证构成本阶段完整性证据。只对脚本、CSV清单、JSON结果、日志和报告计算SHA256。

## 十、输出与报告

服务器审计目录至少包含：

- `preflight/`原始安全快照；
- `inputs/`冻结输入副本；
- `code/`实际运行脚本及SHA256；
- `archive_prechecks.csv`：ZIP路径、大小、SHA256、中央目录核对；
- `member_results.csv`：每个白名单成员的期望/实际路径、大小、CRC32、状态、时间；
- `events.tsv`：append-only事件与PID；
- `resource_samples.tsv`：整机vmstat/iostat摘要和本任务进度；
- `final_inventory.csv`：只含相对路径和文件系统元数据；
- `ASSERTIONS.json`：所有机械断言的期望值、实际值、布尔结果；
- `SHA256SUMS.txt`：上述小型审计文件和报告的哈希。

报告`NUPLAN_V2_SELECTIVE_EXTRACTION_2026-10-20.md`必须清楚写明：

1. 最终状态：`COMPLETED`、`INCOMPLETE_STOP`或`NOT_STARTED_GATE_FAILED`；
2. 开始/结束时间、主脚本PID和本任务停止过的PID；
3. GPU/整机/磁盘预检摘要，但不披露其他用户命令中的敏感参数；
4. 冻结协议和v2输入哈希；
5. 每个ZIP的大小、SHA256、中央目录门禁、提取成员数/字节/耗时；
6. 总成员、recording、vehicle-day、总字节及逐项断言；
7. 解压前后磁盘空间、最低观测空闲空间；
8. 任何预存在文件、`.part`、CRC错误、空间风险、资源影响或其他偏离；
9. 明确声明未打开DB、未运行SQL、未转换、未训练、未访问confirmation/sealed20内容、未使用GPU。

任务达到完成或停止条件后，把报告和整个小型审计目录复制到本机交付目录，保持服务器源文件不变；在本机重新计算交付文件SHA256，生成`LOCAL_SHA256SUMS.txt`。

## 十一、最终停止点

无论成功或失败，报告完成后立即停止。不得开始：

- 地图解压；
- ScenarioNet转换pilot；
- UniTraj缓存生成；
- DB时间戳/小时数统计；
- 7a agent计数；
- 模型训练、评估或任何GPU工作；
- confirmation或sealed20的解压和读取。

本规范本身不构成执行授权。首次连接服务器及实际解压必须由用户另行明确下令；执行完成后的下一阶段也必须由用户在核对本阶段报告后另行授权。

---

