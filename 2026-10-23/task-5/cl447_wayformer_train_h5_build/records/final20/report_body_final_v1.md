# CL447 最终报告：Wayformer（K = 31）nuPlan 训练 H5，20 批全部建成并逐批核过

- **用处：** 20 批训练 H5 都已建成，并逐批核过与 AutoBot 同批的身份，这是 Wayformer 三颗种子（CL471）开训的依据。完成数只取一份脚本的输出：盘点脚本 v2，只跑了一次。
- **派发：** `T5\cl446_round34_reading_and_wayformer_rulings\PROMPT_CL447_wayformer_train_h5_build_243.md`（`944533743d99f4cf99ff204a54873adba74050e6c982f35c0e54938c8c4f117c`，本轮重新核对一致）。
- **本轮裁定：** `T5\cl569_cl447_0006_v3_and_final_count\RULING_CL447_0006_V3_AND_FINAL_COUNT.md`（`3805a5e40e3c428ae2079c7c29d98fb7d7f2f00e4579469729f88ed88ba7ab5b`，收到时核对一致）。它接续 CL556（`1357106e…`），那份裁定没有改。
- **与阶段回报的关系：** `REPORT_CL447.md`（到 pilot 为止的阶段回报）不改、不取代。本份是它第 11 节承诺的终版回报。门、pilot 与输入身份的细节仍以它为准，本份只引用。
- **时间：** 写前读钟 {{file:records/final20/clock_at_assembly.txt}}（本机，UTC+08:00）。标“243”的是 243 的时钟，比本机慢约 176 秒。
- **核对纪律：** v3（`e91b0c2f…`）、适用说明 01（`7085ab3b…`）、说明 02 第 2 版（`60a5cb6e…`）及其补充 01（`d048f2c0…`）。本轮用了一个只读子代理（第 11 节），范围记录在 `records/final20/agent_stops_scope.md`。

## 0. 结论

1. **完成数：20 批。** 来源只有盘点脚本 v2（`code/watch_v8/receipt_inventory_v2.py`，`6f520834…`），它在 0006 的输出存下之后只跑了一次，末三行如下（原样）：
   `COUNT progress_PASS=20 receipt_bound=20 items17=20 (of 20)`、`WITHOUT_ITEMS17 []`、`INVENTORY CHECKS_PASS`。每批都有 PASS 进度行，回执摘要与进度行一致，并且存有 17 项核对的原始输出。
2. **0006 的专用脚本 v3 运行一次，结果与预期相同：** `RESUME_CHAIN OK`，`RECEIPT_CHECK CHECKS_PASS checks=17`。v2 没有运行。审查方指出 v2 的前提块会在真实回执上 STOP，这是我写错的，原因见 1.1。
3. **20 批合计与登记数逐一相等**（`final_table_v2.py`，跑一次，末行 `FINAL_TABLE CHECKS_PASS stops=0`）：
   - 记录 705,832，等于 AutoBot 20 根的键总数 705,832；
   - A 目标 705,826；锚点 69,149；类 I 6 条，正好在 0002、0003、0005、0008、0013、0019 各 1 条；
   - 每批都满足：记录数 = AutoBot 同批键数 = A + 类 I，A 与锚点各等于配置里该批的条目。
4. **与 AutoBot 构建的差异只有 K 与地图容量决定的四个配置字段**，20 份回执逐份相同（`final_extras_v1.py`，`CONFIG_DIFF equal in 20 of 20`）。XCHECK 记下的 9 个形状不同的字段，在 20 批里都标为由模型决定。
5. **空间约束在整个构建中都没有触碰：**
   - 台账 43 行里，`/mnt/disk1` 最低空闲 5,476,053,319,680 B，高于 4.00 TB 的线；24 次空间门全部通过。
   - Wayformer 的 train + dev H5 合计 1,248,355,092,324 B，低于 2.25 TB 的上限。这个数含 20 批 PASS、门样本、留在 243 上的 3 份失败产物，以及 241 上的开发集 H5。
6. **CL447 本身没有打开任何评估数据**，没有读真值，没有碰 WOMD。另有派发授权的开发集 H5 构建（补充 14，在 241），单列在第 9 节。
7. **中转：** CL471 的日志开始之后中转的 16 批，日志里都有 `verified` 行。两类情形（PASS 超过 2 小时无 `verified`、分块不是 ok）都是 0；最后一批 0019 于日志时间 2026-11-23T09:34:33 核对完。慢的批次原因未确立（cause not established），见第 8 节。
8. **还没做完的事：**
   - (e) 的一次只读查询：243 的时钟过了 11-24 11:20 才能发，结果另交短记录。
   - R4 地图次序对照：等 seed 2 之后、审查方另行派发再做。
   - 243 上的 3 份失败产物：仍在，没有人要求删除，也没有得到删除授权。

