# Sealed judgement: planted-signal sensitivity control for the policy pipeline (reviewer, written before the packet is sent and before any answer)

Not for the packet reviewer or the answerers.

## My design

1. Labels: add the planted signal to the real development gains, D' = D + a * f(x), not to synthetic noise. Real gains carry the real tails and day structure; the existing synthetic test already covers the clean case.
2. Scale: a is set so that the policy that knows f (act on the action with the largest f when it is positive) realises exactly L * Delta on the planted part, as a vehicle-day equal-weighted mean over all windows. Levels L in {0, 0.5, 1, 2, 4, 8}.
3. Forms: F1 the smooth few-column form already used in the synthetic test; F2 the same signal present in one tenth of the windows only; F3 a negative form built from a variable the features do not contain (a fixed pseudo-random value per action), which the pipeline must not recover.
4. Reading: recovered gain R(L) = U'(L) - U'(0) per policy, three-system mean with the registered nominal band; sensitivity level L* = smallest L at which the band of U'(L) lies above Delta. Report R(L)/(L*Delta) beside it. L = 0 must reproduce the real-label run byte for byte.
5. Policies: G_direct and P_del (the two fitted ones). Each model uses its own gains and its own Delta.

## Probabilities

- Both answerers prefer planting on real gains over fully synthetic labels: 0.75.
- At least one proposes scaling by something other than the f-oracle's realisable gain (for example by signal-to-noise or by a fraction of the hindsight headroom): 0.55.
- At least one says the smooth few-column form is too easy and asks for a harder main form: 0.70.
- At least one objects to rerunning on AutoBot's development labels as a new development experiment: 0.30.
- At least one proposes a different definition of the sensitivity level (for example recovery fraction at a fixed level instead of the smallest level clearing Delta): 0.60.
- AutoBot, form F1, G_direct: L* <= 2 (if the experiment is run as I designed it): 0.55.
- AutoBot, form F3: recovered gain band contains zero at every level: 0.85.
- After the answers I change at least one of levels, forms or the reading: 0.70.
