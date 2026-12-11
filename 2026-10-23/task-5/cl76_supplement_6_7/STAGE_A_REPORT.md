# CL v0.76.2 阶段 A 报告：第 6、7 批补证工具（本地实现与测试）

状态：**DRAFT_NOT_FROZEN**。只做阶段 A。未连服务器，未部署，未执行阶段 B。由 CL v0.80 P1 派发（2026-10-28）。

## 0. 依据与范围

| 文件 | SHA-256 |
|---|---|
| `cl76_supplement_6_7\PROMPT_CL_v0_76_2_supplement_batches_6_7.md` | `c045bb80d7750cf3296aecc10622430d1214962c43421e13c736e1792b4abf86`（与派发消息一致） |
| `cl77_training_approval\INTERFACE_ALIGNMENT_v0_79_1_DRAFT.md`（上位约束） | `cdf34063614d79f62e654c4b28653f359d788965533f722a9a4e9b6bbfde44a6` |
| `cl80_local_prep\PROMPT_CL_v0_80_local_preparation.md` | `555db555713bf8b39e11ba9ada0174b3329bced34cbcccbafe52506b161caa44` |
| 服务器配置本地副本 `cl75_driver_v4\stage_b\SERIAL_CONFIG_v4_BOUND.json` | `0fb017ff90be8f529b45283915c0c7e8d6a1308428351d98028096a5634d01c3` |