## 1. 本轮按 CL569 做的事

### 1.1 (b) 0006 专用脚本：v3 运行一次

**v2 错在哪里，为什么是我的错。** 审查方读出的事实我没有异议：第 2 次尝试的 `carried_steps` 是第 1 次的全部 13 步，最后三步就是超时失败的 `shell_XCHECK`、`exit_proof_XCHECK`、`xcheck`；第 2 次自己的步骤又重跑了这三步，并加了 `two_snapshots`。

v2 的前提块第 4 条做了相反的假设：要求 carried 里没有 XCHECK 步骤，也不与第 2 次的步骤同名。照它运行，结果会是 `RESUME_CHAIN STOP`。

这个信息设计时就在我手里：
- 当时设计用的读取（CL556 报告第 3 节写明是内联读取）印出了第 1 次的步骤名，末尾正是这三步；
- 续跑工具 `code/wf_resume_xcheck.py` 第 72 行写的是 `carried_steps=frx['steps']`，即整表照搬。

我写前提时却把 carried 当成了“到产物检查为止”的前缀。v1 也会因此停下（它排除名为 `xcheck` 的步骤）。独立审阅的代理没有拿到回执（为了不在批准前等于先跑一遍），所以它也看不出来。代理建议的“不分大小写、名字里含 xcheck 即排除”让 v2 更严，但错误在我写的前提本身。

教训：前提块里关于数据结构的每一条，都应当对着设计时读到的原始输出逐条写，而不是凭对续跑流程的理解来写。

**v3 的改法**（只改前提块第 4 条与 `steps` 的构造，17 项一行不动）：
1. carried 必须与第 1 次的全部步骤整表相等，不再只要求是前缀；
2. carried 与第 2 次自己步骤的同名集合，必须恰好是这三步；`product_checks` 必须在 carried 里、不在第 2 次的步骤里；
3. `steps` 写成“carried 去掉这三步，再加上第 2 次自己的步骤”，不靠字典合并时后者顶掉前者；
4. 前提行印出两边的步骤名；
5. 文件头写明：第 4 条是在审查方读了两份回执的步骤名之后改的，v2 从未运行，v1、v2 原样保留。

v1 → v2 中那段解释 v2 改法的代码注释，在 v3 里删掉了，由文件头的说明代替。这是注释，不是代码。

- v3：`code/cl556/verify_receipt_0006_resume_v3.py`，`{{sha:code/cl556/verify_receipt_0006_resume_v3.py}}`。运行前后摘要相同（`records/cl556/scripts_before_cl569_runs.sha256`，`sha256sum -c` 全部 OK）。语法：`records/cl556/syntax_check_v3.txt`（ALL_PARSE，只用 ast 解析，不写字节码）。
- 全文见附录 A，对 v2 的 diff 见附录 B（`records/cl556/verify_receipt_0006_resume_v2_to_v3.diff`），对原脚本的 diff 存在 `records/cl556/verify_receipt_v1_to_0006_resume_v3.diff`。
- 运行（本机 12:33:28），命令照 CL556 报告第 352 行，只把脚本名换成 v3：

```text
python -B code/cl556/verify_receipt_0006_resume_v3.py code/versions/runtime/train-s02-batch-0006/attempt-2/BATCH_RECEIPT.json code/versions/runtime/train-s02-batch-0006/attempt-1/BATCH_RECEIPT.json records/watch_v8/receipts_20261123T085751/fetched/runtime/progress.jsonl deploy/wf_config_v5b.json deploy/wf_config_v4.json ../cl107_formal_v3/DEVIATION_TRAINING_ORDER_A.md records/watch_v8/receipts_20261123T085751/fetched/runtime/space_ledger.jsonl > records/cl556/verify_0006.txt
```

输出 `records/cl556/verify_0006.txt`（`{{sha:records/cl556/verify_0006.txt}}`；标准错误为空，rc 0），原样：

```text
{{file:records/cl556/verify_0006.txt}}
```

### 1.2 (c) 盘点脚本 v2：只运行一次

本机 12:33:40 运行，紧接在 0006 的输出存下之后。命令照 CL556 报告第 332 行；那一行里的“… verify_0012.txt（11 份）”在实际命令里逐个写出（0001–0005、0007–0012），最后一个参数是 `records/cl556/verify_0006.txt`。输出 `records/cl556/receipt_inventory_v2_final.txt`（`{{sha:records/cl556/receipt_inventory_v2_final.txt}}`；标准错误为空，rc 0），原样：

