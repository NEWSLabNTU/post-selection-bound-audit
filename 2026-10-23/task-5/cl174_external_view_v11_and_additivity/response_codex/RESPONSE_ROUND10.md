A1. Concrete defects

1. The unlock can authenticate different header bytes from those used to load the table.

Trigger: Let B be the approved real header, and let U name SHA256(B) and its three slice-header SHAs. Construct A by changing D[0,0,0] from 0 to 999, updating A's whole-D file hash and its first slice's D hash, while retaining B's three slice-header identifiers. Put A at HEADER.json and the changed arrays on disk. After labels.py lines 115-116 parse A, replace HEADER.json with B before line 81 hashes that path. Supply U through real_unlock or CL162_REAL_LABEL_UNLOCK.

Control flow: line 117 recognizes A as real; lines 119 and 69-83 validate U against the newly substituted B. Lines 122-137 validate the arrays against the already parsed A. Lines 89-92 accept the unchanged three slice-header identifiers, and lines 93-106 validate the altered arrays against A's altered per-slice declarations. Line 140 returns A and D[0,0,0]=999 although U approved B and the value 0.

Consequence: acceptance of a table not authorized by the unlock. This requires replacement during the call; it is not a counterexample with immutable files. A scratch execution confirmed refusal without replacement and acceptance with replacement at the header-hash boundary. The probe scheduled the replacement with a wrapper around sha256_file; the production-equivalent input is a concurrent replacement at that same boundary. It did not alter the loader's comparisons.

Fix: read HEADER.json once as bytes, parse those bytes, and compare the unlock's hash against the hash of those same bytes. Pass that digest into _check_real_unlock instead of having it reopen the pathname.

2. Three slice bindings do not cover arrays containing more than three systems.

Trigger: Use real-marked arrays D=(4,3,28), Gdel=(4,3,14), JS0=(4,3,1), switch=(4,1), with finite float64 numerical arrays and int8 switch. Give the header the correct whole-file hashes, shapes and dtypes. Its three slices identify systems 20261006, 20261007 and 20261008 and correctly bind array indices 0, 1 and 2; give all required source hashes valid values. The fourth system can contain any finite data, for example D[3,0,0]=777. Supply an unlock naming this exact header and those three slice-header SHAs.

Control flow: lines 129-134 compare shape and dtype only with the header's own declarations, so the leading dimension 4 passes. Line 89 checks that there are three slice declarations. Lines 93-106 then examine only out[name][0], [1] and [2]. Nothing requires out[name].shape[0] to equal 3. Line 140 accepts the extra, unbound system. The same defect occurs if just one array has extra system entries. A scratch execution confirmed acceptance.

Consequence: acceptance of a table whose content is not exhausted by the three declared slices. This case needs an unlock naming the malformed table; it does not bypass an existing unlock for a different, well-formed header. The normal assembler cannot produce it: assemble.py lines 91-100 require and stack exactly three slices. The demonstrated consequence is acceptance of unbound extra content, not a claim that the unchanged pipeline uses that fourth system.

Fix: in the real-only binding check, require every array to have a leading dimension of exactly len(SYSTEMS) before indexing its slices:

    if any(out[n].ndim == 0 or out[n].shape[0] != len(SYSTEMS)
           for n in ARRAYS):
        raise LabelRefused('real label arrays must contain exactly three systems')

Synthetic-marked behavior changes: none. For synthetic=True with the exact synthetic marker, line 117 makes real false, lines 118-119 are skipped, and line 120 applies the original marker condition. Lines 122-137 retain the original checks; lines 138-139 are skipped. Neither the environment unlock nor the new argument is consulted. The remainder of the file is unchanged by the diff.

A2. Binding and unlock gap

Yes: the two defects in A1. The authorized header need not be the parsed header, and the three per-slice checks need not cover the complete arrays. These are distinct from checking the declared slice/source hashes against external files. No further gap was found in the changed control flow under the stated construction and signing procedure.

A3. Enforcing the numeric delta

