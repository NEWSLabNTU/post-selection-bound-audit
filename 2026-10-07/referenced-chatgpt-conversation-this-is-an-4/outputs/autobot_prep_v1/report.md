# AutoBot 训练前准备：48329 侧核查、实现与冒烟运行（autobot_prep_v1）

本轮不启动正式训练，不读取任何研究结果，不下载任何 nuPlan 数据，不修改注册内容与冻结名单。只报告事实。每条结论标“读代码”或“实测”并注明出处。

路径约定：`P:` = 48329 的 `/root/autodl-tmp/autobot_prep_v1/`；`X:` = 52950 的 `/root/autodl-tmp/autobot_prep_v1_export/`；`G:` = 52950 的生产目录 `/root/autodl-tmp/autobot_prepare_v1/`；`C:` = `/root/autodl-tmp/autobot_cert_v1/`（两台机器同路径）。

主机核对：48329 = `autodl-container-cf62499659-e84c6e05`（首次连接时记录）；52950 = `autodl-container-3qpgehnrj1-d02e8493`。每条在服务器上写入或运行的命令都先断言主机名。

**状态一览（随进度更新）**

| 项 | 状态 |
|---|---|
| 第 1 项 环境、代码与依赖记录 | 通过（依赖清单中有 110 个 pip 包未记录 SHA256，已逐个列出） |
| 第 2 项 mini 来源绑定 | 通过 |
| 第 3 项 唯一修订的可执行性 | 通过（核查完成：修订可以按注册写法执行，得到的目标集合等于“通过 trajectory_filter 的全部车辆”；有三点事实需知情，见该节） |
| 第 4 项 跨机核验样本 | 部分完成：10 个名额中 4 个已核验，结论“逐位相同”；6 个训练名额（新加坡、波士顿、匹兹堡各 2 个）因生产单元未完成而推迟到 autobot_data_check_v1 |
| 第 5 项 质量集城市证据清点 | 通过（清点完成） |
| 第 6 项 gate 简单模型、无 agent 参照、常速 | 通过（已实现；单元测试通过；冒烟中逐位可复现） |
| 第 7 项 评估指标与 checkpoint 选择 | 通过（已实现；单元测试通过；冒烟中选择结果逐位一致） |
| 第 8 项 AutoBot 薄训练封装 | **通过**（补充后：样本次序改为与原生训练一致的每 epoch 重新打乱；显式循环在所测子集与 epoch 范围内与原生 Trainer 逐位等价；见文末“补充”） |
| 第 9 项 单元测试 | 通过（13 / 13：`test_all.py` 10 个 + 往返测试 3 个；CPU，合成数据） |
| 第 10 项 冒烟运行 | **通过**（补充后：以冒烟重跑 `smoke_v2/` 为正式结果，三类模型的 A 对 C、A 对 B 全部逐位相同，无 NaN / Inf；原第三次冒烟标为“被取代”，见文末“补充”） |

状态核对时刻：2026-10-13 12:40（北京时间）；第 8、10 项的状态于 2026-10-13 15:40（北京时间）按补充更新。本轮没有启动正式训练，没有做 autobot_data_check_v1 的任何内容。

**补充（2026-10-13 下午）已写在文末“补充”一节。** 正文中被补充取代的内容保留原文，并在原处加了“【补充】”标注：第 8 项关于“每个 epoch 的 batch 相同”的结论已作废；第三次冒烟已被冒烟重跑取代；正式训练应使用 `impl_v2/` 下的代码与文末的命令模板。交接记录见同目录 `PROGRESS.md`；提示词原文见 `PROMPT.txt`，对话中追加的指示见 `PROMPT_ADDENDA.md`。

## 需要先看的要点

**(1) 第 1、2、4 项**

- 第 1 项 —— 通过。48329 的 autobot_v1 与认证存档逐行相同；52950 的 autobot_v1 与 48329 的 pip、conda 清单逐行相同；三个仓库 HEAD 相同、工作区无改动；生产用配置文件、适配代码与 48329 的认证副本 SHA256 相同。依赖清单中 110 个 pip 包没有落盘的 SHA256（其中 14 个连来源地址也没有），已逐个列出。
- 第 2 项 —— 通过。52950 的 64 个 mini DB 与 item2 审计当时记录的 SHA256 逐个相同，结论为“52950 副本与 item2 审计当时的文件相同”。
- 第 4 项 —— **部分完成**。已核验的 4 个样本（拉斯维加斯训练 2 个；验证 2 个，拉斯维加斯与匹兹堡各 1）：在 48329 上用参数化副本、相同配置、与生产启动器相同的进程环境重新生成，ScenarioNet 场景与 UniTraj 缓存记录共 35,889 个字段叶子**全部逐位相同**，4 个场景文件的字节也与生产文件相同，原生 Top-14 的对象与槽位次序相同，模型读取的张量与真值中没有 NaN / Inf。结论用词：**逐位相同**。另 6 个训练名额（新加坡、波士顿、匹兹堡各 2 个）在选样时所在生产单元尚未完成，按规则推迟到 autobot_data_check_v1，没有改取其他候选。
  - 一条与此相关、需要知情的事实：第一次再生成时没有设置 `PYTHONHASHSEED`（生产启动器设为 20261013），结果字段内容全部逐位相同，但 `tracks`、`dynamic_map_states` 等字典的键次序与生产不同，且同一台机器两次再生成之间也不同。补上该环境变量后键次序与文件字节都与生产相同。即：**ScenarioNet 场景文件的逐字节可复现依赖 `PYTHONHASHSEED`**。详见第 4 项。

**(2) 第 3 项：修订能否按注册执行** —— 能。按注册写法（`only_train_on_ego = False`、`object_type = VEHICLE`）执行时，nuPlan 场景没有 `tracks_to_predict` 字段（读代码与实测一致），走 `trajectory_filter` 回退路径，得到的训练目标集合 = 通过 `trajectory_filter` 且当前帧有效的全部车辆，**等于**注册文字所说的集合。三点事实只作描述：

- 筛选用到未来帧（整段有效帧比例、整段移动距离），所以后续的目标计数须登记为“读取 mini 训练标签的容量统计”。
- `trajectory_filter` 把每个通过筛选的对象最后一个未来帧的有效位就地置 0；实测两个训练样本上修订配置得到的全部目标，最后一步真值有效位都是假、`center_gt_final_valid_idx` 最大为 28；`only_train_on_ego = True` 的同一样本为真与 29。
- ego 没有特殊待遇：实测的两个训练样本中有一个，ego 不在目标之列。

**(3) 第 8 项：读取链路中与 train.py 不一致或需要确认之处**

- 【补充：本条结论已作废。原生训练经 Lightning 替换 sampler 后每个 epoch 重新打乱，封装已改为与之一致，见“补充”第二节。】与 train.py **一致**、但需要确认是否接受的语义：样本次序只在加载时打乱一次（每个数据路径内部），各路径首尾相接，之后每个 epoch 的 batch 完全相同（train.py 的 DataLoader 没有 shuffle）。封装保持了这一点。
- 【补充：已做 12 个 epoch 的对照，在所测子集与 epoch 范围内逐位等价，见“补充”第二节 (4)(5)。】与 train.py **不一致**、需要确认：用显式训练循环代替 `pl.Trainer`。冒烟证明封装自身逐位可复现、恢复完整；与 `pl.Trainer` 是否逐位一致没有对照，无法判定。
- 版本兼容性适配（`MultiStepLR` 的 `verbose`）：按用户指示处理，仍调用原 `configure_optimizers`，不是新的实验变量。
- 没有截取（`max_data_num` 为 None，样本数实测与入选数相同）；没有任何采样、加权或过滤用到 `trajectory_type`、`kalman_difficulty`；缓存索引记录的是绝对路径，所以训练机上的缓存必须放在与 52950 相同的绝对路径下。

**(4) 第 10 项：冒烟的逐位比较** —— 【补充：第三次冒烟已被取代，正式结果为冒烟重跑，同样全部逐位相同，见“补充”第五节。】**通过**（以第三次冒烟为准）。AutoBot、门槛简单模型、无 agent 参照三类模型：A 对 C（训练是否逐位确定）与 A 对 B（epoch 7 末退出、新进程恢复）全部**逐位相同、差异 0 处**；全部数值有限；没有确定性算法报错；训练路径功能检查全部成立；同一批 A、B、C 所用代码的 SHA256 相同。第一次冒烟**作废：恢复失败**（封装自身的缺陷，已单列记录）；第二次**被取代：运行后代码有改动，结果仅供排查**。

**(5) 估算的正式训练耗时**（外推）：按训练样本数上限 10,080、100 个 epoch、单卡串行：AutoBot 1 次约 1.8 小时；两个简单模型各 2 个学习率共 4 次约 5.6 小时；合计约 7.4 小时。AutoBot 在 batch 128 下的显存峰值约 5.9 GiB。口径与不确定之处见第 10 项 (6)。

## 第 1 项 环境、代码与依赖记录 —— 通过

**(1) 48329 环境复核（实测）**：重新导出 `pip freeze --all` 与 `conda list --export`，与 `C:env_lists/autobot_v1_pip_freeze.txt`、`autobot_v1_conda_export.txt` 逐字节相同（`cmp`）。出处：`P:item1/env48329/`。

**(2) 仓库与适配代码（实测）**

| 仓库 | HEAD | 工作区 |
|---|---|---|
| UniTraj | `dea7c7447bb5ea68d907ef7e6f50cbcad80e7476` | 无改动、无未跟踪文件 |
| ScenarioNet | `d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170` | 同上 |
| nuplan-devkit | `e9241677997dd86bfc0bcd44817ab04fe631405b` | 同上 |

固定的适配代码版本（复制到 `P:item1/adapter/`，SHA256 见 `SHA256SUMS.txt`）：

| 文件 | SHA256 | 内容 |
|---|---|---|
| `cert_autobot.py` | `951c8d4d62e8c18a7cc6a86809217540cd1e7abe88c24b013be5d54aeee40e91` | `stub_package`（绕过包初始化）、`build_cfg`、`MemoryDataset` / `CustomSetDataset`（自定义集合数据集类） |
| `generated_get_agent_data_custom.py` | `808a523b7f8e8054d963da96113df319e81a4d924ef272aaff09678bb151aa84` | `get_agent_data` 的逐字副本（只换 Top-K 一行） |
| `config_used.yaml` | `508ba509ccff1483d88146be06fc0465a812590d54a4b35fd15dddc4027b5d9e` | 认证用完整配置 |
| `config_diff.json` | `4e236f58f2d995c4c195df8f0426ecc8e32b92bb06c620f2748f8efd0f3c0433` | 相对默认值的差异 |

**(3) 可重建的依赖清单（实测，未重装）**：`P:item1/dependency_manifest.csv`（脚本 `deps_manifest.py`，摘要 `dependency_manifest_summary.json`）。

- pip 包 169 个、conda 包 33 个。conda 包全部有来源地址与 SHA256（取自 `conda-meta`）。
- pip 包中 **59 个有 wheel 文件名、来源地址与 SHA256**：57 个来自 `curl_fetched_wheels.json`（下载时按索引给出的 SHA256 校验），torch 与 torchvision 两个的 SHA256 与官方 PyTorch 索引页公布值相同。`direct_url.json` 与下载记录之间没有哈希冲突。
- **110 个 pip 包没有记录 SHA256**，逐个列在摘要的 `pip_without_sha256` 中。它们由 pip 直接从阿里云 PyPI 镜像安装，pip 安装时校验了索引哈希但没有落盘。其中 96 个的来源地址可从安装日志恢复；**14 个连来源地址也没有记录**（`absl-py、grpcio、jsonschema、jsonschema-specifications、Markdown、msgpack、pip、pyinstrument、ray、referencing、rpds-py、tensorboard、tensorboard-data-server、Werkzeug`，当时用了 `-q` 安装或由 conda 带入）。这 110 个包的名称与版本是确定的。
- `certifi、setuptools、wheel` 三个出现在 freeze 中、由 conda 安装，记在 conda 部分。
- 三个仓库通过新环境 site-packages 下的 `autobot_cert_v1.pth` 引入。

**(4) 52950 的转换与建缓存环境（实测，只读导出到 `X:item1/`）**

| 比对项 | 结果 |
|---|---|
| `pip freeze --all` | 与 48329 逐行相同（差异 0 行） |
| `conda list --export` | 与 48329 逐行相同（差异 0 行） |
| 三个仓库 HEAD 与工作区 | 与 48329 相同，无改动 |
| `.pth` 内容 | 相同的三个路径 |
| `G:source/config_used.yaml` | 与认证的 `config_used.yaml` SHA256 相同 |
| `G:source/cert_autobot.py`、`base_dataset.py`、`autobot_dataset.py`、`scenarionet_writer.py` | 分别与 48329 的适配代码及仓库内对应文件 SHA256 相同 |
| 环境来源 | 生产环境是 48329 认证环境的打包副本（`G:ENVIRONMENT_RECEIPT.json` 记录包的 SHA256） |

生产脚本 `G:code/prepare_mini.py`（SHA256 `ebdfb900…98c0a6`）在加载认证配置后做的改动，即**与认证配置的全部差异**（读代码，`prepare_mini.py:24-28`）：

| 项 | 认证（48329） | 生产（52950） |
|---|---|---|
| `seed` | 42（默认） | 20261013；并设 `np.random.seed`、`torch.manual_seed` |
| `debug` | True | False |
| `overwrite_cache` | True | False |
| `cache_path` | 认证工作目录 | `G:cache` |
| `eval_batch_size` | 未设顶层键 | 1 |
| 建缓存进程数 | `os.cpu_count` 置 8 → 4 个进程 | `os.cpu_count` 置 2 → **1 个进程** |
| ScenarioNet 写盘 | 调用 `write_to_directory`（单 worker） | 脚本内直接 `pickle.dump`，注释写明是照搬固定版本写盘函数的函数体（`prepare_mini.py:78-82`） |
| 额外断言 | — | 51 帧 token 与时间戳须等于名单；ego 51 帧全部有效；缓存记录的 `center_gt_trajs_mask` 全为真 |
| 线程 | 4 | 1（`OMP_NUM_THREADS=1`、`torch.set_num_threads(1)`） |

`past_len 21、future_len 30、only_train_on_ego True、remove_outliers False、load_num_workers 0、max_data_num [None]、starting_frame [0]、use_cache False`（建缓存时）两边相同。

**(5) 生产脚本的参数化副本（实测）**：`P:item1/prepare_mini_param.py`，由 `make_param_copy.py` 从导出的生产脚本机械替换生成。

- 改动前 SHA256 `ebdfb9008352867ec40cd6e9f206e519a933f142d1e2bfbb6e3a68b45698c0a6`；改动后 `cecbc2888e540383b41bee516c2422053dd812e442258ee74696658baac2ca9f`。
- diff 共 6 行（`prepare_mini_param.diff`），逐处说明在 `prepare_mini_param_changes.json`：

| 行 | 改动 | 类别 |
|---:|---|---|
| 4 | 输出根 `O`、输入根 `IN`、临时目录 `TMP` 改为读环境变量，默认值为原字面路径 | 三类路径的参数化 |
| 8 | `O/'manifests'` → `IN/'manifests'` | 输入路径 |
| 24 | `O/'source/config_used.yaml'` → `IN/…` | 输入路径 |
| 42 | mini DB 目录与地图目录 `O/'raw/…'` → `IN/'raw/…'` | 输入路径 |
| 44 | `O/'source/id_lists.json'`（同一行两处）→ `IN/…` | 输入路径 |
| 113 | `os.chdir(O/'logs')` → `os.chdir(TMP)` | 临时工作目录 |

- 转换与预处理逻辑未改。仓库根路径与解释器路径保持硬编码（两台机器上是同一绝对路径）；`main()` 未改，本轮只以子模式调用。

## 第 2 项 mini 来源绑定 —— 通过

- item2 审计当时保存了 64 个 mini DB 的 SHA256：`/root/autodl-tmp/neighbor_split_audit_v1/local_part/files_read_item2.csv`（本机 outputs 下同名文件也有 64 条）。（实测）
- 52950 的哈希取其核验记录 `G:RAW_RECEIPTS.json`（64 条，`local_hashes_all_match: true`，ETag 与官方 mini 目录记录相同）。
- 逐个比对：**64 / 64 相同**；与生产清单 `G:manifests/FILES.json` 中的 64 条也相同。出处：`P:item2/mini_db_sha256_comparison.csv`、`result.json`。

**结论：52950 副本与 item2 审计当时的文件相同。**

## 第 3 项 唯一修订的可执行性 —— 通过（核查完成）

**(1) `only_train_on_ego = False` 时选择预测目标的路径（读代码，`unitraj/datasets/base_dataset.py`）**