```text
{{file:records/cl556/receipt_inventory_v2_final.txt}}
```

- 与写定的预期相同：`COUNT progress_PASS=20 receipt_bound=20 items17=20 (of 20)`，`WITHOUT_ITEMS17 []`，`INVENTORY CHECKS_PASS`，0020 一行 `from=fetched`。
- v2 是在 v1 印出 0020 的 STOP（`no local receipt`）之后才加的输入（CL556 已写明）。v1 与它的 STOP 输出原样保留。

### 1.3 (d) memwatch：不发信号

- 停止脚本 `remote/s_d13_memwatch_stop.sh`（`0e910965…`）留档，没有发送，没有删。
- `memwatch.sh` 起动时算好 `end = 起动时刻 + 172800 秒`，到点自己退出；按 CL556 的推算，在 243 的 11-24 11:14 前后。

### 1.4 (e) 一次只读查询：脚本已备，未发送

- 脚本 `remote/s_d14_memwatch_check.sh`（`{{sha:remote/s_d14_memwatch_check.sh}}`）：
  - 首条 `nvidia-smi`，然后 `date`。
  - 243 的时钟早于 2026-11-24T11:20:00+08:00 时，什么都不看，印 `RESULT TOO_EARLY`。
  - 否则只读查看：pid 1615651 是否还在（在则印属主、起动时间、命令行）；本账号有没有命令行含 memwatch 的进程；最后印 `RESULT pid=PRESENT|ABSENT memwatch_processes=N`。
  - 不发信号，不写文件。
- 包装器守卫核对：`code/final20/guard_check_v2.py`（`{{sha:code/final20/guard_check_v2.py}}`，v1 的复制，只把预期改为参数）。输出 `records/final20/guard_check_s_d14.txt`：不带、带 `--allow-term-own` 都是 `ACCEPTED`，没有任何含信号词的行，`GUARD_CHECK AS_EXPECTED`。`bash -n` 通过（`records/final20/s_d14_bash_n.txt`）。
- 发送方式：经原版 `ssh_log.py` 发一次，不带 `--allow-term-own`，不重试。
- 提醒：本会话设了一个只触发一次的本机定时提醒，在本机 11-24 11:37（约合 243 的 11:34）。它只在本会话仍开着并且空闲时触发；会话关了就不会触发，那时需要用户提醒我。
- 结果：无论 pid 还在不在，都另写一份短记录，不发信号。

### 1.5 (f) 两个 `.pyc` 与 lint

- 两个 `.pyc` 留着，没有删：
  - `code/cl556/__pycache__/verify_receipt_0006_resume_v1.cpython-39.pyc`
  - `code/watch_v8/__pycache__/receipt_inventory_v2.cpython-39.pyc`
- 本轮的新脚本一律用 `python -B` 运行，语法核对只用 ast 解析。`code/final20/` 下没有生成 `__pycache__`。
- CL556 那次 lint 没有先写预期：照实记下，没有补做。

## 2. 每批结果

每批的数字只来自 PASS 回执；回执摘要必须等于进度行，否则 STOP。

**回执来源**（与盘点 v2 相同的三处）：
- 本机 `code/versions/runtime`；
- 最后一轮轮询 `raw/watch_v3g_v7/state_20261123T085751.b64`；
- 取回的 0020 文件（摘要核对一致）。

**表的生成：** 由 `code/final20/final_table_v2.py`（`{{sha:code/final20/final_table_v2.py}}`）生成，完整原始输出见附录 C。这份脚本不算完成数，只要求盘点 v2 的那一行存在，并原样印出。

**v1 的事故**（说明 02 第 2 版 B 节，四条同时满足后自行处理）：
- **第一次输出：** v1（`{{sha:code/final20/final_table_v1.py}}`）在第一个类 I 批（0002）取 `d['writer']['h5']['sha256']` 时 TypeError 退出。崩溃之前，完成数三行与类 I 名单已印出，都符合预期。输出原样保留：`records/final20/final_table_v1.out.md`、`.err.txt`。
- **诊断：** `code/final20/diag_writer_h5_v1.py` 只印原始值，输出 `records/final20/diag_writer_h5_v1.txt`。查明：`writer.h5` 为 null 的 PASS 回执恰好是 6 个类 I 批（WRITE 退出 1，由 write_accept 接受），其余 14 批都有值。
- **判断：** 这一项只关系到我自己脚本能否运行。该列与 file_list 列只用于显示，没有任何比较用到它们。所以属于 B 节，不属于 C 节。
- **修正：** 另存 v2，没有值处印 `-`；最小剩余空间那一行只对含该字段的门计算，并印出个数。比较项一项不减，预期不变。v2 只跑了一次。v1 → v2 的 diff 见附录 D（`records/final20/final_table_v1_to_v2.diff`）。
- **类 I 批的 0.h5 SHA：** 回执里没有，产物清单摘要（`manifest_sha256`）照列；本轮没有去 243 取产物清单。

