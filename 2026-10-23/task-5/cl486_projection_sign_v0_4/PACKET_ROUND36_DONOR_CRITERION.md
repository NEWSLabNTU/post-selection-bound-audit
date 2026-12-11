# Consultation packet, round 36: the window-specificity criterion for a pre-registered sign replication

Prepared 2026-11-22 (UTC+08:00). Self-contained: everything needed to answer is below. Please answer in English.

## 1 Study context

- **Task.** Trajectory prediction for autonomous driving. A model outputs six candidate future trajectories (30 frames, xy in metres) with probabilities for a target agent in a scene.
- **Actions.** An "action" deletes one other agent from the model's input context. The model is re-run on the edited scene.
- **Data.** For each eligible scene window we have the baseline prediction (no deletion), one prediction per deletion action, and the ground-truth future y.
- **Development data.** AutoBot, nuPlan development set, three training seeds. Per seed: about 23,000 deletion actions with |D| > 1 mm, about 2,400 windows, gains and losses close to 50/50.
- **Planned confirmation sites.** WOMD evaluation set (AutoBot), nuPlan held-out recordings (AutoBot; Wayformer on the same recordings), and a Wayformer same-sample check on the development set. Each is read once, from a frozen registration.

## 2 Definitions

Per frame t, let b_t = baseline best-mode error (prediction − truth) and a_t = action best-mode error.
- **Gain:** D = 1000·(mean_t |b_t| − mean_t |a_t|) mm. D > 0 means the deletion helped.
- **Own direction:** ê_t = b_t/|b_t| (zero if b_t = 0).
- **Projection:** g = −1000·mean_t (a_t − b_t)·ê_t.
- **Identity (proved):** D ≤ g for every action, by convexity of the norm. Hence D > 0 ⇒ g > 0, and g < 0 ⇒ D < 0.
- **Primary statistic L:** among actions with D < −1 mm, the share with g < 0 (strict). Development: about 0.913–0.923 per seed. It is the share of harmful deletions that the own-window projection flags. L does not show approximate linearity: g − D can be large even when signs agree.
- **Donor projection.** For each action, keep its displacement (a_t − b_t) and D. Replace ê_t by the baseline unit error direction of a matched other window (a "donor"):
  - same speed tier, different vehicle-day, ranked by baseline error, up to 20 nearest;
  - 20 donor draws with replacement per window;
  - the donor's own best-mode direction is used.
  This gives 20 projections g_donor per action.
- **Rates on the actions with |D| > 1 mm (donor-supported):**
  - TPR_d = mean over gains of the share of g_donor > 0;
  - FPR_d = mean over losses of the share of g_donor > 0;
  - Z_d,loss = mean over losses of the share of g_donor = 0.
  - **J_donor = TPR_d − FPR_d.** The own-direction analogue: J_own = TPR_own − FPR_own = 1 − FPR_own = L + Z_own,loss, since TPR_own = 1 by the identity.
- **Donor sign agreement:** A = q·TPR_d + (1 − q)(1 − FPR_d − Z_d,loss), where q = share of gains.

## 3 What the criterion is for

- **What it gates.** The criterion gates one sentence only, written only at sites where L ≥ 0.80. The sentence is: "the projection on matched other windows' error directions carried little sign information (J_donor …), against J_own … for the window's own direction."
- **What the sentence would support.** The sign information is specific to the window's own error direction, not a generic property of the displacement such as "deletions that move the trajectory forward tend to help".
- **What it does not affect.** No other reading depends on it. All values are reported regardless.

## 4 History of the threshold (full disclosure)

1. **First version.** Per seed, |A − max(q, 1 − q)| ≤ 0.05 (donor agreement within 0.05 of the majority-class rate). It was proposed jointly by two consultants in an earlier round. The empty-pool rule was "not evaluable if more than 1% of windows have an empty pool".
2. **Why it was replaced.** Two reviewers showed the majority benchmark is wrong:
   - it passes a donor identical to the own direction when gains are 96%;
   - it fails random donors when classes are unbalanced.
3. **Current candidate.** Per seed, |J_donor| ≤ 0.10. It was obtained by mapping 0.05 at q = 0.5: with no zero projections, A − 0.5 = 0.5·J. **It is a transfer, not a principled derivation.**
4. **A further reviewer finding.** J counts only "> 0". A donor whose projections are all exactly zero on gains and all negative on losses has J = 0 yet separates the classes perfectly by three-valued sign. Exact zeros are expected to be essentially absent with continuous float outputs, but the definition must be unambiguous.
5. **What the development data imply.** From the stored development aggregates (hit, majority, donor agreement), assuming no exact zero donor projections, the development J_donor lies within:
   - [0.023, 0.044] for seed 1;
   - [0.005, 0.039] for seed 2;
   - [0.022, 0.046] for seed 3.

   The exact values are not yet computed. **Any line chosen now is chosen with these ranges known; this will be disclosed.**
6. **Scale and noise.** About 11,000 gains and 11,000 losses per seed, 20 donors each, about 2,400 windows. The sampling noise of J_donor is small: window-cluster bootstrap SE is plausibly about 0.01–0.02. This is an inference, not computed. A line is therefore mainly an effect-size tolerance, not a significance device.

## 5 Questions

Please answer each question directly, with reasons. Hedging is not useful; say which option you would register and why.

**Q1. Statistic.** Which quantity should the registered criterion use? Options:
- (a) J_donor as defined (two-valued, "> 0" rates);
- (b) a three-valued version, e.g. J computed on "< 0" rates as well, or a criterion on both;
- (c) a relative measure, J_donor / J_own;
- (d) another quantity you can define exactly, e.g. a rank-based AUC of g_donor separating gains from losses.

**Q2. Line.** What line, and on what basis? Options:
- an absolute line (0.05? 0.10? other);
- a relative line (e.g. J_donor ≤ 0.1·J_own);
- an interval-based rule, e.g. the upper 97.5% window-bootstrap bound below a line;
- no line at all: sentence E is replaced by a purely quantitative sentence ("J_donor = x [interval] against J_own = y [interval]") with no qualitative "little information" wording.

Give the principle that justifies the number, not only the number.

**Q3. Disclosure.** Given that the development range (section 4.5) is known before the line is set, what must the paper say, and does knowing it change which option in Q2 is defensible?

**Q4. Unequal seeds.** The current rule requires the line to hold at every seed. Is per-seed or seed-mean the right unit, given three seeds and the noise scale above?

**Q5. Anything wrong.** Is there any error in sections 2–4 that would change your answer?

**Answer format.** Sections Q1–Q5. Under each:
- your choice;
- the exact registrable wording, a sentence or two;
- the reasons;
- the strongest objection to your choice and your reply to it.

End with a one-line summary of the full recommended criterion.
