# CL v0.81 P1：dev-v1 诊断正式化、R14 窄规则、确认外壳入口审查、T/R 身份连接、HANDOFF 绑定

状态：**DRAFT_NOT_FROZEN**。只在本地完成，没有连服务器，没有对 14 项做任何放行。R14 是规则草案，**待裁定**。

缩写：
- `T5` = `D:\Codex\2026-10-23\task-5`
- `NL` = `D:\Codex\NewsLab RTX5090\数据集`
- `P` = `/mnt/disk1/thsxw/unitraj_av2_v1`

## 依据（SHA 均在本地实算）

| 文件 | SHA-256 |
|---|---|
| `T5\cl75_driver_v4\SERIAL_RUN_REPORT_v4.md` | `f283ea1c97807757bdb15de85c80415e7c7860d8fea8e6889fc9dd2be388566c` |
| `T5\cl75_driver_v4\HANDOFF.json` | `9c20b9ec9fb86a2ade7a9c61d95caa670ce56f8813379220066d82d240d59322` |
| `T5\cl75_driver_v4\stage_c\evidence\receipt_reads\dev-v1_BATCH_RECEIPT.json`（下称"回执"） | `49df3b1b7524ad418624112f489a2c769bd02fa62bb2ff74f6f355339ff48eb6` |
| `T5\cl75_driver_v4\serial_driver.py`（部署件） | `567968a686765a4173adb3b8790b2ba998790c137edfbf161379917ecbcdfdd4` |
| `T5\cl61_h5_contract\stage0\code\run_full_autobot_h5.py`（部署件） | `e7f999e01b81b05f3f9ed730a1b226de112078fe29493c7157bdab6b36f23e0f` |
| `T5\cl61_h5_contract\stage0\code\base_dataset_provenance.py`（部署件，实际执行的模块） | `8eb457b6c74432e0a992d125aae9375d0746180d1aaba9bca5834ae65d3427b6` |
| `T5\task_D_v0_48_streaming_feasibility\sources\unitraj\datasets\base_dataset.py`（绑定原生版） | `c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3` |
| 同目录 `common_utils.py` | `f26f3866d4058beea7f5f139db572ca0cfdda748b6950f6ae546852876ff1e7a` |
| `NL\writer_adapter_2026-10-22\vendor\UniTraj\unitraj\datasets\base_dataset.py`（CRLF；LF 规范化后） | `dbb15c61d89fbf167f6fd229a5b953cf485b6ac91a9e96eec02bf6fe19c91907` |
| `NL\research_execution_2026-10-23\task_E\v0_10\patches\base_dataset_explicit_workers.patch` | `2464fb2d6412e2dc37157803db0e87ce5289eab1813ac4d525038eb099cef2f2` |
| E 写入器 `T5\task_D_batch6_index_gate_native_v0_6\package\E\run_dynamic_autobot_sample.py` | `74afc0e0ab19a556c31a64ed2f104ad7385ad2f24884650aa6542d7e48779e9c` |
| `T5\cl75_driver_v4\dev_filter_confirm.py`（部署件） | `c2751410426a99b5e2aec662c993fe33d1d4b9b117ccf32d4ead0cde76608dc0` |

---

## (a) 调用链绑定

### 派生

- 上游 LF 版 `dbb15c61` 加 worker patch `2464fb2d`，得到的文件逐字节等于 `c190bd89`。
  - patch 的 hunk 头写 `@@ -55,7`，实际在第 62 行处匹配（偏移 +7）。
- 与上游的差异只有一处：上游第 65 行 `process_num = os.cpu_count()//2` 被替换为补丁版第 65–67 行，即 `load_data_workers` 那三行。
- 证据：`evidence\test_callchain_binding.out.json`，`derivation.diff_ops_upstream_to_derived = [["replace",65,65,65,67]]`。

### 实际执行的是 provenance 副本

- `run_full_autobot_h5.py` 第 68–89 行把 `8eb457b6` 装成模块名 `unitraj.datasets.base_dataset`。
- 它相对 `c190bd89` **只有插入**：36 行，均带 `# CL61-PROVENANCE` 标记。下面每一行在两个文件中文本相同。

