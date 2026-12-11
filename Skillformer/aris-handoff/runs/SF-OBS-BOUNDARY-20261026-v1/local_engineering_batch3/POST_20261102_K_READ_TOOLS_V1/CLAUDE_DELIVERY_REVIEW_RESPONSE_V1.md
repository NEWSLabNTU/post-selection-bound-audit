VERDICT: BLOCK（2 项）

两个工具在合成数据上的逻辑、只读边界和身份核对都做得扎实，6/6 测试我复跑也通过。但用真实下一步输入核对，有两处会让真实运行失败，或者无法如实产出比较结果。

## Blocking

### B1. 读取一写死的上限装不下真实范围，真实入口会被拒绝

`formal_k_db_metadata_read_v1.py:48-53` 的 `COMPILED_LIMITS`，和真实冻结登记（`batch_sources_v3.json` 指向的 parents CSV 与 stat report）对照如下：

| 上限 | 编译值 | 真实需要 |
|---|---:|---:|
| `max_db_files` | 2,048 | **3,295**（D0 1,427 + V0 1,446 + A 422；stat report `db_file_count=3295`） |
| `max_timeline_rows` | 5,000,000 | **约 14,173,470**（D0+V0 帧数，D2 的 `timeline_total` 是累计值） |
| `max_seconds` | 600 | 没有测量依据；要读 D2 的 2,873 个分片和 D4 的 3,295 个分片 |

**复现：**
- 用 352 个父日志的真实分片清单构造 spec，`validate_scope` 第 145-146 行直接报 `DB file scope differs`。
- 就算按角色拆开，D0+V0 也有 2,873 个分片，仍然超过 2,048。
- 时间线行数要读完约 500 万帧才在第 272 行报错。这时已经白读了大量 DB，正是“在服务器上半途失败”的情况。

**最小修复：**
1. 上限要覆盖真实范围并留余量：`max_db_files` 至少 4,096，`max_timeline_rows` 至少 20,000,000。`max_seconds` 的编译上限放宽到几小时级别（例如 21,600），每次运行的实际值写在批准请求里。
2. 新增一个本地测试：读取真实 parents CSV 和 stat report，按真实的 352 个父日志、3,295 个分片的路径、大小、mtime 构造 spec，断言上限检查本身不拒绝。服务器路径在本地不存在，所以测试只需证明失败点落在第一次 `lstat`，而不是任何上限。
3. 交付报告写明：真实运行按 SANITY_FIRST 先在少量父日志上试跑测速，再按实测速率申请全量的时间上限。这一条是流程说明，不需要改代码。

### B2. V2 决定 D2 的第一项用途没有实现：`LIDAR_PROXY` 一侧没有真实 anchor 来源

V2 决定 D2 写明，重建的 anchor 要“为 `LIDAR_PROXY` 一侧提供每个网格的实际 anchor”。现在的实现是：
- `formal_anchor_inventory_assemble_v2.py:109-124` 只允许 `FULL_TIME_RULE` 使用服务器来源。`LIDAR_PROXY` 只能用 `SYNTHETIC_OR_PRENORMALIZED_METADATA_ONLY`，并且必须声明 `server_file_read=false`。
- 没有任何工具把 D2 报告里的 anchor 和 certificate 的 lidar 判定合成 `LIDAR_PROXY` 的 normalized source。
- 正例测试 `test_k_read_tools_v1.py:298-311` 的 proxy 行是手写的（`anchor_timestamp_us = grid`），不是真实工具生成的。

**后果：** 真实运行时，`LIDAR_PROXY` 一侧只剩两种做法：要么 anchor 全写 null，比较器会把每一行都报成 anchor 差异；要么把服务器读到的 D2 anchor 填进来，却声明“未读服务器”，provenance 就是假的。这两种都不符合 V2。

**最小修复：**
1. 新增一个 `LIDAR_PROXY` 构建器：输入 timeline certificate 和经鉴别的 D2 报告（schema、status、范围、SHA 都要核对）。eligibility 和 reason 取自 certificate 对应的 filter v4 判定，anchor 取自 D2，逐网格覆盖不缺、不多。provenance 要如实声明“来自 D2 服务器元数据读取，未读数组和排除文件”。
2. bridge 为这个来源单独开放一种模式，只允许 `LIDAR_PROXY` 使用。逐行、覆盖和 `lidar_decision_sha256` 的核对仍交给固定 SHA 的 v1 执行。
3. 正例改成两侧都由真实工具生成，走 D2 → 构建器/适配器 → 两次组装 → 比较器 v2。再加一个故障注入：D2 报告和 certificate 在网格上不一致时必须失败。

