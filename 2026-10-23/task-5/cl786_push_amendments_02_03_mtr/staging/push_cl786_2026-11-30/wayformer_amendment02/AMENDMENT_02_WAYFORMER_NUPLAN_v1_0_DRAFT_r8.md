# Wayformer nuPlan secondary replication plan | Amendment 02 (draft r8, not registered)

Apply this amendment together with the frozen v1.0 plan from registration push 57 (SHA-256 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e) and Amendment 01 (SHA-256 756e5335b1564ba310a140b7e929b4215e99ac495313c93bc7ecd18902d0a1df). The changes below constitute the complete normative delta of this amendment. Authority to access labels or run experiments follows the existing site procedures.

## 1. What is changed

Section 6 of the plan keeps, for the first round, the five reading rows of draft v0.2 and states that they set no new numeric line (v1.0, line 375). The draft sentence behind it reads that the replication reading describes only direction and position relative to zero and Delta and sets no new threshold (v0.2, line 80). This amendment changes that sentence for the three theta rows (v1.0, lines 379 to 381): the endpoints of the registered nominal band become conditions for writing a direction sentence and a size sentence. No numeric constant is added. The rows on descriptive quantities and on the usability gate (v1.0, lines 382 and 383), the positive control, and every second-round (held-out) row are unchanged. Section 4 adds how the cross-model statement is composed: four components, each read for each model under its own registered reference (two of them against that model's own Delta); two of them receive fixed sentences here, two are cited unchanged from their registrations.

The words "same direction" and "opposite direction" in those three rows were not defined. One literal reading compares the signs of the point estimates. Under that reading, take one comparison model whose true values equal AutoBot's observed development-set three-system means, with independent zero-mean Gaussian errors across the four parameters at AutoBot's observed standard errors: it shows at least one sign opposite to AutoBot's observed sign with probability about one half (0.52). The rule below is used instead, and the literal comparison of point signs is printed beside it.

## 2. Scope and inputs

The rule applies to theta1 to theta4 in the first round only: Wayformer's development-set value against AutoBot's development-set value, on the same development windows. Each parameter is read separately. No verdict is formed over the four parameters jointly.

For each model and parameter use the three-system mean g and its registered nominal 98.75% band [l, u] (city-stratified studentized day resampling), and the model's own Delta at full precision. Each system's value is printed beside the mean and is not classified.

Zero state of a model: N when u < 0; P when l > 0; Z otherwise. An endpoint equal to zero gives Z.
Delta state of a model: B when u < Delta; A when l > Delta; C otherwise. An endpoint equal to Delta gives C.
When the point value is not finite or the band is unavailable under the frozen rules, the model has no state for that parameter.

No-state exit. The five cells of section 3 apply when both models have states. When either model has no state, report the available points and bands and the registered reasons and write none of the five cell sentences; the main-text sentence for theta1 still applies to a model that has a state.

## 3. Cells and fixed sentences

Every comparison prints, in a table: both signed means, both bands, both Delta values, each system's value, both zero states, both Delta states, and the literal comparison of point signs, decided in this order: unavailable (either mean is not finite); otherwise no sign (a mean equals zero to full precision); otherwise same or different. The sentences below are fixed text; braces mark fields filled from the table. In these sentences "contained" includes equality at an endpoint, and "below" and "above" are strict.

Cell 1. At least one model is in state Z. No sentence about direction is written. Write the following; the clause about the other model is printed when the other model is not in state Z:

> For theta{k} on the development set, the nominal 98.75% band of {AutoBot | Wayformer | both models} contained zero{; in the other model the band lay {below | above} zero}. The three-system means were {gA} mm (AutoBot, band [{lA}, {uA}]) and {gW} mm (Wayformer, band [{lW}, {uW}]). Relative to its own Delta ({DA} and {DW} mm), AutoBot's band {lay below Delta | contained Delta | lay above Delta} and Wayformer's band {lay below Delta | contained Delta | lay above Delta}. The registered positive control did not pass on the development set for AutoBot and {did not pass | passed | was not completed} for Wayformer. For a model whose control was completed and did not pass, none of the five registered policies had a three-system mean realised gain above Delta. These bands are nominal, hold the three trained systems fixed, and are not confidence intervals.

Cell 2. (Both models are in state N, or both are in state P) and both Delta states are B, or both are A. Write the registered same-direction row:

> For theta{k} the same direction was observed in a second architecture: the nominal band lay {below | above} zero in both models and {below | above} each model's own Delta in both.

Cell 3. (Both models are in state N, or both are in state P) and one Delta state is B and the other is A. Write the registered side-by-side row:

> For theta{k} the nominal band lay {below | above} zero in both models; relative to each model's own Delta it lay {below | above} Delta in AutoBot and {below | above} Delta in Wayformer. The two results are reported side by side; relative to each model's own Delta their sizes differ.

Cell 4. (Both models are in state N, or both are in state P) and at least one Delta state is C. Write:

> For theta{k} the nominal band lay {below | above} zero in both models. The band of {AutoBot | Wayformer | both models} contained its own Delta, so no statement about relative size is made.

Cell 5. One model is in state N and the other in state P. Write the registered opposite-direction row, naming the parameter:

> For theta{k} the nominal band lay below zero in {AutoBot | Wayformer} and above zero in {Wayformer | AutoBot}. For this parameter the conclusion depends on the model, and the main conclusion is stated for AutoBot.

Main-text sentence for theta1. theta1 is the realised gain of the deletion policy. Whenever a model that has a state is in state P for theta1, in any cell or under the no-state exit, the main text carries, once for each such model:

> In {model}, the deletion policy's realised gain on the development set had a nominal band wholly above zero ({g} mm, band [{l}, {u}]); in {other model} the band {contained zero | lay below zero | lay above zero | was unavailable ({registered reason})}.

## 4. Cross-model statement: four components

The cross-model statement for Wayformer is composed of the four components below. Each is read for each model under its own registered reference: components 1 and 2 against that model's own Delta; component 3 against the references its registration names; component 4 under its own registered readings, which make no comparison with Delta. The sentences below describe the formal ledger; where Amendment 03 r10 covers a quantity, its sections 5, 5A and 6 also govern what is published (band classes, exact comparison between packings, integrity holds). No component is added, dropped or replaced after any Wayformer label exists. The theta comparison of sections 2 and 3 is reported beside the four components and is not one of them. No absolute size is compared between architectures (v1.0, line 382).

1. **Post-hoc headroom, read with the noise controls.** The primary quantity is H: the day-equal mean of H_w = max(0, largest gain over the legal replacements), with H_w = 0 on windows with N ≤ K, over all scoring windows, where K is the model's own slot budget (K = 14 for AutoBot; K = 31 for Wayformer) (registration amendment stage 2 v1.0, SHA-256 9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd, lines 259 and 269; H as in v1.0 line 43; 31 non-target slots per v1.0 line 136). For each system: its registered nominal 98.75% band (v1.0, lines 45 and 85) and the Delta state of that band as defined in section 2. The three-system mean is reported as a point only, with no band (for H, Amendment 03 r10 section 5 item 5, class (a)), and its position relative to Delta (below, equal or above; strict comparisons at full precision). The proposition of this component, that the headroom band lay above Delta, is written for a model only when the band of H lies above that model's Delta in each of its three systems; otherwise each system's position is written and the proposition is not. Hdel (registration amendment stage 2, line 271; v1.0, line 44) and Hcomb (line 273; v1.0, line 45, a scale reference) are reported in the same form, descriptively, and do not enter the proposition. The component is printed beside the registered noise-control readings of v1.0 section 2.4 (lines 255 to 296) for the same model and is never written without them. Fixed sentences:

> On the development set, the headroom H of each of the three systems had a nominal 98.75% band wholly above the model's own Delta ({D} mm): {gs} mm [{ls}, {us}] for system {s} (one entry per system). The three-system mean was {g} mm, a point with no band. Headroom is a maximum taken after the future is known; it is read only together with the registered noise controls reported beside it.

> On the development set, the headroom {H | Hdel | Hcomb} of system {s} was {gs} mm (nominal 98.75% band [{ls}, {us}]); the band {lay above | contained | lay below} the model's own Delta ({D} mm). The three-system mean was {g} mm, a point with no band, {above | equal to | below} Delta.

The first sentence is written only when the proposition holds; the second is written for every quantity and system, and the noise-control sentence of the first is added to it when the first is not written.

2. **Realised gain of the four positive-control policies.** For each of R_swap, tuned H_cv, G_direct and P_del, the policies of the positive control (v1.0, line 36) other than S0, whose realised gain is zero by definition: the full-window U with its per-system and common-support three-system nominal 98.75% bands as registered in v1.0 line 85, each band's Delta state as defined in section 2, and, as the one new descriptive quantity of this item, the ratio of the three-system band's half-width (u − l)/2 to Delta at full precision. The proposition of this component, that the realised gains of these four policies lay below Delta, is written for a model only when the three-system band of every one of these policies lies below that model's Delta; otherwise each policy's position is written and the proposition is not. Fixed sentence, one per policy, with each system's value and band reported beside it:

> On the development set, the three-system mean full-window realised gain of {policy} was {g} mm (nominal 98.75% band [{l}, {u}]); the band {lay below | contained | lay above} the model's own Delta ({D} mm), and its half-width was {r} times Delta.

When the proposition holds, add: "For each of R_swap, tuned H_cv, G_direct and P_del, the three-system band of the full-window realised gain lay below the model's own Delta."

3. **Held-out second round.** The primary endpoint N6 − C-med and the key secondary endpoint S − N6, under the held-out registration's readings, bands and fixed sentences as applied to Wayformer by v1.0 lines 384 to 389, unchanged; each is read against the references that registration names. The O11 and O12 rows (v1.0, lines 390 to 392) keep their registered descriptive roles and are not part of this component.

4. **Mechanism.** The full-table additivity of v1.0 line 63 under the reading of line 382, and the projection-sign analyses S4 (development) and S3 (held-out) registered for Wayformer by Amendment 01 section 2 (SHA-256 756e5335b1564ba310a140b7e929b4215e99ac495313c93bc7ecd18902d0a1df), unchanged, each under its own registered reading, qualification and failure rules; no Delta comparison is made for them.

**Missing values in components 1 and 2.** A point that is not finite is reported as NA with its registered reason. A band that is unavailable under the frozen rules is reported with its registered reason, and its Delta state is "not determined". The half-width ratio is defined only when both ends of the three-system band exist and Delta is positive, and is NA otherwise. A proposition is not written when any input it needs is NA or not determined. A failed required fit is reported as "not completed" (v1.0, line 36). For a quantity covered by Amendment 03 r10 section 5 item 5, its classes (b) and (c) and a failed band reproduction follow that item.

## 5. Disclosure, fixed text

> The table as first registered left "same direction" and "opposite direction" undefined. The reading used here was fixed by amendment before any Wayformer label existed and after AutoBot's development-set values were known: all four three-system means were negative, all four nominal bands contained zero, and all four lay below Delta. The literal comparison of point signs is shown beside the amended reading for every comparison. The nominal bands describe day resampling with the three trained systems held fixed; they do not include variation between training runs. The four components of the cross-model statement were fixed by the same amendment, before any Wayformer label existed and after AutoBot's development-set policy readings were known, including that its registered positive control did not pass.

## 6. Timing

Timestamp this version before the first formal Wayformer label, and before the AutoBot held-out reveal if that comes earlier (the two cut-offs of the v1.0 plan). Wayformer development-set scoring starts after the external publication of this amendment. Record the publication time independently of either access event.
