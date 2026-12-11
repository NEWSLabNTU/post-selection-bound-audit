# CL829 WOMD 241 只导入实测与候选环境例外交付

Tier 1 - 环境来源或例外绑错会削弱 5090 验收的可解释性。保留前台记录、精确环境条目和主机改道证据 [C01][C02][C03][C04][N01]。
Action: none

## 只导入实测

241 首条命令为 nvidia-smi。改道后的第 5249 号 SSH 请求于 12:35:32–12:35:43（台北时间）前台执行，退出码 0，stderr 为空。使用 CL870 venv，核对 16 份原 CL829 入口源码，以实际 load_runtime 加载 MTR 模型、数据集和运行依赖，并补齐原环境审计关注模块。两份原有 sm_120 扩展均按 CL870 构建摘要核对后加载。没有导入错误，CUDA 可见设备已屏蔽，torch CUDA 未初始化，采集前后没有本次进程的 GPU 记录。未打开训练 H5 或加载检查点，未执行模型、算子或训练 [C03][C04][C05][C06][N01]。

主机 newslab-server-241，驱动 610.57.04，两张 RTX 5090，计算能力 12.0，MIG 查询均为 N/A。首测显存为 GPU 0 已用 2,855/32,607 MiB，GPU 1 已用 8,234/32,607 MiB；探针记录两卡 UUID、PCI 和实际占用。任务输出盘可用 2,862,226,345,984 B。按负责人本轮补充，有计算进程时以指定卡的实时剩余显存是否满足该次实际需求为准。本次只导入未选定 MTR 卡的 UUID，后续仍须核对资源分配并保留另一张给 CL417 第二对 [C01][C02][C05][C07][N01]。

来源目录 /home/thsxw/cl722_supp06_20261129/products 已核规范路径和 100 份结项元数据，共 486,991 行；训练成员仍引用原接受的 486,484 个共用物理身份及冻结次序。本轮目录元数据只用于定位，后续训练入口还需将既有 WOMD 路径规则从旧 NAS 源重绑到 241 本地已认证产物，另落实跨物理主机的检查点副本 [C01][C02][C05][C12][N01]。

## 环境差异

| 范围 | 旧绑定和 241 实测 | 用途与限界 |
|---|---|---|
| 解释器与搜索路径 | 118 Python 3.10.12／GCC 11.4.0；241 CL870 venv 实际指向 conda-forge Python 3.10.22／GCC 14.4.0，加载唯一 runtime_read_only.pth，指向现有 cu128 基础 purelib、MetaDrive 和 ScenarioNet 源根 [C05][C08][C09][N01]。 | 241 启动时需按实测路径及摘要重绑。只导入验证了来源，未测解释器变更对训练数值的影响 [C05][N01]。 |
| 软件文件与版本 | 241 为 Torch 2.11.0+cu128、PyTorch Lightning 2.6.6、NumPy 2.2.6、h5py 3.16.0、HDF5 2.0.0，Torch 编译 CUDA 12.8。六份旧绑定的关键 Python 文件摘要一致；nvcc 12.8.61。没有实测 241 cuDNN 设备 API；lightning 聚合发行包元数据为空，实际入口导入的是 pytorch_lightning [C05][C08][C09][N01]。 | 六份文件同摘要只覆盖列出的实现文件。保留实测路径重绑；聚合包无元数据不列为已验证的依赖或豁免 [C05][N01]。 |
| 原生扩展 | 原 118 的 Attention／KNN 扩展摘要更新为本机 CL870 已有 sm_120 二进制。逐项对照原配置的源码绑定，仅两份二进制变更，实测加载路径及摘要见环境记录 [C05][C08][N01]。 | 适配 RTX 5090 架构；数值、S6 运行时注意力版本断言及其他验收仍需实测 [C01][C05][N01]。 |

## 三条候选例外

旧要求为模块版本属性与发行元数据可精确对照，缺失值需按模块、真实路径、文件摘要和两个版本字段单独处置。下表只申请接受对应版本读数缺项。三项均加载成功，无另一个已观察到的冲突版本；候选 JSON 已用原入口的条目格式核对，尚待负责人批准，未写入运行配置 [C02][C05][C08][C10][N01]。

