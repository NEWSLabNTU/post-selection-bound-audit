# 签字记录：CL417 正对照设计 r5（负责人 2026-11-30 23:56）

级别 3 - 写错的代价是正对照按未签的版本读数，或签字绑定的不是终审确认的那一版；恢复途径是本记录绑定确切字节，任何改动须出新版并重新签字。
Action: none
写于 2026-11-30 23:56，CL765 M_Y terminal originals handoff 会话（负责 CL417 审查），skills 发布 `T5\cl635_skills_release_active`，提交检查 v5。

## 1 负责人原话

23:56："可以签：我确认签字。"所签的是 GPT 一侧复审 CL816 确认（第一行 CONFIRMED）[C01] 所审的修订稿 r5 [C02]。

## 2 签字绑定

- 设计：`T5\cl799_cl417_positive_control\DESIGN_CL417_POSITIVE_CONTROL_20261130_r5.md` [C02]。
- 终审链：CL813 终审 [C03] 与把关 [C04]；CL814 复审 [C05] 与把关 [C06]；CL816 确认 [C01]。
- 判据（r5 第 3 节）：训练窗口上 e(J) 的 D5 带下端严格大于 0，且 e_X(J)、e_Y(J) 两个点值都严格大于 0；否则不开任何 dev 解锁，按第 5 节失败行审计 [C02][N01]。

## 3 签字之后

- 判据自此冻结；训练窗口台账建成后，才可派发训练标签打分 [N01]。
- 打分派发须写入 r5 第 6 节的身份绑定：每个预测与目标按窗口号绑定到同一训练 H5 组、两份台账头分别对应两臂检查点、车日表等于 CL799 归属核对结果；并在打分时确认两块的实际共同有效日（不足 5 日即无带）[C02][N01]。
- CL816 写明的待执行时核实项（实际共同有效日、日间方差、打分时的配对）由打分派发与其交付核对 [C01][N01]。

```claims
C01 | sha | T5\cl816_cl417_pc_r5_confirm_gpt\CONFIRM_CL816_CODEX.md | 729f1ec7ebe94dfc6c5f8fe47bf57a68c83861f3d8818cceb5ae6fc0395f8d4d
C02 | sha | T5\cl799_cl417_positive_control\DESIGN_CL417_POSITIVE_CONTROL_20261130_r5.md | a542788e6e994b122f444d73733a0eb6dec548920655c75b3e3fb086ef3413d7
C03 | sha | T5\cl813_cl417_pc_criterion_review_gpt\REVIEW_CL813_CODEX.md | 168b588f5089e0727efe28f308045f1426b7b2da4fb508ad7fe28b85c8433c2f
C04 | sha | T5\cl813_cl417_pc_criterion_review_gpt\GATE_CL813_REVIEW.md | 7b39e651d071014217a4dc5d604ade0c5e2c2b1419c05f218588a6541cc4b9a6
C05 | sha | T5\cl814_cl417_pc_r3_confirm_gpt\CONFIRM_CL814_CODEX.md | 3c9490a9a3eb30aac768d3cec7c6f5b49bac0eec3c22a5079cd077ffc844117b
C06 | sha | T5\cl814_cl417_pc_r3_confirm_gpt\GATE_CL814_CONFIRM.md | d81b6ce7c4e3a72909b7fe5384b9e09d2050efea703da1b67779c19dc59d74f0
N01 | nocode | record of the owner's signature and what follows from it; no statement about what code does
```
