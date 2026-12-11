# 执行任务：nuPlan `split_registration_v1` 只读切分登记

你要对已经下载并校验完成的 nuPlan v1.1 11 个 DB ZIP 归档做一次严格、可复现的切分登记。本次是后续所有实验的数据边界基线；只生成目录级清单和登记证据，不提取、不打开、不转换任何数据库。

## 0. 指令优先级与本次决定

1. 旧交接文档中的通用安全、审计和停止规则继续有效；本提示词对本次切分口径、输入和输出路径的规定优先。
2. **封存 20 保持为独立集合，不并入新的确认集。** 它继续保持封存/盲测用途，不得用于训练、开发、调参或本次 283 个 vehicle-day 的确认集抽样。
3. 训练池同时登记两个版本：`train_pool_core` 是历史名单中的 184 个 recording；`train_pool_extended` 是这 184 个 recording 所占 59 个 vehicle-day 下的全部 recording。`train_pool_core` 必须是 `train_pool_extended` 的真子集或子集；最终使用哪个版本，留到下一阶段实测小时数后、查看任何模型结果前决定。
4. mini 不是第五个切分。它只是 `train_pool_core` 中的审计覆盖层；必须核实 mini 的 52 个 recording、35 个 vehicle-day 均包含在 core 内，不重复计数。
5. 本次只登记，不执行下一阶段的解压。后续若另获授权，解压白名单覆盖 `train_pool_extended` 与名单中的 `development`；`sealed20`、`confirmation`、开发/封存 vehicle-day 内未列入原名单的其他 recording，以及确认 vehicle-day 内未被哈希选中的 recording 均不得解压。

## 1. 固定位置

### 服务器只读数据源

- 主机：`10.4.42.243`
- 用户：`thsxw`
- 只允许使用现有的 SSH 密钥连接。
- nuPlan 根目录：`/mnt/disk1/thsxw/unitraj_av2_v1/data/raw/nuplan/`
- 11 个 DB ZIP：`/mnt/disk1/thsxw/unitraj_av2_v1/data/raw/nuplan/zips/`
- 下载清单与既有校验材料：`/mnt/disk1/thsxw/unitraj_av2_v1/data/raw/nuplan/manifest/`
- `SUMMARY.json` 的期望 SHA256：`2b1b0433567a9db85fcf8375bde563c86691a505a80827287a678d7fd9b3d9c5`

服务器上的上述目录全程只读。本次生成的代码、临时元数据和结果都不得写入服务器，也不得复制 11 个 ZIP 到本机；中央目录结果通过现有 SSH 连接读取并写入本机输出目录。

### 既有本机切分输入（只读）

1. 历史 184 recording 的权威名单：
   `D:\Codex\2026-10-07\referenced-chatgpt-conversation-this-is-an-4\outputs\data_expansion_audit_v1\recording_ledger.csv`
   - 期望 SHA256：`c856ff0b988682af5a52be44490f165acdd0f082c8c24f855e5b9a794c16276e`
   - 必须使用文件的全部 184 个唯一 `group`，不要按 `roles` 筛掉其中任何行。
   - 期望为 184 个 recording、59 个 vehicle-day。
2. 旧开发 80 与封存 20 的权威名单：
   `D:\Codex\2026-10-07\referenced-chatgpt-conversation-this-is-an-4\outputs\data_expansion_audit_v1\NEW_DATA_PARTITION.json`
   - 期望 SHA256：`d385980d4ffc75060b5e3507906c368c868f269db452f2822423da2caf9d82b3`
   - `ordinary_development` 必须恰为 80 个 recording、80 个 vehicle-day。
   - `sealed_confirmation` 必须恰为 20 个 recording、20 个 vehicle-day。
3. 封存名单交叉核对：
   `D:\Codex\2026-10-07\referenced-chatgpt-conversation-this-is-an-4\outputs\data_expansion_audit_v1\confirmation_reservation_v2.json`
   - 期望 SHA256：`1324f5f88b0e065623fd5e5782b7c3f34c0a9dca7a4efdc1fa7661d4bcb74fdf`
