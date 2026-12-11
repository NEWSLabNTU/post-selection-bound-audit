REVISE

# CL779 confirmation of Wayformer r8, design r8 and MTR insert r4

The three MUST items from CONFIRM6 are resolved for the reading-level comparison. One publication path remains open: axis 2 can count a window as certified identical even when the two scored ledgers select different best actions. The needed change concerns the numerator reported in the paper.

## Prior-item dispositions

| CONFIRM6 item | Disposition | Evidence |
|---|---|---|
| MUST 1. Rounded equality can hide an excess over the printed bound | **RESOLVED for axes 0 and 1.** An available pair receives the observed comparison only. The ordinary-precision check uses the absolute point difference, both sides of each endpoint range, and band usability. Its negative result says only that it detected no discrepancy. An apparent excess puts publication on hold. Where the comparison is unavailable, a bound sentence requires outward bounds, with the upper or outer ends printed. The earlier example in which both numbers round to the same value no longer licenses an inward-rounded published b. | C04:63,68–70,73–80; C05:7. |
| MUST 2. Input error enclosures and discrete branches | **RESOLVED for axis 1.** The access records loss-error radii with a code- and precision-based derivation. The fallback requires rigorous enclosures, positivity for the original and every required resample, enclosing order statistics, and all feasible transfer branches. A required input without a valid enclosure gives “undetermined.” Gain intervals can be derived by outward subtraction of the two enclosed losses. This is a sufficient specification for the fallback, conditional on the required enclosures actually being produced. | C04:41–52,58,63,70. |
| MUST 3. Product availability at the first seed's access | **RESOLVED.** Each seed writes its identified score primitives and radii, with independent formal and certificate receipts or failure states. Frozen actions, memberships, day series, transfer and three-system results are derived later, after their inputs and selections exist. Certificate failure leaves the formal receipt intact. | C04:57–61. |
| SHOULD. Diagnostic retention versus publication, including holds and undetermined outcomes | **RESOLVED in the publication rule.** A held pair can be retained for diagnosis, scientific publication waits for investigation, and a missing enclosure does not yield a fallback sentence. The design names both outcomes. Its short outcome summary could refer back to those conditions more precisely. | C04:63,68–70; C05:7,11. |

## MUST — Extend the publication rule to the best-action count

Section 4 uses stored formal gains in strict comparisons. Section 6 publishes the resulting count as a lower bound on identical best actions on axis 2. The outward-enclosure requirement expressly governs axis 1. The integrity check compares aggregate readings, endpoints and band usability; it does not compare each certified action ID with its available scored counterpart. Thus neither route protects the axis-2 numerator. C04:24,42,63,70,82.

**Counterexample.** Consider a synthetic window with two legal replacements. Use millimetres, a one-dimensional prediction held constant over all 30 frames, target zero, and an unchanged S0 loss of 1. Let h = 2^-54 and t = 2^-75. The two formal action losses are h−t and h+t. Under the other packing swap those two trajectories. The same-index action displacements are both 2t, and e(S0)=0. All comparisons can use finite scores, identical action IDs and the same Top-1 mode in both passes.

In binary64 with round-to-nearest, the adjacent values at and immediately below 1 are 1 and 1−2^-53; their midpoint is 1−h. Storing the formal gains therefore rounds 1−(h−t) to 1 and 1−(h+t) to 1−2^-53. The formal stored gain gap is 2^-53, exceeding e(a)+e(b)=4t. The gain-versus-abstention check passes as well. Section 4 counts the window. The alternate scores exchange places, so the alternate winner is the **other** action. The true formal gap was only 2t. The aggregate headroom is identical in both packings; a fixed policy's gain reading need not select either of these actions (it can abstain). Other seeds can have identical target gains for the two actions, so even the transfer-mean check need not expose the changed identity. This is an arithmetic example for the stored-gain rule, not an observation about either model.

For a fully scored pair, bind the per-window formal and alternate best-action IDs, including abstention and the registered tie order. A claimed certificate contradicted by those IDs must leave the published numerator and trigger investigation. If exact identity is unavailable, count a window as certified only when the entire outward enclosure satisfies every strict margin, including the abstention comparison. For two replacements the common S0 loss cancels, so the comparison can use the enclosed action losses directly. If a required enclosure is unavailable or overlaps the boundary, leave the window in the denominator and outside the certified numerator. This uses the primitives r8 already stages; it needs no label re-read. Apply the same validated status wherever a transfer bound uses the certified-source shortcut. C04:24,42,58,70,82.

## Design and MTR

- **NIT.** Design r8's short outcome summary says “exact comparison unavailable (axis 1 stands).” Its claim paragraph and the normative amendment already make clear that a fallback can be undetermined. Align the summary with those clauses. In the gate's historical account, r7 already checked each endpoint against its strict range; r8 makes the two signed tests explicit. C05:7,11; C04:63,70; C03:18; C07:63.
- **MTR.** The insert binds the r8 digest and correctly imports the revised staging, integrity check and publication rules. It also imports the same best-action count, so the axis-2 finding applies without a separate MTR-specific change in the mathematical rule. C06:3,7,11–22.

## Reading record

The r2 dispatch SHA-256 matched the supplied value. Its receipt records that digest and ends in RESULT: PASS. C01 and C03–C08 were read in full at the dispatch digests. Citations use dispatch file IDs and one-based lines. The only additional file opened was cl779_wayformer_amendment_03_packing/CLAIMS_DISPATCH_CL779_CODEX_CONFIRM7_AMENDMENT03_r8_r2.txt. The counterexample is algebraic. No protected data or experimental run was used. Only this review was written.
