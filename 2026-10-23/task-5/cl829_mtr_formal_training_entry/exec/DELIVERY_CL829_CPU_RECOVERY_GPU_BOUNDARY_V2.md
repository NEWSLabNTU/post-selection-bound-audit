# CL829 CPU 恢复与 GPU 边界 v2 交付

Tier 1 - 用错成员、次序或锚点会改变后续训练。依照绑定的输入和原输出复核，GPU 候选在目标验证前保留。
Action: none
写于 2026-12-02 08:35，采用 research-core、核对纪律 v4、提交检查 v5。两份新补充、相邻 PASS 回执和直接绑定在执行前核对相符。[C01][C02][C03]

## CPU 成员与次序

WOMD 在 241 完成 100 个训练根的物理身份连接，486,484 个参照身份全部找到，MTR 多出的 507 个不进成员表。已生成共用映射及种子 20261006、20261007、20261008 的三份次序。前两颗参照重放符合原公布摘要，第三颗符合本任务先前的独立回放。nuPlan 使用已获接受的 705,832 行成员生产成果和三份次序，直接在消费端重算 20261006 有序文件摘要，未重做成员 H5 全扫描。[C01][C04][C05][C06][N01]

## CPU 聚类与逐位比较

两边各从绑定的 20261006 文件抽取一次车辆最终有效未来位置。两次独立拟合读取同一个字节绑定的端点缓存，使用 sklearn 1.7.2、64 个中心、NumPy 随机种子 20261201 与原 KMeans 默认配置。比较回执逐一绑定两次拟合摘要，两个数据集的 bitwise_equal 均为 true。6 秒与 8 秒原锚点在抽取及两次拟合前后按摘要核对，写入目标为新任务文件。[C06][C07][C08][C09][C10][C11][N01]

| 数据集 | 车辆端点 | 原锚点 / 新锚点平均最近距离（米） | 新 / 原距离比 | 至少获千分之一端点选中的中心数（原 → 新） | 默认两次拟合 |
|---|---:|---:|---:|---:|---|
| WOMD | 486,484 | 2.27763 / 2.06012 | 0.90450 | 60 → 62 | 逐位一致，08:33 完成 [C07][C08][C09][C10] |
| nuPlan | 705,832 | 2.02385 / 1.28806 | 0.63644 | 43 → 61 | 逐位一致，03:14 完成 [C06][C11] |

距离和占用为绑定训练端点上的描述量。两个默认拟合对已通过，本轮无需显式随机状态回退。[C01][C06][C10][C11][N01]

| 数据集 | 两份保留锚点文件的位置 | 摘要绑定 |
|---|---|---|
| WOMD | /home/thsxw/mtr_formal_241/cluster_v1/intention_A.pkl 与同目录 intention_B.pkl | 两份 SHA-256 相同，见比较回执 [C10] |
| nuPlan | /mnt/disk1/thsxw/mtr_formal_243/cluster_v1/intention_A.pkl 与同目录 intention_B.pkl | 两份 SHA-256 相同，见比较回执 [C11] |

本交付首次提交对表内两个远端产物摘要给出标注拒绝。保留原回执，改由已绑定的比较回执提供产物摘要。[C10][C11][N01]

## GPU 边界

本机已交付候选源码、完整差异、可发送字节、配置及计划。修订采用任务内私有共享内存、只读 procfs 和精确设备节点，保存初始化、PID/TID、相对路径、解析描述符及关闭覆盖要求。21 项本机用例通过。首次本机生成因重复创建目录失败，保存原件后改用新目录完成一次修订。118 目标挂载、内核隔离、驱动及 CUDA 尚未验证，按 GPU 补充在目标验证前停下。[C02][C12][N01]

## 执行范围与前提

当次两主机预检确认宿主身份、退出回执、输入摘要、CPU 隐藏设备、nice 19、idle I/O、已加载线程池单线程和新输出位置。批准的长工序均附着运行，原 SSH 和持久退出回执一致，两个默认比较均正常退出。06:48 准备的 SSH 超时后只读收尾脚本未发送。用户补充的本机 VPN 检查在 08:33 正常结束，保存日志只有开始和结束事件，未触发重连。[C10][C11][C13][C14][C15][C16][N01]

