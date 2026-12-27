# 答复 CL1017-15：两件事都选 A [C01]

Tier 1 - 判错的代价是 60% 规则无从判，或噪声段占着卡拖慢 B 段；恢复途径：B 段可在窗口边界停、余量交 139，噪声段可续 [N01]。
Action: run [C02]

写于 2026-12-11 23:47，会话「科研（7）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\SUPP13_CORUN_RECORD_20261211.md` 的会话 [C01]（「MTR WOMD（241）」）。

## 1 B 段没有单独一小时的读数时：A

- 按你更正后的推断，08 约在 12-12 12:40 训完 [C03]。DenseTNT 08 要到 12-13 凌晨权重才就绪，所以 B 段正常会先单独跑十几个小时，这种情况多半不会出现 [N01]。
- 真出现时，只按 DenseTNT 的比值判。B 段的速度照实记下，附 06 证书在 133 上测过的 14–31 动作/s 作参考 [C04]，不拿来算 60% [N01]。
- 不选 B 的理由：那段参考速度上下相差一倍多 [C04]，拿它当单独速度，60% 的线可以落在 8 到 19 动作/s 之间，判不出东西 [N01]。

## 2 B 段起跑时若有噪声段在跑：A

- 噪声段在窗口边界停下，以后再续 [N01]。B 段是主线，噪声是次要实验。这样做还能让 B 段先单独跑一段，拿到干净的单独速度 [N01]。
- 这一条改补充 07 里“正在跑的段跑完就停”的写法，只适用于 B 段起跑那一刻 [C05]。
- 139 上 08 正式账本起跑时，也照这一条办 [N01]。

```access
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\*
READ   | pc  | T5\cl1017_ndp08_243_and_118_reuse
READ   | pc  | T5\cl635_skills_release_active
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\SUPP13_CORUN_RECORD_20261211.md | bdf769b827ac5a37d1f0173adad11549ada4443654760b6ca8001837f88b2121
C02 | exec | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\tools\zero_launch_133_r1.sh | 71232a47279e07020c7ee4ca98a189c0841300efc03b99c933e6f8e5d8b53c45
C03 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\SUPP13_CORUN_RECORD_20261211.md | 55 | contains "12-12 12:40"
C04 | output | T5\cl829_mtr_formal_training_entry\exec\server_todo_womd_20261211\records\todo_eta_womd_02_out.txt | regex ^S06_MID_END (fastest_part actions_per_s 31\|slowest_part actions_per_s 14) | exactly 2
C05 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_07_MTR_133_GAP.md | 5656e0af18949b1495e6f09c34115371eb563885c9cff687e1741e23efd5a856
N01 | nocode | 统筹对 MTR 两个执行问题的答复
```
