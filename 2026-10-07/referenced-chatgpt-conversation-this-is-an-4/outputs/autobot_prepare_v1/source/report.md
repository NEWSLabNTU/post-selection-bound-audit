# AutoBot 执行前认证（autobot_cert_v1）

本轮只做训练前的准备与认证：没有训练、没有反向传播、没有读取任何研究结果、没有下载任何数据集文件。只报告事实，不修改注册内容，不提出新的实验方案。每条结论标注“读代码”或“实测”及出处；路径前缀 `A:` 指 `/root/autodl-tmp/autobot_cert_v1/`，`S:` 指 `/root/autodl-tmp/`。

## 需要先看的要点

1. **认证结论：通过。** 7 个判据项在 32 个认证窗口（全部为开发集）上全部满足，无一例外。依赖 mini DB 的子项因 mini 不在服务器上而跳过（见第 6 点），不计入结论。
2. **磁盘不够放下训练所需的转换结果（实测 + 推算）。** 按实测，训练集 8,865 个 anchor 需要 ScenarioNet 输出约 26.0 GB、UniTraj 缓存约 6.0 GB；加上验证集和质量集上限，生成物合计约 **34.2 GB**。数据盘现余 23 GB，系统盘现余 22 GB。这还没有算 mini 原始 DB（服务器上没有，官方压缩包 8.55 GB）和质量集分片。只推算，未实施。
3. **两处与执行约束有出入，需要您知情：**
   - **conda 的共享包缓存被改动了。** `conda create` 在默认位置建环境时，更新了 `/root/miniconda3/pkgs/` 下的缓存文件（部分既有缓存包被重新下载、`urls.txt` 追加），并在 `/root/.conda/environments.txt` 追加了一行、在 `envs/` 下留了一个 `.conda_envs_dir_test` 空文件。这是 conda 建环境的固有行为；base、confirmation、skillformer 三个环境的包清单前后逐行相同。
   - **软件包来源不全是“经 AutoDL 代理”。** 这台机器上 pip 自带的下载被限速到约 0.3 MB/s，经代理访问官方 PyTorch 索引的大文件会中途卡死。实际做法是：torch、torchvision 两个安装包从阿里云的 pytorch-wheels 镜像下载，并与**官方索引页公布的 SHA256 逐一核对相同**后才安装；其余包从机器预先配置的阿里云 PyPI 镜像取（大包用 curl，按索引给出的 SHA256 校验）。全局 pip/conda 配置未改动。全部访问记录在 `A:network_access.log`。
4. **冻结名单已生成**：mini 划分为验证 8、训练 27 个 vehicle-day，各城市数量与要求一致；训练 anchor 转换前共 **8,865** 个。质量集候选次序覆盖 283 个 vehicle-day、1,020 个 recording、10,008 个分片，与全量复算总数一致，没有无法归城市的条目。
5. **`import unitraj.models` 和 `import unitraj.datasets` 在新环境里会失败**（缺 `natten`，未安装）。MTR 的 CUDA 扩展缺失只打印提示、不报错。本轮在自己的脚本里用命名空间占位绕过这两个包的 `__init__`，直接导入 AutoBot 与数据集基类；没有改任何仓库源码。
6. **mini 不在服务器上**：没有传输。因此 mini 认证窗口（第 3、4 项和磁盘测量用的 10 个 anchor）未做；训练 anchor 的数量来自此前本机审计的计数，逐个 anchor 的时间表本轮无法生成。
7. 现有项目与数据目录运行前后的文件清单逐行相同，唯一差异是 AutoDL 面板自己的监控库 `.autodl/autopanel.monitor.db`（系统进程写入，与本轮无关）。GPU 只用于第 7、9 项，已释放。

## 第 0 步：预检结果（实测）