前提关闭包括两份补充、已核验的成员生产回执、实际训练路径规格、每项端点与拟合/比较的完整产物绑定、验收计划和本机反例。程序角色是已绑定的成员、端点、拟合及比较代码。角色外的背景沿用已读的聚类缓存计划及本机 GPU 生成修复理由，分别说明前提与执行限界。[C01][C02][C04][C05][C06][C07][C08][C09][C10][C11][C12][C15][C16][N01]

CPU 词法扫描涵盖 47 份本任务保存请求或解码程序，27 个命中为 control/jobs/stage 的任务内目录创建。额外的进程描述符快照只读取已绑定 241 作业的启动记录、属主、命令行与可识别的文件描述符目标，返回训练根序位。Windows VPN 查询和本机连接检查属于监督操作。扫描不覆盖库间接调用，不能当作完整系统调用轨迹。GPU 目标验证、正式训练、守护、S1 数值实验及其他数据准入仍按各自门槛处理。大清单只在当前消费所需范围核验。[C12][C13][C14][C15][C16][N01]

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_closeout\SUPPLEMENT_CL829_CPU_RECOVERY.md | d0e09547c8565ae7c51b6e66d3a0390c40fb922a0cbb60dbaa01706bc47159bf
C02 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_closeout\SUPPLEMENT_CL829_GPU_RUNTIME_BOUNDARY.md | 03f77bc4ce5387086acc9e2f72a4197f1e0737d1dc978e92013a751f50c50a80
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cpu_gpu_recovery_step0.txt | 2c1aab0e15d6561fd595a671387b0bfa88a969775261c8bd73e5c81b83bab432
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\DELIVERY_CL829_WOMD_PHYSICAL_MEMBERSHIP.md | 56d268e92a1aa18adf10ed1bd5ba7ab9d8d63f6785392ece5b2ad76a749c6b37
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\DELIVERY_CL829_NUPLAN_MEMBERSHIP_RECOVERY.md | 1a4574efca98eef111c82618ac7e314fbe6a5a3a692071cec521023a1289e340
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\DELIVERY_CL829_NUPLAN_CPU_CLUSTER.md | a050bb3b75120e07ddf3679a3674c25d1fc4676ea1f7147e7ed5c8b452b3fed7
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cpu_recovery_241_cluster_extract_v1_verify.txt | aecc7c4d18bbaefe9347a1ecaf64dbf9443d54898d8488ce755fd902cc82191c
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cpu_recovery_241_cluster_fit_a_v1_verify.txt | 87893ef0f1eb753fe291ace13eec941f21fcdaf47a224c4e5752412d03d01994
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cpu_recovery_241_cluster_fit_b_v1_verify.txt | 2d92b38a8bd72e16fa32b24fae87217a0c14cc51fcf5776130d32b3bc309a858
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cpu_recovery_241_cluster_compare_v1_verify.txt | ac799845c218173492a6e3697e8a510e1af35a997cb8acca380aa66d1a6d7db4
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cpu_recovery_243_cluster_compare_v1_verify.txt | b6ba9f65da2a45536cfe7d4ddff46ac0923576d15dd326cba56119ce767902f2
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\DELIVERY_CL829_GPU_BOUNDARY_V2.md | f3eff46a3d28e7bd300c7d73567d5f510d0777bc92bd73857e38871bb54c8384
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cpu_recovery_scope_final.json | 671857b2134a14d34890e6b615625f5373255f7303230d97a06586147585f4aa
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cpu_recovery_vpn_watch.jsonl | 4e151293edd847ab278e02cae47e782237c23a4a8648ebb93a54fe9e08d639a1
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\CPU_RECOVERY_ACCEPTANCE_PLAN_CL829.md | c05a181760fa2748b08e111f86feb8f60c035e0272bb589d4e95e7d369581131
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cpu_recovery_local_cases.txt | 86fa5bc0ef38aff4cd1feff9f1c5b18d90897f50ddaafa69a0d696548434cceb
N01 | nocode | 原作业观察、解释边界、读写范围与目前未验证的项目
```
