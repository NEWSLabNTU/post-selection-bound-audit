**Recommended design in one line:** plant a feature-defined signal on the real gain tables after a structure-preserving within-window permutation, scale it by its attainable gain in units of Δ, and judge recovery with the registered positive-control rule unchanged.

Basis marks: [C…] = packet excerpt, (G) = general statistical or ML knowledge, (Cj) = conjecture.

## 1 Label source

- **Synthetic noise (as in 3.1).** This shows that the code and optimiser recover a strong signal in Gaussian noise, which [C034][C043] already show. It leaves open the real gain distribution: acted-window gains run to −729…−2,244 mm with a median near 0 [C068][C070], and the heavy-tailed synthetic set had no signal [C029][C033]. It would add little. (G)
- **Real gains plus signal.** This is the most literal version, but it has no clean zero level. The planted truth is confounded with whatever real feature association exists, and it is closest to a second real-label run [C107][C109]. (G)
- **Permuted real gains plus signal (recommended main source).** Permute the 14 slot labels and the L_w candidate labels independently within each window, not the individual cells. Use the same permutation for all three systems and for the deletion table.
  - This keeps the near-additive table structure [C055] and the cross-seed dependence [C056]. (G)
  - It leaves per-window headroom, R_swap, the D-shares, the within-window SD and Δ exactly unchanged [C062][C064–C066][C113], so every real reference number carries over. (G)
- **What the permuted source leaves open.**
  - The signal is independent of the noise by construction, whereas real gains may be large exactly where losses are large. (Cj)
  - Between-window association with context features survives the permutation, so level 0 is not a pure null. (G)
  - One permutation is one draw.
- **Bridge.** Run real-plus-signal at two levels only, to check whether real structure changes recovery.

## 2 Signal size

Define size as **attainable gain A**: the expected U of a policy that knows the planted function g exactly, executes argmax g, and uses the best single threshold. It is aggregated as registered (zero-extended, day-equal-weighted) and taken in exact expectation over the permutation, as R_swap is.

- A is in the same unit and aggregation as U, Δ and the positive-control line [C020], and is directly comparable with H̄ = 63.9 mm [C062]. (G)
- Amplitude in mm is not comparable. The same amplitude gives very different A depending on how many actions and windows carry signal, and H̄ is a maximum over about 430 actions [C101]. (G)
- Report three descriptors beside each level, not as its definition:
  - signal SD relative to the within-window SD of D (28.6 mm, system 2 [C113]);
  - A/H̄;
  - the within-window Spearman of g with the planted labels, to set against 0.35 (synthetic [C043]) and 0.01–0.02 (real [C076]).

## 3 Levels, policies, systems

- **Levels: A ∈ {0, 2, 4, 8, 16}·Δ = 0, 6.4, 12.7, 25.5, 51.0 mm.** The derivation needs no first-round policy result:
  - A ≤ Δ cannot pass a "strictly above Δ" rule even with perfect recovery, so the ladder starts at 2Δ;
  - it doubles up to the largest power of two below the swap headroom (16Δ < 63.9 < 32Δ).
  - For P_del the same rule stops at 8Δ, because deletion headroom is 31.1 mm [C063].
- **Policies.**
  - G_direct is the main target, and the forced-action diagnostic comes free from its fits [C019].
  - P_del runs on the main form only.
  - R_swap and H_cv are computed at no fit cost as references. H_cv has no fitted weights [C099] and abstained on planted labels [C036], so the control says nothing about H_cv's sensitivity. That must be stated, since H_cv supplied the real maximum [C061].
  - Omit G_rank: it is exploratory, outside the positive control [C020], and the costliest segment [C048].
- **Systems.** Run all three with the identical planted signal, because the criterion is a three-system mean [C006][C020]. The limit is that the planted signal is then more seed-consistent than real within-window rankings (0.18–0.28 [C056]).
- **Replication.** Run a second permutation seed at levels 0 and 4Δ, fixed in advance, because the bands exclude refit uncertainty [C096].
- **Cost.** This gives 13 G_direct label sets (5 main, 3 harder, 1 negative, 2 bridge, 2 replicate) and 4 P_del sets. At [C046][C047] speeds that is about 17 h. At the slowdown seen between [C045] and [C084] it is about 46 h.

## 4 Signal forms

- **Main form: the systematic part of [C028].** Use it without the offset and Gaussian term, centred within window, and scaled by λ to hit A. Use the corresponding deletion formula for P_del.
  - It was fixed before any real label existed, so its form cannot have been tuned to the known results.
  - The existing run [C034] becomes the Gaussian-noise bridge for the same function. (G)
