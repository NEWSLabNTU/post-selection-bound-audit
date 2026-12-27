# 把关 CL1090：读取线戊段回报（CL1084）E-1 至 E-7 接受；E-8 未把关；E-9 作为待审方案收下 [C01]

Tier 1 - 判错的代价是把只在合成数据上验过的适配当成可以正式读取；恢复途径：本件不放行任何读取，正式读取另有放行 [N01]。
Action: none

写于 2026-12-13 13:41，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

## 结论

- E-1 至 E-7 接受 [N01]。
- E-8（规格修订候选）本件不把关：我还没有读完读取器规格 v0.3 全文和冻结的 R1 七条逐条对照，读完之前不说它对或不对 [N01]。
- E-9（全规模正对照方案）作为待审设计收下，本件不批准运行，也不定参数 [N01]。
- 本件不放行任何读真值、连服务器、占卡的动作 [N01]。

## 逐项

| 项 | 依据 | 结果 |
|---|---|---|
| 报告摘要 | 本机重算 | 与转来的相同 [C01] |
| 执行方回执 | r2 回执末行 | PASS [N01] |
| E-2 用的是 133 的抽取件 | S0_RAW.txt 三颗的包摘要与流摘要都是“观察值等于预期值” | 成立；三颗各 5858 行通过 [C02][C03][C04] |
| E-1、E-4 两线适配 | PC_R2_RAW.txt：两线各 2848 行，五类单处改动都被拒，读前读内改回 14 槽都被拒 | 成立，但都是合成库 [C05] |
| E-3 合成评分 | 同上：门、次序、六项安慰剂的分子分母与支持数都是观察值等于预期值；添逐帧列被拒 | 成立，合成 [C05] |
| E-5 没有训练表时的处置 | 见下节 | 与合同一致 [C06][C07][C08][C09] |
| E-6 导入先于占位 | 注入导入失败时占位 0 次、回调 0 次 | 成立 [C05] |
| E-7 输入清单 | 全文读过，13 行 | 可用作收件单；其中远端路径是历史线索，执行方自己也写明没有核今天是否在线 [C10] |
| 动作总数 | BASIS_RAW.txt 第 6 行 | 5858、148468、2996460、148468，合计 3299254，观察值等于预期值 [C11] |

## 没有训练表时，W4、W2 和安慰剂比值还能不能算

能，这与冻结的合同一致 [N01]。

- 合同 E2：W4 是 N6 的收益减 C-eval 的收益 [C06]。
- 合同 E3、E4：W2 是 S 的收益减 N6 的收益；W3 是 C-train 的收益减 S0 的收益，要真实的训练表，没有表就待定 [C07]。
- 合同 E9：安慰剂用真值残差和本窗的真实菜单，不用训练表 [C08]。
- 合同缺口表：没有训练表时 W3 与依赖它的输出待定，适配要把这层分开表示，不许用假表 [C09]。
- 合成验收里，缺表与全零表两次跑出的逐窗、门、安慰剂、重抽一致，W3 都是待定 [C05]。

所以主线句依赖的 W4、W2 和比值不被训练表挡住；W3 另列 [N01]。

## 执行方自己写明、我同意的边界

- 两套合成的 21 窗里 S 全部弃权，“选中动作的键是否正确”没有被触发过，要在全规模正对照里核 [N01]。
- 真实的 D、R、O 行，三颗真实读数，三颗联合，全规模演练，都还没有实测证据 [N01]。
- PC 上用的是合同里的本地网格接口，没有认证它与正式网格实现逐位相同 [N01]。

## 未读

`candidate\` 下的六个脚本、`records\premises.tsv`、`package_scan.txt`、`STEP0_CL1084_SOURCE.md`、合成库与两份结果 JSON；读取器规格 v0.3 全文 [N01]。

```claims
C01 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\REPORT_CL1084_G_r2.md | e9d146ef15cfacd93e444613a77bfca90f99435acca69034536bec78f698475b
C02 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\records\S0_RAW.txt | 3 | contains "20261006 format/finite/first maximum observed 5858 expected 5858"
C03 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\records\S0_RAW.txt | 6 | contains "20261007 format/finite/first maximum observed 5858 expected 5858"
C04 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\records\S0_RAW.txt | 9 | contains "20261008 format/finite/first maximum observed 5858 expected 5858"
C05 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\records\PC_R2_RAW.txt | c5486c28d9d5ebba957a379a1520405ef04dd73354a0e5c03e1586bb5c559260
C06 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 56 | contains "W4 = gain(N6)−gain(C-eval), **primary**"
C07 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 58 | contains "W3 is pending without its table"
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 63 | contains "Requires truth residuals and the recipient's real raw menu"
C09 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 115 | contains "W3 and C-train-dependent outputs remain pending"
C10 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\INPUTS_E7_DENSE.md | 481acc0d0e313f3024b475727eaae21358622aa96e34302de605383079c0aa56
C11 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\records\BASIS_RAW.txt | 6 | contains "K31 observed [5858, 148468, 2996460, 148468, 3299254] expected [5858, 148468, 2996460, 148468, 3299254]"
N01 | nocode | 统筹的把关结论、读法、边界与未读说明
```
