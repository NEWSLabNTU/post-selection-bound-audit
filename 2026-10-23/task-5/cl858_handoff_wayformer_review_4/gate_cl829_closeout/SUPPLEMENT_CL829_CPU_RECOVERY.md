# CL829 CPU 后续独立恢复

Tier 1 - 若成员或次序判断错误，会产生错误聚类输入；保留源与首次失败，在任务内重做。只准有人值守的 CPU 工序，不准无人值守运行。
Action: approve [prepare_womd_membership_241.py, run_womd_membership_241.py, prepare_cluster_cpu_job.py, run_cluster_cpu_stage.py]
写于 2026-12-01 22:25。适用发布 cl635、research-core 与核对纪律 v4。收件：MTR 正式训练入口执行会话。负责人本轮要求分开裁定 CPU 与 GPU；此文是审查方的 CPU 范围裁定。[C01][C02][N01]

## 决定与输入

接受两项既有 CPU 作业的收尾，不重发原作业。独立复算已保存原日志和表：WOMD 100 分片，参照 486,484、MTR 486,991，参照缺失零，额外 507 条均对应表内 yes；nuPlan 20 批，双方各 705,832，双侧差集零。两个源退出回执均为 0。[C03][C04]

WOMD 的 yes 是额外对象与参照跳过场景的关联，不能把额外对象加入正式训练成员。nuPlan 接受绑定生产过程的成员与次序成果；三个完整参考次序外部摘要为空，不称独立完整次序文件比对通过。补充 04 允许绑定参照代码与配置回放；本裁定不更改该要求。[C05][C06][C07][N01]

现在解除旧恢复补充中“不得新增成员扫描／聚类”的禁令，范围限以下工序。GPU 远端验证停点仍有效。[C02][N01]

1. **241 WOMD：** 依次运行已绑定的成员准备与生成脚本；准备参数取本次归因 summary 的摘要，生成参数取准备阶段实际返回的 spec 摘要。正式成员按参照物理身份选取，进行根内及全局重复检查，产生共用成员映射和三颗种子各自次序。既有归因不替代此步骤。[C08][C09][C12][C13][N01]
2. **243 nuPlan：** 使用已有 membership_transport_retry_v1 与原 spec；不重跑 H5 全量成员核对。消费时核实相应文件字节等于 complete 登记摘要，不能仅信文件名或行数。聚类实际消费 20261006 次序；另两份在各自后续消费前核摘要，无需为本轮把四份大清单复制到 PC。[C06][C10][C14][N01]
3. **各数据集成员条件满足后独立聚类：** 运行 prepare_cluster_cpu_job.py，接着 run_cluster_cpu_stage.py 的 extract、fit_a、fit_b、compare。使用 20261006 次序，64 中心，种子 20261201；完整端点抽取一次，两次独立拟合消费同一绑定端点。保留原 6s/8s 锚文件，比较前后摘要，距离比与中心占用只作描述，不新增质量阈值。[C07][C10][C11][C15][N01]
4. 比较依据为比较回执的 bitwise_equal，而非外层退出码。初始比较为 false 时，按原 r2 允许的显式 random_state 同种子重做一对（explicit_fit_a、explicit_fit_b、compare_explicit）；仍不相同则停，禁止排列对齐、改容差或挑选一份当通过。首次不一致须保留。[C11][C16][C17][N01]

## 执行性质、资源与停点

执行方第 0 步核本文件相邻 PASS 回执和实际摘要，核绑定入口及其依赖；列出与裁定矛盾的文件或观测。第 1 步按既有包装器首条 nvidia-smi，确认主机、输入身份、旧任务退出、目标目录未被占用；运行时保持 CUDA 隐藏、nice 19、idle I/O、单线程和附着日志。历史环境观察不代替当次条件。不得杀停他人作业。[C18][C19][N01]

每个长工序有人值守，消耗限原脚本的有界 CPU 调用，不占卡。连接超时不能推断远端退出，须只读查清本任务回执与进程后报告；不得重发或把工作留成无人值守作业。目录已存在时保留并报告，不能删除再跑。需要改执行入口则另存差异、记录摘要，科学输入和范围不变的工具修复依原纪律处理。[C02][C18][N01]

验收计划随交付，逐项注明检查源摘要、期望来源、正常案例及单字段反例：身份／次序不符须失败；输入摘要变化须失败；端点或中心单元素变化须不能判逐位一致；越界写入须不能被目录前缀或伪文件系统总豁免掩盖。执行方选择实现，本裁定不增加一轮纯计划审批。[N01]

本轮截止于成员与聚类交付。不得自动接续 GPU 验证、正式训练、守护进程、S1 数值实验或其他数据准入步骤；不得把聚类比对通过写成科学优越性结论。若出现未授权数据或新的任务外写入，受影响工序按纪律 A 停；两数据集互不等待无关的 GPU 修复。[C01][N01]

## 访问清单

以下与补充 03、04 的训练输入只读范围合用；本文件只恢复点名工序。补充 03 的宽目录条目仍受其正文更窄的训练数据范围约束。新增锚文件读权限确切列出；环境解释器／库沿补充 02 的只读环境许可，不能改环境。远端输出限这两个任务根内本工序新目录及 jobs 回执；不扩大到其他主机。[C20][C07][N01]