- a. 目标字段：`preprocess` 第 311 行把场景 `metadata` 并入 `ret`；第 322 行判断 `ret.get('tracks_to_predict')`。有该字段时走第 332–340 行，以其键为目标。
- b. 回退：该字段不存在或为 None 时，第 323 行调用 `self.trajectory_filter(ret)`，用其返回的对象作为目标（第 324–330 行）。
- c. `object_type` 过滤：在 `process` 调用的 `get_interested_agents`（第 650–672 行）中。目标在当前帧无效的剔除（第 658 行）；类型不在配置 `object_type` 中的剔除（第 653–654、661 行）。没有任何目标时返回 None，该场景不产生样本。
- d. `trajectory_filter`（第 991–1037 行）逐个遍历 `metadata['object_summary']`：类型须为 VEHICLE / PEDESTRIAN / CYCLIST（第 1002 行）；`valid_length / track_length ≥ 0.5`（第 1003–1004 行）；车辆的 `moving_distance ≥ 2.0`（第 1005–1006 行）；当前帧有效（第 1007–1008 行）。`object_summary` 由 MetaDrive 的 `ScenarioDescription.get_object_summary` 计算（`metadrive/scenario/scenario_description.py:350-383`）：`moving_distance` 是全部有效帧之间位移之和，`valid_length` 是全部有效帧数，`track_length` 是场景总帧数。

**(2) ScenarioNet 是否写入该字段（读代码）**：nuPlan 转换代码（`scenarionet/converter/nuplan/utils.py`）中没有 `tracks_to_predict`（全文 0 处）；写这个字段的只有 waymo、argoverse2、nuscenes、vod 的转换器。所以 nuPlan 场景走 (1)b 的回退路径。`object_summary` 由生产脚本在写盘前调用 `SD.update_summaries` 生成（`prepare_mini.py:78`）。

实测（第 4 项重新生成的 4 个场景，只看对象标识与类型；`P:item3/item3_2_metadata_fields.json`）：4 个场景的 `metadata` 中都**没有** `tracks_to_predict`，都有 `object_summary`。对象数与类型：

| 样本 | 对象数 | 类型计数 |
|---|---:|---|
| 训练，`…veh-12\|1623714495649854` | 118 | VEHICLE 49、PEDESTRIAN 68、TRAFFIC_CONE 1 |
| 训练，`…veh-35\|1620859299151093` | 123 | VEHICLE 65、TRAFFIC_CONE 44、PEDESTRIAN 8、CYCLIST 6 |
| 验证，`5e997cd7945c57f7` | 77 | VEHICLE 39、PEDESTRIAN 35、TRAFFIC_CONE 2、CYCLIST 1 |
| 验证，`a16fc49af6545646` | 43 | VEHICLE 12、TRAFFIC_BARRIER 30、TRAFFIC_CONE 1 |

**(3) 是否用到未来时刻（读代码）**

- `valid_length`、`track_length`、`moving_distance` 都按**整段场景**（含 anchor 之后的 3 秒）计算，所以“有效帧比例 ≥ 0.5”和“车辆移动距离 ≥ 2 m”两条筛选**用到了未来帧的有效位与轨迹**。
- 因此，后续按这条路径做的任何目标计数，须登记为“读取 mini 训练标签的容量统计”。
- 第 1015–1018 行还读取未来有效位（`future_mask`），其结果只用于被注释掉的 Kalman 难度筛选，不影响是否入选。

**(4) 结论**

- 按注册写法执行时，实际得到的训练目标集合是：`object_summary` 中类型为车辆、整段有效帧比例 ≥ 0.5、整段移动距离 ≥ 2 m、且在当前帧有效的全部对象。ego 作为类型为车辆的一条轨迹参与同样的筛选。
- 它**等于**“通过 `trajectory_filter` 的全部车辆”（`trajectory_filter` 还会放行行人与自行车，随后被 `object_type = VEHICLE` 剔除）。
- 两点与直觉可能不同的事实，只作描述：
  - ego 没有特殊待遇：ego 在该 5.1 秒内移动不足 2 m 的 anchor，其 ego 不是训练目标；该 anchor 若也没有其他合格车辆，则不产生任何训练样本。
  - `trajectory_filter` 第 1015–1016 行对每个通过筛选的对象执行 `future_mask[-1]=0`，而 `future_mask` 是轨迹数组有效位的视图，这会把该对象**最后一个未来帧（+3.0 s）的有效位就地改成 0**。按代码，这些对象作为目标时最后一步不进入损失，`center_gt_final_valid_idx` 为 28 而不是 29。`only_train_on_ego = True` 的路径不经过这段代码。是否如此以 (5) 的实测为准。

**(5) 实测**（`P:item3/item3_5_revised_config_measurement.json`；脚本为 `P:item4/item4_compare.py` 的末段）。所测的是“按当前代码实际执行的结果”：在第 4 项已有的 2 个训练样本上，把认证配置改为 `only_train_on_ego = False`、`object_type = [VEHICLE]`，用固定的适配代码在内存组装路径上运行，输出只留在本轮目录。**以下目标数依赖未来帧，属于“读取 mini 训练标签的容量统计”。**

| 量 | 样本 `…veh-12\|1623714495649854` | 样本 `…veh-35\|1620859299151093` |
|---|---:|---:|
| 目标数（每个 anchor） | 6 | 26 |
| ego 是否在目标中 | 否 | 是 |
| `object_summary` 中的车辆数 | 49 | 65 |
| 其中整段有效帧比例 ≥ 0.5 | 38 | 50 |
| 其中整段移动距离 ≥ 2 m | 13 | 32 |
| 目标是否全为车辆 | 是 | 是 |
| 每个目标的缓存记录大小（内存中各数组字节数之和） | 665,893 字节 | 665,893 字节 |
| 该 anchor 全部目标合计 | 3,995,358 字节 | 17,313,218 字节 |
| 修订配置处理耗时（CPU，单进程） | 0.44 s（每目标 0.073 s） | 1.43 s（每目标 0.055 s） |
| 同一样本 `only_train_on_ego = True` 的耗时 / 大小 | 0.21 s / 665,893 字节 | 0.28 s / 665,893 字节 |
| 全部目标的 `center_gt_final_valid_idx` 取值 | {28} | {4, 9, 14, 26, 28} |
| 全部目标最后一步真值有效位 | 全为假 | 全为假 |
| `only_train_on_ego = True` 时 ego 的对应值 | 29，真 | 29，真 |

说明：

- 第一个样本的 ego 不是目标——与 (4) 中“ego 没有特殊待遇”一致。
- 两个样本的全部目标最后一步有效位都为假，`center_gt_final_valid_idx` 最大为 28——与 (4) 中对第 1015–1016 行的读代码结论一致。第二个样本中还有 `center_gt_final_valid_idx` 为 4、9、14、26 的目标，即未来轨迹提前结束的车辆。
- 每个目标的记录大小与 ego 单目标相同，所以缓存体积与目标数成正比；这里的字节数是内存数组大小，不是 h5 压缩后的文件大小。
- 只有 2 个 anchor，且都在拉斯维加斯；不代表全体的目标数分布。

## 第 4 项 跨机核验样本的重新生成等价 —— 部分完成（已核验的 4 个样本：逐位相同；6 个名额推迟）

**(1) 冻结样本**（先于任何比较；`P:item4/crossmachine_samples.json`，SHA256 `ecfef9911eff263188d2147e4c2eea870b7dad695c248d1c712b7cb5e3e343d2`；脚本 `item4_select.py`；逐个候选的检查记录在文件的 `walk_log` 中）

- 排序键：`SHA-256("autobot-crossmachine-v1|" + 样本键)` 升序。训练样本键为 `<recording>|<anchor 网格时刻>`；验证样本键我用的是 `anchor_token`（清单中没有单独的窗口标识字段——这是我的读法，列入人工决定事项）。
- 单元是否完成按约束 11 的四条判据，由 52950 上的只读账本判定（`unit_ledger.json`，账本时刻 02:56 UTC；`PREPARATION_RESULT.json` 是整轮一份、最后才写，读代码确认）。

| 名额 | 结果 |
|---|---|
| 训练，拉斯维加斯 2 个 | 取到 2 个：`2021.06.14.18.42.45_veh-12\|1623714495649854`（单元 `mini_20210614_12`）、`2021.05.12.22.28.35_veh-35\|1620859299151093`（单元 `mini_20210512_35`） |
| 训练，新加坡 2 个 | **推迟**：排序中检查到的候选所在单元尚未完成 |
| 训练，波士顿 2 个 | **推迟**：同上 |
| 训练，匹兹堡 2 个 | **推迟**：同上 |
| 验证 2 个（不同城市） | 取到 2 个：`5e997cd7945c57f7`（拉斯维加斯，单元 `mini_20210608_38`）、`a16fc49af6545646`（匹兹堡，单元 `mini_20210817_08`） |

推迟的 6 个名额留给 autobot_data_check_v1，没有改取其他候选。选样之后生产又完成了若干单元，本轮没有据此重新选样。

**(2) 源数据**

- 4 个 DB 分片从本机 mini 副本复制到 `P:item4/in/raw/nuplan-v1.1/mini/`。48329 上的 SHA256（`db_sha256_48329.txt`）与 52950 的核验记录 `RAW_RECEIPTS.json`、生产清单 `FILES.json` 逐个相同（再生成脚本内断言）：`c11837e6…faf1d8`、`10c8d409…858291`、`ac254a11…3bef55`、`0faf4196…c7c1fa`。
- 传输方式的说明：前 2 个用单路 `scp`；后 2 个因单路只有约 0.1 MB/s，改为把本机文件按字节切成 8 段并行 `scp`、在 48329 上按序拼接，以拼接结果的 SHA256 等于本机源文件为准（`L:code/upload_db_chunks.sh`）。本机没有 rsync。
- 名单条目（含 51 帧的匹配 token 与时间戳）：取自只读导出的生产清单 `TRAIN_CANDIDATES.json`、`VALIDATION_WINDOWS.json`，再生成用的输入清单只保留这 4 个样本的行，行内容原样不动。
- 地图：48329 上已有的地图目录中，4 个 `map.gpkg` 与版本 json 的 SHA256 与生产清单相同。生产清单中另有 3 个地图侧文件在 48329 上不存在：`.maplocks/` 下的一个 0 字节锁文件和拉斯维加斯的两个 `*.npy.npz`；按 devkit 代码（`gpkg_mapsdb.py:83、391`）它们是运行时生成的锁文件与栅格缓存。为避免向现有地图目录写入，再生成用的是该目录在本轮目录内的一份**拷贝**（`P:item4/in/raw/maps/`）；再生成过程中这份拷贝里没有生成任何新文件。

**(3) 52950 侧对照物**（只读导出到 `X:item4/`，经本机到 `P:item4/prod_export/`）：4 个 ScenarioNet 场景文件、4 条 UniTraj 缓存记录（按 `BaseDataset.__getitem__` 的方式从生产 h5 读出）、`export_receipt.json`（生产脚本与配置的 SHA256、各场景文件的 SHA256）。传输后 48329 与本机 9 个文件的 SHA256 相同，4 个场景文件的 SHA256 等于 52950 记下的生产文件哈希。

**(4) 重新生成**：在 autobot_v1 中用参数化副本 `P:item1/prepare_mini_param.py` 的子模式（`train`、`cachetrain`、`validation`、`cachevalidation`）逐单元运行，配置为导出的生产配置，输出到 `P:item4/regen/`，末级目录名与 52950 相同。8 次调用全部返回码 0。CPU，`nice -n 19`。

再生成一共做了三次启动，如实记录：

| 次 | 情况 | 存档 |
|---|---|---|
| 第一次启动 | 在输入检查处停下，未生成任何输出：脚本要求生产清单中的 8 个地图侧文件都存在，而其中 3 个是运行时产物（见 (2)）。改为只要求 4 个 gpkg 与版本 json 相同，并把地图由链接改为拷贝 | `item4_regen.v1_symlink.sh` |
| 第二次（完成） | **没有设置 `PYTHONHASHSEED`**。结果见 (6) 的“第一次比较” | `regen_v1_no_hashseed/`、`v2_no_hashseed/`、`item4_regen.v2_no_hashseed.sh` |
| 第三次（完成，作为结论依据） | 加上与生产启动器相同的进程环境：`PYTHONHASHSEED=20261013`、`OMP/MKL/OPENBLAS_NUM_THREADS=1`（`server_bootstrap.py:99`） | `regen/`、`item4_regen.sh` |

**(5) 字段分类表**：`P:item4/field_classification.csv`，SHA256 `4bd728e5511e2d00df3c8457ffdf4474cc621c0156fa2127fddda1213081e4df`，在任何比较之前固定；比较脚本启动时断言该哈希未变。表由生产侧导出物的全部字段叶子生成，124 个字段路径模式（`tracks/*/state/position` 这类按对象标识归并）：c 类 88、a 类 10、b 类 23、f 类 3、g 类 0。

- f 类（机器决定，只记录）预先列出的 3 个：缓存记录的 h5 绝对路径（两处）与 h5 组名。组名形如 `<单元>-<worker>-<序号>-<i>`，其中序号是样本在该次转换中的位置，再生成的子集与生产全集不同（例：生产 `mini_20210614_12-0-470-0`，再生成 `mini_20210614_12-0-0-0`）。
- e 类（出现 NaN / Inf 即异常）的张量：`obj_trajs` 的 x、y，`obj_trajs_mask`，`track_index_to_predict`，`map_polylines` 的 x、y，`map_polylines_mask`，`center_gt_trajs` 的 x、y，`center_gt_trajs_mask`，`center_gt_final_valid_idx`。
- 表有过一个被替换的第一版，时间先后如实记录：第一版（SHA256 `73ae2752…ee28f1`，03:32 UTC）把两个 Python `set` 类型的字段（`metadata/number_summary` 下的 `object_types`、`num_traffic_light_types`）归成了 g 类；它们是字符串集合、不是浮点量。03:41 UTC 改归 c 类并重新固定为现行版本，两版只有这两行的类别不同。当时再生成输出尚不存在、没有做过任何比较（第一份比较结果产生于 04:30 UTC 之后）。第一版保留为 `field_classification.v1_superseded.csv`。

**(6) 比较**（脚本 `item4_compare.py`；按样本键与目标标识对齐；明细 `comparison_detail.csv` 共 35,901 行，按字段汇总 `comparison_by_field.csv`，摘要 `comparison_summary.json`）

最终比较（第三次再生成对生产）：

| 项 | 结果 |
|---|---|
| 比较的字段叶子 | 35,889 个：c 类 23,401、b 类 12,448、a 类 40 |
| 逐位相同 | **35,889** |
| 仅在容差内一致 | 0 |
| 不符 | 0 |
| 字典键集合 | 4 个样本的场景、缓存记录、缓存元信息三部分全部相同 |
| 字典键次序 | 全部相同 |
| e 类张量中的 NaN / Inf | 两边均无 |
| 原生 Top-14（固定的适配代码，内存组装路径） | 4 个样本两边选中的对象标识与槽位次序完全相同（各 15 个槽：目标加 14 个） |
| 目标标识 | 4 个样本均为 `ego` |
| 场景文件字节 | 4 个再生成的场景文件与生产文件 SHA256 相同（`sn_file_sha_comparison.txt`） |
| f 类字段 | 12 处，只记录 |

第一次比较（第二次再生成，未设 `PYTHONHASHSEED`）的情况，如实记录：

- 比较脚本当时报出 8 处“键集合或次序不同”，按脚本当时的写法汇总为“未通过”。逐个查明是两件事：
  - 其中 4 处（每个样本的缓存元信息）是比较脚本自身的不对称：生产侧导出时多记了一项 `h5_dtypes`，再生成侧的读取函数没有记。这不是数据差异。已让再生成侧同样记录（`patch_item4_compare_v2.py`），字段分类表与容差未动。
  - 另 4 处（每个样本的场景）是**字典键的次序不同、键集合相同**：`tracks`、`metadata/object_summary`、`dynamic_map_states` 以及 `number_summary` 下的几个计数字典。全部字段的值逐位相同，缓存记录逐位相同，Top-14 相同。
- 原因（实测）：同一单元在 48329 上不设 `PYTHONHASHSEED` 再生成两次，两次之间 `tracks`、`dynamic_map_states` 的键次序也不同，场景文件的 SHA256 不同（`regen_repeat/`）；设为生产启动器所用的 20261013 后，键次序与文件字节都与生产相同。
- 比较脚本因此做了第二处改动：把“键集合不同”（c 类不符）与“键集合相同而次序不同”分开报告，后者单列、不并入 c 类不符——任务原文 c 类写的是“字典的键集合”。这一改动发生在看到第一次比较结果之后，特此说明；最终比较中两者都没有出现，所以结论不依赖这处改动。第一次比较的原始输出保留在 `v1_comparison_*`（脚本原版 `item4_compare.v1.py`），用改动后脚本重跑的输出在 `v2_no_hashseed/`。

**(7) 结论**

- 已核验的 4 个样本：**逐位相同**。
- 整项：**部分完成**。已核验：拉斯维加斯训练 2 个、验证 2 个（拉斯维加斯 1、匹兹堡 1）。推迟：新加坡、波士顿、匹兹堡的训练样本各 2 个，共 6 个。
- 已核验的 4 个样本的目标都是 ego，训练样本都在拉斯维加斯；非拉斯维加斯的训练转换没有被本项覆盖。

