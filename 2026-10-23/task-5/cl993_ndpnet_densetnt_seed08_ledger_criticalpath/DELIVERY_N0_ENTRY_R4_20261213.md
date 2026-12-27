# 交付：DenseTNT 噪声入口 r4（只在本机写和测，未部署）

Tier 1 - 若写错，118 和 133 会用算错的入口跑噪声，最多白跑几十卡时；恢复：r4 还没部署，改正后出新版即可 [N01]。
Action: none [N02]
Inputs: 科研（8）11:27 的答复（主聊天转来）[N01]；入口 r3 和三份配套检查；冻结合同 r3。下游：科研（8）另写放行，在 118 上先做 S0 全窗预查 [N01]

写于 2026-12-13 11:46，「NDPNet 和 DenseTNT 训练准备（2）」执行会话。时间为 UTC+08。

## 结论

- r4 写好，和 r3 差三处。已有各臂的算术没有改：替身场景下，r3 和 r4 各跑一遍真实主循环，14 个臂的输出逐位相同（N2 按合同少了 O 行）[C20]。
- 新加的 S0 臂，输出和主臂的 S0 行逐位相同 [C20][C28]。
- 按你的要求没有部署，118 和 133 上都没有跑 r4 [N03]。

## 1 改了什么

| 改动 | r4 的行号 | 说明 |
|---|---|---|
| 接受 08 的权重 | 166 [C10] | 训练顺序摘要表加上 08 的 9e516fca…，和完训回执一致 [C11] |
| N2 不算 O | 125 [C12] | 合同 r3 写明 N2 不含 O [C13]。位移照旧抽，其余动作的次序不变；闸 V 用的 N2 零幅臂同样不含 O [C21] |
| 新臂 `S0:0` | 118–119 [C14] | 每窗一次前向，取主臂的 S0 那一项，走同一套输入和预测函数；输出 `S0_0.sqlite` |

- 其余改动是配套的：S0 和主臂一样不建落地位移表，N2 的元数据多记一项"不含 O"[C15][C16]。
- 按语法树比对，r3 和 r4 只有 5 个单元不同：`plan`、`Dense.load`、`parse_arms`、`main` 和一个新常量。`main` 里算输入、预测、存盘的整段循环相同 [C22]。
- r3 的三份配套检查认的是 r3 的文件名和动作表，各出了新版，也附差异（第 4 节）。

## 2 本机测试

替身是合成场景和一个小模型，主循环、动作表、随机流和窗表用真的。共 18 项，全部通过 [C23][C24]。

| 测了什么 | 结果 |
|---|---|
| 5,858 窗的动作清单，r4 对 r3 | 主臂、N1 相同；N2 只少 O，位移逐位相同；0 处不符 [C21] |
| 每颗种子的前向数 | 主臂 3,299,254；N2 一档 3,150,786；N1 一档 2,996,460；S0 5,858 [C21] |
| 真实主循环，4 个窗、14 个臂 | r4 的行和落地位移与 r3 逐位相同 [C20] |
| 权重身份 | 三颗种子都接受；08 配错顺序摘要会拒绝 [C25][C26] |
| 配套检查 P、T、U、K、D 对 r4 | 全过 [C27][C29][C30] |
| 反例 | 改位移算术、S0 换了名单、N2 留着 O，三个改坏的 r4 都被抓到 [C31][C32][C33] |

测试重跑过两次，都是替身或反例的问题，r4 没有动过：第一次，替身模型的输出多包了一层 [N04]；第二次，位移反例只转 1e-9 弧度，小于 float32 的分辨率，指定的臂没抓到 [C34]。加大到 1e-2 弧度后通过 [C31]。

## 3 没测到的

- 没有真权重、真场景和 GPU 前向 [N03]。P、T、U、K、D 在服务器的真场景上要对 r4 重跑一遍，CPU 即可。
- 主循环只跑了 4 个窗，没有 239 个外围目标的那种大窗。N1b 的清单只比了 95 个窗 [C35]。
- r3 的"一次跑完、不续跑"没有改 [C36]。长任务仍要按窗分片。

## 4 给 S0 预查放行用的三点

1. **命令**：`--arms S0:0`，不带 `--windows` 就是 5,858 窗 [C37]。每颗约 3.3 分钟 [C38]。
2. **还缺一步比对**：118 的 S0 行要和 133 主账本的 S0 行比。比对脚本这次没写，要从 133 只读取出主账本的 S0 行 [N05]。判据建议照闸 R：最大差 ≤ 1e-3 m 且 Top-1 相同 [C39]。
3. **预查能代表闸 R**：12-11 在 118 上，零幅 N1 的 53,723 行和同机 S0 全部逐位相同 [C40]。所以 S0 在哪些窗超差，闸 R 大概率就在哪些窗不过 [N05]。

文件都在 `cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry`：

| 文件 | SHA-256 |
|---|---|
| `n0_ledger_r4.py` | b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461 [C01] |
| `r4\n0_ledger_r4.diff`（与 r3 的差异） | 7fc92b587c7f7ac702a348a03354b460899b9fd2f46fb56a3411b5d46f11e290 [C02] |
| `n0_checks_r5.py`（P、T、U） | 2ae09dbb937edba415716caa6ac7e82b4b1f7c21d438bba69f118e409df81c8a [C03] |
| `n0_marker_readback_r2.py`（K） | eabe1931ec556a9120d75b938d0175011e03c64283bf3b51de517a11e46364f7 [C04] |
| `n0_landed_check_r3.py`（D） | affdfc00e348dff0236ff2afcdcc54e4f78fb3f765d0c5cd9468838f6c58e80d [C05] |
| `r4\tests\test_r4_02.py`（测试） | 7cc55187b4e2e0534b748d3911751d41bfeb82cb45a3616a28d0dd1dfbe3788e [C06] |
| `r4\tests\TEST_R4_03.txt`（测试输出） | 65f61cdeb77cd62e4f4247985c72f22c4ba2cdc2327b7033e617c9fe0ba7ee53 [C07] |