| 项 | 结果 | 出处 |
|---|---|---|
| 新目录 | 运行前不存在，本次新建 | 预检命令 |
| 系统盘 `/` | 共 30 GB；预检时已用 418 MB、剩余 30 GB；本轮结束时已用 8.6 GB、剩余 22 GB | `A:precheck/system_before.txt` |
| 数据盘 `/root/autodl-tmp` | 共 50 GB；预检时已用 27 GB、剩余 24 GB；结束时已用 28 GB、剩余 23 GB | 同上 |
| 数据盘占用最大的目录 | `envs/skillformer` 6.6 GB；`data_expansion_audit_v1/new_data` 5.6 GB；`wf_risk_cd_gpu_v3/inputs` 3.7 GB；`selector_listwise_v1` 2.1 GB；`selector_selection_conditioned_v1` 2.0 GB；`selector_risk_veto_v1` 1.7 GB；`data_size_learning_curve_v1` 1.0 GB（完整列表到第二层） | `A:precheck/du_level2.txt` |
| conda 默认环境目录 | `/root/miniconda3/envs`，在系统盘；剩余 30 GB ≥ 15 GB，未触发停止条件 | `conda config --show envs_dirs` |
| 现有环境 | base（`/root/miniconda3`）、skillformer（`S:envs/skillformer`）；`S:envs/confirmation` 是指向 skillformer 的符号链接；另有一个 venv `S:selector_listwise_v1/env` | `conda env list`、`ls -la` |
| mini 是否在服务器上 | **不在**。环境变量 `NUPLAN_DATA_ROOT`、`NUPLAN_MAPS_ROOT` 未设置；服务器上除开发与封存目录外没有其他 nuPlan DB；官方 mini 名单 64 个 DB 存在 0 个 | `find` 结果 |
| 地图 | `S:wf_risk_cd_gpu_v3/inputs/maps/`（含 `nuplan-maps-v1.0.json`），所在 `inputs` 目录共 3.7 GB | `find`、`du` |
| 现有环境包清单基准 | base、confirmation、skillformer 各导出 `conda list --export` 与 `pip freeze`；venv 导出 `pip freeze` | `A:env_lists/before_*` |
| 当前运行的任务 | 只有系统服务（supervisord、autopanel、tensorboard、jupyter、proxy）；GPU 占用 1 MiB、无计算进程 | `A:precheck/system_before.txt` |

## 第 1 步：环境与版本

| 项 | 事实 |
|---|---|
| 环境 | `autobot_v1`，路径 `/root/miniconda3/envs/autobot_v1`，Python 3.9.25；同名环境此前不存在；大小 7.0 GB |
| 代码 | 用 `git clone`（本地路径）从 `S:autobot_readonly_v1/repos/` 复制到 `A:repos/`，三个仓库的 HEAD 与指定完整哈希相同、工作区无改动：UniTraj `dea7c7447bb5ea68d907ef7e6f50cbcad80e7476`；ScenarioNet `d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170`；nuplan-devkit `e9241677997dd86bfc0bcd44817ab04fe631405b` |
| 引入方式 | 新环境 site-packages 下的 `autobot_cert_v1.pth`，写入三个仓库根目录。没有执行 `setup.py`、`pip install -e` 或任何会编译 MTR CUDA 扩展的命令；nuplan-devkit 自带的 requirements 版本钉没有套用 |
| 主要版本 | torch 2.7.1+cu118（与现有环境相同）、torchvision 0.22.1+cu118、numpy 2.0.2、pytorch-lightning 2.6.0、hydra-core 1.3.7、omegaconf 2.3.1、h5py 3.14.0、**metadrive-simulator 0.4.3**、geopandas 0.14.4（< 1.0）、shapely 2.0.7、Panda3D 1.10.13、gymnasium 1.1.1、wandb 0.26.1（运行时设 `WANDB_MODE=disabled`） |
| 额外安装（导入链需要） | pytest（nuplan-devkit 导入）、torch-geometric（UniTraj `SMART_dataset` 导入）、tensorboard、ray、pyinstrument（ScenarioNet 的 nuPlan 转换模块经 devkit 导入） |
| 未安装 | `natten`（需编译）、`av2`。二者在 UniTraj 的 requirements 里，但 AutoBot 路径不需要 |
| `pip check` | “No broken requirements found.” |
| 包清单存档 | `A:env_lists/autobot_v1_pip_freeze.txt`（172 行）、`autobot_v1_conda_export.txt`。freeze 中部分包显示为 `@ file:///…/wheels/…`，因为它们从本目录的临时 wheels 目录离线安装；该临时目录（3.1 GB）安装后已删除 |