No, not reliably while retaining the existing loader/caller interface. run_pipeline.py line 106 passes only the table and feature paths; the loader receives neither a.delta nor the chosen numeric delta. The caller chooses the branch at lines 112-115 after the loader returns. Inspecting sys.argv inside labels.py would not reliably inspect the arguments actually consumed: main(argv=...) parses its supplied list at line 87, independently of sys.argv. A second environment assertion would likewise not enforce the value the caller uses.

Relying on the run script is acceptable for this single supervised run: yes. The stated procedure can fix the registered numeric delta before opening real labels and pass it explicitly to the unchanged caller. This is a procedural restriction on that one invocation, not an invariant established by the loader.

A4. Freeze verdict

Freeze after exactly these changes:

1. Authenticate the same HEADER.json byte snapshot that is parsed.
2. In the real branch only, require exactly three entries on every array's system axis.
B1 (committed before reading section 7)

The complete K x L table has KL-1 centered degrees of freedom. The additive fit uses K+L-2 = L+12 of them; its residual has (K-1)(L-1) = 13(L-1). Geometry does not force any positive observed R-squared: a purely interacting centered table can have R-squared zero. Under isotropic centered noise, the expected fitted fraction is (L+12)/(14L-1). For the 814 windows at L=2-26 this falls from 0.5185 to 0.1047; for the 818 at L=27-52, from 0.1034 to 0.0880; for the 800 at L>=53, from 0.0877 toward 0.0714. Window counts alone cannot give its day-equal mean. Thus shape can explain a substantial fraction at L=2, but cannot explain means of 0.9625 and 0.9563 or the 0.9104 and 0.8910 shares above 0.9 (section 4, R-squared rows).

The identity D=G_del+F puts deletion variation entirely in the row main effect. The large row shares of D (0.6181/0.5544) and alpha-versus-deletion Spearman (0.9666/0.9592) show how strongly that mechanism contributes. More informative about filling is F's candidate share (0.8220/0.8163), with row shares 0.0594/0.0546 and interactions 0.1186/0.1291. F and D have exactly the same double-centered residual; their interaction fractions have different denominators. Together these rows support approximate within-seed separability, not zero interaction or cross-seed agreement of either main effect.

High variance fit does not imply exact optimization: additive argmax recovers mean fractions 0.9110/0.8939 of H but selects the exact best swap in only 0.5534/0.4850 of windows. Mode-changing best swaps have markedly lower mean R-squared (0.8523/0.8594 versus 0.9688/0.9631); this is an association, not evidence that changing mode causes the interaction. The sampled-fit result supports useful economy for this specified search: roughly 60.4 passes recover 0.9403/0.9377, but the 10-random-swap result is a different budget and cannot establish superiority at equal cost (section 4, argmax, mode, and sampled-fit rows).

B2 (committed before reading section 7)

I would run one paired, within-window cross-seed main-effect agreement analysis. For s in {2,3}, compute alpha_swo = mean_i D_swoi - mean_oi D_swoi and beta_swi = mean_o D_swoi - mean_oi D_swoi on the complete stored table. Compare alpha_2 with alpha_3 over the same 14 physical removed objects, and beta_2 with beta_3 over the same L physical added objects, using Spearman correlations r_remove,w and r_add,w with average ranks for ties. This directly addresses the two unknown comparisons in section 5; the weak whole-table correlation 0.177 mixes them.

Use L>=2, with no selection on positive H, gain magnitude, or native loss. Both correlations and their difference use exactly the same windows: those where all four effect vectors are nonconstant and finite. Constant vectors have undefined correlation, not correlation zero; exclude such windows from both channels and restrict conclusions explicitly to this common support. L=0 is absent and L=1 cannot identify candidate ordering. At L=2 the candidate correlation is necessarily +/-1 without ties, so retain it but interpret the stratum accordingly. Nonfinite stored gains make that window undefined; they are not imputed.

