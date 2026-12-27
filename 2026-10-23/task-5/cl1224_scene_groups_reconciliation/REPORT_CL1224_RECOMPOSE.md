# CL1224 | 开发集三档对回主表 · 总误差与机会分解 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-14 23:14 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

## 已核　两套分母

开发集既有 2915 窗，146 段，40 个车辆日，三颗等权。单位 mm。E 为 F0 总误差 S − N6，原主表 G 为对应总收益 S − N6。共用的误差基准相消，G = −E。CL1218 锁定页第 22 行同时要求档内重新等权和全体权重分解 [C01][C02][C03][C08][C09]。

本机按 C05、C06，调用 C04。按原程序源码取出 fsum_mean 与 agg3，不执行其它业务代码。逐窗只在内存取已计算的两项开发收益差。无另两集读取，没有重抽新带。准确输入路径、原函数和摘要见 C05 第 10 行以下及绑定清单。原始汇总数以 C07 为准 [C02][C04][C05][C06][C07][C08]。

**档内均值**　只保留该档的窗，在每段内等权，再把有该档的段在各日内等权，再把有该档的日等权。各档分别覆盖 144、137、128 段和 40、39、38 日。用 1100、910、905 窗去加权这三个均值，确得 −2.102800386。它混合了重新归一后的三套权重，无法还原原主表 [C01][C03][C04][C07]。

**对回总体**　全体中日 d 有 R_d 个录制段，段 r 有 n_dr 个窗。每窗原权重 w = 1 / (40 × R_d × n_dr)。每档在全体上保留全部窗，把档外的贡献设为零。调用原 agg3 三次，分别得到 ∑w·I档·E。表中“全体权重下的档均值”用该贡献除以该档原权重之和，仅用于对账。直接用档内均值乘原权重也不对 [C01][C02][C04][C07]。

| K | 窗数 | 原权重之和 | 全体权重下的档均值 | 对总体 E 的贡献 |
|---|---:|---:|---:|---:|
| 0–4 | 1100 | 0.342678571 | −3.356724393 | −1.150277520 [C07] |
| 5–9 | 910 | 0.313587798 | 0.052218489 | 0.016375081 [C07] |
| ≥10 | 905 | 0.343733631 | −3.978637910 | −1.367591655 [C07] |

按未舍入贡献相加得到 E = −2.501494093633354，G = +2.501494093633354，与原表总体值相减为零。中档档内均值为负，全体权重下的档均值为正，两列分母不同。展示值舍入后求和可有末位差异 [C07][C08]。

| 系统 | 三档贡献合计 E | 原主表 G | 反号后绝对差 |
|---|---:|---:|---:|
| 06 | −2.743648052121 | +2.743648052121 | 0.00e+0 [C07][C08] |
| 07 | −3.016441009993 | +3.016441009993 | 4.44e-16 [C07][C08] |
| 08 | −1.744393218786 | +1.744393218786 | 2.22e-16 [C07][C08] |
| 三颗等权 | −2.501494093633 | +2.501494093633 | 0.00e+0 [C07][C08] |

## 已核　机会占比和方向并列

有机会定义为 L>0。用本档内同一套层级权重算 p 和加权条件均值。条件均值等于把 L>0 的加权误差差之和除以 p。这里不再删除无机会段后重新等权。三颗在 L=0 的窗上 E 均为零，故 p × 条件均值等于档内 E。下列乘积从未舍入数得到 [C01][C02][C03][C04][C07]。

| K | 有机会窗 / 全窗 | p | 有机会时 E | p × 条件均值 | 06 档内 E | 07 档内 E | 08 档内 E |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0–4 | 667 / 1100 | 78.716098% | −3.533925 | −2.781768 | −2.137050 | −2.028988 | −4.179266 [C03][C07] |
| 5–9 | 883 / 910 | 97.741902% | −0.150205 | −0.146813 | 0.676402 | 0.683514 | −1.800354 [C03][C07] |
| ≥10 | 905 / 905 | 100.000000% | −3.244330 | −3.244330 | −4.969031 | −6.075756 | 1.311797 [C03][C07] |

方向记录。5–9 档 06、07 为正，08 为负。≥10 档 06、07 为负，08 为正。0–4 档三颗为负。只报告数值和方向，不作趋势、反转或因果判断。原分组和 Q6 不动 [C01][C07][N01]。

```claims
C01 | sha | T5\cl1218_autobot_dev_scene_groups\LOCK_CL1218_DEV_GROUPS.md | cdafaf387d13dbe4e17263d9224170ab9e375937623de71e131726d23fbe45f4
C02 | sha | T5\cl1218_autobot_dev_scene_groups\dev_groups.py | a230ca8f110837de19d22977dbd669c639bda0a749ce12e72e64df4638b5ed01
C03 | sha | T5\cl1218_autobot_dev_scene_groups\dev_groups.json | 9034d5637fb7ae53d6afc63ab88db27bba551b6df0b42f90ff4269009ff8dffb
C04 | sha | T5\cl1224_scene_groups_reconciliation\recompose_r2.py | 18991ad974207a5127e20fe5b6bab65a5bf17265e7a69439eef5b8b77fd402ed
C05 | sha | T5\cl1224_scene_groups_reconciliation\PLAN_CL1224_RECOMPOSE_r2.md | 413c17530ea8f6a318cafb1e5021a0f3007fb46eb0493f08179f910a25563c4d
C06 | sha | T5\cl1224_scene_groups_reconciliation\CLAIMS_PLAN_CL1224_RECOMPOSE_r2.txt | 3afe26c4bb3263f0fe904a0ac0404bc02b46322f8d6e0478f141545148c127f8
C07 | sha | T5\cl1224_scene_groups_reconciliation\RECONCILED_CL1224.txt | 6209ac253199bf2d71e028b889fd97465cf1959adf8c9f1953773e335fdcd358
C08 | sha | T5\cl259_direction_prior_selection_controls\results\real\out\SUMMARY.json | 937d30047be19ca1a91f6667b22bad515cd0ce3e533841651dec1338ad50361b
C09 | sha | T5\cl1218_autobot_dev_scene_groups\REPORT_CL1218_DEV.md | f3124cdd9a105b9920cb3c405f8ed172debf42e46293e848eb16b6be07ad7f08
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