**输出的编码：** 本机 Python 重定向的标准输出按 cp936 写，附录 C 里的省略号由合成脚本按 GBK 解码；合成脚本会印出每个被嵌入文件用的解码方式。

### 2.1 合计（原样摘自附录 C）

```text
BATCHES 20 (distinct 20)
TOTAL records      705,832 expected 705,832 OK
TOTAL AutoBot keys 705,832 expected 705,832 OK
TOTAL A targets    705,826 expected 705,826 OK
TOTAL anchors      69,149 expected 69,149 OK
TOTAL class I      6 expected 6 OK
TOTAL 0.h5 bytes 1,067,547,467,066; PASS-attempt seconds 323474.3
```

- **两个登记数各指什么**（阶段回报第 2 节 `REPORT_CL447.md:40`）：705,826 是 A 的训练目标数，705,832 是 AutoBot 实际建成的 20 根 H5 的记录数，差的 6 条就是 AutoBot 接受的类 I。Wayformer 逐批与 AutoBot 同批的键集合相等（17 项中的 R5），合计因此也相等。
- **用时：** 表中“seconds”是 PASS 那次尝试的整批用时。失败尝试的用时另见附录 C 的“attempts that did not pass”：0001 a1 6,290.8 s，0006 a1 34,311.4 s，0011 a1 3,147.4 s，0011 a2 2,963.9 s。0006 的 PASS 尝试只续做了 XCHECK（18,649.5 s）。

### 2.2 门、pilot、输入身份

都不变，以阶段回报为准：
- 固定样本门：`REPORT_CL447.md:49` 起，292/292，ego 7/7，SDC 8/8。
- pilot：第 4 节，`REPORT_CL447.md:65` 起。
- 0006 的输入用的是 CL65 的副本 B：`REPORT_CL447.md:22` 起。
- 其余 19 批的输入绑定：`REPORT_CL447.md:36` 起。

每批的输入摘要（scene_manifest、dataset_mapping、A 表）由配置绑定，writer 每批开工前核对；20 批的配置条目在本轮由 `final_table_v2.py` 核对 A 与锚点。

## 3. 与 AutoBot 构建的差异

阶段回报第 6 节的 7 处（`REPORT_CL447.md:98` 起）不变：
- 1–4 是写进配置的字段：`max_num_agents` 15→32（K）、`max_num_roads` 256→384（地图容量）、`max_points_per_lane` 20→30（地图容量）、`model_name`；
- 5–7 是由 K 与地图容量决定的检查参数与参照形状。

本轮逐份核对（`code/final20/final_extras_v1.py`，`{{sha:code/final20/final_extras_v1.py}}`，跑一次，输出 `records/final20/final_extras_v1.out.txt`，附录 E）：
- 20 份 PASS 回执的 `writer.config_diff_vs_autobot`，全部恰好等于上面四项。
- XCHECK 记下的形状差异，20 批都是同样 9 个字段：`map_polylines`、`map_polylines_center`、`map_polylines_mask`、`obj_trajs`、`obj_trajs_future_mask`、`obj_trajs_future_state`、`obj_trajs_last_pos`、`obj_trajs_mask`、`obj_trajs_pos`。每一处都标 `model_determined`。

构建过程中换过的驱动、配置与 XCHECK 版本（第 4 节），只改调度、重试、串行锁、空间预占与核对的读取顺序，没有改采样、过滤、目标规则或 writer：
- writer `run_full_wayformer_h5.py` 始终是 `10f28c94…`；
- 校验 `verify_full_h5_wf.py` 始终是 `4ee24535…`；
- 原生路径 `wf_native.py` 始终是 `cb660212…`。

上面三者由各次回执所指配置的代码绑定给出（附录 C 的版本表）。

## 4. 代码版本

每次尝试用的驱动、XCHECK、writer、校验与原生代码，都由该回执所指配置里的 `wf_code`（路径与 SHA）给出，见附录 C 的“code versions per attempt”。

