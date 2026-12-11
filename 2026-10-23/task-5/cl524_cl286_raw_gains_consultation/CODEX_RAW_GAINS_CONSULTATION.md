The packet’s SHA-256 matches the supplied digest. I reviewed the packet without running study code or reading truth.

### 1. Choice

I would choose **B, conditional on an explicit disk ruling and a successful full-scale rehearsal before A1**. If either condition is unmet at freeze, I would choose **A**. The registered analysis is complete under A.

The strongest reason for B is a question about the meaning of \(\rho\). Two windows can have the same best gain, signed mean, worst loss and aligned best gain, yet differ greatly in how often a draw helps and how many tries it takes to find a substantial gain. Those differences bear directly on an audit that matches the number of tries. B preserves the evidence in the original three A accesses. C′ requires three further authorizations and a second scoring pass for questions that can already be specified.

The nominal 316 MB is a modest payload. The material costs are the additional truth-derived information retained beside the predictions and the possibility that a writer failure consumes an access. I would amend the code scope, specify the server-only artifact and its permitted uses, and freeze the amended package only after the rehearsal in §5.

### 2. Additional analyses worth declaring

I would declare the first two analyses below before the read. I would include the third only if slot identity and draw order can be verified before freeze. **All three would be descriptive, with no decision rule.**

| Analysis | What it would show |
|---|---|
| **Best gain versus number of tries.** For a small, frozen grid of budgets \(b\), select \(b\) draws per slot for N1 and \(14b\) draws from the window for N1b, without replacement. Compute the expected clipped best gain over those selections. Use the same eligible windows and the same \(H\) denominator at every plotted budget. | Distinguishes a gain found with a few tries from one that emerges near the full budget. Averaging over subsets measures sensitivity to the budget without making the result depend on a lucky prefix. The registered first-32-per-slot or first-448 result remains its own reported quantity. |
| **Frequency of improvement and of substantial gains.** For each window, compute the fraction of draws with \(g>0\). On windows with \(H_w>0\), also compute the fraction with \(g\geq H_w/2\). State the eligible window count for each summary. | Shows whether favorable draws are common and whether a draw often recovers a substantial share of that window’s oracle gain. Half of \(H_w\) is an interpretable descriptive reference. This frequency answers a different question from the registered gate on the ratio of aggregated gains. |
| **Breadth across N1 slots.** On windows with \(H_w>0\), count how many of the 14 slots have at least one draw reaching \(H_w/2\), using a common per-slot budget on a fixed eligible set. | Distinguishes windows where the result depends on perturbing one particular object from windows where several objects can produce a comparable gain. N1b moves all objects together and cannot support this attribution. |

The stored extrema and means give neither threshold counts nor the intermediate order statistics needed for the budget curve. They also discard the assignment of gains to slots. Four amplitudes provide four sets of summaries and do not recover any of that information.

I would freeze the budget grid, eligibility, tie handling, and aggregation before A1. Compute each summary within window first, then use the registered recording and vehicle-day weights. For the budget curve, show the eligible population’s full-budget endpoint alongside the curve so a change in window composition cannot masquerade as a budget effect. Any uncertainty bands should resample paired vehicle-days, preserving the draws within each window.

### 3. Reconstruction risk

**Yes, there is a possibility of additional reconstruction information.** For a known selected trajectory \(p_j\) and unknown truth trajectory \(y\), Top-1 ADE supplies a scalar constraint of the form
\[
J_j=\frac{1}{T}\sum_{t=1}^{T}\lVert p_{jt}-y_t\rVert_2,
\]
with the scorer’s actual valid-frame mask and unit conversion understood. If the baseline \(J_0\) is available for that window, each stored gain gives \(J_j=J_0-g_j\). Even without \(J_0\), differences of gains give exact differences of draw scores up to stored numerical precision.

The formal action tables already supply constraints of this kind. The incremental question is whether the draw predictions supply **distinct constraints on the same truth frames**. In the one-frame case, distances to three known noncollinear prediction points can identify a two-dimensional truth point. With multiple frames, each ADE pools distances over time, but distinct trajectories can still constrain different combinations of frame coordinates. Repeated selected trajectories add no independent constraint. Closely similar trajectories can make inversion poorly conditioned.

