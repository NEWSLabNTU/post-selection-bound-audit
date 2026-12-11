# REPORT_CL179：训练与 dev 评估的 ego 预处理一致性（只读核对）

派发：`PROMPT_CL179_ego_preprocessing_parity.md`（SHA `a10be906…d19907`）。日期 2026-11-14（+08:00）。执行：Claude Code 会话，未用 GPU，未读任何 H5、场景 pkl、标签或真值。

## 1. 一页结论

**对 AutoBot 实际读入的量而言，训练样本与 dev 评估样本的 ego 预处理代码路径相同：甲档 7 项中 6 项判"一致"，1 项（槽位排序）判"代码一致，但两台 CPU 上并列元素的顺序不同"；没有发现语义上的不一致。**

两条链都是：nuPlan DB → `anchor_81_adapter.build_converted_anchor`（96e58bc6）→ ScenarioNet `convert_nuplan_scenario`（utils.py 70a31a49）＋后向差分适配器（d1f1f2fb）→ H5 写入入口 `run_full_autobot_h5.py`（e7f999e0）＋E 写入器（74afc0e0，`CONFIG` 固定）＋原生 `base_dataset` 加插入式 provenance 副本 → 同一份 `autobot.py`（ab3e1f1e）的输入组装。

**唯一的代码差异**是 dev 基础文件第 1015 行：`and k != data['sdc_id']`（CL133 豁免）。训练 20 个源 H5 用 8eb457b6，dev 用 651d3030；这一行之外，两者都等于原生 c190bd89 加上 `# CL61-PROVENANCE` 插入行。

| 甲档项 | 判定 | 说明 |
|---|---|---|
| 1 锚点帧与坐标原点 | **一致** | 81 帧窗口，第 20 帧为锚点（转换器强制检查）；`past_len=21` 使 `current_time_index=20`；原点取中心对象在第 20 帧的 xyz |
| 2 旋转用的航向 | **一致** | 场景 `state.heading` 来自同一份 ScenarioNet 转换器（ego 取 `state.waypoint.heading`）。所有部署副本中，适配器只覆盖速度，不改航向。H5 取中心对象第 20 帧的航向做旋转（残留项见 §4-1） |
| 3 历史与未来的帧数与对齐 | **一致** | 21/60 帧，`starting_frame=0`，`trajectory_sample_interval=1`。CONFIG 由 W 固定，入口还会检查它与读取配置是否相等 |
| 4 有效位掩码（含豁免的副作用） | **一致** | 历史掩码同一代码。`future_mask[-1]=0` 的副作用对训练中的每个中心对象、对 dev 全部 2,915 个 ego 都会执行（方案 A），所以第 80 帧的有效位同样被清零。该位只影响未来字段（损失与评分），**不进入 AutoBot 的输入** |
| 5 `masked_attributes` | **一致** | 两边都是 `['z_axis','size']`（同一个 W.CONFIG） |
| 6 槽位填充与排序规则 | **代码一致；顺序随机器不同** | 规则相同：15 个槽位，按第 20 帧距离 argsort，无效的置 1e10，不足补零。但 dev H5 在 241（AVX2）上构建，训练 H5 在 243（AVX-512）上构建，`np.argsort` 选用的内核不同，`map_polylines` 中距离并列的多段线顺序会不同。CL133 实测：在新旧两份 dev H5（同一份数据分别在 241 和 243 上构建）之间，33,678 条记录中有 403 条、13,767 个位置出现这种差异，多段线集合、掩码、中心都相同。AutoBot 对道路按段独立编码，再以段为 key 做注意力，位置编码只加在时间轴上，所以输出**在数学上不受这种置换影响**，只可能有浮点求和顺序造成的差。**这个数值差没有实测**，见 §4-2 |
| 7 H5 → 模型入口 | **一致** | 训练：重排后的 `h5_trainorder`（逐 dataset 字节 SHA 与源 H5 相等，20/20 通过）→ `AutoBotDataset.__getitem__` 读出原值 → `collate_fn` 堆叠 → `AutoBotEgo.forward` 的组装。dev：`cl131.cache_build` 把新 dev H5 的 S0 字段原样存入缓存（并经 T1 与原生重算逐位对照）→ `LabelFreeAutoBot.assemble`，逐行与 `forward` 第 355–366 行的操作相同 → `_forward` |