**导入测试（实测，`A:logs_import_tests.txt`、`logs_import_tests_round2.txt`）**

- 第一轮暴露三个问题：timm 带进来的 PyPI 默认版 torchvision 与 cu118 的 torch 不匹配（`operator torchvision::nms does not exist`）；缺 `torch_geometric`；缺 `pytest`。换成 cu118 版 torchvision 并补装后解决。
- 第二轮：`import unitraj.models` 时，MTR 扩展缺失的实际行为是打印 “Cannot import knn_cuda for MTR…”“Cannot import attention_cuda for MTR…”，**被捕获、不报错**；随后在导入其他模型时因 `No module named 'natten'` 抛出 `ModuleNotFoundError`，**未被捕获**，整个包导入失败。`import unitraj.datasets` 同样因 `natten` 失败。
- 处理方式：在 `A:cert_autobot.py::stub_package` 里把 `unitraj.models`、`unitraj.datasets` 注册为只带路径的占位包，跳过它们的 `__init__`，再导入 `unitraj.models.autobot.autobot.AutoBotEgo`、`unitraj.datasets.base_dataset.BaseDataset`、`autobot_dataset.AutoBotDataset`，均成功。仓库源码未改。
- `scenarionet.converter.nuplan.utils`、`NuPlanScenario` 导入成功。

**安装过程（实测，`A:logs_install_env_attempt*.txt`、`install_env*.sh`）**：共 6 次尝试。第 1 次经代理从官方 PyTorch 索引下载，在 664 MB 的 cudnn 包上卡死；第 2–4 次发现 pip 自身下载被限速（约 0.3 MB/s，同一地址用 curl 约 8 MB/s）；第 5 次改为 curl 取包并校验 SHA256 后离线安装，成功；第 6 次补装匹配的 torchvision 等。中途终止的都是本轮自己启动的 pip 进程。

## 第 2 步：冻结名单摘要

脚本 `A:frozen_lists.py`；哈希为 SHA-256，输入 `"<盐值>|<对象名>"`，按十六进制摘要升序。

| 文件 | SHA256 |
|---|---|
| `A:frozen_lists/mini_split.csv` | `0f17dad0e68b91c13d8741ffa94f257c381552822d454eb5c32b6b1ef1f488f2` |
| `A:frozen_lists/mini_split.json` | `bf18ed5d07cc327bc6e267f9dbf16367f63aea549d5af2949288f423d2660d7e` |
| `A:frozen_lists/quality_order.csv` | `4461ff819dc569e39c275e284a94233f58f2d83f49f0f6ce7a10454aee334e1c` |
| `A:frozen_lists/quality_order.json` | `18332772b13904ac567c1799c999523986eb50465d38dab40b5a37d98a0ad4f1` |

**mini 划分（盐值 `autobot-mini-split-v1`）**

- 对象：35 个 vehicle-day。两个来源一致：`S:neighbor_split_audit_v1/local_part/item2_mini_vehicle_days.csv` 中的 52 个 recording 与官方 mini 名单相同，vehicle-day 集合相同（脚本断言）。
- 结果与要求一致：las_vegas 24 中 5 个、us-ma-boston 4 中 1 个、us-pa-pittsburgh-hazelwood 4 中 1 个、sg-one-north 3 中 1 个；验证 8、训练 27。
- 验证 vehicle-day：`2021.06.09|38`、`2021.06.07|26`、`2021.06.09|26`、`2021.06.09|12`、`2021.06.08|38`（las_vegas）；`2021.10.11|50`（sg-one-north）；`2021.08.09|28`（us-ma-boston）；`2021.08.17|08`（us-pa-pittsburgh-hazelwood）。
- 训练名单中按哈希次序的第一个 vehicle-day：`2021.10.06|52`。

| 城市 | 训练 vehicle-day | 2 秒网格容量 | 每日上限 500 之后 | 触发上限的 vehicle-day |
|---|---:|---:|---:|---:|
| las_vegas | 19 | 8,210 | 6,995 | 6 |
| sg-one-north | 2 | 372 | 372 | 0 |
| us-ma-boston | 3 | 823 | 823 | 0 |
| us-pa-pittsburgh-hazelwood | 3 | 675 | 675 | 0 |
| 合计 | 27 | 10,080 | **8,865** | 6 |

