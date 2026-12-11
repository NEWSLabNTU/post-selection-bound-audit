# Round 28 · Dependency list

Internal decision record. The sources are the registration, access rule, executable source read as text, and historical aggregate reports. Each section gives the implications for an available choice, followed by original excerpts with one-based line numbers.

## Decision authority and scope

The question is whether to allow the current server writer to run. Each choice must specify a minimum and maximum inclusive count, distinguish the three populations, and state whether the same three pairs of endpoints govern all six retests. The consultation was requested before a production permission was set. The authority is the lead’s eventual recorded decision. The authority entry and input hashes belong to the later authenticated dispatch. A code freeze, test binding or historical sample count does not grant permission.

`cl352_draft_packet_round28/DISPATCH_CODEX_DRAFT_PACKET_ROUND28.md:18-25` · `cl352_draft_packet_round28/DISPATCH_CODEX_DRAFT_PACKET_ROUND28.md:38-47` · `cl286_noise_controls_execution/CODE_FREEZE_CL286_AMENDMENT_01.md:3` · `cl286_noise_controls_execution/CODE_FREEZE_CL286_AMENDMENT_01.md:60-64` · `cl286_noise_controls_execution/CODE_FREEZE_CL286_AMENDMENT_01.md:185` · `cl286_noise_controls_execution/amendment01/cl286_roles.py:239-250`

`cl352_draft_packet_round28/DISPATCH_CODEX_DRAFT_PACKET_ROUND28.md:47`

> At 19:16 on 19 November 2026 (UTC+8) the lead requested this consultation before setting the ranges. No range has been set. The truth stage will not be dispatched until the ranges are set.

`cl286_noise_controls_execution/CODE_FREEZE_CL286_AMENDMENT_01.md:64`

> The authenticated binding JSON has a `freeze_sha256`, a `files` map of role to absolute `path` and `sha256`, and a `seeds` map keyed by the three seed IDs. Each seed supplies ledger, actions, windows, t1, unlock, u32, support_windows, actions_spec and windows_spec. The bindings also name p12, p13, p23 and seal. CL168 accepts `list::<sha-list>::<entry>` or `json::<record>::<key>::<sha-list>::<entry>` for the originals. For CL168 writability, `cross_permitted.authority` names an authenticated source in `files`. Its rho_D, st and ts fields bind the inclusive ranges authorized for those groups. The subsequent dispatch must supply applicable support authority. Missing or unverifiable support triggers the registered pre-write stop. The test-only six-window bounds do not enter configuration.

`cl286_noise_controls_execution/amendment01/cl286_roles.py:243-250`

>         permits = self.binding.get('cross_permitted')
>         if not permits or permits.get('authority') not in self.binding['files']:
>             raise ValueError(f'CL168 pre-write permission unresolved: {counts}')
>         for field, n in counts.items():
>             bounds = permits.get(field)
>             if not bounds or not bounds[0] <= n <= bounds[1]:
>                 raise ValueError(f'CL168 pre-write stop: {field} count {n}')
>         return counts

## What one observation represents

The N2 retest compares one original model seed with that same seed under input perturbation. Scoring uses observed ego trajectories and masks on both sides. The guard counts windows, not swaps, frames, unique actions or vehicle-days. Each side uses its own S0 when forming the signed difference. A source with a nonpositive best gain abstains. An action identity must match across sides, and the deterministic tie rule operates before transfer. A destination loss still contributes.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:28-34` · `cl131_post_seed2_tools/tools/cl131/scoring.py:69-99` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:7` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:48` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:131-141` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:162-185` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:211-246` · `cl168_cross_seed_s2_s3/REPORT_CL168.md:40-44`

`cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:180-185`

>     H = max(0.0, float(Ds.max())) if len(Ds) else 0.0
>     a_star = None                                  # position in `swap` (tie order) of the oracle swap, None = abstain
>     if len(Ds) and float(Ds.max()) > 0:
>         a_star = int(np.flatnonzero(Ds == Ds.max())[0])
>         if int(np.sum(Ds == Ds.max())) > 1:
>             chk['windows_tied_max_swap'] += 1

`cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:232-239`

>     def tr(src, dst, D_dst_key, star_key):
>         st = src[star_key]
>         return float(dst[D_dst_key][st]) if st is not None else 0.0
>     for a, b, name in ((S, T, 'st'), (T, S, 'ts'), (S, S, 'ss'), (T, T, 'tt')):
>         row['g_' + name] = tr(a, b, 'Ds', 'a_star')
>         row['gd_' + name] = tr(a, b, 'Dd', 'd_star')
>     if L_w >= 1:
>         row['rho_D'] = spearman(S['Ds'], T['Ds'])

`cl131_post_seed2_tools/tools/cl131/scoring.py:93-99`

>     k = arrays['a_type']
>     s0 = int(np.flatnonzero(k == A_S0)[0])
>     m0 = int(arrays['top1'][s0])
>     if int(np.argmax(probs[s0])) != m0:
>         raise InvariantFailed('stored Top-1 differs from argmax')
>     J0 = J[s0]
>     D = J0 - J

## Set the correlation bounds

The candidate range is applied to one defined rank correlation per replaceable window. A window with fewer than two scores or a constant vector cannot enter the distribution. Average ranks apply within a window. The within-window correlations receive one vote each in the quantiles. Their reported day-equal mean has a separate aggregation. A narrow upper bound can bar a numerically large, valid population as well as flag unexpected support. Whether the upper bound is intended to detect an input change or address disclosure is a decision for the respondent.

`cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:51` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:84-105` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:294-308` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:320-344` · `cl286_noise_controls_execution/amendment01/cl286_roles.py:234-250` · `cl168_cross_seed_s2_s3/REPORT_CL168.md:40-49`

`cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:91-100`

> def spearman(x, y):
>     """Spearman with average ranks; None when n < 2 or either variable is constant."""
>     x, y = np.asarray(x, dtype=np.float64), np.asarray(y, dtype=np.float64)
>     if len(x) != len(y):
>         raise Stop('spearman: length mismatch')
>     if len(x) < 2 or np.all(x == x[0]) or np.all(y == y[0]):
>         return None
>     rx, ry = avg_ranks(x), avg_ranks(y)
>     rx, ry = rx - rx.mean(), ry - ry.mean()
>     return float(np.dot(rx, ry) / math.sqrt(float(np.dot(rx, rx)) * float(np.dot(ry, ry))))

`cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:341-344`

>     B.mean(2, 'within-window Spearman of D_w(.) over the 14*L_w swaps', 'both', 'rho_D', where=lambda r: r['L_w'] >= 1,
>            note='NA windows (a constant variable) excluded; three-level aggregation over valid windows', key='T2|mean')
>     valid = [r for r in rep if r['rho_D'] is not None]
>     B.dist(2, 'within-window Spearman of D_w(.): window distribution', 'both', [r['rho_D'] for r in valid], rep, valid)

`cl286_noise_controls_execution/amendment01/cl286_roles.py:239-240`

>         counts = {'rho_D': sum(r['L_w'] >= 1 and r['rho_D'] is not None for r in rows),
>                   'st': sum(r['a_s'] is not None for r in rows), 'ts': sum(r['a_t'] is not None for r in rows)}

## Set the two transfer bounds

Each direction selects on its own source oracle’s decision. Conditional distributions can differ in size. Each observation is the destination’s gain in mm at the source-chosen swap. The full-window, zero-extended transfer mean with a nominal band is a different statistic. T4 splits gains by the threshold into three counts and reports the separate boundary count. These smaller cells have no within-class quantiles. A decision to use different bounds for correlation and gain can be expressed in the existing three fields.

`cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:45` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:108-110` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:167-185` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:232-246` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:345-375` · `cl286_noise_controls_execution/amendment01/cl286_roles.py:234-249` · `cl168_cross_seed_s2_s3/REPORT_CL168.md:95-100` · `cl350_review_cl286_amendment01/REVIEW_CODEX_CL286_AMENDMENT_01.md:107`

`cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:347-351`

>         a = B.mean(3, 'oracle-action transfer: day-equal mean of D^(dst)_w(a*_src), all windows (zero extension)', label,
>                    'g_' + d, band=True, note='a*_src abstains -> 0', key='T3|%s|mean' % d)
>         h = B.mean(3, 'H-bar of the destination seed', label, hcol, key='T3|%s|Hbar_dst' % d)
>         B.rec(3, 'ratio: transfer mean / H-bar of the destination seed', label, 'ratio of means',
>               ratio(a['total'], h['total']), allw, allw, note='point only', key='T3|%s|ratio' % d)

`cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:360-368`

>         sel = [r for r in rows if r['a_' + src] is not None]
>         g = [r['g_' + d] for r in sel]
>         for cls in ('>m', 'within', '<-m'):
>             B.rec(4, '2: transfer gain class %s (m = %r; within = [-m, m])' % (cls, M_MM), label, 'windows',
>                   sum(1 for x in g if classify(x) == cls), sel, sel, NR + '; windows where a*_src is not abstain',
>                   key='T4|%s|%s' % (d, cls))
>         B.rec(4, '2: transfer gain exactly equal to +m or -m', label, 'windows', sum(1 for x in g if abs(x) == M_MM),
>               sel, sel, NR + '; boundary reading check', key='T4|%s|eq_m' % d)
>         B.dist(4, '2: transfer gain window distribution (a*_src not abstain)', label, g, sel, sel)

## Use the ranges to admit or stop the current output

The five statistics are fixed. Order statistics can expose exact values even with an anonymous aggregate row. For a sorted cell of size four the 25th percentile is 0.25 x₁ + 0.75 x₂ and the 75th is 0.75 x₃ + 0.25 x₄. Known extrema therefore determine the two interior ranks. At size five every output is an order statistic. Above five, five quantiles alone generally leave degrees of freedom, although extrema, ties, other summaries or information about membership can still matter. These are algebraic implications, not release criteria. An empty group has empty quantile values. The other tables and identified per-window scalar file still have their own specified contents. No separate range controls the all-window median of the absolute native-error difference.

`cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:51` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:103-105` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:285-299` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:320-322` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:329-385` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:420-439` · `cl168_cross_seed_s2_s3/REPORT_CL168.md:44` · `cl286_noise_controls_execution/amendment01/cl286_roles.py:234-255` · `cl350_review_cl286_amendment01/REVIEW_CODEX_CL286_AMENDMENT_01.md:107`

`cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:51`

> QUANTS = (('min', 0.0), ('q25', 0.25), ('median', 0.5), ('q75', 0.75), ('max', 1.0))

`cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:103-105`

> def quantiles(vals):
>     x = np.asarray(vals, dtype=np.float64)
>     return {name: (float(np.quantile(x, q)) if len(x) else None) for name, q in QUANTS}

`cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:376-381`

>     B.mean(4, '4: |J_w(S0) seed s - J_w(S0) seed s\'|', 'both', 'absdJ0', note=NR, key='T4|absdJ0|day')
>     x = np.array([r['absdJ0'] for r in allw], dtype=np.float64)
>     B.rec(4, '4: |J_w(S0) seed s - J_w(S0) seed s\'|', 'both', 'window-equal mean', float(np.mean(x)), allw, allw, NR,
>           key='T4|absdJ0|wmean')
>     B.rec(4, '4: |J_w(S0) seed s - J_w(S0) seed s\'|', 'both', 'window median', float(np.median(x)), allw, allw, NR,
>           key='T4|absdJ0|median')

`cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:436-439`

> WINDOW_COLUMNS = ['window_id', 'vehicle_day', 'recording_id', 'L_w', 'J0_s', 'J0_t', 'absdJ0', 'H_s', 'H_t', 'Hdel_s',
>                   'Hdel_t', 'rho_D', 'rho_self_s', 'rho_self_t', 'a_s', 'a_t', 'same_a', 'both_abstain', 'd_s', 'd_t',
>                   'g_st', 'g_ts', 'g_ss', 'g_tt', 'gd_st', 'gd_ts', 'gd_ss', 'gd_tt']
> TABLE_FILES = {1: 'T1_H_consistency.csv', 2: 'T2_D_within.csv', 3: 'T3_oracle_transfer.csv', 4: 'T4_supplement_posthoc.csv'}

