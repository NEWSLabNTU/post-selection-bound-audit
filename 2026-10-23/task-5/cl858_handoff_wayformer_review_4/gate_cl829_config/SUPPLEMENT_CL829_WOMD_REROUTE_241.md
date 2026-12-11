# CL829 改道补充：停止 118 WOMD 工作，先做 241 导入实测

Tier 1 - 本轮只做前台环境导入与记录，错误可在任务目录内修复；不启动验收计算或正式训练，不留占卡作业。
Action: run T5\cl131_post_seed2_tools\phase_b\ssh_log.py

收件：MTR 正式训练入口执行会话。负责人告知上一份恢复实验派发已经发出、尚未交付；本补充直接约束这份在途任务，不等旧任务交付再改道。负责人转发本补充即授权下面的收尾、只读核对及只导入实测。[C01][C03][N01]

## 立即切换在途任务

1. 收到后立即停止新增 118 上 WOMD 的冒烟、验收准备和发送。原恢复实验派发中的 118 入口授权行、118 短段优先顺序和继续 WOMD 验收的许可撤回；此前 118 环境例外及运行时资源授权不得移植为 241 的批准。[C01][C03][N01]
2. 先根据自己本轮发送记录确定是否已有 118 本任务作业。未启动则不为收尾另连 118。已启动则使用已有入口的停止／收尾机制，核清本任务身份后停止该任务、收回证据并确认退出；不停止他人进程，不删旧文件，不为完成旧验收继续计算。遇到失联或归属不明，报告原始状态，同时可做不依赖它的 241 导入工作。[N01]
3. 收到前依据旧派发做的工作保留时间、版本及原始输出，不追溯改判违规；旧 4090 结果不得冒充 5090 验收。无需再完成一份 118 全套交付，把已有成果与收尾状态并入下一份交付。[C03][N01]

## 改道目标与本轮到达点

WOMD 的验收和三颗正式训练改到 241 的一张 RTX 5090，三颗串行，另一张留给 CL417 第二对。具体分配卡的 UUID 以当前资源分配及现场只读核对为准，不能因为 CL870 当时使用 GPU 0 就自行认定 GPU 0 现在归 MTR。CL870 的共卡短测许可不延伸到正式验收和训练。[C01][C04][N01]

**第 1 步直接在 241 做一次只导入的环境实测。** 经已绑定 SSH 包装器连接，首条命令为显卡状态查询；记录主机、卡型／UUID／分区及占用、目标盘余量。随后使用 CL870 的现有 Python 环境与已编译 sm_120 扩展，导入正式 MTR 入口所需模块，记录实际模块来源、版本、扩展摘要及导入错误。使用自己的简短导入记录脚本，不调用构建器、短测训练器或验收数值入口。[C04][C05][C06][N01]

当前范围是模块加载与环境元数据：屏蔽 CUDA 可见设备，不分配 CUDA 张量、不调用算子、不执行模型前向／反向、不加载训练样本或检查点、不建立 DataLoader。可读本任务配置及已有清单元数据以定位正式依赖，不能导入后顺便试训。只导入成功也不代表训练运行时依赖或科学验收通过。[N01]

CL870 构建记录给出的定位是：任务根 /home/thsxw/cl870_mtr_5090_short，Python 在其 venv/bin/python，源码与已编译扩展在其 src，构建清单为其 build.json；基础环境来自 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128，CUDA 工具在 /usr/local/cuda-12.8。这些是待现场核对的已记录路径，不是本会话刚查得的服务器现状。[C05][N01]

复用现有扩展并保存实际摘要，不重新编算子、不改 CL870 原件。临时文件、日志、缓存及必要导入适配写在 241 的 /home/thsxw/mtr_formal_241 下新建子目录；禁写 Python 字节码到只读源目录。目录定位、导入路由、日志编码等普通工程问题由执行方在此范围内修复、保留失败与差异后继续，不逐项回来请示。不添加无关防护、检查器、合成反例或新的验收矩阵。[C03][N01]

## 候选例外表与后续

本轮一次交回：实际导入环境记录和原始输出；相对现行登记环境的差异；候选例外表。每项写原要求、241 实测值、需要使用的原因、适用模块／范围、是否影响数值语义及证据。不存在差异就据实报告；不能把未观测的依赖写成通过。涉及范围外的写入或新增运行时权限，列为待批需求，不先执行。[N01]

**候选例外表提交后，WOMD 停在 GPU 验收前，交本会话把关并报负责人批准。** 环境例外批准后在 241 按原 CL829 科学验收推进；正式三颗训练仍走原最终启动门。本轮不新增科学判据，不重做已接受的 CPU 成员与聚类，也不重跑 CL870 工程短测。S1 单精度误差读取继续遵守事先收到通过线补充的前提。[C01][C02][C03][N01]

