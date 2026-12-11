## 1. Estimand

Use **B**, with the fitted one-pass policy frozen when own swaps are added. Estimate the mean paired reduction in Top-1 ADE, in mm, from giving that policy access to the current window’s swap outputs. On each outer day compare both predictions for the same window and seed. Include all 2,915 windows, average windows within recording, recordings within day, then days and seeds equally. Where there is no own swap, the predictions coincide.

A estimates the gain from adding a swap shift *after* gated N6. It can detect complementarity with N6, including benefits from a sum of shifts neither menu would output alone. It leaves open how much of that gain a stored donor could supply. B as proposed compares two separately tuned menu policies, so its difference includes retuning. Freezing the one-pass policy makes every changed prediction traceable to selection of an own swap. The estimate is relative to a specified, learnable one-pass policy. Neither design identifies the optimum over everything one could store.

## 2. The one-pass comparator

Use the smallest menu that preserves both previously demonstrated one-pass mechanisms with positive lower bounds and point gains of at least 3.185 mm. That rule admits N6 and donor selection. Use **one** uncentred training-residual axis per speed decile, both signs, and all **20** original κ levels from 0.05 through 1.00 in steps of 0.05. Use **one donor** per window, retaining its entire swap menu. Choose the nearest in ego speed within the same speed tier from other training days with swaps. Break ties by fixed window ID. Omit the donor proposal if none qualifies. This fixes menu size from the benchmark being challenged. It leaves gains from extra axes or a larger donor library unresolved.

The best signed step under the S score need not have N6’s sign, size or gate. The score uses changes in mean framewise Euclidean distance, whereas N6 uses a 60-dimensional inner product. Include the exact fitted, gated N6 output as a proposal. On inner days choose among standalone N6, standalone S_donor and the combined policy in §3 by mean paired gain, with ties in that order. Thus the best inner score is at least N6’s, while outer performance can fall below it. If outer G scores below N6, report the registered endpoint and the shortfall. A gain over G then establishes only improvement over that weaker comparator.

## 3. Scoring and arbitration

A common λ and raw gate give no assurance of comparable realized gain across step sizes. Within each S-scored family nominate its best shift using its own λ from 0.1 to 2.0 in steps of 0.1. For each family fit a monotone isotonic map from its winning score to realized gain over C-med in mm. For exact N6 use the absolute projection on windows passing its original gate. Fit the maps on out-of-fold training predictions with the endpoint’s day and recording weights. Evaluate tuning choices on separate inner validation days, fitting residual models, donor libraries and calibration maps without those days.

The combined G takes the proposal with the highest positive calibrated gain, otherwise C-med. Break family ties in the order exact N6, signed steps, donor. For the augmented policy, retain G’s output and its selected proposal’s calibrated value (zero on abstention). Replace it only if the own-swap winner clears both zero and that value. Include “own swaps disabled” in inner tuning and prefer it on a tie. Use the same calibration procedure for standalone policies when selected. This compares predicted benefits in mm and permits source-specific acceptance thresholds. Calibration estimates average benefit at a score and cannot identify the best shift for an individual window.

## 4. Endpoint and reading

Register **one endpoint**, (G+O) − G. Resample 40 whole vehicle-days with replacement 10,000 times, keeping seeds and policies paired. Take the 0.625th and 99.375th percentiles for the nominal 98.75% band. Apply the packet’s states at Δ = 3.185 mm.

| State | Reading |
|---|---|
| A | Positive gain supported. The point estimate reaches Δ. Claim a lower bound above Δ only if the lower limit itself exceeds Δ. |
| B | Positive gain supported. The estimate is below Δ and the band still includes Δ. |
| C | Positive gain supported and the upper limit is below Δ. |
| D | The upper limit is below Δ. The band allows zero or harm, or lies wholly below zero. |
| E | Both zero and a material gain are compatible with the band. |

G − N6, (G+O) − N6, individual gains over C-med, seed splits and the mechanism contrast are descriptive. Commit now to carrying G, G+O and the N6 benchmark to held-out days under every state. Freeze the fitted policies before opening held-out labels.

## 5. Concentration

Apply the same rule separately to N6 − C-med and S − N6. Average the three stored gains or paired differences per window, counting abstentions in each arm as zero gain. For each day and speed decile report its endpoint weight, its weighted mean gain, and its contribution (weight times mean). The 40 day contributions sum to the endpoint, as do the ten decile contributions. This preserves recording weights even when a decile spans several recordings.

Discount the magnitude as a guide to a typical day or speed range if **any** of these holds. At most 20 of 40 day means are positive, at most five of ten decile means are positive, the largest four positive day contributions supply at least 50% of total positive day contributions, or the largest two positive decile contributions supply at least 50% of total positive decile contributions. Sum all available positives if fewer than four or two qualify. These are breadth and concentration flags. They identify dependence on the observed mix without invalidating its weighted mean or establishing a causal speed effect.

## 6. Mechanism

Run one descriptive arm. On **exactly N6’s acted windows**, subtract κ·m_k·r̂/g(r̂), using N6’s fitted κ and its original gate. Retain N6’s output in the degenerate zero-direction case. The step has the same frame-averaged length as N6’s. A positive paired band for N6 minus this arm favors the singular-axis direction at matched coverage and size. A negative band favors the full ridge direction. A band spanning zero leaves direction unresolved.

Skip the three variants as proposed. Shuffling r̂ changes both sign and gate membership, so a loss would show dependence on their joint assignment. Pooling m_k tests speed-specific sizing but leaves direction untouched. A low gate on the full direction changes coverage too, obscuring the directional comparison. None is needed for the primary endpoint.

## 7. Prediction

For (G+O) − G, my point forecast is **+1.6 mm**, with an **80% predictive interval of [−0.1, +3.3] mm** for the reported development estimate. My state probabilities are **A 12%, B 33%, C 5%, D 43%, E 7%**. The existing +2.50 mm over N6 leaves room for a gain, while access to donor shifts should recover some of it. The packet gives no paired result for their combination.

## 8. Main threat

About twenty rounds of development-set feedback have influenced the choice of comparator and question. Holding out days inside this run cannot undo that selection, so even a positive nominal band can overstate transferable gain. The guard is one paired evaluation on the untouched held-out days, with the policies, endpoint and interpretation fixed before those labels are opened.
