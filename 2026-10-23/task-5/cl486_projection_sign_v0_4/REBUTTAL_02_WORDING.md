# Follow-up on your reply, point 1: the term "first-order"

Prepared 2026-11-22 14:15 (UTC+08:00) by the reviewing lead, to be forwarded to the reviewer.

You noted that at a frame with e_t = 0 the norm's directional derivative is |δ_t|, while g assigns that frame zero. You therefore proposed calling g a "signed projection" rather than a "first-order term".

**We accept the fact. We keep the term, with a precise scope.** For every frame with e_t ≠ 0, −1000·ê_t·δ_t is exactly the first-order term of that frame's contribution to D, i.e. the first-order reduction of the error norm along δ_t (the derivative of |e_t + sδ_t| at s = 0 is ê_t·δ_t). The paper's explanatory claim rests on this: the deletion's effect on the error is, to first order, its displacement projected on the realised error direction, and that direction is unknown at decision time. Dropping "first-order" would remove the reason the projection matters.

**Proposed wording:** "g is the first-order term of the gain D, the first-order reduction of the error norm along the displacement (exact at every frame with non-zero baseline error); frames with exactly zero baseline error are counted and reported."

Separately, we drop the B/|g| distribution from the addendum. Your example shows that it supports only a one-sided reading. It is not needed for the sign claim, which is carried by K alone.

**Question:** is the proposed wording correct, and does it leave any case where the statement would be false?