## 第 5 项 质量集城市证据清点 —— 通过（只清点，未下载，未修改 quality_order）

脚本 `P:item5/item5_city_evidence.py`；输出 `recording_city_evidence.csv`、`gap_recordings.csv`、`vehicle_day_city_evidence.csv`、`summary.json`。（实测，目录元数据）

**(1) recording 级**

| 量 | 数值 |
|---|---:|
| recording 总数 | 1,020 |
| 有直接城市证据（位于按城市划分的归档） | 921 |
| 缺口（只出现在不按城市划分的归档） | **99**，全部只在 `test` 归档 |
| 证据显示多个城市 | 0 |
| 直接证据与次序表中城市不一致 | 0 |

缺口按次序表中的城市：vegas 37、singapore 32、boston 15、pittsburgh 15。

不需下载的其他来源：三个仓库中只有 `nuplan-devkit/nuplan/planning/script/config/common/splitter/nuplan.yaml` 提到这 99 个 recording 的日志名，但它只按 train/val/test 列出日志，没有城市信息。两台服务器与本机已有的目录文件也只有文件名与大小。**没有找到不下载就能得到这 99 个 recording 城市的来源。**

**(2) vehicle-day 级**

| 量 | 数值 |
|---|---:|
| vehicle-day 总数 | 283 |
| 全部 recording 都有证据 | 257 |
| 部分有证据 | 0 |
| 完全没有证据 | 26 |
| 同一 vehicle-day 证据显示多个城市 | 0 |

原清单中 26 个“按车辆推断”的 vehicle-day 正是这 26 个：共 99 个 recording，全部是缺口，没有任何一个有直接证据（vegas 12 天、singapore 6 天、boston 4 天、pittsburgh 4 天）。缺口 recording 没有落在其他 vehicle-day 中。

**(3) 补下载体积**

| 方式 | 体积 |
|---|---|
| 每个缺口 recording 取体积最小的一个分片，只下载单个 DB 文件（99 个，全部在 `test` 归档） | 压缩 2.06 GB，解压后 3.58 GB |
| 必须下载整个归档时（`test`） | 95.9 GB |

能否只下载单个 DB：**能**（读代码）。现有下载脚本 `data_expansion_audit_v1/range_archive.py` 的 `RemoteZIP` 通过 HTTP Range 读取 ZIP 中央目录与单个成员，此前 100 个开发与封存分片就是这样取的。说明：`test` 的目录文件只记录了文件名与大小，没有成员偏移，下载前需要重新读取该归档的中央目录。逐个分片的名称与大小在 `gap_recordings.csv`。

## 第 6 项 gate 简单模型、无 agent 参照、常速 —— 已实现（尚未在 GPU 上运行）

代码：`P:impl/simple_models.py`（SHA256 `f3c83b69d1e4435b48e75f3e7ab3ae9592ec18615e29e6a040f15b0dcfa3a0b3`）。以下均为实测（单元测试 t01–t04、t08、t09，`P:tests/test_results.json`）。

- 输入只取位置与有效位：ego 21×3、其他 agent 14×21×3、地图 256×20×3（x、y、有效位）；无效位置先置 0 再进网络。
- 参数量：gate 简单模型 **332,910**，无 agent 参照 **275,438**。代码计数、按注册结构逐层手算、`expected_param_count` 三者相同。
- agent 分支或地图分支没有任何有效元素时，该分支的输出恰为全 0。
- 损失 = 回归项 + 1.0 × 交叉熵；最佳模态按 ADE 选（末点完全命中但 ADE 更差的模态不会被选中），完全并列时取编号最小者。
- 常速外推只读 ego 最后两帧位置；匀速直线与静止两种情形与手算相同；改动速度等其他通道不影响结果。
- 把无效位置的 x、y 改成任意值，两种简单模型的输出逐位不变。
- agent 全无、折线全无、部分无效等 6 种输入组合下，前向、损失、梯度均为有限值。

## 第 7 项 评估指标与 checkpoint 选择 —— 已实现

代码：`P:impl/metrics.py`（SHA256 `e622c84aea17e08a38c57cc2bc7edbcd1a0e0b0b1bdccb641a91474b4b546753`）。实测（单元测试 t05–t07）。

- 窗口级指标：top-1 ADE（概率最大的模态，并列取编号最小者）与 minADE6。
- 汇总层级：窗口 → recording → vehicle-day → 城市 → 四城市等权平均。手算算例：分层结果 3.75，而直接按窗口平均是 4.0，两者可区分。
- checkpoint 选择：每 5 个 epoch 评估一次；从 epoch 15 起取最近三次评估的平均；严格小于才替换，所以并列时取较早者；epoch 5、10 只作为平均的成员，不作为候选。
- 命令：`python metrics.py <eval_history.jsonl> <out.json>`。

## 第 8 项 AutoBot 薄训练封装 —— 已实现（尚未在 GPU 上运行）

> 【补充】本项补充后的状态为**通过**。本节中关于样本次序的结论已作废：差异表第 11 行、(3) 读取链路的 c 条、其后“由 b 与 c 得到的一条事实”一段、“需要人工确认的差异”第 2 条，以及 (4)(5) 中“sampler 没有需要保存的状态”的说法（修订后的 sampler 以 epoch 序号为状态，已写入 checkpoint）。显式循环与 `pl.Trainer` 的对照已做。命令模板以“补充”第四节为准。修订后的代码在 `P:impl_v2/`，本节所列 `P:impl/` 的代码是第三次冒烟所用的旧版。

代码：`P:impl/train_wrapper.py`（SHA256 `511b3a4f300a207b32c8a030809bf6a49ef63b4d8e66e9d51ed07e57a2587c6d`）、`P:impl/autobot_optim_compat.py`（SHA256 `0dbfa2861a057878b097964facc650c741138bd1b0ba0a889b3d9977c3ca9136`）。不修改 UniTraj、ScenarioNet、nuplan-devkit 的任何文件。

**与 UniTraj `train.py` 的差异（读代码；逐条）**

| # | train.py | 封装 | 性质 |
|---:|---|---|---|
| 1 | `MultiStepLR(..., verbose=True)`（`autobot.py:388-389`）在 torch 2.7.1 下报 `TypeError`（实测） | 仍调用原有的 `configure_optimizers`，只在这一次构造中去掉 `verbose` | **版本兼容性适配**，不是新的实验变量，详见下 |
| 2 | `pl.Trainer(...).fit(...)` | 显式训练循环 | 需人工确认（见下） |
| 3 | `import unitraj.models / unitraj.datasets` 触发包初始化（本环境中因缺 natten 失败） | 用认证时相同的 `stub_package` 绕过包初始化，只导入 AutoBot 与其数据集 | 与认证一致 |
| 4 | 不设置数值确定性选项 | `float32_matmul_precision=highest`、`use_deterministic_algorithms(True)`、关闭 TF32 与 cudnn benchmark；启动命令中须带 `CUBLAS_WORKSPACE_CONFIG=:4096:8`，在 CUDA 初始化之前与训练开始时各断言一次 | 本轮要求 |
| 5 | `WandbLogger` | 不用任何 logger（`WANDB_MODE=disabled`） | 本轮要求 |
| 6 | `strategy="ddp"`、`devices=cfg.devices` | 单 GPU，batch 128 | 本轮要求 |
| 7 | Lightning 自带验证步与 UniTraj 的指标 | 自己的评估：eval 模式、batch 1、按场景 id 排序、第 7 项的指标；每 5 个 epoch 一次 | 注册的评估口径 |
| 8 | Lightning 的 `.ckpt` | 每个 epoch 覆盖写 `last.pt`，评估 epoch 另存 `ckpt_epoch_XXX.pt`；内容为模型、优化器、调度器、Python / NumPy / torch / CUDA 随机数状态、epoch、步数、评估历史 | 为逐位恢复 |
| 9 | `set_seed(cfg.seed)` | 同样的调用顺序（torch、cuda、numpy、random、`pl.seed_everything`），种子 20261013 | 相同 |
| 10 | 构造顺序：种子 → 模型 → 训练集 → 验证集 | 相同；优化器在模型移到 GPU 之后构造（Lightning 的顺序） | 相同 |
| 11 | `DataLoader` 不带 `shuffle` 参数，`drop_last=False`，`collate_fn=train_set.collate_fn` | 相同（`num_workers=0`） | 相同 |
| 12 | `gradient_clip_val=5`（Lightning 默认按范数裁剪） | `clip_grad_norm_(params, 5)` | 相同语义 |

**版本兼容性适配（差异 1）**

- 原代码（`autobot.py:386-390`，实测读取）：`optim.Adam(self.parameters(), lr=self.config['learning_rate'], eps=0.0001)`；`MultiStepLR(optimizer, milestones=self.config['learning_rate_sched'], gamma=0.5, verbose=True)`；`return [optimizer], [scheduler]`。
- torch 2.7.1 的 `MultiStepLR.__init__` 签名（实测）：`(self, optimizer, milestones, gamma=0.1, last_epoch=-1)`，没有 `verbose`。“旧版中 `verbose` 只用于日志输出、不参与学习率计算”为用户提供的说明；本环境没有旧版 torch 源码，本轮未核对。
- 适配做法（`autobot_optim_compat.py`）：调用原有的 `AutoBotEgo.configure_optimizers`；仅在这一次调用期间，把已导入模块 `unitraj.models.autobot.autobot` 命名空间内的名字 `MultiStepLR` 临时绑定到一个转发函数，转发函数去掉关键字 `verbose`，其余参数原样交给真正的 `torch.optim.lr_scheduler.MultiStepLR`；调用结束后在 `finally` 中恢复绑定。
- 适配不做的事：不替换全局的 `torch.optim.lr_scheduler.MultiStepLR`；不修改任何仓库文件；不重建优化器与调度器；不改变返回值——原样返回 `([optimizer], [scheduler])`。
- 调度频率与调用时点：把该返回值交给 Lightning 自己的解析函数（`pytorch_lightning.core.optimizer._configure_optimizers`、`_configure_schedulers_automatic_opt`），得到 `interval = epoch`、`frequency = 1`（实测）。Lightning 2.6.0 在每个 epoch 最后一个训练 batch 之后、验证之前步进 epoch 级调度器（读代码，`loops/training_epoch_loop.py:360-362`，验证在第 406 行）。封装按相同时点执行。
- 差异说明与适配代码：`P:compat/`（`train_wrapper.compat.diff`、`test_all.compat.diff`、`compare_runs.compat.diff`、`apply_compat_edit.py`），改动前文件保留为 `*.before_compat.py`。
- 单元测试 t10（实测，通过）：

| 核对项 | 结果 |
|---|---|
| 返回结构 | 二元组，两个长度为 1 的列表 |
| 类型 | `torch.optim.adam.Adam`、`torch.optim.lr_scheduler.MultiStepLR`；调度器绑定的就是该优化器 |
| 优化器全部超参数（`defaults` 的全部键） | 与按原代码字面构造的参照完全相同：lr 0.00075、eps 0.0001、betas (0.9, 0.999)、weight_decay 0、amsgrad False，其余键为 torch 默认值 |
| 参数组 | 1 组；123 个参数张量、1,483,654 个元素，与 `model.parameters()` 逐个为同一对象且同序；组内超参数与参照相同 |
| milestones / gamma | [10, 20, 30, 40, 50] / 0.5；调度器 `state_dict` 与参照相同 |
| 更新间隔 | interval `epoch`，frequency 1，非 plateau 型，无 monitor |
| 学习率序列（模拟 22 个 epoch） | 第 1–10 个 0.00075，第 11–20 个 0.000375，第 21–22 个 0.0001875 |
| 适配范围 | 触发恰好 1 次构造；收到 `verbose=True`；其余关键字为 gamma、milestones；调用后模块内绑定与全局类均为原类，签名未变 |
| 不加适配时 | `TypeError: __init__() got an unexpected keyword argument 'verbose'` |

- 冒烟中的进一步核对（参数组、epoch 10 的衰减边界、恢复后的状态）见第 10 项，尚未运行。

**显式循环代替 `pl.Trainer`（差异 2）**：封装逐步记录损失与梯度范数的十六进制值，并保存、恢复全部随机数状态，以支持逐位比较。循环内容：前向 → 损失非有限则停 → `zero_grad` → 反向 → 梯度非有限则停 → 按范数 5 裁剪 → `opt.step()`；每个 epoch 结束步进调度器，再评估（每 5 个 epoch）。它与 `pl.Trainer` 在数值上是否逐位一致，本轮没有对照运行，**无法判定**；列入人工决定事项。

**(3) 读取链路**（读代码，并在第三次冒烟中实测；实测值取自 `P:smoke/runs/*/run_meta.json`）

| 条 | 读代码 | 冒烟实测 |
|---|---|---|
| a 缓存索引是否记录绝对路径 | `file_list.pkl` 的每条记录含 `h5_path`，是建缓存时的绝对路径 | 加载到的全部 `h5_path` 都是绝对路径，共指向 9 个 h5 文件；所以冒烟数据必须放在与 52950 相同的绝对路径下 |
| b 加载时是否打乱、是否截取 | `base_dataset.py:90`（读缓存分支）与 `:526` 在加载每个数据路径时对样本键做**一次** `np.random.shuffle`（受 NumPy 全局种子控制）；`:50` 按 `max_data_num[cnt]` 截取，`:51` 取 `starting_frame[cnt]`，两者都是按路径序号取的列表，长度须不小于路径数 | `max_data_num` 全为 None：加载到的训练键 359 = 该单元最终入选数 359，验证键 218 = 218，**没有截取**（封装断言）。两个列表的长度由封装按路径数补齐 |
| c train.py 非 debug 配置下的加载语义 | `train.py:42-44`：`DataLoader(train_set, batch_size, num_workers=cfg.load_num_workers, drop_last=False, collate_fn=train_set.collate_fn)`，**没有 `shuffle` 参数，也没有 sampler** → 顺序采样；批大小 = `train_batch_size // len(devices)`，至少为 1（AutoBot 默认 128、单卡 → 128）；`load_num_workers` 默认 0，所以没有 worker 进程；`set_seed` 中 `pl.seed_everything(seed, workers=True)`，若启用 worker 则由 Lightning 播种 | sampler 为 `SequentialSampler`、`drop_last=False`、`num_workers=0`、批大小 128、`collate_fn` 为数据集自带的；256 个样本每个 epoch 2 步。DataLoader 没有自己的随机生成器 |
| d 是否有采样、加权或过滤用到 `trajectory_type`、`kalman_difficulty` | 两个字段在 `base_dataset.py:463、466` 计算并写入缓存（`:143-144` 另存于索引）；用到它们的只有 `base_model.py:284-305` 的验证日志分桶；`base_dataset.py:1076` 一带的按难度筛选是注释掉的。训练采样、损失、过滤均不使用 | 封装不调用 `base_model` 的验证日志；自己的评估只读预测与真值 |
| e 目录拼接次序 | 数据集按 `train_data_path`、`val_data_path` 列表的次序依次加载并拼接 | 封装按规格文件中的单元次序给出路径；规格文件由 `build_spec.py` 按冻结的 `mini_split.csv` 的出现次序生成 |

由 b 与 c 得到的一条事实，列入人工确认：**按 train.py 的原配置，训练样本的次序只在加载时打乱一次，此后每个 epoch 的 batch 划分与次序完全相同；并且打乱是在每个数据路径内部进行的，各路径按次序首尾相接**（多个 vehicle-day 作为多个路径时，同一 batch 内的样本大多来自同一 vehicle-day）。封装保持了这一语义，没有另加 shuffle。

**(4)(5) 恢复所需状态与 checkpoint**（实测，第三次冒烟与往返单元测试）

- 每个 epoch 末覆盖写 `last.pt`；每个评估 epoch 另存 `ckpt_epoch_XXX.pt`。内容：模型参数、优化器状态、调度器状态、Python / NumPy / torch CPU / 全部 CUDA 设备的随机数状态、epoch 与步数计数、评估历史、训练次序的哈希、模型类别、当时的学习率。
- 评估历史同时追加写入 `eval_history.jsonl`；恢复时断言 JSONL 与 checkpoint 中的评估历史 epoch 序列一致。
- sampler 或 DataLoader 的独立随机生成器：**没有**（顺序采样，`loader.generator is None`，封装断言），所以没有这一项状态需要保存。
- 只在 epoch 边界保存与恢复。加载一律到 CPU（`load_checkpoint`），再由 `load_state_dict` 复制到模型所在设备；随机数状态最后恢复，恢复后立即读回并与 checkpoint 逐位比对（封装内断言）。

**最终配置与认证配置的差异**（实测；每次运行导出 `config_final.yaml`，差异记在 `run_meta.json` 的 `config_diff_vs_cert`）