| 环节 | c190bd89 行 | 8eb457b6 行 | 原文 |
|---|---:|---:|---|
| `process_data_chunk` 定义 | 111 | 111 | `def process_data_chunk(self, worker_index):` |
| try | 124 | 126 | `try:` |
| preprocess / process / postprocess | 125 / 127 / 129 | 127 / 129 / 131 | `output = self.preprocess(scenario)` 等 |
| except | 131 | 133 | `except Exception as e:` |
| 打印 | 132 | 134 | `print('Warning: {} in {}'.format(e, file_name))` |
| 置空 | 133 | 135 | `output = None` |
| 跳过 | 135 | 137 | `if output is None: continue` |
| `process` 定义 | 350 | 355 | `def process(self, internal_format):` |
| 调用 `get_interested_agents` | 367 | 373 | `center_objects, track_index_to_predict = self.get_interested_agents(` |
| 返回 None | 373 | 379 | `if center_objects is None: return None` |
| `postprocess` 定义 | 462 | 468 | `def postprocess(self, output):` |
| 难度计算 | 465 | 471 | `get_kalman_difficulty(output)` |
| `get_interested_agents` 定义 | 652 | 659 | — |
| 锚点步无效 | 660 / 661 | 667 / 668 | `if obj_trajs_full[obj_idx, current_time_index, -1] == 0:` 与打印 |
| 类型不选中 | 663 / 664 | 670 / 671 | `if obj_types[obj_idx] not in selected_type:` 与打印 |
| 空候选判断 | 669 | 676 | `if len(center_objects_list) == 0:` |
| 空候选打印 | 670 | 677 | `print(f'Warning: no center objects at time step {current_time_index}, scene_id={scene_id}')` |
| 空候选返回 | 671 | 678 | `return None, []` |
| 锚点索引 | 315 | 320 | `ret['current_time_index'] = self.config['past_len'] - 1`（W.CONFIG `past_len` 21，E 第 41 行 → 20） |
| `trajectory_filter` | 993–1033 | 1000–1040 | 冻结过滤器 |

- **TypeError 文本的来源**：`common_utils.py`（`f26f3866`，等于 vendored 上游 LF 版）第 349 行 `for data_sample in output:`。
  - v4 配置的 `unitraj_source_sha256` 只绑定了 `base_dataset.py` 与 `autobot_dataset.py`，`common_utils.py` 未在配置中绑定。登记为观测。

### 本地测试 `tests\test_callchain_binding.py`：PASS

真实代码，桩环境沿用 CL v0.75 的 `rehearsal_env` 替身。只替换 `preprocess` 与 `read_scenario`；c190bd89 与 8eb457b6 各在独立子进程中跑一遍。

- **`BaseDataset.postprocess(None)`**：抛 `TypeError`，文本恰为 `'NoneType' object is not iterable`。
- **真实 `process_data_chunk` 循环**：stdout/stderr 按 `run_full_autobot_h5.py` 第 265–272 行的方式收进一个 StringIO。三个空候选场景的打印顺序（两版相同）：
  1. `0/3 data processed`
  2. `Warning: no center objects at time step 20, scene_id=aaaa…`
  3. `Warning: 'NoneType' object is not iterable in sd_nuplan_v1.1_aaaa….pkl`
  4. `1/3 data processed`
  5. `Warning: obj_idx=0 is not valid at time step 20, scene_id=bbbb…`
  6. `Warning: no center objects …, scene_id=bbbb…`
  7. `Warning: 'NoneType' … in sd_nuplan_v1.1_bbbb….pkl`
  8. `2/3 data processed`
  9. `Warning: object type in data is not a selected type for scene_id=cccc…`
  10. `Warning: no center objects …, scene_id=cccc…`
  11. `Warning: 'NoneType' … in sd_nuplan_v1.1_cccc….pkl`
- **两行先后**：`no center objects` 一律在前，NoneType 行在后。
- **产物**：`file_list` 为空；provenance 副本的 `provenance.jsonl` 为 0 B。

**结论措辞**：该调用链在绑定源码上成立（c190bd89 与实际执行的插入式副本 8eb457b6）。

**观测（只记录）**
- 第 5、9 行这类空候选路径，在 `no center objects` 之前会多打一行引用同一 scene_id 的警告。按 R14 (ii) 原文，这类场景不能映射。
- 回执中 14 项各只记录了 2 行，因为驱动只按两种模式检索：`serial_driver.py` 第 467–468 行。

---

## (b) 完整日志核查的准备

