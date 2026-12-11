# CL v0.66 报告：为串行驱动补第 1–5 批配置（本地）

## 概要

- **新顺序**：配置扩展为第 7–20 批 → dev → 第 2–5 批 → 第 1 批，共 20 批。
- **驱动改动**：按 2026-10-27 的批准修改了 `serial_driver.py`（内容见第 1 节）。阶段 0 的 7 个代码文件、E writer、checker、原生 `base_dataset.py`、账本代码都没有改动；阶段 0 的代码 SHA 由生成脚本按 `CODE_MANIFEST.json` 逐个断言。
- **测试**：CL63 的 3 个测试文件已更新并全部重跑，另加 1 个新测试文件，4 个全部 PASS。
- **SSH**：没有使用那一次只读 SSH，见第 6 节。
- **部署与启动**：没有部署，没有启动，没有写任何服务器文件。

文中缩写：`T5` = `D:\Codex\2026-10-23\task-5`，`P` = `/mnt/disk1/thsxw/unitraj_av2_v1`，`NL` = `D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23`。

---

## 1. 改动清单与 SHA

### 1.1 `serial_driver.py`（批准的改动）

SHA 由 `a659f05d54f48b0cbcf45051e05adf8e556e27677730708afb603fb4f29121b6` 变为 **`0a6a0307788dec5bb35dfb45b549662b9c10577e52d1162866fb252eaf6c1c3f`**。

| 改动 | 内容 |
|---|---|
| `ORDER` | 改为 7..20、`dev-v1`、2..5、1。`load_config` 要求配置序列与它完全相等 |
| `NO_SAMPLE_ALLOWED` | 新常量，只含 `train-s02-batch-0001` |
| `load_config` 新规则 | 1. 配置必须有 `section_1_1_not_applicable` 列表，且只能列出 `NO_SAMPLE_ALLOWED` 中的批次。<br>2. 任何带样本绑定的批次标了 `section_1_1: NOT_APPLICABLE`，拒绝。<br>3. 列入该列表的训练批必须无样本，并显式标注 `NOT_APPLICABLE`。<br>4. 未列入的训练批必须有样本（`compare` 为 true，样本目标数为正整数）。 |
| 无样本训练批的执行路径 | `batch_cfg`、`make_proof`、`run_entry` 改为按“是否有样本绑定”分支，不再按“是否为训练批”分支。无样本时：VERIFY 只比 dtype/shape，参照第 6 批样本签名（`compare=False`）；退出证明要求 verification 中没有 `sample_comparison`；回执写 `section_1_1: NOT_APPLICABLE`。第 1 批本身仍走未改动的 `d_parent.run_batch` |
| `commit_tokens` | 新增可选 `expected_ledger`：除 COMMITTED 外，还核对该 token 在账本中的 task_id、stage、output_root 与实际记录一致。不一致则在预占前停止 |
| 失败原因 | token 核对失败时，原因中分别列出 `not_committed`、`expected_ledger_mismatch` 和 `source_matches` |

**未改动**：`dev_filter_confirm.py` 仍为 `c2751410426a99b5e2aec662c993fe33d1d4b9b117ccf32d4ead0cde76608dc0`。

### 1.2 测试文件

| 文件 | SHA | 改动 |
|---|---|---|
| `tests\test_serial_driver.py` | `4f3c49ac…` → **`40e15c153a1971553e973b07c11fc75e1dd2aab622ea8c989a033e6246384d0c`** | 合成配置改为 20 批；第 1 批无样本，带 `expected_ledger`；新增用例：20 批全序列、第 1 批 token 核对、5 条配置拒绝规则 |
| `tests\test_dev_inputs_and_config.py` | `c4096392…` → **`1cf3ffb7ae12e6e6b52da01e8059f810a3b9f3f6d8aa1fb1c2e79847869af82f`** | 改为核对新模板（18 个未绑定项） |
| `tests\test_dev_filter_confirm.py` | `b79b70ca33ade652cabe3ddc2bd1745b756f1b8c70031df68ea810dee0c4f5b6`（未改） | — |

