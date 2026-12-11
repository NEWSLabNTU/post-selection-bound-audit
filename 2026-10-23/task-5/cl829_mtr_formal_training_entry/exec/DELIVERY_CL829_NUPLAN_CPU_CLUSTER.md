# CL829 nuPlan CPU 意图点交付

Tier 1 - 错误聚类输入会改变后续 MTR 训练。保留源成员、绑定次序、单次端点缓存与两个独立拟合回执。
Action: none
写于 2026-12-02 03:15，采用 research-core、核对纪律 v4 与提交检查 v5，并按本轮 CPU 恢复补充执行。[C01][C02][N01]

243 的端点抽取、两次独立默认拟合和逐位比较均退出 0，比较回执的 bitwise_equal 为 true。两次拟合的 PID 分别为 3744902、3749541，比较于 03:14 台北时间完成。两份产物摘要相同，中心形状为 64×2，原默认对已通过，无需显式随机状态回退。[C03][C04][C05][C06][N01]

抽取复用了既有 705,832 行的成员成果，按 20261006 有序文件复算传入字节摘要，再逐条核训练 H5 的物理身份并抽取最终有效车辆未来位置。完成缓存包含 705,832 个 float32 端点。两次拟合各自消费同一缓存和次序摘要，使用种子 20261201 与 sklearn 1.7.2 的默认 KMeans。[C01][C03][C04][C05][C07][N01]

| 训练端点描述量 | 原 6 秒车辆锚点 | 本轮车辆锚点 |
|---|---:|---:|
| 平均最近中心距离（米） | 2.02385 | 1.28806 |
| 至少获千分之一端点选中的中心数 | 43 | 61 |

新旧平均距离比为 0.63644。上表描述的是已绑定训练端点上的几何距离和中心占用。6 秒与 8 秒原锚文件在抽取和两次拟合中按绑定摘要校验，原文件保留。新产物为 /mnt/disk1/thsxw/mtr_formal_243/cluster_v1/intention_A.pkl，与同目录 intention_B.pkl 的摘要均由两份拟合和比较回执给出。[C03][C04][C05][C06][C07][N01]

前提关闭：本轮 CPU 恢复、旧 nuPlan 成员生产结果与绑定、准备规格、抽取、两次拟合及比较的保存请求、回执与代码。训练路径由已保存的范围索引列明。底单为命令与输入规格核对，大文件字节在消费端核对，本机未转移大文件。目标 GPU 验证、正式训练和非训练数据保持在各自的原门槛。[C01][C02][C03][C04][C05][C06][C07][C08][N01]

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_closeout\SUPPLEMENT_CL829_CPU_RECOVERY.md | d0e09547c8565ae7c51b6e66d3a0390c40fb922a0cbb60dbaa01706bc47159bf
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\DELIVERY_CL829_NUPLAN_MEMBERSHIP_RECOVERY.md | 1a4574efca98eef111c82618ac7e314fbe6a5a3a692071cec521023a1289e340
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cpu_recovery_243_cluster_extract_v1_verify.txt | 63de7ae7929922035b5a13bf38ada248df52523fb645c36435436a5d8aad4864
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cpu_recovery_243_cluster_fit_a_v1_verify.txt | 2fa76a3dfcbaf1c2ab75185b00d4f44f71b66c972195c41cce3568519a975391
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cpu_recovery_243_cluster_fit_b_v1_verify.txt | d6d20261f8ff9a83b92ed06736f2aa86ac03336864b04ea0341b5c3746bcceaa
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cpu_recovery_243_cluster_compare_v1_verify.txt | b6ba9f65da2a45536cfe7d4ddff46ac0923576d15dd326cba56119ce767902f2
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cpu_job_243_cluster_prepare_v1\cluster_input_spec.json | 210697360f0acaa177692965085784bfdbfc483539988b71870dcc700794a0d8
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cpu_recovery_scope_both.json | 988ac4b95e5cb4d2cd6299755f7c8e7710a3c7871c6686c0c704057bb43d6ef5
N01 | nocode | 绑定生产与消费的观察记录和科学解释边界
```
