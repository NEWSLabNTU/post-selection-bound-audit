# CL1043 装配绑定回报：R1 通过，合同尚未通过
Tier 1 - 若来源绑定错误，将误把另一版的数值当作登记；以逐句重核原始出处恢复 [N01]。
Action: none

CL1043 来件与同摘要通过回执已核 [C12]。执行范围仅为本机装配和原位置交付；未送 API、未读真值、未冻结、未起服务器任务 [N01]。

## 核对结果
- 合同候选去除新增标记后，除指定第 106 行和 r3 审查版注记，正文与 CL1041_R2 逐字节相同；R1 去除新增标记后正文逐字节相同。第 106 行只将负责人逐字引文独立绑定；后一句只写次序由统筹提出 [C01][C02][C03][C04][C05][C06]。
- 合同标注在第 11、42、45、46、59、60、61、71、75、85、91、92、102、103、104、106 行；R1 标注在第 12 行。每个数字的原始文件与行、声明编号，均在逐项来源索引，文件自身亦带这批声明而非用索引代替 [C01][C02][C07]。
- 官方 v6：R1 PASS，0 flags；合同 REFUSE，14 项均为未绑定小数，未出现 MISMATCH [C08][C09]。最早两份回执因 T5_ROOT 未设而拒；已原样保留 [C10][C11]。

## 合同剩下的原始出处（未在本轮访问范围，未读）
- 40 行：0.001、0.9、0.999；41 行：0.01、0.02、0.05、0.10、0.15、0.25、0.35、0.50、0.75、1.00。CL1041_R2 已指向 `T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md`，本轮没有读取权限，未用旧稿顶替 [C01][C09][C12]。
- 107 行：方案号 2.4；CL1041_R2 已指向 `T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md`，本轮没有读取权限，暂留未绑 [C01][C09][C12]。请求只读上述两份确切文件用于完成剩余标注，不修改科学条文 [N01]。

## 终审待决问题，照旧不裁
1. 同模型有种子未通过可用性门时，通过种子的单独噪声或曲线读数还能否读取？ [C13]
2. 某颗没有进行噪声读取时，该颗曲线读取能否进行？ [C13]

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1043.md | e11e648fa86f7d6bc1e4b469cde12fa22c3fffd409c87dcbb0422b2bae0e1218
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1043.md | 42d864987074835096c6865ea9764568376f9ce66a061db80035045d71a8e189
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DIFF_CL1041_R2_TO_CL1043.diff | de9809da852e329430abbf20030354acf037f3c5f18240d197c0c09e55ab52e8
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\tools\check_and_bind_cl1043_r3.py | bc7f52a33be5ec2f6193e2d734260dee20e716e191ab46dc003beaaf4b3f6b0b
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\ACCEPTANCE_CL1043_R3.md | 21f0dccd0ee4783aa0c66b8f253ee35ca85958f0d7316520221bdf7194b66e84
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\outputs\CL1043_BYTE_CHECK.txt | b03eefa1dc00555ce18712c54585d6bf2097ff89edee274983873698a0c8ab26
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\outputs\CL1043_VALUE_SOURCE_INDEX.txt | 09992c4bf3df03768576b462e2cb5696b34f380570b69ec2d502ba43cecf8191
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_R1_READER_SPEC_CANDIDATE_CL1043_2.txt | 46739c611b0fb756b02d7c1cfb5fd0a8c9ca115a95c9ef037acd8132d10090ca
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1043_2.txt | 1d83803a7749c3c21ef7b0352bd613227b300737b08cb4aac0b62cc36cc30925
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_R1_READER_SPEC_CANDIDATE_CL1043.txt | 61ed1273934d5a3d46fd9646d4edf8b66296fecec5e3afb72bc7491d1f9120e8
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1043.txt | e86b301c427c587e9dc7bd49ce6166f81772930bef302d098487637430df4af9
C12 | sha | T5\cl1043_ruling_contract_r3_candidate_tags\GATE_CL1043_CONTRACT_R3_ASSEMBLY_AND_TAGS.md | b9daabcf93b82b17dd8c9ac5ca29eb11dec0b330d3bd677fc9d98cec8c89e31d
C13 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\REPORT_CL1041_ASSEMBLY_AND_REVIEW_QUESTIONS.md | 66a30cf021ce1a832125f78fc3c6171e856f2e375245d39741810b0554ad8db0
N01 | nocode | 执行范围、保留事项及授权请求。
```
