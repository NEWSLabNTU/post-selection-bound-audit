# CL829：接受 241 导入交付，精确环境例外与 GPU 验收续行

Tier 1 - 本次恢复原定有人在场的短段验收；失败保留证据并在原预算内处置，不启动正式长训练或无人值守作业。
Action: approve T5\cl829_mtr_formal_training_entry\exec\entry_r2\train_entry.py

收件：交出 241 只导入报告的 CL829 执行方。适用 CL635 现行发布、核对纪律 v4、提交检查 v5及当前 research-core。按负责人本轮“继续推进，禁止再增加无关防护和测试项目以及多余代码”的要求执行。[C01][C02][N01]

## 复核结论与批准生效

接受本次只导入交付。报告摘要与来件一致；5249 回执为退出 0，实测记录中导入错误为空、CUDA 未初始化；两份扩展及三个缺项均有实际路径和文件摘要。118 原始失败在准入查询阶段，不能计为 GPU 实验或科学验收结果。[C01][C03][C04][C05]

批准使用候选表 ENV241_CANDIDATE_EXACT_EXCEPTIONS.json 的三项精确条目，表的字节保持不变，填入新配置的 approved_environment_exceptions 并产生新配置摘要。批准范围是 CL829 在 241 上使用这一实测环境的 WOMD 验收；相同绑定可进入后续正式训练启动材料，但本文件不启动长训练。[C06][C07][N01]

| 模块 | 接受的缺项 | 保留的实际版本字段 |
|---|---|---|
| lightning_fabric | 发行元数据缺失 | 模块属性 2.6.6；发行元数据 null |
| metadrive | 模块版本属性缺失 | 模块属性 null；发行元数据 0.4.3 |
| scenarionet | 模块版本属性缺失 | 模块属性 null；发行元数据 0.0.1 |

表格只概述缺项，匹配范围以绑定 JSON 的种类、模块、真实路径、摘要和两个版本字段为准。Metadrive 文件与旧 118 摘要不同，按 241 实测绑定保留该差异，不宣称跨主机数值等价；六份关键文件同摘要也不证明整个软件栈相同。例外不豁免其他冲突、证据缺失或绑定完整性错误。[C01][C06][C08][C09][N01]

负责人已在获知候选条目后要求继续推进；本补充将具体处置集中为这张表。负责人转发本补充即批准这些精确条目并恢复下面的短段验收，沿用既有“实测后批准”的方式，不再另设一次审批往返。[C10][N01]

## 执行到科学结果，不再停在工程包交付

1. **完成必要重绑后直接执行。** 复用 CL870 的 Python 环境、源码和现成 sm_120 算子；按本次实测更新解释器、搜索路径、扩展、环境表、241 卡身份和任务输出路径。WOMD 训练源改为 /home/thsxw/cl722_supp06_20261129/products 下已认证产物。旧入口中针对 118 NAS 的路径限制和挂载依赖改为该本地源，保留数据身份、冻结次序与摘要验证；CPU 成员、聚类及三份次序直接复用。[C01][C11][C12][N01]
2. **单卡与显存。** 只用分配给 MTR 的一张 241 RTX 5090，记录实际 UUID，另一张留给 CL417 第二对。按分配卡的实时剩余显存与该次实际需求判断；有计算进程本身不阻止开跑。原先“必须无计算进程”的审查方限制由此替换；不擅自占另一张卡、不动他人进程。记录共卡负载，避免把共卡步时当独占测量。[C01][C11][N01]
3. **继续原验收。** 在原定段长及预算内完成原 CL829 的环境／S6、双精度正确性、独立启动、S3 恢复、S2 归因、S5 描述及严格／非严格配对计时，按原先后依赖执行。S1 单精度误差仍须先收到已定稿的通过线补充；若未收到，继续其他独立项目，不先看单精度误差再定线。不要重做 CL870 工程短测或添加新反例。[C12][N01]
4. **工程问题自行闭环。** 路径重绑、已有入口适配、配置装配、发送和日志错误在任务根内修复后继续，留原始失败、差异及实际运行摘要即可；不再把每次修订交回等放行。无需新建通用隔离器、审计器、监视器或测试矩阵。科学设置和结果判据不因工程修复改变。[C13][N01]

允许本次任务的正常运行时资源：任务内缓存、临时文件和检查点；本任务创建并持有的 IPC 对象及退出后的自有对象清理；自身线程命名；分配卡计算及必要驱动 I/O。普通持久文件仍限任务根，不能把整个共享内存目录设为任意可写或批量清理范围，不能更改设备权限、属主、时钟、功耗或重置 GPU。沿用已有记录和收尾能力，不为这些条款新增防护开发或测试项目。[C13][N01]