```access
READ | pc | T5\cl858_handoff_wayformer_review_4
READ | pc | T5\cl829_mtr_formal_training_entry
READ | pc | T5\cl213_womd_training
READ | pc | T5\cl722_mtr_trial_dispatch
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
READ | pc | T5\cl635_skills_release_active
READ | pc | T5\cl801_reviewer_tools_v5
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec
RUN | 241 | T5\cl829_mtr_formal_training_entry\exec\prepare_womd_membership_241.py
RUN | 241 | T5\cl829_mtr_formal_training_entry\exec\run_womd_membership_241.py
RUN | 241 | T5\cl829_mtr_formal_training_entry\exec\prepare_cluster_cpu_job.py
RUN | 243 | T5\cl829_mtr_formal_training_entry\exec\prepare_cluster_cpu_job.py
RUN | 241 | T5\cl829_mtr_formal_training_entry\exec\run_cluster_cpu_stage.py
RUN | 243 | T5\cl829_mtr_formal_training_entry\exec\run_cluster_cpu_stage.py
READ | 241 | /home/thsxw/mtr_formal_241
WRITE | 241 | /home/thsxw/mtr_formal_241
READ | 243 | /mnt/disk1/thsxw/mtr_formal_243
WRITE | 243 | /mnt/disk1/thsxw/mtr_formal_243
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/models/mtr/cluster_64_center_dict_6s.pkl
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/models/mtr/cluster_64_center_dict_8s.pkl
READ | 243 | /mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/models/mtr/cluster_64_center_dict_6s.pkl
READ | 243 | /mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/models/mtr/cluster_64_center_dict_8s.pkl
```

阅读关闭：管辖 r2／补充 01–05／旧恢复补充；本次四份交付、CPU 原请求与退出和完整日志／元数据；成员生成与回放、端点提取、拟合、比较及包装器的生产消费链。未验证：远端新执行、nuPlan 大文件独立复验、未来聚类；这些保留为消费或交付条件。[C03][N01]

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_scope\SUPPLEMENT_CL829_WRITE_SCOPE_RECOVERY.md | 2c2ee158faee4a880092000789e474323dcdf9ffe2be9e528056f3ee6127bfd0
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\DELIVERY_CL829_RECOVERY_CLOSEOUT.md | 8e546fee8009976318f87be9556ae794ad6fb4c9ace11597a3649508beefab29
C04 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_closeout\audit.stdout.txt | 27f103c0c17b9de51f13fc95e06069ac19076b8e8def7a2525eada2a06deaf10
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\DELIVERY_CL829_WOMD_ATTRIBUTION_RECOVERY.md | 81c0241303391ce9aabfa76b9a9894492d87981b5da31a73b1798e7679737733
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\DELIVERY_CL829_NUPLAN_MEMBERSHIP_RECOVERY.md | 1a4574efca98eef111c82618ac7e314fbe6a5a3a692071cec521023a1289e340
C07 | sha | T5\cl829_mtr_formal_training_entry\SUPPLEMENT_04_CL829_R2_TRAINING_ORDER.md | 17a220d516a81a02d105bd629e55208efc0f365df48661df13ab9cce0de523ba
C08 | exec | T5\cl829_mtr_formal_training_entry\exec\prepare_womd_membership_241.py | 31bdc9c05a4b259dce1b8ada456bdf8df7b490d4b4f653aefe7bb137399c2b6b
C09 | exec | T5\cl829_mtr_formal_training_entry\exec\run_womd_membership_241.py | c125f46b127f398bc0b9f26e51f9f4ffcc448c3472fc9b311bd76f6cd0876383
C10 | exec | T5\cl829_mtr_formal_training_entry\exec\prepare_cluster_cpu_job.py | c31423e6a39f46f9268e238e529423a7858db666ecd8cda31d4458110db639e3
C11 | exec | T5\cl829_mtr_formal_training_entry\exec\run_cluster_cpu_stage.py | 1072d03f4c2d3aba97638db569328692d76d63be770930cf4db6fe4022bbe021
C12 | line | T5\cl829_mtr_formal_training_entry\exec\build_membership.py | 84 | contains "seen_reference.intersection(ref_members)"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\build_membership.py | 120 | contains "result = write_rows"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\extract_cluster_endpoints.py | 26 | contains "file_sha256(order) != spec['order']['sha256']"
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\CLUSTER_CACHE_PLAN_CL829.md | 2b86172c0491a4aa5c5c352872ad73984478a2b43756928c8675da8fd6915e0f
C16 | line | T5\cl829_mtr_formal_training_entry\exec\run_cluster_cpu_stage.py | 58 | contains "bitwise_equal"
C17 | sha | T5\cl829_mtr_formal_training_entry\DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md | 2f57bffb7384b9d371c2f0f416a9d70a26a4b7cca09cd688662d1062873b89cd
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\run_durable_cpu_job.py | 0bce6f6ab34f1e87437ce7cba9e02fe200493633b367f8ca90e6471ebdd08186
C19 | server | 主机输入、环境与新输出位置符合本范围 | executor verifies in step 1
C20 | sha | T5\cl829_mtr_formal_training_entry\SUPPLEMENT_03_CL829_R2_ACCESS_BLOCK.md | d8e8a1eab5e83bdca27d45f40bda7ea44404a586b1cc06d3d1468727b91eeaa4
N01 | nocode | 本次范围处置与未来执行须满足的性质，不宣称未执行的候选已通过
```
