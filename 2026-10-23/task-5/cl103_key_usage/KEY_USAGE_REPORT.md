# CL103 训练路径实际用到的 H5 键（本地只读核查报告）

PROMPT `cl103_key_usage\PROMPT_CL103_key_usage_local.md` SHA-256 82f7a4db…205d976，开工前已核一致。未连服务器，未读任何 H5 或真实数据，未改文件。
路径相对 `D:\Codex\2026-10-23\task-5\`。简写：**B** = `readonly_consumer_binding_20261026\originals\project\unitraj\datasets\base_dataset.py`（c190bd89…），**CU** = 同目录 `common_utils.py`（f26f3866…），**AB** = `…\unitraj\models\autobot\autobot.py`（ab3e1f1e…），**BM** = `…\unitraj\models\base_model\base_model.py`（86ff41e6…），**TE** / **ES** / **CR** = `cl98_server_test_d0_tools\cl99_formal\rev10\src\` 下 `train_entry.py` / `entry_samples.py` / `compare_runs.py`，**W** = 转换补丁 `cl61_h5_contract\stage0\code\base_dataset_provenance.py`（8eb457b6…）。
上游副本即正式运行所载：服务器读回的 `cl98_server_test_d0_tools\cl99_formal\evidence\formal_status\read_02\attempt_01\files\f1a26833877ed7e1_run_record.json` 中 `values/bound_source_sha256` 与 `import_report/autobot_route/loaded` 五个文件的 SHA 与上面本地副本逐一相同（已核），`unitraj_root` 为 `…/UniTraj_dea7c744_worker_patch`。

## 1. 每个样本 group 存的键
- **契约**：`cl74_contract_revision\H5_CONTRACT_REVISION_v0_74_APPROVED.md`（110 行）与 `…_ADDENDUM_1305.md` 均**未列**样本 group 键清单（已核，全文检索键名无命中）。
- **写入代码**：W L142–146（=B L139–143）把 `record.items()` 每项写成一个 dataset，`str` 先转 `np.bytes_`。record 的键来自 B L386–405（16 个）、L418–420（3 个）、L451（`dataset_name`）、CU L380（`kalman_difficulty`）、CU L490（`trajectory_type`），共 22 个；W 相对 B 的 diff 只加 provenance 旁路（`provenance.jsonl`），不加键（已核 diff）。
- **服务器观测**：`cl82_dev_v1_evidence\CL82_REPORT.md` L180 记"H5 组的数据集名只有 1 种签名"，列出的正是这 22 个键（已核）。
- **形状**：下表"形状"列为单样本形状，取自服务器 T4 运行的 `coverage.json` `input_shapes`（如 `cl98_server_test_d0_tools\tpack_r4w\evidence\r4w_status\read_01\attempt_01\files\20a9ce4a2620e423_coverage.json`；本地 33 份记录逐字相同），即 collate 后去掉 batch 维；字符串键不在其中（collate 落为 list）。与配置 `configs\config.yaml` L15–16（past 21 / future 60）、`configs\method\autobot.yaml` L26/28/29（15 / 256 / 20）相符。
- **dtype**：**全部由写入代码推出，未在 H5 上实读**（标"推"）。B L437–439 把 `process` 输出中的 float64 一律转 float32；`postprocess` 在其后（B L127–129），故 CU 加的两个键不经此转换。

| # | 键 | 形状 | dtype（推） | 推出依据 |
|---|---|---|---|---|
| 1 | scenario_id | 标量字符串 | bytes（读回 str） | B L387 → W L144–145；B L511 解码 |
| 2 | obj_trajs | [15,21,39] | float32 | B L572–579, L637, L439 |
| 3 | obj_trajs_mask | [15,21] | bool | B L647 `.astype(bool)` |
| 4 | track_index_to_predict | [] | int64 | B L635 |
| 5 | obj_trajs_pos | [15,21,3] | float32 | B L608, L639, L439 |
| 6 | obj_trajs_last_pos | [15,3] | float32 | B L610 |
| 7 | center_objects_world | [10] | float32（若源为 float64/32） | B L394, L672；源 dtype 未确认 |
| 8 | center_objects_id | 标量字符串 | bytes（读回 str） | B L395；不在 input_shapes 中，与字符串一致 |
| 9 | center_objects_type | [] | 整数（int64 推） | B L396；值来自 `object_type` 映射 B L22 |
| 10 | map_center | [3] | float32（若源为 float64/32） | B L345, L450 |
| 11 | obj_trajs_future_state | [15,60,4] | float32 | B L584, L591 |
| 12 | obj_trajs_future_mask | [15,60] | bool | B L647 |
| 13 | center_gt_trajs | [60,4] | float32 | B L596 |
| 14 | center_gt_trajs_mask | [60] | float32（未转 bool） | B L597（取自 L592 的 float32） |
| 15 | center_gt_final_valid_idx | [] | float32 | B L615 |
| 16 | center_gt_trajs_src | [81,10] | float32（若源为 float64/32） | B L404 |
| 17 | map_polylines | [256,20,29] | float32 | B L816, L439 |
| 18 | map_polylines_mask | [256,20] | bool | B L419 |
| 19 | map_polylines_center | [256,3] | float32 | B L804, L439 |
| 20 | dataset_name | 标量字符串 | bytes（读回 str） | B L451 |
| 21 | kalman_difficulty | [3] | float（float64 推，未经 L439） | CU L380 |
| 22 | trajectory_type | [] | 整数（Python int → int64 推） | CU L486–490，异常时 -1 |

## 2. 读取路径
- TE L692 `IdentityTrackingDataset(dataset)`，`dataset` 由 TE L534 `rt.build_dataset(cfg, val=False)` → TE L182–184 → `AutoBotDataset`（`datasets\autobot_dataset.py` L4–7，只调 `super().__init__`，无覆盖）。
- 实际 `__getitem__`：ES L146–147 `return idx, self.dataset[idx]` → B L502–513。B L511 对 `group.keys()` **全部键**逐个 `group[k][()]`，bytes 解码为 str；上游无键过滤。
- 样本清单来自 `file_list.pkl`（B L52–53, L520–535），与 group 内容无关；`store_data_in_memory: False`（`configs\config.yaml` L25），L100–106 分支不走。

## 3. collate 用到的键
- rev10：TE L336 `collate_fn=tracking.collate` → ES L149–152：不按名访问任何样本键，整条 record 原样交给上游 `collate_fn`，再在 batch 顶层（非 `input_dict`）加 `cl89_sample_indices`。**`IdentityTrackingDataset` 不需要额外键**（ES L137–152）。
- 上游 B L472–493：L479 `batch_list[0].keys()` 循环**全部键**；L485–488 每键独立 `np.stack`，失败（字符串）落为 list；L490 **按名访问 `center_objects_type`** 并转回 numpy。
- rev10 回调 TE L490–493 遍历 `input_dict` **全部键**记录有 `shape` 的键形状 → TE L515 `coverage.input_shapes` → CR L24/26、L194–199 作为观测项比对。

## 4. 模型前向、损失、日志用到的键
- 训练步：BM L51–54 `forward` + `log_info(status='train')`。rev10 只有训练 loader：TE L395–397 无 `val_dataloaders`，TE L9–10 说明；故 BM L56–60 `validation_step`、L132–228 `compute_official_evaluation` 不被调用。AutoBotEgo（AB L164）不覆盖 `training_step`（已核 AB 全部 `def`）。
- 前向 AB L352–370：`obj_trajs`（L355，只用 `[..., :2]` L363/365）、`obj_trajs_mask`（L355）、`map_polylines`（L355 赋值后在 L366 被覆盖重取 `[..., :2]`）、`track_index_to_predict`（L356, L359）、`map_polylines_mask`（L366）。`_forward` L304 只读 model_input 三项。
- 损失 AB L379–384：`center_gt_trajs`（`[..., :2]`）、`center_gt_trajs_mask`、`center_gt_final_valid_idx`；Criterion AB L393–517 只用传入参数与 config，不再访问 batch（已核）。
- 日志 BM L232–325（train）：`center_gt_trajs` L236、`center_gt_trajs_mask` L237、`center_gt_final_valid_idx` L238、`dataset_name` L269–272。L280 起 `trajectory_type` L284、`kalman_difficulty` L298、`center_objects_type` L312 只在 `status == 'val' and eval` 时访问，训练步不到达。
- 仅验证/评估用（训练不到达）：`center_objects_world`、`map_center`、`scenario_id`、`center_objects_id`、`center_objects_type`、`center_gt_trajs_src`（BM L138–158, L171–187, L204–224；该处也读 `track_index_to_predict`，它另被前向使用）。

## 5. 结论表（训练路径；"全键通用"= B L511 读取、B L479–488 collate、TE L490 形状记录对所有键都发生，下表不重复）
| 键 | collate 按名 | 前向 | 损失 | 训练日志 | 身份追踪 |
|---|---|---|---|---|---|
| obj_trajs / obj_trajs_mask / track_index_to_predict / map_polylines / map_polylines_mask | 否 | 是 | 否 | 否 | 否 |
| center_gt_trajs / center_gt_trajs_mask / center_gt_final_valid_idx | 否 | 否 | 是 | 是 | 否 |
| dataset_name | 否 | 否 | 否 | 是（BM L269） | 否 |
| center_objects_type | 是（B L490） | 否 | 否 | 否（仅 val+eval） | 否 |

**未被任何训练路径按名使用（12 个）**：scenario_id、obj_trajs_pos、obj_trajs_last_pos、center_objects_world、center_objects_id、map_center、obj_trajs_future_state、obj_trajs_future_mask、center_gt_trajs_src、map_polylines_center、kalman_difficulty、trajectory_type。

## 6. 影响评估（只列事实）
1. **被用键的值**：B L511 每键单独 `group[k][()]`，键之间无交叉；只读子集时，保留键得到的数组/字符串与全读相同。B L485–488 每键单独 stack，L483 循环内无跨键依赖。前向/损失输入只由第 5 节 8 个键导出（AB L355–369, L381–383）。故按代码，前向与损失的输入张量逐位不变。逐位一致的端到端结果另受设备/确定性设置影响，不在本次范围。
2. **顺序与随机数**：样本键与顺序来自 `file_list.pkl` 与 B L528 `np.random.shuffle`，ES L38–44 清单用 `data_loaded_keys`，均不读 group 内容；B L502–513、L472–493 中无随机数调用。
3. **存在性依赖**：B L490 按名取 `center_objects_type`，缺失即 KeyError；BM L269 训练步按名取 `dataset_name`，缺失即 KeyError。两者虽不进前向/损失，必须保留。未发现 `in`/`.get` 一类按存在与否分支（检索 B、AB、BM、rev10 src，已核）。
4. **未用键会被传下去**：全读时 B L479–488 把 22 个键全放进 `input_dict`，经 Lightning 传给 `training_step`（BM L51）。
5. **形状记录会变**：TE L490–493 把所有张量键写进 `input_shapes`（现有记录 19 项）；CR L194–199 要求两次运行该项相等才算 covered。只读子集的运行与既有运行比对时，`input_shapes` 会落入 `uncovered`。
6. **日志数值**：训练日志只依赖 L236–238 三个 gt 键与 `dataset_name`，保留这些键则日志值的输入不变。

## 7. 未确认
- H5 实际 dtype：全部由代码推出，未读 H5；尤其 `center_objects_world`、`center_gt_trajs_src`、`map_center` 取决于场景源数组 dtype（B L180–183、L345），`kalman_difficulty`、`trajectory_type`、`center_objects_type` 的具体整/浮宽度未实读。
- 字符串键在 H5 中的具体存储类型（定长 `S` 还是变长）：需读 h5py 行为或实读 H5。
- 契约中无键清单；22 键签名只来自 CL82 服务器读回（CL82_REPORT L180），本次未独立复核。
- 形状来自 T4 测试运行的 coverage，不是正式运行（正式运行的 coverage 本地未找到）。
- Lightning（服务器 2.6.6）把 `input_dict` 中哪些对象移到 GPU、是否按 batch 推断大小：本地未读 PL 源码。
- `UniTraj_dea7c744_worker_patch` 中 `utils\visualization.py` 等其他被导入文件是否访问 batch 键：本次只核了五个绑定文件。
