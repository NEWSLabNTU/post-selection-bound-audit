# Research mainline reconciliation (2026-10-22)

## Controlling local evidence

- `EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md`, dated 2026-10-21,
  lines 10 and 14--18: broad framing asks whether post-hoc exact full-outside-swap
  oracle headroom can be recovered by executable strategies, but formal Q2 asks
  whether headroom has **predictive validity** for obtainable gain under strict OOF
  and vehicle-day weighting. It explicitly says headroom is post-hoc and not a
  policy input, and that the signed-response selector is only a falsifiable
  candidate rather than an assumed success.
- The same protocol, lines 196 and 206--209: the frozen candidate family is
  `{S0, R_swap, H_cv, G_direct}`; the exact oracle is excluded from candidates.
  `H_w` is oracle headroom, `U_w` is realized policy gain, and `R=U/H` is a
  window-level recovery ratio whose denominator can be undefined.
- `STAT_INFERENCE_REGISTRATION_V1.md`, dated 2026-10-21, line 85: `H`, `U`, `J0`
  and `U/H` do not automatically pass predictive validity, and the A-line report
  cannot replace the B-line confirmatory tests.
- `RESEARCH_JOURNAL_APPEND_2026-10-22.md`, covering 2026-10-20 through 2026-10-22,
  lines 5--9: narrows the contribution to predictive validity of post-hoc oracle
  headroom for a preregistered history-only strategy family, plus mechanism and
  cost analysis; it rejects a broad novelty claim about oracle-versus-executable
  comparison or a new learning paradigm.

## Corrected interpretation

The main estimand is not "how much headroom can our new selector recover?" It is
whether `H` predicts `U` for the frozen family under the registered information
boundary and inference design. `U/H` remains informative about realization but is
secondary/descriptive and cannot establish the `H`--`U` predictive relationship.
Likewise, positive headroom does not by itself prove an agent-selection bottleneck
or a causal agent-importance claim.

The protocol's broad word "recover" and its formal predictive-validity question are
not contradictory, but the former cannot replace the latter. Engineering work on
writers, caches and wrappers is enabling infrastructure only; it must not be
presented as selector research.

## Split-v2 boundary

The current inventory is fixed by protocol v1.2 lines 26--30 and journal line 15:

- train: 139 vehicle-days, 564 recordings;
- development full: 40 vehicle-days, 146 recordings;
- confirmation: 243 vehicle-days, 243 recordings;
- sealed: 20 vehicle-days, 20 recordings.

The 243 confirmation vehicle-days are not an independent-day sample in the strong
identity sense; the journal records identifier/date overlap and clustering issues.
Older "80 development samples" or independent-243-day assumptions are withdrawn.

## Three-pair mapping status

The 2026-10-17 research-log decision specifies:

1. `G_swap` paired with `P_swap - S0`;
2. search-count-matched `G_swap - G_delete` paired with
   `eta = P_swap - P_delete`;
3. `G_delete` paired with `P_delete - S0`.

The read-only crosswalk in `PREDICTIVE_VALIDITY_CROSSWALK_2026-10-22.md` finds that
the later approved A/B split substantively replaced the earlier confirmatory
structure: H--U association moved to descriptive A-line audit, while the final
four B-line parameters test fixed signed-response gain versus S0 and B*, not
headroom prediction. The delete pairings have no exact confirmatory counterpart.
This is not permission to edit the protocol; any restored formal predictive-validity
estimand would require explicit approval as a substantive amendment.

## Engineering consequence

Gate F synthetic filesystem results remain valid as infrastructure evidence, but
they do not test the scientific hypothesis. Formal Gate F remains NOT PASSED for
the previously documented aggregate unknown-write-bound gap. No pilot, DB access,
training, GPU run, confirmation access or sealed access was performed here.