这是转换前的数量，转换失败会再减少。容量数字取自此前本机审计的按登记规则估计值；mini DB 不在服务器上，本轮无法生成逐个 anchor 的时间表（即“按真实时间均匀取第 floor((i+0.5)·n/500) 个”的具体下标）。

**质量集候选次序（盐值 `autobot-quality-v1`）**

- 来源：`S:time_source_audit_v1/` 的复算输出只有总数、没有逐条名单。按任务要求，用同一脚本（`inputs/catalog_full/original_count_script.py`）的同一套判定表达式、在同一批输入上重新生成名单；总数核对一致：已编目 1,649 个 recording，剩余 **1,020 个 recording、283 个 vehicle-day**（脚本断言与 `CATALOG_RECOUNT.json` 相等）。
- 城市归属：位于城市归档（train_boston、train_pittsburgh、train_singapore、train_vegas_1–6）的按归档确定；只出现在 val/test 的，用同一车辆在城市归档中的归属推断。**没有无法推断的条目。**

| 城市 | vehicle-day | 其中按归档确定 / 按车辆推断 | recording | DB 分片 |
|---|---:|---|---:|---:|
| boston | 29 | 25 / 4 | 144 | 1,042 |
| pittsburgh | 26 | 22 / 4 | 108 | 887 |
| singapore | 52 | 46 / 6 | 260 | 1,829 |
| vegas | 176 | 164 / 12 | 508 | 6,250 |
| 合计 | 283 | 257 / 26 | 1,020 | 10,008 |

每个城市内 vehicle-day、每个 vehicle-day 内 recording、每个 recording 内分片的次序都在 `quality_order.csv` 中（含各级哈希值、所在归档、字节数）。只输出次序表，没有下载。

## 第 3 步：认证结果

**认证窗口集（32 个，全部来自开发集的 4 个 recording / 4 个 DB）**：time_source_audit_v1 的 5 个固定窗口，加上 `plan.json` 窗口队列中每个城市第一个 recording 的全部窗口。5 个固定窗口都属于这 4 个 recording，所以并集为 32 个。逐个窗口及入选原因见 `A:cert/windows_sfwf_frames.json` 的 `selection` 字段。

| 城市 | recording | 窗口数 | 其中固定窗口 |
|---|---|---:|---|
| boston | `2021.08.18.18.46.28_veh-40` | 8 | `3285c1bf04195cc1__0` |
| pittsburgh | `2021.08.20.12.28.52_veh-42` | 16 | `9fedc129f8675562__0` |
| singapore | `2021.08.18.06.04.33_veh-51` | 4 | `7d02362bc76f51bf__0` |
| vegas_1 | `2021.05.14.16.27.17_veh-35` | 4 | `07fb53c4aac6568d__0`、`1b18a03f3d6b5161__0` |

mini 认证窗口：未做（mini 不在服务器上）。

**场景构造与配置（实测 + 读代码）**

- 每个 anchor 自建 `NuPlanScenario`：初始 lidar_pc 取 SF/WF 管线历史帧中最早的一帧（anchor 前 2.0 秒），`ScenarioExtractionInfo('unknown', 5.1, 0.0, 0.5)`，再调用 `convert_nuplan_scenario(scenario, 'v1.1')`（`A:cert_autobot.py::phase_cpu`）。得到的场景帧数为 51 或 52，间隔 0.1 秒。
- UniTraj 配置：`past_len 21、future_len 30、only_train_on_ego True、remove_outliers False`，其余取该 commit 的默认值。与默认值的差异存档在 `A:cert/config_diff.json`，完整配置在 `config_used.yaml`。差异项还包括运行所需的 `use_cache False、overwrite_cache True、load_num_workers 0、debug True` 及数据与缓存路径。
- 自定义集合注入：`CustomSetDataset`（`cert_autobot.py::make_dataset_classes`），是 `AutoBotDataset` 的子类；其 `get_agent_data` 是原函数体的逐字副本，只把 Top-K 那一行换成选择钩子（生成的代码存为 `A:cert/generated_get_agent_data_custom.py`，脚本断言该行恰好出现一次）。
- SF/WF 的帧 token、时间戳由现有环境中的管线调用读取（`A:sfwf_frames.py`，在现有环境运行，未安装或改动任何东西）。
- AutoBot：随机初始化，种子 20261013，参数量 1,483,654，只做前向。