For each channel and the paired difference d_w=r_remove,w-r_add,w, average windows within recording, recordings within vehicle-day, then days equally, using the common eligible support throughout. Compute the same paired summaries within the three given L strata (2-26, 27-52, >=53) as part of this analysis, so unequal candidate counts do not silently determine the interpretation. Obtain 95% percentile intervals by 10,000 paired bootstrap resamples of vehicle-days, retaining each sampled day's entire hierarchy and using the same draws for both channels. The point contrast is the day-equal mean of d_w; use 0.10 correlation units as my stated descriptive threshold for materially different agreement, not a threshold derived from observed outcomes.

A difference above +0.10 favors removed-object agreement; below -0.10 favors added-object agreement; otherwise the point estimates are about equal. An interval wholly beyond the relevant boundary supports a material difference; wholly within [-0.10,+0.10] supports approximate equality; otherwise the material comparison remains unresolved. An interval for a channel wholly above zero supports positive shared ordering for that channel. Positive agreement in both channels supports both; positive agreement only in removal or addition supports that component alone, without proving the other absent. Both channels near zero support neither separately in the rank sense; negative agreement means reversed ordering, not a shared ordering. If stratum contrasts reverse direction, the conclusion is candidate-count dependent rather than a universal removal/addition advantage.

This locates shared main-effect rankings, not a percentage attribution of the roughly 0.52 swap-transfer ratio (section 5). Near-zero main-effect correlations can coexist with transfer concentrated in extremes or interactions; this analysis would not distinguish those explanations. The reported 0.823 H correlation and 0.900 native-loss correlation concern window difficulty, and do not answer the object-identity question.
B3. Assessment after reading section 7

Defects in the candidate's stated statistical design: none. It is the same core analysis I committed to in B2: cross-seed Spearman agreement of the two fitted main effects within each window, followed by day-equal aggregation and the stated L strata. The common physical identities in section 1 make the comparisons meaningful. Unequal vector lengths make the L=2 candidate statistic coarse, but do not by themselves create a directional bias; the candidate already includes the L stratification.

Merge them into the single B2 analysis: retain that common core and use B2's explicit tie handling, common defined support, paired contrast, materiality boundary and day-cluster intervals. These specify how to execute and interpret the candidate, rather than repair a demonstrated bias. In particular, correlations of constant vectors must not be assigned zero, and a removal/addition contrast must not silently compare different window populations. B2 is more fully specified; its underlying statistic is not better than the candidate's. Neither analysis, by itself, attributes the transferred gain in millimetres to the two components (section 5, swap-transfer row).

B4. Committed probabilities from sections 4 and 5

Using B2's day-equal contrast and 0.10 materiality boundary:

- Removed-object agreement materially higher: 50%.
- Added-object agreement materially higher: 20%.
- About equal: 30%.

I favor removal by 30 percentage points over addition, or odds of 2.5:1 between those two directional outcomes. These are judgmental probabilities, not estimates from uncomputed effect correlations.

The strongest direct clue is best-deletion transfer of 0.523 and 0.468 (section 5): selecting a removal alone already transfers substantial benefit, of similar relative size to swap transfer of 0.524 and 0.518. The alpha-versus-deletion correlations of 0.9666 and 0.9592 connect that clue to the proposed removed-object statistic (section 4). D's larger removal shares, 0.6181 and 0.5544, make that explanation plausible, although variance share is not cross-seed agreement.

The counterweight is F's strong candidate shares, 0.8220 and 0.8163 (section 4), and the large increase from one random candidate to all candidates: 37.26 to 79.00 and 34.88 to 83.54, versus deletion values 36.63 and 33.82 on the same L>=32 support (section 5). Candidate identity matters substantially within a seed; these rows keep an addition advantage credible, but do not show that its ordering transfers.

I retain 30% for equality because the deletion-transfer and swap-transfer rows concern selected extremes and different denominators, not the whole-vector rank correlations being predicted. The weak whole-table agreement of 0.177 and only 193 identical best swaps out of 2,455 windows also prevent confidence in a simple shared ordering (section 5). Finally, H agreement of 0.823 is accompanied by native-loss agreement of 0.900: those window-level correlations supply little evidence favoring either object effect (section 5).
