# Pilot分层覆盖预检与Gate F只读审计报告

日期：2026-10-22（Asia/Shanghai）  
协议：`TRAINING_STRIDE_AND_BUDGET_ERRATUM_V1_FROZEN_2026-10-22.md`  
协议SHA256：`138a626edde77f2e6b03b4142a4855f3bc0d0f9b933e533defe25640e98b44af`  
结论：分层覆盖`PASS`；Gate F为`UNESTIMABLE_STOP`；未启动转换或pilot。

## 1. 执行边界

本轮只执行：

1. 冻结15-recording pilot与完整train/development登记表的层覆盖预检；
2. 服务器实际ScenarioNet、UniTraj writer/config/schema的只读代码审计；
3. 报告与停止。

未打开任何nuPlan DB，未读取场景内容，未转换，未生成pilot，未创建缓存，未运行模型，未创建CUDA上下文，未修改服务器文件或仓库。

## 2. 服务器安全基线

检查时间：2026-10-22 10:34:02 +08:00。

- GPU：RTX 5090，12,536 MiB / 32,607 MiB，利用率9%。
- GPU计算进程属于其他用户`teacup1117`：
  - PID 1605978，MindDrive Python，约6,046 MiB；
  - PID 1606279，CARLA，约6,239 MiB。
- 本任务未接触上述进程，也未运行GPU检查以外的CUDA操作。
- 主机load average：2.58 / 2.83 / 2.98；vmstat采样iowait为0–1%。
- `/mnt/disk1`：15 TB总量、6.4 TB已用、7.9 TB可用、45%。

## 3. Pilot分层覆盖预检

输入：

- `train_pool_v2_recordings.csv`：SHA256 `ce7d2a1fb5bc6c0a4f7a74d00ef5b7517b9f21d29268b4a678edc533c30f387b`；
- `development_v2_full_recordings.csv`：SHA256 `8998cbaa6b69655307d024c820ae6d3e4d5964a86f582b41f96b290863bac2df`；
- `cache_conversion_pilot_manifest.csv`：SHA256 `01aa312ee62441249b93f7c915db050c8803ae71f216bab4cc3c4465ebe3b645`。

结果：

- `H_full`共有10个`(research_split, city)`层；
- `H_pilot`共有同样10层；
- missing集合为空，extra集合为空；
- 机械断言`H_full = H_pilot`通过。

完整逐层数量见`PILOT_LAYER_COVERAGE_PREFLIGHT_2026-10-22.csv`。本结果只证明recording级层覆盖；H5仍须在Gate C后按正计费`(layer, component)`二次预检。

## 4. 审计对象与版本

- ScenarioNet：官方仓库`https://github.com/metadriverse/ScenarioNet.git`，commit `d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170`，工作树干净。
- UniTraj：官方仓库`https://github.com/vita-epfl/UniTraj.git`，commit `dea7c7447bb5ea68d907ef7e6f50cbcad80e7476`，工作树干净。
- 服务器逻辑CPU为32；原生UniTraj writer使用`os.cpu_count()//2`，因此该机默认生成16个worker H5文件。
- 任务根下`configs/`为空；没有一套已经冻结、可直接代表正式全量转换的执行配置或协议适配writer。

## 5. ScenarioNet writer审计

### 5.1 实际结构

`scenarionet/converter/utils.py`：

- 第222–246行逐scenario构建Python字典并以`pickle.dump`写成独立场景文件；
- 第233–237行把所有场景累计进summary和mapping；
- 第255–256行另写完整summary/mapping pickle；
- 第145–148行按worker生成目录后再merge；
- 第193–197行使用`*_tmp`目录，第258–262行最终重命名worker目录。

`scenarionet/converter/nuplan/utils.py`：

- 场景长度由实际`get_number_of_iterations()`决定；
- tracked object数量随场景变化；
- 每个对象含按场景长度分配的轨迹数组；
- 地图、交通灯和metadata同样是可变payload。

### 5.2 成本模型判断

`bytes/raw_DB_bytes`不能获得`SINGLE_UNIT_APPROVED`：代码没有证明raw DB字节对场景数、agent数、时间长度、地图payload、场景pickle和summary/mapping开销构成合理上界。

至少需要多组件：场景文件数、场景逻辑payload、summary/mapping条目和artifact/file固定开销。因此成本结构结论为`MULTICOMPONENT_REQUIRED`。

### 5.3 发布与上界判断

原生writer没有：

- 由schema和最大元素数推导的pickle文件数学上界；
- 在每次底层写入前生效的硬字节限额；
- recording专属的staging与发布布局；
- 对summary/mapping最终文件的可证明/可强制上界。

worker临时目录重命名不能替代协议要求的recording级发布原子。因此当前ScenarioNet writer为`UNESTIMABLE_STOP`。

## 6. Wayformer与AutoBot H5 writer审计

### 6.1 共用writer

`wayformer_dataset.py`和`autobot_dataset.py`均只继承`BaseDataset`，没有覆盖cache writer。两模型共同使用`base_dataset.py::process_data_chunk`：

