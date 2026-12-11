# 复核记录 CL885：修订 02 r5 签字稿，新增键列已落实，可以签

级别 1 - 对签字稿新增一列的文档复核；判断写错的代价在演练 A 里暴露。签字是负责人的动作，本件不代替签字，也不放行候选重建、演练 A 或正式访问。
Action: none
写于 2026-12-04 17:07，统筹会话「科研（2）」。收件：负责人；副本给会话「AutoBot WOMD读真值审查」。[N01]

## 1 复核范围

逐行读了 r5 相对 r4 的全部差异 [C01][C02]，并回代码核了行号映射所依据的事实。r4 及之前已复核的部分沿用 CL883、CL884 的结论 [C03][C04]，没有重读。[N01]

## 2 核对表

| 项 | 出处 | 结果 |
|---|---|---|
| 逐场景臂收益表追加一列，写明列名、位置与现有列前缀 | r5 第 57 行 [C05] | 落实 |
| 核返回的是替换子菜单内的序号，写盘前换成原账本完整动作序列里的零基行号 | r5 第 59 行 [C06]；核内确在替换行的子集上取序号 [C07] | 落实，与代码相符 |
| 未出手按出手标记填固定空值，不由收益推断 | r5 第 59 行 [C06] | 落实 |
| 披露类别 | 规格把动作、索引、顺序列为无标签键 [C08]；r5 把该列明确加进封闭清单 | 落实 |
| 验收行：行号错开一位、未出手却有有效行号，都必须被拒 | r5 第 120 行 [C09] | 落实 |
| 现有列不变 | r5 的不变性一行改为“投影回原列后逐项相同” [C01] | 落实 |

## 3 结论

r5 可以签。[N01]
留给演练 A 的两件事不变：冻结核经调试参数取数时核内末尾的内存读数；本列在一个子菜单序号与完整行号不同的出手场景上对得上。[C01]

## 4 签字之后

负责人签字并把 r5 推送留时间戳，原冻结的规格 v0.3 与 dev34 一并留档；候选在 dev34 上重建一次；审查会话交 241 的演练 A 放行材料；A 与正式访问各自由负责人另行放行。正式读取之前的两份启动前文件另交。翻模态的分组读法由会话「模态翻转做强」写进读取前的登记补充文本。[N01]

```claims
C01 | sha | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 3f0745eabdc85201bdd2d833b28a21a1702727a2d9195341272537e0ceca26d1
C02 | sha | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r4_CL883_SIGNATURE_CANDIDATE.md | 884ec6bdf1b0ab99cbc9f1b410c64f3917a0a50862b656bf5a55aa21a52fe5dc
C03 | sha | T5\cl883_keyan2_final_review_amendment_02\REVIEW_CL883_AMENDMENT_02_r3_b.md | 16a185dc7fabf718b87cad27236b5700792282144ad0b254b2fd0353c041d68c
C04 | sha | T5\cl884_keyan2_confirm_amendment_02_r4\CONFIRM_CL884_AMENDMENT_02_r4.md | 63e7c685151450bab6349159ab990d7132780bc91699867e88591e985c61bb50
C05 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 57 | contains "S_F0_action_row"
C06 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 59 | contains "zero-based index within the replacement submenu"
C07 | line | T5\cl436_womd_reader_implementation\s12\records\cl875_a_prep\candidate\dev34\cl298\cl259_core.py | 165 | contains "row = dh[p_][sw]"
C08 | line | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md | 437 | contains "label-free keys (scenario, seed/ledger, action, fold, indices, ordering)"
C09 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 120 | contains "Shift the key by one row"
N01 | nocode | 统筹会话的复核范围、结论与次序；对代码与条文的断言都另有 C 类引用
```