## Non-blocking（只登记，不进本轮修复）

1. 读取一和读取二都还没有 runner、gate 和执行请求，所以这一轮无法在真实入口上走到 SSH 边界。真实运行前必须另行交付并复审。
2. 适配器第 333-335 行按 anchor 值找网格时，排除网格也会算进候选。如果两个网格选中同一帧、其中一个被接受，就会误拒。真实时间线里，段内帧间隔 ≤0.15 s，被接受的 anchor 又要求前 2 s、后 3 s 都在同一段内，所以这种情况不会出现。真遇到也只会 fail-closed，现在不用改。
3. 新工具要求 DB `st_nlink == 1`，比生产 `check_db` 严格。真实 stat report 显示 3,295 个分片全部 `hard_links=1`，没有问题。
4. `run_synthetic_tests_v1.ps1` 用的是 PATH 上的 `python`，不是固定解释器，也没加 `-I`。
5. 两个工具都只在结束时一次性输出。中途失败会丢掉全部结果，不过这样是 fail-closed 的。

## 逐项核对（请求第 1–8 项）

1. **成立。** D2 调用固定 SHA 的生产 `NuPlanInputs.timeline()` 和 `formal_data_extract_v3.anchors()`。extractor v5 第 26 行正是从 v3 导入 `anchors`，所以重建用的是同一套网格规则。报告第 22 行如实写明会读取 D0/V0 的 `ego_pose.timestamp`。A 不在 `d2_roles` 里，只走 D4 的 LEFT JOIN，不调用 timeline。
2. **成立。** 只读方式：每个 DB 是绝对路径、单链接，大小和 mtime 都绑定，以 `mode=ro&immutable=1` 打开，D4 还加了 `query_only`。代码里没有 map、数组、排除文件、B、网络或 GPU 路径。失败时 exit 2。上限的数值问题见 B1。
3. **成立。** D4 结果非 0 时，先完整输出，再 exit 3。
4. **成立。** 适配器的格式要求和真实写入代码逐项对得上：
   - receipt schema 和字段、`manifests.inputs`、`numeric_artifacts`、`exclusions` 的 path/sha/count/size；
   - store v5 的 `MANIFEST_KEYS`、12 个数组名，dtype 为 `<U64` 和 `<i8`；
   - 排除文件的键和 `A_future_validity="NOT_APPLICABLE"`；
   - `record_id = digest(canonical+LF)`。
   真实 d0b06 回执也确认是 canonical 格式加一个 LF，和 `receipt_b64` 逐字节相同，SHA 一致。
5. **成立。** 覆盖核对要求 accepted 和 excluded 不重叠、并集等于 D2 网格，条数也要等于回执。
6. **部分成立。** bridge 固定 v1 的 SHA，所有行和 certificate 的核对仍由 v1 执行，`LIDAR_PROXY` 冒用 adapter 来源会失败。`LIDAR_PROXY` 缺少真实来源，见 B2。
7. **部分成立。** 6 个测试都通过子进程调用真实 CLI，负例确实注入了故障，最后也接到了比较器 v2。但 proxy 一侧是手写数据，见 B2。
8. **成立。** 没有改变合同、预注册、角色、K 或过滤规则、比较语义和统计方法，也没有声称做过真实读取或得出结论。

## 审查者

Claude Opus 5.5（`claude-opus-5-5`），Anthropic，Claude 家族。作者是 Codex，属于 cross-family。会话不是 fresh。

**实际运行：**
- `python -B -m unittest -v test_k_read_tools_v1.py`（Windows Python 3.9）：6/6 OK，exit 0；
- 只读核对：`batch_sources_v3.json`、parents CSV、stat report（分片数、帧数、硬链接、大小）、固定 timeline 的段结构、d0b06 第一个父日志的 `parent_receipt.json`，以及生产 store/extractor/source 源码。

**没有做：** 没有连接服务器，没有读真实 DB、数组或排除文件，没有改 policy，没有用 GPU，也没有运行 K、A4 或训练。

按三级规则，Codex 可以直接修一轮再交回；修完仍判 BLOCK，就停下询问用户。