三份配套检查的差异文件和 r4 的在同一个文件夹。

```access
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
READ   | pc  | T5\cl428_womd_addendum04_freeze
```

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r4.py | b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\r4\n0_ledger_r4.diff | 7fc92b587c7f7ac702a348a03354b460899b9fd2f46fb56a3411b5d46f11e290
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_checks_r5.py | 2ae09dbb937edba415716caa6ac7e82b4b1f7c21d438bba69f118e409df81c8a
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_marker_readback_r2.py | eabe1931ec556a9120d75b938d0175011e03c64283bf3b51de517a11e46364f7
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_landed_check_r3.py | affdfc00e348dff0236ff2afcdcc54e4f78fb3f765d0c5cd9468838f6c58e80d
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\r4\tests\test_r4_02.py | 7cc55187b4e2e0534b748d3911751d41bfeb82cb45a3616a28d0dd1dfbe3788e
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\r4\tests\TEST_R4_03.txt | 65f61cdeb77cd62e4f4247985c72f22c4ba2cdc2327b7033e617c9fe0ba7ee53
C10 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r4.py | 166 | contains "20261008: '9e516fca6f479349c235a7141ced33317e56c34e97a0074e682771620e6ca34d'"
C11 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\noise_ready118_01.txt | 176 | contains "order_sha256": "9e516fca6f479349c235a7141ced33317e56c34e97a0074e682771620e6ca34d"
C12 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r4.py | 125 | contains "if not k.startswith('O:')"
C13 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 102 | contains "with N2 without O"
C14 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r4.py | 119 | contains "if k == 'S0'"
C15 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r4.py | 415 | contains "if product not in UNPERTURBED:"
C16 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r4.py | 428 | contains "meta['excluded_actions'] = 'O'"
C20 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\r4\tests\TEST_R4_03.txt | 18 | contains "R_RUN PASS arms 15 mismatches []"
C21 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\r4\tests\TEST_R4_03.txt | 2 | contains "P_PLAN PASS windows 5858 totals {"main": 3299254, "S0": 5858, "N2": 3150786, "O_removed": 148468, "N1": 2996460"
C22 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\r4\tests\TEST_R4_03.txt | 1 | contains "S_SOURCE PASS units 40 changed ['Dense.load', 'const UNPERTURBED', 'main', 'parse_arms', 'plan']"
C23 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\r4\tests\TEST_R4_03.txt | 35 | contains "TEST_R4 PASS failed []"
C24 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\r4\tests\TEST_R4_03.txt | regex ^[SPRWKN]_[A-Z0-9_]+ PASS | exactly 18
C25 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\r4\tests\TEST_R4_03.txt | regex ^W_ACCEPT_2026100[678] PASS$ | exactly 3
C26 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\r4\tests\TEST_R4_03.txt | 25 | contains "W_R4_REFUSES_WRONG_ORDER PASS"
C27 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\r4\tests\TEST_R4_03.txt | 27 | contains "K_CHECKS_PTU PASS N0_CHECKS PASS"
C28 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\r4\tests\TEST_R4_03.txt | 20 | contains "R_MIXED PASS S0 in the same run as the other arms, mismatches []"
C29 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\r4\tests\TEST_R4_03.txt | 28 | contains "K_READBACK PASS arms 15"
C30 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\r4\tests\TEST_R4_03.txt | 29 | contains "K_LANDED PASS N0_D PASS"
C31 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\r4\tests\TEST_R4_03.txt | 30 | contains "N_DISPLACEMENT PASS mutant caught by ['N1_0.1'"
C32 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\r4\tests\TEST_R4_03.txt | 31 | contains "N_S0_ROSTER PASS mutant caught by ['S0_0']"
C33 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\r4\tests\TEST_R4_03.txt | 32 | contains "N_O_KEPT PASS mutant caught by ['N2_0', 'N2_0.01', 'N2_0.1']"
C34 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\r4\tests\TEST_R4_02.txt | 30 | contains "N_DISPLACEMENT FAIL mutant caught by ['N1b_0.3', 'N1b_3']"
C35 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\r4\tests\test_r4_02.py | 92 | contains "if r['window_id'] in first95 else ()"
C36 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r4.py | 391 | contains "exist_ok=False"
C37 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r4.py | 402 | contains "(args.inputs / 'windows.jsonl')"
C38 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\noise118_readiness\HOURS118_20261213.txt | 21 | contains "minutes 3.3"
C39 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 211 | contains "最大绝对差 ≤ 1e-3 m 且 Top-1 相同，模态概率的最大差照报。闸 V 仍是逐位一致"
C40 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\X118_SUMMARY_20261211.txt | 17 | contains "SELF_R0 rows 53723 bitwise_equal 53723 outside_tolerance 0"
N01 | nocode | 科研（8）11:27 的答复（主聊天转来）和本会话对后果的判断
N02 | nocode | 本件只交文件，没有要执行的动作
N03 | nocode | 本会话这次没有向 118 和 133 发送或运行 r4；本机测试用的是替身场景和替身模型
N04 | nocode | 第一次替身运行的报错留在本会话记录里，旧替身模型存为 r4\tests\superseded\womd_dense_run01.py
N05 | nocode | 本会话的推断或建议，依据写在同一条里
```
