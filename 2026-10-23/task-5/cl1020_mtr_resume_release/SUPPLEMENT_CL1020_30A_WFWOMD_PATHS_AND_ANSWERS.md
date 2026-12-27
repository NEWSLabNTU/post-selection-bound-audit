# 补充 CL1020-30a：补齐访问路径，答复三个问题 [C01]

Tier 1 - 判错的代价是 P6、P7 读写到错的位置，或 P7 的产物与模块要求对不上；恢复途径：本件只授权准备、演练与挂等待程序，正式运行各有放行件 [N01]。
Action: run [C02]

写于 2026-12-12 15:52，会话「科研（7）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\DELIVERY_P5B_CL1014_05_20261211.md` 的「Wayformer WOMD 缓存构建执行」[C03]，回应它 12-12 15:33 对派发 CL1020-30 的停报 [C01]。

## 统筹的错

派发 CL1020-30 的访问块没有列 142 与 241 的路径，也没列 CL807、CL308 和模块草稿，你停下是对的。你读了访问块之外的 PC 文件，原因在我，不算你违规 [N01]。

## 1 三个问题

1. **正式 xy30 参照：算在 P7 放行里，不单独放行。**
   - 模块写的是"逐种子依同一生产者对齐正式 xy30 参照"[C04]，参照本来就是 P7 生产者的一部分。
   - 零幅正式前向放在 P7 的第一段先跑，这一段属于主线 [N01]。
2. **只做模块规定的那一版：** 每颗 4 + 4 + 2，三颗共 30 套 [C04]。
   - CL807 的 R、S 两版是 Wayformer nuPlan 的做法，两版合计每颗 20 份 [C05]，WOMD 模块没有要求。
   - 拿 CL807 的代码来用时，取与模块定义相同的那一版。你说的 R 版如果就是这一版，照做；对不上就停下报告 [N01]。
   - **先后照负责人 12-11 19:27 的原则** [C06]：
     - 先跑正式 xy30 参照；
     - 再跑 0.1 m 那几套：N1:0.1、N1b:0.1、N2:0.01、N2:0.1；
     - 最后跑大振幅（0.3、1.0、3.0 m）。
3. **GPU1 上别人的进程：** 等负责人裁定。
   - 等待程序把空卡判据做成放行件里的一个参数，两种都先演练：
     - "卡上没有任何进程"（派发原文）；
     - "没有我们的进程，且空闲显存不低于实测峰值加余量"。
   - 放行件写哪一种，等待程序就照哪一种 [N01]。

## 2 路径

| 用途 | 主机 | 路径 |
|---|---|---|
| P6 读：06 检查点、配置、训练代码 | 142 | `/tmp3/thsxw_wf/womd_v1`（只读）[C07] |
| P6 落点 | 241 | `/mnt/evo/thsxw/womd_eval/wf_p6_cl1020` |
| P7 输出与等待程序 | 241 | `/mnt/evo/thsxw/womd_eval/wf_p7_cl1020`；`/mnt/evo` 空间不够时改用 `/home/thsxw/wf_p7_cl1020`，并在交付里写明 [N01] |
| 放行件约定位置 | 241 | `/mnt/evo/thsxw/womd_eval/wf_p7_cl1020/RELEASE/` [N01] |
| P5 输入 | 241 | `/mnt/evo/thsxw/womd_eval/wf_eval_inputs_cl1014/out`（只读）[C03] |
| CL807 | PC | `T5\cl807_wayformer_noise_production` [C05] |
| wfledger 包 | PC | `T5\cl1001_wayformer_s07_s08_f3_scoring_prep\records\bundle_s07\candidate_01\wfledger`。两份副本都在访问块里，先比摘要；不同就报告 [N01] |
| CL308 | PC | `T5\cl308_womd_noise_controls_presealing` [N01] |
| 模块 v0.4 草稿 | PC | `T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md` [C04] |

## 3 时间

04:00 交不齐，就分两批交：
- 第一批：06 的 P6 放行包，加上正式 xy30 参照那一段的放行包；
- 第二批：其余各套。

先保证拟合一结束，241 GPU1 就能跑正式参照 [N01]。

SUPERSEDED-OK ssh_log.py 本线 241 的记录包装；ssh_log_cl447_s15.py 是 CL447 专用变体

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl807_wayformer_noise_production
READ   | pc  | T5\cl308_womd_noise_controls_presealing
READ   | pc  | T5\cl443_wayformer_plan_v0_3
READ   | pc  | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\records\bundle_s07\candidate_01\wfledger
READ   | pc  | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\records\bundle_s08\candidate_01\wfledger
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | pc  | T5\cl471_wayformer_training\remote\ssh142.py
WRITE  | pc  | T5\cl471_wayformer_training\remote\ssh142_log\*
READ   | 142 | /tmp3/thsxw_wf/womd_v1
READ   | 241 | /mnt/evo/thsxw/womd_eval/wf_eval_inputs_cl1014
WRITE  | 241 | /mnt/evo/thsxw/womd_eval/wf_p6_cl1020
WRITE  | 241 | /mnt/evo/thsxw/womd_eval/wf_p7_cl1020
WRITE  | 241 | /home/thsxw/wf_p7_cl1020
```

```claims
C01 | sha | T5\cl1020_mtr_resume_release\DISPATCH_CL1020_30_WFWOMD_P6_P7_ARM_241GPU1.md | 96ef0939d4a86f39828ebaf78f616f7c456c961bc02773e0f523ab22fbaec908
C02 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C03 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\DELIVERY_P5B_CL1014_05_20261211.md | 23a506a711e277f40c8bb3cc6bbacd5cf9c260b85edfed36230d18896fcab9db
C04 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 142 | contains "三颗共 30 套"
C05 | line | T5\cl807_wayformer_noise_production\DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r4.md | 47 | contains "R 与 S 是两份逻辑产物"
C06 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1927_NOISE_PRIORITY.md | 5 | contains "先把论文主线，结论主句给做好，再补充辅助实验"
C07 | output | T5\cl992_wayformer_womd_training_package\s3_exec\line_todo_20261211\TODO_SERVER_CL992_TO_1229.md | regex /tmp3/thsxw_wf/womd_v1 | exactly 3
N01 | nocode | coordinator's answers and paths
```