| 模块／原要求 | 241 实测及使用原因 | 数值语义与例外范围 |
|---|---|---|
| lightning_fabric 的发行元数据 | 模块属性 2.6.6，发行元数据 null。PyTorch Lightning 实际加载其 Fabric 组件；与旧绑定的该模块文件摘要相同 [C05][C08][C10][N01]。 | 仅豁免这一发行元数据缺项；候选条目不改变实现，运行语义仍待测 [C05][C10][N01]。 |
| metadrive 的模块版本属性 | 属性 null，发行元数据 0.4.3。实际来源为获准读取的 MetaDrive 源根，文件摘要与 118 不同；保留现有 241 导入依赖 [C05][C08][C10][N01]。 | 限这一真实路径和新摘要的属性缺项；仅导入成功，跨主机实现等价未证 [C05][C10][N01]。 |
| scenarionet 的模块版本属性 | 属性 null，发行元数据 0.0.1。实际来源为获准读取的 ScenarioNet 源根，模块文件与 118 同摘要，路径不同 [C05][C08][C10][N01]。 | 限这一确切路径和文件摘要的属性缺项；候选条目不改变已观测文件，运行语义仍待测 [C05][C10][N01]。 |

## 118 与交回

118 在收到改道前的短段尝试停在只读准入中的驱动查询。nvidia-smi 拒绝 minor_number CSV 字段，候选控制器未执行，故没有本次冒烟作业需回收。原失败及只读诊断保留；改道后未再连接 118 [C02][C11][C13][N01]。

本次交回“Wayformer 装批修订审查（4）”，WOMD 停在 GPU 科学验收前。后续需要批准候选例外并重绑 241 入口、当地训练产物和卡身份。训练数据读写路径、实际负载下显存、运行时依赖和 GPU 数值都超出本次探针的观测 [C01][C02][C05][C10][C12][N01]。

```claims
C01 | sha | T5\cl824_mtr_4090_determinism_and_hardware\CHANGE_CL824_WOMD_HOST_241.md | 95350777ec27b4629f8b9daee52dfed077fe9ca8d4f573cf0612241b1b663bc8
C02 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_config\SUPPLEMENT_CL829_WOMD_REROUTE_241.md | 091fd5d846c29b209112d0ad173c92afa114a14908f36c7bf44b467a895a9b92
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\womd_241_import_only.py | 03f5a540c8e3f15c1228b347eda6ed6bcaaa7457213bbb79ce51b986b6647fbb
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\records\womd_241_import_request.sh | f6cea7cf6d8e800a8ff3a72688b5fd7402bb77400ee4f2f83fa33d207f06a8a9
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\records\womd_241_import_observed.json | 87eced323de9c9d53f25fd60c92dbcc29da57dc26f346e99df5534f9580194c2
C06 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5249_10.4.42.241\meta.json | b6a6749ec6201a1a4648b0ef5bc4c8ba8fd15d7ca25d88b8e4d67aca1db0a1f7
C07 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5247_10.4.42.241\stdout.txt | 485df7efaa80156c912c68c43be9e6f8ead8a3cc927eaed23590c1254c2a27bd
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\prepared_gpu_boundary_v4_r2_config\config.json | 7173b2746eb45e5de4ab055eb95db086819eb5a6dc67ec2f9c43fa14cd0d4767
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\records\smoke_118_segment-a-r2\remote.txt | e8b9112a25b46ddca3a6955d736dd5b7da4c41e2ff95340b0850929e08c04f22
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\ENV241_CANDIDATE_EXACT_EXCEPTIONS.json | fe32c86efa815d4ee6d98da1c28bcd114f6a511cd2cc40fe7a2923ca8c80923b
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\records\gpu_v4_r2_config_scope_validation_118\target_ssh.txt | fe29b5bd46724c341338b55632296e03ac4eae558bc72144d4333bed32223a6f
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\entry_r2\mtr_ordered_data.py | 9e888edb3462d74ad2c154920f8c9819713a344d35c99ba818d9be39167b0a15
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\records\womd_241_reroute_step0.txt | 05d7c3751a621416d6e5d8e3995cd98606df0448d26894b62d36635d5f0c73f0
C14 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5249_10.4.42.241\stdout.txt | 0c0c18e9c54078b2e17945957053f57b5f8f03fc6ad7d2e27db7684f274a84e4
N01 | nocode | 只导入观察、负责人当前剩余显存说明、候选例外和待验证范围
```
