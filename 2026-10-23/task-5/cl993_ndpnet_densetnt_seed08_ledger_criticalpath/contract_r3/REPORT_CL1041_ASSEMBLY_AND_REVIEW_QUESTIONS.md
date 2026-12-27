# CL1041 装配回执与终审待决问题

Tier 1 - 文本装配验收；恢复方式为保留原字节和独立核对回执 [N01]。
Action: none

- 原件、第三稿与各自回执核对；脚本在原目录生成全文、相对 r2 的差异和独立 R1 规格 [C01][C02][C03][C04][C05][C06][C07]。
- 字节检查通过：未列改动的底本行原样；K 表下两句与第三稿块内逐字相同；标题与文件名明确是候选 [C08][C09][C10]。
- 噪声入口补充扰动账本的场景键、动作键和逐动作 ADE 标量，仅在独立 R1 规格里，不改合同规则 [C07]。
- 初次拒绝回执保留。装配稿补 Kind 及 T4 句后标注，R1 规格补 Kind 并去除非实质的 “only”，重验仍触发范围化的数值标注规则，包括底本未改行。未给未改底本行补注；这会破坏原行字节不变的要求。两个候选均不是闸过件 [C11][C12][C13][C14]。

## 跨族终审待决（未作裁定）

1. 某种子没通过可用性门时，通过的种子是否仍读取噪声和展示曲线。搜索读法不适用，并不自动等于应该或者不应该执行这些读取 [C01][C15]。
2. 某种子没有运行噪声读取时，T4 是否仍可允许该种子运行曲线读取。当前文字保留同颗顺序，本件不裁定例外 [C01][C02]。

没发 API、没读真值或跑科研进程，未冻结 [N01]。

```claims
C01 | sha | T5\cl1041_gate_contract_r3_draft3\GATE_CL1041_CONTRACT_R3_DRAFT3_r2.md | dc35885aea096d2ae9815ac9563f16018b41c9e07faa67e95b8823b1b10684c7
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261212_r3b.md | 6dd20ff86357e5b6e1108c2109a8e3b81e0fc961615cc301088a3e553637ba0f
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\REVIEWED_WOMD_ANALYSIS_SPEC_r2.md | 59d7f84b5e2bad46887f02740c880b3f79adbd5a4320994973c2d012e686ad10
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\tools\assemble_cl1041_r3_r2.py | bc55e3f6832c4380cb9b0d9851e1481210cbe6e615a9956abfea1fd333a62109
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1041_R2.md | 953d92f959fdfc0d408e8bd187305564dec4c9b5852c3b878c22568581f0d880
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DIFF_WOMD_CONTRACT_R2_TO_R3_CANDIDATE_CL1041_R2.diff | 52da529985d89fd5cd150e115d648cfc11e3aa175411977608aef3a100b31de8
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1041_R2.md | 56571209d3d264e4927101a0d3c519fdeb145641b9004257834f98723b1089a9
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\tools\check_cl1041_r3_r2.py | 234cec79818ccc75db9f62e43f163c5d08b17ff07e67c7e759c1f63da1439174
C09 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\outputs\CL1041_ASSEMBLY_CHECK_R2.txt | regex ^CL1041_CHECK PASS$ | exactly 1
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\ACCEPTANCE_CL1041_ASSEMBLY.md | 7cca941d82e4fc4c84f9f7670e2c65c2e91b7eb22f12a291217a25118dbf2aef
C11 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1041.txt | regex ^RESULT: REFUSE$ | exactly 1
C12 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_R1_READER_SPEC_CANDIDATE_CL1041.txt | regex ^RESULT: REFUSE$ | exactly 1
C13 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1041_R2.txt | regex ^RESULT: REFUSE$ | exactly 1
C14 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_R1_READER_SPEC_CANDIDATE_CL1041_R2.txt | regex ^RESULT: REFUSE$ | exactly 1
C15 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 262 | contains "搜索读法不适用；只报通过的种子的数值"
N01 | nocode | 装配情况与保留给终审的问题；没有运行权限。
```