| 键 | 认证 `config_used.yaml` | 封装使用 |
|---|---|---|
| `seed` | 42 | 20261013 |
| `debug` | True | False |
| `use_cache` | False | True（读取生产缓存） |
| `overwrite_cache` | True | False |
| `cache_path` | 认证工作目录 | `/root/autodl-tmp/autobot_prepare_v1/cache` |
| `eval_batch_size` | 256 | 1 |
| `train_data_path`、`val_data_path` | 认证用的单个目录 | 规格文件给出的各单元目录 |
| `max_data_num`、`starting_frame` | `[None]`、`[0]` | 同值，长度按路径数补齐 |
| 仅两个简单模型：`learning_rate`、`model_name` | — | 命令行给定的学习率、模型名（只用于记录） |

其余键（含 `learning_rate 0.00075`、`learning_rate_sched [10,20,30,40,50]`、`train_batch_size 128`、`grad_clip_norm 5`、`max_epochs 100`、`past_len 21`、`future_len 30`、`only_train_on_ego True`、`load_num_workers 0`）与认证配置相同。

**(7) 正式训练命令模板**（本轮不执行）。`<SPEC>` 是按同一格式写的正式规格文件（全部训练单元与 8 个验证单元，按 `mini_split.csv` 次序；不设子集），`<RUN>` 是尚不存在的输出目录。

```
cd /root/autodl-tmp/autobot_prep_v1/impl
ENV="CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONDONTWRITEBYTECODE=1 WANDB_MODE=disabled"
PY=/root/miniconda3/envs/autobot_v1/bin/python
# AutoBot，1 次（学习率用原默认值，不接受 --lr）
env $ENV $PY -B train_wrapper.py --model autobot --spec <SPEC> --run-dir <RUN>/autobot --epochs 100
# 门槛简单模型，2 个学习率候选
env $ENV $PY -B train_wrapper.py --model gate    --spec <SPEC> --run-dir <RUN>/gate_lr1e-3    --epochs 100 --lr 0.001
env $ENV $PY -B train_wrapper.py --model gate    --spec <SPEC> --run-dir <RUN>/gate_lr3e-4    --epochs 100 --lr 0.0003
# 无 agent 参照，2 个学习率候选
env $ENV $PY -B train_wrapper.py --model noagent --spec <SPEC> --run-dir <RUN>/noagent_lr1e-3 --epochs 100 --lr 0.001
env $ENV $PY -B train_wrapper.py --model noagent --spec <SPEC> --run-dir <RUN>/noagent_lr3e-4 --epochs 100 --lr 0.0003
# 中断后在 epoch 边界恢复：同一条命令加 --resume
# 训练结束后选择 checkpoint：
$PY -B metrics.py <RUN>/<name>/eval_history.jsonl <RUN>/<name>/selection.json
```

说明：模板中两个简单模型的 epoch 数写的是 100，与 AutoBot 相同；这是我按“使用同一套代码”的读法填的，注册 4.2、4.3 节对简单模型 epoch 数的规定本轮没有重新核对，**待核实**。

**需要人工确认的差异（第 8 项状态为“待人工决定”的原因）**

1. 用显式训练循环代替 `pl.Trainer`（差异 2）。冒烟证明了封装自身逐位可复现、恢复完整；它与 `pl.Trainer` 是否逐位一致没有对照，无法判定。
2. 上面 (3) 的加载语义：样本次序只在加载时打乱一次、各路径首尾相接、每个 epoch 的 batch 相同。封装照此执行，是否接受由人工决定。

“版本兼容性适配”（差异 1）按用户指示处理，不在待决定之列。

## 第 9 项 单元测试 —— 通过（13 / 13：`test_all.py` 10 个，往返测试 3 个）

脚本 `P:tests/test_all.py`（SHA256 `ab38acc4bab4b7a155073c0490b78611f58266a992117b5c192cf49b0fe7df01`），CPU、合成数据，`CUDA_VISIBLE_DEVICES` 置空。结果 `P:tests/test_results.json`、日志 `test_log.txt`（2026-10-13 03:47 UTC 运行，实测）。

脚本的三个版本及其结果都保留：

| 版本 | 脚本 | 结果 |
|---|---|---|
| 初版（9 个测试） | `test_all.before_compat.py` | `test_results.before_compat.json`：9 / 9 |
| 加入 t10 | `test_all.before_coverage.py` | `test_results.before_coverage.json`：10 / 10 |
| 当前版（t08、t09、t10 加固，见下） | `test_all.py` | `test_results.json`：10 / 10 |

版本间差异：`P:compat/test_all.compat.diff`、`test_all.coverage.diff`。

**(1) 测试清单**

| 测试 | 对应条目 | 内容 | 结果 |
|---|---|---|---|
| t01_shapes_and_param_counts | 第 9 项 (1)；第 6 项 (4) | 两种简单模型的输出形状（轨迹 B×6×30×2、概率与 logits B×6）；概率和为 1；参数量与按注册结构逐层手算值相同（332,910 与 275,438） | 通过 |
| t02_empty_branches_are_zero | 第 9 项 (1)；第 6 项 (5)d | 没有有效 agent 时 agent 分支输出恰为全零；没有有效折线时地图分支输出恰为全零；无 agent 参照同样核对地图分支 | 通过 |
| t03_loss_best_mode_by_ADE_and_combination | 第 9 项 (2) | 最佳模态按 ADE 选（设一个末点完全命中但 ADE 更差的模态，它不被选中）；回归项与交叉熵各自等于手算值，总损失 = 回归项 + 1.0 × 交叉熵；完全并列取编号最小者 | 通过 |
| t04_constant_velocity | 第 9 项 (3)；第 6 项 (3) | 匀速直线输入的外推等于手算；静止输入的输出恒等于当前位置；改动速度等其他通道后结果不变 | 通过 |
| t05_metrics_top1_tie_minade | 第 9 项 (4)；第 7 项 (1) | Top-1 取概率最大模态，并列取编号最小者；minADE@6；单轨迹 ADE | 通过 |
| t06_hierarchical_aggregation | 第 9 项 (4)；第 7 项 (2) | 窗口 → recording → vehicle-day → 城市 → 四城的分层汇总，与手算值 3.75 相同（直接按窗口平均为 4.0） | 通过 |
| t07_checkpoint_selection | 第 9 项 (4)；第 7 项 (3) | epoch 15 之前不比较；选中均值最低的三次评估中的末次；并列取较早者；epoch 5、10 只作为均值成员 | 通过 |
| t08_invalid_positions_do_not_affect_simple_models | 第 9 项 (5)；第 6 项 (5)a | 见下 (2) 第 1 类 | 通过 |
| t09_finite_forward_backward_on_empty_and_partial_inputs | 第 9 项 (6)；第 6 项 (5)b–d | 见下 (2) 第 2 类 | 通过 |
| t10_autobot_optimizer_version_compat | PROMPT_ADDENDA.md 第 3 条之 3 (4)（及 (1)(2)(3)） | 见下 (2) 第 3 类 | 通过 |
| autobot_records（仅记录，不计入通过数） | 第 9 项 (5)(6) 中关于 AutoBot 的“只记录”部分 | AutoBot 原生模型在同样的合成输入上的表现，见下 | 已记录 |

**(2) 三类覆盖的逐条确认**

三类在提出核对要求之前都已有对应测试（t08、t09、t10），没有哪一类缺失。核对时发现三处写得不够严，已加固并重跑；加固内容如下，加固前后均为通过。

第 1 类 —— 第 9 项 (5)，无效位置不影响编码：**已覆盖**（t08）。

- 改动对象分四种，各自单独改一次，再四种一起改一次：整条无效 agent；有效 agent 中的无效帧；整条无效折线；有效折线中的无效点。每种在合成输入中都确实存在（断言位置数大于 0；例如种子 11 的输入中四种分别有 252、389、12,500、2,814 个位置）。
- 断言只改了 mask 为 0 处的 x、y：mask、其余通道、其余张量都未变；被选中的每个位置的 x、y 都确实变了。
- 门槛简单模型与无 agent 参照：轨迹、logits、概率三个输出**逐位不变**。共 2 个模型 × 3 个输入种子 × 5 种改法 = 30 个算例，全部通过，逐例记录在 `test_results.json` 的 `invalid_position_cases`。
- 加固点：原先只做“四种一起改”一个算例，且用 `torch.equal` 比较（按值相等，+0 与 −0 视为相等）；现在改为逐种分别改，并比较 dtype、形状与原始字节。
- AutoBot（只记录，不作判据，未改模型）：同样的 5 种改法下，eval 模式的预测轨迹与模态概率均**未改变**（逐位相同），记录在 `autobot_record_only.invalid_xy_changes_output_by_kind`。

第 2 类 —— 第 9 项 (6)，空输入与部分无效输入的有限性：**已覆盖**（t09）。

- 算例为 agent 情形 {没有有效 agent；部分 agent 整条无效} × 折线情形 {没有有效折线；“混合”；“隔一条全无效”} 的全部 6 种组合，对两个模型各做一次，共 12 个算例。
- 四种要求的情形都在其中，并由断言确认输入确实如此：没有有效 agent（3 个组合）；没有有效折线（2 个组合，其中 1 个同时没有有效 agent）；有效折线中含无效点（“混合”中 399 条、“隔一条全无效”中 511 条）；折线全部点无效（“混合”中 624 条、“隔一条全无效”中 512 条）。“混合”与“隔一条全无效”两种输入各自同时含后两种情形。
- 每个算例做一次前向与反向：预测轨迹、概率、logits、损失均为有限值；**全部**参数张量都有梯度且为有限值（门槛简单模型 22 个参数张量、无 agent 参照的全部参数张量，逐例记录在 `finiteness_cases`）。
- 加固点：原先没有断言算例输入确实具备所称的情形，也没有检查 logits；现已加入。
- AutoBot（只记录，不作判据）：同样 6 种组合各做一次前向与反向。没有有效折线的 2 种组合（有无其他 agent 都是）在损失计算处报 `_LinAlgError`（cholesky，输入非正定），没有得到输出；其余 4 种组合的输出、损失、梯度均为有限值。

第 3 类 —— MultiStepLR 兼容适配：**已覆盖**（t10）。

| 要求 | 测试中的核对 | 结果 |
|---|---|---|
| 优化器与调度器的类型 | 恰为 `torch.optim.Adam` 与 `torch.optim.lr_scheduler.MultiStepLR`（用 `type(...) is`），调度器绑定的就是返回的优化器 | 一致 |
| 全部超参数 | `optimizer.defaults` 的全部键，与按原代码字面 `Adam(self.parameters(), lr=0.00075, eps=0.0001)` 构造的参照完全相同；并逐个核对 lr、eps、betas、weight_decay、amsgrad | 一致 |
| 参数组 | 1 组；123 个参数张量（1,483,654 个元素）与 `model.parameters()` 逐个为同一对象、同序；组内超参数（含 `initial_lr`）与参照相同 | 一致 |
| milestones、gamma | [10, 20, 30, 40, 50]、0.5；调度器 `state_dict` 与参照的完全相同 | 一致 |
| 更新间隔 | 用 Lightning 自己的解析函数处理原函数的返回值：interval `epoch`、frequency 1、非 plateau 型、无 monitor；模拟 22 个 epoch，学习率在第 11、21 个 epoch 起各减半 | 一致 |
| 原函数的设定来自原代码 | 断言 `configure_optimizers` 的源码中含上述 Adam 行、milestones 与 gamma、`verbose=True`、`return [optimizer], [scheduler]`；返回结构为二元组、两个长度为 1 的列表 | 一致 |
| 适配只作用于这一次构造 | 转发函数被调用恰好 1 次；收到 `verbose=True`；其余关键字只有 gamma、milestones；位置参数 1 个 | 是 |
| 全局 PyTorch 接口未被替换 | 调用后 `torch.optim.lr_scheduler.MultiStepLR` 与 AutoBot 模块内的 `MultiStepLR` 都仍是原类对象；`MultiStepLR.__init__` 的签名未变 | 未被替换 |
| （加固）适配之后不带适配的调用 | 适配调用之后，直接以 `verbose=True` 构造 `MultiStepLR`、以及直接调用原 `configure_optimizers`，两者仍报 `TypeError: __init__() got an unexpected keyword argument 'verbose'` —— 说明没有任何替换残留 | 仍报错 |

**(3) AutoBot 原生模型的仅记录项汇总**（不作通过判据，未改模型）

- 不加适配时 `configure_optimizers` 报 `TypeError`（见第 8 项）。
- 改动 mask 为 0 处的 x、y（四种及其组合）：eval 模式输出逐位不变。
- 没有任何有效折线时损失计算报 `_LinAlgError`；其余组合有限。

**(4) checkpoint 保存—加载—恢复往返测试（新增，CPU）**

脚本 `P:tests/test_checkpoint_roundtrip.py`（SHA256 `ebf6832430add07ec5ef6522f87eee9fcfd9541b728993a89e644fec3b2b1e03`），结果 `test_checkpoint_roundtrip_results.json`，2026-10-13 04:04 UTC 运行（实测）。对应 PROMPT_ADDENDA.md 第 6 条之 2、第 7 条一之 1。测试直接调用封装自己的函数：`make_loader`、`build_optim`、`build_checkpoint`、`save_checkpoint`、`load_checkpoint`、`restore`、`rng_state`。

| 测试 | 结果 |
|---|---|
| t11_checkpoint_roundtrip_gate | 通过 |
| t11_checkpoint_roundtrip_noagent | 通过 |
| t11_checkpoint_roundtrip_autobot | 通过 |

每个模型的流程与核对：

- “第一个进程”：训练 11 个 epoch（调度器越过第 10 个 epoch 的衰减点，学习率已减半），各随机数发生器再各取一次数，然后用封装的函数生成并保存 checkpoint。之后继续：各发生器取下一组随机数，再训练 1 个 epoch，作为“不中断”的参照。
- “新进程”：用不同的种子另建模型与优化器、把各发生器置于不同状态，然后**按封装实际的加载方式**（`load_checkpoint`，断言其源码为 `map_location='cpu'`）加载并调用 `restore`。
- 加载到的文件内容与保存前逐位相同（模型、优化器、调度器、随机数状态、epoch、步数、评估历史、次序哈希、模型类别、学习率）。
- 恢复后：模型参数、优化器 `state_dict`、调度器 `state_dict` 与保存前逐位相同；Python、NumPy、torch CPU 三个发生器的状态与保存前逐位相同（测试中独立读取比对，不依赖封装自己的比对函数）；评估历史相同。
- 恢复后各发生器取到的下一组随机数与参照相同；再训练 1 个 epoch 后，模型、优化器、调度器、随机数状态与“不中断”的参照逐位相同。
- 优化器状态张量的设备：`exp_avg`、`exp_avg_sq`、`step` 全部与参数在同一设备（本测试中都是 CPU），且与未中断的优化器一致。
- sampler 的独立生成器：封装的 DataLoader 是顺序采样，`loader.generator` 为 None，没有这一项（测试中断言）。

这个 CPU 测试覆盖不到的两点，如实说明：

- **CUDA 随机数状态**：没有可见 GPU 时 `torch.cuda.get_rng_state_all()` 是空列表，测试中只能核对“空列表往返后仍为空列表”。真实的 CUDA 发生器状态恢复在第三次冒烟的每个恢复进程里实测：恢复后立即读回，与 checkpoint 中的状态逐位相同（Python、NumPy、torch、CUDA 四项均为真，CUDA 发生器 1 个），记录在 `run_meta_resume_e7.json` 的 `resume_state.restore`。
- **GPU 上的设备一致性，以及第一次冒烟的那个缺陷本身**：缺陷只在参数位于 GPU 时出现，CPU 测试无法复现。GPU 上的实测同样在第三次冒烟中：恢复后 `exp_avg`、`exp_avg_sq` 在 `cuda:0`，与参数相同；`step` 计数张量在 CPU——这是 torch 对 Adam 的既定做法（非 capturable、非 fused 时 `step` 留在 CPU），未中断的运行里也是如此，冒烟中逐 epoch 记录并比对，两者一致。

写这个测试时出过一处测试脚本自身的错误，已在测试首次通过之前改正，不涉及被测代码：测试里用 `opt2.state[p]` 逐参数取状态，而 `state` 是 `defaultdict`，这会给 AutoBot 中不参与梯度的参数 `pos_encoder.pe` 凭空插入一条空状态，使“继续训练后”的比对多出一个键；改为 `opt2.state.get(p, {})`。

## 第 10 项 冒烟运行 —— 通过（以第三次冒烟为准）

> 【补充】本项补充后的状态为**通过**，以冒烟重跑（`P:smoke_v2/`）为正式结果。本节记录的第三次冒烟标为“被取代：sampler 改为与原生训练一致，简单模型损失改为按有效位计算，结果仅供参照”。见“补充”第五节。

**各次冒烟的标注**

