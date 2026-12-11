# CL v0.51b：第 6 批 index-only 隔离验收剩余项 — 报告

本轮只做了两件事：

- 在新隔离根 `/mnt/disk1/thsxw/unitraj_av2_v1/isolation/cl51b_idx_a1` 中补跑项 2、4、6，并按新判据重判项 5；
- 只读整理证据。

没有任何生产操作，也没有关闭生产 HELD、写生产账本、恢复或续跑任何批次、运行 H5、闸门、Wayformer 或训练。结论只写观测到的事实。

## 结果一览

| 项 | 结论 | 证据（`evidence_b/readback_final/files/`） |
|---|---|---|
| 1 精确额度（项 6 的前提，在本根重新生成） | 通过：预占 = 所需 = 39,153,664 B；COMMITTED 38,825,984 B | `reports/item1_exact_regenerated.json` |
| 2 少 1 个分配粒度 | 通过：写入前拒绝 `INDEX_GRANT_TOO_SMALL_BEFORE_WRITE`；没有输出目录 | `reports/item2_short_grant.json` |
| 4 额外 HELD | 通过：预占前因静止检查拒绝；账本前后相同；没有新预占；夹具 HELD 已按正常流程关闭为 `CLOSED_RESIDUAL` | `reports/item4_extra_held.json` |
| 5 旧路径（新判据） | 通过：在任何预占和写入之前被拒，新路径可以解析 | `reports/item5_old_path.json` |
| 6 五个文件的语义与键顺序 | 通过：分文件结论见下 | `reports/item6_five_files.json`、`reports/item6_summary_comparator_full.json` |
| 附加：`sha256_manifest` 覆盖范围 | 覆盖逐文件内容；第 6 批“无账本哈希约束”的缺口缩小到第 1 条 recording 的 213 个场景 | `SHA256_MANIFEST_SOURCE_CHECK.json` |

生产在本轮全部 6 次只读摘要中都相同：

- 业务 SHA `53ea93eac51f2bce94bf5f18703c3793e30809489f00034707a09cbc29ecb771`，计数 355/357/46,718/3/2；
- 两笔 HELD 未变；
- ledger、`-wal`、`-shm` 和 socket 的唯一打开者都是 893054（start_ticks 629264735）。

## 部署

- 部署一次完成，没有失败，也没有续部署（`DEPLOY_RESULT.json`：LAUNCHED）。
- 包内 24 个文件：
  - C v1.10.3 的 18 个文件（与 `CODE_SHA256.json` 和 d46 部署件逐一相同）；
  - v0.47 比较器 `structure_compare.py`（SHA `67f40c06…`，原样未改）；
  - 3 份证据输入；
  - `batch6_expected_scenes.json`（SHA `07063cbb…`）；
  - 测试脚本 `run_cl51b.py`（SHA `7a675d7d…`）。
- 部署前本地核对：文件清单必须严格等于登记清单，不允许有 `__pycache__`、`.pyc` 或未登记文件；`FILES.json` 的 SHA 为 `73b6dea6…`。
- 服务器端写入后再核对一遍清单和 SHA。启动前还断言了生产 C 的 `native_h5_ledger_adapter.py` 等于 `c70d0df…`。
- 解释器：生产转换所用的 `convert_nuplan/bin/python -B`，CPU，单线程。

## 源绑定（按 v0.51 方法在本根重新生成，没有复用 v0.51 根中的任何状态）

- 源快照：sqlite backup 自 `?mode=ro` 的生产库，业务 SHA 等于 `53ea93ea…`；用 immutable 方式核验，integrity ok，无侧文件。
- 5 条第 1 recording 再次通过 C 实际的 `published_revalidation.py`，全部为 `CURRENT_PUBLISHED_CONTENT_REVALIDATED_NOT_AUTHORIZED`，数值与 v0.51 相同：分配量差各 8,192 B，场景数 96/47/59/91/213。
- 隔离夹具 `ISOLATION_REGISTRY.json`（`approved:true`、`scope:"ISOLATION"`、`production_authorized:false`）SHA 为 **`785809e53a0b4f95509fbf20b168502b182a5557e0a5e4a65beb2db83ffc4bd6`**。按审查方裁定，它只作隔离测试夹具使用；没有写入任何生产范围的批准。

## 逐项证据

### 项 1（项 6 的前提）

- 入口：实际的 `index_only_entry.py`，最大值用候选规则 128 MiB。
- 预占 39,153,664 B，等于 sizing；COMMITTED 38,825,984 B；token `f0c55554…`。
- 新验收记录 `VALIDATED_INDEX.json` 的 SHA 为 `8beab349…`。
- `source_revalidation_tokens` = [`560a406f…`]。

