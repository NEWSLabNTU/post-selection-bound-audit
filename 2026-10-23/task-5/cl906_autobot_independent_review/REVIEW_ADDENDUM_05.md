VERDICT: FREEZABLE AFTER MUST-FIX
Tier 1 - a wrong reading would survive registration; the owner can correct the text before freeze.
Action: read-only

CL906 independent final review. CL635 release, research-core, commit gate v5. Input is CL905, output is this record for the owner. No compute or access spend. Replacement text below is in the language of the registration.

1. Inputs and estimand. CL905:21–28 agrees with the available ADE columns. Arms:181–201 writes total and increment, readings:172–195 uses differences of totals with the common baseline, and arms:71–86 maps an acted submenu index to the original replacement row, otherwise −1. Zero realized gain can still be an action. R5:55–61 binds the original ledger and the two mode identities. Use the first maximum, the registered 30 frames, the verified final roster and the common 20,000 rows, linear 2.5/97.5 percentiles (v0.3:50,63,440–452; 04:400–405). No missing trajectory or new reader output is required. One inaccurate independence claim remains. Cross-fitting withholds the focal outcome from its own choice, but the empirical cutoff and share depend on other scenes' choices, whose training folds can contain the focal outcome. [C01][C02][C03][C04][C05][C06][C08][C09]

Replace CL905:30 with “每个场景的选择由折外策略给出；在所选行号已固定后，A、D′、分点、G 与 σ 可由行号和无标签账本算出。分点与 σ 汇总全体场景，这里不主张它们与某一场景的真值统计独立。” [C01][C02][C04]

2. Geometry. With residual r and selected-minus-native displacement d, x′ is 1000 times the frame mean of ‖r‖−‖r+d‖. Taking absolute values and applying the reverse triangle inequality frame by frame gives the registered bound. See cl259_core:213–216, cl240_core:42–62, cl298_core:105–108,298–299. The N6 gain is subtracted in x. For example constant one-dimensional residual 1 m, d=0 and a successful N6 correction of 1 m give x′=0, D′=0 and x=−1000 mm on an acted duplicate trajectory. The example is algebraic, not an observation. [C07][C08][C09][C01]

3. Checks (CL905:54–58). The W anchor can detect a lost sign or pairing in the full-scene contrast. Common-row resampling and a linear seed average commute draw by draw; their order alone cannot be diagnosed. Independently resampling seeds can change the interval. The geometric check can reject a too-short misjoined displacement but any sufficiently long wrong displacement passes. The placebo has no rejection threshold; it describes random subsets of the observed cohort and is not a calibrated 5% test. A specific fault survives all three: select the smallest displacements in the same number as the intended G, then compute the share consistently for this wrong group. Neither anchor nor bound uses G and the random-group diagnostic sees the same group size. Both reported contrasts can change sign. [C01][C03][C05]

Replace the last sentences of lines 56 and 57 respectively with “全体场景的 W 锚点可发现部分配对、符号或重抽矩阵错误；在各颗共用同一重抽行时，线性的种子平均与场景均值可交换。” and “错配使位移短于实际收益绝对值时本项会失败；零违反不能单独证明行号正确。” [C01][C05][C07]

4. Readings (CL905:38–50,71). The estimand compares signed contributions, conditional on the realized split and seed-specific shares. A pooled sign need not be present in each seed. The positive, overlapping and negative bands support more, unresolved or less than proportional, respectively. A geometric ceiling supplies no proportional allocation law. For x, disclosure 2 is sufficient if each statement describes the relative contrast on S-acted scenes. A negative V need not mean positive gains came from small adjustments in each seed. A gate interval reaching zero does not establish absence of a positive mean. [C01][C05][C07]

Replace lines 40–42 with “下端大于零：按所登记的种子合并方式，大位移组的选择净收益贡献高于按其位移份额分配的参照。” “含零：数据不能区分高于或低于该比例参照；报 V′ 与带半宽。” “上端小于零：大位移组的选择净收益贡献低于该比例参照。” Replace line 44's quoted sentence with “出手场景的超出修正净贡献尚未确立为正。” Replace lines 46–48 with “下端大于零：在选择出手的场景内，大位移组相对 N6 的净收益贡献高于按选择位移份额分配的参照。” “含零：相对 N6 的净收益贡献与该比例参照的差异方向未定。” “上端小于零：大位移组相对 N6 的净收益贡献低于该比例参照。” [C01]

5. Disclosure. Registered seed-level and pooled summaries, four-cell aggregates and the single placebo fraction are class G. The four-cell safeguard at CL905:62 does not cover the cutoff, G/A summaries or placebo at lines 34,58. Distinct scenes matter even if repeated across seeds or draws. See v0.3:437–439 and 04:409. [C01][C02][C03]