- 第65–70行以`os.cpu_count()//2`拆分全体scenario；
- 第114–116行每个worker创建一个持续增长的`<worker>.h5`；
- 第120–141行读取多个scenario，并为每个target建立group和多个dataset；
- 一个worker H5包含多个scenario，正式数据中也会跨recording；
- 第86–87行另写全局`file_list.pkl`。

所有`create_dataset`调用均未指定compression/chunk上界或输出硬限额。

### 6.2 固定与可变部分

模型配置确实固定了重要张量维度：

- Wayformer：`max_num_agents=32`、`max_num_roads=384`、`max_points_per_lane=30`；
- AutoBot：`max_num_agents=15`、`max_num_roads=256`、`max_points_per_lane=20`；
- `past_len=21`、`future_len=60`；agent/map数组在`BaseDataset`中截断并padding。

但单一`bytes/target_count`仍不能直接获批，因为还存在HDF5 file/group/dataset metadata、worker文件固定开销、`file_list.pkl`、scenario/target标识字符串，以及worker内target数变化。至少需要artifact/file、target/group、逻辑字符串/metadata等组件，故为`MULTICOMPONENT_REQUIRED`。

### 6.3 发布与上界判断

当前writer没有：

- recording级H5隔离；
- manifest定义的有界shard；
- HDF5文件的`SCHEMA_PROOF`总上界；
- 覆盖write/flush/close元数据的`WRITER_HARD_LIMIT`；
- recording staging及no-clobber原子发布。

因此Wayformer和AutoBot当前均为`UNESTIMABLE_STOP`。mini中“16个H5文件”的既有事实只反映32核主机上的worker数量，不构成正式分片规则或上界。

## 7. 证据哈希

| 文件 | SHA256 |
|---|---|
| UniTraj `base_dataset.py` | `dbb15c61d89fbf167f6fd229a5b953cf485b6ac91a9e96eec02bf6fe19c91907` |
| UniTraj `common_utils.py` | `f26f3866d4058beea7f5f139db572ca0cfdda748b6950f6ae546852876ff1e7a` |
| UniTraj `wayformer_dataset.py` | `d2bb739f1d9f9a3cb99b9590639816bc785ce0f294eb5e41ab52c192a7a34490` |
| UniTraj `autobot_dataset.py` | `620f04d3a80dbb66d6c17bd49f2ec09a80d3c735a2034c20392e14e7b8084a41` |
| UniTraj `config.yaml` | `d26a1f3fa61130ccc8af1c6e69730dea730ad329347257bc06dc4325cbbb6b2b` |
| UniTraj `wayformer.yaml` | `eecbb0074d3f350124cc1a65ef099a9e240811d51b2cde0ca6538dd49d214392` |
| UniTraj `autobot.yaml` | `df0d98e9554f4d3b0e923e6f021397a6b6c774e47edfef389af3abd074b4ad82` |
| ScenarioNet `converter/utils.py` | `0bf9952b11ea1f0294f851b7dbaccbc6badc47f71d40d57fa4e27cae1350c8f5` |
| ScenarioNet `converter/nuplan/utils.py` | `70a31a49dca460b87e514d072f545e37924fb84319dad19d43026009d9ffe11e` |
| ScenarioNet `common_utils.py` | `e5743911f4ca025e6b8c08bb900a3e5233ee0ac5fa5073c44bc457a38411d3e5` |

## 8. Gate F正式结论

| Writer | 成本模型 | 上界/发布 | Gate F |
|---|---|---|---|
| ScenarioNet nuPlan | `MULTICOMPONENT_REQUIRED` | 无合格`SCHEMA_PROOF`/`WRITER_HARD_LIMIT`；非recording发布 | `UNESTIMABLE_STOP` |
| Wayformer H5 | `MULTICOMPONENT_REQUIRED` | worker H5无界增长且跨recording | `UNESTIMABLE_STOP` |
| AutoBot H5 | `MULTICOMPONENT_REQUIRED` | 与Wayformer共用同一不合格writer | `UNESTIMABLE_STOP` |

Gate F未通过，故不得进入Gate S pilot。

## 9. 进入Gate S前的最小整改

需要另立、审核并冻结一个**协议适配writer设计**，但不需要改模型网络：

1. ScenarioNet改为recording专属staging；场景pickle、summary和mapping都必须有`SCHEMA_PROOF`或写前`WRITER_HARD_LIMIT`；完整recording通过预算复核后原子发布。
2. H5不得再按CPU worker跨recording聚合。改为recording专属、manifest声明的有界shard；固定每shard最大target/group数，并解决HDF5 flush/close元数据上界或硬限额。
3. 冻结Wayformer与AutoBot正式配置，而不是直接使用仓库默认的nuScenes配置。
4. 冻结多组件计费表和字节归属办法；每个产物的组件字节必须闭合到最终物理字节。
5. 为写入超限、flush/close、零target、部分recording失败、no-clobber发布和恢复路径建立CPU合成测试。

这些整改须先在代码审阅层通过Gate F；之后仍需用户另行批准才能运行任何真实数据转换或pilot。

## 10. 停止状态

本轮按协议在`UNESTIMABLE_STOP`停止。服务器无新文件、无新进程、无转换任务、无GPU任务。