| 次 | 目录 | 驱动 PID / 起止（UTC） | 封装 `train_wrapper.py` SHA256 | 标注 |
|---|---|---|---|---|
| 第一次 | `P:smoke/runs_attempt1/`、`logs_attempt1/` | 5394 / 03:44:58–03:49:5x | `511b3a4f300a207b32c8a030809bf6a49ef63b4d8e66e9d51ed07e57a2587c6d` | **作废：恢复失败**。三个模型的 B 组在恢复进程中报错退出。存档保留，不与其他结果混用。另：该次最后一组（noagent_C）运行期间，修正后的封装已上传到同一路径，这是又一个作废理由 |
| 第二次 | `P:smoke/runs_attempt2/`、`logs_attempt2/`、`compare_attempt2/` | 6040 / 03:50:10–03:55:48 | `a85658df260a89aa6e52ecf4b62772e14499523477bb946434b3add0a2331417` | **被取代：运行后代码有改动，结果仅供排查**。该次 18 个进程全部正常结束；用当时的比较脚本比对，三类模型 A 对 C、A 对 B 均逐位相同、全部有限、功能检查全部通过——除恢复问题外没有发现其他失败。该次启动前没有记录全部代码文件的 SHA256，运行后封装又做了重构 |
| 第三次 | `P:smoke/runs/`、`logs/`、`compare/` | 8703 / 04:04:27–04:10:10 | `cefc483e5c71cacb36bf0190247e2ad6bbe2f03ca85411916b958c5eda3ed53f` | **正式结果** |

**缺陷记录：恢复时随机数状态无法设置**

- 现象（实测，`logs_attempt1/autobot_B.1791863159.log` 等三份）：恢复进程在 `torch.set_rng_state` 处抛出 `TypeError: RNG state must be a torch.ByteTensor`，进程以返回码 1 退出；三个模型的 B 组都是如此。A、C 组与 B 组的前半段（到 epoch 7）不受影响。
- 原因：封装用 `torch.load(..., map_location=dev)`（`dev` 为 `cuda:0`）加载 checkpoint，把其中保存的 torch CPU 发生器状态与 CUDA 发生器状态这两类字节张量也搬到了 GPU；而 `torch.set_rng_state` 与 `torch.cuda.set_rng_state_all` 要求它们是 CPU 上的字节张量。这是封装自身的错误，不涉及注册的任何设置，也不涉及 UniTraj 等原生源码。
- 修复（第一步，用于第二次冒烟）：一行，`map_location=dev` 改为 `map_location='cpu'`；模型与优化器状态由各自的 `load_state_dict` 复制到所在设备。diff：`P:compat/train_wrapper.resume_fix.diff`。

```
-        ck = torch.load(run / 'last.pt', map_location=dev, weights_only=False); assert ...
+        ck = torch.load(run / 'last.pt', map_location='cpu', weights_only=False); assert ...
```

- 修复（第二步，用于第三次冒烟）：按用户要求把保存、加载、恢复抽成函数（`build_checkpoint`、`save_checkpoint`、`load_checkpoint`、`restore`，以及 `make_loader`、`build_optim`、`rng_equal`、`optimizer_state_devices`、`code_sha256`），供往返单元测试直接调用；`restore` 在恢复后立即读回随机数状态并与 checkpoint 逐位比对、核对优化器状态张量的设备；每个进程启动时把所用代码与配置文件的 SHA256 写入运行元数据；每个 epoch 多记录一项优化器状态设备。训练步、评估、数值设置、优化器与学习率日程、数据与样本、模型结构、评估规则都没有改。diff：`P:compat/train_wrapper.attempt1_to_final.diff`（从第一次冒烟所用版本到最终版本的全部改动）。比较脚本与驱动脚本的相应改动：`compare_runs.attempt2_to_final.diff`、`run_smoke.attempt2_to_final.diff`。
- 代码 SHA256：修复前 `511b3a4f…587c6d`（存档 `P:impl/train_wrapper.attempt1.py`）；第一步修复后 `a85658df…331417`；最终 `cefc483e…3ed53f`。
- 为什么单元测试没有先发现：初版单元测试没有覆盖保存—恢复路径；已补往返测试（见第 9 项 (4)），并说明了该缺陷只在 GPU 上出现、由冒烟的恢复进程实测覆盖。

**以下均为第三次冒烟（正式结果）**

**(1) 数据**

- 训练单元：按 `mini_split.csv` 的训练 vehicle-day 次序，第一个已完成的单元 `mini_20210614_35` 即有 359 个样本（≥ 256），之前没有被跳过的未完成单元。验证：8 个验证 vehicle-day 的完整缓存，218 个窗口。完成与否按约束 11 的四条判据由只读账本判定（`P:item4/prod_manifests/unit_ledger.json`，账本时刻 02:56 UTC）。
- 传输：52950 → 本机 → 48329，放在 `/root/autodl-tmp/autobot_prepare_v1/cache/<unit>/<phase>/`（与 52950 相同的绝对路径）。该路径在 48329 上原先不存在（运行前快照中没有该目录）。**偏离**：本机没有 rsync，实际用的是 `scp -p`，见“需要人工决定的事项”。
- 核对：18 个文件（9 个单元 × `0.h5`、`file_list.pkl`）在 48329 上的 SHA256 与 52950 侧记录逐个相同（`P:smoke/smoke_cache_sha256.txt` 对 `cache_sha256_48329_before.txt`）。
- 拷入后对这 18 个文件及其目录执行了 `chmod -R a-w`（只作用于本轮拷入的文件）。
- 冒烟前后：SHA256 逐个不变（`cache_sha256_48329_before.txt` 与 `_after.txt` 逐字节相同）；文件清单、大小、mtime 不变（`cache_listing_before.tsv` 与 `_after.tsv` 逐字节相同）；该目录下没有新增文件。

**(2) 子集**：训练取 `SHA-256("autobot-smoke-v1|" + "<recording>|<grid_timestamp_us>")` 升序的前 256 个；验证在 8 个 vehicle-day 中各取同一排序的前 2 个，共 16 个，验证窗口的键用 `anchor_token`（清单里没有单独的窗口编号字段，这是我的读法，列入人工决定事项）。规则与名单：`P:smoke/smoke_subset_record.json`；规格文件 `smoke_spec.json`（SHA256 `20fb146a…1f449b`）。子集只在封装中用 `Subset` 构造，不改缓存。

**(3) 运行**：AutoBot（默认学习率 0.00075）、门槛简单模型（1e-3）、无 agent 参照（1e-3）各 A、B、C 三组，共 12 个进程（B 组两个：训练到 epoch 7 末退出；新进程恢复后训练到 epoch 16），全部返回码 0。每组 16 个 epoch、32 步；在 epoch 5、10、15 评估；epoch 10 之后学习率减半；epoch 15 产生第一次平滑选择。驱动与每个训练进程的 PID 记在 `P:logs/pids.csv`。

**代码一致性**

- 启动前冻结：`P:smoke/frozen_code_sha256_before_attempt3.txt`（实现、适配代码与配置、规格、比较与驱动脚本、测试脚本与测试结果的 SHA256）。
- 驱动在第一个进程启动前与最后一个进程结束后各记录一次代码文件 SHA256（`code_sha256_at_launch.txt`、`code_sha256_at_end.txt`），两者相同（`driver.log` 中 `CODE_UNCHANGED_DURING_RUNS`）。
- 每个进程启动时把自己所用文件的 SHA256 写入 `run_meta.json` / `run_meta_resume_e7.json` 的 `code_sha256`；比较脚本核对：每个模型的 A、B（两个进程）、C 所记录的值全部相同。

| 文件 | 各进程启动时记录的 SHA256 |
|---|---|
| `train_wrapper.py` | `cefc483e5c71cacb36bf0190247e2ad6bbe2f03ca85411916b958c5eda3ed53f` |
| `simple_models.py` | `f3c83b69d1e4435b48e75f3e7ab3ae9592ec18615e29e6a040f15b0dcfa3a0b3` |
| `metrics.py` | `e622c84aea17e08a38c57cc2bc7edbcd1a0e0b0b1bdccb641a91474b4b546753` |
| `autobot_optim_compat.py` | `0dbfa2861a057878b097964facc650c741138bd1b0ba0a889b3d9977c3ca9136` |
| `config_used.yaml`（适配配置） | `508ba509ccff1483d88146be06fc0465a812590d54a4b35fd15dddc4027b5d9e` |
| `smoke_spec.json` | `20fb146a0bc01a87141d9c332e480f7b5292c0a9aef52722e895796d211f449b` |
| `compare_runs.py`（比较与选择调用） | `af0485f85d6a2e5b46cfe840eb76b481b069f925bc1ff894b3d04126516152cd` |
| `run_smoke.sh` | `ac0973c1d679f3f86581c6e3bdda053ec4e426978e403d5048cb56d94c69d936` |

**(4) 比较**（实测，`P:smoke/compare/<model>_A_vs_{C,B}.json`；脚本 `compare_runs.py`）

a0. 有限性（先于一致性比较）：两次运行各自的每步损失、每步裁剪前后梯度范数、各 checkpoint 中的参数与优化器状态、每次评估的预测轨迹与模态概率、评估指标——**全部为有限值**，六组比较均如此。

a–c. 逐位比较结果：

| 模型 | A 对 C（训练本身是否逐位确定） | A 对 B（恢复是否完整） |
|---|---|---|
| AutoBot | 逐位相同，差异 0 处 | 逐位相同，差异 0 处 |
| 门槛简单模型 | 逐位相同，差异 0 处 | 逐位相同，差异 0 处 |
| 无 agent 参照 | 逐位相同，差异 0 处 | 逐位相同，差异 0 处 |

比较的是状态内容而不是文件字节，逐项为：每一步的训练损失、裁剪前后梯度范数、学习率与计数（`steps.jsonl`）；每个 epoch 的学习率（步进前后）、调度器计数、参数组超参数、优化器状态设备（`epochs.jsonl`）；评估记录 JSONL 的全部字段；每次评估逐窗口的预测轨迹、模态概率与指标数组；epoch 5、10、15 的 checkpoint 与最终 `last.pt` 中的模型参数、优化器状态、调度器状态、Python / NumPy / torch / CUDA 随机数状态、epoch 与步数、评估历史、次序哈希、学习率；运行元数据中未列为例外的全部字段；选择脚本的结果。张量与数组比较 dtype、形状与原始字节；浮点标量比较 IEEE 位模式。

例外清单（比较前固定，写在脚本的 `EXEMPT` 中，并随每份比较结果存档）：`run_meta.json` 的 `machine_fields`（主机名、进程号、运行目录、启动时刻、命令行）；`resumed_from_epoch` 与 `resume_state`（只存在于恢复进程）；`timing.json` / `timing_resume.json` 的全部字段（耗时、显存峰值）；`*.pt`、`*.npz` 的文件路径、mtime 与文件字节（比较的是其内容）；标准输出日志。没有日志器生成的运行编号（未使用任何 logger）。

按约束，本报告不给出任何验证指标的数值。

**(5) 训练路径功能检查**（实测，取各模型 A 组；三类模型结果相同处合并写）

| 检查 | 结果 |
|---|---|
| a 每步之后参数确有更新 | 32 步全部有更新（三类模型） |
| b 梯度裁剪生效，阈值 5 | 每步记录裁剪前后的全局梯度范数；裁剪后范数均不超过 5；被裁剪的步数：AutoBot 32 / 32、门槛简单模型 30 / 32、无 agent 参照 28 / 32；被裁剪的步裁剪后范数等于 5（容差 1e-3），未被裁剪的步范数不变 |
| c 学习率按日程变化 | 每个 epoch 内学习率唯一；epoch 1–10 为初值（AutoBot 0.00075，简单模型 0.001）；epoch 9 结束步进后仍为初值；epoch 10 结束步进后恰为初值的一半；epoch 11–16 使用减半后的值。与原代码 `MultiStepLR(milestones=[10,20,30,40,50], gamma=0.5)` 按 epoch 步进的语义一致 |
| d 评估时 eval 模式、批大小 1，评估后回到 train 模式 | 三次评估均如此 |
| e 评估不更新参数 | 评估前后全部参数的 SHA256 相同（封装内断言），三次评估均如此 |
| 评估窗口数 | 每次 16 个 |
| 选择脚本 | 各模型选中的 epoch 均为 15（这是 16 个 epoch 内唯一的候选），A、B、C 结果逐位相同 |

版本兼容性适配与恢复状态的核对（PROMPT_ADDENDA.md 第 3 条之 3 (4)）：

| 检查 | 结果 |
|---|---|
| AutoBot 的优化器与调度器 | `torch.optim.adam.Adam`、`torch.optim.lr_scheduler.MultiStepLR`；适配记录：需要适配、触发 1 次构造、收到 `verbose=True`、其余关键字为 gamma 与 milestones、绑定已恢复 |
| 参数组 | AutoBot 1 组、123 个张量、1,483,654 个元素；门槛简单模型 1 组、22 个张量、332,910 个元素；无 agent 参照 1 组、18 个张量、275,438 个元素；各自等于模型全部参数；16 个 epoch 中参数组数不变 |
| epoch 10 的衰减边界 | 见上表 c；三类模型均成立 |
| 恢复后的状态（B 组恢复进程，epoch 7） | 学习率等于初值、调度器 `last_epoch` = 7、步进计数 = 8，与不中断运行在 epoch 7 末的值相同；优化器与调度器的类型、全部默认超参数、milestones、gamma、间隔与频率、参数组大小与启动时相同；四类随机数状态恢复后与 checkpoint 逐位相同；优化器状态张量的设备与不中断运行相同（`exp_avg`、`exp_avg_sq` 在 `cuda:0`，`step` 在 CPU） |
| 数值设置 | 构造模型前与训练开始时两次读取的状态相同：`CUBLAS_WORKSPACE_CONFIG=:4096:8`、float32 matmul 精度 `highest`、确定性算法开启且非 warn_only、TF32 关闭、cudnn benchmark 关闭、种子 20261013。**没有出现确定性算法报错** |

**(6) 显存峰值、耗时与正式训练耗时估算**（实测；RTX 4090；`timing.json`）

| 模型 | 显存峰值（`torch.cuda.max_memory_allocated`） | 不含评估的 epoch 用时中位数（256 个样本，2 步） | 含评估的 epoch 用时中位数（另加 16 个窗口） | 单进程总用时（16 个 epoch，含加载） |
|---|---:|---:|---:|---:|
| AutoBot | 5,929 MiB | 约 1.6 s | 约 2.0 s | 约 30–31 s |
| 门槛简单模型 | 1,364 MiB | 约 1.3 s | 约 1.4 s | 约 24 s |
| 无 agent 参照 | 1,360 MiB | 约 1.2–1.3 s | 约 1.4 s | 约 23–24 s |

估算（外推，不是实测；口径写明）：

- 冒烟中每个训练样本的用时：AutoBot 约 6.3 ms，两个简单模型约 5.0 ms（含从 h5 读取，`num_workers=0`）；每个验证窗口约 0.01–0.02 s。
- 正式训练集的样本数尚未确定（生产尚未完成）。上限是候选窗口总数 10,080；账本时刻已完成的 16 个训练单元合计入选 5,586 个，训练 vehicle-day 共 27 个。
- 按上限 10,080 个样本、100 个 epoch、每 5 个 epoch 评估 218 个窗口：AutoBot 每个 epoch 约 64 s，1 次约 **1.8 小时**；简单模型每个 epoch 约 50 s，每次约 **1.4 小时**，两个模型各 2 个学习率共 4 次约 **5.6 小时**；合计约 **7.4 小时**（串行，单卡）。样本数少于上限时按比例减少。
- 这一外推的不确定之处：冒烟每个 epoch 只有 2 步，固定开销占比与正式训练不同；正式训练读取多个 h5 文件；简单模型的 epoch 数按 100 计，注册规定未在本轮重新核对。

**(7)** 冒烟产生的权重、checkpoint 与日志只留在 `P:smoke/`（三次的目录都保留）。GPU 使用前后记录在 `gpu_before.txt`、`gpu_after.txt`：结束后显存占用 1 MiB，无计算进程。

## 约束执行情况与偏离（如实列出）