**需要和"预处理一致"分开写的一点：样本口径不同，但处理方式相同。** 训练的中心对象都经过 `trajectory_filter`，`moving_distance < 2 m` 的车辆（包括 ego）不会成为训练中心。dev 有 783/2,915（26.9%）个 ego 窗口属于这一类，是靠 CL133 豁免才进来的。它们走的是同一条原生路径：CL133 夹具 T3 显示，豁免后的输出与"该 ego 正常通过过滤"时逐元素相同。所以这是分布差异，不是预处理差异。论文可以写"预处理一致"，但不能据此说"训练覆盖了 dev 的全部运动状态"。

**数值量化：** 甲档没有语义差异需要量化。唯一的机器相关差异（第 6 项）理论上不改变 AutoBot 输出，数值影响待测（§4-2）。

## 2. 逐项证据表

文件代号（SHA-256 为本次实算或服务器实读）：

| 代号 | 文件 | SHA |
|---|---|---|
| A | [base_dataset.py（原生）](<D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py>) | `c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3` |
| Bd | [base_dataset_provenance_cl133.py（dev 基础）](<D:/Codex/2026-10-23/task-5/cl133_dev_to_241_and_783/tools/base_dataset_provenance_cl133.py>) | `651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7` |
| Bt | 训练基础 `base_dataset_provenance.py`（本机无单独副本；Bd 第 1015 行还原即得，见 [B1_EXEMPTION.diff](<D:/Codex/2026-10-23/task-5/cl133_dev_to_241_and_783/B1_EXEMPTION.diff>)） | `8eb457b6c74432e0a992d125aae9375d0746180d1aaba9bca5834ae65d3427b6` |
| R | [run_full_autobot_h5.py](<D:/Codex/2026-10-23/task-5/cl133_dev_to_241_and_783/deploy/code/run_full_autobot_h5.py>) | `e7f999e01b81b05f3f9ed730a1b226de112078fe29493c7157bdab6b36f23e0f` |
| W | [run_dynamic_autobot_sample.py（E 写入器）](<D:/Codex/2026-10-23/task-5/task_D_batch6_index_gate_native_v0_6/package/E/run_dynamic_autobot_sample.py>) | `74afc0e0ab19a556c31a64ed2f104ad7385ad2f24884650aa6542d7e48779e9c` |
| G | [anchor_81_adapter.py](<D:/Codex/NewsLab RTX5090/数据集/research_execution_2026-10-23/task_C/code/anchor_81_adapter.py>) | `96e58bc6dfe763e1cc7248b102b98a2611af11a254264979bab3958139b60076` |
| F | [anchor_backward_velocity_adapter.py](<D:/Codex/NewsLab RTX5090/数据集/research_execution_2026-10-23/task_C/code/anchor_backward_velocity_adapter.py>) | `d1f1f2fb269384ff6dd8eec9b7f577f984f62192f5cb98ea663c61f103b3d7b7` |
| Hd | [production_entry.py（dev 转换，task_C）](<D:/Codex/NewsLab RTX5090/数据集/research_execution_2026-10-23/task_C/code/production_entry.py>) | `550cc8e04d627ceba7c83a1890421a7f3253fcaa342da9d2057679868637bfae` |
| Ht | [production_entry.py（v0.27 / C v1.9）](<D:/Codex/NewsLab RTX5090/数据集/research_execution_2026-10-23/task_C_v1_9/code/production_entry.py>)、[production_entry.py（C v1.10.3）](<D:/Codex/NewsLab RTX5090/数据集/research_execution_2026-10-23/task_C_v1_10_3/code/production_entry.py>)、[recording_worker.py](<D:/Codex/NewsLab RTX5090/数据集/research_execution_2026-10-23/task_C_v1_10_3/code/recording_worker.py>) | `754519197da9…f9e4`、`996550b50c77…`、`6ad9acfce1bb…eae4a` |
| S | [ScenarioNet nuplan/utils.py（241 副本，取自 243）](<D:/Codex/2026-10-23/task-5/cl179_ego_preprocessing_parity/evidence/scenarionet_nuplan_utils_241copy.py>) | `70a31a49dca460b87e514d072f545e37924fb84319dad19d43026009d9ffe11e` |
| M | [autobot.py](<D:/Codex/2026-10-23/task-5/readonly_consumer_binding_20261026/originals/project/unitraj/models/autobot/autobot.py>) | `ab3e1f1ef9b6859536c90eb6d817a854dd25780f3cc9b27f86cf0c22cb24a431` |
| T | [train_entry.py rev11](<D:/Codex/2026-10-23/task-5/cl117_port_entry/rev11/src/train_entry.py>)、[entry_samples.py](<D:/Codex/2026-10-23/task-5/cl117_port_entry/rev11/src/entry_samples.py>) | `a93c6010…71592`、`3b6f8a8b…788cd`（与种子 2 payload 的绑定一致） |
| K | [cache_build.py](<D:/Codex/2026-10-23/task-5/cl131_post_seed2_tools/tools/cl131/cache_build.py>)、[model_adapter.py](<D:/Codex/2026-10-23/task-5/cl131_post_seed2_tools/tools/cl131/model_adapter.py>) | `b3d4303c…5aa3`（= CL135 部署值）、`24348af8…c6ccddd` |
| V | [verify_repack.py](<D:/Codex/2026-10-23/task-5/cl104_repack/verify_repack.py>) | `9a38222f…0e6f12` |
| L | [种子 2 job_payload](<D:/Codex/2026-10-23/task-5/cl128_seed2_launch_241/formal_241_corun/out/formal-s20261007-v1/job_payload.00000000_04_00.0.json>) | `56daae53…693e` |