### 认证结果总表

| # | 项目 | 类型 | 结果 | 证据 |
|---:|---|---|---|---|
| 1 | 时间对应 | 判据 | **满足**。32/32 个窗口：第 20 帧的 token 与时间戳等于 anchor；历史 20 帧、评分 30 帧（+0.1 至 +3.0 s）的 token 与时间戳和 SF/WF 管线逐帧相同；帧间隔 99.885–100.093 ms | 实测，`A:cert/cert_windows.csv` 列 `frame20_is_anchor`、`history_*_equal`、`scoring_*_equal`、`frames_0_50_all_equal` |
| 2 | 恒等测试 | 判据 | **满足**。32/32：自定义集合取原生 Top-14 时，记录中的全部字段与原流程逐元素完全相等；另核对了“逐字副本在原生模式下”也与原流程完全相等（32/32） | 实测，列 `identity_custom_equals_original`、`copied_body_native_equals_original` |
| 3 | 磁盘与内存一致 | 判据 | **满足**。32/32：ScenarioNet 写盘 → UniTraj 缓存（h5）→ 读取的记录，与内存组装的记录逐元素完全相等；dataloader 批次中送入模型的 5 个张量与缓存记录相等（32/32） | 实测，列 `disk_equals_memory`；`counts_cpu.json` 的 `dataloader_items_checked` |
| 4 | 场景计数 | 判据 | **满足**。anchor 32 → 场景构建 32 → 内存转换 32 → UniTraj 内存记录 32 → 写盘文件 32 → dataset_summary 32 → 缓存记录 32 → dataloader 批次 32；无差额 | 实测，`A:cert/counts_cpu.json` 的 `counts` |
| 5 | 配置生效 | 判据 | **满足**。`remove_outliers=False` 下，最终 mask 与 `get_agent_data` 返回的 mask 相同（32/32）。在内存中改动未来时刻的交通灯状态（共 2,867 个状态，12 个窗口有交通灯）、ScenarioNet 的 ego 速度字段、route 标志（共 23,042 个）后，送入模型的张量逐位不变（32/32） | 实测，列 `remove_outliers_false_mask_unchanged`、`perturb_model_inputs_bitwise_equal` |
| 6 | 分片首尾 | 判据 | **满足**。32 个窗口都没有触发前补零，ego 在 51 帧上全部有效。最靠近分片起点的窗口 `3285c1bf04195cc1__0`：场景首帧就是分片首帧（距离 0.0 s），52 帧。最靠近分片终点的窗口 `3336440ce4b35f53__0`：最后一个评分帧距分片末尾 4.95 s，51 帧。两者的 51 帧 token 与时间戳逐帧核对相同 | 实测，列 `front_padding_triggered`、`ego_valid_frames_0_50`；`cert_summary.json` 的 `nearest_shard_*` |
| 7 | 确定性 | 判据 | **满足**。eval、批大小 1，重复前向 3 次：轨迹坐标最大差 0（≤ 1e-5 m）；模态概率最大绝对差 0（≤ 1e-6）；Top-1 编号 32/32 相同。**仅记录**：批大小 8 与批大小 1 之间，轨迹最大差 1.9e-6 m、概率最大差 8.9e-8、Top-1 切换 0 次 | 实测，`A:cert/cert_forward.csv`、`counts_gpu.json` |
| 8 | 候选包含关系 | 描述 | 32/32 个窗口上，SF 与 WF 的 `tokens` 都是 UniTraj 候选（过去至少一帧有效的非 ego 对象）的子集。合计：SF/WF 各 637 个 token，UniTraj 候选 1,141 个，多出 504 个，其中 226 个是静态物体（类型码 0），278 个是三类动态对象但不在 SF/WF 候选池中。原生 Top-14 的 425 个邻居槽位中，287 个在 SF/WF 候选池内 | 实测，`cert_windows.csv` 的 `ut_*`、`SF_*`、`UT_not_in_*`、`top14_in_*` 列 |
| 9 | 槽位次序 | 描述 | 评估与预处理始终保持原生名次的槽位顺序。把第 1–14 槽按固定排列打乱后：轨迹最大差 2.0e-6 m，概率最大差 7.5e-8，Top-1 改变 0 次。**在所测输入和权重上，差异未超容差** | 实测，`cert_forward.csv` 的 `shuffle_*` 列 |
| 10 | 候选数上限与并列 | 描述 | ScenarioNet 转换没有候选数上限（`converter/nuplan/utils.py:391-478` 收录场景各帧出现的全部对象）；UniTraj 预处理除 `max_num_agents`（15，含目标）外没有上限（`base_dataset.py:535-648`）。排序是 `np.argsort(object_dist_to_center, axis=-1)`，NumPy 默认的不稳定排序，没有并列键。32 个窗口上候选间距离并列 0 处，截断处并列 0 处 | 读代码 + 实测（列 `distance_ties_among_candidates`、`tie_at_cutoff`） |
| 11 | 静态与短历史候选 | 描述 | 原生 Top-14 中：静态物体共 81 个（25 个窗口含有）；有效帧少于 2 的候选共 8 个（7 个窗口含有）。与 time_source_audit_v1 第 5 项在相同 32 个窗口上的逐窗口计数比对：候选数、静态数、短历史数 **32/32 全部相同** | 实测，`A:cert/check11_comparison.csv` |
| 12 | ego 参考点 | 描述 | 车体中心与后轴之间的距离在 32 个窗口上为 1.461 m（最小 1.4609999996，最大 1.4610000004），即固定的纵向偏移 | 实测，列 `ego_center_to_rear_axle_m` |

