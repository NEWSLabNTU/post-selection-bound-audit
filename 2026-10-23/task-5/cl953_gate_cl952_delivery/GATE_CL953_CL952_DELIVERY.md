# 把关记录 CL953：CL952 三处修订的交付（留出登记 v1.1 位移份额脚本，修订目录）

级别 1 - 脚本与演练可重做；本件若有错，代价是带着一处没检出的缺陷进入 7b 的接入，接入时的无标签演练还有一次机会发现。本件不放行 7b、任何标签读取、封存或冻结。
Action: none
写于 2026-12-05 10:11（UTC+08:00），审查会话「模态翻转做强」。所把关的交付是执行方报告 [C01]、修订的验收计划 [C02]、接口说明 [C03]、改过的两个生产文件 [C04][C05] 与修订的演练脚本 [C06]；依据是我的补充 [C07] 与上一份把关记录 [C08]。技能与工具按现行发布 [C09]。[N01]

## 1 结论

收。三处修订都落实了我在补充里写的性质，被检出情形都经过生产代码。7b 之前“脚本定稿并记摘要、七项全部跑通”这一条 [C10]，以修订目录里的这一套文件为准：四个生产文件的摘要见 [C04][C05][C11][C12]。接入 7b 另有事项要带（第 4 节），不属本交付。[N01]

这是脚本就绪，属工程准备，不产生新的科学结果。[N01]

## 2 三处修订的核对

**第 7 项。** 期望值由读回的封存件的成员、份额与增量复算 [C13]，观察值取生产结果的点值 [C14]，向核对函数传替代值的入口已去掉。演练的被检出情形在生产函数形成 V″ 的地方换了份额，再过同一个核对 [C15]。执行方记录：登记的故障下三式里 V″ 一式失败，观察值 2.708450423518 mm，参照值 1.712528770139 mm [C16]。[N02]

我自己的探针 [C17] 在同一套文件上（摘要逐个对过 [C18][C19]）把上一轮核对放过的各种故障重做一遍，故障都放在生产函数形成该量的地方：登记的故障、任意份额 0.9、把 σ″ 用到 V′ 上、把 σ″ 用到 V 上、给 V″ 配 G′ 的成员，核对都对出错的那一式报失败，其余两式通过 [C20][C21][C22][C23][C24]；正确时三式都通过 [C25]。[N02]

**权重。** 封存之前由同一份录制、车日映射复算三级权重，逐窗比相对差 [C26]，不符即按输入失败处理 [C27]。执行方记录：一个系统换成窗口等权时合并位为失败，明细在私有件，两条流都是 0 字节 [C28]。我的探针：替身的权重通过；窗口等权、整体加倍、一个窗偏 1e-9、一个窗为非数，都不通过；一个窗偏 3e-13 通过 [C29][C30][C31][C32][C33][C34]；换第三个系统做同样的故障，合并位为失败，两条流为空，私有件里没有份额 [C35]。[N02]

**分点并列。** 演练调用生产的取组函数 [C36]：六个出手窗，分点 4 mm，等于分点的那一窗不入组，生产成员数 1，按大于或等于另算为 2，对照报不等 [C37]。[N02]

## 3 其余各项

| 项 | 出处 | 结果 |
| --- | --- | --- |
| 改动范围 | 两版生产文件逐行比较（我自己做的） | 位移与带两个文件逐字节未变 [C11][C12]；标签之前的文件只加了权重核对及其私有字段；标签之后的文件只改了第 7 项的函数 |
| 第 1 至 6 项在新摘要下重跑 | 执行方 R2 记录 [C16] | 通过情形与被检出情形都与上一轮相同 |
| R1 不重跑的依据 | 执行方的逐项比较 [C38]，我读了比较脚本全文 | 入口及其可达的源码共 35 项逐字节相同 [C39]；R1 结果文件两目录摘要相同 [C01] |
| 验收计划先于重跑 | 计划文件时间 [C40] 对重跑的开始时间 [C41] | 早约 16 秒；计划所列演练脚本的摘要与文件相同 [C06] |
| 报告对未经生产代码的情形的说法 | 报告全文 | 如实写了 P4 的反例是对手写对象的检查 |
| 接口说明 | 两版比较 | 更新了第 7 项的入参与权重失败的私有字段，并写明两种失败的明细分开进私有件 [C03] |

## 4 接入 7b 时要带上的事项（在上一份记录第 6 节的五条之外，新增两条）

1. 权重核对按双精度、相对差 1e-12 判。单精度存过的权重过不了 [C42]。入口传入的权重须是按冻结件第 1.2 节在双精度下算出的。[N02]
2. 开发集与留出集的真实权重是否过这条核对，本轮未核：R1 不经过封存入口，本交付没有连 241。接入时先在无标签数据上过一次封存入口；不过是停在标签之前，不损失标签读取。[N02]

