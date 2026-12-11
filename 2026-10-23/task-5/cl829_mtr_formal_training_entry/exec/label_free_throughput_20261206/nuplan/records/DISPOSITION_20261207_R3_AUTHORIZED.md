# r3 处置：经负责人授权的精度纠正，实测改用 r4（= r3 + 一行身份记录）

写于 2026-12-07T14:17:50+0800 之后（PC 时钟）。
Supersedes 旁边 ANOMALY_20261207_R3_NOT_FROM_THIS_SESSION.md 的定性（"非本会话产物"）与第 15–16 行的处置（"沿用 r2"）；那个文件保留不改。

## 1 负责人裁定

逐字保存在 records/OWNER_RULING_20261207_R3.txt。要点：
- r3 来自 12-06 17:35 审查（4）按负责人授权做的纠正：MTR 正式评估精度应为 FP32 matmul highest。
- 吞吐测试改用 r3，不用 r2。
- 若身份记录仍写 medium，按实际生效值改成 highest；只改记录与必要绑定，不改评估代码，不加测试。

## 2 依据核对（两处都支持 highest，未见矛盾）

- T5/cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md（sha256 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e）：
  - 第 318 行写"评估 highest、确定性"；
  - 第 319 行写"训练精度与评估 highest 分开"。
  - 这份文件是 HANDOFF_WAYFORMER_REVIEW_6_20261206.md 第 40 行列为 C06 的 Wayformer 计划；如负责人指的是另一版本，需按那一版重核这两行。
- T5/cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md（sha256 b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79）：第 1 节第 4 条（第 31 行）写"最高精度的 float32 矩阵乘、确定性算法"。

## 3 r3 的身份记录确实仍写 medium

- formal_model_tp.py 第 115 行把 formal config 的 float32_matmul_precision 写进 identity；142 CPU 干检（记录 2172，records/dry_tp_2_out.txt 第 10 行）读到的值是 "medium"。
- mtr_adapter_tp.py 的 make_adapter_formal 用 identity.update 把它并进运行身份。所以 r3 实跑时，SUMMARY 的 model 段会同时出现两个值：matmul_precision 为 highest，float32_matmul_precision 为 medium；torch 报告值为 highest。

## 4 改动：只改身份记录

- derived_r4/entry_tp.py（d4eb76487a8fca85ce8ceb31e0c18843b1a916f11ac163c25b42c41d230c1492）= r3 的 8dee3acd 加第 452 行：
  `built['identity']['float32_matmul_precision'] = 'highest'`
- 这个键只写进身份，没有任何计算读取它；读取它的只有验收脚本。
- 评估代码不变，与 r2/r3 逐字节相同：
  - formal_model_tp.py 25c3b171
  - mtr_adapter_tp.py 6580fd95
  - noise_tp.py c3336c94
  - readback_tp.py ddcdf890
  - dry_tp.py da5ec5d5
  - PLAN_TP_REAL.json 7fa5fb7d
- 训练配置自己的值（medium）仍在 formal config 里，由身份中的 formal_config_sha256（844b1be6）绑定。

## 5 必要绑定

- **包 r4**：
  - tools/build_package_r4.py（e72c032c）生成 records/PACKAGE_4.json，tar 为 738d36ab，deploy_tp_4.sh 为 28052544。
  - 142 记录 #2284 已部署到 /tmp3/thsxw_mtr_formal/throughput06_20261206/tree_4：tar OK，MANIFEST 27 个文件全 OK，DEPLOY_DONE。
- **启动脚本**：derived_r4/launch_tp_a1.sh（26faf563）。
  - 它与 derived_r3/launch_tp_a1.sh 只差两行 tree_3→tree_4。
  - status_tp_a1.sh 63bbfcba、probe_adm06_a1.sh 45a63f6a、fetch_tp_a1.sh 1d1cf857 都与 r2 相同。
  - 不直接用 derived_r3/launch_tp_a1.sh 的原因：它指向 tree_3，那里的 entry_tp.py 仍会写 medium；而原地改 tree_3 会使 PACKAGE_3.json 和 #2175 的部署记录失真。
- **验收**：tools/accept_tp_r4.py（f995dffd）只改 T1.4 一行，期望三处都等于 'highest'。
  - 用 r2 或 r3 的树跑，T1.4 都会 FAIL，因为会出现 medium。
  - 本次运行中，它替代 ACCEPTANCE_PLAN_TP_NUPLAN.md（d7c7aee5）里 T1.4 行的期望值；其余各行不变。
- **差异记录**：records/DIFF_r3_vs_r4_1.txt（0228f9c7）。
- **运行前摘要记录**：records/PRE_RUN_SHA_build_4.txt、records/PRE_RUN_SHA_deploy_4.txt。

## 6 未做与保留

- 按裁定没有加测试，也没有对新增那一行做排练。它在 real 分支上，第一次执行就是正式启动时；位置在 GPU 初始化之前。这与 r3 第 463 行的改动处境相同。
- 保持原样：r2（derived_r2、142 tree_2）、r3（derived_r3、142 tree_3）、ANOMALY 文件、PREP_REPORT_TP_NUPLAN_20261206.md（cb94b7ae）。
- 准备报告里"矩阵乘法精度为 formal config 的 medium"一句和 r2 的启动路径，由本处置替代；正式报告会写明。
- 启动条件不变：06 进入终态，且第 40 轮 checkpoint 与归档回执齐备后，发 derived_r4/launch_tp_a1.sh。