| 约束 | 情况 |
|---|---|
| 写入位置 | 48329 只写了 `P:` 与冒烟数据目录 `/root/autodl-tmp/autobot_prepare_v1/cache/`（本轮新建）；52950 只写了 `X:`（52 个文件）；本机只写了 `L:`。**一处例外见下一行** |
| 不修改现有文件 | 运行前后对本轮读取的 48329 现有目录做了清单与 mtime 比对（`P:snapshots/host48329_{pre,post}.tsv`，2,995 条）：文件内容、大小、数量无变化；**有 2 条目录 mtime 变了**——`autobot_cert_v1/repos/UniTraj/.git` 与 `nuplan-devkit/.git`，另 `scenarionet/.git/index` 的 mtime 晚于本轮开始。原因是本轮为核对工作区状态运行了 `git status`，它会刷新 `.git/index` 的状态缓存。三个仓库的 HEAD 未变、工作区无改动、无未跟踪文件（收尾时再次核对；这次核对本身又运行了一次 `git status`）。这是对“不修改任何现有文件”的一处偏离，影响限于 git 索引的缓存信息 |
| conda 环境 | 未改动、未安装任何包：`autobot_v1` 环境目录前后清单 6,847 条逐字节相同（`host48329_env_{pre,post}.tsv`）；环境与仓库目录下没有新生成的 `__pycache__` |
| 52950 只读 | 只做了读取、导出与只读脚本，全部 `nice -n 19`；没有向生产目录写入，没有触碰其进程（收尾时生产主进程 PID 2862 仍在运行） |
| 进程管理 | 48329 上本轮启动并登记了 59 个进程（`P:logs/pids.csv`：三次冒烟的驱动与训练进程、再生成进程），收尾时全部已结束；没有使用 pkill / killall。按 PID 终止过的只有一个：本机的单路上传进程（本机 PID 856），在分段并行上传完成并核对哈希之后终止 |
| GPU | 只用于第 10 项。收尾时显存占用 1 MiB、无计算进程 |
| DB 只读、封存集 | 本轮只读取了 4 个 mini DB 分片（生产脚本以 `mode=ro` 打开，脚本内有允许名单与封存名单断言）；没有读取开发集与封存集的任何 DB |
| 研究结果 | 没有读取任何 SF / WF 的结果、日志指标或 checkpoint；本报告不含冒烟验证指标的数值 |
| 网络 | 只用了已有密钥的 SSH（`BatchMode=yes`），没有在两台服务器之间配置密钥，没有使用密码 |
| rsync | **偏离**：提示词写的是 `rsync -avhP`，本机 Git Bash 没有 rsync，未安装任何东西，改用 `scp -p` 并逐文件核对 SHA256；其中 2 个 DB 分片用了分段并行 `scp` 后拼接 |
| 冒烟数据只读属性 | 拷入后对本轮拷入的 18 个缓存文件及其目录执行了 `chmod -R a-w` |

传输核对汇总（实测，两端 SHA256）：52950 环境与代码导出 14 个文件、24 个入选名单、6 个生产清单与账本文件、第 4 项生产导出 9 个文件、冒烟缓存 18 个文件、4 个 DB 分片——全部相同（记录：`L:relay/verify_52950_final.txt`、`verify_48329_final.txt`、`P:smoke/cache_sha256_48329_before.txt`、`P:item4/db_sha256_48329.txt`、`prod_export_48329.sha256`）。

## 需要人工决定的事项

> 【补充】以下 10 条已由人工逐条决定，原文见“补充”第一节。补充之后新增的待决定事项见“补充”第七节。

1. **显式训练循环代替 `pl.Trainer`**（第 8 项差异 2）。是否接受；或是否要求另做与 `pl.Trainer` 的对照。
2. **训练样本次序的语义**（第 8 项 (3) b、c）。按 train.py 原配置，样本只在加载时按路径各打乱一次、各路径首尾相接、每个 epoch 的 batch 相同。封装照此执行。是否按此进行正式训练。
3. **验证窗口的键用 `anchor_token`**（第 4 项选样、第 10 项验证子集）。清单中没有单独的窗口标识字段，这是我的读法；若应使用别的标识，第 4 项的 2 个验证样本与冒烟验证子集的选取会变。
4. **`PYTHONHASHSEED`**（第 4 项）。ScenarioNet 场景文件的键次序与文件字节依赖它；生产启动器设为 20261013。后续任何重新生成或核对，是否把它列为必须固定的环境项，由人工决定。本轮已核验样本的字段内容在设与不设时都逐位相同。
5. **修订路径下最后一步真值有效位为假**（第 3 项）。按注册写法执行即如此；是否接受这一事实，本报告不作判断、不提改法。
6. **第 4 项比较脚本在看到第一次结果后的两处改动**（补记再生成侧的 `h5_dtypes`；把“键次序不同”与“键集合不同”分开报告）。最终结论不依赖第二处改动；是否认可这一处理。
7. **字段分类表的第一版被替换**（两个 `set` 字段由 g 改 c，发生在任何比较之前）。是否认可。
8. **用 `scp` 代替 `rsync`**，以及 `git status` 刷新了三个仓库的 git 索引（见上表）。是否需要补救。
9. **正式训练命令模板中简单模型的 epoch 数**填的是 100，未对照注册 4.2、4.3 节核实。
10. **依赖清单**中 110 个 pip 包没有落盘的 SHA256（14 个没有来源地址）。是否需要补记。

## 未完成或无法判定的项目

> 【补充】其中“封装的显式循环与 `pl.Trainer` 是否逐位一致”一条已有有限对照的结果，见“补充”第二节。

- 第 4 项：6 个训练名额（新加坡、波士顿、匹兹堡各 2 个）推迟到 autobot_data_check_v1。非拉斯维加斯的训练转换未被本轮核验覆盖。
- 封装的显式循环与 `pl.Trainer` 是否逐位一致：无法判定（没有对照运行）。
- “旧版 torch 中 `verbose` 只用于日志输出”：本环境只有 torch 2.7.1，未核对旧版源码。
- 第 5 项：99 个缺口 recording 的城市，不下载就无法得到（只清点，未下载）。
- 正式训练耗时：只有外推；正式训练集的样本数在生产完成前不确定。
- 往返单元测试在 CPU 上覆盖不到 CUDA 随机数状态与 GPU 设备一致性；这两点由第三次冒烟的恢复进程实测覆盖（见第 9 项 (4)）。
- 第 3 项 (5) 的实测只有 2 个 anchor。

## 其他发现（未展开）

- AutoBot 原生模型在输入没有任何有效折线时，损失计算报 `_LinAlgError`（cholesky）。生产缓存中是否存在这样的样本，本轮没有统计。
- AutoBot 原生模型对 mask 为 0 处的 x、y 不敏感（合成输入上输出逐位不变）。
- AutoBot 有一个不参与梯度的参数张量 `pos_encoder.pe`：优化器的参数组含全部 123 个张量，但只有 122 个会产生优化器状态。
- 生产清单 `FILES.json` 的地图部分包含 3 个运行时生成的文件（一个锁文件、两个栅格缓存），它们不属于地图源数据。
- 生产启动器 `server_bootstrap.py` 里有从环境变量读取口令的逻辑（`TASK_SOURCE_PASSWORD`）；本轮没有运行它，也没有读取或输出任何凭据。
- 本机到 48329 的单个连接上行只有约 0.1 MB/s，多连接并行时总速率随连接数增加。
- 冒烟中 AutoBot 的 32 个训练步全部被梯度裁剪（裁剪前范数都大于 5）。
- 两个简单模型的显存峰值约 1.36 GiB，远大于其参数量对应的大小，主要是输入数据。

## 附件清单

路径前缀 `P:` = 48329 `/root/autodl-tmp/autobot_prep_v1/`；本机 `L:` 下有 `impl/`、`tests/`、`smoke/`（脚本）、`code/`、`compat/` 的副本以及本报告、`PROGRESS.md`、`PROMPT.txt`、`PROMPT_ADDENDA.md`。

| 附件 | 位置 |
|---|---|
| 跨机核验样本的选样记录 | `P:item4/crossmachine_samples.json`（含逐候选检查记录）、`.sha256`、`item4_select.py` |
| 字段分类表 | `P:item4/field_classification.csv`、`.sha256`；被替换的第一版 `field_classification.v1_superseded.*` |
| 比较明细 | `P:item4/comparison_detail.csv`、`comparison_by_field.csv`、`comparison_summary.json`、`comparison_keyorder_detail.json`、`sn_file_sha_comparison.txt`；第一次比较 `v1_comparison_*`、`v2_no_hashseed/`；脚本 `item4_compare.py`、`item4_compare.v1.py`、`patch_item4_compare_v2.py`、`item4_keydiff.py`、`item4_regen.sh` 及其两个旧版 |
| 第 3 项实测 | `P:item3/item3_2_metadata_fields.json`、`item3_5_revised_config_measurement.json` |
| 城市证据表与缺口清单 | `P:item5/recording_city_evidence.csv`、`gap_recordings.csv`、`vehicle_day_city_evidence.csv`、`summary.json` |
| 依赖清单 | `P:item1/dependency_manifest.csv`、`dependency_manifest_summary.json` |
| 参数化脚本的 diff | `P:item1/prepare_mini_param.py`、`prepare_mini_param.diff`、`prepare_mini_param_changes.json` |
| 适配代码（含 SHA256） | `P:item1/adapter/`（`SHA256SUMS.txt`）；版本兼容性适配 `P:impl/autobot_optim_compat.py` |
| 实现代码（含 SHA256） | `P:impl/train_wrapper.py`、`simple_models.py`、`metrics.py`、`autobot_optim_compat.py`；全部 SHA256 见 `P:smoke/frozen_code_sha256_before_attempt3.txt`；历史版本 `train_wrapper.before_compat.py`、`train_wrapper.attempt1.py` |
| 改动差异 | `P:compat/`：`train_wrapper.compat.diff`、`train_wrapper.resume_fix.diff`、`train_wrapper.attempt1_to_final.diff`、`compare_runs.compat.diff`、`compare_runs.attempt2_to_final.diff`、`run_smoke.attempt2_to_final.diff`、`test_all.compat.diff`、`test_all.coverage.diff`、`apply_compat_edit.py` |
| 单元测试结果 | `P:tests/test_results.json`、`test_log.txt`、`test_checkpoint_roundtrip_results.json`、`test_checkpoint_roundtrip_log.txt`；脚本 `test_all.py`、`test_checkpoint_roundtrip.py`；历史版本与结果 `*.before_compat.*`、`*.before_coverage.*` |
| 冒烟比较明细与例外清单 | `P:smoke/compare/*.json`（每份含 `exempt_fields`）；脚本 `compare_runs.py`；子集规则与名单 `smoke_subset_record.json`、`smoke_spec.json`；代码哈希 `code_sha256_at_launch.txt`、`code_sha256_at_end.txt`；缓存前后核对 `cache_sha256_48329_{before,after}.txt`、`cache_listing_{before,after}.tsv`；GPU 记录 `gpu_before.txt`、`gpu_after.txt`；第一、二次冒烟的存档 `runs_attempt1/`、`logs_attempt1/`、`runs_attempt2/`、`logs_attempt2/`、`compare_attempt2/` |
| 命令日志 | `P:logs/commands.log`（各阶段的时间与事件）、`P:logs/pids.csv`（本轮在 48329 启动的全部进程）、`P:logs/running_before.txt`。逐条命令的完整文本在会话记录中，没有另行汇总成文件 |
| 运行前后的文件清单比对 | `P:snapshots/host48329_pre.tsv`、`host48329_post.tsv`、`host48329_env_pre.tsv`、`host48329_env_post.tsv`；比对结果见“约束执行情况与偏离” |

## 补充：训练语义核对、简单模型损失按有效位计算与冒烟重跑（2026-10-13 下午）

依据：补充提示词 `P:PROMPT_FOLLOWUP1.txt`（SHA256 `c630c8f8122ec1d81614c96897a81f20a0576e353bf40212d8170dceea9df963`，逐字节副本）。本节只报告事实。本补充没有启动正式训练，没有改动 autobot_data_check_v1 使用的目录，没有覆盖此前已完成并核对过的任何文件。

**补充的状态一览**

| 项 | 状态 |
|---|---|
| 补充第 1 项 (1)–(3) 原生 sampler 的核对与复现 | 通过：读代码与实测一致，原生为每个 epoch 重新打乱；封装在单卡下精确复现，单元测试通过 |
| 补充第 1 项 (4)(5) 有限的更新与调度核对 | 通过，判定 (5)a：在所测子集与 epoch 范围内，显式循环与原生 Trainer 逐位等价 |
| 补充第 2 项 简单模型损失按未来有效位计算 | 通过：已实现，单元测试 (3)a–d 全部通过；评估断言已加 |
| 补充第 3 项 命令与环境 | 通过：`PYTHONHASHSEED=20261013` 写入全部命令模板并在封装启动时断言；正式训练模板已更新 |
| 补充第 4 项 冒烟重跑 | 通过：三类模型 A 对 C、A 对 B 全部逐位相同；两项次序核对成立 |
| 原第 8 项的新状态 | **通过**（三个条件全部满足，见本节末） |
| 原第 10 项的新状态 | **通过**（以本次冒烟重跑为正式结果；原第三次冒烟标为“被取代”） |

**先说明一件与目录有关的事。** 本补充的全部代码改动都放在新目录里，旧目录一个字节未动：

| 新目录 | 内容 | 对应的旧目录（保持不动） |
|---|---|---|
| `P:impl_v2/` | 修订后的封装与简单模型（正式训练应使用这一版） | `P:impl/`（原第三次冒烟所用版本） |
| `P:tests_v2/` | 修订后的单元测试与结果 | `P:tests/` |
| `P:smoke_v2/` | 冒烟重跑的驱动、比较脚本、运行目录与比较结果 | `P:smoke/`（三次旧冒烟的存档；规格文件与子集名单仍从这里只读取用） |
| `P:fu1/` | 原生 sampler 实测、12 个 epoch 的对照、生成 v2 代码的脚本、差异文件、收尾核对 | — |

这样做的原因：autobot_data_check_v1 正在并行进行，它的目录里有 `impl/` 的副本并按 SHA256 与 48329 上的版本核对；就地改写 `P:impl/` 会让那边的核对对象中途变化。由此产生一件需要知情的事：**autobot_data_check_v1 手里的封装副本是 `impl/` 的旧版**。两版之间，数据集构造、配置组装与基础次序（`order_sha`）的代码逐字相同（差异见 `P:fu1/diffs/train_wrapper.v1_to_v2.diff`），变化在 sampler、损失、断言与记录。

### 一、人工决定（原文）

以下为补充提示词第二节的原文，已追加到 `PROMPT_ADDENDA.md` 第 8 条（追加前的版本保留为 `P:fu1/PROMPT_ADDENDA.before_fu1.md`）。

> 1. 样本次序以原生训练为准。原生训练指 UniTraj train.py 在非 debug 配置下、经 Lightning 2.6.0 实际生效的行为。
>    报告第 8 项写的"DataLoader 没有 shuffle，所以每个 epoch 的 batch 相同"，没有考虑 DDP 下 Lightning 对 sampler 的替换，结论作废，以本补充第三节第 1 项的核对结果为准。此前提出的"全局一次打乱"方案撤回。
> 2. 显式训练循环：按第三节第 1 项 (4)(5) 的有限核对结果决定是否接受。
> 3. 简单模型的回归损失与最佳模态选择改为按未来有效位计算，首选方案与修订方案共用这一实现。
>    首选方案中 ego 的未来 30 帧全部有效，此时结果应与原实现一致。
> 4. PYTHONHASHSEED=20261013 在每个进程启动前设置，转换、再生成、建缓存、训练、评估一律如此。
> 5. 验证窗口用 anchor_token 作键：在数据核查中通过唯一性与窗口映射核验后使用。
> 6. MultiStepLR 的 verbose 局部适配：维持现状。
> 7. 第 4 项比较脚本的两处改动、字段分类表第一版被替换：认可。
> 8. 用 scp 代替 rsync：如实记录。git status 刷新了 .git/index：如实记录；以后核对仓库状态，一律用 git --no-optional-locks status。
> 9. 110 个 pip 包缺 SHA256：如实记录，不补记。把生产环境打包副本的路径与 SHA256 写入依赖清单。
> 10. 唯一修订的监督规则，由人工另行登记，本补充不实现。本补充只需保证简单模型的损失按有效位计算（第 3 条），使修订一旦触发，可以直接沿用。

各条在本补充中的落实：第 1、2、3、4 条见下文第二至五节；第 5、6、7、10 条无需本补充动作；第 8 条——本补充核对仓库状态只用了 `git --no-optional-locks`；第 9 条的后半句（把生产环境打包副本的路径与 SHA256 写入依赖清单）——写成了依赖清单的一份**附加文件**，没有改动已核对过的清单本身，见第七节第 1 条。

### 二、补充第 1 项：原生 sampler 语义的核对与复现 —— 通过

原报告第 8 项中“train.py 的 DataLoader 没有 shuffle，所以每个 epoch 的 batch 相同”的结论**作废**。它只读了 `train.py` 构造 DataLoader 的那一行，没有读 Lightning 在 DDP 下对 sampler 的替换。

**(1) 读代码**（`U:` = `C:repos/UniTraj/unitraj/`；`PL:` = `/root/miniconda3/envs/autobot_v1/lib/python3.9/site-packages/pytorch_lightning/`；`LF:` = 同目录下 `lightning_fabric/`；`T:` = 同目录下 `torch/`）

