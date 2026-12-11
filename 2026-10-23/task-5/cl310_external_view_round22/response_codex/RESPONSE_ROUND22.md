## 1. Material margin on WOMD

**Choice B.** With three passing seeds, use seed 20261007 as the reference. With two, use 20261007 if it passes, otherwise use the lower-numbered passing seed. With one, use that seed. In each case, set *m* to 1% of the reference seed’s mean unmodified Top-1 ADE in mm, weighting each eligible scenario in the final set equally. Use and record that single value for every passing pair, in both directions, and for every noise run at both perturbation sizes, including any archived run. With fewer than two passers there is no cross-seed pair. With zero passers, supply and record 3.2495481599264366 mm as the numeric placeholder for any archived noise run. Failed-seed results remain uninterpreted.

**Reason.** On nuPlan, seed 20261007 supplied the error scale, and reusing its margin made the transfer counts comparable across pairs. Applying that rule on WOMD preserves both decisions even if native errors differ substantially between datasets. The margin determines the supplement’s positive, neutral and negative counts and its count at exactly ±*m*. The underlying transfer gains and their distribution, the registered cross-seed and noise quantities, the additive decomposition and the main threshold Δ_W all retain their existing definitions.

**Fact that would most change my answer.** A contemporaneous specification defining 3.2495481599264366 mm as an absolute cross-dataset tolerance would move me to A.

## 2. Interval level for item 7 on WOMD

**Choice: 95%.** Use the 2.5th and 97.5th percentiles of the 2,000 scenario-resampled estimates, using the registered shared indices from `PCG64(20261115)`.

**Reason.** The WOMD registration points to CL197 for analysis definitions, and CL197 used 95% intervals with the same scenario-resampling method. The instruction to carry over the wrappers supports retaining their reported quantities, but WOMD already prescribes a different band calculation, and the stated basis for 98.75% was a four-parameter nuPlan family. The later addendum assigns its own levels and preserves the rules for frozen items. The level changes the band endpoints and leaves point estimates, forecasts scored on those estimates and replication criteria unchanged.

**Fact that would most change my answer.** A frozen item-7 instruction explicitly carrying the wrappers’ nominal coverage level over to WOMD would move me to 98.75%.
