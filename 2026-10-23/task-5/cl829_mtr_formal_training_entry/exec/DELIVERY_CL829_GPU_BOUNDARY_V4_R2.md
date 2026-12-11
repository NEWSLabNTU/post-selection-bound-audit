# CL829 GPU v4 r2 并发归属审计交付

Tier 1 - 错误推断子进程继承的描述符表会漏判越界，或误拒本任务的 IPC。保留裁定反例和各轮回执。[C01][C02][N01]
Action: none

## 并发归属

配对同一 PID 的 unfinished 和 resumed 调用并保存两条原始行号。成功创建的返回值、子进程首条记录和父表共同证明继承。重放时按进入行建立子表，按原返回行报告创建错误。CLONE_FILES 使用同一表，其余复制当时的表。[C01][C03][N01]

若共享表或 IPC 名称上的重叠操作会令继承状态无法确定，则拒绝，并在结果中列出冲突调用的行号。对无法证明独立的参与进程作保守处置。对复制表，已观察到的子进程进入行可收窄出生窗口。r2 同时处理单行 fork 遇到另一进程尚未结束的 close。初版 v4 及其结果保存在相邻目录和记录中。[C03][C04][C05][N01]

## 本机验收

原两份审查轨迹首先在 v3 重现有序接受和交错拒绝，再在打包的 v4 r2 上均通过。通过 42 项继承回归、两项 v2 对照及 20 项并发验收，其中并发验收含两项 v3 对照。并发拒绝项检查对应诊断，包括错误 PID、缺返回、错误 FD、子进程早于创建、同名异世代及重叠 close。[C04][C05][C06][C07][N01]

验收计划及实际代码摘要在打包和验收前通过提交检查。初版计划的首次提交缺少两处声明标注，原拒绝回执及补标后的通过回执均已保存。r2 有独立计划和通过回执。[C07][C08][N01]

## 实际候选与目标边界

prepared_gpu_boundary_v4_r2 的清单绑定完整 auditor 差异、实际脚本和配置。相对 v3，运行端程序、包载荷、内外 argv 和科学配置均逐字节相同。准备脚本验证原清单、检查成员摘要并编译请求及审计器。验收脚本核包内实际源文件并从包内导入。[C03][C04][C09][C10][C11][C12][C13][N01]

后续评审可从清单中的 candidate_outer_argv.json 和 candidate_remote_program.py 核对发送入口，并结合内层参数、目标实时条件、持久退出回执、IPC 清理及设备证据审查收尾。118 验证仍待另行放行，本轮止于本机；Linux 实际跟踪覆盖、CUDA 行为和驱动副作用均待目标证据。CPU 接受裁定继续有效。[C01][C02][C05][C09][C11][C14][N01]

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_v3\RULING_CL829_GPU_V3_CONCURRENCY.md | bad22c0bdca093822b25f977cc92ecb282784ba560b2dff70fc52eb773ca9e17
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\records\gpu_v4_ruling_step0.txt | 83dedc1c84ced807aabc1ade7312019802e731c4d07b9aaefa145124e86b9e32
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\prepared_gpu_boundary_v4_r2\audit_gpu_boundary_v4_r2.py | 9cba6abdd215246482e1481773674eaf002ba263ab74097003170bf2e84518c4
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\check_gpu_boundary_v4_r2_local.py | 524392a85fc8afea75d6da6017ddd9c18097461658d7a4d54144998af841f34b
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\records\gpu_v4_r2_local.txt | d7f0d41bd7d8a37ec7c1c29bec9eeb2eb98e76b400e5d856a455671cb24af7b1
C06 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_v3\audit.stdout.txt | c9758289cdf5dce6d1bd7585682eea9ef622cd80e6535d41e7e091181d278db0
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\GPU_BOUNDARY_V4_R2_ACCEPTANCE_CL829.md | fffc1f77a348fdef6f47076ecca8d615a75e95ebd83e392533867b40f119e66a
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\records\gpu_v4_r2_acceptance_gate.txt | 14efa81cdfbf5015262e486d57c767a9a5ba1abf3029011621fbe3948813ca74
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\prepared_gpu_boundary_v4_r2\manifest.json | b95cfae9670a0328a177108798be5a882097d6ff47dd7f4fd04705f3588a680d
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\prepared_gpu_boundary_v4_r2\audit.diff | 4f02f9cf64d79a10907c80ff81fef694073985fbc37fc777433113235d8f5392
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\prepared_gpu_boundary_v4_r2\candidate_remote_program.py | 33cfabf822a9354d6a5a1b064a89084d91f7dc9114e2d446803dda990bfc674f
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\prepared_gpu_boundary_v4_r2\config.json | 481006d3e177117816fc879fb97c49ddf81220c40e0cbeaf533d1b640c4f667c
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\records\gpu_v4_r2_prepare.txt | 5401d236c3baa0d11baa96ee9197504dd971b01ebae822e054d3f29a5a359d49
C14 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_v2\RULING_CL829_CPU_ACCEPT_GPU_V2_REVISE.md | fc4c117f8596e1dd3c98fe36ccaf9be78dbab0605474190d31e299f9c7fdbf1a
N01 | nocode | 本机验收、证据限界和下一轮评审范围
```
