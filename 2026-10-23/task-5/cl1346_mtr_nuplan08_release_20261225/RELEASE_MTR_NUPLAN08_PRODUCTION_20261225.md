# 放行件：MTR nuPlan 08（种子 20261008）开发集正式账与证书账的生产

Tier 2 - 若有错，白占 118 两张卡一两天；账本不读标签，可续跑，改了再跑一遍 [N01]。
Action: release prod_formal_s08.json prod_certificate_s08.json
Kind: supplement

写于 2026-12-25 21:40，统筹（Claude 会话）。收件：MTR nuPlan 会话，即交付 `T5\cl1332_mtr_nuplan_118\exec\PAGE_MTR_NUPLAN08_PRODUCTION_INPUTS_20261225.md` 的会话 [C01]。

## 一　放行什么

放行下面两份作业在 118 上的生产，各一次 [N02]：

- 正式账 `prod_formal_s08.json`，摘要 2bb62b00d0cd53021110247e7554a3783c9fe3473757f1905b50265e4eef7a8f [C02]。
- 证书账 `prod_certificate_s08.json`，摘要 511899aa3164664e77698a056febb56126230a7692dc47e0e2c4779e346dfa7c [C03]。

## 二　依据

- 负责人的常设条件在 [C04]；执行会话报核对已做完、三处照超线登记、查因通过，回执清单在 [C05]，我没有复算 [N03]。
- 证书账用第二张卡，凭两张卡对照的通过标记 [C06]。

## 三　约束

- 不读标签，不评分 [N02]。
- 判据、精度、装批、检查点都照登记，不改；要改任何一样，先报统筹 [N02]。
- 08 这次只做开发集；留出输入不进、不列 [N02]。
- 工程上的事执行会话自己定，事后报；起跑后回报进程号和开始时刻 [N02]。

```access
READ | pc | T5\cl1332_mtr_nuplan_118\exec\s08_seed
READ | pc | T5\cl1332_mtr_nuplan_118\exec\kit08
```

```claims
C01 | sha | T5\cl1332_mtr_nuplan_118\exec\PAGE_MTR_NUPLAN08_PRODUCTION_INPUTS_20261225.md | 32cc40eafc56e1730499f85e952154b02aed57f2464b72d15c81a9530b8bd5e4
C02 | exec | T5\cl1332_mtr_nuplan_118\exec\s08_seed\jobs\prod_formal_s08.json | 2bb62b00d0cd53021110247e7554a3783c9fe3473757f1905b50265e4eef7a8f
C03 | exec | T5\cl1332_mtr_nuplan_118\exec\s08_seed\jobs\prod_certificate_s08.json | 511899aa3164664e77698a056febb56126230a7692dc47e0e2c4779e346dfa7c
C04 | line | T5\cl1332_mtr_nuplan_118\exec\OWNER_MT118_01.txt | 7 | contains "超线用同一套双精度五条判据查，全部通过、放行件到位、显存够，就自动起生产"
C05 | sha | T5\cl1332_mtr_nuplan_118\exec\s08_seed\receipts_118\SUMS.txt | 21ced8c518fa4cc5b6251e9748d2bdb653a5401ac81005688f40573a06ac1427
C06 | sha | T5\cl1332_mtr_nuplan_118\exec\s08_seed\receipts_118\K4_PASS.txt | c448f2dde0225b075838ff1ef0d4f6aed86f1c44c87bfc3f4ed8e34bb7ed106d
N01 | nocode | 分级说明
N02 | nocode | 统筹的放行范围与约束
N03 | nocode | 统筹对依据的说明
```
