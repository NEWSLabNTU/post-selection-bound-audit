# Consultation round 33: three gaps in frozen WOMD scoring and grading rules

Please answer Q-A, Q-B and Q-C. This packet is self-contained. It states no preference of the authors. Nothing below is an observed WOMD evaluation result: no WOMD evaluation label has been read by anyone. The rules asked about will be fixed and timestamped before any label is read.

## Common background

The study measures how an ego-trajectory predictor's error changes under input-object interventions (replacing or deleting surrounding objects in the model's input) and under policies that choose such interventions. J is Top-1 ADE over +0.1 to +3.0 s, in mm. The main study is on nuPlan; WOMD is a separately trained replication with three training seeds of one architecture, one window per scenario, scenario-equal aggregation, bands from a scenario bootstrap.

The WOMD registration and its last addendum are **frozen and timestamped**; their text cannot be edited. The evaluation labels of each seed will be read exactly once, by one program, with no rerun. While specifying that program, three places were found where the frozen texts do not determine what the program must output. A supplementary ruling can be timestamped before the read; it may fill a gap but may not change any frozen arm, endpoint, criterion, interval level or threshold.

A seed "passes" if it beats a constant-velocity baseline under a registered paired criterion (the usability gate). Analyses are interpreted only for passing seeds; pooled quantities need at least two passing seeds.

All quotations are translated from Chinese; the translation is literal.

## Q-A: binary scoring of forecasts that were stated as three probabilities

**Frozen text.** The addendum lists fifteen forecasts made by different parties before the corresponding results (P1–P15), each with "the event originally asked", an interval level and a probability. Its scoring rule: "Each forecast is scored on the event it originally asked about. Only hit or miss is scored; no proper scoring rule is computed." Further: "P10–P12 each contain three items; score item by item and record 'not applicable' item by item." And: "When an endpoint or a required quantity is NA, the forecast concerned is recorded 'not applicable'; it is not counted as a hit of the 'anything else' category."

Endpoint W2 (the gain of a selection policy over a one-forward correction rule) ends in exactly one of five registered, mutually exclusive states, labelled A to E, determined by where its band lies relative to 0 and a fixed margin. For scoring these forecasts the state is evaluated with a band at the level each forecast originally used (98.33%).

Four forecasts were stated as a probability distribution over three categories of W2's state:

| Forecast | Who | Categories of W2 | Probabilities | Other items of the same forecast |
|---|---|---|---|---|
| P9 | reviewer | state A / state C or D / anything else | 0.25 / 0.30 / 0.45 | none |
| P10 | reviewer | same | 0.15 / 0.40 / 0.45 | two binary events with probabilities 0.40 and 0.45 |
| P11 | external model 1 | same | 0.18 / 0.50 / 0.32 | two binary events, 0.55 and 0.72 |
| P12 | external model 2 | same | 0.12 / 0.55 / 0.33 | two binary events, 0.40 and 0.50 |

Every other forecast in the list is one binary event with one probability (for example "W1 is in state A", 0.50), so "hit or miss" is defined for it.

**The gap.** For the three-category item, the observed category will be determined, but the frozen text names no single event whose occurrence is the "hit". The paper will show the forecast table with its outcomes.

**Options identified so far** (you may propose another):

1. *Modal category.* The category given the highest probability is the forecast event; hit if W2 falls in it. (For P9 and P10 the modal category is "anything else", with 0.45.)
2. *No binary score.* Record the observed category and the probability each forecaster assigned to it; mark the item "not scored: categorical forecast". The binary items of P10–P12 are scored as registered.
3. *Three binary events.* Treat each category as its own binary event with its stated probability; report three hit/miss indicators per forecast (exactly one is a "hit").

**Question.** Which disposition should be fixed, and how should it be described in the paper so that a reader is not misled about how many forecasts "hit"? State what your choice does when W2's state is NA.

## Q-B: a universal forecast with no applicable instance or an undefined instance

**Frozen text.** A separate, frozen list has ten point forecasts about WOMD (ranges for additive-fit R² per seed; cross-seed rank correlations and transfer ratios per seed pair or per direction; one qualitative comparison per pair). Its scoring rules, complete:

- "Each forecast: if all applicable seeds (or seed pairs, directions) fall inside the interval, record 'hit'; if any one does not, record 'miss' and state which one and its value. Interval end points are included."
- "Seeds that did not pass the usability gate do not take part in scoring; state how many seeds and pairs remain."
- "A miss is not reinterpreted as a hit. The paper reports 'how many of the ten hit', and lists each miss with its values."
- "These forecasts only answer whether the regularities seen on nuPlan reappear on WOMD within the ranges written in advance; they are not statistical tests."

