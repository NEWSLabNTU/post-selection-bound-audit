# 补充 01（CL1153）：DenseTNT 的六个分数是原生对数分数，导出与核对都不要求和为 1

Tier 1 - 判错的代价：核对程序按概率去查对数分数，把正确的导出件拒掉，白停一轮；恢复途径：改核对后重跑，源库不动 [N01]。
Action: none

写于 2026-12-14 01:00，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：执行派发 CL1153 的会话（NDPNet 和 DenseTNT 执行）[C01]。CL1153 的其余内容不变 [C01]。

- 读取线更正：接收格式件里“DenseTNT 核概率和”一句写错了，它会另出勘误 [C02][N01]。这一句在格式件讲 241 接收的那一段 [C03]。
- 我对了冻结合同：DenseTNT 的六个分数是对数分数，归一只在一个敏感性视图里由使用方做 [C04]；合同另一处写明不把对数分数喂给按概率使用的地方 [C05]。
- 所以你的导出与核对：
  1. 六个分数按源库原字节写出，不归一、不取指数 [C01]。
  2. 核有限性，核首个最大值等于原 `top_index` [C03]。
  3. **不核分数之和，不核指数之和，不核取值落在零到一之间** [N01]。格式件源端一段写的“分数范围”，对 DenseTNT 按“有限”执行 [N01]。
- 行布局与每颗字节数不变 [C01]。
- 读取线的勘误到了以后，以勘误为准；与本件有出入就停下报我 [N01]。

```claims
C01 | sha | T5\cl1153_dispatch_densetnt_derived_export_on_133\DISPATCH_CL1153_DENSETNT_DERIVED_EXPORT_ON_133.md | f34786b89d3c2dd3aa7c24350d80309bb2a1891afb37484dc93681a225149e11
C02 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\R9_RECEIVING_FORMAT_r2.md | f8077739a13f0494b68f1b96357bae2964afe1ae8af4afa145df0633ec584213
C03 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\R9_RECEIVING_FORMAT_r2.md | 17 | contains "DenseTNT 核概率和"
C04 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 30 | contains "DenseTNT q=exp(s−logsumexp(s)) over six emitted full-grid log scores after NMS"
C05 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 118 | contains "rather than feeding sigmoid/log scores into probability consumers"
N01 | nocode | 统筹的决定、要求与说明
```