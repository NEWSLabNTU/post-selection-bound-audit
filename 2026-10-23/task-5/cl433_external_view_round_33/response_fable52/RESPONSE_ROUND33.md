**Choices: Q-A option 2, Q-B option 1, Q-C option 1.**

## Q-A

**1. Choice.** Option 2. For the W2 item of P9–P12, show all three stated probabilities with the observed category marked, labelled "not scored: categorical forecast". Score the six binary items of P10–P12 as registered.

**2. Reasons.** The frozen text scores "the event originally asked", and a three-way distribution names none. Option 1 invents one: it could book P9 and P10 as hits on a residual category their authors rated below even odds. Option 3 guarantees exactly one "hit" per forecast whatever happens, adding four uninformative hits. It also contradicts the frozen count of "three items" for P10–P12 (one categorical plus two binary), which treats the distribution as one item. Option 2 adds no event, threshold or scoring rule. It also fits the frozen phrase "hit of the 'anything else' category", which treats the outcome as a category, not a forecast-level success.

**3. Wording.** "Of the 17 binary forecast items, n could be scored; h occurred ('hit') and n−h did not, where a hit means only that the event occurred, whatever probability was attached. The four forecasts of W2's state (P9–P12) were probability distributions over three categories and are counted as neither hits nor misses; Table X shows the observed category beside the stated probabilities."

Report at item level, never "of 15 forecasts". The count of 17 (11 single-event forecasts plus 6) is derived from the packet; please verify it.

**4. Edge cases.**
- **Equality:** the rule contains no numerical comparison. Category membership uses the registered A–E boundaries unchanged, on the 98.33% band.
- **W2 state NA:** the categorical item of each of P9–P12 is "not applicable", with no category marked. It is never "anything else", as the frozen text says.
- **Binary items when W2 is NA:** each is scored on its own quantity and is NA only if that quantity is NA.

**5. What would change it.** The original forecast text of P9–P12 naming one category as the expected outcome. That category would then be "the event originally asked".

## Q-B

**1. Choice.** Option 1 for both (i) and (ii), applied in this order:
1. The applicable set is the instances whose seeds all passed the gate.
2. If any applicable instance has a defined value outside the interval, record a miss (frozen rule).
3. Otherwise, if the applicable set is empty, record "not applicable: no applicable instance".
4. Otherwise, if any applicable instance is undefined, record "not applicable: undefined value" and name the instance.
5. Otherwise record a hit.

**2. Reasons.** A hit should mean the range was checked and held. With zero instances nothing was checked, and a vacuous hit would inflate "how many of the ten hit" most when fewest seeds pass. With an undefined instance the universal claim is not verified, so it is not a hit; skipping would certify "all applicable" on a subset. It is also not contradicted, so it is not a miss; the frozen miss rule requires stating the offending value, and there is none. The sister list already records NA quantities as "not applicable", so one convention covers both. Frozen misses keep precedence, so no miss is softened.

**3. Wording.** "Of the ten forecasts, h hit, m missed and k could not be scored (k₁ had no applicable seed or pair, k₂ had an undefined value); s seeds and p pairs passed the gate. Each miss is listed with its instance and value, and each unscored forecast with its reason and the number of instances inside the range."

Keep ten as the denominator, as the frozen text requires. Do not headline h/(10−k).

**4. Edge cases.**
- **Interval end points:** inside (frozen). Compare unrounded values.
- **Undefined:** the registered formula returns no finite real number (denominator exactly zero, zero-variance input to a correlation, empty input, NaN or infinity).
- **Small denominators:** there is no tolerance. A tiny nonzero denominator is defined and scored as computed.
- **Qualitative comparison:** an exact tie does not satisfy a strict "larger than", so it is a defined miss.
- **Zero passing seeds:** all ten are "not applicable".

**5. What would change it.** A registered convention that assigns a value to these cases (for example, correlation of a constant vector set to 0). The instance would then be defined and scored.

## Q-C

