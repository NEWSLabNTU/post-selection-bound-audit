# Predictive-validity crosswalk (read-only audit, 2026-10-22)

This note crosswalks the 2026-10-17 research-log pairings to the later frozen
protocol and statistical registration. It does not amend either source.

## Bottom line

The three original gain/headroom pairings were not carried forward as three
confirmatory parameters in the final registration. The later decision split the
work into:

- A-line OOF descriptive audit of `H`, `U`, recovery, H--U rank association,
  mechanism and cost; and
- B-line confirmation analysis of a fixed signed-response policy's gain versus
  `S0` and versus development-selected `B*` for two predictors.

Thus the B-line four-parameter family tests positive/practically relevant policy
gain, not predictive validity of oracle headroom. The only explicitly registered
H--U association is Spearman, and it is descriptive with no 0.20 pass threshold.
The registration expressly states that an incremental-prediction claim beyond
base error/density would require a separately defined and registered model.

## Source-level crosswalk

| 2026-10-17 log question | Later variable/comparison | Level and weighting | Threshold | Status after later decision | Evidence |
|---|---|---|---|---|---|
| `G_swap` vs `P_swap-S0` | Closest frozen mapping is oracle swap headroom `H_w=max(0,max_a D_w(a))` versus executable-policy gain `U_w=D_w(a_policy)` | Window definitions; aggregate window->recording->equal vehicle-day. A-line OOF | H--U Spearman has no pass threshold; `U/H` descriptive | Retained conceptually in A-line, but not as a confirmatory calibrated prediction model | Protocol v1.2 lines 110, 119--121, 140; STAT lines 55--62, 103 |
| Search-matched `G_swap-G_delete` vs `eta=P_swap-P_delete` | No exact confirmatory parameter in the final four. Mechanism decomposition became `D=R_geom+R_switch`; deletion/larger-K remained descriptive | Window mechanism accounting, then registered aggregation where reported | No registered decision threshold found | Original exact pair appears displaced/demoted, not merely renamed | Protocol v1.2 lines 103--104, 112--114; STAT lines 51, 58, 61--62 |
| `G_delete` vs `P_delete-S0` | No exact member of frozen primary candidate family `{S0,R_swap,H_cv,G_direct}`; deletion is not one of the four B-line parameters | Not defined as a final confirmatory estimand | None found | Omitted from confirmatory family / descriptive at most | Protocol v1.2 lines 103--104, 141--146 |

## Final four parameters

For each model `m` (Wayformer and AutoBot), STAT lines 76--80 define daily:

- `B_d`: S0 mean ADE;
- `D_d,0`: S0 loss minus the three-seed mean signed-response loss;
- `D_d,*`: B* loss minus the same signed-response loss;
- `theta_m,0=E[D_0]/E[B]` and `theta_m,*=E[D_*]/E[B]`.

This gives two models x two comparisons = four parameters. They are ratios of
equal-vehicle-day mean differences, not averages of day-level ratios. B* comparison
still uses the S0 denominator. The city-stratified paired studentized bootstrap and
98.75% marginal intervals target approximate 95% Bonferroni simultaneous coverage
(STAT lines 83--94). Interpretation is interval lower bound above zero or above
0.01 (STAT lines 98--102; protocol lines 143--146).

These parameters answer whether a fixed development-trained signed-response policy
improves on S0/B* on registered confirmation days, including the 1% practical
threshold. They do not contain `H` and therefore do not directly test ranking,
threshold opportunity screening, or quantitative calibration of headroom.

That does not make the four parameters wholly irrelevant to headroom. If a
positive/practically non-trivial `H` premise has itself been preregistered and
independently validated for the same model, population and condition, while the
corresponding fixed-policy gain interval has an upper bound below the registered
practical threshold, the joint evidence can support a **local counterexample**:
available oracle headroom did not translate into practically useful gain for that
specific frozen strategy and condition. A non-significant gain test is not such
evidence; failure of a lower bound to exceed zero or 0.01 does not establish low
gain. An upper-bound/equivalence-style criterion must have been registered and met.

Likewise, the B-line parameters concern the selected signed-response policy and
its comparisons with S0/B*. They cannot by themselves establish failure (or
success) of the entire preregistered strategy family. A family-level claim would
require results for all family members under an explicitly registered family-level
rule, including multiplicity and the meaning of abstention/failure. The currently
registered report-all-candidates rule is important evidence, but it is not an
automatic family-wide equivalence test.

## What "predictive validity" is currently supported

The registered evidence is limited to descriptive association/audit:

- A-line reports day-level H--U Spearman, with average ranks for ties and NA for
  constant/too-small samples (STAT lines 55--60, 103).
- Spearman is descriptive and excluded from the four-parameter family; the former
  0.20 pass line was removed (protocol lines 140--145).
- `H` and `U` share `J0`, and `U<=H`; registration warns that correlation does not
  automatically establish independent predictive validity (STAT line 61).
- `R_required=(0.01 J0)/H` is an algebraic rewrite, not independent evidence
  (protocol line 144).

Therefore the current design can describe monotone H--U association and jointly
report available headroom versus realized gain. It does not preregister a formal
headroom ranking test, an opportunity-screening rule, a calibration curve/slope,
or an incremental predictive model. The four gain parameters cannot fill that gap;
at most, when paired with separately validated positive H and a registered upper-
bound criterion, they can support the strategy/condition-specific local
counterexample described above.

## Decision chronology

The later replacement is explicit rather than an accidental notation change:

- STAT lines 46--51 record the approved A/B split and D3 decision: B-line has four
  preregistered effects; H--U association is descriptive; the old six-test Holm
  plan is replaced by four Bonferroni simultaneous intervals.
- STAT lines 60--62 restrict A-line inference and require separate registration for
  incremental predictive information beyond base error/density.
- Protocol v1.2 lines 140--146 incorporates that registration as normative detail.

## Minimal amendment options requiring user approval

If the scientific headline remains "predictive validity," the smallest rigorous
repair is not to restore all three old pairings automatically. Choose one:

1. **Narrow the claim (no new confirmatory model):** state that predictive validity
   is exploratory/descriptive, report preregistered H--U Spearman and joint H/U
   diagnostics, and keep the four B-line gain parameters as the confirmatory
   evidence for fixed-policy utility. This is the minimal operational change.
2. **Add a separate predictive-validity estimand before results:** preregister one
   vehicle-day-level estimand that conditions on the mechanical shared-baseline
   structure and selected covariates, define training/evaluation separation,
   weighting, null, effect-size threshold, missing/tie handling and multiplicity,
   then validate it synthetically. This is scientifically stronger but is a
   substantive protocol amendment and needs a new power/identifiability review.

Recommendation: use option 1 unless a confirmatory predictive-validity claim is
essential to the paper. The current data geometry and shared `J0` make an improvised
correlation threshold especially easy to overinterpret. No amendment should be
made without explicit approval.
