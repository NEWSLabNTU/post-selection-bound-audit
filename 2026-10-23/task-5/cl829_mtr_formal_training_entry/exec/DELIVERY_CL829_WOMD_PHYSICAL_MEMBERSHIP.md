# CL829 WOMD 物理成员与三份训练次序

Tier 1 - 错误人员映射会改变后续训练和聚类输入。保留源规格与原输出，用逐分片核对和三份次序摘要复核。
Action: none
写于 2026-12-02 03:03，依据 CPU 恢复补充、补充 04、核对纪律 v4 与提交检查 v5。[C01][C02][C03][N01]

241 的原样物理连接于 03:01 台北时间退出 0。100/100 个根的 CL211 参照数合计 486,484，MTR 合计 486,991，参照侧缺失零。根内与跨根重复守卫通过，MTR 额外的 507 个物理对象留在原构建，成员表按参照集合输出 486,484 条。[C04][C05][C06][N01]

同一成员表映射参照物理身份与记录键到 MTR 组名。输出根是 /home/thsxw/mtr_formal_241/membership_v1，四份清单的行数和 SHA-256 均在完整生产回执。每颗种子的清单均为 486,484 行。20261006 与 20261007 的参照重放逐位符合 CL213 已公布摘要，20261008 符合本任务此前同种子单独回放的摘要，缺少外部公布摘要的条件原样记录。[C02][C04][C05][C07][N01]

消费端核对 20261006 文件字节与生产回执的绑定摘要，并逐条核物理身份后抽取车辆端点。准备与抽取属于 CPU 补充允许的下一阶段，本文件记录成员产物，不预判后续 KMeans 或 GPU 验证结果。[C01][C04][C08][C09][N01]

前提为本轮 CPU 裁定、绑定的 WOMD spec、实际生产请求与退出、逐根标准输出与三份次序元数据、此前 AutoBot 回放摘要。范围索引列出 100 对实际输入路径和当前双方聚类规格，核了组成路径与授权的训练产物根。词法请求扫描只覆盖所存文本与解码程序，库内部不是完整 syscall 复验。四份大清单留在生产端，本机接收的是绑定结果和元数据。[C04][C05][C07][C10][N01]

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_closeout\SUPPLEMENT_CL829_CPU_RECOVERY.md | d0e09547c8565ae7c51b6e66d3a0390c40fb922a0cbb60dbaa01706bc47159bf
C02 | sha | T5\cl829_mtr_formal_training_entry\SUPPLEMENT_04_CL829_R2_TRAINING_ORDER.md | 17a220d516a81a02d105bd629e55208efc0f365df48661df13ab9cce0de523ba
C03 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cpu_recovery_241_womd_membership_full_v1_verify.txt | 05534692d9b32573959ea6e7b0b53242b810c0f762d1b2801f4f65823dd3484a
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cpu_job_241_womd_membership_prepare_v1\womd_membership_spec.json | e9a83c20b12890c41e975c0da978ff328a5e725c40fa647fb1e78248a8daa163
C06 | line | T5\cl829_mtr_formal_training_entry\exec\build_membership.py | 84 | contains "seen_reference.intersection(ref_members)"
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\records\womd_v2_replay_summary.txt | a5abc973fa0def96d7e251495ffeaea9b42bf355376f124ef4a8fdc1512bff04
C08 | line | T5\cl829_mtr_formal_training_entry\exec\extract_cluster_endpoints.py | 26 | contains "file_sha256(order) != spec['order']['sha256']"
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cpu_recovery_241_cluster_prepare_v1_verify.txt | 405f4fac122adb54057ee4313e18266096bb28ec33351d20c1812fbe50ed26e1
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cpu_recovery_scope_both.json | 988ac4b95e5cb4d2cd6299755f7c8e7710a3c7871c6686c0c704057bb43d6ef5
N01 | nocode | 本项生产观察、已核范围和交付限界
```