**对各项的补充说明（事实）**

- 第 5 项：模型前向读取的是 `obj_trajs[..., :2]`、`obj_trajs_mask`、`track_index_to_predict`、`map_polylines[..., :2]`、`map_polylines_mask`（`unitraj/models/autobot/autobot.py` 的 `forward`）。“送入模型的张量逐位不变”按这 5 个量核对。改动 ego 速度字段后，记录里的 `obj_trajs`（速度、加速度列）、`obj_trajs_future_state`、`center_gt_trajs`、`center_gt_trajs_src`、`center_objects_world`、`trajectory_type` 发生了变化；这些变化都在速度相关的列上：补充核对（`A:check5_supplement.py`、`A:cert/check5_supplement.json`，32/32）显示，损失用到的真值位置 `center_gt_trajs[..., :2]`、`center_gt_trajs_mask`、`center_gt_final_valid_idx` 逐位不变，`obj_trajs[..., :2]` 逐位不变，发生变化的是 `center_gt_trajs` 与 `obj_trajs` 的其余列。
- 第 7、9 项的前向设置：`eval()`、`inference_mode`、`torch.use_deterministic_algorithms(True)`、TF32 关闭、`CUBLAS_WORKSPACE_CONFIG=:4096:8`、float32 矩阵乘法精度为 torch 默认值。GPU 峰值显存 147 MiB。
- 第 8 项：278 个“动态但不在 SF/WF 候选池”的对象没有逐个判定原因。按读代码，可能的原因是 SF/WF 要求 2 秒历史基本完整、且有 100 条上限，而 UniTraj 只要求过去至少一帧有效。
- 第 9 项：打乱时对 14 个邻居槽位整体排列，包含补位槽；3 个窗口的真实槽位不足 15 个。
- Top-14 中当前帧无效的候选共 18 个：候选不足时，当前帧无效的对象（距离记为 1e10）会被排在末尾选入（`base_dataset.py` 的 Top-K 段，读代码 + 实测列 `top14_not_valid_at_current`）。
- ScenarioNet 给场景的 ID 是初始 lidar token（anchor 前 2.0 秒那一帧），不是 anchor 的 token；本轮用映射表对应回窗口。

## 第 4 步：磁盘、时间与收尾

**实测（32 个场景，`A:cert/counts_cpu.json`、`cert_summary.json`）**