上一份记录里“输入出错与三项核对失败应分开记”一条，接口说明已写明 [C03]，由入口落实。[N01]

## 5 读了什么、没读什么

全文读了：执行方报告、修订的验收计划、R2 的记录与用时文件、R1 依赖比较的脚本与结果；两版标签之前、标签之后文件的全部差别及第 7 项函数全文；两版演练脚本的全部差别；两版接口说明的差别。[N01]

没读：修订目录里未改的文件（摘要与上一轮相同，上一轮读过）；提交检查的两份回执只看了末行。[N01]

未核：执行方所说本轮没有连 241、没有追加访问日志，是执行方自述；开发集访问日志按规定不打开。[N01]

```claims
C01 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\REPORT_CL952.md | 2c4f5af66f3cc00bd655bcc3132a58d3485eae83b726d3679a2865d71aa936f2
C02 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\ACCEPTANCE_PLAN.md | 0be0eecbb85e659dd8694e30da86e3302339cec036d306daa36df8487011fc46
C03 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\INTERFACE.md | d079a4fdc2a90978bad9d927de18d1cfe8ad72b475bb354f97b5fb88b1ab41a0
C04 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\prelabel.py | 0bfe9ee2b4f6718274c8e59025fc780ffbac74933442b7b42d8838be8b6cbdb1
C05 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\postlabel.py | 1fadad15f1484a50f25398e8a6526c50421d8c8a0f6b29f04455ed8b0ff2eb66
C06 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\run_r2.py | 7225fd4df4cfbaef59e67f82cee2fffc0ba7541a36e795751f1dbabe38ad7eb9
C07 | sha | T5\cl952_gate_cl949_delivery\SUPPLEMENT_CL952_TO_CL949_CHECK7_AND_WEIGHTS.md | 4ba9f73d95b49ddea63887f3f594d8abcc2e6c8c3e0332cf9b635ac61e68908c
C08 | sha | T5\cl952_gate_cl949_delivery\GATE_CL952_CL949_DELIVERY.md | 89dd795ccc5ad8e7412471afd80e12431b7b7d136ff501fa314846d4b3d61d05
C09 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
C10 | line | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | 102 | contains "7b 之前：脚本定稿并记摘要，七项全部跑通"
C11 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\displacement.py | 7dfaef9a6d42be31e958b0841d7e1cfe6d65cf1a658a63c186ead768827825e6
C12 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\bands.py | 9d394c0ecb2e3f8a61afffb49feb2313f8185a6a411e9636aeb17eb79db8a80e
C13 | line | T5\cl949_heldout_v1_1_scripts\exec_r2\postlabel.py | 82 | contains "point(windows.series(np.where(geometry['members'], increment, 0.0)))"
C14 | line | T5\cl949_heldout_v1_1_scripts\exec_r2\postlabel.py | 84 | contains "observed = result['terms'][name]['V']"
C15 | line | T5\cl949_heldout_v1_1_scripts\exec_r2\run_r2.py | 209 | contains "with patch.object(displacement, 'use_group', use_wrong_sigma):"
C16 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\records\R2.jsonl | 76ba29d35cbeee358561faf2aee479a7fc5f131ac3ffc2b0189b453b0e720912
C17 | sha | T5\cl953_gate_cl952_delivery\probe_cl953.py | a05f4375761691dd397f1781b0cb5c981e7edd073f0242c4a64dd0c0fd492c28
C18 | output | T5\cl953_gate_cl952_delivery\PROBE_CL953_OUTPUT.txt | regex ^SHA prelabel\.py 0bfe9ee2b4f6718274c8e59025fc780ffbac74933442b7b42d8838be8b6cbdb1$ | exactly 1
C19 | output | T5\cl953_gate_cl952_delivery\PROBE_CL953_OUTPUT.txt | regex ^SHA postlabel\.py 1fadad15f1484a50f25398e8a6526c50421d8c8a0f6b29f04455ed8b0ff2eb66$ | exactly 1
C20 | output | T5\cl953_gate_cl952_delivery\PROBE_CL953_OUTPUT.txt | regex ^F1 V_double with sigma_first passed=V_prime:True,V_double:False,V:True observed=2\.708450423518 expected=1\.712528770139$ | exactly 1
C21 | output | T5\cl953_gate_cl952_delivery\PROBE_CL953_OUTPUT.txt | regex ^F2 V_double with sigma=0\.9 passed=V_prime:True,V_double:False,V:True observed=-5\.002222222222 expected=1\.712528770139$ | exactly 1
C22 | output | T5\cl953_gate_cl952_delivery\PROBE_CL953_OUTPUT.txt | regex ^F3 V_prime with sigma_second passed=V_prime:False,V_double:True,V:True observed=-4\.860919310184 expected=-2\.514162929746$ | exactly 1
C23 | output | T5\cl953_gate_cl952_delivery\PROBE_CL953_OUTPUT.txt | regex ^F4 V with sigma_second passed=V_prime:True,V_double:True,V:False observed=-0\.604137896528 expected=0\.391783756851$ | exactly 1
C24 | output | T5\cl953_gate_cl952_delivery\PROBE_CL953_OUTPUT.txt | regex ^F5 V_double with members_first passed=V_prime:True,V_double:False,V:True observed=-0\.604137896528 expected=1\.712528770139$ | exactly 1
C25 | output | T5\cl953_gate_cl952_delivery\PROBE_CL953_OUTPUT.txt | regex ^C0 correct passed=V_prime:True,V_double:True,V:True$ | exactly 1
C26 | line | T5\cl949_heldout_v1_1_scripts\exec_r2\prelabel.py | 27 | contains "relative = np.abs(given - expected) / expected"
C27 | line | T5\cl949_heldout_v1_1_scripts\exec_r2\prelabel.py | 101 | contains "raise ValueError('alpha differs from the three-level weights implied by the mapping')"
C28 | output | T5\cl949_heldout_v1_1_scripts\exec_r2\records\R2.jsonl | regex "equal_window_weight_bit": false, "private_integrity_failure": true, "private_mismatch_details": true, "stdout_bytes": 0, "stderr_bytes": 0\}, "expected" | exactly 1
C29 | output | T5\cl953_gate_cl952_delivery\PROBE_CL953_OUTPUT.txt | regex ^W0 fixture alpha passed=True mismatches=0$ | exactly 1
C30 | output | T5\cl953_gate_cl952_delivery\PROBE_CL953_OUTPUT.txt | regex ^W1 window-equal alpha passed=False mismatches=120$ | exactly 1
C31 | output | T5\cl953_gate_cl952_delivery\PROBE_CL953_OUTPUT.txt | regex ^W6 alpha doubled passed=False mismatches=120$ | exactly 1
C32 | output | T5\cl953_gate_cl952_delivery\PROBE_CL953_OUTPUT.txt | regex ^W3 one window off by 1e-9 relative passed=False mismatches=1$ | exactly 1
C33 | output | T5\cl953_gate_cl952_delivery\PROBE_CL953_OUTPUT.txt | regex ^W5 one window NaN passed=False mismatches=1$ | exactly 1
C34 | output | T5\cl953_gate_cl952_delivery\PROBE_CL953_OUTPUT.txt | regex ^W4 one window off by 3e-13 relative passed=True mismatches=0$ | exactly 1
C35 | output | T5\cl953_gate_cl952_delivery\PROBE_CL953_OUTPUT.txt | regex ^S1 third system window-equal: bit=False stdout_bytes=0 stderr_bytes=0 private_input_failure=True private_has_sigma=False$ | exactly 1
C36 | line | T5\cl949_heldout_v1_1_scripts\exec_r2\run_r2.py | 238 | contains "tie_geometry = group_geometry(np.ones(6, dtype=bool), d, np.full(6, 1 / 6))"
C37 | output | T5\cl949_heldout_v1_1_scripts\exec_r2\records\R2.jsonl | regex "cut_tie": \{"cut_mm": 4\.0, "tied_membership": false, "expected_membership": false, "production_count": 1, "non_strict_count": 2\} | exactly 1
C38 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\records\R1_SOURCE_COMPARISON.json | 9ec01c395557854d6ce20dbde13463d2cc54e12c9c0568f68ef73bce91b3bff3
C39 | output | T5\cl953_gate_cl952_delivery\PROBE_CL953_OUTPUT.txt | regex ^R1 comparison items=35 equal=35 all_equal=True$ | exactly 1
C40 | time | T5\cl953_gate_cl952_delivery\PLAN_MTIME_CL953.txt | 2 | contains "2026-12-05 02:05:27"
C41 | time | T5\cl949_heldout_v1_1_scripts\exec_r2\records\R2.runtime.txt | 1 | contains "started=2026-12-05T10:05:43"
C42 | output | T5\cl953_gate_cl952_delivery\PROBE_CL953_OUTPUT.txt | regex ^W2 float32-rounded alpha passed=False mismatches=120$ | exactly 1
N01 | nocode | 把关的范围、结论、接入事项的归属与已读未读清单；不是对代码行为的断言
N02 | nocode | 把关方的核对结果与接入事项；涉及代码行为之处另有逐行或输出声明
```