| 问 | 结论 | 出处 |
|---|---|---|
| a. 非 debug 配置下的 strategy、devices、use_distributed_sampler | `strategy="ddp"`；`devices=cfg.devices`，配置默认值为 `[0]`；`train.py` 没有传 `use_distributed_sampler`，取 Trainer 的默认值 True | `U:train.py:58`、`:53`；`U:configs/config.yaml:6`；`PL:trainer/trainer.py:125` |
| b. 什么条件下替换 sampler，shuffle 如何取值 | 条件：`use_distributed_sampler` 为真、策略属于分布式策略、原 sampler 不是 `DistributedSampler`、数据集不是可迭代式。`DDPStrategy` 无论几张卡都算分布式策略。训练阶段固定以 `shuffle=True` 调用；原 sampler 为 `SequentialSampler` 时，换成 `DistributedSampler(dataset, shuffle=True, seed=…, num_replicas=…, rank=…)`，再用它重建 DataLoader，其余参数保留 | 条件 `PL:trainer/connectors/data_connector.py:169-175`；分布式判定 `PL:trainer/connectors/accelerator_connector.py:554-564`；训练阶段 `is_shuffled = True` 在 `data_connector.py:491`，传入 `:494`；`shuffle` 赋值 `:238`；构造 `:242-243`；调用点 `PL:loops/fit_loop.py:254` |
| c. seed、drop_last、num_replicas 的来源 | seed = 环境变量 `PL_GLOBAL_SEED`，由 `seed_everything` 写入，UniTraj 的 `set_seed` 调用了它，所以等于 `cfg.seed`。`num_replicas = num_nodes × 进程数`，`rank = global_rank`。Lightning 没有传 `drop_last`，取 torch 的默认值 False；DataLoader 自己的 `drop_last=False` 来自 `train.py` | seed：`data_connector.py:239`、`LF:utilities/seed.py:59`、`U:utils/utils.py:42`、`U:train.py:18`；num_replicas 与 rank：`PL:strategies/ddp.py:137-138`；drop_last：`T:utils/data/distributed.py:73`、`U:train.py:43` |
| 次序规则 | 第 e 个 epoch 的次序 = `torch.randperm(n, generator=以 seed + e 播种的独立生成器)`；单卡时不补齐、不抽取 | `T:utils/data/distributed.py:108-112`、`:116-131` |
| d. 何时调用 set_epoch | 每个 epoch 开始前，在 fit 循环的 `on_advance_start` 中，以“已完成的 epoch 数”为参数 | `PL:loops/fit_loop.py:431-441`（调用在 `:441`）；`LF:utilities/data.py:415` |
| e. 单卡与配置默认 devices 是否不同 | 配置默认的 `devices` 就是 `[0]`，即单卡，两种情形是同一种，以上各项没有差别。（若 devices 为 N 张卡：每卡批大小为 `128 // N`，`num_replicas = N`，各 rank 在同一个排列中按 `rank::N` 取样——读代码，`U:train.py:27`、`distributed.py:131`，未实测。） | 同上 |

**(2) 实测**（`P:fu1/probe/native_sampler_probe.json`；脚本 `P:fu1/native_ref.py probe`；48329 单卡；训练步数 0）

按 `train.py` 非 debug 的方式构造 Trainer（`strategy="ddp"`、`accelerator="gpu"`、`devices=[0]`、`gradient_clip_val=5`、`profiler="simple"`），训练集为冒烟训练子集（256 个）。在 Trainer 完成 setup、即将开始训练时取出它实际使用的 DataLoader，然后终止，不训练。

| 量 | 实测值 |
|---|---|
| `train.py` 那一行构造出的 DataLoader（交给 Trainer 之前） | `SequentialSampler`，批大小 128，`drop_last=False` |
| Trainer 实际使用的 sampler 类型 | `torch.utils.data.distributed.DistributedSampler` |
| shuffle / seed / num_replicas / rank / drop_last | True / 20261013 / 1 / 0 / False |
| 样本数 / 每 epoch 步数 / 批大小 / DataLoader 的 drop_last | 256 / 2 / 128 / False |
| 策略、进程组、模型包装 | `DDPStrategy`，world_size 1，`torch.distributed` 已初始化，模型被包进 `DistributedDataParallel` |
| `set_epoch(0)` 的索引序列（前 10 个；SHA256 前 16 位） | 190, 144, 111, 36, 44, 198, 226, 236, 135, 106；`4e8dbc7ed1699b5c` |
| `set_epoch(1)` | 56, 2, 216, 177, 42, 26, 227, 233, 35, 117；`17656dd4f6eaa8db` |
| `set_epoch(2)` | 91, 121, 89, 7, 78, 69, 194, 11, 161, 142；`5ee295c1b3895e19` |
| 三个 epoch 的序列互不相同；每个都是 0…255 的一个排列；epoch 0 不是原次序 | 是 |

完整的三条序列在 JSON 文件中。读代码与实测一致，没有矛盾。

实测所用构造与 `train.py` 的差别（逐条，均不改任何仓库文件）：种子与数值设置用封装的；用认证的 stub 绕过包初始化；训练集是冒烟子集；`logger=False` 代替 WandbLogger；不加 ModelCheckpoint；关闭验证与 sanity check；关闭进度条与模型摘要；加一个记录用的回调；模型类是只用于测试的子类（见 (4)c）。

**(3) 判定与复现**

- 判定：属于 a——**原生为每个 epoch 重新打乱**。不属于 c，没有停下。
- 复现（`P:impl_v2/train_wrapper.py` 的 `make_sampler`、`make_loader`、`epoch_order`）：`DistributedSampler(dataset, num_replicas=1, rank=0, shuffle=True, seed=20261013, drop_last=False)`，取值与 (2) 实测相同；不初始化进程组；每个 epoch 开始前调用 `set_epoch(已完成的 epoch 数)`。数据集构造时各路径的加载打乱保持原样，没有动。
- 这个 sampler 的全部状态就是 epoch 序号：它用自己的生成器，不消耗任何全局随机数（单元测试 t13 实测）。checkpoint 中新增一项 `sampler`，记录 sampler 的固定设置与下一次 `set_epoch` 的参数，恢复时断言。
- 封装每个 epoch 另外断言：实际读到的样本标识序列等于 sampler 给出的次序；并把每个 epoch 的索引序列写入 `order.jsonl`。
- 单元测试（`P:tests_v2/test_followup1.py`，CPU）：
  - t12：封装的 sampler 设置等于实测记录；epoch 0、1、2 的索引序列与 (2) 实测的原生序列**逐位相同**，DataLoader 实际吐出的批次也按这个次序；另与下文 12 个 epoch 原生运行的 12 条序列逐条相同；全程 `torch.distributed` 未初始化。通过。
  - t13：从 epoch 边界恢复——在 epoch 1、7、12 之后各保存一次 checkpoint，另起一个**新的 Python 进程**、新建 DataLoader、只凭 checkpoint 中的 epoch 序号继续，后续各 epoch 的序列与不中断时相同；sampler 取序列前后全局随机数状态逐位不变。通过。
  - 往返测试 `test_checkpoint_roundtrip.py`（三类模型）按新的 sampler 改写：恢复一侧用新建的 DataLoader，恢复后下一个 epoch 的读取次序、再训练一个 epoch 后的全部状态与不中断时逐位相同。通过。

**(4) 有限的更新与调度核对**（AutoBot；`P:fu1/cmp12/`；驱动 `P:fu1/run_native.sh cmp12`；比较脚本 `compare_native.py`，结果 `native_vs_wrapper.json`）

在冒烟训练子集（256 个样本，每 epoch 2 步）上各训练 12 个 epoch，越过 epoch 10 的学习率衰减。两边的种子、数值设置、sampler、优化器设置、批大小相同（比较脚本先核对这些前提，全部相同）。

- a. 原生方式（`native_ref.py train`）：`pl.Trainer(strategy="ddp", devices=[0], accelerator="gpu", gradient_clip_val=5, profiler="simple")`，epoch 级调度器由 Lightning 自己步进；关闭验证与 sanity check，`logger=False`，没有 checkpoint 回调。
- b. 封装：`impl_v2/train_wrapper.py` 的显式循环，原样运行（包括它在 epoch 5、10 的评估），另加只用于测试的开关 `--keep-epoch-states`，把每个 epoch 末的状态多存一份。
- c. 版本兼容适配：原生一侧用只用于测试的子类 `AutoBotEgoCompatForTest`，它的 `configure_optimizers` 以适配方式调用原 `AutoBotEgo.configure_optimizers`，适配只作用于这一次调用（记录：触发 1 次构造，收到 `verbose=True`，调用后绑定已恢复）。fit 期间没有替换任何绑定，没有修改任何仓库源码。
- d. 比较结果（实测）：

| 比较项 | 结果 |
|---|---|
| 每一步的损失（24 步） | **逐位相同**，差异 0 步 |
| 每个 epoch 的学习率（进入 epoch 时与调度器步进后；调度器计数） | **相同**：epoch 1–10 为 0.00075，epoch 10 结束步进后为 0.000375，epoch 11–12 为 0.000375 |
| 每个 epoch 末的参数（12 个 epoch，123 个张量） | **逐位相同**，最大差 0 |
| 每个 epoch 末的优化器状态 | **逐位相同**，最大差 0 |
| 每个 epoch 末的调度器状态 | 相同 |
| 每个 epoch 的读取次序；Lightning 传给 `set_epoch` 的值 | 12 个 epoch 全部相同；原生一侧实测为 0, 1, …, 11，12 条序列互不相同 |
| 每一步裁剪后的梯度范数（附带） | 逐位相同 |
| 两边启动时记录的封装代码 SHA256 | 相同，且等于后来冻结的版本 |

**(5) 判定：a —— 逐位相同，接受显式循环，记为“在所测子集与 epoch 范围内，与原生 Trainer 逐位等价”。**

所测范围，如实写明：只测了 AutoBot；256 个样本；12 个 epoch、24 步；单卡；`num_workers=0`；原生一侧不带验证、不带 logger 与 checkpoint 回调（按补充提示词的要求）。超出这个范围的等价性没有测。

两条附带的事实，不改变上面的判定：

- **CPU 侧的随机数状态两边不同。** 每个 epoch 末，Python 与 CUDA 的生成器状态两边逐位相同，NumPy 与 torch CPU 的生成器状态两边不同。来源（读代码）：Lightning 的 DDP 策略在建立进程组时调用 `reset_seed()`（`PL:strategies/ddp.py:200`；`LF:utilities/seed.py:72-82`），把各生成器重新播种为 `PL_GLOBAL_SEED`；这发生在模型初始化与数据集加载之后，而这两步分别消耗了 torch CPU 与 NumPy 的随机数。封装没有这一步。在所测配置中，训练中用到的随机数（dropout）来自 CUDA 生成器，两边相同，所以结果逐位相同。若训练过程中有任何环节从 NumPy 或 torch CPU 的全局生成器取数，两边就会不同；所测范围内没有出现。
- 为便于人工核对，列出原生路径上的钩子与回调（读代码）：`BaseModel` 覆盖 `training_step`（`U:models/base_model/base_model.py:51-54`，其中调用 `log_info`，`:232-325`，只做日志）、`validation_step`（`:56-60`）、`on_validation_epoch_end`（`:67-83`）；`AutoBotEgo` 覆盖 `forward`（`U:models/autobot/autobot.py:352`）与 `configure_optimizers`（`:386-390`）。`train.py` 传给 Trainer 的回调只有 `ModelCheckpoint`（`U:train.py:32-40`）。对照运行中 `log_info` 在原生一侧照常执行、封装一侧不执行，结果仍逐位相同。

### 三、补充第 2 项：简单模型的损失按未来有效位计算 —— 通过

实现：`P:impl_v2/simple_models.py` 的 `simple_loss`（SHA256 `2838649e984b19422f83dc7edcd547b257ccddb1da19e36883223ba4e63df8b4`；与旧版的差异 `P:fu1/diffs/simple_models.v1_to_v2.diff`）。门槛简单模型与无 agent 参照共用。有效位取 `center_gt_trajs_mask`。

- (1)a 各模态的 ADE = 该样本有效未来步上的欧氏距离之和 ÷ 有效步数；最佳模态按这个 ADE 取最小，完全并列取编号最小者。
- (1)b 回归项 = 最佳模态的这个 ADE；交叉熵不变（以最佳模态为标签）；总损失 = 回归项 + 1.0 × 交叉熵。
- (1)c 一个 batch 内各样本先各自计算，再对样本求均值。
- (2) 没有任何有效未来步的样本，在一切计算之前剔除，不参与损失与最佳模态选择；数量由损失函数返回，封装逐步写入 `steps.jsonl` 的 `excluded_no_valid_future`。整个 batch 都没有有效步时抛出 `RuntimeError`，训练停止。
- 无效步上的真值在任何运算之前先换成 0，所以它取什么值都进不了计算。

单元测试（`P:tests_v2/test_followup1.py`，CPU，合成数据；结果 `test_followup1_results.json`）：

| 要求 | 测试 | 结果 |
|---|---|---|
| (3)a 全部有效时与原实现逐位相同 | t14：原实现取自冻结的 `P:impl/simple_models.py`（断言其 SHA256）。两种模型 × 批大小 1、4、16、128，共 8 个算例 | 损失、对模型输出的梯度、全部参数的梯度**逐位相同**，最大差 0。**在 CPU 上测得**；GPU 上没有做新旧实现的对比（见下方说明） |
| (3)b 任意改动无效步上的真值，损失与梯度逐位不变 | t15：两种模型 × 批大小 4、32 × 5 种改法（乘 1e6 的随机数、+Inf、−Inf、NaN、三者混合），共 20 个算例；改动覆盖真值的全部 4 个通道，并断言只动了无效步 | 损失、最佳模态、对输出的梯度、全部参数的梯度**逐位不变**，且全部有限 |
| (3)c 部分样本没有有效步时，结果等于剔除后的结果 | t16：两种模型 × 4 种组合（8 取 1、8 取 2、32 取 5、5 取 4 个样本没有有效步），共 8 个算例 | 报告的剔除数正确；损失与“从模型输出中去掉这些样本后再算”**逐位相同**；被剔除样本得到的梯度恰为 0；保留样本对输出的梯度按数值相等（见下方说明；`P:fu1/zero_sign_check.json`）。整批都没有有效步时抛出异常（已测） |
| (3)d 有效步截断在第 5、10、15、29 步时与手算值相同 | t17：构造距离为整数倍的预测，使手算值在 float32 下可精确表示；并使“按 30 步平均”与“按有效步平均”选出不同的最佳模态 | 各模态 ADE 与手算值**逐位相同**；最佳模态为手算的模态 0（原实现在同一输入上选模态 1）；回归项恰为 5.0；交叉熵与 float64 手算值之差在 float32 精度内；总损失 = 回归项 + 交叉熵 |

两点说明，如实写出：

- (3)a 只在 CPU 上测。原实现用 `mean`，新实现用“求和再除以有效步数”；两者在 CPU 上逐位相同是实测结果。GPU 上两种写法是否逐位相同，本补充没有测（GPU 只用于第 1 项的核对与冒烟），**无法判定**。这不影响冒烟重跑的结论：冒烟比较的是新实现自身的 A、B、C。
- (3)c 中有两处不是逐位相同，来源都已查明，都不在损失的数值上：一是保留样本对输出的梯度，数值相等，但值为 0 的元素符号位不同（+0 与 −0；单独实测一例：位模式不同的 1,132 个元素两边都是 0，一边全为 +0、另一边全为 −0）——剔除样本时经过一次索引，反向时是“0 加上梯度”，−0 变成了 +0；二是把整个模型放在缩小后的 batch 上重算时，参数梯度的最大差为 3.0e−8（梯度量级 0.1–0.8）——批大小不同，线性层的运算次序不同。损失本身在这两种比较中都逐位相同。

**(4) 评估**：评估指标（第 7 项）没有改。评估代码中加了 `check_eval_future_valid`：每个窗口在前向之前检查，未来有效位不是 30 步全真就抛出 `RuntimeError` 停止（替换了原来的一条裸 `assert`）。单元测试 t18 通过（末步无效、全部无效、形状不对、浮点型掩码四种情形都停止；源码中该检查位于前向之前）。

### 四、补充第 3 项：命令与环境 —— 通过

- (1) 本补充的全部驱动脚本（原生核对、单元测试、冒烟）都在进程启动前导出 `PYTHONHASHSEED=20261013`。封装在导入时断言该环境变量等于 `20261013` 且解释器的哈希随机化标志为 1，不满足即退出；训练开始时再断言一次，并把变量值、标志与一个固定字符串的哈希值写入运行元数据（冒烟全部 12 个训练进程中这三项相同）。单元测试 t19：不设、设为 0、设为 42 时封装在导入处退出；设对时两次启动得到的字符串哈希相同。通过。
- (2) 正式训练命令模板（本轮不执行；epoch 数为 100）。`<SPEC>` 为正式规格文件，`<RUN>` 为尚不存在的输出目录。

```
cd /root/autodl-tmp/autobot_prep_v1/impl_v2
ENV="PYTHONHASHSEED=20261013 CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONDONTWRITEBYTECODE=1 WANDB_MODE=disabled"
PY=/root/miniconda3/envs/autobot_v1/bin/python
# AutoBot，1 次（学习率用原默认值，不接受 --lr）
env $ENV $PY -B train_wrapper.py --model autobot --spec <SPEC> --run-dir <RUN>/autobot --epochs 100
# 门槛简单模型，2 个学习率候选
env $ENV $PY -B train_wrapper.py --model gate    --spec <SPEC> --run-dir <RUN>/gate_lr1e-3    --epochs 100 --lr 0.001
env $ENV $PY -B train_wrapper.py --model gate    --spec <SPEC> --run-dir <RUN>/gate_lr3e-4    --epochs 100 --lr 0.0003
# 无 agent 参照，2 个学习率候选
env $ENV $PY -B train_wrapper.py --model noagent --spec <SPEC> --run-dir <RUN>/noagent_lr1e-3 --epochs 100 --lr 0.001
env $ENV $PY -B train_wrapper.py --model noagent --spec <SPEC> --run-dir <RUN>/noagent_lr3e-4 --epochs 100 --lr 0.0003
# 中断后在 epoch 边界恢复：同一条命令加 --resume
# 训练结束后选择 checkpoint：
env $ENV $PY -B metrics.py <RUN>/<name>/eval_history.jsonl <RUN>/<name>/selection.json
```