| 量 | 数值 |
|---|---|
| ScenarioNet 输出（每场景 pkl） | 最小 1.74 MB、中位 2.50 MB、均值 2.93 MB、最大 4.78 MB；含汇总文件后每场景 2.93 MB |
| UniTraj 缓存（h5） | 每场景 0.68 MB |
| 单场景转换耗时（内存，`convert_nuplan_scenario`） | 最小 0.35 s、中位 0.45 s、均值 0.87 s、最大 3.89 s（较大值出现在每个城市首次加载地图时） |
| ScenarioNet 写盘（单 worker，含再次转换） | 0.55 s / 场景 |
| UniTraj 建缓存（4 进程） | 0.11 s / 场景 |
| 本轮认证输出总量 | 约 0.65 GB（其中仓库副本 304 MB、文件清单快照约 190 MB、转换与缓存约 116 MB），未超过 3 GB |

**推算（只推算，未实施）**

| 对象 | 场景数 | ScenarioNet 输出 | UniTraj 缓存 | 转换（单进程，按中位耗时） | 写盘（单 worker） | 建缓存（4 进程） |
|---|---:|---:|---:|---:|---:|---:|
| 训练集 | 8,865 | 26.0 GB | 6.0 GB | 约 1.1 小时 | 约 1.3 小时 | 约 0.3 小时 |
| 验证集（估算） | 218（上界 240） | 0.64 GB | 0.15 GB | 约 2 分钟 | 约 2 分钟 | < 1 分钟 |
| 质量集上限（20 个分片 × 每分片 20 窗口） | 400 | 1.17 GB | 0.27 GB | 约 3 分钟 | 约 4 分钟 | < 1 分钟 |
| 合计 | 9,483 | 27.8 GB | 6.4 GB | | | |

- 验证集窗口数的估算方式：8 个验证 vehicle-day 共 12 个 recording，按开发集窗口规则（15 秒网格、每 recording 最多 20 个）用各 recording 的时长估算，得 218 个；上界是 12 × 20 = 240。mini DB 不在服务器上，这个数没有用真实时间戳核实。
- 质量集按开发集的平均每分片 12.43 个窗口估算则约 248 个场景（0.73 GB + 0.17 GB）。
- **与剩余空间对照**：生成物合计约 34.2 GB，数据盘剩余 23 GB、系统盘剩余 22 GB，**单独任何一块盘都放不下**。另外还需要原始 DB：mini 的官方压缩包 8.55 GB（解压后大小在服务器上没有数据）；质量集 20 个分片按次序表中分片平均大小估算约 2.9 GB（分片大小差异很大，单个最大 3.6 GB）。
- 若只保留 UniTraj 缓存而不保留 ScenarioNet 输出，训练集约需 6.0 GB；但建缓存时需要 ScenarioNet 输出同时在盘上。这是对上表数字的直接算术，不是方案。

**收尾核对（实测）**

- 现有环境包清单：base、confirmation、skillformer 的 `conda list --export` 与 `pip freeze`，以及 `selector_listwise_v1/env` 的 `pip freeze`，前后逐行**完全相同**（`A:env_lists/compare.txt`）。
- 文件清单比对（`A:snapshots/compare.txt`）：`/root/autodl-tmp` 下除本目录与封存目录外共 601,643 个条目，前后唯一的差异是 `.autodl/autopanel.monitor.db` 及其所在目录的修改时间（AutoDL 面板的监控数据库）。地图目录、开发 DB、各项目目录无变化。
- conda 根目录的差异：新增 `envs/autobot_v1`、`envs/.conda_envs_dir_test`；`pkgs/` 共享缓存有更新；`/root/.conda/environments.txt` 追加一行。`~/.bashrc`、`~/.condarc`、全局 pip 配置的大小与哈希未变。没有运行 `conda init`。
- GPU：前向前后占用均为 1 MiB，无计算进程（`A:precheck/gpu_before_forward.txt`、`gpu_after_forward.txt`）。
- DB 访问：只打开了 4 个开发 DB，全部只读（`mode=ro`），脚本内同时断言 allow-list（80 个开发 recording 且位于 `ordinary_development/`）与 deny-list（20 个封存 recording）。封存目录未列出、未打开。
- 未读取研究结果：没有打开 gains.npz、学习曲线与分解输出、selector 分数、训练日志或 SF/WF checkpoint；`complete.json` 只取 `tokens`。