### 项 2：比所需少 1 个分配粒度

- **触发通道**：实际入口自己预占时，申请的永远正好是 sizing 算出的所需值，所以经由入口本身不可能出现“少一个粒度”的授予。本项因此在测试账本上直接预占 所需 − 4,096 = 39,149,568 B，再调用入口实际使用的写入函数 `index_publisher.write_reserved_index`。
- **结果**：抛出 `IndexRejected: INDEX_GRANT_TOO_SMALL_BEFORE_WRITE`。
- **预占及终态**：
  - 预占确实产生了（token `90979e53…`，ACTIVE，actual 0）；
  - 拒绝之后，用原有的 `commit` 接口以 `actual_allocated_bytes=0` 使它进入终态 **COMMITTED**；artifact `0e71e896…` 指向一个从未创建的路径；
  - **这种终态是否可以接受，交审查方判断。**
- **输出目录**：不存在，里面也没有文件。
- **账本前后差异**：
  - 预占前：0 预占 / 1 事件；
  - 预占后：1 预占 / 2 事件；
  - 写入函数拒绝后：与预占后完全相同（写入函数没有改动账本）；
  - 终态后：1 artifact / 3 事件。

### 项 4：存在一笔额外 HELD

- **夹具**：在新测试账本 `extra` 中按正常流程构造一笔与入口无关的 HELD：
  - `reserve` 69,632 B；
  - `authorize_write`；
  - 新建它自己的输出目录 `fixture_out`（4,096 B）；
  - `hold`，actual 4,096。
- **入口结果**：实际入口退出码 1，拒绝信息为：
  `recording_dispatcher.py:124 _quiescent → DispatchRejected: unsettled reservation before recording/index dispatch`
- 拒绝发生在任何读源和预占之前：账本前后完全相同，入口没有新增预占，禁止的输出目录不存在。
- **夹具关闭**：用 `close_held` 走测试账本的正常流程（legacy 静止模式，不带 worker 身份），得到 `CLOSED_RESIDUAL`：
  - 残留提交 4,096 B，释放 65,536 B；
  - `files_modified_or_deleted=false`。

### 项 5：旧路径（新判据重判）

- `resolve_validated_index(requested_root=<旧部分索引>)` 抛出 `IndexRejected: requested index is not the newly validated path`。
- 触发的检查：`index_publisher.resolve_validated_index` 中 `requested_root` 与记录的 `index_root` 不一致的那一道，也就是第一道路径检查。
- 新路径解析成功：`…/cl51b_idx_a1/idx/new_index`。
- 测试账本前后相同；旧索引树和新索引树的 stat 前后都没变。解析器本身不预占也不写入。
- 结论：**通过**。v0.51 的项 5 按同一判据也记为通过。

### 项 6：五个文件

冻结名单：

- 共 3,532 个；顺序摘要为 `41432e86…`，等于 v0.33 的冻结顺序摘要；
- 身份顺序等于原 `batch_list`。

| 文件 | 检查 | 结果 |
|---|---|---|
| `scene_manifest.json` | 与旧部分索引逐字节相同 | 相同（`cef7a109…`） |
| `conversion_binding.json` | 与旧部分索引逐字节相同 | 相同（`2bb4283a…`） |
| `dataset_summary.pkl` | 新旧两侧的键集合都等于冻结名单 | 是 |
| | 新旧两侧的键顺序都等于冻结顺序 | 是 |
| | 用 v0.47 比较器做深度比较（自测 PASS） | complete；**内容差异 0**；字典插入顺序差异 0；表示差异（NaN 位模式）0；节点 2,410,255，数组 3,532 |
| | 字节层面 | 字节**不同**：本轮新 SHA `6ab43f0c…`，旧 `6299766b…`；v0.51 由同一代码生成的为 `f115059f…`。C 已说明 pickle 字节会随 set 的迭代顺序变化，这里只陈述观测 |
| `dataset_mapping.pkl` | 键集合与键顺序等于冻结名单（新旧都是） | 是 |
| | 3,532 个值：新值按新索引位置解析、旧值按旧位置解析，指向同一个绝对路径，且等于登记中的路径 | 0 处不同 |
| | 指向文件的 SHA 等于 B 步登记的期望 SHA | 3,532 个全部重算，0 处不同 |
| | 值的写法（举例） | 新为 `../../../../runtime/…/recordings/000000/scenarios`，旧为 `../recordings/000000/scenarios` |
| `production_manifest.json` | recording 数 / 场景数 | 24 / 3,532（`identity_count` 也是 3,532） |
| | 场景顺序 | 等于冻结名单 |
| | 24 个源提交 token | 按顺序等于源快照中各 recording 的 token |
| | 第 1 条 recording 引用 | `560a406f…`，即 revalidation token；与入口返回的 `source_revalidation_tokens` 一致 |
| | 其余 4 个文件的哈希 | **该文件本身没有记录其他文件哈希的字段**。因此改用同一次提交返回的验收记录 `products` 核对：4 个文件的记录哈希都等于实际文件哈希，`production_manifest.json` 自身也一致 |

