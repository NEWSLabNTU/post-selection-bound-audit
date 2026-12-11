# CL690 — Reading direction across models

## 1. What does the registered table mean?

The most plausible reading takes the sign of each observed θ. Two strictly positive estimates or two strictly negative estimates have the same direction. Estimates on opposite sides of zero have opposite directions. The table then distinguishes same-sign estimates according to whether each exceeds its model's own Δ. The subject of the rows is θ. The report gives separate columns for the point and each band endpoint, and the registration explicitly describes point comparisons. One textual ambiguity remains: once the signs agree, requiring the same position relative to zero seems redundant. [C03, C05, C16–C19, C22–C24, C32]

A second defensible reading gives a model a direction only when its applicable nominal band or bands lie entirely on one side of zero. This fits the held-out wording discipline, but requires a disposition for cases where one or both directions remain unresolved. The registered table supplies no such row. The fourth quoted cell is a checkpoint usability failure. The positive control has its own consequences. Neither provision supplies a cell for uncertainty about sign. [C06–C11, C20–C29]

## 2. How sensitive are the cells?

Consider a new usable model on development, holding the observed AutoBot column fixed. For illustration, suppose the new model's true means equal AutoBot's observed mean3 values, its estimates are Gaussian with the same precision, its Δ equals AutoBot's, and sampling errors are independent across models. Approximate each standard error by its nominal half-width divided by 2.50. These are conjectural inputs to a sensitivity calculation. Same-window evaluation makes independence questionable, and nominal coverage is unverified. [General statistical knowledge; §5, C04, C13, C30]

| Development scenario, in θ order | θ1 | θ2 | θ3 | θ4 |
|---|---:|---:|---:|---:|
| New point positive, hence opposite to observed AutoBot | 2% | 8% | 28% | 31% |
| New point negative, hence same sign and same Δ position | 98% | 92% | 72% | 69% |
| New nominal band wholly negative | 35% | 14% | 3% | 2% |

The first two rows use the normal tail at zero. The third asks whether the new point falls below minus its half-width, treating the width as fixed. For example, θ4 has mean −0.168 mm and approximate standard error 0.343 mm. Zero is only half a standard error away. Under the point rule, the same-sign/different-Δ cell has probability zero *in this scenario*: matching AutoBot's negative sign already places both estimates below their positive references. Usability failure has unknown unconditional probability. [General statistical knowledge; §5, C20, C30, C34]

All four observed AutoBot mean3 bands contain zero. Under the band reading none can form a pair of resolved directions, whatever the new estimate. New bands would themselves contain zero about 65%, 86%, 97% and 98% of the time, respectively. As another sensitivity check, if both true effects were zero with independent continuous symmetric errors, point signs would disagree half the time. These scenarios do not estimate actual replication odds. The packet supplies neither joint sampling errors nor new-model effects, widths or held-out results. [General statistical knowledge; conjectural scenarios; §§2, 5, C04, C13]

## 3. Which operational rule would I use?

Apply the point rule per θ, comparing the three-system means on the same dataset, split and evaluation windows. Show development against development descriptively and held-out against held-out for the registered replication where available. Keep individual systems visible as diagnostics. A split with missing results stays pending. Neither seed voting nor counting concordant θs supplies a registered model verdict. [Recommendation based on C01–C03, C11–C15, C22–C24, C30 and §§2, 5]

Apply the usability gate first. For eligible comparisons, assign opposite nonzero signs to the opposite-direction row. For equal nonzero signs assign the first or second row according to agreement or disagreement on strictly exceeding each model's own full-precision Δ. Equality with Δ counts as “does not exceed.” Record an exact zero as “no difference” and leave the directional comparison unassigned. Display each development day band. For held-out results preserve the applicable two-band wording for zero and Δ, including the registered fallback for missing bands. [Recommendation based on C03–C11, C20, C22–C30, C34]

If one band lies wholly below zero and the other contains zero, a negative second point gives the first row, a positive second point gives the opposite row, and zero gives no directional assignment (assuming the first point is negative). If the first band instead lies wholly above zero and its point is positive, a positive second point gives either same-sign row according to Δ, a negative point gives the opposite row, and zero again stays unassigned. In both examples show the actual points and band positions beside the label. [Recommendation based on C16–C19, C22–C29, C32–C34]

## 4. What can the paper say?

Keep direction for fidelity to the registered table. When signs reverse, identify the contrast and split, report the registered model-dependence qualification and narrow the main conclusion to AutoBot. State how close the points are to zero and where the bands fall. This supports a description of the observed reversal. It supplies neither a cross-model test nor an architectural explanation. [C12–C16, C19, C24–C29]

Positions against zero and each model's Δ better explain what a reversal means for policy performance. For instance, both models could fail to exceed their operational references while differing in sign. A band-based summary could add that zero lies within both development bands. Neither description establishes equivalence, a practically negligible effect, or failure on future data. For the five-model sentence, report the realized policy contrasts alongside the corresponding hindsight and mechanism evidence on each eligible model. Agreement of four policy signs alone cannot establish five-model coverage, explain a mechanism or establish code provenance. [C01, C04–C05, C12–C16, C33–C34; general statistical knowledge; §1]

## 5. How should the choice be recorded?

I favor a timestamped clarification filed as an amendment before further labels, preserving the original wording and specifying ties, splits and the unit of comparison. Disclose the observed AutoBot development results and failed positive control, the outstanding held-out read, the reported label status of the other models, and which choices the authors supplied now. A dated explanatory paragraph would suffice for a gloss that leaves every assignment unchanged. Using band exclusion to change assignments warrants an explicit amendment identifying the affected cases. If no rule is added, disclose the ambiguity and present the measurements without a newly chosen categorical verdict. Lock MTR's rule before the AutoBot held-out read. [Recommendation based on §§2–3, 5–6, C12–C24, C31; general knowledge about prospective specification]

## 6. Packet framing and missing facts

**Possible framing.** The emphasis on band widths and the consequence of a reversal draws attention to unstable signs. The five-model target may encourage a rule that makes reversals rare. Conversely, the table's explicit θ rows favor a literal sign reading. These are possible effects on a reader, not evidence of author intent. [Conjecture based on §§3–7, C22–C24, C33]

**Missing facts.** For quantitative odds I lack cross-model covariance on shared windows, new-model effect sizes, precision, Δ and gate-failure rates. For implementation I lack an explicit tie convention for the cross-model rows, the exact split scope of those rows, and confirmation of which held-out band procedures apply to each secondary model. For the broad claim I lack a specified mapping from individual θs, hindsight gains and mechanism measurements to each model-level conclusion. These gaps limit prediction and interpretation now and can be recorded without opening held-out data. [General statistical knowledge; §§1–6, C11–C16, C20–C25, C33–C34]
