# CL829 GPU 运行时边界候选 v2

Tier 1 - 错误接纳可能掩盖新的越界写入或跨卡运行。用保留的首错、受控命名空间和可核对的执行记录约束后续验证。
Action: none
写于 2026-12-01 23:21，适用 research-core、核对纪律 v4 与提交检查 v5。按本次 GPU 补充，交付停在 118 验证前。[C01][C02][C03][N01]

本机已生成可审阅的远端请求、外层和内层参数、配置、注册、源码、差异及文件摘要清单。本机 21 项用例通过，目标 Linux、驱动与 CUDA 行为待验证。历史九份轨迹、原范围拒绝和原候选均保留。[C04][C05][C06][C07][N01]

| 资源 | 候选约束及保留证据 |
|---|---|
| 普通文件与缓存 | 普通输入挂载为只读，两处新任务输出根为可写。HOME、CUDA 缓存等在首个可能加载模型环境的解释器之前传入，绑定实际值与源摘要。用路径组件边界和解析后的描述符审计，原外部缓存路径的尝试或回落均拒绝。[C05][C06][C08][N01] |
| 具名 IPC | 私有 PID 和 IPC 命名空间加上独占新建的任务内共享内存后备目录。沙箱内的 /dev/shm 映射到这个目录，核挂载来源、独占创建、别名和退出销账。退出时观察私有后备目录是否为空，保留异常残留作为证据。[C05][C08][C09][N01] |
| 自身线程命名 | 使用只读 procfs，保留自身 PR_SET_NAME 和已拒绝的自身 comm 调用，按实际 PID/TID 图核所属。若原运行库要求 comm 写入成功，候选停止并保存证据。其他 proc 控制写与外部线程调用为反例。[C05][C06][C08][N01] |
| GPU 和字符设备 | 按 UUID、PCI 与 minor 核对指定 4090，逐节点检查类型及 major/minor。候选列明标准字符流、指定卡节点、共享控制节点及 UVM 节点用途。未分配卡的 nvidia0 节点不暴露。设备调用保存原始 ioctl 编号与返回值，计算进程按本次进程组采样，GPU 管理设置取前后读数。[C05][C06][C08][C09][N01] |

硬约束来自挂载、命名空间与节点暴露，行为证据来自实际源码摘要、轨迹、卡别与退出回执。共享驱动 ioctl 中有不透明载荷，卡别采样也有时间间隙，离线检查成功只生成待设备证据审查的状态。缺失/不支持无提权 bubblewrap 或 strace 所需选项、目标 FUSE 挂载不满足原 guard、驱动要求未分配卡节点时，均保留首次失败。没有在目标机验证二进制是否存在。[C04][C05][C08][C09][N01]

候选仍使用同一原核 512 样本短段。完整配置对照仅在新运行身份、注册、输出和副本路径上有差异，保留原模型、输入、顺序、精度、算子及数值设置。未来的监督脚本按 400 秒窗口、失联/超时处置及残留核对收尾。此候选用于范围验证，正式数值验收和计时保留原门槛。[C04][C06][C09][C10][N01]

本机第一次渲染因同一目录调用了两次独占创建而退出，空目录、原输出与源留存。只改本地生成目录和重复创建的一行，另存脚本并重跑一次。首份计划回执的标注拒绝也留存，已补一处句内关联。两项均未改变远端候选输入或判据。[C04][C11][C12][C13][C14][N01]

前提已读：收到的补充及相邻回执、原短段配置、旧轨迹清单、候选源码/配置与测试输出。背景沿用同摘要的原恢复计划，附带复读本次渲染失败的原因和逐行差异。新增操作限 PC 编辑、生成、差异和合成检查。未核目标内核、设备实际副作用、外部缓存内容或正式训练。提交检查通过的是交付声明，下一次远端验证需绑定实际渲染程序和配置另行放行。[C01][C03][C07][C11][C14][N01]

技术依据见 [Bubblewrap 项目手册](https://github.com/containers/bubblewrap/blob/main/bwrap.xml)、[strace 跟踪与退出保护](https://man7.org/linux/man-pages/man1/strace.1.html) 和 [NVIDIA 节点和监控说明](https://docs.nvidia.com/deploy/nvidia-smi/index.html)。

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_closeout\SUPPLEMENT_CL829_GPU_RUNTIME_BOUNDARY.md | 03f77bc4ce5387086acc9e2f72a4197f1e0737d1dc978e92013a751f50c50a80
C02 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cpu_gpu_recovery_step0.txt | 2c1aab0e15d6561fd595a671387b0bfa88a969775261c8bd73e5c81b83bab432
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\GPU_BOUNDARY_V2_ACCEPTANCE_CL829.md | cc96ba6d9b04aeffdc44275246e77bdae968cffdfe33771069d3bcd13c567e4d
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\prepared_gpu_boundary_v2_r2\manifest.json | 965b41839cb447eb3c4ddf46a88e66543095cf2ad5a72e4eea0003db0ad7162a
C06 | output | T5\cl829_mtr_formal_training_entry\exec\records\gpu_boundary_v2_local.txt | regex GPU_BOUNDARY_V2_LOCAL PASS cases=21 | exactly 1
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\records\recovery_trace_inventory_r2.json | 7f8e56d98db1d9b94d815195f62e81c1aa4120c91dfa2c528b6212f62be98e83
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\audit_gpu_boundary_v2.py | 9a0956a65b29314af493a7e1c6bdb9c330fc70243b1fd87021237b5cbfe02209
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\prepared_gpu_boundary_v2_r2\candidate_remote_program.py | bca379785b4538094d9618ec3c89827031ee0cf1c412ec1a5ff295d62847bab4
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\prepared_gpu_boundary_v2_r2\config.json | 481006d3e177117816fc879fb97c49ddf81220c40e0cbeaf533d1b640c4f667c
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\records\gpu_boundary_v2_prepare.txt | 08496d5054560d43b83af466fdcb5f849f0a720801911e5b7ee3231fe293b00c
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\records\gpu_boundary_v2_prepare_repair.diff | 900858c67910890104d69e3e5f55deed2900ef665365e855522efd186b7d4c0d
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\prepare_gpu_boundary_v2_r2.py | 629336ce6088b7859e9252925e16c10a7b2d25c39bcbaf940f8335744d1882da
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\check_gpu_boundary_v2_local.py | 0348ca48a7ed7309846e14f65066bc7a1b674af2557884a4fb495e828c0ec474
N01 | nocode | 提案约束、已存本机结果及目标机未核项
```