| 批 | 配置 | 驱动 | XCHECK |
|---|---|---|---|
| 门 | v2 `5ddc5214` | `wf_driver.py` v2 `f7db21c3` | `wf_xcheck.py` `583cee96` |
| 0001 a1 | v3 `949b283d` | v2 `f7db21c3` | `583cee96` |
| 0001 a2、0002–0005、0006 a1 | v4 `b3b631b7` | v2 `f7db21c3` | `583cee96` |
| 0006 a2（只续做 XCHECK） | v5b `04b7a77e` | `wf_resume_xcheck.py`（本机副本 `54a5132b`，回执不绑定它的摘要），用 v3 驱动模块 `31145655` | `wf_xcheck_v2.py` `626f7780` |
| 0007–0009 | v5b `04b7a77e` | `wf_driver_v3.py` `31145655` | `626f7780` |
| 0010、0011 a1 | v5c `6192a02c` | `wf_driver_v3c.py` `42e09dd7` | `626f7780` |
| 0011 a2、a3 | v5e `fe16a2bc` | `wf_driver_v3e.py` `d90833a7` | `wf_xcheck_v3.py` `c87a8a5c` |
| 0012 | v5d `d1ae7413` | `wf_driver_v3c.py` `42e09dd7` | `c87a8a5c` |
| 0013–0020 | v5g `ff5603c2` | `wf_driver_v3g.py` `476a5ba1` | `c87a8a5c` |

- **本机副本：** 配置绑定的每个代码文件，在本任务目录里都有逐字节相同的副本。核对脚本是 `code/final20/code_bindings_v1.py`（`{{sha:code/final20/code_bindings_v1.py}}`），输出 `records/final20/code_bindings_v1.out.txt`（附录 F）：8 份配置（v2、v3、v4、v5b、v5c、v5d、v5e、v5g）的全部绑定，`BINDINGS CHECKS_PASS missing=0`。
- 续跑工具 `wf_resume_xcheck.py` 不在配置的绑定里；它的本机副本 SHA `54a5132b…` 列在第 14 节。
- `code/wf_driver.py` 这个本机文件名下现在放的是 v3f（`be204dbb…`），v3f 没有建过任何批。v2 驱动的副本在 `code/versions/code/wf_driver.py`。

## 5. 空间账（十进制字节）

**驱动台账：** 驱动自己的台账 `runtime/space_ledger.jsonl` 取自最后一轮轮询，43 行：19 次读数、24 次空间门。读数全表见附录 C，摘要如下：

| 项 | 值 |
|---|---|
| 开工（243 11-21 00:51:56） | 空闲 6,630,547,832,832 |
| 驱动结束（243 11-23 08:48:38） | 空闲 5,476,053,319,680；驱动累计的 Wayformer 已建 1,069,328,011,264 |
| 43 行中最低空闲 | 5,476,053,319,680 ≥ 4,000,000,000,000 |
| 24 次空间门 | 全部 ok、floor_ok、cap_ok；按最坏情况估计的最低剩余 5,407,450,677,248 |

**Wayformer 的 H5**（`final_table_v2.py` 与 `final_extras_v1.py`）：

| 项 | 0.h5 字节 | 来源 |
|---|---|---|
| 20 批 PASS | 1,067,547,467,066 | 20 份 PASS 回执的 `h5_bytes` |
| 门样本 | 441,647,341 | 门回执 |
| 0001 第 1 次（失败，保留） | 23,854,441,378 | 回执的 `writer.h5.sha256` 等于第 2 次的 `a60b7cca…`，字节数取第 2 次的 |
| 0011 第 1、2 次（失败，保留） | 52,787,589,507 × 2 | 已存列表 `raw/r26_phase.txt`（243 11-22 14:32 的 `ls`，`59c0fa18…`） |
| 开发集 H5（241） | 50,936,357,525 | `REPORT_CL447_SUPPLEMENT_14.md:15` |
| **合计** | **1,248,355,092,324** | ≤ 2,250,000,000,000 |

需要说明的三点：
- **附录 C 的“ALL_ROOTS_ALLOCATED”标签有误导。** 它写着含失败产物，但 3 份失败回执里没有 `tree_state`，它们按 0 计入，所以那个数等于驱动的累计 1,069,328,011,264。失败产物的大小只在上表，由 `final_extras_v1.py` 加入。这是我写错的标签，数值本身照脚本输出，没有改。
- 0006 第 1 次与第 2 次是同一个产物目录，第 2 次只续做 XCHECK，只算一次。
- 上表只计 `0.h5`。每个目录另有 `file_list.pkl`、`provenance.jsonl`、日志等，没有计入。附录 C 的目录表把每个 PASS 目录的 `0.h5` 字节与回执 `tree_state` 的实际占用并列，可以逐行对照；失败产物的这些附属文件，在 `raw/r26_phase.txt` 里列有逐个大小。

