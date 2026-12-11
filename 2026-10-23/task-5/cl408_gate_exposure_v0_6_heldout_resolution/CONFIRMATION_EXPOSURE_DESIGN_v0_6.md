# nuPlan exposure design v0.6 confirmation

| v0.5 finding | Verdict and v0.6 evidence |
|---|---|
| 1. Bootstrap stream | **Resolved (137).** Each band fixes its support family and UTF-8 day order, resets PCG64, and draws once per nonempty block in X, Y, other order, including zero-coefficient blocks. With the same day inputs and bound implementation, every estimable band has identical endpoints, including the full and known-city control bands. No band retains a draw-order ambiguity. Line 137 alone fixes indices. Independently coded float64 means can differ in the last bit for any band, including e(J). |
| 2. First pair with no band | **Resolved (179, 184, 192).** The first applicable decision row governs when arms reach different stages. With complete receipts and a scientifically unavailable band, the terminal row records “precision undetermined,” releases available points and coverage, and marks unsupported dependent points NA. Dispatch and release require complete receipts. |
| 3. Secondary outputs | **Resolved (42, 151–157).** The city, exclusion and leave-one-out rows use the 20261007 pair’s original support. Only the post-addition outputs in row 157 use four-model common support. |
| 4. Numerical implementation | **Resolved (173, 175).** The design binds the implementation SHA and NumPy version before scientific values are seen. It specifies float64, array layout, `numpy.var(x, axis=-1, dtype=numpy.float64, ddof=1)`, and exact equality to zero for observed and resampled SE. The sealed record preserves these choices. Neither the variance call nor the zero test leaves discretion that could move the strict unrounded comparison with 3.1852250056378315 mm. |

**2. Diff.** The independent zero-context diff has 29 hunks. All 32 replaced lines and the single insertion at line 192 map to the seven revise items. The other 232 lines match byte for byte, including T3 line 171 and its line ending.

**3. Markers.** All four groups (Q5b, Q6, Q7, Q8) now carry “〔裁定：11-20 12:19 记录〕”. Their rulings are preserved. Alongside the Q7 rewrite at 137, Q6 gained the prescribed numerical and recording instructions at 173 and 175, Q5b’s citations changed at 233, and §10 records the ruling sources.

**4. Held-out references.** Lines 223, 225, 233 and 235 name the relevant sections and assign version and SHA-256 binding to 7b. Each exposure rule is stated locally or explicitly delegated to the independently frozen held-out registration. At 235, replace “Q9” with the bound section heading for matched-window exclusion outputs. This is an editorial correction. The sentence already delegates the output scope.

**5. New faults.** I found no new fault affecting execution, interpretation or the freeze decision in the changed lines or their immediate consequences.

**Review limits.** The dispatch and all eight listed input hashes matched. This offline review covered the edits only. I did not execute study code, contact a server, inspect restricted data or results, or verify a future 7b binding.

Ready to freeze: yes
