# CL829 GPU 运行时资源边界裁定

Tier 1 - 若误把资源例外当执行许可，会重现外部副作用；先改本机候选与验收计划，交付后在远端验证前停。
Action: none
写于 2026-12-01 22:25。适用 cl635 发布、research-core 与核对纪律 v4。依据本次收尾交付及旧恢复补充作分项裁定；本文件未授权运行当前或未来 GPU 候选。[C01][C02][C03][N01]

## 当前结论

接受本机准备和缺口披露，不接受 GPU 修复验收通过。独立核对九份旧轨迹字节，并把五份成功片段中的 20 条去重 IPC 调用逐行对回原轨迹；本机保存结果为 29 项测试，但目标 Linux 隔离与 CUDA 没有被这些测试验证。旧轨迹的进程树覆盖不足、未解析相对调用和首次外部目录创建继续保留，不改判历史 PASS。[C04][C05][N01]

原派发与我的恢复补充只写普通目录边界，没有完整列出运行时资源类别；这也是审查方的遗漏。纠正方式是给下一版逐类写明用途与验收条件，不把 /dev、/proc、/sys 整体排除，也不要求执行方把正常驱动设备 I/O 当成普通文件落盘。[C02][C05][N01]

## 下一版可以采用的边界

下表是未来有界验证候选的准入性质，**不是现在到目标机实施的权限**。方法由执行方选择，不强制容器、特权操作或某一种内核机制。[N01]

| 类别 | 可纳入下一版的范围 | 必须拒绝或停止的反例 |
|---|---|---|
| 普通文件、缓存、日志与检查点 | 仍在原任务授权根下的本次新目录；最早初始化前配置生效并覆盖子孙进程 | 回落用户主目录、共享缓存，借现有目录 EEXIST 掩盖失败 |
| 具名 IPC | 本次任务独占新建、可证明归属和生命周期的 IPC 对象；父子进程按需使用，退出清理自己的新对象。命名空间隔离或等效约束由执行方给出 | 将 /dev/shm 整体设成可写白名单；匹配 sem.* 就清理；复用或移除别人的对象；仅靠名称前缀和同 UID 判断归属 [C02][N01] |
| 自身线程名称 | 本次任务进程对自身所属线程的 comm 命名；记录对应 PID/TID 关系 | 借 /proc/self 放行其他 proc 控制文件，操作非任务线程、sysctl 或其他进程 |
| GPU 与必要字符设备 | 将设备 I/O 独立登记；逐节点确认字符设备类型、主次设备号与分配 GPU 身份，说明所需打开方式及运行时用途 | 放行整个 /dev；GPU 重置、功耗／时钟／持久化配置修改；操作其他任务或在未分配卡上建计算上下文／分配计算显存 |

关于旧轨迹里的 /dev/nvidia0：成功 O_RDWR 打开本身不能证明是在该卡训练，也不能证明只做无害枚举。允许下一版提出确切节点的必要枚举／驱动 I/O，但须区分分配卡的计算与其他卡的枚举；不能凭环境变量或文件名就认定跨卡操作已受限。无法说明用途或约束时，该节点仍不准加入候选。基础设备与驱动共享控制节点同样按具体用途登记，禁止广泛目录豁免。[C05][N01]

旧文件轨迹展示了 comm 的可写打开，并未记录完整后续写入负载或所有 ioctl，不能据此声称已经验证其实际副作用。Linux 文档把设备 ioctl 限制列为 Landlock ABI 5 的能力，当前候选的 ABI 3 门槛不能单独证明该限制；NVIDIA 文档对 CUDA_VISIBLE_DEVICES 的定义是可见性与枚举次序，不等同于本任务全部设备边界验收。[C06][N01]

技术依据：[Linux Landlock 文档](https://www.kernel.org/doc/html/v6.12/userspace-api/landlock.html)、[NVIDIA CUDA 环境变量文档](https://docs.nvidia.com/cuda/cuda-programming-guide/05-appendices/environment-variables.html)。这些解释不要求为本任务实现通用恶意程序沙箱；方案应证明上述具体授权性质，并明示哪些由强制机制保证、哪些由绑定代码和运行证据验证。[N01]

## 交付与停点

继续原许可内的本机修订：另存候选、完整差异、脚本摘要、资源清单与验收计划；保留所有旧稿和首次失败。每类资源给出正常案例与单字段越界反例，明确相对路径、符号链接、实际父子进程及退出覆盖；缺证据不能判通过。首次真实验证应有时限、退出／失联处置及本任务残留核对方案，不能靠对共享命名空间的批量清理收尾。[C02][N01]

模型、样本、顺序、算子、精度、批大小及既定数值比较不因工程隔离改变。环境修订必须重绑入口和配置摘要。本轮无新增 118 远端命令、IPC 创建／清理、设备验证或安装权限；既有只读收尾许可继续按旧恢复补充，不能以其读取权限启动候选。[C02][N01]

**材料交付后仍停在远端验证前。** 下轮按修订后的具体脚本与配置摘要裁定一次有界验证；本次不要求再请负责人抽象决定是否允许正常运行时 IPC。CPU 按独立补充推进，正式训练、守护进程和 S1 等原门槛继续有效。[C02][N01]

/home/thsxw/.nv 及 ComputeCache 原样留置：不读内容、不删、不改名、不更改权限，不加入白名单；此次运行时分类不追认其历史创建。既有补充 05 的三项元数据例外照旧，不自行扩展。[C02][C07][N01]

```access
READ | pc | T5\cl829_mtr_formal_training_entry
READ | pc | T5\cl858_handoff_wayformer_review_4
READ | pc | T5\cl635_skills_release_active
READ | pc | T5\cl801_reviewer_tools_v5
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec
FORBID | 118 | /home/thsxw/.nv
```

阅读关闭：旧恢复裁定、本次四份交付、恢复计划与政策、隔离入口、原始资源行、完整索引和逐轨迹机器清单／摘要。工具角色的候选整体未作可执行验收；未验证实际内核支持、运行时资源隔离、外部目录内容、目标机新 GPU 行为。以上开放项正是保持远端验证停点的原因。[C03][C05][N01]

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_scope\SUPPLEMENT_CL829_WRITE_SCOPE_RECOVERY.md | 2c2ee158faee4a880092000789e474323dcdf9ffe2be9e528056f3ee6127bfd0
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\DELIVERY_CL829_RECOVERY_CLOSEOUT.md | 8e546fee8009976318f87be9556ae794ad6fb4c9ace11597a3649508beefab29
C04 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_closeout\audit.stdout.txt | 27f103c0c17b9de51f13fc95e06069ac19076b8e8def7a2525eada2a06deaf10
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\records\scope_recovery_history_candidates_raw.txt | 03345c21f75493748aae967c0a615a4849311689f3eae941eaf91b5ac4d56ba0
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\recovery_scope_guard.py | cf8ed1f224ea78e874b79c38b5c655b8c4b5a9b32357b2c129eb6e5dbddae97c
C07 | sha | T5\cl829_mtr_formal_training_entry\SUPPLEMENT_05_CL829_R2_ENV118_EXCEPTIONS.md | 4e2aaa11cd762ba13e6e3b05bca41bd533bea03526e97c0e61eab8aa1205950f
N01 | nocode | 审查范围裁定、技术文档解释和未来必须满足的性质，不宣称当前候选已经实现
```