`sample_gate` 仍为 NOT_RUN：本项只核对索引内容，不是样本门控。

## 附加：`sha256_manifest` 的计算输入（只读源码）

源码为 `native_h5_ledger_adapter.py` 第 25–32 行，SHA `c70d0df…`。生产写第 2–6 批时用的 C v1.8 与 v1.10.3 是同一个文件，服务器上的生产副本已在部署时断言相等。提交调用路径：`LedgerBackedWriterSession.commit` → `sha256=sha256_manifest(task_root)`。

计算输入：

- **包含**：根目录下每一个普通文件，按 Path 排序；每个文件依次放入 UTF-8 相对路径、一个 NUL 字节、文件的完整内容字节。所有文件串成一条流，只计算一个 SHA-256。
- **不包含**：目录本身（空目录不起作用）、大小、权限、时间、inode、分配量，以及任何长度前缀。

结论：**覆盖逐文件内容。** 当前重算值等于账本提交值时，每个场景文件的当前字节都受账本提交约束（以 SHA-256 的抗碰撞性为前提）。

- 附注：这条流没有长度分隔。理论上，一组精心构造、拼接后字节完全相同的不同文件集合会得到同一个摘要。这是工程层面的说明，没有观测到。
- 应用到第 6 批：B 步已核，24 条中有 23 条当前整树哈希和分配量都等于提交值，所以这 23 条的 **3,319 个场景受账本约束**。
- “没有账本哈希约束”的缺口只剩第 1 条 recording（`2021.05.21.11.47.54_veh-27`）的 **213 个场景**。它们的期望值仍依赖 v0.33 的退出后采集和 HELD 状态的部分索引。

## 本轮测试预占的终态与残留

| 账本 | token | 用途 | 终态 |
|---|---|---|---|
| `idx` | `f0c55554…` | 项 1 新索引 | COMMITTED 38,825,984 / 39,153,664 |
| `short` | `90979e53…` | 项 2 不足的授予 | COMMITTED 0 / 39,149,568（零字节提交，**待审查方判断**） |
| `extra` | `5fe7223d…` | 项 4 夹具 HELD | CLOSED_RESIDUAL 4,096 / 69,632 |

- 三个隔离调度器都按精确身份停止，exit -15；测试脚本进程已退出。没有 ACTIVE 或 HELD 残留。
- 残留文件留在隔离根中，总分配约 61.9 MB，没有删除。包括：
  - 新索引；
  - `fixture_out` 空目录；
  - 源快照；
  - 三个测试账本及其 `-wal`/`-shm`、三个 socket 文件 `s`；
  - 报告、配置和 revalidation 文件。

## 生产记录未变

| 时点（服务器时间） | 业务 SHA | 计数 | 唯一打开者 |
|---|---|---|---|
| 部署前、后 14:29:15 | `53ea93ea…` | 355/357/46,718/3/2 | 893054 |
| 测试脚本前 14:29:16、后 14:35:14 | `53ea93ea…` | 同上 | 893054 |
| 读回前、后 14:36:29 | `53ea93ea…` | 同上 | 893054 |

两笔 HELD 不变：`973eb53b…` 为 1 GiB / actual 0；`0c328153…` 为 38,092,800 / 36,777,984。

## 数据规则与仍开放的事项

- 原始场景文件及其身份绑定都没有改动。场景字典的键顺序对模型输入的影响，仍是 H5 与训练之前**尚未解决**的关口；本轮的 summary 比较只说明新旧**索引**之间没有字典顺序差异，不说明它对模型输入没有影响。
- 待审查方判断：
  - 项 2 零字节提交这一终态是否可以接受；
  - 项 2 只能经由写入函数触发，入口本身不会产生不足的授予——这一点能否接受。
- 第 6 批第 1 条 recording 的 213 个场景，原期望 SHA 仍没有账本哈希约束。
- 生产恢复、批准登记以及第 7–20 批，都没有授权，也都没有执行。