## Apply one rule across comparisons or differentiate

The source of st is the same unperturbed seed for its two amplitudes. ts and rho_D depend on retest-side scores. Historical supports constrain plausibility and the roster supplies a structural ceiling. No historical pair is an actual original-versus-perturbed pair. The frozen function looks up a single dictionary by field, with neither seed nor amplitude as a key. Separate per-comparison bounds require implementation and binding changes plus review and a new freeze. A different range for each of the three fields is already supported.

`cl286_noise_controls_execution/amendment01/cl286_roles.py:234-259` · `cl286_noise_controls_execution/amendment01/cl286_analysis.py:148` · `cl286_noise_controls_execution/amendment01/cl286_analysis.py:150` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:7` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:48` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:136-139` · `cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:34` · `cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:47` · `cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:67-71` · `cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:83` · `cl168_cross_seed_s2_s3/REPORT_CL168.md:40` · `cl168_cross_seed_s2_s3/REPORT_CL168.md:65` · `cl168_cross_seed_s2_s3/REPORT_CL168.md:97-100` · `cl352_draft_packet_round28/DISPATCH_CODEX_DRAFT_PACKET_ROUND28.md:39-41`

`cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:47`

> | within-window Spearman of D_w(.) over the 14*L_w swaps | day-equal mean | both | 0.2777418133557236 | both | 0.20156906663754132 | both | 0.17700672400139944 | 0.2187725346648881 | 2455/40 | 2455/40 | 2455/40 |

`cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:71`

> | 2: transfer gain class >m (m = 3.2495481599264364; within = [-m, m]) | windows | 20261006 -> 20261007 | 1151 | 20261006 -> 20261008 | 1110 | 20261007 -> 20261008 | 1108 | 1123.0 | 2455/40 | 2455/40 | 2454/40 |

`cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:83`

> | 2: transfer gain class >m (m = 3.2495481599264364; within = [-m, m]) | windows | 20261007 -> 20261006 | 1149 | 20261008 -> 20261006 | 1120 | 20261008 -> 20261007 | 1117 | 1128.6666666666667 | 2454/40 | 2455/40 | 2455/40 |

`cl168_cross_seed_s2_s3/REPORT_CL168.md:65`

> | 有效窗口 / 有效日 | 2,455 / 40 |

`cl168_cross_seed_s2_s3/REPORT_CL168.md:99-100`

> | s → s′ | 2,454 | 1,108 | 916 | 430 | 0 |
> | s′ → s | 2,455 | 1,117 | 939 | 399 | 0 |

`cl286_noise_controls_execution/amendment01/cl286_roles.py:243-249`

>         permits = self.binding.get('cross_permitted')
>         if not permits or permits.get('authority') not in self.binding['files']:
>             raise ValueError(f'CL168 pre-write permission unresolved: {counts}')
>         for field, n in counts.items():
>             bounds = permits.get(field)
>             if not bounds or not bounds[0] <= n <= bounds[1]:
>                 raise ValueError(f'CL168 pre-write stop: {field} count {n}')

## Enforce the disclosure rule before the first write

The reviewer drafted registration Addendum 01 to settle execution questions. The lead approved the truth-access and disk-output provisions at 15:38 on 18 November and the addendum froze at 15:43. Entry 39 note 2 predates that freeze and documents why several aggregate quantiles could reveal individual truth-relative values. It records a reporting omission and an unresolved file-removal decision. CL152 counts valid boundary-swap and best-positive-mode-switch windows. The executor’s CL152 guard applies ≤4 before its description writer. For CL168 the specification requires a separate permission check and forbids a self-selected threshold. Neither the log incident nor the CL152 guard supplies the new decision.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md:3` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md:45-54` · `cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md:337` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:143` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:225` · `cl286_noise_controls_execution/amendment01/cl286_roles.py:181-228` · `cl152_seed2_oracle_descriptives/cl152_desc.py:249-256` · `cl352_draft_packet_round28/DISPATCH_CODEX_DRAFT_PACKET_ROUND28.md:29-36`

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md:48-50`