服务器读取（全部经 `ssh_log.py`，BatchMode，只读，服务器上未写任何文件）：
- **#168（241）**：读 S。
- **#169（243）**：读三类小文件：
  - dev 转换代码目录的 SHA；
  - ScenarioNet/MetaDrive/UniTraj 仓库的 `git log -1`；
  - 20 个训练源 H5 目录中各自的 `writer_identity.json`，以及 19 份 `conversion_binding.json` 和 2 份 `production_manifest.json`，只读出键和 SHA。
- **#170（243）**：`code/` 下各转换代码副本的 SHA。
- 原始输出见 `evidence/`。243 端一律 `nice -n 19 ionice -c2 -n7`，没有读 H5、场景、训练输出目录，也没有碰任何进程。

### 2.1 四个未闭合环节（派发"背景"1–4）

| 环节 | 训练路径 | dev 评估路径 | 判定 |
|---|---|---|---|
| ① 速度调用链 | 部署目录 `task_D_continuation_v0_27/C`（入口 75451919）、`task_D_batch6_recovery_v0_5/C`（入口 996550b5）中的 G、F 均为 96e58bc6/d1f1f2fb（#170）。调用链：入口（Ht v1.9:113 / v1.10.3:117）→ G:57 `build_converted_anchor` → G:66、G:97 `convert_nuplan_scenario`（F）→ F:36–39 先调 ScenarioNet 原版，再调 F:8–33 后向差分，覆盖 ego 速度 | dev 转换配置绑定入口 550cc8e0（[dev_conversion.actual.json](<D:/Codex/NewsLab RTX5090/数据集/research_execution_2026-10-23/task_D/config/dev_conversion.actual.json>) `bindings.scheduler_entrypoint_sha256`）。243 上该目录 `task_C_cross_stage_ledger_v1_0` 中的 G、F 也是 96e58bc6/d1f1f2fb（#169）。Hd:111 调 G，G 调 F，与训练相同 | **乙档**。批次 0002–0020 一致；批次 0001 见 §4-3 |
| ② 场景航向来源 | S:365–369 ego `heading = state.waypoint.heading`；S:356 其他对象 `obj_state.center.heading`；S:459 写入 `state.heading`。F 只改 `state["velocity"]` 和 metadata（F:26–32）；G 不改状态（G:97–104） | 同一个 S（243 上只有一个 ScenarioNet 可编辑安装，`repos/ScenarioNet` HEAD `d4acdb5f`，提交于 2026-03-09；utils.py mtime 2026-10-16 16:59，早于 dev 转换 2026-10-23 和所有训练转换；#169）。CL133 验收 3：783 条 dev 记录的中心航向 = `tracks[sdc_id]` 第 20 帧的航向 | **一致**（nuPlan devkit 本身的残留见 §4-1） |
| ③ 最终 H5 写入配置 | 20 个训练源 H5 的 `writer_identity.json` 全部为 entry e7f999e0 / writer 74afc0e0 / provenance base 8eb457b6（#169，SHA 均为 `2dd76c49…`）。这 20 个就是 L 中训练读的 20 个根 | 新 dev H5：R e7f999e0、W 74afc0e0、Bd 651d3030（[plan_cl133_b1.json](<D:/Codex/2026-10-23/task-5/cl133_dev_to_241_and_783/deploy/plan_cl133_b1.json>)，CL133 构建回执）。读取配置 c99862 两边相同；R:222 要求它等于 W.CONFIG（W:40–48）；R:75–76 要求原生 base 为 c190bd89 | **一致**（唯一差异是 Bd:1015 的豁免） |
| ④ H5 → 模型接线 | T `load_autobot_route` 返回 `AutoBotDataset`（rev11 第 173、184 行）→ A:502–512 `__getitem__` 原样读出 group → A:472–493 `collate_fn` 用 `np.stack` 堆叠 → entry_samples:184–186 → M:352–366 组装 xy＋mask → `_forward`。数据是 `h5_trainorder` 重排副本（L 的 `h5_dir`）：V 的 root 模式逐 dataset 比较字节 SHA、dtype、shape，20/20 `verify_passed=true`（CL106 read_05） | K `cache_build`：S0 = H5 的 `obj_trajs/obj_trajs_mask/obj_trajs_pos/obj_trajs_last_pos` 加地图字段原样存入（cache_build:228–231）；先经 T1 与原生重算逐位对照（:195–196），不一致的窗口不入缓存（:221–223）。K `model_adapter.assemble`（:34–43）与 M:355–366 操作相同、顺序相同，然后只调 `_forward`，不读真值 | **一致** |