### 1.3 新文件（`T5\cl63_serial_driver\batches_1_5\`）

| 文件 | SHA-256 |
|---|---|
| `build_batch1_manifest.py` | `dacc3baf71cafaf216f3efa58f033b2add07688439b7b8ed1dd1e0a8db22a69f` |
| `batch1_scene_manifest.json`（1,416 行） | `cdc893d8d862e0c0224993ea69060e9d707f1621917e90cb878f1527bc76656d` |
| `BATCH1_INPUTS.json` | `595e6111e7bfb876bf050e74438bcbb0da23c67f461f1bb8552a7fff820e5ba9` |
| `build_serial_config_1_5.py` | `c891aa755b90e8a1b6552c047854ba956d35ebb9266b616f8bbae41480400847` |
| **`SERIAL_CONFIG_TEMPLATE_1_5.json`**（20 批） | **`7b22d6c6fc67df46f1dc37b5c558fc58b04346c6e74386bb739e49400a574a9a`** |
| `tests\test_batch1_and_config_1_5.py` | `66f7a1b88d75adfbf11948a2fa52ff8ee5b3a02de2e59aab80ef0303a271920b` |
| `test_results\test_serial_driver.out.json` | `0d6e54f8d20bbbba6c3be95cb5bc5a4a992efd8c871d36581d582718e005f4e7` |
| `test_results\test_dev_filter_confirm.out.json` | `137cbef55d8c036e7429c5e7244db9f5835e2c2c01914107eeb4f56968fccff4` |
| `test_results\test_dev_inputs_and_config.out.json` | `3e7f8ad8083dea8d26ffc1a6095993d18ca0f9471c6e6117fa70ff1005c4c5a8` |
| `test_results\test_batch1_and_config_1_5.out.json` | `c2991085639aeebadda035d35a12ab1f2f25a43d1a0a7927f33970efa4ad5483` |

### 1.4 新模板的 `code_sha256`

| 文件 | SHA |
|---|---|
| `serial_driver.py` | `0a6a0307…` |
| `dev_filter_confirm.py` | `c2751410…` |
| 阶段 0 的 7 个文件 | 与 `CODE_MANIFEST.json` 相同：supervisor `5c94f678…`、d_parent `1f6d777b…`、run_full `e7f999e0…`、verify `189b8a72…`、provenance `8eb457b6…`、shared_budget `69d650f2…`、ledger_client `b048aabe…` |

### 1.5 已过时的 CL63 文件（未改动，仅说明）