> - 每份 N2 扰动账本照正式流程读两次：打分一次，CL152 描述表一次（跨种子包装要读描述表里的 H̄′ 与 H̄^del′）。三颗种子、两个幅度共 12 次。
> - 合计 15 次，逐次记入访问记录。
> - 落盘：241 上照正式流程写标准的打分表与跨种子逐窗表，其中含逐窗、逐动作的 ADE 标量，与三颗种子正式打分时相同。不落盘的是真值坐标、逐帧误差向量、以及窗口数很少的格子的分位数。逐窗表留在 241，本机只留聚合量。

`cl286_noise_controls_execution/SPEC_CL286_v0_3.md:143`

> **写入与取回。** 241 上照正式流程写标准打分表、描述表与跨种子逐窗表。`score_ledger` 可写 J_top1_mm、minADE_mm、J_at_m0_mm、J_S0_mm 等逐动作或逐窗 ADE 标量；CL168 可写 J0_s、J0_t、absdJ0 等标准列，并按原流程由 staging 复制到 out。逐窗、逐动作表留在 241；本机的实验数值只留聚合量。真值坐标、逐帧误差向量、窗口数很少的格子的分位数不落任何文件，含 staging、日志、临时文件与 SSH 输出。启动 CL152 描述写表程序前，用该账本已打分的数据与已获准的无标签输入，在内存按 CL152 的筛选和字段有效性逐组数要写分位数的窗口（含有效边界替换组、最优替换使 Top-1 切换的窗口组）。任一组窗口数 ≤ 4 即在写前停止并报告，不增加真值访问。（`cl152_desc.py:249–264,347–354,384,422–423,525–529,584–596`）CL168 包装的 `quantiles` 对非空输入即取分位数。启动写表前，在内存依原筛选核对 `rho_D` 有效窗与各方向非弃权窗的数量。若实际格子触及禁写边界，或无法确认可写，停在生成文件之前，不自定小格阈值。原有正式资料只读。（补充:45–50，`scoring.py:103–130,147–178`，`cl168_cross.py:102–104,227–231,320–344,359–368,436–471`，`wrap_cl168.py:144–161`）

`cl286_noise_controls_execution/amendment01/cl286_roles.py:207-217`

>             if swaps:
>                 neg, _, _, best = min(swaps, key=lambda x: x[:3])
>                 if neg < 0 and best['mode_switch'] == 'True':
>                     switched += 1
>         if next(actions, None) is not None or min(bound, switched) <= 4:
>             raise ValueError(f'CL152 pre-write stop: boundary={bound}, switching={switched}')
>         return {'boundary': bound, 'switching': switched}
> 
>     def describe(self, seed, epsilon, access):
>         base = self.share(seed, epsilon)
>         self.description_guard(base)

## Keep, suppress or change what is written

The authorized server files include truth-derived scalars indexed by window and action. The prohibited classes of output apply even to temporary files and SSH. The local controller publishes the aggregate report or stop report and maintains access receipts. A desktop-only redaction cannot prevent a prohibited value landing in server staging. Changing the writer before its first write can remove extrema, change quantiles or withhold an entire summary, at the cost of losing the affected statistics and compatibility with the frozen outputs. Any such option needs review and re-freeze. Merely limiting who receives the report changes distribution, not the content of the first write. Server access control and association of exact values with named windows are separate issues.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md:50` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:143` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:216-221` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:225` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:420-439` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:455-471` · `cl286_noise_controls_execution/amendment01/vendor/wrap_cl168.py:144-180` · `cl286_noise_controls_execution/amendment01/cl286_roles.py:252-283` · `cl286_noise_controls_execution/amendment01/cl286_controller.py:92-108` · `cl286_noise_controls_execution/SUPPLEMENT_01_SPEC_CL286_v0_3.md:15` · `cl352_draft_packet_round28/DISPATCH_CODEX_DRAFT_PACKET_ROUND28.md:38-41`

`cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:459-465`

>     os.makedirs(a.out, exist_ok=True)
>     write_csv(os.path.join(a.out, 'window_cross.csv'), rows, WINDOW_COLUMNS)
>     B = build(rows, D152, ES, SI, city)
>     rec = reconcile(rows, B, D152, ES, recon)
>     for t, name in TABLE_FILES.items():
>         write_csv(os.path.join(a.out, name), [r for r in B.out if r['table'] == t], COLUMNS)
>     with open(os.path.join(a.out, 'BANDS.json'), 'w', encoding='utf-8') as f:

`cl286_noise_controls_execution/amendment01/vendor/wrap_cl168.py:158-161`

>     os.makedirs(a.out, exist_ok=True)
>     files = sorted(os.listdir(a.staging))
>     for fn in files:
>         shutil.copyfile(os.path.join(a.staging, fn), os.path.join(a.out, fn))

`cl286_noise_controls_execution/CODE_FREEZE_CL286_AMENDMENT_01.md:60-62`

> | CL168 | cl286_roles.py 234–283 | Count valid rho_D, s→t and t→s non-abstentions before staging. Check the applicable authorized ranges. Unknown or barred support stops before files. A permitted writer uses distinct staging; successful rc, reconciliation and equal m_mm=3.2495481599264366 precede official out. A failed run retains its unofficial staging. |
> | Scalar report | cl286_truth.py 104–132, 178–224; cl286_analysis.py 148–363 | Verify official scalar products again. Assemble source pairs and shares, call report_noise_controls, emit approved aggregates and provenance. STOP_REPORT_CL286.md records the stage and actual role statuses on an exception. Postprocessing has zero truth reads. |
> | Desktop publication | cl286_controller.py 100–108 | Fetch the remote aggregate report or stop file into truth_run_01. Append the success section to the local REPORT_CL286.md. Per-window and per-action products stay on 241. |

## Accept a stop or decline authorization

All three A reads precede the six B/C pairs. B precedes C, which has its own CL152 guard before opening truth. Each CL168 check follows completed B and C roles, before its wrapper or staging. Missing authority or failed bounds stops the driver. A rejection there occurs after 3 + 2i logged real accesses for comparison i, provided earlier roles succeeded. There is a stop report and no automatic retry or continuation. Earlier completed results remain on 241, but a partial run cannot stand in for the all-seed interpretation. Withholding authorization before dispatch avoids entering this truth stage and defers its deliverable. This differs from an authorized run stopping at its guard.

`cl286_noise_controls_execution/amendment01/cl286_truth.py:48-85` · `cl286_noise_controls_execution/amendment01/cl286_truth.py:135-139` · `cl286_noise_controls_execution/amendment01/cl286_truth.py:156-195` · `cl286_noise_controls_execution/amendment01/cl286_truth.py:218-224` · `cl286_noise_controls_execution/amendment01/cl286_roles.py:211-228` · `cl286_noise_controls_execution/amendment01/cl286_roles.py:241-262` · `cl286_noise_controls_execution/CODE_FREEZE_CL286_AMENDMENT_01.md:51-64` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:139` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:221` · `cl352_draft_packet_round28/DISPATCH_CODEX_DRAFT_PACKET_ROUND28.md:34` · `cl352_draft_packet_round28/DISPATCH_CODEX_DRAFT_PACKET_ROUND28.md:45-47`

`cl286_noise_controls_execution/amendment01/cl286_truth.py:169-179`

>         search, shares, extras = {}, {}, {}
>         for index, seed in enumerate(AN.SEEDS, 1):
>             rows = run('A' + str(index), seed)
>             search[seed] = search_summary(roles, seed, rows, db)
>         for index, (seed, eps) in enumerate(((s, e) for s in AN.SEEDS for e in AN.EPS), 1):
>             run('B' + str(index), seed, eps)
>             verify_products(by_role['B' + str(index)]['products'])
>             run('C' + str(index), seed, eps)
>             verify_products(by_role['C' + str(index)]['products'])
>             stage = f'CL168 {seed} {eps}'
>             roles.cross(seed, eps)