正式检查点两台物理主机各一份的约束保留；将 241 本地源与副本目的地分开配置，沿用已有授权副本资源，记录实际主机与路径。若副本目的地确实需要新增权限，报告这一具体外部阻碍，同时推进不依赖该副本的验收。不得用同一物理主机另一目录替代第二主机。[C12][N01]

## 范围与交付

本补充替换改道补充的“只导入／停在 GPU 验收前”，保持 118 WOMD 工作撤回。下面允许读取 WOMD 训练 H5 及其训练标签用于原定验收；不读 dev、留出或评估数据。nuPlan 按原授权独立推进。[C11][C12][N01]

```access
READ | pc | T5\cl829_mtr_formal_training_entry
READ | pc | T5\cl858_handoff_wayformer_review_4
READ | pc | T5\cl824_mtr_4090_determinism_and_hardware
READ | pc | T5\cl870_mtr_241_5090_short_test
READ | pc | T5\cl722_mtr_trial_dispatch
READ | pc | T5\cl471_wayformer_training
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec
READ | 241 | /home/thsxw/cl870_mtr_5090_short
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet
READ | 241 | /usr/local/cuda-12.8
READ | 241 | /home/thsxw/cl722_supp06_20261129/products
WRITE | 241 | /home/thsxw/mtr_formal_241
FORBID | 241 | /home/thsxw/womd_training
FORBID | 241 | /home/thsxw/.nv
```

连接包装器、原科学输入与已授权副本资源沿用原派发；系统库、驱动元数据与上述运行时资源可按原用途使用。源码修改限派生入口的工程适配，不改模型／算子语义、原始训练产物、三颗种子、精度或微批与累积。[C12][C13][N01]

下一份交付报实际科学验收结果、原始证据、实际运行配置／源码摘要、失败修复及尚存实质阻碍。普通工程修复不单独成轮交付。只在科学判据失败、需要改科学设置、真实越界、新权限／预算需求或无法确认自有进程退出时报告；正式三颗训练仍等原最终启动门。[C12][C13][N01]

阅读关闭与限界：本次报告、候选表、导入脚本、原始结果与 SSH 元数据、118 失败、环境匹配实现、运行时加载／环境消费位置及旧数据路径实现已核；旧环境作为对照，不重判其科学正确性。未作第三方全库兼容性证明，未声称 CUDA 数值或完整 S1–S6 已通过。当前卡分配和剩余显存由执行时核实。

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\DELIVERY_CL829_WOMD_241_IMPORT_ENV.md | 91953041bdf4ae8e70cae65c28f6b34dea5592589bc52c23d299dea67b8ea8aa
C02 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_v2\research-core_read_snapshot.md | 4707a609a3fc1fe63df82a892e0b4533b7b2e82e5424aeb6893d99bca7be6d38
C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5249_10.4.42.241\meta.json | b6a6749ec6201a1a4648b0ef5bc4c8ba8fd15d7ca25d88b8e4d67aca1db0a1f7
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\records\womd_241_import_observed.json | 87eced323de9c9d53f25fd60c92dbcc29da57dc26f346e99df5534f9580194c2
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\records\gpu_v4_r2_config_scope_validation_118\target_ssh.txt | fe29b5bd46724c341338b55632296e03ac4eae558bc72144d4333bed32223a6f
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\ENV241_CANDIDATE_EXACT_EXCEPTIONS.json | fe32c86efa815d4ee6d98da1c28bcd114f6a511cd2cc40fe7a2923ca8c80923b
C07 | exec | T5\cl829_mtr_formal_training_entry\exec\entry_r2\train_entry.py | 1bfdeee05e7ff1ac2f9b9ab89977a7dd54bf848157305bf6c1c6102a5d7c41c0
C08 | line | T5\cl829_mtr_formal_training_entry\exec\entry_r2\entry_env.py | 275 | contains "def evaluate_environment(issues, table)"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\entry_r2\train_entry.py | 523 | contains "entry_env.evaluate_environment(imports['issues'], values['approved_environment_exceptions'])"
C10 | line | T5\cl94_ledger_a_entrypoint_rev\APPROVAL_NOTE_CL_v0_94_rev2.md | 27 | contains "具体条目仍须实测后批准"
C11 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_config\SUPPLEMENT_CL829_WOMD_REROUTE_241.md | 091fd5d846c29b209112d0ad173c92afa114a14908f36c7bf44b467a895a9b92
C12 | sha | T5\cl829_mtr_formal_training_entry\DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md | 2f57bffb7384b9d371c2f0f416a9d70a26a4b7cca09cd688662d1062873b89cd
C13 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_config\DISPATCH_CL829_RESUME_EXPERIMENTS.md | af01bb7f65b48ad38bbb1a90a99262c90ead704a1dc181e45dac521e631a5465
N01 | nocode | 本轮处置与运行范围，不宣称尚未运行的 241 改道代码已通过，也不新增科学或工程验收项目
```
