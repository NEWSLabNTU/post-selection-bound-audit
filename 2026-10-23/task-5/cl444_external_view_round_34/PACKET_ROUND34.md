# Consultation round 34: reruns of a blind, fit-once procedure, and a conditional replication

Please answer Q-A, Q-B and Q-C. This packet is self-contained. It states no preference of the authors. No result of the procedures described below exists yet: the fit has not been run, and the second model has not been trained. Whatever is ruled will be written down and timestamped before the fit runs and before any label of the second model exists.

## Common background

The study measures how an ego-trajectory predictor's error changes under input-object interventions and under policies that choose such interventions. The primary model is AutoBot on nuPlan, three training seeds ("systems"). Development data: 40 vehicle-days, 2,915 evaluation windows, with labels. A held-out set of 243 recordings will be read exactly once, after an approval. The held-out registration is **frozen and timestamped**; its text cannot be edited. A supplementary ruling may fill a gap but may not change any frozen arm, grid, criterion, level or threshold.

Before the held-out read, every parameter to be applied to the held-out recordings is fitted on the 40 development days and sealed. For each system, one process ("the fit"):

1. reads the development labels of the 2,915 windows once (these labels have been read before by earlier registered analyses; every access is logged in an append-only journal);
2. runs a five-fold selection over fixed grids, then refits calibration tables, two ridge models and thresholds on all 40 days;
3. trains a small network, P_diff (20 inputs → 64 → 32 → 1), that predicts each window's native error; P_diff is later used only to pick difficulty-matched reference windows on the held-out set;
4. checks its own serialized output against its own selections, seals it and publishes a digest.

The fit is **blind**. The frozen text says: before the held-out read, the only readable output is the exit status, SHA-256 digests of code, inputs and outputs, per-fold counts of vehicle-days, recordings and windows, the number of calibration fallbacks, non-finite flags, and one integer m. Nobody may read any utility, gain, action rate, error summary, arm comparison, figure or selected parameter value. The implementation maps every exception, signal and incomplete write to an overall status and those fields; it reveals neither the stage nor the cause of a failure.

The frozen sentences on P_diff (translated):

- "Each system is fitted only once on all 40 development days, one row per replaceable window … Fixed 3,000 steps, no inner search."
- "No development result of P_diff is read, including its own development accuracy. The fitted parameters are sealed before unblinding."
- (a second frozen document) "Where a sealed artifact of the single fit already exists, it is reused as registered."

P_diff training is fully specified: seed 100·s + 55 for system s; one random stream for initialisation and one for sampling; 8,192 rows drawn with replacement per step; AdamW, learning rate 0.001, no gradient clipping; deterministic algorithms enabled; the state after update 3,000 is saved. The runtime (device, threads, library versions) is recorded before the fit. The frozen texts accept that bit-identity is guaranteed only on the same platform. Training takes minutes. The whole fit of one system takes longer (selection over 900 candidate rows).

The frozen texts are silent on what happens if a real-data run of the fit fails or is interrupted. An independent review of the execution specification established: (a) a failure before any label is read may simply be relaunched; (d) once P_diff has a valid sealed artifact it is reused and never refitted. Two cases have no rule.

The server is shared; other users' jobs, a dropped connection or a full disk can interrupt a process for reasons unrelated to the data.

## Q-A. Failure after labels were read, before anything is sealed, before P_diff training began

The process has read development labels (logged) and stopped. Nothing is sealed. The readable output is the overall status and whichever whitelisted fields were produced.

Options:

1. Relaunch is permitted with the same frozen code, inputs and bindings; each launch's label access is logged; no limit on the number of relaunches.
2. As 1, but at most a fixed number of relaunches, the number being ruled now.
3. No relaunch without a per-incident ruling by the lead, who sees only the whitelisted fields.
4. No relaunch: that system's fit is recorded as failed and everything depending on it is reported as unavailable.

Sub-question: if the failure is caused by a defect in the code, which repairs may precede a relaunch — none (option 4 applies); only repairs that change no numerical operation, reviewed and rehearsed on stand-in labels; or any repair that is reviewed and rehearsed on stand-in labels?

## Q-B. Interruption during P_diff training, after update 1 and before update 3,000

No P_diff output of any kind has been read by anyone and none is sealed.

Options:

1. Restart from step 0 with the same seed, data and recorded runtime. This is the registered single fit; the interrupted attempt is recorded in the report.
2. Resume from a privately saved state (network, optimiser, sampling stream, step). Requires the fit to save such states.
3. The one fit is consumed: P_diff is unavailable for that system, and the reference contrasts that need it are reported as unavailable.
4. Per-incident ruling by the lead, who sees only the whitelisted fields.

For the option you choose, say whether the paper may still state that P_diff "was fitted once per system", and if not, what it should state.

## Q-C. A replication on a second model that may be stopped part-way

A second architecture (Wayformer) is a pre-registered secondary replication. Its plan will be frozen and timestamped before any Wayformer label exists and before the primary model's held-out result is revealed. The plan has two parts: (i) nuPlan, same windows and definitions as the primary model; (ii) WOMD, a second dataset on which the primary model already has a separately registered replication. Part (ii) costs up to three further trainings on a shared GPU (their duration has not been measured; the nuPlan trainings of this model are estimated at eight to thirteen days each), plus the sealing and single-read machinery of that dataset. The number of seeds of part (ii) is not yet fixed. Part (i) is done first.

The plan already fixes how part (i) is read. Each registered effect of Wayformer falls into one of three classes relative to the primary model: same direction and same position relative to 0 and to the practical threshold; same direction but a different position relative to the threshold; opposite direction. In the third class the paper's conclusion is narrowed to the primary model and the Wayformer result is reported.

The authors must decide what the frozen plan says about part (ii).

Options:

1. Part (ii) is committed unconditionally.
2. Part (ii) is run or not according to a rule written into the frozen plan and expressed in the registered classes of part (i)'s result (you would have to say which classes lead to which decision); the rule and the decision are reported in the paper whichever way it goes.
3. Part (ii) is run or not according to a rule that does not depend on any Wayformer result (for example a calendar date, a resource condition, or the primary model's own WOMD result); reported in the paper.
4. The plan registers part (i) only. Part (ii) is left for a later, separately frozen plan, written after part (i)'s result is known and labelled as such.

Say which option you would choose, what a reader could object to under it, and — for option 2 — the exact rule, including what happens when different registered effects fall into different classes.

## Answer format

For each of Q-A, Q-B, Q-C: your choice in one line; the reasoning in at most 200 words; the strongest objection to your own choice and why it does not change it. Then a section **Missing facts**: every fact you needed and did not find in this packet, even if you could answer without it.
