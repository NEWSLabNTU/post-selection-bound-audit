# CL1261 | DenseTNT 与 NDPNet 正对照判据分项选择单 [N01]
Tier 3 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-15 12:47 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

**供负责人分别决定。** 本页仅申请固定两模型读前正对照的设计口径，未签。全规模合成运行、实际主读与访问签发均另办。两项均不更改论文估计量、真实出手条件、支持集、折或论文状态判据 [C01][C03][C05][C10][C15][C16][N01]。

| 单独决定 | 采用哪份文字 | 负责人选择 |
|---|---|---|
| DenseTNT | C11 构造与流常数 125706，判据以 C01 和本页为准。原生对数分数先取首最大，六权重视图内作稳定 softmax [C01][C02][C11][C12] | □ 同意下列建议　□ 另定数值或暂缓 [N01] |
| NDPNet | C13 构造与流常数 125705，判据以 C03 和本页为准。原生 sigmoid 分数先取首最大，六权重视图内除以总和 [C03][C04][C13][C14] | □ 同意下列建议　□ 另定数值或暂缓 [N01] |

## 拟定口径

**先核程序。** 保留独立复算、各离散决定相同、逐窗及汇总毫米量差不超过百万分之一毫米、故障检验与登记的恒速门。移除原 95% 至 105% 恢复率门，它已由一致性和最小分母蕴含。不同即停报，不把全弃权当成选择正确 [C01][C03][C05][C07][C15][C16][C17][N01]。

**再看信号。** 按独立程序外折点值在同一全体最终场景上算。W4 是 N6 相对 C-eval 的收益，W2 是 S 相对 N6 的收益。a、b 分别是 P1a、P1b 的 W4 减 P0 的 W4，c 是 P2 的 W2 减 P0 的 W2。逐模型建议采用以下工作尺度 [C01][C03][C05][C11][C13][C15][N01]。

- M 为 10 毫米。a 和 c 均至少达到 M，b 严格大于 a。P2 须实际覆盖 S 选中分支 [C01][C03][C11][C13][N01]。
- B 为 5 毫米。P0 两项绝对值分别不超过 B [C01][C03][C11][C13][N01]。
- R 为 5 毫米。打断后相对同一 P0 的 a、b、c 绝对值分别不超过 R。大于 R 且小于 M 记残余未清，达到 M 标明同向或反向，两类均不认证。P2 打断后可能不再适合接收窗的菜单，衰减不能单独证明没有混杂 [C01][C03][C05][C07][N01]。

**建议的理由和代价。** 沿用两份原提案的 10 毫米作为希望检出的最小合成增量，两类允许的残余都限定为其一半。这样满足最低增量的植入和打断后的绝对残余至少相隔 5 毫米。这里的 5 和 10 是拟定的诊断尺度，不能从每轴微扰推导，也没有校准误报率。它们不替代合同 E7 的论文尺度。校正吸收信号或菜单受限都可能导致合法程序未获认证。可事前另定各模型的 M、B、R，均须说明希望识别的增量和可接受的残余。未定不跑，不根据结果改数 [C01][C03][C05][C07][C11][C13][C15][N01]。

**判读边界。** 每颗每视图分列程序相符与信号可辨，主视图和敏感性不互抵。支持不足、未过门或构造不能分辨，记证据不足，暂停该项认证。联合按各条件过门集合先逐场景平均再重抽，比较两边集合及场景一致且至少两颗才判联合信号。联合不覆盖单颗缺口。读前诊断不决定真实 W2 的方向。两模型独立留痕，参照问题与外部意见见 C09、C07，协调判断见 C05。只签本页不产生任何执行令 [C01][C02][C03][C04][C05][C06][C07][C08][C09][C10][C15][C16][C18][N01]。

```claims
C01 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\cl1261_e9_text\K6_DenseTNT_PROPOSAL.md | 995fbc408b67994489a5867811aae78af914c373dad086793a3773d2f9bc864b
C02 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\cl1261_e9_text\CLAIMS_K6_DenseTNT_PROPOSAL.txt | a1b9141bde5da970f2d573ed5f14798d38f7f1e75c02087a57a668ede8370db1
C03 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\cl1261_e9_text\K6_NDPNet_PROPOSAL.md | 0d6d1b79bc8234010ea8659803111abe52e04ab48663e4d6e84cfe06ec445dbb
C04 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\cl1261_e9_text\CLAIMS_K6_NDPNet_PROPOSAL.txt | 9f58ca384768a31916c1376a3661bcd7a952d8f33f5eb1e30c85d89fc9a31d8c
C05 | sha | T5\cl1261_womd_e9_scientific_review\REVIEW_CL1261_E9_BEFORE_SIGNATURE_r3.md | 444d6a3795ca5567f4cba9b430451096733e16720fef526a360a10538eaf6ddf
C06 | sha | T5\cl1261_womd_e9_scientific_review\CLAIMS_REVIEW_CL1261_E9_BEFORE_SIGNATURE_r3.txt | 6836c642aea93fc359c6d71d9bc70b4e16441e8799b25840e5df00741e065260
C07 | sha | T5\cl1261_womd_e9_scientific_review\RAW_CL1261.md | 4f797b025eba4cfa1959a525396e8526c415153e9eede88cd992ffe00d363b3e
C08 | sha | T5\cl1261_womd_e9_scientific_review\CL1261_FIRST_RECEIPT.txt | 885f456627cda0c2f7f1a8a8678ad61df9afac37b50304ce25767a24200f6420
C09 | sha | T5\cl1261_womd_e9_scientific_review\QUESTION_CL1261.md | d63ad8e512c7fdd32af1459a865400be2e1d2d1fec99f1a83250c5053cc9b552
C10 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\REPORT_CL1257_r3.md | bfb4844247cb9bd211b911ca4d50582870ab3cee55acda50fb725f4b1f76f078
C11 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\DECISION_DenseTNT_r2.md | 1372cc595ae9027ac39c2e460503b256a793a85c300adb3c103845c7bd40bb69
C12 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\CLAIMS_DECISION_DenseTNT_r2.txt | afd3110b0edada15c9b17de3fd802f33b23dbe4e16693b6bfaa7b0d7d655a911
C13 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\DECISION_NDPNet.md | 5f607f5bd441d3f48d5ef5e8cb2a177acc27b2715009a9a470c98d4ddcfca24e
C14 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\CLAIMS_DECISION_NDPNet.txt | 1e2f721fc186d9494b5c16846b76ffc9ab71f558a589c73554fdd4bcbd84b249
C15 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C16 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\CONTROL_E9_r2.md | 0869806a0110d307b8070cb5f804c6c9e93e21ee5e247055bb6490f12261c3cf
C17 | sha | T5\cl1090_gate_cl1084_reader_stage_e_return\GATE_CL1090_CL1084_READER_STAGE_E_RETURN.md | d5f897b5d613bac0726da2edd57c7651698ba98cd7e3f1180ccbb9e8fc6b1e8e
C18 | sha | T5\cl1256_original_sites_and_nuplan07\GATE_CL1256A_MAINLINE_RECEIPTS.md | 6e55f385fa9c5006365a2afe22b304c578cbeaa8e7e820f28b8dbff98a59e096
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
