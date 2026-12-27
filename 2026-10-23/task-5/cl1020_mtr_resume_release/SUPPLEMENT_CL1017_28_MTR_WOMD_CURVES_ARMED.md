# 补充 CL1017-28：133、139 在 08 的 0.1 m 噪声之后，接着布防大振幅曲线 [C01]

Tier 1 - 判错的代价是两台卡在噪声跑完后又空着，或曲线按错的幅度或次序跑；恢复途径：噪声段可补，不读标签，不碰主线账本 [N01]。
Action: run [C02]

写于 2026-12-12 15:15，会话「科研（7）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\SUPP22_23_RECORD_20261212_r2.md` 的「MTR WOMD（241）」会话 [C01]。

## 1 依据

负责人 12-11 19:27 的裁定：噪声和三条大振幅曲线都不删，排在主线之后 [C03]。

## 2 要你做的

1. **先核登记：** 在 MTR WOMD 的登记条文（附录 W 及其继承的噪声对照登记）里，查明大振幅曲线的幅度、随机编号与读法。
   - 能从条文读出就照做；
   - 读不出、或现有噪声入口不支持这些幅度，就停下报告，不要自己定 [N01]。
2. **布防：** 在 133、139 现有的 tmux 等待队列里，接在 08 的 0.1 m 噪声之后排上曲线。
   - 先 07，再 06，再 08 [N01]；
   - 段计划与领段照 0.1 m 的做法 [C02]；
   - 起段前照旧做零幅 32 窗核对，全部相同才起 [C04]。
3. **先预检：** 布防前在 CPU 上预检一遍，演练覆盖一个"幅度读错时拒绝"的情形 [N01]。
4. **回报一次，写清：**
   - 每台卡排上的顺序；
   - 每段的预计时长，按 0.1 m 的实测外推，并写明这是外推 [N01]。

## 3 不变

- 不读标签，不打分 [N01]。
- 主线（08 的正式账本、证书及其读回）优先 [C03]。
- 删除照补充 25，要有负责人写明主机和路径的原话 [C05]。

```access
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\*
READ   | pc  | T5\cl1017_ndp08_243_and_118_reuse
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\SUPP22_23_RECORD_20261212_r2.md | a8cbef7f57621bbd58afd9d04766e7078cad04f58b228bb8edb7437bfee5c466
C02 | exec | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\tools\noise_driver_r5.sh | c27dca0eb68d1e2d4e6e87dd366ce69d3d2a00698f8f4c4e7954b88518e2bfe6
C03 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1927_NOISE_PRIORITY.md | 5 | contains "先把论文主线，结论主句给做好，再补充辅助实验"
C04 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_14_MTR_139_NOISE.md | 694f0aa63d5cc824e4fb0e8d8d851547df458e31b98256c445fd55e923366f99
C05 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_25_SERVER_DELETE_RULE.md | 9998a9f460b47f5cfc41ca4eb952062c3d807a6a52b35948ca4b326e9ab3b731
N01 | nocode | coordinator's arming order for the large-amplitude curves
```
