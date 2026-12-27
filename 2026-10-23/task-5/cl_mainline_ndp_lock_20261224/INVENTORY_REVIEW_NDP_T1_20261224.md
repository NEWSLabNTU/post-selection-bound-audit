# NDPNet WOMD 首读：数值清单复核记录（交负责人签）

Tier 3 - 若有错，首读会绑在一份没人核过的数值清单上；签字之前可以改正 [N01]。
Action: none

写于 2026-12-24 13:44，主线总表（二）（Claude 对话）。本记录填时后的摘要，填进放行件的 inventory_review_sha256 一格 [C01]。程序要求这份复核钉住数值清单的摘要 [C02]。

## 一　钉住的摘要

数值清单的 SHA-256 是 aad37f41e1d141f8017f0a7a96cea5fcfbfc17d3026cd053ba05ab384fa3f880 [C03][C04]。

- 12 月 24 日在 241 上空跑实测得到这个值 [C03]。
- 我在本机另行重算，逐字节得到同一个值，7,811 字节 [C04][N02]。做法：照程序的写法拼出环境记录 [C05]，其中三个版本号本机没有记录，我用环境记录的摘要反解出来（python 3.10.22、numpy 2.2.6、torch 2.11.0+cu128），拼出的环境记录摘要与空跑打印的相同 [C06][N02]；再照清单程序的写法拼出清单 [C07]。
- 正式起跑时，程序当场再算一次，与会话里写的值不同就停 [C08]。

## 二　清单里有什么，我核了什么

| 项 | 内容 | 核的结果 |
|---|---|---|
| 来源图 | 数值来源记录 72a19d10… | 文件摘要相符 [C09] |
| 固定输出 | 范围记录 8750f707…；只用固定输出为真，噪声为假 | 文件摘要相符 [C10]；与固定决定记录一致 [N03] |
| 读本 | 代码表摘要 bda06337…，65 个文件 | 程序入口当场核 [C11]；代码表本身我没有重算 [N03] |
| 读本一侧的环境 | 主机 241，纯 CPU；8 个绑定的核、主表拟合单线程、策略训练 8 线程、内存上限 32 GiB | 与放行草稿第三节相同 [C12][N02] |
| 主列 8 个 | B、B−W3、N6 对 S0、S 对 S0、W1、W2、W3、W4；W3 与 B−W3 另带校准表，其余是固定输出加读本 | 与合同的 W4 主、W2 关键次、W1 和 W3 次对得上 [C13][C14][C15][N02] |
| 补充列 33 个 | 两类：固定输出加读本；标识或状态 | 列名我逐个看过，没有另一类来源 [N02] |
| 三颗各自的身份 | 原账、适配器、检查点、生成回执的摘要；生成主机 243，同一块 GPU，每个动作一图 | 三颗结构相同 [N02]。生成环境的版本与精度写的是 unknown，两项“已证”标志写的是假：清单如实写了缺口，没有填成已证 [N02] |
| 对比的定义 | W1、W2、W3、W4、B−W3 各配哪两臂 | 这里只是配对的名字；算式和正负号以合同和读本为准 [N03] |
| 训练与评估的出处 | 训练 118，评估 243 | 见固定决定记录第三节第 3 处 [N03] |

## 三　清单没有覆盖的

- **终点误差五项不在清单的列名里。** 清单的列是在加终点误差之前定的，这是从列名里没有这五项推断的 [N03]。这五项照已签的登记页另算 [C16]；来源同样是固定输出加读本，这是放行草稿的说法，我没有读那个程序 [C17][N03]。五项是描述用，不进主句 [N03]。
- 校准表文件在 241 上的摘要与清单所列是否相同，由空跑时程序打开核对，我没有另核 [N03]。

## 四　结论与签字

复核通过，钉住第一节的摘要 [N02]。请负责人回“签署 NDPNet 首读数值清单复核记录”。签后本记录不改；要改，另出更正件再签。换核、换内存上限或换读本包，清单摘要会变，本记录随之作废，要重做 [C18][N02]。

```claims
C01 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\RELEASE_NDP_T1_DRAFT01_20261224.md | 57 | contains "数值清单复核的摘要"
C02 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\env_link_pc.py | 4 | contains "The official review must bind the completed inventory hash."
C03 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\dry_t1s10_01_call01.txt | 13 | contains "INVENTORY_MATCH yes aad37f41e1d141f8017f0a7a96cea5fcfbfc17d3026cd053ba05ab384fa3f880"
C04 | sha | T5\cl_mainline_ndp_lock_20261224\RECOMPUTED_NUMERIC_INVENTORY_NDP_T1.json | aad37f41e1d141f8017f0a7a96cea5fcfbfc17d3026cd053ba05ab384fa3f880
C05 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 303 | contains "interpreter=PY, interpreter_sha256=PY_SHA, package=s['package_sha256'], reader=t.READER,"
C06 | sha | T5\cl_mainline_ndp_lock_20261224\RECOMPUTED_ENVIRONMENT_RECORD_NDP_T1.json | db202a53ed4dac5bba7f47b8774d4da8c9971d876a23e2dabb45a953f2b3edb9
C07 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 312 | contains "inv = env_link_pc.prepare(source, reader, record)"
C08 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 314 | contains "need(sha(inv) == s['numeric_inventory_sha256'], 'numeric inventory')"
C09 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\records\numeric_sources_ndp_r2.json | 72a19d104199d4acf80bda8c727ce51a40a96c73906b92a615231c8d15c144ef
C10 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\records\fixed_output_scope.json | 8750f7071b1dbddc299d616dc475901a30ff98cfe430d8df93f3596652b6a76b
C11 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\entry37.py | 52 | contains "need(len(code)==65 and sha(raw)==READER==bind_pc.READER==training30.READER==env_link_pc.READER)"
C12 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\RELEASE_NDP_T1_DRAFT01_20261224.md | 38 | contains "[8, 11, 15, 16, 17, 18, 21, 22]"
C13 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 56 | contains "**primary**"
C14 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 57 | contains "**key secondary**"
C15 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 58 | contains "W3 is pending without its table"
C16 | sha | T5\cl1339_ndp_womd_fde_registration\REGISTRATION_SUPPLEMENT_NDPNET_WOMD_FDE_20261223.md | 69467957e9a2f6f94063384e8cbda8bc203d3ee906207cff0cbde4263a3c71c4
C17 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\RELEASE_NDP_T1_DRAFT01_20261224.md | 77 | contains "终点误差五项照已签的登记页算"
C18 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\RELEASE_NDP_T1_DRAFT01_20261224.md | 44 | contains "所以换一组核，数值清单摘要就变，复核也得重做"
N01 | nocode | 分级说明
N02 | nocode | 我的重算、比对与判断
N03 | nocode | 我从所读记录和代码得出的推断或说明，没有另行实测
```
