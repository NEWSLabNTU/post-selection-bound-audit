# CL1152｜R-9 接收格式勘误，DenseTNT 分数

Tier 1 - 把截取后的六个原生对数分数当作概率会误拒合法账本。到站前纠正接收说明，保留原格式和原件。[C01][C02][N01]
Action: none
Kind: disclosure

将 R9_RECEIVING_FORMAT_r2.md 第 17 行的「DenseTNT 核概率和」改为以下口径。[C01][C05][N01]

**DenseTNT 保留六个原生对数分数，核有限性和原序首个最大值，逐字节对源。既不要求六分数之和为一，也不要求六个指数值之和为一。不重归一化、不截断、不重排。** 原生赢家在各动作自己的分数上确定。[C02][C03][C04][C06][C07][C08][N01]

合同 P6 写明这是全网格对数分数经 NMS 选出的六项，保留下来的六项未必覆盖全网格质量。只在 S0 的 F0-36-weight6 敏感性视图内，按六项的稳定 softmax 得到权重。F0-29 仍按原生赢家取几何，不使用这六个数值作为先验特征。NDPNet 原生 sigmoid 范围和正总量的检查不变。[C02][C04][C07][C09][C10][N01]

行宽、顺序、切片、身份和哈希要求不变。若导出件已经逐字节保留原分数，沿用即可。此勘误不授权重导、传输或运行。[C01][C03][C11][N01]

```claims
C01 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\R9_RECEIVING_FORMAT_r2.md | f8077739a13f0494b68f1b96357bae2964afe1ae8af4afa145df0633ec584213
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\predict_ledger_r4.py | 0142140e6022829f5380ae07eb05b68a8ed59d0b1685902bd6cab186d9c270b8
C04 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 1201d3d09145ccc3246f1a40233f230f4171d30547502c36fcfb78860a501bcd
C05 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\R9_RECEIVING_FORMAT_r2.md | 17 | contains "DenseTNT 核概率和"
C06 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 26 | contains "Native Top-1 is the first maximum"
C07 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 30 | contains "six emitted full-grid log scores after NMS"
C08 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\predict_ledger_r4.py | 108 | contains "top=int(scores.argmax())"
C09 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 118 | contains "literal probability-derived results remain unavailable"
C10 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 71 | contains "weights = np.exp(weights - weights.max())"
C11 | line | T5\cl1152_gate_reader_cl1137_real_inputs_and_dates\GATE_CL1152_READER_CL1137_REAL_INPUTS_AND_DATES.md | 58 | contains "本件不放行"
N01 | nocode | 本次范围、依据条文所作的判断、未实施的建议或人力估计。
```