`cl286_noise_controls_execution/amendment01/cl286_truth.py:221-224`

>     except BaseException as exc:
>         save_new(run_dir / 'STOP_REPORT_CL286.md', f'# CL286 stop\n\nStage {stage}\n\n{type(exc).__name__}: {exc}\n\n' +
>                  json.dumps([{k: r.get(k) for k in ('role','seed','epsilon','opens','gets','closes','status')} for r in receipts]))
>         raise

`cl286_noise_controls_execution/SPEC_CL286_v0_3.md:139`

> N1/N1b 三颗各一次，N2 是 3 颗×2 幅×（打分一次+描述一次）=12 次，共 **3+12=15 次**，逐次单记，失败也记实际窗数。中断时保存已读范围、停止点与状态，不自动重读。跨种子包装和最终重抽只读已保存的结果。（补充:45–50，登记:32–35,39–43,53–61，`REPORT_CL182.md:9–21,39–43,60`，`s2_desc.sh:23–29`，`cl168_cross.py:442–471`）

`cl286_noise_controls_execution/SPEC_CL286_v0_3.md:221`

> - 停止时只交当前状态 `STOP_REPORT_CL286.md`，写触发条款、受影响的种子/阶段、是否已读真值、已完成且可核的输出。不能安全在服务器写时留本机记录。不得用部分结果替代三颗同时满足的判读。（登记:34–35,86–101，派发:59–78）

## Independent check and unresolved facts

Only the factual scope check in independent review finding 12 informs the packet. The review inspected the identity of the populations, the count-only class cells, the all-window median and the absence of another subgroup distribution in the wrapper. Those observations were checked against both source files. The records reviewed here specify where the files go, but do not establish a list of named server readers, what auxiliary information a reader may hold, whether a derived scalar can be linked to a window from an aggregate alone, or a universal numerical definition of “very few.” The live retest counts are unavailable at the decision time.

`cl350_review_cl286_amendment01/REVIEW_CODEX_CL286_AMENDMENT_01.md:107` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:341-344` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:360-380` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:436-439` · `cl286_noise_controls_execution/amendment01/vendor/wrap_cl168.py:147-180` · `cl352_draft_packet_round28/DISPATCH_CODEX_DRAFT_PACKET_ROUND28.md:35-47` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:143` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:225`

`cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:342-344`

>            note='NA windows (a constant variable) excluded; three-level aggregation over valid windows', key='T2|mean')
>     valid = [r for r in rep if r['rho_D'] is not None]
>     B.dist(2, 'within-window Spearman of D_w(.): window distribution', 'both', [r['rho_D'] for r in valid], rep, valid)

`cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:366-368`

>         B.rec(4, '2: transfer gain exactly equal to +m or -m', label, 'windows', sum(1 for x in g if abs(x) == M_MM),
>               sel, sel, NR + '; boundary reading check', key='T4|%s|eq_m' % d)
>         B.dist(4, '2: transfer gain window distribution (a*_src not abstain)', label, g, sel, sel)

`cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:377-381`

>     x = np.array([r['absdJ0'] for r in allw], dtype=np.float64)
>     B.rec(4, '4: |J_w(S0) seed s - J_w(S0) seed s\'|', 'both', 'window-equal mean', float(np.mean(x)), allw, allw, NR,
>           key='T4|absdJ0|wmean')
>     B.rec(4, '4: |J_w(S0) seed s - J_w(S0) seed s\'|', 'both', 'window median', float(np.median(x)), allw, allw, NR,
>           key='T4|absdJ0|median')

The entry 39 precedent is documented by the following exact excerpt from note 2.

> 这几格的 q10 / q25 / q75 / q90 足以反解出每个窗口在 t = 10、20、30 的 u_x

`cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md:337`
