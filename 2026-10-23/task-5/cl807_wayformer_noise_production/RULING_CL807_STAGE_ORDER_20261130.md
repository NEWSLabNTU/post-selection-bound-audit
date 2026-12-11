# CL807 裁定记录：第七闸构造部分其余子项与噪声长跑的次序

Tier 2 - 记错的代价是长跑放行引用了负责人没有说过的条件，或漏写阶段次序偏离；恢复途径是放行前对照本记录与负责人原话。
Action: none
写于 2026-11-30 20:27，审查会话“Wayformer装批修订审查(2)”。依据：审查方核对记录 [C01] 第 4 节的待裁项、生产派发 r3 [C02] 第 2.2 节。

## 裁定的内容（负责人 2026-11-30 20:26 原话）

1. “裁定：不等。第七闸构造部分中依赖 CL152、CL168 和分析代码 Wayformer 版的子项，在噪声代码冻结前、任何噪声真值读取前通过；放行记录写明这是相对规格第 62–64 行阶段次序的偏离。”[C03][C04]
2. “N1/N1b 存六模态 30 帧轨迹加概率和 Top-1（规格第 124 行），N2 按正式账本完整保存，登记的噪声读数都能从中算出，不会因缺字段而重跑。”[C05][C06]
3. “确认派发照发。”[C07]

## 审查方补充（待确认）

- 噪声长跑的放行记录引用本记录第 1 条，并列出这几个子项的名称：CL168 迁移规则、S/R 两版与 T′、S′ 的比值及 NA 规则、判读规则。
- Codex 确认轮若指出审查方对 MUST 1 前半的反驳有一步不成立，审查方带着该意见回到负责人，不自行改变本裁定。

```claims
C01 | sha | T5\cl807_wayformer_noise_production\GATE_CL807_CODEX_REVIEW.md | b6c2d12fc6b41cd291cf1d36ab685783041ace8493978a11b94d31963f2fbe69
C02 | sha | T5\cl807_wayformer_noise_production\DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r3.md | 87de1aa31bedeb613231e66e15be6cb08bdd330f2e7fac1f5bbec4df7f8d7011
C03 | line | T5\cl286_noise_controls_execution\SPEC_CL286_v0_3.md | 62 | contains "P、T、U、K、伪真值。实测数据只需正式缓存"
C04 | line | T5\cl286_noise_controls_execution\SPEC_CL286_v0_3.md | 64 | contains "封存后签署代码冻结记录"
C05 | line | T5\cl286_noise_controls_execution\SPEC_CL286_v0_3.md | 124 | contains "float32 六模态 `probs`、int16 `top1`"
C06 | output | T5\cl788_wayformer_ledger_stage_b\records\s20261006_formal_first_readback\formal_header.json | regex "store":"full" | exactly 1
C07 | sha | T5\cl807_wayformer_noise_production\DISPATCH_CL807_CODEX_CONFIRM_r3.md | 58f8895f8d786877dcdb8209afbe62dd8c5e2de670aea1d61ad69a9659ffdeeb
```
