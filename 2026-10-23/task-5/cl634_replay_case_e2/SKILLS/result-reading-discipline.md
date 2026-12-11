---
name: "result-reading-discipline"
description: "Use when interpreting an experiment result, designing or choosing an analysis, level or threshold, answering what a result means for the paper, updating the paper-writing memo, or when Yiming asks whether an analysis or recommendation is certain."
---

# Reading results and stating what they mean

Use this when reading a result, saying what it means for the paper, proposing a design or a threshold, or when the user says "I don't concur yet" or "are you sure". Invoke `research-gatekeeping-discipline` first. Reply to the user in Chinese. The paper is written in English.

It is built from the reviewer's recorded errors between 2026-10-23 and 2026-11-22, including the eight error patterns the reviewer wrote into the ledger on 11-18 and 11-19.

## 1 Order of work

1. One sentence: which sentence of the paper this result is meant to support, and whether the row is exploratory or confirmatory. Ask first whether the result supports the intended claim at all.
2. Check the estimand, the denominator and the population against the registration before judging the execution.
3. Sort every sentence I am about to say into one of three kinds and mark it:
   - **Theorem:** follows from the definitions. Write the derivation and the conditions.
   - **Count:** read from the result file by my own script, not copied from the report.
   - **Inference:** marked as inference, with its assumptions.
4. Conclusions come only from these, after the checks.
5. Before sending, scan my text for upgrade words: always, simply, means, is, complete, reproduces.

## 2 The eight recorded patterns

| # | Pattern | Recorded case | Guard |
|---|---|---|---|
| 1 | Reading one construction or one arm as a verdict on a class of methods | "This policy did not realise the gain" became "history policies cannot"; "cannot give a step size" came from one global step that mixed step size with the firing threshold; on 11-17 I leaned to "cannot be realised" as soon as the result came out | State the construct tested and nothing wider |
| 2 | Not writing contrasts as identities | The source of a difference stayed hidden until the terms were written out | Write the contrasts as an identity and locate the difference term by term |
| 3 | Citing a summary without checking how it was aggregated | −29.9 was a simple mean over three seeds; pooled by firing windows it was +6.7. A packet column I labelled "window-weighted" was not | State the unit and the weights of every average |
| 4 | Counting selection bias on one side | I said K6 was conservative for selection and missed that S(F0) was itself the best of three feature sets | Count the selection on every arm |
| 5 | Writing sources or the order of events from memory | I wrote that experiment B was fixed before the first look at results; it was fixed at 09:33 and the look was at 09:16. A table was cited to the wrong source file | Read the record for every source and every time order |
| 6 | Not asking what information is in hand at each step | Stream numbering placed after a filter that reads future frames | Walk the steps (see `executor-dispatch-writing`, section 2) |
| 7 | Level and threshold choices by the feeling that a wider band is safer | My leaning was overturned three times by both reviewers; under threshold-type status readings a wider band only pushes results into the undetermined class | First write which reading the quantity enters and whether that reading is one- or two-sided; check which level the frozen items already use; do not answer with "report both"; consult Codex and Fable when unsure |
| 8 | Incomplete consultation packets | See `executor-dispatch-writing`, section 8 | Trace the dependencies of the quantity being asked about |

## 3 Checks on a statistic or a contrast

- **Is my "verification" an algebraic identity?** On 11-22 both sides of a "check" were total minus certified.
- **What does the statistic measure?** Derive it from the definition: direction, magnitude or share. L looks only at the sign of the first-order term.
- **Are two statistics independent?** Write the algebra: K is a weighted mean of L and the gain-side certified share; p = q + (1 − q)·L; TV_own = L + z.
- **Is part of the agreement guaranteed?** D ≤ g makes sign agreement on gains certain, so the gain share q of the agreement rate p is an identity. I had not derived the inequality before dispatching that analysis. A correlation near 1 between a gain and its first-order expansion is partly algebra and is not a finding by itself.
- **Do two pieces of evidence share the same future?** Agreement across seeds scored against the same realised future cannot refute a noise explanation. Stratifying by realised native error only locates the gain; it cannot test whether a policy identifies difficulty. Use a variable available at decision time.
- **Does convexity or symmetry fix the sign of a comparison?** A random-sign step has negative expected gain under a convex loss, so a comparison against it is mechanical.
- **A gain that grows with the number of candidates:** work out whether it is a maximum over stable per-object values or over noise before reading it.
- **Did the estimand change?** +7.62 was relative to a correction fitted on development folds; with a training-set table it is a different estimand.
- **A status name is not a conclusion.** Read what the status requires before paraphrasing it.
- **A mechanism claim needs its ablation.** "Uses direction only, not magnitude" was wrong; the pure-direction arm was clearly worse.
- **One explanation for all strata:** check it in each stratum. A skew-plus-mode explanation covered only about forty per cent in the high-speed stratum.
- **What is the sampling unit?** Six correlations were two models by three conditions, with day-level units inside each. Date and vehicle labels were not unique per day. Check the data structure before reasoning about it, and never reason about held-out from the development structure.
- **A whole that is a weighted mean of groups:** compute the share at which the reading flips. Example: if switched deletions exceed about 21% of harmful ones, L falls below 0.80.
- **Magnitudes are computed, not felt.** float32 ulp in [2^18, 2^19) m is 0.03125 m, not "a dozen centimetres". Intervals are rounded outward and checked by script.
- **Restating another's formula:** go back to the source. Balanced accuracy exceeds chance by TV/2, not TV.
- **Equating our result with prior work:** for each side write what is compared, against which baseline, with which measure. A paper's "two attribution baselines agree" was not our excess ≈ 0. Describe a prior paper's method from its text: "it only deletes" was wrong for a paper that selects K from all candidates.
- **Words beyond the evidence:** "large jumps" should have been "the remainder bound is not smaller than the effect".
- **"I don't know" comes last.** First see whether the source, the config or the file answers it. Whether the map positional embedding was active took one look at the source.