以下文件对应旧驱动 `a659f05d`，与当前驱动不一致：
- `config\SERIAL_CONFIG_TEMPLATE.json`（`d73f9497…`，15 批）。新驱动会拒绝它：序列不等于新的 `ORDER`，缺少 `section_1_1_not_applicable`，代码 SHA 也不符。
- `tests\results\`；
- `REPORT.md`、`HANDOFF.json`。

当前有效的是 `batches_1_5\` 下的模板和测试结果。

---

## 2. 第 2–5 批（与第 7–20 批同构）

**来源**：`NL\task_D_recovery_readonly_bindings_v0_1\retrieved\runtime\task_D_train_s02_continuation_v0_27\train-s02-batch-000N\`，是此前只读取回的副本。

**交叉核对**：`NL\task_CL_v0_51_recovery_prep\REBINDING_REGISTRY.json`（`6c361059…`）。

### 2.1 逐项核对结果

| 项 | 第 2–5 批结果 |
|---|---|
| `ACCEPTED_BATCH.json` | 已核，4 批状态均为 PASS |
| E 回执 `autobot.result.json` | 已核，SHA 等于 `ACCEPTED_BATCH.autobot_receipt` |
| `dispatch.result.json` | 已核，SHA 等于 `ACCEPTED_BATCH.scene_receipt` |
| 允许名单 `scene_manifest.json` | 已核：本地副本 SHA 等于 `ACCEPTED_BATCH.manifest`，也等于 dispatch 中的记录；行数等于锚点数 |
| `conversion_binding.json` | 已核，本地副本 SHA 等于 dispatch 中的记录 |
| `dataset_mapping.pkl` | 路径与 SHA 取自 dispatch 记录；**本地没有副本，未核对文件本身** |
| 期望目标（A `355221cd…` 中各批锚点的登记目标） | 已核，由 conversion_binding 与 A 重算 |
| 样本 H5 路径与 SHA | 已核，取自 E 回执 `target_artifact`；E 回执中 checker 为 PASS，identity 表逐行 `actual == expected == 1` |
| 样本 `file_list.pkl` 的 SHA | **未找到**，列为待只读预检绑定项（4 项），驱动在未绑定前拒绝启动 |
| recording token 与索引 token | 已核：取自 dispatch；recording token 与 `REBINDING_REGISTRY.json` 中该批的 entries 集合相同；`batch_indexes` 中该批索引为 COMMITTED，root 等于 dispatch 中的 `scenario_root` |
| 每批第 1 条 recording 的 `.runtime` 8,192 B 差异（v0.51 B 步类别 2） | 按提示处理：允许名单以场景 SHA 为准，writer 读每个场景文件前核 SHA，不做整树核对 |

### 2.2 逐批数值

| 批次 | 场景 / 锚点 | A 目标 | 预占 = FSIZE (B) | 样本目标（§1.1 范围） | 样本提交 (B) | recording / 索引 token |
|---|---|---|---|---|---|---|
| 0002 | 3,622 | 37,291 | 32,432,517,120 | 782 / 37,291 | 537,100,288 | 24 / 1 |
| 0003 | 3,826 | 37,193 | 32,348,696,576 | 673 / 37,193 | 462,450,688 | 21 / 1 |
| 0004 | 3,501 | 33,900 | 29,532,135,424 | 700 / 33,900 | 480,841,728 | 26 / 1 |
| 0005 | 3,501 | 34,286 | 29,862,289,408 | 739 / 34,286 | 507,658,240 | 25 / 1 |

- 第 2 批样本提交 537,100,288 B，与提示一致。
- **与提示不符的一处数字**：第 2–5 批合计 **14,450** 个场景。提示中的 17,982 是 `REBINDING_REGISTRY.json` 中第 2–6 批的合计（14,450 + 第 6 批 3,532）。

---

## 3. 第 1 批（特例）

### 3.1 派生的 scene_manifest

生成脚本 `build_batch1_manifest.py`，构建两次逐字节相同。

**输入：**

| 输入 | 本地路径 | SHA-256 |
|---|---|---|
| `batch_index.json` | `T5\task_D_v0_7_first_batch_limited_plan\morning_readback_v0_1\results\` | `062ad7d36c087175406615e4b3169a6de340beb159382199dff8dceeb3176843` |
| `FIRST_BATCH_ASSOCIATION.json` | `T5\cl61_h5_contract\stage0\evidence\association\` | `ccfd70138445a52ddf98fa765cf540306d1a5d440a1fe3187338b0626382917c` |
| cbound | 同上目录，`train-s02-batch-0001.cbound.json` | `9bdb210eee7f55beab58562a9a1703c501fb7b58114f5b8cdd1541cc7363d965` |
| `dataset_mapping.pkl` | `T5\readonly_h5_four_indices_20261027\originals\data\scenarionet\train-s02-batch-0001\` | `ddd3190c8f4d74f481e69cc07fd2ebbc8397edb70cf0384b26448f4a48cac30d`（等于 `batch_index.json` 中该文件的记录） |
| `production_manifest.json`（对照） | `T5\task_D_v0_7_first_batch_limited_plan\morning_readback_v0_1\` | `3059b1435b1eb2efc9a7b9256dfba237accb2902c92f581545a66441e3aca919`（`identity_count` 1,416；`list_inputs` 指向该 cbound） |

**输出**：`batch1_scene_manifest.json`，1,416 行，SHA `cdc893d8…`。行顺序为 cbound 的行顺序；`batch_id = train-s02-batch-0001`。

**判据（每项均为 1,416/1,416）：**
- scenario_id 等于 cbound 的 start_token；
- association 的 path 都在 `batch_index.json` 中，且 SHA 相同；
- 身份 `(recording_id, actual_anchor_timestamp_us)` 与 cbound 一致；
- `actual_anchor_token` 与 cbound 一致；
- export_name 等于文件名（按构造成立），也等于 `sd_nuplan_v1.1_<scenario_id>.pkl`；
- path 等于 `root/<mapping>/<name>`；
- 一一对应、无重复：路径和身份集合都用尽，mapping 的键集合等于文件名集合。

**`actual_anchor_token` 不进行。** 每行字段必须恰好等于 writer 的 `MANIFEST_FIELDS`，所以这个字段只在生成时核对，写出时再由 cbound 的 start-token 行与 A 对照强制一致。

### 3.2 其余各项

- **期望目标**：A 名单中第 1 批锚点的登记目标，共 **15,772**，与阶段 0 报告、`FIRST_BATCH_PLAN.json`、`MORNING_READBACK.json` 三处一致。用未改动的 writer `full_sample` 和 E 的 `build_expectations` 读派生文件，结果为 1,416 个锚点、15,772 个目标（其中含 ego 的 1,118 个），全部带 start_token，checker 走 `EXISTING_FROZEN_START_TOKEN` 路径。
- **样本 H5：无。** §1.1 记为 `NOT_APPLICABLE`，不以其他对照替代；VERIFY 只比 dtype/shape，参照第 6 批样本签名。旧 1 GiB HELD `973eb53b…` 的输出根是 `…-autobot-sample-gate`，与本批产物目录 `P/data/h5/train-s02-batch-0001-autobot-full` 不同。
- **其他绑定**：start tokens = 服务器上的 cbound（`P/runtime/task_D_train_s02_batch_0001_v0_7_attempt2/lists/…cbound.json`，`9bdb210e…`）；`scenario_root` = `P/data/scenarionet/train-s02-batch-0001`；没有 conversion_binding。
- **提交 token**：已核，来自本地记录，没有用 SSH。
  - 结构：一笔 scenes 预占 `3d00322a14e8425dafb207b91c030547`，覆盖 8 个 recording 和批索引，没有单独的索引 token。
  - 记录中的身份：task_id `task-d-train-s02-batch-0001`，stage `scenes`，output_root `P/data/scenarionet/train-s02-batch-0001`。
  - 10/24 读回时为 COMMITTED：artifact `0fd18a41…`，提交 4,827,504,640 B。

  | 本地记录 | SHA |
  |---|---|
  | `results\scenes.reserve.json` | `7c667125…`（与 `NL\task_D_recovery_readonly_bindings_v0_1` 中取回的副本相同） |
  | `MORNING_READBACK.json` | 本地文件 |
  | `FIRST_BATCH_PLAN.json`（取回副本） | `0ba62da3…` |

  配置中写入 `expected_ledger`。驱动在第 1 批开始时重新读取账本，要求该 token 为 COMMITTED，且 task_id、stage、output_root 三项与记录一致，否则在预占前停止。
- **预占**：按 §3 公式 `ceil4K(15,772 × 684,254 × 1.25) + 512 MiB` = **14,026,940,416 B**。

---

## 4. 未来义务（四闸中每批开始时的值；dev 仍为估计）

第 1–5 批作为序列中靠后的批次计入未来义务。第 7 批开始时的未来义务为其后 19 批的预占之和。

| 批次 | 预占 (B) | 开始时未来义务 (B) |
|---|---|---|
| 0007 | 33,092,820,992 | 571,199,918,080 |
| 0008 | 29,266,132,992 | 541,933,785,088 |
| 0009 | 30,887,813,120 | 511,045,971,968 |
| 0010 | 30,626,086,912 | 480,419,885,056 |
| 0011 | 30,389,166,080 | 450,030,718,976 |
| 0012 | 30,477,262,848 | 419,553,456,128 |
| 0013 | 29,571,481,600 | 389,981,974,528 |
| 0014 | 30,837,350,400 | 359,144,624,128 |
| 0015 | 37,968,986,112 | 321,175,638,016 |
| 0016 | 27,448,582,144 | 293,727,055,872 |
| 0017 | 36,945,174,528 | 256,781,881,344 |
| 0018 | 32,828,530,688 | 223,953,350,656 |
| 0019 | 32,341,000,192 | 191,612,350,464 |
| 0020 | 27,441,741,824 | 164,170,608,640 |
| dev-v1 | 25,968,029,696（估计） | 138,202,578,944 |
| 0002 | 32,432,517,120 | 105,770,061,824 |
| 0003 | 32,348,696,576 | 73,421,365,248 |
| 0004 | 29,532,135,424 | 43,889,229,824 |
| 0005 | 29,862,289,408 | 14,026,940,416 |
| 0001 | 14,026,940,416 | 0 |

- 20 批预占合计 604,292,739,072 B。
- 本地没有核对当前生产账本的占用和 free；四闸会在每批开始时重新读取。

---

## 5. 本地测试（4 个文件，全部 PASS；原始输出在 `test_results\`）

测试方式沿用 CL63：
- 账本：真实 `cross_stage_ledger.py`（`81af7620`），本地临时 SQLite；
- 驱动逻辑：未改动的阶段 0 `d_parent` 和 `shared_budget`；
- 桩：只替换 `launch_shell`、`exit_proof` 和 `os.statvfs`。

### 5.1 v0.66 要求的新增项

| 要求 | 结果 |
|---|---|
| 序列为 7–20、dev、2–5、1，20 批的 plan 与 scope 名互不相同 | 全序列一次跑完：20 笔 COMMITTED，进度文件 20 行，顺序与 `ORDER` 一致。41 个 plan（19 个训练批各 2 个，dev 3 个）的 SHA 全部不同，41 个 scope 名全部不同，20 批的 plan 集合两两不同 |
| 第 1 批的 §1.1 记为不适用，且不触发 hold | 第 1 批状态 COMMITTED，回执 `section_1_1 = NOT_APPLICABLE`，步骤中没有 hold；VERIFY 的退出证明为 `section_1_1_scope = NOT_APPLICABLE`、`scope_ok = True`；VERIFY plan 中 `compare=False`，参照第 6 批样本 |
| 第 1 批派生 manifest 重复生成逐字节相同 | 构建两次，与磁盘文件逐字节相同，SHA 等于 `BATCH1_INPUTS.json` 中的记录 |
| 未来义务包含第 1–5 批 | 第 7 批的未来义务清单等于 `ORDER[1:]`，含第 2–5 批和第 1 批；20 批逐批严格递减，第 1 批为 0；dev 项标为 ESTIMATE |

### 5.2 批准约束的测试（`config_refusals`，都在任何账本调用之前被拒）

| 情形 | 拒绝原因 |
|---|---|
| 带样本的第 2 批标 `NOT_APPLICABLE` | `a batch with a sample binding cannot be NOT_APPLICABLE: train-s02-batch-0002` |
| 第 1 批无样本，但列表为空 | `invalid sequence entry: train-s02-batch-0001` |
| 列表中含第 1 批以外的批次 | `section_1_1_not_applicable may list only ('train-s02-batch-0001',)` |
| 第 1 批在列表中却带样本 | 被拒 |
| 第 1 批在列表中但没有 `NOT_APPLICABLE` 标注 | 被拒 |

### 5.3 第 1 批 token 核对（`batch1_token_record`）

- 按实际记录核对：通过。
- 以下四种情况都判为不通过：账本状态为 HELD（列入 `not_committed`）；task_id 不符、output_root 不符、stage 不符（都列入 `expected_ledger_mismatch`）。
- 整串运行：在账本中把该 token 的 task_id 改掉后，前 19 批 COMMITTED，第 1 批 `STOPPED_BEFORE_RESERVE`，没有预占，没有产物目录。原因为 `commit token check failed: not_committed=[] expected_ledger_mismatch=['b1-scenes'] source_matches=None`。

### 5.4 CL63 原有项（全部重跑通过）

- 三批连续成功，进度 3 行，未来义务递减：13,151,428,608 → 12,520,472,576 → 11,880,960,000，这些值现在包含合成配置中第 1–5 批的预占。
- 第二批判据失败（OOM；§1.1 不等）和外壳异常结束：hold → CLOSED_RESIDUAL，第三批无预占。
- 第二批四闸不过：预占前停止，不建目录。
- 续跑的允许和各类拒绝。
- dev 周期，以及 4 种 dev 失败场景。
- 脱离 SSH。
- 静态检查：没有删除、改名、改写的调用。

两个文件的结果：
- `test_dev_filter_confirm`：与 CL63 相同（`EGO_KEPT` / `EGO_DROPPED` / `EGO_DROPPED` / `FILTER_NOT_INVOKED`）。
- `test_dev_inputs_and_config`：新模板 18 个未绑定项被拒；`finalize_config` 恰好只填这 18 项；dev 数值不变。

### 5.5 新模板的接受测试（`test_batch1_and_config_1_5`）

- `load_config` 拒绝原模板（18 个未绑定项）。
- 用假预检值填好之后，`load_config` 接受，说明新驱动的校验规则接受真实的 20 批配置。
- 模板中 `code_sha256` 的 9 项都等于磁盘文件。
- `section_1_1_not_applicable` 只有第 1 批；无样本的条目只有 dev 和第 1 批。

**运行命令：**

```
cd D:\Codex\2026-10-23\task-5\cl63_serial_driver\tests
python test_serial_driver.py
python test_dev_filter_confirm.py
python test_dev_inputs_and_config.py
cd ..\batches_1_5\tests
python test_batch1_and_config_1_5.py
```

---

## 6. 那一次只读 SSH：没有使用

- **原因**：
  - 提示 §3 规定，只有“本地若无记录”时才用这次 SSH 查第 1 批的 COMMITTED 记录；
  - 第 1 批的提交记录本地已有（第 3 节）；
  - 你在批准中也写明“第 1 批 token 用本地记录，不做 SSH”。
- **结果**：没有 SSH 连接，没有读服务器文件，没有打开生产账本或任何隔离账本。
- **代价**：第 1 批 token 的 COMMITTED 状态只核到 10/24 的读回记录，没有用当前账本复核。驱动在第 1 批开始时会重新读取账本，按 `expected_ledger` 核对。

---

## 7. 未核 / 未找到 / 未覆盖

1. **18 个样本 `file_list.pkl` 的 SHA 未找到**：第 7–20 批 14 个，第 2–5 批 4 个。需要启动前做只读预检，再用 `config\finalize_config.py` 填写；这些文件是否存在，本地无法确认。
2. **第 2–5 批的 `dataset_mapping.pkl`**：只有 dispatch 中记录的路径和 SHA，本地没有副本可核。
3. **第 1 批 token 的当前状态**：未在当前账本上复核，见第 6 节。
4. **第 1 批 VERIFY 的 dtype/shape 参照第 6 批样本签名**：与 dev 相同，第 1 批没有自身的样本记录可作参照。
5. **CL63 未覆盖项仍然成立**：没有真实运行过外壳、socket 账本、systemd 和命名空间；dev 真实数据的各项情况未知；部署没有做；等等，详见 `..\REPORT.md` 第 6 节。
6. **CL63 的旧模板、`REPORT.md`、`HANDOFF.json` 和 `tests\results\`** 对应旧驱动 `a659f05d`，已被本目录的文件取代（第 1.5 节）。
