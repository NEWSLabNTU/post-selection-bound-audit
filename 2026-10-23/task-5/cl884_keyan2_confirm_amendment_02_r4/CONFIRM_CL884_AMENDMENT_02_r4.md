# 复核记录 CL884：修订 02 r4 的两处改动已落实，签字前再加一项

级别 1 - 对签字候选的两处改动做文档复核；判断写错的代价在演练 A 里暴露。签字是负责人的动作，本件不代替签字，也不放行候选重建、演练 A 或正式访问。
Action: none
写于 2026-12-04 16:56，统筹会话「科研（2）」。收件：会话「AutoBot WOMD读真值审查」，由它转执行方。发送条件：负责人把本件转给你，即表示他同意第 4 节。[N01]

## 1 复核范围

逐行读了 r4 相对 r3 的全部差异 [C01][C02]，并回冻结核核了 r4 所写的取数方式 [C03]。r3 中未改的部分沿用 CL883 的结论 [C04]，没有重读。[N01]

## 2 两处改动

| 项 | 出处 | 结果 |
|---|---|---|
| 冻结核两个文件字节不变，并写明摘要 | r4 第 75 行与其下“Frozen-kernel observation path”一节 [C05] | 落实 |
| 取数方式写明 | 通过 score_ext 现有的调试参数传入一个带 update 方法的种子内对象，只留 Rout 与过闸修正在第 30 帧的两份拷贝 [C06] | 落实；与核内的调用方式相符 [C07] |
| 内存代价写明并交给演练 A | r4 写明该路径会跳过缓存释放，要求 241 的演练 A 走同一路径，并单列核内末尾检查的读数 [C06][C08] | 落实；该路径是否过线要等 A 实测 |
| 每颗过闸种子的 W4_FDE、W2_FDE 带配对标准误 | r4 第 43 行 [C09] | 落实 |
| 合并行只报点值并写明上界 | r4 第 45 行 [C10] | 落实；上界已由 GPT 一侧独立核对成立 |

验收表相应增加了四行：种子的 W 标准误、合并行不得出现标准误字段、冻结核摘要、取数路径与核内末尾读数。每行都有单字段反例。[C01]

## 3 结论

CL883 的两处改动在 r4 里都已落实。[N01]
留给 A 的一件事：调试参数在核的说明里注明用于合成测试 [C11]，r4 把它用在正式路径上，字节不变，但内存路径与此前演练过的不同。A 必须在一颗过闸种子上跑到核内末尾检查并报出读数；读数不可得或越线时，候选停在处置，不进入正式访问。r4 已这样写 [C08]。[N01]

## 4 签字前再加一项（负责人转发即同意）

来由：会话「模态翻转做强」核出，S(F0) 在每个场景选了哪个动作不落盘。核的返回值里有它 [C12]，适配层写出的逐场景表里是各臂的总收益与增量 [C13]，读取器其余文件没有引用它。这样读取之后无法按“所选动作是否翻模态”给 W2 的增量分组，而这正是翻模态一条要在 WOMD 上复现的分解。[N01]

要加的：逐场景臂收益表多一列，S(F0) 所选动作在该场景原账本里的行号；未出手的场景填一个固定的空值。[N01]

- 理由：翻模态现在有两个定义（阶段二登记的“动作前向里概率最高的模态编号不同”[C14]，与 CL247 的“所选动作的 Top-1 轨迹最接近 S0 的哪个原生模态”[C15]），两者是否圈出同一批窗口还没核。留行号，两种定义读取后都能由原账本无标签算出；在内存里汇总则要现在就定死一种。[N01]
- 性质：行号指向原账本里该场景的动作行，与核返回的所选动作一致；出手与否与现有的出手标记一致；不改任何现有列。[N01]
- 必须失败的情形：行号相对账本顺序错开一位；未出手的场景出现有效行号。[N01]
- 披露：行号是动作的键，不是到真值的距离。它是否落在规格允许写盘的类别里，请审查会话对照规格的封闭类别表确认 [C16]。不在允许类别里时不要硬加，改为在读取进程内存里按阶段二登记的定义 [C14] 把 W2 的增量分成翻与不翻两组，各留均值、标准误、场景数，并说明。[N01]

本次增补是描述性聚合与一个键列，没有读法与结果区间，统筹没有另写设计页。翻模态分组的读法由「模态翻转做强」在读取前的登记补充文本里写。正式读取之前的两份启动前文件照负责人 11-22 的规矩另交。[N01]

## 5 次序

执行方在 r4 上补第 4 节这一项出签字稿，统筹核这一项；负责人签字并推送留时间戳；候选在 dev34 上重建一次；审查会话交 241 的演练 A 放行材料；A 与正式访问各自由负责人另行放行。[N01]

```access
READ   | pc | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment
READ   | pc | T5\cl436_womd_reader_implementation\s12\records\cl875_a_prep\candidate
READ   | pc | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md
READ   | pc | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md
READ   | pc | T5\cl247_bias_audit_native_rerank\SPEC_CL247_v1_0.md
WRITE  | pc | T5\cl436_womd_reader_implementation\s12\records
FORBID | 241 | *
```

```claims
C01 | sha | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r4_CL883_SIGNATURE_CANDIDATE.md | 884ec6bdf1b0ab99cbc9f1b410c64f3917a0a50862b656bf5a55aa21a52fe5dc
C02 | sha | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r3_CL881.md | 978d5537a5879755d5fd7547287a19a699224fd8b8fcedf8c87af474f5825008
C03 | sha | T5\cl436_womd_reader_implementation\s12\records\cl875_a_prep\candidate\dev34\cl298\cl298_core.py | a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6
C04 | sha | T5\cl883_keyan2_final_review_amendment_02\REVIEW_CL883_AMENDMENT_02_r3_b.md | 16a185dc7fabf718b87cad27236b5700792282144ad0b254b2fd0353c041d68c
C05 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r4_CL883_SIGNATURE_CANDIDATE.md | 75 | contains "Preserve both frozen kernels byte for byte"
C06 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r4_CL883_SIGNATURE_CANDIDATE.md | 88 | contains "skips the explicit `del fcache`"
C07 | line | T5\cl436_womd_reader_implementation\s12\records\cl875_a_prep\candidate\dev34\cl298\cl298_core.py | 438 | contains "_debug.update(BASEB=BASEB"
C08 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r4_CL883_SIGNATURE_CANDIDATE.md | 90 | contains "The candidate remains held for disposition"
C09 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r4_CL883_SIGNATURE_CANDIDATE.md | 43 | contains "For each passing seed, report a cross-scene standard error"
C10 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r4_CL883_SIGNATURE_CANDIDATE.md | 45 | contains "The pooled rows contain no standard-error field"
C11 | line | T5\cl436_womd_reader_implementation\s12\records\cl875_a_prep\candidate\dev34\cl298\cl298_core.py | 148 | contains "synthetic tests"
C12 | line | T5\cl436_womd_reader_implementation\s12\records\cl875_a_prep\candidate\dev34\cl298\cl298_core.py | 443 | contains "s_choice=jS"
C13 | line | T5\cl436_womd_reader_implementation\s12\records\cl875_a_prep\candidate\dev34\womdr\arms.py | 126 | contains "authorized keys and gains"
C14 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 309 | contains "m_w(a) ≠ m_w(S0)"
C15 | line | T5\cl247_bias_audit_native_rerank\SPEC_CL247_v1_0.md | 21 | contains "m(a) = argmin_k ADE"
C16 | line | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md | 439 | contains "any other unlisted payload"
N01 | nocode | 统筹会话的复核范围、结论与次序；对代码与条文的断言都另有 C 类引用
```
