# 签字记录：Wayformer 修订 03 r10 与设计页 r10（负责人 01:29）

Tier 3 - if this is wrong, the registered packing clauses are not the bytes the owner signed; recovered by the digest check below before the first Wayformer ledger is built.
Action: none
Written 2026-11-30 01:30 by the CL779 reviewer. The signature is recorded here, outside the files it binds.

## 1 负责人原话

"签字：Wayformer 修订 03 r10 与设计页 r10，按以下精确字节；MTR 条款 r5 不签，随 MTR 设计页 r10 签。"

## 2 签字所绑的字节

- 修订 03 r10 [C01]，与 v1.0（405f50ad…）、修订 01（756e5335…）一起适用（见修订第 3 行）。
- 设计页 r10 [C02]。
- 签字时连同签下的审查方选择（签字请求 [C04] 第 2 节，以及 01:21 裁定记录 [C05]）：正式账本窗口内满 128 个一组，末组为余数（审查方的选择）；r4 第 7 节第 2、3、4 条留到 7b；WOMD 不在本修订内；事先界只覆盖第 5.1 节九项读数；三轴发表口径；误差半径失败的处理按 r10 第 5A 节第 2 条。
- 不在签字范围内：MTR 条款 r5 [C06]，仍是草稿，随 MTR 设计页 r10 签。

## 3 签字前的核对（项、来源、结果）

| # | 项 | 来源 | 结果 |
|---|---|---|---|
| 1 | 两份文件盘上摘要等于负责人所写 | [C01][C02] | 成立（01:29 重算） |
| 2 | r9 到 r10 只有两处差异：标题、第 5A 节第 2 条 | diff；CONFIRM9 [C03] 第 5 行 | 成立 |
| 3 | 复审结论 CONFIRMED，无 MUST | [C03] 第 1、7 行 | 成立 |

## 4 之后

- 执行方实现规格（下一份交付）要绑定 [C01] 的摘要；规格须写明误差半径怎么推导、记录逐窗最佳动作 ID、半径的独立回执。
- MTR 设计页 r10 并入条款 r5（届时改成绑定 [C01]），并核对概率加权 ADE 用 64 路概率是否与 MTR r9 登记的口径一致。

```claims
C01 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
C02 | sha | T5\cl779_wayformer_amendment_03_packing\DESIGN_WAYFORMER_AMENDMENT03_PACKING_20261130_r10.md | fb14ccc9343028a34d4976f769ac317ef1328e48ed0e7188694becb8cfe6af03
C03 | sha | T5\cl779_wayformer_amendment_03_packing\CONFIRM9_CL779_CODEX.md | daf69f8c9cb09f4746c52d20f46fe9f18dc44c1600f6dd06696bd799a1ea4bda
C04 | sha | T5\cl779_wayformer_amendment_03_packing\GATE_CL779_CODEX_CONFIRM8_AND_SIGN_REQUEST.md | 9923d625ca2527cd1a06dd4f520b9d069237b21ccb99270a495fd318598cbab8
C05 | sha | T5\cl779_wayformer_amendment_03_packing\RULINGS_2026-11-30_0121_amendment03_sign_prep_r2.md | 00b26e693ac52c8d8cc1ae2bec4d077eb6cec87a716ee3c0e3f11f72a5e9975d
C06 | sha | T5\cl779_wayformer_amendment_03_packing\MTR_PACKING_CLAUSES_FOR_DESIGN_R10_DRAFT_r5.md | 756eb75b739975b750b0c67bd90edf89c752568f4cfb2837e34dca97708372e1
```
