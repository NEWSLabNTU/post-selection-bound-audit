# 补充 CL1020-30b：241 GPU1 共卡，负责人已裁定 [C01]

Tier 1 - 判错的代价是等待程序用错空卡判据：要么拟合结束后空等，要么在显存不够时进卡。恢复途径：P7 正式运行凭放行件，放行件要写明判据和余量的数值 [N01]。
Action: none [N01]

写于 2026-12-12 15:55，会话「科研（7）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\DELIVERY_P5B_CL1014_05_20261211.md` 的「Wayformer WOMD 缓存构建执行」[C02]。本件补充 CL1020-30a [C03]，30a 其余内容不变，访问块也照 30a [N01]。

## 1 负责人的裁定（原话见 C01）

- 241 GPU1 允许共卡 [C01]。
- 进卡判据：卡上没有我们自己的进程，且空闲显存不低于 P7 实测峰值加余量 [C01]。
- P7 第一段跑完后，报告实测速度 [C01]。
- 和别人共卡如果慢得太多，改回严格等卡空。这一步由统筹提出，负责人裁定；执行方不自行切换 [C01]。

## 2 执行方要做的

1. **等待程序只用上面这一种判据。** 30a 里要求两种判据都演练，现在只演练这一种。"卡上没有任何进程"那一种保留成参数，但不进入默认路径 [N01]。
2. **显存峰值和余量：**
   - 在演练或 P6 里实测 P7 的显存峰值，写明是在哪张卡、跑哪一段、批大小多少时测到的；
   - 余量由你给出数值，并说明依据（例如几次测量之间峰值的波动）；
   - 放行件按这两项写定判据的数值。这个数不要由等待程序自己估 [N01]。
3. **空闲显存不够时：** 等待程序继续等，定时复查，不动别人的进程。每次判定都写一行日志：时间、我们自己的进程数、空闲显存、判定结果 [N01]。
4. **第一段（正式 xy30 参照）跑完后报告：**
   - 这一段的实测耗时和处理速度（单位与分母写清楚）；
   - 跑的期间 waynecheng191 的进程是否一直在卡上，显存占多少；
   - 如果有独占卡时的测速，一并给出作对照；没有就写"没有对照" [N01]。

## 3 统筹这边

P7 放行件里会写进这条裁定，连同第 2 节第 2 条的峰值和余量。放行件交给你之前，先过审查工具 [N01]。

访问块与 30a 相同，下面照抄 [N01]。

SUPERSEDED-OK ssh_log.py 本线 241 的记录包装；ssh_log_cl447_s15.py 是 CL447 专用变体

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl1020_mtr_resume_release
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /mnt/evo/thsxw/womd_eval/wf_eval_inputs_cl1014
WRITE  | 241 | /mnt/evo/thsxw/womd_eval/wf_p6_cl1020
WRITE  | 241 | /mnt/evo/thsxw/womd_eval/wf_p7_cl1020
WRITE  | 241 | /home/thsxw/wf_p7_cl1020
```

```claims
C01 | ruling | T5\cl1020_mtr_resume_release\USER_INSTRUCTION_20261212_1554_241GPU1_SHARE.md | 5 | contains "241 GPU1 允许共卡"
C02 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\DELIVERY_P5B_CL1014_05_20261211.md | 23a506a711e277f40c8bb3cc6bbacd5cf9c260b85edfed36230d18896fcab9db
C03 | sha | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1020_30A_WFWOMD_PATHS_AND_ANSWERS.md | c46668b15486d1adf7f76a623b713ee65747fa3b6104357f8fbab3a857332af1
N01 | nocode | coordinator's instructions implementing the owner's ruling
```
