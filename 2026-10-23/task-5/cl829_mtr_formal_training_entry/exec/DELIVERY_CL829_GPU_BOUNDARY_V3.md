# CL829 GPU 运行时审计 v3 交付

Tier 1 - 若误认 IPC 归属或设备操作，会误判写入边界。以事前冻结的本机检查、原始对照及新候选绑定恢复。
Action: none
写于 2026-12-02 10:20。使用 research-core、核对纪律 v4 和提交检查 v5。裁定、相邻 PASS 回执与直接绑定相符。CPU 成员及聚类收尾已由裁定接受，后续消费仍须绑定对应锚点和逐种子次序。[C01][C02]

本机 v3 按独占创建事件区分 IPC 对象世代，分别记录活动名称、别名和进程描述符。名称删除后，仍可在有创建及描述符继承证据时判断归属。描述符关闭、重用及 exec 会清除对应证明。新对象复用同名、外来路径或描述符未经证明时拒绝。fork 和 CLONE_FILES 用例分别检验复制和共享。[C03][C04][N01]

设备路径与操作分开判断。注册设备的 I/O 继续进入设备证据审查。成功改变设备权限、属主、长度、扩展属性或分配的合成调用均拒绝，失败尝试保留在审计结果中。真实驱动 ioctl 副作用仍由目标验证核对。[C03][C04][N01]

原裁定的两项反例均在 v2 复现。实际打包 v3 保持原 21 项回归结果，并通过 21 项新增正反例。总计为 42 项 v3 用例和 2 项 v2 对照。验收计划、实际用例和审计器摘要在本机执行前记录。计划首次提交因句内声明缺少标注被拒，补标注后通过，原回执保留。原始测试输出保存了观察值与期望。[C04][C05][C06][N01]

候选在新目录 prepared_gpu_boundary_v3 生成。清单绑定实际可发送程序、原配置和审计脚本。目标参数的改动为增加描述符生命周期跟踪项，配置逐字节相同。审计器、参数和完整请求的差异均随清单保存。原 v2、首次渲染失败和审查方对照记录原样保留。[C01][C07][C08][C09][C10][N01]

目标验证仍需按本裁定绑定实际脚本、配置、目标机条件和收尾方案另行放行。观察范围为本机保存的合成轨迹及候选生成结果。尚未核实真实 strace 并发输出及描述符覆盖、Linux 挂载条件、驱动和 CUDA 行为。[C01][C04][C08][N01]

前提已闭合：裁定与相邻回执、两个原反例、原审计和候选、新代码、计划、生成清单及原始输出。附带复核了旧版的两个问题分支及其新差异。背景为上一轮边界裁定。未读取目标机或外部缓存。操作范围为本机定向文件读取、另存、摘要和合成用例，未产生远端请求。IPC 名称和已打开对象的生命周期参见 [Linux shm_open 与 shm_unlink](https://man7.org/linux/man-pages/man3/shm_open.3.html)。[C01][C02][C03][C04][C07][N01]

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_v2\RULING_CL829_CPU_ACCEPT_GPU_V2_REVISE.md | fc4c117f8596e1dd3c98fe36ccaf9be78dbab0605474190d31e299f9c7fdbf1a
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\records\gpu_v3_ruling_step0.txt | 43d75427f08aa7502fc2ff9d6df4cfca419f6aef58c3e1e18101afba3ded5266
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\prepared_gpu_boundary_v3\audit_gpu_boundary_v3.py | 860a31dc0ec3f958296e7f5accb434c1c062c208acd6de08bab59b978afc3ede
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\records\gpu_v3_local.txt | 01f769f288e8dfe151da31cde460c4e5e75195151f25a055dec6e83e94b12473
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\GPU_BOUNDARY_V3_ACCEPTANCE_CL829.md | 5cf0e6e8c947d7d9cd928c9c794ad23bdc5ba5c721ec5015959eb80a6c14976b
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\check_gpu_boundary_v3_local.py | 847fecf057a8287e938baa34aa4e339cd26b8fee5ea0569c7dd8b5e738dc32e2
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\prepared_gpu_boundary_v3\manifest.json | a7adf493334438ce31bbaf8aa2be6ee3cc97dfaffee0d289010f1f3a9aa6e0ef
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\prepared_gpu_boundary_v3\candidate_remote_program.py | 33cfabf822a9354d6a5a1b064a89084d91f7dc9114e2d446803dda990bfc674f
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\prepared_gpu_boundary_v3\config.json | 481006d3e177117816fc879fb97c49ddf81220c40e0cbeaf533d1b640c4f667c
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\records\gpu_v3_prepare.txt | 3189f695f86ad1912e47248ce1f2d26a2e410b6792a459876d20bf3bf4abb206
N01 | nocode | 本机证据、候选约束及目标机待核范围
```