The other forecast list (P1–P15, Q-A) has an explicit rule for missing quantities: "When an endpoint or a required quantity is NA, the forecast concerned is recorded 'not applicable'." The ten-forecast list has no such sentence.

**The gap.** Two situations are not covered:

- (i) *No applicable instance.* Example: only one seed passes, so a per-pair forecast has zero applicable pairs. Under the literal universal rule "all applicable … fall inside" is vacuously true.
- (ii) *An applicable instance whose required value is undefined* (for example a ratio whose denominator is zero, or a correlation on a constant vector), while no applicable instance is known to be outside the interval.

Where at least one applicable instance is outside the interval the frozen rule already gives "miss", whatever else is missing.

**Options identified so far:**

1. *Not applicable.* In (i) and (ii) record "not applicable": neither hit nor miss. Report "h hits and m misses among the scored forecasts, k not applicable", all ten shown.
2. *Literal.* (i) is a hit (vacuous truth); in (ii) undefined instances are skipped and the forecast is scored on the remaining ones.
3. *Conservative.* (i) not applicable; (ii) a miss, because the forecast failed to be confirmed on an applicable instance.

**Question.** Which disposition should be fixed for (i) and for (ii)? How should the tally be worded in the paper?

## Q-C: an unregistered veto in an internal grade that controls one wording

**Frozen text.** One exploratory analysis asks whether objects that human annotators marked as causally relevant have larger estimated effects on the predictor. For each side (objects swapped in; objects swapped out) and each seed it reports:

- a *signed* main quantity: the probability that a marked object's additive effect exceeds an unmarked object's (ties 0.5), with a 95% scenario-bootstrap interval, computed on a distance-rank-matched comparison;
- an *absolute* main quantity: the same with absolute effects, P(|effect of marked| > |effect of unmarked|).

Grades, "set for internal decisions only": for the signed quantity, "Positive: after distance-rank matching, the 95% interval's lower end > 0.5 and the point value ≥ 0.55, **and the case described under the sign control does not apply**; No signal: the whole interval within [0.47, 0.53]; Cannot judge: everything else, and fewer than 150 usable windows." The sign control reads: "Recompute the main quantity on absolute effects. When marked objects are more frequent at both ends, the 'most beneficial' and the 'most harmful', the conclusion is written only as 'larger influence', not 'swapping in is beneficial'." The absolute quantity has its own fully specified magnitude-only grade (positive = lower end > 0.5 and point ≥ 0.55; no signal = interval within [0.47, 0.53]; otherwise cannot judge), to which "the veto of the sign control is not applied". The registration adds: "The signal grades are only an internal description and do not decide the paper's conclusions."

In a pilot on different data, with models trained on another dataset, the numerical positive criterion was not met in any of the four side-by-seed cases, so the veto was never exercised and no numerical test for "more frequent at both ends" was ever written.

**The gap.** If the numerical criterion of the signed grade is met on WOMD, the program has no reproducible rule for deciding whether "marked objects are more frequent at both ends". The outcome controls whether the text may say "swapping in is beneficial" or only "larger influence".

**Options identified so far:**

1. *No grade assigned.* Report both quantities with intervals and the magnitude grade. If the signed numerical criterion is met, the signed grade field reads "criterion met; two-tail veto not registered; grade not assigned", and the paper uses neither wording as a conclusion, only the numbers.
2. *Define the veto now, before the read,* by a numerical rule. If you choose this, give the exact rule (quantities, thresholds, equality, what happens when it cannot be computed) and say why it is the natural reading of "more frequent at both ends".
3. *Always the weaker wording.* Whenever the signed criterion is met, write only "larger influence" unless the absolute quantity's grade is not positive.

**Question.** Which disposition should be fixed? If you propose a numerical rule, is fixing it after the freeze but before any label is read acceptable for an analysis the registration calls exploratory, and how must it be disclosed?

## Answer format

For each of Q-A, Q-B, Q-C:

1. **Choice** (one option number, or your own rule stated exactly).
2. **Reasons**, at most 150 words.
3. **Exact wording** you would put in the paper for the tally or the label concerned (one or two sentences).
4. **Edge cases**: equality, NA, zero applicable instances, as relevant.
5. **What would change your choice** (one fact).

Then a section **Missing facts**: every fact you needed and did not find, even if you could answer without it.
