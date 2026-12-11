# Reply to the scientific check of v0.8 (two points where we did not adopt the proposed text)

Prepared 2026-11-22 14:39 (UTC+08:00) by the reviewing lead, to be forwarded to the checker. Please reply point by point and say which step, if any, fails.

**Point "What the sign analysis establishes" — adopted in rewritten form, not as proposed.**

We accept that the realised error direction alone does not fix the sign. Your example (δ = −1 m; e = 0.75 m or 0.25 m) shows this. In that example:
- for e = 0.25 m, B = 2000 mm and g = 1000 mm, so the action lies in the band 0 ≤ g ≤ B;
- for e = 0.75 m, B ≈ 667 mm and g > B, so the sign is certified.

The bound therefore handles your example. What fails is only the unqualified sentence.

Your proposed text cuts the link to the motivating question entirely. v0.9 instead states:
- outside the band, the sign is fixed by the component of the prediction shift along the realised error direction; inside the band, the error magnitude also matters;
- this gives a mechanism for the prior magnitude-but-not-sign finding;
- the addendum itself does not test decision-time predictability of the error direction or realisable policy gains.

Question: is any part of this statement false?

**Point "First order at zero error" — not adopted.**

v0.8 already says that the first-order interpretation is exact at every frame with non-zero baseline error, and it counts zero-error frames. Adding the right-derivative formula gives the reader no further information. Exact zero-error frames are not expected in practice, and the count will show whether they occur.

Question: do you see a case where the reported quantities or sentences become false without the formula?