CL133 已核过的 SHA 覆盖了哪些项：R e7f999e0、Bt 8eb457b6、E 包 7 个文件覆盖环节③（dev 侧）和环节④中"写入"一半，不覆盖①、②。①、②由本次 #169/#170 加上本机读到的 G/F/Hd/Ht/S 补齐；③的训练侧由 #169 的 20 份 `writer_identity.json` 补齐。

### 2.2 甲档逐项

| 甲档项 | 训练路径（文件:行号） | dev 路径（文件:行号） | 判定 |
|---|---|---|---|
| 锚点帧/原点 | G:83–94（81 帧，第 20 帧 = 登记锚点）；A:160–188 取 `[0, 81)`；A:315 `current_time_index = past_len-1 = 20`；A:667 中心状态取第 20 帧；A:691–698 减中心 xyz | 同一 G（#169 SHA）；Bd 与 A 在这些行相同（diff 只有插入行和第 1015 行） | 一致 |
| 航向 | S:365–369、S:459；A:180 读 `state.heading`；A:546–547、A:693–698 用中心第 20 帧航向旋转；A:715–722 地图同样旋转 | 同上 | 一致 |
| 帧数/对齐 | W:40–48 `past_len 21, future_len 60, starting_frame 0, interval 1`；A:364–365 历史/未来切分 | 同一 W（R:222 检查配置相等） | 一致 |
| 有效位掩码 | 历史：A:601 `valid_past_mask`，掩码来自 `state.valid`（S:458 ego 每帧为 1）。副作用：A:1017–1018 `future_mask[-1]=0` 写回共享数组 | Bd:1024–1025 相同；Bd:1015 豁免后，ego 照样走到这两行（方案 A）。CL133 §3.1：非 ego 记录的差异恰为预期的 14,670 个位置 | 一致；第 80 帧位只在未来字段里 |
| masked_attributes | W:44 `['z_axis','size']`；A:423–428 | 同一 W | 一致 |
| 槽位填充/排序 | A:620–634：第 20 帧距离，无效置 1e10，argsort 取前 15，不足补零；地图 A:787–792 | 相同代码；dev 在 241 上构建。CL133 §5：403 条记录的 `map_polylines` 并列顺序不同 | 代码一致，顺序随机器不同 |
| H5 → 模型 | 见环节④ | 见环节④ | 一致 |

## 3. 乙档记录（AutoBot 不读，写进缓存，以后 Wayformer 会用到）

| 量 | 训练 | dev | 记录 |
|---|---|---|---|
| ego 速度 | F:17–26：后向差分，真实时间戳 dt∈[0.05, 0.15] s，首帧复制第 1 帧，覆盖 ScenarioNet 的前向差分（S:467–469，固定 /0.1） | 同一 F（dev 转换目录 #169） | 批次 0002–0020 与 dev 相同；批次 0001 见 §4-3 |
| 非 ego 速度 | S:357 nuPlan `obj_state.velocity` | 同 | 同一代码 |
| 加速度 | A:567–570：相邻帧速度差除以固定 0.1 s，首帧复制次帧 | 同 | 同一代码。注意：固定 dt 与 F 的真实 dt 不一致，两边一样 |
| 航向 sin/cos | A:563–565 | 同 | 同一代码；`masked_attributes` 没有屏蔽 velocity/acceleration/heading（A:429–434 未触发） |
| 进入模型的列 | M:362–365 只取 `[..., :2]` 加 mask | K:39–42 同 | 以上各列 AutoBot 都不读 |