243 上本任务留下的失败产物：`train-s02-batch-0001-wayformer-full`、`train-s02-batch-0011-wayformer-full`、`train-s02-batch-0011-wayformer-full-a2`。它们按“不删、不改”留着，没有人要求删除，也没有删除授权。

## 6. 构建主机与访问路径

- **构建：** 20 批与门样本都在 243（`/mnt/disk1/thsxw/cl447_wayformer_h5/`）构建，同一份数据没有跨机器拼接。
- **142：** 补充 11 的等价试验目录 `/tmp3/thsxw_wf/cl447_b142` 已在用户确认后删除（`REPORT_CL447_SUPPLEMENT_12A_DELETION.md`），没有产物进入训练 H5。
- **241：** 补充 13 的探针 `cl447_s13` 与补充 14 的排练目录，已在用户确认后删除（`REPORT_CL447_SUPPLEMENT_15_DELETIONS.md`）。补充 14 的开发集 H5 留在 241，只读。
- **访问方式：** 本机经原版 `ssh_log.py`（`a921bbcc…`，密钥，`BatchMode=yes`）访问 243 与 241；142 经 `remote/ssh142.py`（补充 11）。每次调用的原始记录在 `cl131_post_seed2_tools\phase_b\ssh_log\`。本任务的 243 调用：阶段一为 #850–#994（阶段回报第 10 节），最后一次是 0020 的取回 #2115。
- **243 上读过的路径**（只读）：阶段回报第 8 节（`REPORT_CL447.md:127` 起）列出的 AutoBot 代码、配置、20 个训练根（`data/h5/`、`data/h5_trainorder/` 的 `file_list.pkl`、`provenance.jsonl`、`0.h5`，供 XCHECK 读取）、训练场景 index 与 recordings。此后没有新增别的读取类别。写入只在本任务目录。
- **本机读过的别的任务的文件：** CL471 的 `raw/pipeline_local.log`，只读，按 CL506／5e38e682 只读这一份。本轮复制了一次快照进 `records/final20/`（第 8 节）。
- **#2080、#2088、#2095、#2101、#2107：** 这五次发往 243 的调用不是本会话发出的，我没有打开。

## 7. 评估数据声明

- **CL447 本身：** 没有打开、读取或复制任何 dev、confirmation、sealed 的场景、H5 或清单内容，没有读任何真值，没有碰 WOMD 数据。阶段回报第 8 节写明的两点照旧：
  - 目录列表里出现过若干 dev 相关文件名与大小；
  - 取回的 AutoBot 配置里含 dev-v1 条目的元数据，未被使用。
- **训练场景的未来帧：** 由 writer、EXPECT 与检查器读取。按 13A 第 2 条的裁定，这不算真值读取（`REPORT_CL447_SUPPLEMENT_13.md` 第 6 节）。
- **另行派发的开发集 H5（补充 14）：**
  - 在 241 读开发集场景建成，开始前在 `cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md` 登记为“构建，非读取”（`REPORT_CL447_SUPPLEMENT_14.md:195` 起）。
  - 读到未来字段的进程只有自比、写入器、验收三个，只输出条数、身份键与过滤计数。
  - 那是补充 14 授权的事，不属于 CL447 原派发。
- **确认集、封存集：** 没有读，也没有列它们的目录。

## 8. 中转（只作描述；原因未确立）

依据裁定 5e38e682（只读 CL471 的 `pipeline_local.log`，表只作描述，原因写 cause not established）与 CL506（构建结束后两类情形各重算一次）。

**日志快照：** 本机 12:35:15–12:35:17 把那份日志复制一次进 `records/final20/cl471_pipeline_local_snapshot.log`。这是对原文件的唯一一次读取，之后的计算都只用副本。
- 副本 58,005 B，1,357 行，`607d695023f5e21ae977c76e7278140c0264ba9a7468b0475c8a35ebd47e1dfa`；
- 原文件当时的修改时间是 12:25:24（`records/final20/cl471_log_copy_time.txt`）。

**两类情形重算**（未改的 `code/watch_v6/relay_cases_v1.py`，`15783205…`；“现在”取最后一轮轮询里 243 的 08:54:54），原样：

```text
{{file:records/final20/relay_cases_final.txt}}
```

- 0001–0004 在这份日志开始之前就已中转完（日志第一次 tick 写 `done: 4`），日志看不到它们的 `verified` 行。这一点与 v6 起每轮的处理相同，不证明它们的中转正确。
- 构建结束时的 0019、0020 还是 `WAITING`（BUILD_END 报告第 3 节），现在都已有 `verified` 行。
- 情形 1 的“年龄”按轮询的时刻算，所以这次重算只说明：截至快照，16 批都有 `verified` 行，分块行没有不 ok 的。

**逐批中转表：** 由未改的 `code/watch_0013/relay_rate_v1.py`（`d78cfcee…`）对快照算出，原始输出 `records/final20/relay_rate_final.txt`。再由 `code/final20/relay_table_v1.py`（`{{sha:code/final20/relay_table_v1.py}}`）改排成下表：只去掉 0005 对照列与 30% 标记（该线已由 5e38e682 撤销），并放上 243 的 PASS 时间，数字一律照抄。

两列用的时钟不同：PASS 是 243 的时钟，start 与 verified 是 CL471 日志自己的时间戳。我没有核对日志时间戳来自哪台机器的时钟。

{{file:records/final20/relay_table_v1.out.md}}

**观察**（只描述，不推断原因，也不另算统计量）：
- 16 批的分块行全部 ok（not ok 一列都是 0），两类情形的重算 `hits=0`。
- 各批每 GiB 分块秒数的中位数、四分位、均值、压缩大小与 rho_c 见表，例如 0013 的中位数 23.92、0010 的 9.36。
- PASS 与 `start` 两列可以直接对照。两边时钟不同，我没有相减，也没有校正。
- 日志里最后一个 `verified` 是 0019，日志时间 2026-11-23T09:34:33。
- **原因：未确立（cause not established）。** 我在 11-22 20:17 的报告里写过“瓶颈在链路或中转路径”的推断，已在 20:47 的报告里撤回（`REPORT_CL447_WATCH_V6_20261122_2047.md:11`），这里不再推断。

## 9. 发布记录的写法

**(1) 补充 13 第 5 节两句话现在是否成立**（`REPORT_CL447_SUPPLEMENT_13.md:213` 起；补充 14 第 7 节写明训练一半要等 20 批全部通过）。

中文：

> Wayformer 训练 H5 在 243（AMD Ryzen 9 9950X，AVX-512）构建，开发集 H5 定在 241（Intel Core Ultra 7 270K Plus，AVX2）构建；两机 numpy 均为 2.2.6。用同一计划与代码在 241 重建训练批 0001：15,772 条样本中 225 条的 `map_polylines` 只有行序不同（行集合、掩码与中心相同），其余数据集逐字节相同，智能体的被选集合与次序相同。此结果只在批 0001 上观察到，不保证其它批次与开发集相同。训练与评估输入的构建主机不同，据此披露。

英文：

> Training inputs were built on an AVX-512 host and development inputs on an AVX2 host, both with NumPy 2.2.6. In an equivalence probe on training batch 0001, 225 of 15,772 records differed only in the order of map polylines; agent selection and order, and all other stored arrays, were byte-identical. Equivalence was not tested on other batches or on development data.

逐句看：
- **英文第一句现在成立：**
  - 训练一半：20 批都在 243 建成，完成数 20（盘点 v2）；
  - 开发集一半：补充 14 已在 241 建成（`REPORT_CL447_SUPPLEMENT_14.md:14`）；
  - 主机型号与 numpy 版本取自补充 13 的摸查，本轮没有再查 243 或 241。
- 中文“开发集 H5 定在 241 构建”现在可以改为“已在 241 构建”。我没有改上面的引文，因为它是补充 13 交付的原文；建议发布时用“已在”。
- 第二、三句不变：探针只在批 0001 上做过，跨机等价没有在其它批次或开发集上测过。

**(2) 构建脚本的审定状态**（补充 15 记下的裁定，`REPORT_CL447_SUPPLEMENT_15_DELETIONS.md:33`）。发布记录写：

> 构建脚本由执行方冻结、排练并自比。

不写“经审查方审定”。训练 H5 与开发集 H5 两次构建都按这句写。

## 10. 本轮其它须知

- **临时文件（CL556 第 2 节）：**
  - 清单 `SHA256SUMS_BUILD_END_20261123_0902.txt` 里有一行指向本机临时目录的后台任务输出文件，审查方核对时读不到（36 行里 35 行 OK）。
  - 那份文件已在 CL556 复制进 `records/cl556/task_outputs/`，摘要与清单那一行相同。
  - 此后的清单只列任务目录内的文件；本份第 14 节同样如此。
- **#2080 等五次：** 见第 6 节，不是本会话发出、没有打开。
- **子代理：** 本轮用了一个只读子代理，为第 11 节整理停下与修复的索引。
  - 范围记录：`records/final20/agent_stops_scope.md`。提示里原样带了第 13 条，只许用 Read 打开 22 份点名的报告。
  - 它的结论只当草稿。索引里引用的每个“文件:行号”，都由保存的脚本 `code/final20/print_cited_lines_v1.py`（`{{sha:code/final20/print_cited_lines_v1.py}}`）印出原文：`records/final20/cited_lines.txt`。
- **本轮新写、运行过一次的脚本：** 都先定摘要、运行后 `sha256sum -c` OK，记录是 `records/final20/*.before.sha256` 与 `records/cl556/scripts_before_cl569_runs.sha256`。
  - `show_structure_v1.py` 只用于设计时读结构，不下判断，输出 `records/final20/show_structure_v1.txt`。
  - 本轮没有用内联 Python。
- **本轮没有向 243、241、142 发送任何东西。** (e) 的查询还没发。
- **0006 v2 的错误：** 见 1.1。

## 11. 停下、失败与修复的索引（构建全程）

由只读子代理从 22 份已交付报告整理（范围见第 10 节），原样收录，未改一字。引用行的原文见 `records/final20/cited_lines.txt`，末行为 `{{file:records/final20/cited_lines_last.txt}}`：
- 表里引用的每一行都存在。
- 22 处 UNRESOLVED 都在表后的“拿不准”一节，是用省略号缩写的文件名，脚本不去猜它们指哪份报告。

我对照引用原文抽查了第 4、9、11、12、21、33 行，都与原文相符（例如第 12 行的“142 为 aarch64”见 `REPORT_CL447_SUPPLEMENT_11.md:30`）。其余行没有逐行核。

代理在“拿不准”一节列出的几处前后不一致，都是早先报告之间的更正，已在各自后来的报告里写明。它提的 STOP_V3D：那是 v5d 配置的停止标志名（`deploy/wf_config_v5d.json:600` `"stop_file": "STOP_V3D"`）；v5d 用的是 v3c 驱动文件（`REPORT_CL447_SUPPLEMENT_09.md:31`）。

{{file:records/final20/stops_index_agent.md}}

## 12. 未完成

- **(e)：** 243 的时钟过了 11-24 11:20 之后，发一次只读查询（1.4），另交短记录。
- **R4：** 地图次序对照，等 seed 2 之后、审查方派发再做。并列列表 `26e9c978…` 与开发集 H5 `b31ee1e9…` 不动。
- **扫描 v11：** 把更新的清单加进内置的已交付列表，并修正无时间戳重复记录的问题。本份的扫描仍用 v10，加 `sha256sum -c` 补足它没收录的清单（第 13 节）。
- **失败产物与 `memwatch` 停止脚本：** 留着，等指示。

## 13. 破坏性命令扫描（纪律第 12 条）

{{file:records/final20/scan_summary.txt}}

## 14. 本轮文件与 SHA-256

清单与本报告同目录，文件名是把本报告名的 `REPORT_CL447_FINAL20_` 换成 `SHA256SUMS_FINAL20_`（时间戳相同），只列任务目录内的文件。其中有本轮新写的脚本与原始输出，以及构建所用代码的本机副本（附录 C 版本表中的各文件）、配置和 6 份核对脚本。

# 附录（原始输出，原样）

## 附录 A：`verify_receipt_0006_resume_v3.py` 全文

```python
{{file:code/cl556/verify_receipt_0006_resume_v3.py}}
```

## 附录 B：0006 脚本 v2 → v3 的 diff

```diff
{{file:records/cl556/verify_receipt_0006_resume_v2_to_v3.diff}}
```

## 附录 C：`final_table_v2.py` 的输出（`records/final20/final_table_v2.out.md`，`{{sha:records/final20/final_table_v2.out.md}}`）

{{file:records/final20/final_table_v2.out.md}}

## 附录 D：表脚本 v1 → v2 的 diff，与 v1 的第一次输出

```diff
{{file:records/final20/final_table_v1_to_v2.diff}}
```

v1 的标准错误（`records/final20/final_table_v1.err.txt`）：

```text
{{file:records/final20/final_table_v1.err.txt}}
```

诊断输出（`records/final20/diag_writer_h5_v1.txt`，原样全文）：

```text
{{file:records/final20/diag_writer_h5_v1.txt}}
```

## 附录 E：`final_extras_v1.py` 的输出

```text
{{file:records/final20/final_extras_v1.out.txt}}
```

## 附录 F：`code_bindings_v1.py` 的输出

```text
{{file:records/final20/code_bindings_v1.out.txt}}
```

## 附录 G：报告之前的扫描（`records/final20/scan_before_report.txt`）

```text
{{file:records/final20/scan_before_report.txt}}
```