**没有改动的东西**
- `cl75_driver_v4\` 与 `stage_b*`：本会话未改动任何文件。
  - 开工时对 114 个文件做了 SHA 基线，收尾复核时这 114 个文件逐字节不变。
  - 期间多出一个文件 `stage_c\evidence\polls\poll_007.json`，是 CL63 会话阶段 C 轮询写入的，不是本会话所为。
- 所有导入 `cl75_driver_v4` 代码的测试都用 `python -B` 运行，不在该目录生成 `__pycache__`。

**新文件**全部在 `cl76_supplement_6_7\` 下。

---

## 1. 文件与 SHA

| 文件 | SHA-256 | 说明 |
|---|---|---|
| `supplement_committed.py` | `f7b0efb9ddc98b4b7e9109e99c4a3baf43816f048a52957de2a96de70febd610` | 新工具，见 §3 |
| `local_ledgers_supplement.py` | `e7d111b5af435233e151e080dbad8e1bb534f322fb259f9e422d73dd33417366` | 本机登记簿 `append_supplement`，见 §3.5 |
| `config\SUPPLEMENT_CONFIG_v1.json` | `81332d9c14c3bd275cf0386e0c6f69c8184a895c292ba965a6a68b651ae580fd` | 由 `0fb017ff…` 派生，见 §2 |
| `config\build_supplement_config.py` | `1f28af4a4cd806a1c1894404ca23c5747269e8d1224dcb8b844862a8598c31cf` | 部署集暂存与配置派生（只读来源，`xb` 写出） |
| `config\build_supplement_config.out.json` | `b884b699774e456a5ade5bb0b7a69695e3c7cc1be32fa1c50cad9894d67e8a8b` | 派生输出 |
| `tests\test_supplement_flow.py` | `d12f134f8053881cb50080ecc185a01a27d229bd8136f2a4a7682c57f97a4bf8` | 流程测试 |
| `tests\test_supp_shell_landlock_wsl.py` | `1259bfa39c867a5d2dfd92d13d7f0d2fa08dabd66ad3091a1084853f7cf5151a` | WSL Landlock |
| `tests\test_checker_nonsuccess.py` | `c12bb77c1f29c0ac752cdde461b1fa8024b88f9521f7d8724aa82137006251dd` | checker 非成功路径 (i)(ii)(iii′) |
| `tests\test_local_register.py` | `ee9d8cfb2ef3d47d5977dddfaf2dfbdbd42cd4ef31e2d776ef3b0a300307f510` | 登记簿 |

**部署集暂存** `deploy\task_CL76_supplement_v1\`（本地，阶段 B 才部署到 `P/code/task_CL76_supplement_v1/`）：
- 15 个 v4 部署文件，与 v4 `PAYLOAD_MANIFEST.json` 逐个 SHA 相同（构建脚本断言）：
  - 11 个代码文件：`serial_driver.py` `567968a6…`、`expected_set.py` `99d29000…`、`v4_rules.py` `a3b31653…`、`verify_full_h5.py` `a379a0df…`、`dev_filter_confirm.py` `c2751410…`、`d_parent.py` `1f6d777b…`、`run_full_autobot_h5.py` `e7f999e0…`、`base_dataset_provenance.py` `8eb457b6…`、`shared_budget.py` `69d650f2…`、`ledger_client.py` `b048aabe…`、`supervisor.py` `4c741ed7…`；
  - 4 个输入：`inputs\a_ego_exclusions.json` `069876ae…`、`batch1_scene_manifest.json` `cdc893d8…`、`dev_scene_manifest.json` `31a32838…`、`dev_targets_ego.csv.gz` `b8437ddb…`。
- 另加 `supplement_committed.py` `f7b0efb9…`。

**证据**（`evidence\`）

| 文件 | SHA-256 |
|---|---|
| `test_supplement_flow.out.json` | `46ad0fbbfdb5d5f6d7f7dfe6f42743b7503de5516c31b65c8399821a6ca42a5d` |
| `test_supp_shell_landlock_wsl.out.json` | `5fd3e33b71f988b77e76b73298347f065a582a86b6f1a58a23c1d21f85b85bd3` |
| `test_checker_nonsuccess.out.json` | `39920ea27ce6b8216afc25ae394d11e061555f8a8de044d6eaf6be7462af61df` |
| `test_local_register.out.json` | `b58b33e97bc7ad71166a06cb7c8f2f51676e9abe4f8e37bbadfd36def93f22be` |

三个 `*.stderr.txt` 均为空文件。

## 2. 配置派生 diff（`0fb017ff…` → `81332d9c…`）

**顶层键对比**（构建脚本输出，并由测试 `test_config_derivation_and_load` 复核）：
- 改动 3 个：`schema`、`code_dir`、`code_sha256`；新增 1 个：`supplement`；删除 0 个；不变 35 个。
- `schema`：`cl75-serial-config-v4` → `cl76-supplement-config-v1`。
- `code_dir`：`…/code/task_CL75_h5_serial_v4` → `/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL76_supplement_v1`。
- `code_sha256`：原 11 个文件的值逐键相同，另加 `supplement_committed.py: f7b0efb9…`。
- 逐键相同的绑定包括：修订版 SHA `b1022060…`、规则版本 `cl74-v0.74-rev1200-b1022060`、checker `dee55254…`、MetaDrive `f4b440f4…`、`a_ego_exclusions`、`read_config`、外壳参数（memory.max 12 GiB、tmpfs 2 GiB、rlimit_as、wall 21,600 s）、`sequence`、`resume`、`acceptance`。

**`supplement` 段**

| 字段 | 第 6 批 r2 | 第 7 批 |
|---|---|---|
| token | `c8f9bda2e52743e59083faea2f10922b` | `12840f22610844b9badbc95aaf087d91` |
| task_id | `cl65-train-s02-batch-0006-autobot-full-r2` | `cl63-train-s02-batch-0007-autobot-full` |
| output_root | `…/data/h5/train-s02-batch-0006-autobot-full-r2` | `…/data/h5/train-s02-batch-0007-autobot-full` |
| COMMITTED 回执（server 路径 + SHA） | `…/task_CL65_h5_batch0006_r2/D_PARENT_RECEIPT.json` `a4e760c5…` | `…/task_CL72_h5_serial/train-s02-batch-0007/run-1793119436212479036/BATCH_RECEIPT.json` `2cf74cfa…` |
| 回执内 tree_state（`steps[two_snapshots].second`） | `21d542a5e55def97b808c639a5616330d71160f52ec7907eec01b9a60bbce173` | `12a890ba0370add80dd234e858808d58b444856024009a50dba59c5b4ca3efb2` |
| 回执内 actual（`steps[commit].result.committed_bytes`） | 28,520,534,016 | 26,093,850,624 |
| 内容清单 SHA（`steps[commit].manifest_sha256`） | `3a8b73ea…` | `08218cb9…` |
| 场景 manifest SHA | `cef7a109…` | `770be1e5…` |
| 预占 R（回执 `reservation_bytes`） | 36,118,081,536 | 33,092,820,992 |
| R 的复核 | = `d_parent.batch_reservation(41,600)` | = `d_parent.batch_reservation(38,063)` |
| A 期望文件 SHA | `355221cd…` | `355221cd…` |
| targets / anchors | 41,600 / 3,532 | 38,063 / 3,605 |
| 来源 | `stage1r2_config.json`（`bdb48c65…`）+ 回执本地副本 | v4 配置 `sequence[batch-0007]` + 回执本地副本 |

- 两张回执的本地副本 SHA 与配置中的绑定值相同（测试断言）。
- 第 7 批各键与 v4 `sequence` 条目相同，`load_config` 也会强制检查。

**待裁定 1：顶层 `status` 键**
- 顶层 `status` 沿用 v4 原值 `BOUND_FOR_STAGE_B`，因为 v0.76.2 规定只改三键。
- 本文件的实际状态以 `supplement.status = STAGE_A_LOCAL_DRAFT_NOT_FROZEN_NOT_DEPLOYED` 为准。
- v0.80 总规则要求生成文件状态为 DRAFT_NOT_FROZEN，两条规则在这个键上冲突。

**观测（不改）：输入路径仍指向 v4 目录**
- `a_ego_exclusions.path` 与 `inputs_deploy` 按"逐键相同"仍指向 v4 代码目录 `task_CL75_h5_serial_v4/inputs/…`。这是服务器上既有、SHA 绑定的文件。
- 新代码目录里的 `inputs\` 副本不被任何绑定引用。

## 3. 实现要点（对照 v0.76.2 阶段 A 第 1 项）

### 3.1 (a) 文件层：不过则不进外壳，BLOCKED

账本只经 `serial_driver.StatusOnly` 访问，它只暴露 `status()`。

**`committed_problems`**
- 逐行就是 v4 `start_problems` 第 968–990 行（`resume.prior_committed` 那一段）。
- 唯一改动：循环里的 `continue` 改为 `return`。测试按行比对，22 行相同。
- 检查内容：
  - 回执 SHA 绑定，状态为 COMMITTED，token 相符；
  - 账本 COMMITTED，task 与 output 一致；
  - 产物 tree_state 等于回执 `two_snapshots.second`；
  - `sha256_manifest` 等于回执 `commit.manifest_sha256`。

**另加的核对**
- 账本 `actual_written_bytes` = 回执 `commit.result.committed_bytes`；
- 配置所记的 tree_state、actual、内容清单、R 均等于回执；
- 产物 tree_state 等于配置值。

**identity_before** = `product_identity`，即 tree_state + `0.h5` SHA + `provenance.jsonl` SHA。

### 3.2 (b) SUPP_EXPECT 外壳

**plan 的生成方式**
- 用 v4 的 `expect_plan(bcfg, 'ACCEPT_EXPECT', rundir, R)` 生成 plan。
- 只把 `role` 改为 `SUPP_EXPECT`，回执名改为 `supervisor_receipt_supp_expect.json`。

**与 ACCEPT_EXPECT 逐键相同**（测试断言）：
- tmpfs、shm、FSIZE = R、rlimit_as、wall、heartbeat、max_files、hash_limit；
- `writable_dirs` 只有 `control/supplement/<token>/run-*`；
- `expect` 段：worker、checker `dee55254`、`product_dir` = 产物。

**启动**：经 `d_parent.shell_command` 与 `launch_shell` 启动 supervisor v2，运行原样的 `expected_set.py`；之后做 v4 `make_proof` 的退出证明。

### 3.3 (c) 显式检查：只登记，不映射

| 检查 | 计算 |
|---|---|
| (c1) | 外壳：worker 退出 0、退出证明 ok、回执无 OOM/swap、`expected_set.json` 可读；`judge_expected` 的 `EXPECT_INVALID` 项为空；四时间点 `s_scan_done ≤ s_inputs_bound ≤ checker_started ≤ checker_ended`；S 绑定 12 项（与 `judge_expected` 的绑定核对同式，含"checker consumed the S targets"和"checker code dee55254"） |
| (c2) | 由锚点行重算 E_recalc ≠ E_stored 的个数为 0，且与报告值一致 |
| (c3) | `out_of_rule` 与 `track_set_mismatches` 均为 0；容差内差异只登记 |
| (c4) | H（身份表中 actual ≥ 1 的身份）对 A（配置绑定的 A 文件，`a_rows_for` 核 SHA）：H∖A、A∖H、重复、未映射均为 0；另核产物 `checker_plan.json` 中 v3 checker 消费的 A 的 SHA 等于配置值 |
| (c5) | H 对 S 的缺、多、重复、未映射四个计数，附逐条明细 |
| (c6) | `v4_rules.classify_d`：类 I / 类 II / 反向 / 未归类 |

- `judge_expected` 只为报告给出 `statuses` 与 `verification_status`，映射不读它们。

### 3.4 (d)(e) 收尾与映射

**(d) 收尾**：重算 identity_after，得到 (c7) = identity_after 等于 identity_before，且 tree_state 等于配置值。

**(c7) 不过**
- 不写 SUPPLEMENT 记录。
- run 报告只写 `record_status: INVALID`，没有 `result` 字段。
- 返回 BLOCKED，第 7 批不启动。

**(e) 映射**（`map_result`，纯函数）按 §0 原样：
- **CONSISTENT**：(c1)(c2)(c3)(c4)(c7) 全过，H∖S = ∅、S∖H = ∅、类 I/II/反向/未归类全为 0。
- **DIFFERENCES_REGISTERED**：同样五项全过，H∖S = ∅，S∖H 非空且等于类 I 集合，类 II/反向/未归类为 0。
- **BLOCKED**：其他任何情况。

**写出**：记录以 `xb` 写到 `control/supplement/SUPPLEMENT_<token>.json`。
- schema `cl76-supplement-v1`；字段同 ACCEPTANCE 记录。
- 另加：`result`、`result_reasons`、(c1)–(c7) 逐项值、`H_vs_A` / `H_vs_S` 四计数、`S_minus_H` 逐条明细、`D_details`、`time_points`、`verification_status`、`statuses`、`step_order`。
- 同时打印到 stdout。

**`S_minus_H` 每条的字段**：
- 锚点、scenario_id、track_id；
- A 排除原因，以及 A 侧位移 `moving_distance_m`（取自 `a_ego_exclusions.json`）；
- S 侧 `s_moving_distance`。

**待裁定 2：S 侧 moving_distance 为空**
- 原样的 `expected_set.py` 不逐 track 写出 moving_distance，所以 `s_moving_distance` 留空（null），并附说明。
- 若要填值，需要另定只读读取方式（例如在阶段 B 对 S∖H 的少数条目另读场景）。

### 3.5 本机登记簿

**为什么是新文件**：本会话不得改 `cl75_driver_v4\`，所以没有给 `local_ledgers.py` 加函数，而是新建 `local_ledgers_supplement.py`。
- 它核对 `local_ledgers.py` 的 SHA = `5bbefd80…`，再以只读方式导入，复用其原样的 `append`（只追加、重复键拒绝、既有字节为前缀）。
- 目标登记簿是 `cl74_contract_revision\SUPPLEMENT_LEDGER.jsonl`。本阶段没有创建它，测试只用临时文件。

### 3.6 静态约束

- 工具中没有任何账本写调用（reserve / authorize_write / commit / hold / close_held / extend）；
- 没有 remove / unlink / rmtree / rmdir / truncate / rename / replace / kill / killpg；
- 唯一的账本句柄是 `S.StatusOnly(LedgerClient(…))`。

以上由 AST 测试断言。

## 4. 测试逐条结果

### 4.1 流程测试 `test_supplement_flow.py`：10/10 PASS

测试环境：真实账本模块（`cross_stage_ledger.py` `81af7620`，进程内 SQLite）、真实 `d_parent` / `serial_driver` v4 / `v4_rules`、伪 SUPP_EXPECT 外壳。

| 用例 | 结果与要点 |
|---|---|
| 两批 CONSISTENT + 步骤顺序 | PASS。两批记录 `step_order` = a_files → b_shell → c1…c6 → c7 → map → write；四计数全 0；无任何账本写调用 |
| SUPP 外壳 = ACCEPT_EXPECT 外壳 | PASS。写域只有 `supplement/<token>/run-*`；FSIZE = R = `batch_reservation(targets)`；除回执名外 shell 段逐键相同；`expect` 段逐键相同 |
| S∖H 为 1 条类 I → DIFFERENCES_REGISTERED | PASS。明细字段齐全：锚点、scenario_id、track、A 排除原因、A 侧位移 0.41、S 侧 moving_distance 为 null 并附说明；记录中无"接受"字样，也无 "accept"；第 7 批照常运行（CONSISTENT） |
| 混合错误，各一例，均 BLOCKED，且第 7 批未启动 | PASS，见下表 |
| 第一层拒绝 | PASS。账本 HELD（非 COMMITTED）、产物多一个文件（tree_state 与回执不符）、账本 actual + 1：三种情况都不进外壳、不写记录，run 报告无 `result`，第 7 批未启动 |
| `identity_after ≠ identity_before` | PASS。外壳内改动 `provenance.jsonl` → 无 SUPPLEMENT 记录；`supplement/` 下没有任何带 `result` 字段的 JSON；run 报告 `record_status` 为 INVALID；步骤停在 c7（无 map）；第 7 批未启动 |
| 映射纯函数表 | PASS。7 种组合（含"H = S 但 D ≠ ∅"、"c7 不过"） |
| 第一层代码 = v4 续跑检查代码 | PASS。v4 第 968–990 行，22 行逐行相同 |
| 静态检查 | PASS |
| 配置派生与加载 | PASS。部署暂存件 SHA = `code_sha256`；`load_config` 通过；`check_code` 在非服务器路径下拒绝 |

**混合错误各一例**

| 混合错误 | 不通过的检查 / 理由 | H_vs_S（缺/多） |
|---|---|---|
| 类 I 缺失 + 一条反向 | H∖S 非空（1），反向 1 | 1 / 1 |
| 类 I 缺失 + 成员不一致 | (c2) | 1 / 0 |
| 类 I 缺失 + 整数字段差 1 | (c3) | 1 / 0 |
| 类 I 缺失 + H 多一条身份 | (c4)：H∖A = 1 | 1 / 1 |
| 类 I 缺失 + checker 用 A | (c1)：`checker consumed the S targets` = false | 1 / 0 |
| 类 I 缺失 + checker 先于绑定启动 | (c1)：order 不过 | 1 / 0 |
| S∖H 含一条未归类 | S∖H ≠ 类 I 集合，未归类 1 | 1 / 0 |
| H = S 但 D ≠ ∅ | (c4)：H∖A = 1（即 H ≠ A，与 v3 登记矛盾） | 0 / 0 |

第 6 批 BLOCKED 时第 7 批不启动：以上每一例都断言了第 7 批没有外壳、没有 run 目录、没有记录。

### 4.2 WSL Landlock `test_supp_shell_landlock_wsl.py`：PASS

**环境**：WSL Ubuntu 22.04，内核 6.18.33.2，Landlock ABI 7。使用部署暂存件中真实的 `supervisor.py` `4c741ed7`，经 unshare 运行；shell 段由 `supp_plan` 生成。

**结果**
- 对产物目录的六种写入都是 PermissionError：新建、追加、截断、mkdir、rename、unlink。
- 读产物正常；产物目录列表与 SHA 前后相同。
- 写 run 目录成功；在 run 目录旁（`supplement/<token>/`）写入也是 PermissionError。
- 可写规则只有：`/tmp`、`/dev/shm`、`…/supplement/c8f9bda2…/run-1`、`/dev/null`。

**未覆盖**：systemd-run scope（WSL 没有）。

### 4.3 映射时点

- **(c7) 失败的用例**：不存在任何带 `result` 字段的记录（§4.1）。
- **正常用例**：记录的 `step_order` 断言为 (c1)–(c6) → (c7) → map → write。
- **代码层面**：`supplement_batch` 在 (c7) 之后才调用 `map_result`。

### 4.4 checker 非成功路径的证据 `test_checker_nonsuccess.py`：三项 PASS

**(i) 第 8 批真实 checker 的输出**

文件：`cl63_serial_driver\launch_v0_72\evidence\final\files\data\h5\train-s02-batch-0008-autobot-full\checker.stdout.json`。
- 4,932,638 B，SHA `d4b65d102f5c2dcc42deccf56bc500095f46001ceaab3f2eaee2544ee9282ca1`；
- 与 v0.72 `SSH_EXIT.json` 第 228–232 行登记的大小、SHA 相同；
- checker 代码为 `dee55254…`。

`gate_report.json` 记 `checker_returncode: 1`、`status FAIL`，checker 自报 `status: FAIL`。各比对字段在文件中的位置（字节偏移）：

| 字段 | 字节偏移 | 值 |
|---|---|---|
| `missing_count`（缺） | 247 | 0 |
| `status` | 319 | FAIL |
| `checker_execution` | 338 | code `dee55254…` |
| `duplicate_identity_count`（重复） | 634 | 0 |
| `identity_count_table` | 774 | 33,590 行 |
| `targets_actual` | 4,932,542 | 33,590 |
| `targets_expected` | 4,932,567 | 33,589 |
| `unexpected_count`（多） | 4,932,594 | 1 |
| `unmapped_count`（未映射） | 4,932,617 | 0 |

- 身份表中 actual > expected 的一行是 `("2021.05.26.17.38.48_veh-47", 1622065746000411, "ego")`，与 B-3 的类 I 条目相同。
- 字段名说明：checker 中没有字面名为 extra / duplicates 的字段；"多"对应 `unexpected_count`，"重复"对应 `duplicate_identity_count`。

**(ii) 真实 worker + checker 替身**

- **worker**：真实的 `expected_set.py`（`99d29000…`）。
- **场景**：6 个本地真实 ScenarioNet nuPlan 场景，按 v0.75 演练方式补到 81 帧；recording_id 取自各场景的 `log_name`。
- **流程**：worker 走实际 worker → checker 接口，checker 为 v0.75 演练替身，按例返回 exit 1。
- **两例**：
  - S 缺一条：缺 1，多 0；
  - H 多一条：缺 0，多 1。
- 两例中 worker 都退出 0，`expected_set.json` 仍包含：S（56 个三元组）、逐锚点 s_ids / erecalc_ids、membership、numeric、checker 输出（returncode 1、status FAIL、全部计数）、四个时间点。
- 本工具的 `checks_c1_c6` 在此之上完成了 (c1)–(c6)，映射为 BLOCKED。
- 替身的代码 SHA 不是 `dee55254`，因此 (c1) 的"checker code dee55254"一项按构造为 false。

**(iii′) 真实 checker + h5py 替身**

- **checker**：真实的 `corrected_target_gate.py`（`dee55254…`，未改）与 `frozen_sample_expectations.py`（`1181c0ed…`）。
- **基线**（H = S）：checker 退出 0、PASS，映射为 CONSISTENT。
- **S 缺一条、H 多一条**：checker 退出 1、FAIL，计数分别为 missing 1 / unexpected 1；(c1) 全过（含"checker code dee55254"），只有 (c4) 不过（因为夹具中 A = S），映射为 BLOCKED。

**(iii) 真实小 H5 夹具：未完成**
- 本机所有 Python（3.9.13、miniconda 3.12.7、Wayformer env）都没有 h5py，安装它属于下载。
- (iii′) 用的 h5py 替身只是按 checker 第 130–133 行的访问方式读一个 JSON 记录表。
- 因此**本地证据尚未覆盖完整真实调用链中的真实 H5 读取**，替身测试不构成端到端通过。
- 服务器上的真实调用链只有阶段 B 实跑才能证实。

### 4.5 本机登记簿 `test_local_register.py`：PASS

- 两次追加：第二次之后，原有字节仍是前缀。
- 以下五种情况都被拒绝，且登记簿字节不变：
  - 重复 token；
  - 无 `result`（(c7) 情形）；
  - identity 改变；
  - 别的规则版本；
  - 未知结果值 `ACCEPTED`。

### 4.6 未重测

真实场景上的 worker 没有重测：`expected_set.py` 未改，沿用 v0.75 阶段 A 的 7/7 与 B-3 的服务器实测。(ii)(iii′) 顺带在 6 个真实场景上又跑了 7 次 worker。

## 5. 与 B-3 的 ACCEPT_EXPECT 实现（`serial_driver.accept_residual`）的差异清单

**提示列出的预期差异**
1. 第一层改为 COMMITTED 回执核对（§3.1），不再核对 close_held / CLOSED_RESIDUAL。
2. 没有 ACCEPT_VERIFY。
3. (c1)–(c7) 显式检查与三分映射，取代 PASS/REFUSED；`judge_expected` 只用于报告。
4. 记录与登记簿名称：`supplement/SUPPLEMENT_<token>.json`（schema `cl76-supplement-v1`），本机 `SUPPLEMENT_LEDGER.jsonl`。

**超出上面"应只有"清单的差异**（如实列出，均待审）

5. **命名**
   - 外壳 role 为 `SUPP_EXPECT`，回执名为 `supervisor_receipt_supp_expect.json`，plan 文件为 `plan_supp_expect.json`；
   - run 目录为 `supplement/<token>/run-*`，不是 `acceptance/…`。
   - 外壳参数不变（§4.1 断言）。
6. **没有 `--ruling`**：补证不接受任何裁定文件，数值超出规则即 (c3) 不过。
7. **进程引用检查的位置**
   - accept_residual 的第二层在进外壳之前显式调用 `_processes_referencing(product)`；本工具第一层没有这一步。
   - 产物的进程引用只在外壳后的退出证明（`d_parent.exit_proof` 的 refs）中检查。
   - **待裁定 3**：是否在第一层加入这一检查。
8. **多加的核对**
   - 第一层：配置记录的 tree_state、actual、内容清单、R 与回执一致（§3.1）；
   - (c4)：v3 checker 消费的 A 的 SHA 等于配置值。
9. **(c7) 不过时的处理**
   - 本工具：不写记录，run 报告不带 `result`。
   - accept_residual 的做法：写 `ACCEPT_RESIDUAL_REPORT.json`，其中 `result = REFUSED`。
10. **本机登记**：放在新文件 `local_ledgers_supplement.py` 中，因为 `local_ledgers.py` 不得改（§3.5）。

## 6. 未决项（待裁定）

1. 配置顶层 `status` 沿用 `BOUND_FOR_STAGE_B` 与 v0.80 的 DRAFT_NOT_FROZEN 规则冲突（§2）。待裁定。
2. S 侧 `moving_distance` 原样 worker 不提供，留空（§3.4）。待裁定。
3. 第一层是否加入进程引用检查（§5 第 7 条）。待裁定。
4. 第 5–10 条差异是否接受。待裁定。
5. 真实 H5 小夹具 (iii) 未完成；真实 H5 读取由阶段 B 实跑覆盖，还是另行处理。待裁定。

---

**交付后停。阶段 B 须在阶段 C 驱动退出、`SERIAL_RUN_REPORT_v4.md` 交付后，另凭「批准 CL v0.76.2 阶段 B」执行。**