另外记录：`recording_worker.py`（6ad9acfc，batch6 恢复目录）第 30 行直接导入 ScenarioNet 原版 `convert_nuplan_scenario`。读过代码后确认，这只是 `load_sdk()` 里的预导入；实际转换走第 77 行 `converter.convert_scenarios` → G → F，没有绕过适配器。

## 4. 仍无法确定的项及闭合所需

1. **nuPlan devkit 本身的一致性**（影响航向的最上游）。ego 航向取 devkit 的 `state.waypoint.heading`。devkit 装在环境的 site-packages 中，不在 `repos/` 下，本次没有对它求 SHA。各次转换是否用同一个解释器，转换回执也没有记录（`dev.stdout.log` 只有提交回执）。
   - 闭合办法：在 243 上对 `unitraj_cu128` 环境中 nuplan 包的相关文件（`nuplan_scenario.py`、`ego_state.py` 等）各取一次 SHA 和 mtime，确认都早于 2026-10-23；或者找到转换任务启动时记录的解释器路径。
   - 风险判断：低。同一台机器，ScenarioNet/MetaDrive 的提交和 mtime 都早于全部转换。
2. **第 6 项的数值影响没有实测。** 理论上 AutoBot 对道路段的置换不变（M:79–102 按段编码；M:276 的位置编码只加在时间轴上），但浮点求和顺序可能造成微小差别。CL133 §11-7 安排的"403 条记录在新、旧 dev H5 上做 S0 输出对照"，本机没有找到执行记录。
   - 闭合办法：对 `MAP_TIE_ORDER_403_RECORDS.csv` 中的记录，用同一 ckpt、同一精度，在新、旧两份 dev H5 上各跑一次 S0 前向，比较轨迹最大差和 Top-1。这需要 GPU，等种子 1 结束后在 241 上做。注意：新增的 783 条 ego 记录在旧 H5 里没有对应记录，这个办法覆盖不到它们。
3. **训练批次 0001 的场景转换入口没有绑定。** 它的运行目录是 `task_D_train_s02_batch_0001_v0_7_attempt2`，没有 `conversion_binding.json`。`production_manifest.json` 写着 `velocity: backward_difference_actual_sdk_timestamps_v3`，但元数据不算证据。243 上 `code/` 下所有含 G 的副本，G/F 都是 96e58bc6/d1f1f2fb（#170），但没有回执说明批次 0001 用的是哪一个目录；候选入口 f5da443d 本机没有源码。
   - 这一项只影响乙档速度：航向不经过 G/F，甲档不受影响。
   - 闭合办法：读批次 0001 转换任务的启动回执或 launch 记录，确认代码目录。
4. 批次 0002–0005 对应 `task_D_continuation_v0_27/C`、0006–0020 对应 `task_D_batch6_recovery_v0_5/C`，是**按目录名对应**的，没有读到逐批的运行回执。但所有候选目录里 G/F 完全相同，所以不影响结论。
5. 范围外：评估时的 matmul 精度（CL131 测得 highest 与 medium 之间 S0 最大差 0.15 m）和训练时的数值精度，属于模型数值设置，不是预处理，本次没有核对。

## 5. 约束遵守与文件位置

- 全程只读。服务器上没有新建、修改或删除文件；核对脚本和原始输出都只放在本机 `T5\cl179_ego_preprocessing_parity\`：`scripts\`（3 个脚本）、`evidence\`（3 份输出加 S 的副本）。
- 没有读任何 H5、场景 pkl、dev/confirmation 的真值或标签；confirmation 和 sealed 都没有读，也没有列。
- 243：只读了上面列出的小文件，没有扫描大目录，没有动任何进程。没有向已存在的终端发送输入。没有用 GPU。
- `writer_identity.json` 是 H5 目录旁 249 B 的写入器身份 sidecar，不是 H5 或样本。读它是为了闭合环节③；如果审查方认为这超出"代码与配置"的范围，请指出。