与旧模板的差别：目录由 `impl` 改为 `impl_v2`；环境变量多了 `PYTHONHASHSEED=20261013`；选择脚本也带上同一组环境变量。第二个学习率候选 3e−4 沿用旧模板，本补充没有重新对照注册核实这个数值。

### 五、补充第 4 项：冒烟重跑 —— 通过

**各次冒烟的标注（更新）**

| 次 | 目录 | 标注 |
|---|---|---|
| 第一次 | `P:smoke/runs_attempt1/` | 作废：恢复失败 |
| 第二次 | `P:smoke/runs_attempt2/` | 被取代：运行后代码有改动，结果仅供排查 |
| 第三次 | `P:smoke/runs/`、`compare/` | **被取代：sampler 改为与原生训练一致，简单模型损失改为按有效位计算，结果仅供参照** |
| 本次（重跑） | `P:smoke_v2/runs/`、`logs/`、`compare/` | **正式结果** |

**(1) 冻结**：第 1 至第 3 项的代码改动全部完成、21 个单元测试全部通过（`test_all.py` 10 个、往返测试 3 个、`test_followup1.py` 8 个）之后冻结，记录在 `P:smoke_v2/frozen_code_sha256.txt`（冻结时刻 `frozen_at_utc.txt`；冻结脚本先核对三份测试结果全部通过、且测试与 12 个 epoch 对照所用的封装代码就是被冻结的版本）。驱动在启动前核对代码与冻结记录相同，在第一个进程启动前与最后一个进程结束后各记一次 SHA256，两者相同（`CODE_UNCHANGED_DURING_RUNS`）；每个训练进程启动时把所用文件的 SHA256 写入运行元数据，比较脚本核对 A、B（两个进程）、C 全部相同。

| 文件 | SHA256 |
|---|---|
| `impl_v2/train_wrapper.py` | `94e929464fbe0698f2a772747525bf8d13a01633045581299c56cd77a78ae486` |
| `impl_v2/simple_models.py` | `2838649e984b19422f83dc7edcd547b257ccddb1da19e36883223ba4e63df8b4` |
| `impl_v2/metrics.py`（与旧版逐字节相同） | `e622c84aea17e08a38c57cc2bc7edbcd1a0e0b0b1bdccb641a91474b4b546753` |
| `impl_v2/autobot_optim_compat.py`（与旧版逐字节相同） | `0dbfa2861a057878b097964facc650c741138bd1b0ba0a889b3d9977c3ca9136` |
| `item1/adapter/config_used.yaml` | `508ba509ccff1483d88146be06fc0465a812590d54a4b35fd15dddc4027b5d9e` |
| `smoke/smoke_spec.json`（未改） | `20fb146a0bc01a87141d9c332e480f7b5292c0a9aef52722e895796d211f449b` |
| `smoke_v2/compare_runs.py` | `c49f86a5db4867e57d7f511fa049438d419b7c10ff6c7fb7588950ffc5e3d612` |
| `smoke_v2/run_smoke.sh` | `ed74a4f56d1282aa78b7f1bcc980c9e3bae0ba20f397134065322345362f2673` |
| `tests_v2/test_all.py` / `test_checkpoint_roundtrip.py` / `test_followup1.py` | `bdefe192…f8e7659a` / `5cdc5507…f7b48465` / `71c8605f…6b55dc1f` |

**(2) 运行**：按 PROMPT.txt 第 10 项与 PROMPT_ADDENDA.md 的规则，从头重跑 AutoBot（默认学习率 0.00075）、门槛简单模型（1e−3）、无 agent 参照（1e−3）的 A、B、C，共 12 个训练进程，全部返回码 0（2026-10-13 07:21–07:28 UTC，驱动 PID 18616）。冒烟数据、训练子集（256 个）与验证子集（16 个）的选法不变，规格文件就是原来那一份。每组 16 个 epoch、32 步；epoch 5、10、15 评估；B 组训练到 epoch 7 末退出，新进程恢复后训练到 epoch 16。训练子集按第 1 项确定的 sampler 语义读取。

**(3) 比较**（`P:smoke_v2/compare/<model>_A_vs_{C,B}.json`）

先查有限性：每步损失、裁剪前后梯度范数、各 checkpoint 的参数与优化器状态、每次评估的预测与模态概率、评估指标——六组比较全部为有限值。没有出现确定性算法报错。

| 模型 | A 对 C（训练是否逐位确定） | A 对 B（恢复是否完整） |
|---|---|---|
| AutoBot | 逐位相同，差异 0 处 | 逐位相同，差异 0 处 |
| 门槛简单模型 | 逐位相同，差异 0 处 | 逐位相同，差异 0 处 |
| 无 agent 参照 | 逐位相同，差异 0 处 | 逐位相同，差异 0 处 |

比较内容在原有各项之上增加：每个 epoch 的读取次序（`order.jsonl`）、`epochs.jsonl` 中新增的次序哈希与 epoch 末参数、优化器状态哈希、checkpoint 中的 `sampler` 项。例外清单与原来相同。按约束，本报告不给出任何验证指标的数值。

另加的两项核对（每份比较结果的 `order_checks`，六组全部成立）：

| 核对 | 结果 |
|---|---|
| 各 epoch 的读取次序与第 1 项 (2) 的原生序列规则一致 | 封装记录的 sampler 设置等于原生实测记录；传给 `set_epoch` 的值等于已完成的 epoch 数；epoch 0、1、2 的序列等于原生 Trainer 上实测的三条序列；前 12 个 epoch 等于 12 个 epoch 原生运行的 12 条序列；全部 16 个 epoch 等于比较脚本内独立写出的规则 `torch.randperm(n, 以 seed + epoch 播种)`；16 个 epoch 的次序互不相同；每个都是 0…255 的排列 |
| B 组恢复后各 epoch 的读取次序与 A 组相同 | 相同（epoch 8–16，以及全部 16 个 epoch）；恢复所用 checkpoint 的 `sampler` 项与设置一致 |

附带一项（`P:fu1/smokeA_first12_vs_native.json`）：AutoBot 的 A 组前 12 个 epoch，每步损失与每个 epoch 末的参数、优化器状态哈希，与第 1 项 (4) 的原生 Trainer 运行相同。

**训练路径功能检查**（各模型 A 组）

| 检查 | 结果 |
|---|---|
| 每步之后参数确有更新 | 32 步全部有更新（三类模型） |
| 梯度裁剪，阈值 5 | 裁剪后范数均不超过 5；被裁剪步数：AutoBot 32 / 32、门槛简单模型 29 / 32、无 agent 参照 27 / 32；被裁剪的步裁剪后等于 5，未被裁剪的步范数不变 |
| 学习率日程 | epoch 1–10 为初值，epoch 10 结束步进后减半，epoch 11–16 用减半后的值；每个 epoch 内唯一 |
| 评估 | eval 模式、批大小 1、每次 16 个窗口；评估后回到 train 模式；评估不改参数 |
| 选择脚本 | 各模型选中 epoch 15，A、B、C 相同 |
| 恢复后的状态（B 组，epoch 7） | 学习率、调度器计数、参数组与不中断运行在 epoch 7 末相同；四类随机数状态恢复后与 checkpoint 逐位相同；优化器状态张量的设备与不中断运行相同 |
| 没有有效未来步而被剔除的样本数（两个简单模型） | 每一步都是 0 |
| 数值设置与 `PYTHONHASHSEED` | 12 个进程全部相同：`PYTHONHASHSEED=20261013`、`CUBLAS_WORKSPACE_CONFIG=:4096:8`、float32 matmul 精度 `highest`、确定性算法开启且非 warn_only、TF32 关闭 |

**缓存只读**：18 个冒烟缓存文件在重跑前后的 SHA256、大小、mtime 逐字节相同（`P:smoke_v2/cache_sha256_size_mtime_{before,after}.txt`），运行前的 SHA256 与大小等于传输记录。说明：autobot_data_check_v1 此时正在向同一个缓存根目录传入其他单元的文件，所以这次只核对这 18 个文件，没有像上次那样比对整个目录的清单。

**显存与耗时**（实测）：AutoBot 显存峰值 5,929 MiB，不含评估的 epoch 中位数约 1.65 s，单进程约 31 s；门槛简单模型 1,363 MiB、约 1.29 s、约 25 s；无 agent 参照 1,360 MiB、约 1.29 s、约 25 s。与第三次冒烟在同一水平，原报告的正式训练耗时估算（合计约 7.4 小时，外推）不变。

**(4) 失败处理**：本次没有失败，没有修复后重跑的情况。

### 六、原第 8 项与第 10 项的新状态

**第 8 项：通过。** 补充提示词规定的条件逐条如下：

| 条件 | 情况 |
|---|---|
| 补充第 1 项 (3) 判定为接受 | 是：属于 a，封装精确复现，单元测试通过 |
| 补充第 1 项 (5) 判定为接受 | 是：a，逐位相同 |
| 补充第 2、3 项已完成 | 是 |
| 本次冒烟通过 | 是 |

原报告第 8 项“需要人工确认的差异”两条的现状：第 1 条（显式循环代替 `pl.Trainer`）——按人工决定第 2 条，以有限核对的结果接受，记为“在所测子集与 epoch 范围内，与原生 Trainer 逐位等价”；第 2 条（样本次序语义）——原结论作废，封装已改为与原生一致的每 epoch 重新打乱。

修订后封装与 `train.py` 的差异表中，原第 11 行（“DataLoader 不带 shuffle……相同”）更正为：`train.py` 的 DataLoader 经 Lightning 替换后实际使用 `DistributedSampler(shuffle=True, seed=PL_GLOBAL_SEED)`；封装直接构造同样的 sampler（单卡，不建进程组），语义相同。原第 6 行（`strategy="ddp"` 对单 GPU）仍是差异：封装不建进程组、不包 `DistributedDataParallel`，在所测范围内结果逐位相同。

**第 10 项：通过**，以本次冒烟重跑为正式结果。

### 七、未完成或需要人工决定的事项（本补充新增）

1. **人工决定第 9 条后半句的落实方式**：“把生产环境打包副本的路径与 SHA256 写入依赖清单”。本补充把它写成了一份新的附加文件 `P:item1/dependency_manifest_addendum_fu1.json`，没有改写已核对过的 `dependency_manifest.csv` 与摘要（两者 SHA256 未变）。内容：52950 上 `/root/autodl-tmp/autobot_prepare_v1/archive/certified_environment_direct.tar.gz`，SHA256 `7840fd421c83436f1067689f5ba164e00a7fc083152d54b111b224efeed48a02`，3,956,779,664 字节。出处：已导出的 `ENV_EXPECTED.json`；生产启动器在解包前断言了大小与 SHA256（读代码，`server_bootstrap.py:14-29`）；本次只读查看了 52950 上的 `ENVIRONMENT_RECEIPT.json`（内容相同）与该文件的大小（相同）。**这个 SHA256 本次没有重算**，取的是核验记录。是否要并入清单正文，由人工决定。
2. **autobot_data_check_v1 所用的封装副本是旧版**（见本节开头）。它是否需要改用 `impl_v2/`，由人工决定；数据集构造与基础次序的代码两版相同。
3. **原生与封装在 CPU 侧随机数状态上的差别**（Lightning 的 `reset_seed()`，见第二节 (5)）。所测范围内不影响结果；是否需要让封装也在相同时点重新播种，由人工决定，本补充没有改。
4. 新旧损失实现在 GPU 上是否逐位相同：没有测，无法判定（第三节）。
5. 有限核对的范围：只有 AutoBot、256 个样本、12 个 epoch、单卡、不带验证。两个简单模型没有原生 Trainer 可对照（它们不是 Lightning 模块），其显式循环与 AutoBot 用的是同一段代码。

### 八、约束执行情况（本补充）

| 约束 | 情况 |
|---|---|
| 写入位置 | 48329 上只写了 `P:` 下的新目录 `fu1/`、`impl_v2/`、`tests_v2/`、`smoke_v2/`，新文件 `PROMPT_FOLLOWUP1.txt`、`item1/dependency_manifest_addendum_fu1.json` 与 `snapshots/*fu1*`，并追加了 `PROMPT_ADDENDA.md`、`logs/pids.csv`、`logs/commands.log`，更新了 `report.md`、`PROGRESS.md`。52950 没有写入任何东西：只连接了一次，只读查看一个 105 字节的记录文件与一个文件的大小（`nice -n 19`）。本机只写了 `L:` |
| 不覆盖已完成的结果 | `P:` 下 `impl`、`tests`、`smoke`（不含运行目录）、`compat`、`item1`、`item2`、`item3`、`item5` 共 184 个文件，补充前后 SHA256 逐个相同（快照之后在 `item1/` 下新增了上述一份附加文件）；三次旧冒烟的运行目录与 `item4` 共 522 个文件，清单、大小、mtime 相同（`P:snapshots/prep_own_*_fu1_{pre,post}.*`） |
| 不修改现有文件 | 本轮读取的 48329 现有目录清单 2,995 条、`autobot_v1` 环境清单 6,847 条，补充前后逐字节相同（`P:snapshots/host48329_*fu1_{pre,post}.tsv`）。说明：补充开始前的快照与上一次收尾快照相比，三个仓库的 `.git` 目录 mtime 已经不同，这发生在本补充开始之前 |
| 仓库状态 | 只用 `git --no-optional-locks`：三个仓库 HEAD 未变，工作区无改动、无未跟踪文件 |
| conda 环境 | 未改动，未安装任何包；环境与仓库目录、本补充的代码目录下没有生成 `__pycache__` |
| 进程 | 本补充在 48329 上启动并登记了 27 个进程（`P:logs/pids.csv` 中以 `fu1` 或 `smoke_v2` 标注：原生实测 1、12 个 epoch 对照 3、单元测试 3、冒烟驱动 1、训练 12、比较 6、收尾脚本 1），收尾时全部已结束；没有终止过任何进程，没有使用 pkill / killall |
| GPU | 用于第 1 项的原生实测与 12 个 epoch 对照、第 4 项冒烟重跑；每次前后记录 `nvidia-smi`。收尾时显存占用 1 MiB，无计算进程 |
| 研究结果 | 没有读取；报告不含冒烟验证指标的数值 |
| 网络 | 只用已有密钥的 SSH（`BatchMode=yes`）连接 48329；`scp` 传输代码与报告 |
| 与 autobot_data_check_v1 并行 | 没有写它的目录，没有碰它的进程。冒烟期间它在向 `/root/autodl-tmp/autobot_prepare_v1/` 传入缓存；本补充对该目录只读。收尾时数据盘剩余约 9 GB |

### 九、补充的附件

| 附件 | 位置 |
|---|---|
| 补充提示词与人工决定原文 | `P:PROMPT_FOLLOWUP1.txt`；`P:PROMPT_ADDENDA.md` 第 8 条 |
| 原生 sampler 实测 | `P:fu1/probe/native_sampler_probe.json`、`probe.log`、`gpu_{before,after}_probe.txt` |
| 12 个 epoch 对照 | `P:fu1/cmp12/native/`、`wrapper/`（各含 `steps.jsonl`、`epochs.jsonl`、`order.jsonl`、`state_epoch_XXX.pt`）、`native_vs_wrapper.json`、`code_sha256_at_{launch,end}.txt` |
| 脚本 | `P:fu1/native_ref.py`、`compare_native.py`、`run_native.sh`、`make_v2_code.py`、`make_v2_tests.py`、`make_v2_smoke.py`（v2 文件由旧版经逐处字符串替换生成，可复核）、`closing_checks.sh` 与其输出 |
| 代码差异 | `P:fu1/diffs/*.v1_to_v2.diff`（封装、简单模型、两份测试、比较脚本、冒烟驱动） |
| 修订后的实现 | `P:impl_v2/` |
| 单元测试 | `P:tests_v2/`：三份脚本、三份结果 JSON、三份日志、`sha256_after_try1.txt` |
| 冒烟重跑 | `P:smoke_v2/`：`frozen_code_sha256.txt`、`runs/`、`logs/`、`compare/`、`code_sha256_at_{launch,end}.txt`、`cache_sha256_size_mtime_{before,after}.txt`、`gpu_{before,after}.txt` |
| 快照比对 | `P:snapshots/*fu1_{pre,post}*` |
| 依赖清单附加文件（人工决定第 9 条） | `P:item1/dependency_manifest_addendum_fu1.json` |
| 一处说明的直接核对 | `P:fu1/zero_sign_check.json`（脚本 `finish_fu1.py`） |
