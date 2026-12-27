# 补充 01（批准 CL1149）：08 主证书 B 部的判据，负责人已同意

Tier 1 - 判错的代价：08 主证书 B 部若与正式账本的机器不逐位一致而没有被发现，08 的证书与孪生都不可比；恢复途径：B 部是无标签前向，可重算 [N01]。
Action: none

写于 2026-12-14 00:47，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 CL1138 的会话（MTR WOMD 执行）[C01]。本件只加一条判据；批准 CL1149 的其余内容，包括按摘要批准的四个文件，都不变 [C02]。

## 判据

- 负责人同意的判据：08 孪生开算前重算的 32 窗必须逐位相同；若不同，08 主证书的 B 部要重算 [C03][C04]。
- 批准 CL1149 第 3 节已经写了“有一窗不同即停下报告、08 的孪生不开算” [C02]。本件补上后果：**不同时，B 部（3645 至 5858 窗）作废重算**，在与 08 正式账本同一台机器上算，或在先通过单动作逐位核对的机器上算 [N01]。
- 重算是无标签前向，属于已有授权范围；但开算前把在哪台机器、哪张卡、预计用时报我，我排卡 [N01]。
- 32 窗全同：B 部照用，回执按批准 CL1149 第 3 节分 A、B 两部写 [C02]。

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\DELIVERY_CL1138_S06_LEG_241_GPU1_20261214.md | 17a79df5de27ea0cce3f3a9cb45f22d82fb7dd258e5ead39bc1a76d272613dd2
C02 | sha | T5\cl1149_approve_mtr_womd_s06_241_gpu1_waiter\APPROVAL_CL1149_MTR_WOMD_S06_241_GPU1_WAITER_AND_LAUNCHER.md | b9edfd40c0a4a2b1a4e3cc91162ca4d257ed40712074c0d4f642381cb63df0ba
C03 | line | T5\cl1150_supp01_cl1149_owner_criterion_s08_cert_part_b\USER_INSTRUCTION_20261214_0041_S08_CERT_PART_B_CRITERION.md | 7 | contains "同意"
C04 | line | T5\cl1150_supp01_cl1149_owner_criterion_s08_cert_part_b\USER_INSTRUCTION_20261214_0041_S08_CERT_PART_B_CRITERION.md | 5 | contains "这 32 窗必须逐位相同；要是不同，08 证书的 B 部就要重算"
N01 | nocode | 统筹的决定、要求与范围说明
```