nuPlan 的原授权与原前提不受本次 WOMD 改道影响；不以等待 WOMD 环境例外阻塞它已经具备条件的工作。后续 WOMD 验收使用 241 本地已认证 MTR 训练产物，不再要求为 118 验收验证 NAS 挂载；输入身份、冻结次序、三颗种子、精度、微批／累积及原 S1–S6 判据不变。第二物理主机的检查点副本位置在原正式启动材料中更新，不把同一台 241 的另一目录当第二主机。[C02][C03][N01]

## 本轮访问清单

下表重写 WOMD 本轮访问范围；它不授权打开训练 H5。后续验收的训练源定位为 /home/thsxw/cl722_supp06_20261129，本轮只核目录及已有认证清单元数据。现有 241 CPU 产物在原任务根内复用。软件加载可读取下表环境、系统库及必要驱动／进程元数据，不扩大到用户目录递归检索。[C02][C05][N01]

```access
READ | pc | T5\cl829_mtr_formal_training_entry
READ | pc | T5\cl858_handoff_wayformer_review_4
READ | pc | T5\cl824_mtr_4090_determinism_and_hardware
READ | pc | T5\cl870_mtr_241_5090_short_test
READ | pc | T5\cl722_mtr_trial_dispatch
READ | pc | T5\cl471_wayformer_training
READ | pc | T5\cl635_skills_release_active
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec
READ | 241 | /home/thsxw/cl870_mtr_5090_short
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet
READ | 241 | /usr/local/cuda-12.8
READ | 241 | /home/thsxw/cl722_supp06_20261129
WRITE | 241 | /home/thsxw/mtr_formal_241
FORBID | 241 | /home/thsxw/womd_training
FORBID | 241 | /home/thsxw/.nv
```

118 例外只用于前述已发送本任务的必要停止与证据回收，使用其既有连接入口及原任务输出根，不新增实验、部署或删除。nuPlan 沿用原 142／243 清单，不从上表推导新权限。不得 sudo、改共享环境、动他人进程、读取 dev／留出／评估标签。[C02][C03][N01]

交付一份简短报告至本任务 exec，带脚本及实际环境摘要、导入输出、候选例外表、118 在途处置和尚存实质阻碍。下一份 CL829 交付由“Wayformer 装批修订审查（4）”负责；不转交（5）。

使用 CL635 现行发布、核对纪律 v4、提交检查 v5及当前 research-core；负责人已授权的普通工程自行闭环条款优先于旧的一次重试／每次修复停步手续，不放宽科学约束和实际访问边界。[C03][C07][C08][N01]

阅读范围：裁定、原 CL829 条款、已发恢复派发、CL870 交付与构建脚本、SSH 包装器已核；构建脚本只作为路径来源，不授权执行。未重审 CL870 全部计时轨迹或第三方数学实现，本轮不据其数值作新的科学判断；当前远端事实由本次导入实测闭合。

SUPERSEDED-OK ssh_log.py 同目录 CL447 专用版本不替代本线通用包装器；沿用原 CL829 入口。

```claims
C01 | sha | T5\cl870_mtr_241_5090_short_test\RULINGS_2026-12-02_1221_MTR_WOMD_HOST_241.md | c69759ef96b4fac0225bdf169ca0db06feaa1c91006cc51988f16a0c43d13b72
C02 | sha | T5\cl829_mtr_formal_training_entry\DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md | 2f57bffb7384b9d371c2f0f416a9d70a26a4b7cca09cd688662d1062873b89cd
C03 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_config\DISPATCH_CL829_RESUME_EXPERIMENTS.md | af01bb7f65b48ad38bbb1a90a99262c90ead704a1dc181e45dac521e631a5465
C04 | sha | T5\cl870_mtr_241_5090_short_test\exec\DELIVERY_CL870_241_5090.md | f81568491f90947687a24671e448626495fc62cbf5b4a8b9cd484a1dfbd789ac
C05 | sha | T5\cl870_mtr_241_5090_short_test\exec\build_241.py | d011fe8068468d29dd9793029e500bde23f9f6d3eae576b7110918692adeb108
C06 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C07 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C08 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_v2\research-core_read_snapshot.md | 4707a609a3fc1fe63df82a892e0b4533b7b2e82e5424aeb6893d99bca7be6d38
N01 | nocode | 本轮用户明确要求的改道、在途处置、导入范围和执行分工，不是对尚未运行的代码作行为保证
```