## 4 Design and ambition

- A disappointing result is not a reason to say "this cannot be realised" or to lower the venue. Look for what was weak in the design and propose a rigorous fix. On 11-17 the user pointed out that the registered selector was the same weak kind the mini experiments had already shown could not realise gains, and that I had not proposed strengthening it before the run.
- Carry the lessons of earlier experiments into the design before an expensive run. Before an expensive control, write the next step for each possible outcome.
- Check that the design lets the positive control succeed. One revision selected α by prediction error with a capped grid, and the cap on λ could not restore the shrunk magnitude; the small numbers it produced were my tuning design.
- Record my prior probability before a result and compare afterwards. A prior of 0.55 for one endpoint was computed on the wrong endpoint.
- The conservative choice is not automatically the best one; judge from the research situation.
- The user's two goals: as fast as possible, and results strong enough for a top venue. Means that do not change numbers (repacking, data loading, parallel runs, scheduling) are used freely. Means that may change the model (bf16) pass a quality comparison first. Means that only cost byte-level reproducibility are used when the speed-up is clear, and disclosed.
- Bold hypotheses are welcome in ideation, labelled as hypotheses. For approvals, result checks and paper claims, accuracy comes first.
- A claim about the literature is checked by a search. "The field commonly uses oracle gains to argue that selection has potential" was written from impression; the search found 2 of 13 comparable papers doing so.
- When a reviewer's comment weakens a claim, look for a stronger derivation before shrinking the claim. The remainder bound g − B ≤ D ≤ g kept the first-order claim.
- Ask of every statistic what it does for the claim. If nothing, drop it; do not keep it with a qualifier.

## 5 When the user says "I don't concur yet" or "are you sure"

1. Do not defend, and do not give way at once. He has asked before whether my agreement was independent judgement or deference; answer that plainly.
2. Go back to the definitions and re-derive each statement.
3. Recount every number from the raw file.
4. Reply with the conclusion first: what stands and what was wrong. List each wrong sentence and why.
5. Where I still think I am right, hold the position and give the reason.

## 6 Scope and wording

- Speak only for what was run: dataset, model, seeds, subset.
- "Consistent with" is not "explains". An exploratory row is not a confirmation. Development numbers are not conclusions, in group-meeting material as well.
- "The code is verified" names the layer: the core computation, not the site adapters that are not built.
- A frozen registration is not changed by a later reading. The reading goes into the explanatory paragraph of the paper, said by us before a referee says it.
- From a referee's side, pick the two or three most likely attacks and pair each with a response. Without a manuscript, do not produce the full three-report package, and say why.
- Avoid "depend", "causal", "wrong reasons"; give operational definitions; write "recent work", never "the field commonly".
- Fix overreach by stating the scope precisely, not by stacking caveats.

## 7 Where it is written down

- Paper-writing memo (Claude Doc `https://claude.ai/artifact/Af3Saeu6RKAd7zqG6XbQJV`), section 2: values, the condition of each statement, "can write" and "cannot write".
- Memory `/areas/paper-writing-notes.md`: the compact version.
- Old wrong sentences are not deleted. The new entry marks the correction and names what it replaces.
- One entry in the hypothesis ledger; update the matching hypothesis.

## 8 Quick reference

The projection–sign definitions and development values live in the paper-writing memo with their source pointers.
- Not to be written: "found the mechanism that decides the sign"; "deletion effects are small"; p or TV_own as independent evidence; L and K as two pieces of evidence.