4. mini 权威名单：
   `D:\Codex\2026-10-07\referenced-chatgpt-conversation-this-is-an-4\outputs\autobot_prepare_v1\source\frozen_lists\mini_split.csv`
   - 期望 SHA256：`0f17dad0e68b91c13d8741ffa94f257c381552822d454eb5c32b6b1ef1f488f2`
   - 期望为 35 个 vehicle-day、52 个 recording。

只把旧报告和旧审计结果当作交叉核对材料，不能用它们替代本次从 11 个 ZIP 中独立读取中央目录并重建目录索引。

### 本次唯一输出根目录

`D:\Codex\NewsLab RTX5090\数据集\split_registration_v1\`

不得把本次输出写到旧的 `D:\Codex\2026-10-*` 任务目录、服务器目录、`/home/thsxw` 或 `/mnt/disk1` 顶层。若输出目录已存在且非空，不覆盖、不删除，立即停止并报告冲突。

## 2. 安全边界

1. 连接服务器后，先记录时间并运行一次 `nvidia-smi`，只确认整机 GPU 状态；本任务不得启动 CUDA、不得创建 CUDA context、不得占用 GPU。
2. 不使用 `sudo`，不更改驱动、CUDA、环境或服务器文件；不结束、暂停、附加或干扰任何其他用户的进程。只看整机级资源摘要，不遍历其他用户目录。
3. 对服务器端只允许读取：11 个目标 ZIP 的文件元数据和 ZIP 中央目录、指定 manifest 文件。所有服务器端读取进程使用 `nice -n 19 ionice -c3`；最多串行处理一个 ZIP，避免共享盘 I/O 冲击。
4. **严禁解压。** 不得调用任何提取动作；不得使用 `unzip -t`；不得打开 ZIP 成员。可以使用 `zipinfo -l`、`unzip -Z` 的纯目录模式，或 Python `zipfile.ZipFile.infolist()`；若用 Python，禁止调用 `open()`、`read()`、`extract()`、`extractall()`。
5. 不打开任何 `.db`，不执行 SQL，不读取表、schema、页头、标签或时间戳。不得通过 Range/GET 单独读取 ZIP 内 DB 内容。
6. 不下载新对象，不登录，不访问外部数据源，不读取或复用任何凭据、cookie、token 或签名 URL。
7. 不修改、删除或重命名现有文件。本次只允许在新的本机输出目录中创建文件。

## 3. 输入门禁

在生成正式切分前完成以下门禁，并把结果写入失败或成功报告：

1. 核对四个本机权威输入及服务器 `SUMMARY.json` 的 SHA256 与上面的期望值完全一致。
2. 核对 `zips/` 中恰有 11 个正式 ZIP，名称与 `SUMMARY.json` 一致；不得把 `.part`、地图包或其他 ZIP 纳入。
3. 用现有下载 manifest 核对 11 个 ZIP 的最终文件大小和既有 SHA256 状态。不要为本任务重新顺序读取 1.21 TB 来重算 ZIP SHA256；记录所依赖 manifest 的文件名和 SHA256。
4. 从中央目录独立核对以下全局总数：
   - 1,649 个唯一 recording；
   - 15,910 个 `.db` 分片；
   - `.db` 成员未压缩字节合计 `2,032,062,726,144`。
5. 同时逐归档核对 `SUMMARY.json` 中的 recording 数和 `DB_shards`，并核对同一成员路径没有重复或冲突。

任何门禁失败都不得继续生成可供后续解压使用的正式名单。保留已有输入原样，只在新输出目录写 `FAILED.md` 和最小诊断证据，然后停止。

## 4. 身份解析规则

仅从 ZIP 中 `.db` 成员的**文件名**解析，不读成员内容：

1. `member_path`：中央目录中的原始完整成员路径，原样保留。
2. `filename`：`member_path` 的 basename。
3. `recording_id`：移除文件名末尾的 DB 分片区间 `_NNNNN_NNNNN.db` 后所得的完整 log 名，例如 `2021.09.30.14.12.46_veh-28`。不得用模糊前缀匹配。
4. `vehicle_day`：`recording_id` 前 10 个字符的日期，加 `_veh-` 后的完整车号，规范格式为 `YYYY.MM.DD_veh-NN`。同时输出旧清单兼容字段 `vehicle_day_legacy=YYYY.MM.DD|NN`。
5. 解析必须由锚定正则完成，并验证反向重建。日期、`_veh-`、车号或两个分片区间不符合预期的成员一律视为解析失败，不能猜测或静默跳过。
6. 对每个 recording 聚合其全部 DB 分片，记录：归档、成员数、中央目录 `file_size`（未压缩字节）之和、`compress_size` 之和，以及按 UTF-8 字节序排序后的完整成员路径。

代码中必须明确写出这些解析规则和断言，不得手工编辑解析结果。

## 5. 四个集合与训练池双版本的机械构造

防泄漏边界是 vehicle-day。只有训练池允许在其既有 59 个 vehicle-day 内扩展；开发、封存和确认仍严格使用指定 recording。不得把开发或封存 vehicle-day 中的其他 recording 自动加入任何训练池。

### A. `train_pool_core` 与 `train_pool_extended`

- `train_pool_core` 等于 `recording_ledger.csv` 中全部 184 个唯一 `group`，必须恰为 184 个 recording、59 个 vehicle-day。
- `train_pool_extended` 等于全目录中 `vehicle_day` 属于上述 59 天的**全部** recording。其 recording 数、DB 分片数和字节数必须从本次中央目录计算，不预设固定值。
- 断言 core 的每个 recording 都在 extended 中，且二者的 vehicle-day 集合完全相同。
- mini 52 个 recording、35 个 vehicle-day必须是 core 的子集；mini 只做标记，不重复加入和计数。
- extended 新增的 recording 只因共享这59个已经归入训练侧的 vehicle-day 而纳入；报告必须单列 `extended - core` 的 recording 数、DB 分片数、压缩成员字节和未压缩 DB 字节。

### B. `development`

- 等于 `NEW_DATA_PARTITION.json` 中 `partition == "ordinary_development"` 的 80 个 recording。
- 必须恰为 80 个 recording、80 个 vehicle-day。

### C. `sealed20`

- 等于 `NEW_DATA_PARTITION.json` 中 `partition == "sealed_confirmation"` 的 20 个 recording。
- 必须恰为 20 个 recording、20 个 vehicle-day。
- 与 `confirmation_reservation_v2.json` 的 20 个 `new_groups` 和 20 个 `new_vehicle_days` 完全一致。
- 保持独立封存，不并入 D，不生成解压白名单。

### D. `confirmation`

1. 先把全目录 1,649 个 recording 按 `vehicle_day` 分组。
2. 排除 A 的59个、B的80个、C的20个**整个 vehicle-day**，而不只是排除其显式名单中的 recording。
3. 排除后必须得到 1,020 个候选 recording、283 个全新未用 vehicle-day；否则停止。
4. 每个候选 vehicle-day 只选一个 recording，使用以下完全机械、无随机种子的算法：
   - 对该 vehicle-day 下每个候选 `recording_id` 的 UTF-8 原始字节计算小写 SHA256；
   - 按 `(sha256_hex, recording_id 的 UTF-8 字节序)` 升序排列；
   - 选择第一项；
   - 保存该 vehicle-day 的全部候选、各自哈希、排序名次和最终选择理由。
5. 最终必须恰为 283 个 recording、283 个 vehicle-day。不得按城市、文件大小、时长、分片数或任何性能/标签信息人工调整。

### 必须在代码中执行的断言

1. 以 `train_pool_extended` 代表 A；A/B/C/D 四集合的 vehicle-day 两两交集全部为空。
2. A/B/C/D 的 recording 两两交集全部为空，且 `train_pool_core ⊆ train_pool_extended`。
3. vehicle-day 数分别为 59、80、20、283；并集为 442，且与全目录的唯一 vehicle-day 集合完全相等。
4. core、B、C、D 的 recording 数分别为 184、80、20、283；extended 的 recording 数由目录机械计算，必须不少于184，不得写死预期值。
5. 将全目录1,649个 recording 完整、互斥地归入以下类别，并断言类别计数之和恰为1,649：`train_pool_extended`、`development_selected`、`sealed20_selected`、`confirmation_selected`、`development_same_day_blocked`、`sealed20_same_day_blocked`、`confirmation_hash_not_selected`。各类别的计数都从目录定义计算，不为凑历史估计值而硬编码。
6. `unselected_recordings.csv` 包含后三种 blocked/not-selected 类别，逐项记录未选原因。不得把开发或封存同日的额外 recording 用于训练。
7. 任一输入 recording 在 11 个 ZIP 目录中不存在、出现于多个归档、身份解析不唯一或集合计数不符，均停止，不得自行修补名单。

## 6. 城市字段

1. 训练归档按归档名机械登记：`train_boston -> boston`、`train_pittsburgh -> pittsburgh`、`train_singapore -> singapore`、`train_vegas_1..6 -> las_vegas`，字段同时标为 `city_status=inferred_from_archive_name`，不得写成官方标签已认证。
2. `test` 归档不能从公开归档名认证城市。候选池中来自 `test` 的 99 个 recording 全部登记为 `city=未认证`、`city_status=unauthenticated_test_archive`；从它们选入确认集的 recording 也必须保持同样标记。
3. 报告确认集 283 个选中 recording 的城市分布，同时另报完整 1,020 候选池的城市分布，避免把 test 的 99 个候选与最后选中的 test recording 数混淆。
4. 不得仅凭车号或命名相似性把 test 数据猜成某个城市。若旧材料中有车号映射，只能列作未认证参考，不能改变上述状态。
5. 对 `train_pool_core` 和 `train_pool_extended` 分别报告按城市、按来源归档的 recording、vehicle-day、DB 分片数和未压缩 DB 字节分布，并单列 `extended - core`。若训练池与确认候选/确认集的城市覆盖明显不同，只登记为潜在域偏移风险，不读取结果、不调整切分。

## 7. 规模统计

对四个逻辑集合分别报告 recording 数、vehicle-day 数、DB 分片数、中央目录未压缩 DB 字节和压缩成员字节；训练池要同时报告 core 与 extended。正文必须单独突出：

- core：184 recording、59 vehicle-day、DB 分片数、未压缩 DB 总字节、压缩成员总字节；
- extended：目录计算得到的 recording 数、相同的59个 vehicle-day、DB 分片数、未压缩 DB 总字节、压缩成员总字节；
- `extended - core`：新增 recording 数、DB 分片数和两种字节数。

未压缩 DB 字节是后续解压空间规划的主要口径；压缩成员字节不是 ZIP 对象总大小。

本阶段不得报告或估算小时数。core 与 extended 的小时数均必须注明 `待下一阶段从获准解压的训练池 DB 时间戳实测`。不要用文件名分片区间、文件大小或平均值推算时长。

报告还必须明确写出确认集单 recording 规则的代价：283个确认 vehicle-day 每天只选一个 recording，其余同日 recording 因独立性约束而闲置。若下一阶段发现训练数据不足，唯一允许讨论的扩充来源是**在查看任何模型结果之前**，从这283个 vehicle-day 中机械地拨出一部分整体改作训练，并相应缩小确认集；这必须另建新版本登记、重新生成全部名单和哈希，不能在 v1 上静默修改。

## 8. 输出结构

在唯一输出根目录中至少生成：

```text
split_registration_v1/
  code/
    register_split_v1.py
  catalog/
    all_db_members.csv
    all_recordings.csv
  splits/
    train_pool_core_recordings.csv
    train_pool_extended_recordings.csv
    development_recordings.csv
    sealed20_recordings.csv
    confirmation_recordings.csv
    train_extended_development_db_extraction_allowlist.csv
  audit/
    confirmation_candidates_and_hash_rank.csv
    unselected_recordings.csv
    mini_membership_check.csv
    vehicle_day_overlap_matrix.csv
    input_inventory.csv
  split_registration_v1.json
  SPLIT_REGISTRATION_V1_REPORT.md
  SHA256SUMS.txt
