**Recommendation: Option A with two additions signed before the read (so formally E). Do not train the second pair now unless the 241 cards would otherwise sit idle.**

## 1. Importance and cost

CL417's development read is of low importance to the paper, and its value barely depends on which option you pick.

- **T2 caps the output.** Every branch ends in a point value and a nominal band. The training-window effect (e ≈ 3.4 mm) is about the size of Δ and is plausibly smaller on development, so the likely result is a band straddling 0, which T2 forbids calling negligible.
- **The stronger answer to the overlap referee is elsewhere.** Replication on Wayformer, MTR and WOMD and the held-out read answer that question better, to the extent those splits lack the same overlap. The packet does not say whether they do, and this is worth checking.
- **CL417 is not on the critical path, as far as the packet shows.** MTR, DenseTNT and NDPNet will take longer than three days, so finishing CL417 sooner gains nothing unless something is gated on it.

| Option | Compute | What it adds |
|---|---|---|
| A | A pair with probability 0.32–0.93 (uncalibrated) | The appendix number |
| B | A pair for certain, plus about 15 h | Nothing that changes the next step (see 4) |
| C | A pair for certain | Calendar time only, which is worth little off the critical path |
| D | None | Nothing, and it forgoes a nearly free read |

A pair is about 90 card-hours under sharing. That is small in absolute terms, but DenseTNT and NDPNet have not started, and that is where free cards matter.

## 2. Why A, and the two additions

The control failed on the per-block criterion, not on e. If both exposure effects are non-negative, your decomposition puts m between 7.5 and 14.4 mm (m = 7.478 + τ_Y = 14.372 − τ_X). A model-wide gap that size makes "both blocks positive" unachievable, yet e cancels it. The audits are clean, so the development estimand is still readable, with the failure disclosed.

**Addition 1: restrict directions to e.** On the control, e_Y's band strictly excludes 0 on the wrong side, purely because of m. If T2 does not already limit direction statements to e, it would license a false per-block or δ direction on development. I would also report the vehicle jackknife SE next to the day band.

**Addition 2: add a second trigger for the second pair.** Train it if T3 fires, or if the first pair's e band excludes 0. A direction resting on one pair with a gap of at least 7.5 mm between arms will not survive a referee, so require both pairs to agree. If the band includes 0 and the width is within Δ, a second seed changes no sentence.

**Optional cheap check first.** Score J for both existing checkpoints on a sample of the 97 shared training days. This needs inference only and no development labels. If m̂ lands near 7.5–14.4 mm, the additive reading holds, with the caveat that m on other vehicles may differ from m on X/Y windows. If it lands far outside, one τ is negative and e is not trustworthy on one pair.

**Main risk.** T3 does not fire, and the paper carries a single-pair number whose band ignores training-path variance. Mitigate by stating that the band is conditional on the trained pair. Also, once development is read, any unregistered decision to train the second pair is informed by the result, which is why the triggers should be signed first.

**What would change my mind:**
- **Toward C:** the 241 cards are idle with no main-line job ready to use them, or something downstream is gated on CL417's final result.
- **Toward not reading on one pair (D, or the second pair first):** m̂ contradicts additivity.

## 3. What the second pair buys

On the training windows it shows two things: whether e ≈ 3.4 mm recurs, and whether the gap between arms keeps its sign. If the sign holds, the gap comes from the deletion content; if it flips, it is training-path noise.

That matters only for whether a direction claim can stand. Under T2 it changes a paper sentence only when the band excludes 0, which is the case Addition 2 covers. It cannot fix vehicle clustering or add days.

## 4. On B

I do not recommend B, because no outcome of the repeated control changes the next step. A pass leads to the development read. A second fail still leaves e readable as a descriptive quantity under T2. The original criterion will also fail again if m comes from the deletion content.

If you choose B anyway, fix the rule on e alone:
- **Second-pair e band above 0 and δ of the same sign:** read development.
- **Second-pair e at or below 0:** take D.