The packet establishes the possibility of additional information. It does not establish that these particular draws make per-frame truth uniquely or accurately recoverable, or that the existing formal tables already do so. That distinction belongs in the user’s disk ruling. Server-only retention limits who can combine the artifacts.

### 4. Other discarded quantities

I would request **no additional truth-derived output** on the packet evidence. B already writes per-action Top-1 ADE, minADE and the score at mode zero. The packet gives too little detail about C to identify a discarded quantity worth retaining.

Per-draw minADE in A could address a specific follow-up about whether gains extend to the best available forecast mode. It requires a verified scorer contract and answers a different endpoint from Top-1 ADE. I would leave it outside this amendment. For the gain vector itself, I would require enough non-truth metadata to interpret it unambiguously: window and group keys, units, vector length, and a verified mapping from vector positions to draws and N1 slots. An existing sealed manifest can supply that mapping if the new artifact binds to its exact version.

### 5. Rehearsal and access loss

**No rehearsal can guarantee that a post-open write will never cost an access.** A process, filesystem or server can fail after the truth file opens. The rehearsal can catch deterministic defects, and the protocol can decide in advance whether failure of the optional artifact invalidates an otherwise complete A result.

I would require the following before freeze:

1. Run the candidate package in **real role order** with synthetic truth, production process boundaries, and the actual writer, destination filesystem and account permissions. Exercise all three A roles at full cardinality, all eight groups per seed, variable window lengths, and windows at the aligned-budget eligibility boundary. Complete the remaining roles to catch path collisions and handoff failures.
2. Before the simulated truth open, exercise every production preflight, including exclusive output creation, quota and space for the peak write including temporary files, and allocation where supported. Measure peak disk and memory use. The raw vector size alone is insufficient.
3. Close and reopen the completed artifact through its intended reader. Verify keys, counts, offsets, float64 values, draw order and checksums. Recompute **P, mean, worst, P32 and n** and compare them with the ordinary A output for every synthetic window and group. Include a fixture with distinguishable slot and draw values, since a permutation can preserve several reductions.
4. Inject a short write or disk-full error, a child interruption, and a finalization failure. Verify that partial output cannot appear complete, registered output follows the approved failure policy, and no path reopens truth automatically. Rehearse any recovery using already-written artifacts only.

I would ask the user to rule before freeze that a completed, validated registered A result remains recognized if only the descriptive artifact fails. That ruling needs an implementation that can actually finish and validate the registered output independently. If the requirement is **zero added possibility of losing an access**, I would choose A.

### 6. Effect on the registered claim

A short, predeclared budget curve and hit-rate summary would strengthen the **interpretation** of the registered result. They add no confirmatory weight to its sentence gate. I would use this wording in the addendum and paper:

> We applied the registered high, low, or numbers-only rule using the paired day-bootstrap bands at 0.1 m across the three seeds. We also prespecified descriptive analyses of how often perturbations improved ADE and how the best gain varied with the number of draws. These analyses had no decision thresholds and did not enter the registered classification.

I would report the registered classification first, including a numbers-only outcome when the gate requires it. The descriptive results can then explain how frequently the observed gains arose.

### 7. Facts missing from the packet

- **For the disk ruling:** who can jointly access gains, selected predictions, baseline scores and draw mappings, and the intended retention period. The number and diversity of distinct selected trajectories relative to the formal actions are also unknown, so the incremental reconstruction risk cannot be quantified from the packet.
- **For the analyses:** the exact draw-to-slot manifest, valid-frame convention, handling of missing or nonfinite scores, and truth-free window counts eligible at prospective budgets. Those counts would guide the budget grid before freeze.
- **For the rehearsal:** the writer format, commit order, filesystem guarantees, quota, and whether registered A output can finish independently after a descriptive write failure. The current packet supplies no ruling recognizing that outcome.
- **For the output inventory:** the verified A scorer return contract and the intermediate quantities and outputs of C. Without those, an exhaustive answer about discarded metrics would be speculative.