```

要求：

1. 五个 `*_recordings.csv` 是正式名单：训练池 core/extended 两个版本，以及 development、sealed20、confirmation。每行一个 recording，至少包含：`split`、`vehicle_day`、`vehicle_day_legacy`、`recording_id`、`archive`、`city`、`city_status`、`is_train_core`、`selection_sha256`（仅 D 必填）、`db_shards`、`compressed_member_bytes`、`uncompressed_db_bytes`。
2. `all_db_members.csv` 每行一个 DB 分片，保留准确 `member_path`，使后续能按白名单提取；不得包含从 DB 内容读取的字段。
3. `train_extended_development_db_extraction_allowlist.csv` 只能包含 `train_pool_extended` 和名单中80个 `development` recording 的 DB 成员；代码断言其中没有 sealed20、confirmation、开发/封存同日额外 recording或确认集未选 recording。它只是后续阶段的白名单，本次不得据此解压。
4. 所有 CSV 使用 UTF-8、LF、RFC 4180 引号规则，表头固定，行按 `split`、`vehicle_day`、`recording_id`、`member_path` 的 UTF-8 字节序稳定排序。
5. `split_registration_v1.json` 必须记录：版本、生成时间与时区、源路径、输入 SHA256、11 个 ZIP 的既有 SHA256/大小、身份规则、精确哈希选择算法、封存 20 不并入确认集的决定、四集合统计、城市口径、全部断言结果、脚本 SHA256，以及在它之前生成的清单/审计文件 SHA256。不要尝试把登记 JSON 自身、报告或 `SHA256SUMS.txt` 的哈希写回登记 JSON，避免循环依赖。
6. `SPLIT_REGISTRATION_V1_REPORT.md` 清楚区分：已确认事实、推断字段、未认证字段、未执行事项、下一阶段边界和任何偏差。
7. `SHA256SUMS.txt` 覆盖除其自身和临时文件外的全部正式输出，使用相对路径；五份正式名单及登记 JSON 的 SHA256 还要在报告正文中逐项列出。
8. 采用临时文件加原子改名。只有所有断言通过后才产生上述正式文件名；失败时不得留下貌似可用的半成品名单。

## 9. 报告中的强制表格

报告至少包含：

1. 输入文件与 SHA256 门禁表；
2. 11 个归档的 recording、DB 分片、未压缩字节核对表；
3. 四个逻辑集合的 recording、vehicle-day、DB 分片、压缩成员字节、未压缩 DB 字节汇总表，其中训练池同时列 core、extended 和 `extended - core`；
4. 四集合 vehicle-day 两两交集矩阵；
5. 确认候选池与最终确认集的城市分布表，test 明确标 `未认证`；
6. 训练池 core、extended 和 `extended - core` 各自按城市及按来源归档的分布表，并说明与确认侧城市覆盖差异可能造成的域偏移；
7. mini ⊆ `train_pool_core` ⊆ `train_pool_extended` 的核查结果；
8. 开发/封存同日额外 recording 的数量与字节，以及确认集哈希未选 recording 的数量与字节；
9. 确认集单 recording 规则造成的数据闲置及未来只能在看结果前按整 vehicle-day 改版的说明；
10. 五份名单与登记文件的 SHA256 表；
11. 停止点声明：未解压、未打开 DB、未读时间戳/标签、未训练、未转换、未使用 GPU，后续仅允许另行授权后按白名单解压 extended 训练池和名单中的开发集。

## 10. 最终停止条件

完成所有输出和哈希后立即停止。不要解压任何成员，不要开始时长统计、转换、缓存、训练或评估。最终回复只需给出：成功/失败状态、输出目录、四个逻辑集合关键计数、训练池 core/extended/增量的 DB 分片数与未压缩字节、开发/封存同日 blocked 数、确认集选中与哈希未选数、确认集城市分布、五份名单及登记文件的 SHA256、所有偏差或停止原因。
