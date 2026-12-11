## Q-A

**Choice 2. Permit one relaunch per system. For a code defect, allow only a repair that changes no numerical operation, independently reviewed and rehearsed on stand-in labels.**

One relaunch accommodates a transient interruption. A second failure ends the fit for that system, and dependent results are reported as unavailable. Count the allowance across post-label, pre-seal failures in Q-A and Q-B, including a relaunch after a repair. The operator can apply that cap without learning which stage failed. Log each label access and attempt, retain the code digests, and keep the inputs and bindings fixed. An output-write repair qualifies if review establishes that it preserves the computation. A change to which rows enter the fit would disqualify the repair. Diagnose defects from code inspection or stand-in runs within the existing disclosure limits.

**Strongest objection.** Two unrelated server interruptions could cost a whole system. The packet gives no failure rate that makes one retry optimal. I would accept that loss to give every system the same recovery opportunity and set a definite end to repeated access to real labels.

## Q-B

**Choice 1. Restart from step 0 with the registered seed, data and recorded runtime, within the one-relaunch allowance.**

The registered estimator uses the state after update 3,000. The interruption produced no sealed state and nobody saw a training result that could influence the restart. Replaying the fixed initialisation and sampling streams on the same platform preserves the specified training procedure. If the allowance is exhausted before sealing, report P_diff and its dependent reference contrasts as unavailable for that system. Reuse any valid sealed artifact.

**Strongest objection.** “Fitted only once” can reasonably count the first optimiser update as the start of a fit. Some updates would physically run twice. That rules out an unqualified “was fitted once per system” in the paper. If recovery succeeds, report “One 3,000-update fit was completed and sealed for this system. An earlier fit-process launch was interrupted, and the process restarted from its registered initial state.” This wording counts both launches without claiming the blinded status identified the interrupted update.

## Q-C

**Choice 4. Register Wayformer on nuPlan now and leave WOMD to a separate, later registration.**

The nuPlan comparison already has an interpretation for each registered effect, including a reversal. It can answer whether an effect carries over to Wayformer on the same windows. WOMD would address transfer to a second dataset. Its training duration is unmeasured and its seed count is undecided. The paper should identify Wayformer on WOMD as outside the initial commitment and say whether it was pursued. If pursued, freeze the seed count, analysis and reporting rules before Wayformer training or label access on WOMD, and disclose which earlier results were known when that decision was made.

**Strongest objection.** The authors could pursue WOMD only after a favourable nuPlan result or avoid it after a reversal. A later timestamp cannot remove that selection. I would accept the narrower evidential scope and report it explicitly. An omitted WOMD study supplies no evidence of cross-dataset replication.

## Missing facts

- The frequency and recurrence of infrastructure failures are unknown, so the cost of the one-relaunch cap cannot be estimated.
- The packet gives neither a measured Wayformer training time on WOMD nor a committed GPU allocation or final WOMD seed count. These facts affect the feasibility of an unconditional commitment.