### 本地有什么

- 本地**没有** dev-v1 的完整 `native.log`。
  - `stage_c\evidence\receipt_reads\` 只有回执、第 13 批读取、progress 副本和两份读取元数据。
  - 服务器上该文件为 3,447,955 B（`stage_c\evidence\polls\poll_020.json`，`result.products.dev-v1-autobot-full`，2026-10-29 09:07:41 CST）。
- 回执里每项的 `native_log_lines`（`$.dev.ego_missing[*].native_log_lines`）来自 `serial_driver.py` 第 480 行 `(exc + noc)[:5]`：
  - 先列异常行，后列 no-center 行，这是**构造出来的顺序**，不是日志顺序；
  - 不带行号；
  - 只覆盖第 467–468 行两种模式。
- 因此 R14 的 (i) 先后与邻接、(ii) 其他引用行，本地都无法判定。

### native.log 是否带 worker / 调用上下文标识

**行本身不带。** 生成代码的结构：
1. E 写入器 `native_write` 第 400–432 行：只直接调用一次 `ds.process_data_chunk(0)`（第 427 行），没有 `Pool`。
   - `CONFIG['load_data_workers'] = 1`（第 40 行）在这条路径上不起作用，因为没有调用 `load_data`。
2. `run_full_autobot_h5.py` 第 265–272 行：stdout 与 stderr 一并 redirect 进同一个 StringIO，整体写成 `native.log`。
3. 循环按 manifest 顺序逐场景执行（第 269 行 `list(rows)`）。
   - 场景之间唯一的分隔是 worker 0 每 `int(2915/10)=291` 个场景打印一行的 `N/2915 data processed`（c190 第 120–121 行）。
4. 守卫读取器第 158–177 行逐场景核对 `metadata.scenario_id` 等于 manifest。manifest 中 `export_name = sd_nuplan_v1.1_<scenario_id>.pkl` 且唯一（第 102–105 行）。

**登记**：这些是代码结构事实，不是日志内容。
- 原始日志行没有足够信息确定上下文，所以按提示 R14 结果为 **UNVERIFIED**，保持阻断。
- 不以"两行身份吻合且相邻"推定上下文成立。
- 是否承认"生成代码的单上下文结构"作为上下文证据：**待裁定**。若承认，须修订 R14 文本，本草案不默认采用。

### 产物零记录

- 以回执逐场景计数为准：`records_in_scene` 由 `serial_driver.py` 第 455、469 行按 `provenance.jsonl` 的 scenario_id 计数。回执中 14 项均为 0。
- 回执 `provenance_checks` 四项为 true，含 `lines_eq_checker_actual`，即 provenance 行数 = checker 实际记录数。
- 从 H5 索引复核的方法见下方「需另批只读读取」R1（本地不读真实 H5）：
  - 组名为 `dataset_name-worker-cnt-i`（c190 第 138 行），`dataset_name = dev-v1_sample`（E 第 414 行），`cnt` = 场景在 manifest 中的序号；
  - 检查 `0.h5` 顶层组名与 `file_list.pkl` 键中，前缀为 `dev-v1_sample-0-<cnt>-` 的组数，并核对每组 `scenario_id`。

### 需另批只读读取 R1（native.log 全文与 H5 索引；本任务不执行）

**前提与方式**
- 先 `nvidia-smi`；SSH 只用 `-i` + `BatchMode=yes` + `StrictHostKeyChecking=yes`。
- 远端 `python3 -B -I -S -` 从 stdin 读脚本：命令行不出现产物路径，避免触发进程引用检查。
- 只读打开，不写服务器。

**路径**
- `P/data/h5/dev-v1-autobot-full/native.log`
- 同目录 `file_list.pkl`、`0.h5`（只读 h5py，只列组名并读 `scenario_id`）
- `provenance.jsonl`

**要记录的哈希与计数**

| 项 | 预期 / 用途 |
|---|---|
| `native.log` SHA-256、字节数（应为 3,447,955）、行数；读取前后 stat 不变 | R14 需要绑定的日志 SHA |
| `provenance.jsonl`、`file_list.pkl` 的 SHA-256 | 绑定 |
| 产物 `tree_state`（`cross_stage_ledger._tree_state`，只读） | 必须等于 `c9257f7bb1e18aa94db40ef39e877f4788fd0f9e526b1d3541a2f38cf5159e46` |

**脚本要点**

*14 个场景，逐项：*
- 全文检索 `scene_id` 与 `sd_nuplan_v1.1_<scene_id>.pkl`；
- 记录每一行的行号与原文；
- 记录 no-center 行与 NoneType 行之间夹有的全部行（含其他 export_name 的行）；
- 记录这两行在全文中的出现次数；
- 记录该场景前后最近的 `N/2915 data processed` 行号。

*另外 769 个 `FILTER_SILENT` 场景：*
- 同样检索任何引用其 scene_id / export_name 的行（驱动只检索了两种模式），只计数并列行号。

*H5 索引：*
- 对上述 14 + 769 个场景按 manifest 序号求 `cnt`，统计 `0.h5` 与 `file_list.pkl` 中组名前缀 `dev-v1_sample-0-<cnt>-` 的组数；
- 读每组 `scenario_id` 与 `center_objects_id`；
- 不读数组正文。

**输出**：一个 JSON，本机计算其 SHA。

**观测（只记录，不推断）**
- `SERIAL_RUN_REPORT_v4.md` 第 73 行写"`FILTER_SILENT` 的 769 项：场景里有其他记录，native.log 中没有该场景的警告"。
- 生成它的代码（第 467–468 行）只检索两种模式，未检索 `obj_idx=… is not valid … scene_id=` 与 `object type … scene_id=` 这类行。
- 报告措辞比检索范围宽。R1 的 769 项检索可以补齐这一点。

---

## (c) R14 窄规则（草案，待裁定）

**条文与提示 r2 P1(c) 一致。** 实现见 `tools\r14_rule.py`，结果分四种：MAPPED / NOT_MAPPED / UNVERIFIED / NOT_APPLICABLE。

**实现上的保守取舍**（均比条文更严，不放宽）
- **读法**：与 `dev_judgement` 第 424 行相同，`utf-8` + `errors='replace'` + `splitlines()`。
- **上下文**：作为逐行标识列表随日志输入；生产 native.log 没有，因此结果为 UNVERIFIED。
- **两行之间**：出现其他 export_name 的行 → NOT_MAPPED（条文）；出现其他无法归属的行 → UNVERIFIED。
- **记录数**：未知 → UNVERIFIED。
- **日志 SHA**：与绑定值不符 → NOT_MAPPED。
- **优先级**：确定不满足优先于 UNVERIFIED，两者都保持阻断。
- **映射记录 (iv)**：`original_category`、`mapped_category`、`lines`（行号 + 原文）、`log_sha256`、`rule: R14`、`ruling_basis`（默认 `待裁定`）、`effect_if_mapped`。
  - `effect_if_mapped` 写明：只解除"禁止启动过滤确认外壳"，不等于允许缺失。

**本地证据下对 14 项的干跑**（`evidence\R14_DRYRUN_14_DRAFT.json`）
- 结果：MAPPED 0、NOT_MAPPED 0、UNVERIFIED 14。原因是 native.log 全文不在本地。
- 这是对规则的干跑，不构成任何放行。

**待裁定（建议项，不默认采用）**
- 两行之间出现**其他 scene_id**（而非 export_name）的行，现按"无法归属"给 UNVERIFIED；是否改为 NOT_MAPPED。
- 代码结构单上下文能否作为 (i)/(v) 的上下文证据（见 (b)）。

---

## (d) R14 测试 `tests\test_r14_rule.py`：28/28 符合预期

**正例 1 个**：MAPPED，映射记录 (iv) 字段齐全，行号 4、5。

**提示列出的反例**，全部不映射：

| 反例 | 结果 |
|---|---|
| 异常文本不同的 NoneType（`not subscriptable`；`has no attribute`） | NOT_MAPPED ×2 |
| export_name 不匹配；scene_id 不匹配 | NOT_MAPPED ×2 |
| 缺 no-center 行；缺 NoneType 行 | NOT_MAPPED ×2 |
| 该场景另有异常行；另有 traceback 行；另有 `obj_idx … not valid` 行 | NOT_MAPPED ×3 |
| 两行来自不同 worker 上下文 | NOT_MAPPED |
| 两行之间夹有其他 export_name 的行（两种写法） | NOT_MAPPED ×2 |
| t ≠ 锚点索引（19） | NOT_MAPPED |
| 该场景记录 ≥ 1（1；12） | NOT_MAPPED ×2 |
| 重复警告对：两对；三对；仅 no-center 重复；仅 NoneType 重复 | NOT_MAPPED ×4 |
| 日志缺少上下文信息 | **UNVERIFIED**（不是 MAPPED） |

**附加保守路径**

| 情形 | 结果 |
|---|---|
| 先后颠倒 | NOT_MAPPED |
| 两行之间有无法归属的行 | UNVERIFIED |
| 记录数未知 | UNVERIFIED |
| 日志不可得 | UNVERIFIED |
| 日志 SHA 不符 | NOT_MAPPED |
| 类别为 FILTER_SILENT | NOT_APPLICABLE |
| 无上下文且记录 ≥ 1 | NOT_MAPPED |

**判别力**：同一组用例上，"只要找到一对"的朴素实现会把两对、三对都判为找到（`naive_find_a_pair_would_map_duplicates: true`）。本实现检查的是"恰有一行"。

---

## (e) 确认外壳与 dev 验收入口审查（只读代码审查 + 本地测试，不部署）

### 定位（`serial_driver.py` 567968a6）

**入口与触发**
- 过滤确认外壳只在 `run_dev_batch` → `dev_judgement` 中，第 484–512 行。
- 启动条件（第 483–484 行）：有缺失项、没有阻断类别、`problems` 为空。阻断类别指 `FILTER_SILENT` / `NO_CENTER_OBJECTS` 以外的类别。

**输入**
- 请求列表（第 485–489 行）：每个缺失 ego 一条，含 `export_name`、`path`、`sha256`、`scenario_id`、`sdc_id`、`mapping_dir`。
- plan 由 `devfilter_plan`（第 254–262 行）生成：
  - 角色 DEVFILTER；
  - 写域只有 `bdir/devfilter`，在控制目录下；
  - `rlimit_fsize = devfilter_rlimit_fsize_bytes`（67,108,864）。

**worker 与运行方式**
- worker 为 `dev_filter_confirm.py`（c2751410），在 supervisor 外壳内运行（`make_launcher` 第 286–290 行）。
- 对每个场景：核 SHA → 原生读取 → 冻结 `preprocess`，原样调用 `trajectory_filter`，只观测其输入与输出。

**输出字段**
- `export_name`、`scenario_id`、`sdc_id`、`verdict`（EGO_DROPPED / EGO_KEPT / FILTER_NOT_INVOKED / ERROR）、`filter_invoked`、`filter_returned_count`、`preprocess_error`；
- `sdc_filter_input`：`type`、`valid_length`、`track_length`、`moving_distance`、`valid_at_current`、`current_time_index`（第 66–70 行）。

**判定**（第 504–512 行）
- `EGO_DROPPED` 且 id 相符 → `FILTER_CONFIRMED` 或 `NO_CENTER_OBJECTS_FILTER_CONFIRMED`，`allowed=True`；
- 否则 `NOT_CONFIRMED_<verdict>`。

**能否脱离驱动单独运行**
- **不能。** `main()`（第 1365–1371 行）只接受 `run|launch|accept-residual|launch-accept`，没有对已存在产物启动 DEVFILTER 的入口。
- worker 本身是 plan 驱动、与产物无关的。

### 需要新增的东西（只做本地草案与测试，见 `tools\dev_confirm_standalone_draft.py`）

1. **工具**：一个类似 `accept_residual`（第 1200–1335 行）的独立入口。
   - 账本只经 `StatusOnly`，只读 `status`，不调用任何账本写接口；
   - 产物只读；
   - 写域为控制目录 `dev_confirm/<token>/run-*`；
   - worker 用部署件 `dev_filter_confirm.py` 原样，plan 用 `devfilter_plan` 原样。
2. **启动闸 `start_gate`**：审阅过的规则不变。
   - EXCEPTION_IN_NATIVE_LOG 项只有在 R14 结果为 MAPPED 且有绑定裁定时才不再阻断；
   - UNVERIFIED / NOT_MAPPED → 不启动；
   - 出现 UNEXPLAINED 类别 → 不启动。
3. **残留绑定 `residual_problems`**：
   - 产物 tree_state 必须等于 `HANDOFF stop.close_held.residual.tree_state_sha256`（见 (g)）；
   - 账本行 CLOSED_RESIDUAL，token / 字节 / 输出根与计费残留一致；
   - 无进程引用。检查不能运行时视为问题。
4. **请求**：对**全部 783 项**（不只 14 项）构造请求，表达式逐字取自第 485–489 行。
5. **输出分开记录**（`post_rows`），两者可以同时成立，不二选一：
   - **`filter`**：冻结过滤器判定 `verdict`，以及由其记录输入按 c190 第 1004/1006/1008/1010 行条件导出的全部原因码：
     - `F_TYPE_NOT_VEHICLE_PEDESTRIAN_CYCLIST`
     - `F_VALID_RATIO_LT_0_5`
     - `F_VEHICLE_MOVING_DISTANCE_LT_2M`
     - `F_NOT_VALID_AT_ANCHOR`

     另有一致性标记：DROPPED 却导不出原因 → 不确认。
   - **`anchor_step`**：锚点步有效性（`get_interested_agents` 第 660 行）与对象类型条件（第 663 行；CONFIG `object_type ['VEHICLE']`）。
     - 来源是 worker 记录的 `sdc_filter_input`，用的是 summary 的 type；
     - `track_infos.object_type` 未被部署 worker 记录，登记为限制。
   - 只有 `EGO_DROPPED` + id 相符 + 一致，才算"确认被冻结 filter 丢弃"；其余一律保持阻断。
   - 769 项不默认已确认：无结果行时 783 项全阻断。
6. **账本语义**：本草案不新增。若要为 dev 写一条类似 ACCEPTANCE 的"dev 验收记录"，属于新增账本 / 登记语义，**只列方案，不采用**：
   - (A) 只写控制目录下的确认结果文件，不进账本，作为裁定附件；
   - (B) 新增 `cl81-dev-confirm-v1` 记录，加本机只追加登记簿（仿 `local_ledgers`）；
   - (C) 在 v0.74 合同上加 dev 例外条款。

   影响：(B)/(C) 都要改合同或登记口径，需另批。

### 本地测试 `tests\test_dev_confirm_standalone.py`：PASS

| 测试组 | 结果 |
|---|---|
| 启动闸 | 真实干跑（14 项 UNVERIFIED）→ 14 个问题，不启动；夹具全 MAPPED 且有裁定 → 0；全 MAPPED 无裁定 → 14；一项 NOT_MAPPED → 1；有 UNEXPLAINED → 1 |
| 残留绑定 | 干净 → 0；以下每种 ≥ 1：tree 不符、账本 HELD、字节不符、有进程引用、检查不可用、null 绑定 |
| 请求 | 783 条，顺序与回执一致，`mapping_dir` 全为 `scenarios` |
| plan | `serial_driver.devfilter_plan` 原样调用：783 个场景；写域只有控制目录；不含产物目录；FSIZE 67,108,864 |
| 输出（夹具） | "移动距离 < 2 m 且锚点步无效"的一条：两项分别记录且都成立；EGO_KEPT、FILTER_NOT_INVOKED、ERROR、DROPPED 无原因、id 不符 → 均阻断；无结果 → 783 项全阻断；顺序不符 → 全阻断 |

**本地环境说明**：Windows 下 `pathlib` 把 plan 中的路径显示为反斜杠，这是本地测试的显示差异。

---

## (f) T/R 身份连接（与过滤确认相互独立）

表格见 `evidence\IDENTITY_JOIN_783_DRAFT.csv`（783 行）与 `evidence\IDENTITY_JOIN_783_DRAFT.json`，由 `tools\identity_join_783.py` 生成。

### 三个集合及其来源

**H**：dev-v1 H5 中存在的 ego 记录。
- = 2,915 个 manifest 锚点减去回执 783 项，共 2,132 个，与回执 `$.dev.ego_records` 2,132 相等。
- manifest `T5\cl63_serial_driver\dev_inputs\dev_scene_manifest.json` `31a32838…` 与 Task B `dev_anchors.csv` 的身份集合完全相同。

**T**：已登记 dev 评分资格名单（`eligibility_v1_0_1` 对 dev 的输出）。
- **未找到**。检索范围：`NL\research_execution_2026-10-23` 与 `T5`。只找到代码 `task_A\code\eligibility_v1_0_1.py`（`0de57301…`，第 217–253 行）和 Task D 冒烟脚本，没有 dev 输出文件。
- 因此 783 项的 T 一律为「未知」。

**R**：预登记历史可用性规则。
- 规则：`INTERFACE_ALIGNMENT_v0_79_1_DRAFT.md`（`cdf34063…`）§4，即历史窗内至少一对连续有效帧。
- 判定需要转换后场景的 ego 历史有效掩码，本地没有，所以一律「未知」（需另批只读读取，见 R2）。

### 计数（本次 dev 锚点范围内）

| 集合差 | 确定缺口 | 可能缺口上界 | 未知 | 不属于 |
|---|---:|---:|---:|---:|
| T ∖ H（登记来源） | 0 | 783 | 783 | 0 |
| R ∖ H（登记来源） | 0 | 783 | 783 | 0 |
| T ∖ H（替代来源：Task B 选取规则，**待裁定**是否即 T） | 783 | 783 | 0 | 0 |
| R ∖ H（替代来源：Task B DB 侧 ego 有效性） | 783 | 783 | 0 | 0 |

**替代来源的依据**
- Task B `enumerate_dev_anchors.py`（`6d014c7f…`）：第 144–151 行 `ego_frame_valid`；第 152–165 行 51 帧（−2 s … +3 s）全部有效才 `ego3=True`；第 322 行只有 `source6 且 ego3` 的出现才进入选取。
- 因此 2,915 个入选锚点的 ego 在锚点帧及其前一帧都有效（DB `ego_pose` 侧），不是转换后轨迹的 valid 标志。
- 替代来源下 T、R、H 身份齐全，所以给出精确差集（各 783），不称上界。

### T ⊆ 2,915 是否成立

- **登记的 T**：未证明，因为来源未找到。
- **Task B**：`[-2,+3]` ego 评分资格 29,427 个窗口，入选 2,915 个（`TASK_B_REPORT_2026-10-23.md` 第 10、13 行）。若 T 指全部合格 dev 窗口，T 不在冻结锚点之内。
- 所以上表只报告「本次 dev 锚点范围内」的缺口，**不是完整 T/R 覆盖报告**。

### 没有写的东西

- 不写 ego 是否静止、移动多少；这需要真实轨迹，见 R2。

### 需另批只读读取 R2（R 判定与 ego 位移）

- **对象**：783 个场景文件，即 manifest 中的 `path`（`P/data/scenarionet/task_D_dev_anchors_2026-10-23_v1/scenarios/…`）。
- **步骤**：
  1. 逐个核 SHA 等于 manifest；
  2. 只读 pickle；
  3. 取 `metadata.sdc_id` 轨迹的 `state.valid` 前 21 帧，按 v0.79.1 §4 判定是否有一对连续有效帧，得到 R 的三态；
  4. 读 `metadata.object_summary[sdc]`：`moving_distance`、`valid_length`、`track_length`。
- **要记录的哈希**：每个场景的 SHA-256（与 manifest 对照），以及输出 JSON 的 SHA。
- 若同时要 T，需在服务器上以只读方式对这 783 个场景运行 `eligibility_v1_0_1.ego_evaluation_eligibility`（51 帧切片），记录代码 SHA `0de57301…`。是否以此作为登记 T 的来源：**待裁定**。

---

## (g) HANDOFF 绑定

- `HANDOFF.json` 第 248 行：`batches[dev-v1].tree_state_sha256` 为 `null`。
- 实际残留树 SHA 在第 47 行 `stop.close_held.residual.tree_state_sha256` = `c9257f7bb1e18aa94db40ef39e877f4788fd0f9e526b1d3541a2f38cf5159e46`。
- 本任务所有读 HANDOFF 的工具都经 `tools\handoff_binding.py` 取后者：本包的 `dev_confirm_standalone_draft`，以及 P2 的 C-2 配置派生 `resume.stopped_pending_ruling.expected_tree_state_sha256`。

**测试 `tests\test_handoff_binding.py`：PASS**
- 真实绑定为 `c9257f7b…`、token `9e73a61c…`、14 个文件、22,548,795,392 B。
- 把 `batches[]` 的 null 当作"无需绑定"：会接受任意产物，这一情形被识别为失败。
- null 绑定 → `BindingError`。
- residual 置 null、residual 缺失、`files_modified_or_deleted=true`、token 不符、文件 SHA 不符 → 均报错，不回退到 `batches[]`。