- **Harder form: needed.** Use the same function gated to roughly the top decile of windows by one context column, with A matched.
  - Real positive mass is concentrated: the top 1% of windows carry 81% of G_direct's positive part [C072]. A dense signal is the easy case. (G/Cj)
  - Run it at 4Δ, 8Δ and 16Δ.
  - A pure o×i interaction form is lower priority, since real tables are about 96% additive [C055].
- **Negative form: needed, two parts.**
  - Level 0.
  - A sign-flipped form g·ε_w, with ε_w = ±1 from a hash of the window id, at the 16Δ amplitude. Hindsight headroom rises about as in the main form, but E[g | features] = 0, so nested U must stay at the level-0 value.
  - The flipped form checks for leakage. It also mirrors the packet's mechanism statement that gain follows a direction unknown at decision time. That statement is untagged, so I rely on it only as (Cj).

## 5 Readings, criterion, permitted wording

**Read per level, per system and as the three-system mean:**
- nested U with nominal band, action rate, forced-action U, and registered items 5 and 9 [C022][C023];
- the non-nested reading;
- U/A;
- within-window Spearman of scores with g;
- R_swap.

**Criterion.** A level is recovered when the registered rule holds unchanged: three-system-mean nested U strictly above Δ [C020], stated as "exceeds / does not exceed" [C103][C105].
- L* is the lowest level from which all higher levels pass. If the pattern is non-monotone, report no L*.
- Validity condition: level 0, both replicates and the sign-flipped form do not pass.

**Outcomes:**

| Outcome | May write | May not write |
|---|---|---|
| Low L* (2Δ–4Δ) on both main and harder form | Under the real gain distribution, the registered pipeline exceeded Δ whenever a signal of the tested forms with attainable gain ≥ L* was present in its features. The section-4 result is therefore not explained by insensitivity to such signals. | That the headroom is unlearnable, or that no signal exists in other forms, features or settings [C097][C100][C102]. That bands are confidence statements [C104]. |
| High L* or none | The first round could not have passed even with a feature signal up to L*. Section 4 is uninformative about signals below it. | That the pipeline is broken ([C034] shows otherwise). That the real features hold such a signal. |
| Main form recovered, harder form not | Sensitivity is shown for dense signals only. Real gains resemble the concentrated case [C072]. | Any general sensitivity statement. |
| Level 0 or sign-flipped form passes or sits clearly off the null | Nothing about sensitivity. Report it as a control failure. | — |
| Level-0 U near the real −1.6 mm | The negative real U is reproduced without any within-window association (descriptive). | — |
| Bridge differs from permuted source | Report both. The bridge is the more relevant reading. | — |

In every case the control must be marked as designed after the first-round results, in the manner of [C093].

## 6 Use of the real development gains

Yes: as the noise source for the permuted tables and as the base for the two bridge sets.

- **Acceptable, in my view.** No policy is changed or retried to pass [C106], the registered real result is not recomputed, and development data is open to use by design [C110].
- **It is a new post-result development-set analysis.** It should be called that. Whether it falls under the closure in [C093] is the owner's ruling; I would record an explicit exception.
- **Required before running:**
  - an addendum giving the reason for the run [C108];
  - a distinct control marker or unlock for each derived table [C109]. A permuted real table should not go through the synthetic entry [C031] undisclosed.
- **To disclose:**
  - levels, forms and criterion were fixed with sections 3.2, 4 and 5 known;
  - the answerers saw those results;
  - the main form predates the real labels;
  - level 0 itself yields new information about the real tables.
- **For predictors two and three:** freeze the same specification before their policy results exist.
- **Still open:**
  - whether the real features contain any signal;
  - signals entangled with the tails;
  - refit uncertainty beyond two permutation seeds.

## 7 Missing facts and lean

**Facts I needed and did not find:**
- whether the feature table is identical across systems (I assumed it is);
- reference scales for systems 1 and 3 ([C111]–[C115] cover system 2 only);
- the 12 grid points ([C013] is only a header);
- the full within-window distribution of D (tails are visible only through acted windows);
- how well context features predict window-level gain scale;
- H_cv's score definition and coverage;
- whether the frozen code can read a derived table byte-unchanged;
- the compute budget and deadline, given that [C050] underestimated the real run by about 2.8× [C084];
- the exact sentence the paper wants the control to support.

**Leans:**
- Section 3.1 presents the [C028] formula and its strong result in detail, which anchors toward that form. I adopted the form, so discount accordingly.
- The table column "upper end at or above Delta" and the counts "3 of 12 / 0 of 4" invite reading the bands as sensitivity evidence. That contradicts the 28 November ruling and [C104].
- The untagged mechanism paragraph suggests the explanation "features lack the signal". This shaped my negative form.
- "Could have realised anything" frames the control as a defence of the pipeline. The registration should make the failing outcome equally writable.
- Question 6's "is it a new development experiment" mildly discourages using real gains.