**1. Choice.** Option 1. The signed grade takes one of three values on WOMD: "criterion met; two-tail veto not registered; grade not assigned", "no signal", or "cannot judge".

**2. Reasons.** "More frequent at both ends" needs a definition of the ends, a reference frequency and a threshold. The frozen text and the pilot supply none, so any rule written now would be my invention, not a reading. Option 3 uses the absolute grade as a stand-in, but a uniformly beneficial marked group also makes the absolute grade positive, so it would veto nearly every genuine case. The signed quantity also shows only that marked effects exceed unmarked ones, not that they are positive, so "beneficial" would overreach even with a veto. Option 1 costs only a label, in an analysis whose grades "do not decide the paper's conclusions".

**On your procedural question.** Fixing a numerical rule after the freeze but before any label is read would be acceptable for an exploratory analysis. It would need a timestamp before the read and a label "added after registration, before any WOMD label was read" wherever the grade appears. The paper would also need to say that the pilot never exercised the veto. I do not recommend it, for the reasons above.

**Disclosure for option 1.** Timestamp the ruling. State in the paper that a "positive" signed grade could not be assigned on WOMD by construction.

**One-read precaution.** Because there is no rerun, have the program write the per-object table (seed, side, scenario, object, marked flag, distance rank, signed effect). Any later two-tail description is then possible and must be labelled post hoc.

**3. Wording.** "The signed quantity was x (95% interval l to u) and the absolute quantity y (l′ to u′; magnitude grade g). The registered signed grade includes a two-tail check that was never defined numerically, so, by a ruling timestamped before any WOMD label was read, no signed grade is assigned and we draw neither a 'beneficial' nor a 'larger influence' conclusion from it."

**4. Edge cases.** The first three are frozen and restated here; the last three are my reading or my rule.
- **Criterion met:** lower end exactly 0.5 does not meet it; point value exactly 0.55 does.
- **No signal:** interval end points exactly 0.47 or 0.53 count as within.
- **Criterion not met:** the registered grade applies and the veto is irrelevant.
- **Window count:** I read "fewer than 150" as overriding everything, so 149 windows is "cannot judge" and 150 is gradeable.
- **Quantity or interval not computable** (for example, no marked or no unmarked objects after matching): "cannot judge", with the reason; "criterion met" is not asserted.
- **Seed failing the gate:** not graded.

**5. What would change it.** A pre-freeze timestamped document (registration text or pilot code) that defines the "most beneficial" and "most harmful" sets. I would then choose option 2 with that definition.

## Missing facts

**Q-A**
- The original text of P9–P12 and their "event originally asked" entries.
- The definitions of states A–E, including boundary equality, and which states make up "anything else" (I assumed B and E).
- Whether W2 has one state overall or one per seed. If per seed, which state scores the forecast.
- When W2's state is NA.
- Whether the 98.33% band is produced in the same single read.
- What the binary events of P10–P12 are, and whether they depend on W2.
- Confirmation that a binary "hit" means the event occurred regardless of the stated probability.
- Confirmation of the 17 binary items.

**Q-B**
- The text of the ten forecasts, and how many are per seed, per pair and per direction.
- The exact formulas (type of correlation, the ratio denominators, minimum input length).
- The wording of the qualitative comparison and its tie handling.
- Whether a direction is applicable only if both of its seeds pass.
- Any rounding rule.
- Any registered fallback value or general NA convention.
- Whether any of the ten is a pooled quantity.

**Q-C**
- Whether "most beneficial" and "most harmful" are defined anywhere in the registration.
- The sign convention of "effect" (whether larger means lower J).
- The corresponding wording for the swapped-out side.
- The structure of the distance-rank matching.
- The unit of the 150-window count, and whether my reading of "and fewer than 150" is the intended one.
- Which sentence of the paper the wording governs, given that grades "do not decide conclusions".
- Whether pilot code exists.
- Whether the program may write per-object effects.
- Whether the supplementary ruling will be public.