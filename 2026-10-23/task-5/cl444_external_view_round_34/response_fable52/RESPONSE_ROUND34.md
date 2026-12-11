# Consultation round 34: answers to Q-A, Q-B and Q-C

## Q-A

**Choice:** Option 1, with the conditions below.
**Sub-question:** only repairs that change no numerical operation, reviewed and rehearsed on stand-in labels.

**Reasoning.** The held-out inference is protected because nobody reads or chooses among outcomes, not because the process executes once. With code, inputs and bindings frozen, a relaunch offers no choice. An environmental failure is unrelated to the data, and a data-triggered failure in deterministic code recurs on every launch, so retrying cannot convert it into success.

- **Option 2:** the cap would be an arbitrary number that protects nothing and can cost a system because of a full disk.
- **Option 4:** does the same at the first incident.
- **Option 3:** the lead's whitelisted view contains neither stage nor cause. The ruling is therefore either automatic (then write it now) or informed by something outside the whitelist.

Because the stage is hidden, one rule for every post-read failure is also the only rule that can be applied.

Conditions:
- Relaunch only on a non-success exit status, never because of a whitelisted value.
- The first sealed run is binding.
- Partial output is deleted unread.
- Every launch is journalled and counted in the paper.
- Before the real fit, two launches on stand-in labels must give identical output digests.

Numerical repairs are excluded because a crash on real labels is data-dependent information. Changing arithmetic in response is a post-hoc analysis choice. If only a numerical repair would work, option 4 applies to that system.

**Strongest objection.** Unlimited retries amount to "run until it passes", and so condition the result on a success path. This holds only if the fit is non-deterministic. The packet specifies determinism for P_diff but not for steps 1–2, which is why I require the digest-match rehearsal. If that rehearsal fails, I would not allow relaunch until determinism is fixed on stand-in labels. A cap would not remove the conditioning either, so the objection does not favour option 2.

## Q-B

**Choice:** Option 1.

**Reasoning.** P_diff is fully specified: seed, streams, steps and a recorded runtime. On the same platform, a restart from step 0 produces the artifact the uninterrupted run would have produced. Nothing was read, so nobody has anything to choose between.

- **Option 2:** requires new code and creates unsealed intermediate parameter files. Exact restoration of optimiser and sampling-stream state is a new way to break identity, all to save minutes.
- **Option 3:** removes the reference contrasts because of a dropped connection.
- **Option 4:** fails for the same reason as option 3 in Q-A.

In practice, sealing happens only at step 4 and the stage is hidden. "Restart" therefore probably means relaunching the whole fit, under the same rule as Q-A. If the recorded runtime cannot be reproduced, the new runtime is recorded before the relaunch and disclosed.

**Paper statement.** With no interruption, "fitted once per system" stands. With an interruption, the phrase may be used only alongside a disclosure such as: "One P_diff fit per system was completed, sealed and used (fixed seed, 3,000 steps, no search). For system s, k launches were interrupted and restarted from step 0 under a ruling timestamped before the first launch; no output of an interrupted launch was read or kept."

**Strongest objection.** "Fitted only once" is frozen text, and a restart is literally a second fit on the labels. I read the sentence in its context ("Fixed 3,000 steps, no inner search") as excluding selection among fits. An attempt that yields no artifact and no read output is not a competing fit. This is an interpretation, which is why the disclosure is mandatory.

## Q-C

**Choice:** Option 3, with a resource rule whose go/no-go is fixed before any Wayformer result is read.

**Rule.** The plan fixes three things in advance: the seed count n for part (ii), a GPU-day budget B, and a completion date D. Per-training duration T is measured by a fixed-length timed WOMD training segment with no evaluation. Part (ii) runs if and only if n·T ≤ B and the scheduler-projected completion is no later than D. The decision is computed from logs and timestamped after part (i)'s trainings finish and before any part (i) evaluation output is read.

- **If "go":** part (ii) is completed and reported whatever part (i) shows.
- **If "no-go":** any later WOMD work on Wayformer is a separate plan, labelled as written after part (i)'s result.

I would not use the primary model's WOMD result as the condition. That would tie the replication to a favourable primary outcome.

**Reasoning.** Whether part (ii) exists should carry no information about results.

- **Option 2:** makes its existence depend on part (i). Stopping in the "opposite" class looks like declining to probe a failure. Running only in that class looks like seeking a rescue.
- **Option 1:** promises compute whose duration is unmeasured. A broken promise would be abandoned after part (i) is known, which is the worst timing.
- **Option 4:** leaves the decision openly result-dependent.

**Strongest objection.** A reader could say that resource conditions are soft and under the authors' control, and that a month of GPU time may go to a model that has already contradicted the claim. The blind, log-based, timestamped decision answers the first point. On the second, the WOMD result in the "opposite" case tells readers whether the narrowing is dataset-specific, so the compute is not wasted.

## Missing facts

**The fit (Q-A and Q-B)**
- What the integer m is, and whether it depends on the data.
- Whether steps 1–2 (fold assignment, selection, ridge, calibration) are seeded and deterministic, and whether two launches have been shown to give identical digests.
- How a failure's stage is known when the implementation hides stage and cause. This matters for telling Q-A from Q-B and for identifying a "code defect" without reading non-whitelisted output.
- Whether steps 1–2 are sealed separately from P_diff, or whether a P_diff restart re-reads labels and reruns selection.
- The review's cases (b) and (c), which the packet does not give.
- Whether the fit code is already digest-frozen, so that adding checkpoints or making repairs would itself be a change.
- What the stand-in labels are, and whether a rehearsal has been run.
- What happens to partial unsealed output of a failed run, and who has filesystem access.
- Whether a completed run with non-finite flags or many fallbacks counts as a success or a failure under the frozen criteria.
- Whether the recorded runtime will be available for a relaunch, and what applies if it is not.
- The frozen wording on "once" for the whole fit, as opposed to P_diff alone.
- What exactly becomes unavailable if one system's fit is lost, and whether the primary analysis is defined with fewer than three systems.
- Who the lead is, and whether the lead is independent of the authors.
- The duration of the whole fit.

**The replication (Q-C)**
- WOMD training duration, the GPU budget and any deadline.
- The seed counts for parts (i) and (ii).
- The number of registered effects, which of them are primary, and the practical threshold.
- Whether class assignment uses intervals or point estimates, and how likely noise alone is to move an effect between classes.
- Whether the primary model's WOMD result will be known when the plan is frozen or when the decision is made.
- Which paper claims would rest on part (ii).
- Whether timestamping is done by an external party.