## 未完成或无法判定的项目

| 项目 | 状态 | 原因 |
|---|---|---|
| mini 认证窗口（第 3、4 项与磁盘测量用的 10 个 anchor） | 未做 | mini 不在服务器上，按任务要求不传输 |
| 训练集逐个 anchor 的时间表与每日 500 上限的具体下标 | 未生成 | 同上；只给出了数量 |
| 验证集窗口数 | 估算值 | 没有 mini 的真实时间戳，按 recording 时长估算 |
| mini 解压后的磁盘占用 | 无法判定 | 服务器上没有 mini 文件，官方目录文件只记录了压缩包大小 |
| 第 8 项中 278 个动态对象不在 SF/WF 候选池的逐个原因 | 未逐个判定 | 需要读取位置与逐帧有效位做归因，本轮只做了包含关系与类型计数 |
| `natten`、`av2` | 未安装 | 需要编译或体量较大，AutoBot 路径不需要；因此 `import unitraj.models` 无法直接成功 |
| 不加空值适配器时 devkit 能否读取这些 DB | 未测试 | 本轮沿用了现有管线对 `LidarPc.from_db_row` 的进程内替换（`data.py:54-57` 的同一写法），没有测试去掉它的情形 |
| 在 mini 城市地图上的转换耗时与输出大小 | 未测 | 实测只覆盖 4 个开发 recording |

## 其他发现（未展开）

- `remove_outliers` 键在该 commit 的配置文件里不存在，本轮在配置中显式加入 `False`。
- UniTraj 的 `train.py`、`evaluation.py` 在导入时把 float32 矩阵乘法精度设为 `'medium'`；本轮没有导入这两个入口脚本，前向用的是 torch 默认精度。正式训练或评估若走入口脚本，数值设置会与本轮不同。
- UniTraj 的数据加载会在当前工作目录下创建 `tmp/` 并按 `os.cpu_count()//2` 启动进程；本轮把工作目录设在 `A:work/`，并在进程内把 `os.cpu_count` 的返回值限制为 8。
- `conda create` 会改动共享的包缓存目录（见要点 3）。
- 这台机器上 pip 的下载速度与 curl 相差一个数量级以上；经代理访问官方 PyTorch 索引的大文件会卡死。
- 3 个窗口的可用槽位不足 15 个，Top-14 中出现当前帧无效的候选。
- freeze 清单里的 `@ file:///…/wheels/…` 路径指向已删除的临时目录，不能直接用该清单重装；实际下载的文件名与 SHA256 在 `A:env_lists/curl_fetched_wheels.json`。

## 输出文件

- `report.md`（本文件）
- 冻结名单：`frozen_lists/`（`mini_split.csv/.json`、`quality_order.csv/.json`、`SUMMARY.json`、`files_read_step2.csv`）
- 配置差异：`cert/config_diff.json`、`cert/config_used.yaml`
- 包清单：`env_lists/`（现有环境前后各一份及 `compare.txt`；新环境的 `pip freeze` 与 `conda list --export`；`curl_fetched_wheels.json`）
- 检查明细：`cert/windows_sfwf_frames.json`、`cert/cert_windows.csv`、`cert/cert_forward.csv`、`cert/check11_comparison.csv`、`cert/counts_cpu.json`、`cert/counts_gpu.json`、`cert/cert_summary.json`、`cert/generated_get_agent_data_custom.py`
- 脚本：`frozen_lists.py`、`sfwf_frames.py`、`cert_autobot.py`、`finalize.py`、`fetch_wheels.py`、`install_env*.sh`、`snapshot.sh`
- 日志：`logs_*.txt`、`network_access.log`
- 文件清单比对：`snapshots/`（前后清单与 `compare.txt`）
- 读取文件清单：`files_read.csv`
- 预检：`precheck/`
- 工作产物：`work/`（32 个场景的 ScenarioNet 输出与 UniTraj 缓存，用于第 3 项与磁盘测量）；`repos/`（三个仓库的本地副本）