Append to line 34 “所有内外报告均按格实际支持的不同场景计数，跨种子同一场景只计一次；支持数不超过 4 的格仅留标识、抑制标记和个数，优先于其他打印要求。逐场景的派生收益、分组与假组成员、逐抽样结果仅在内存中计算；安慰剂只留合规汇总。” [C01][C02][C03]

6. Separate freeze is compatible. Spec:37,42–43 explicitly identifies the CL428 freeze. Release:38,47,239–249 checks the named scientific-freeze evidence and fixed commit, the bound reader spec, configured addendum digest and projection-sign evidence. Those lines do not enumerate every registration file in a directory. Keep the new timestamp separate; retain the original release bindings. [C10][C02]

7. Edge cases and reporting conventions. Strictly above the linear quantile can give fewer than a fifth or no scenes. The formulas fix V, but a pooled cutoff, support and gain per mm do not follow uniquely from them. A one-passer pooled W anchor does not exist (readings:95–107,241–250). Empty acted sets, zero displacement mass and missing placebo bands need defined outputs before access. The following is one concrete completion, not a new scientific threshold. [C01][C05][C03]

Replace line 25's first sentence with “G 为 A 内严格高于线性 80% 分点的场景；等于分点者全部排除，G 可为空。” Append after line 28 “零颗通过时不报估计；一颗通过只给该颗描述，不给池化、联合锚点或读法；两颗以上才池化，使用原通过集合，标明通过颗数。A 为空时出手贡献为零，分点、份额与 V 类量无定义；A 的位移和为零时 σ 与 V 类量无定义；不得剔除这种种子后重算池。G 为空且 σ 有定义时其贡献及 V、V′ 为零，报告分组无区分力，不给方向读法。每毫米收益的分母为零时记 NA；小格规则始终优先。” [C01][C05][C03]

Replace line 34's reporting list with “逐颗列出分点、π、σ、A 与 G 的不同场景数和违反数。池化列出通过颗数、A 与 G 各自并集的不同场景数、违反的种子－场景对数；分点、π、σ 保留逐颗值。对 x′ 和 x，组贡献均为该组带指示量的全体最终场景均值（含组外零），各报点值，A 的贡献及 V 类量另给带。每毫米收益为组内有符号增量之和除以同组位移和，池化时先分别合计分子分母再相除。四格限定于 A，逐颗报告；个数份额与位移份额各以本颗 A 的相应总数与总位移为分母。” Retain the disclosure sentence in answer 5. [C01][C02]

Append to line 58 “按最终名单次序排列 A；每次在颗内无放回等概率抽取，200 次之间允许重复，同一假组在全部场景重抽中固定；每次重算该假组的位移份额，用本颗全体最终场景计算 V′ 和带。报可报告且带有限的次数与其中不含零的比例；无可用次数记 NA。该比例仅作描述，不设通过阈值。” [C01][C03]

Reading scope. Full: CL906 dispatch and CL905 candidate including its claims. Partial: CL872 §1 prohibitions; CL902 §1; CL904 draft lines 46–48,58; CL903 development comparison search; 04:399–411; v0.3:35–43,50,54,63,437–457; r5:55–61; dev35 arms:71–86,138–151,181–201, readings:95–107,172–205,230–260, release:38,47,239–249; kernel lines in answer 2. Source files and results inspected for the stated questions. Unread: sealed priors including the design-page probabilities, shared access logs, label data, other implementation and server contents. No candidate edit. [C01][C02][C03][C04][C05][C06][C07][C08][C09][C10]

```claims
C01 | sha | cl905_keyan2_womd_addendum05_candidate/WOMD_REGISTRATION_ADDENDUM_05_CANDIDATE.md | db147a939268c186a48763c152dad0400c4b750220a129f0d8806146a71f34d5
C02 | sha | cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md | 6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12
C03 | sha | cl428_womd_addendum04_freeze/WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C04 | sha | cl436_womd_reader_implementation/s12/records/cl879_merged_amendment/SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 3f0745eabdc85201bdd2d833b28a21a1702727a2d9195341272537e0ceca26d1
C05 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/readings.py | b21747f48262a55359320a14e701b647f20c0b31e146774fdffc6dd8474b2bdd
C06 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/arms.py | acdae238b5a855b1fe33fb16c459f98e7734fc0885dc76a437516819662f8bb7
C07 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl259_core.py | 1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68
C08 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl240_core.py | 00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40
C09 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl298_core.py | a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6
C10 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/release.py | eff5a314389f556c0b5c170df13d9a8495ea97ca6369108fe8335afc6d1c6e27
```
