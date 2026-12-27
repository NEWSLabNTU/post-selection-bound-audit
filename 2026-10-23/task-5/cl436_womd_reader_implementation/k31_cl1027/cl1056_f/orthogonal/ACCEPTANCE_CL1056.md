# CL1056 Q1-Q5 preregistered local execution check

Scope: synthetic-only PC, single representative NDPNet geometry and one seed, no production files/data. The previous diagnosis uses original bytes and is separate.
Q1 geometry/roster: the checker hashes actual ordered IDs, folds, menu-local paths and slots on each case; valid if identical across all cases; a P2 library change makes the hash differ.
Q2 independent ideal: verify_geometry.py uses the exact axis-aligned geometry and hypot, no reader fitting. Valid if the maximum nonnegative no-noise gain in both amplitudes in all four groups is zero and all replacements have zero y displacement. One replacement set along the signed signal must reject.
Q3: identical CL1053 W4/W2 bands, P0 bound, low/high P1 W4 positive with W2 nonpositive and W4 amplitude monotonic; P2 positive lower W2. A positive high P1 W2 is not a pass. Stop on any observed failure. No threshold for recovery ratios.
Q4: switch CE/N6 and S/N6 at the contrast consumer and reverse the selected, already-gated N6 direction on each of four cases. P1 rejects inverted W4, reversal must be negative; swapped W2 rejects on negative P1 and positive P2, P0 diagnostic. Missing P2 is not full A2 evidence.
Q5: report raw recovery and four speed/sign groups; per-group ideal minus N6 must be present. An overall-only report is incompatible. Include selected swap, abstention and residual decomposition.
Evidence sources: SUPP01_CL1053_P1_CONSTRUCTION.md sec. 3, DISPATCH_CL1053_READER_POSITIVE_CONTROL.md sec. 3, old acceptance. Invariants unaffiliated with case outcome: roster, folds, common noise recipe. Nature of the diagnostic flags unchanged.
generate.py 2ebcc5fa849cf4c877085a53bea650c6b410db36d05a7b16338a47b3e6652c9d
check.py 9ed86ca64a748bed4f7a7693acb4690405d530b3a5f63a8771ec499a6c173b94
verify_geometry.py c28aaf27c1e1e0322080906206045c8dbc5fdefff646f1951ac986d584c462b8
