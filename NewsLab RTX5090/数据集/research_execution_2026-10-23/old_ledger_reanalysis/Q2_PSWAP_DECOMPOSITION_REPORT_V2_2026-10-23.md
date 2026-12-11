# Q2 P_swap same-outgoing decomposition (old dev80, V2)

Status: completed from bridged historical ledgers. No model forward was run. The 6,531-row `bridge_gate.json` is a retained result from the original Q2 run and was only re-read for provenance.

## Contract and completeness

- Population: SF 474 windows / 59 recordings; WF 459 / 58. Three historical OOF seeds: 20261006, 20261007, 20261008.
- Every active `P_swap` action has all `N-K` legal incoming losses for its selected outgoing `o_p`. The exact uniform-incoming comparator therefore uses the full candidate set, never a retained subset or Monte Carlo sample.
- Abstentions contribute zero to every quantity and remain in the denominator. Quantities are averaged across the three seeds within each window, then within recording, then equally across recordings. Action rate uses the same hierarchy.
- `U=J0-Jswap(o_p,i_p)`; `Gdel=J0-Jdel(o_p)`; `F=Jdel(o_p)-Jswap(o_p,i_p)`; `Funiform` is the exact mean of `Jdel(o_p)-Jswap(o_p,i)` over all legal `i`; `Fexcess=F-Funiform`.
- `Granddel` is the exact mean deletion gain over all K outgoing choices, but is gated by the same `P_swap` act/abstain decision. The independent `P_del` result retains its own historical gate and therefore is not a gate-matched contrast.

## Three-seed window mean, then recording equal

|model|U|Gdel chosen by P_swap|uniform-delete gain under P_swap gate|F|uniform-incoming F|F excess|P_swap action rate|independent P_del gain|P_del action rate|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|SF|-0.000365815|-0.000839068|-0.000372273|0.000473252|-0.003141861|0.003615114|0.988956|0.002423862|0.917989|
|WF|0.012841062|0.021168533|0.007186501|-0.008327471|-0.013601496|0.005274026|0.986397|0.012024016|0.995393|

For SF, the selected deletion component is slightly worse than uniform deletion under the same `P_swap` gate, and the independent `P_del` policy is positive but seed-unstable. For WF, `P_swap` selects outgoing deletions better than gate-matched uniform deletion, while its selected incoming has negative signed `F`; it nevertheless beats the still-more-negative uniform incoming comparator. `Fexcess>0` does not imply `F>0` or `U>0`.

Seed directions: SF `U` and `F` have signs `-/+/-`; selected `Gdel` is negative for all three. WF `U`, selected `Gdel`, and `Fexcess` are positive for all three, while `F` is negative for all three. Full coverage details and per-seed values are in `Q2_PSWAP_SAME_OUTGOING_REANALYSIS.json`.

## Separate oracle search-size diagnostic

For the already full-action-oracle-selected `o*`, the exact expected best signed F among a uniform subset without replacement is:

|m capped at available N-K|1|2|4|8|16|32|64|all|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|SF|-0.009449|0.010275|0.020992|0.028162|0.032002|0.033927|0.034564|0.034589|
|WF|-0.019195|0.013992|0.032073|0.044737|0.051994|0.054909|0.055583|0.055610|

Available incoming counts span 1-78 (SF) and 1-77 (WF). When `N-K<m`, all available incoming candidates are used; no window is dropped, and the two WF oracle no-op windows remain zero. This curve only quantifies search-size maximum growth. Its shape cannot distinguish noise from real structure. Moreover, `o*` was selected by the full action oracle, so this is not a complete search-budget-matched oracle. A scene-independent donor placebo remains necessary for the proposed null comparison.

The old oracle statement should therefore remain: "about 30.6% / 38.8% of the recorded selected-action oracle gain comes from the insertion step." It must not be restated as evidence that insertion has deployable value or as a contradiction of the earlier random/mean-insertion result near zero.

## Provenance

- Q2 formal CSV SHA256 `6df3d6d693df064e06406da2692eea89b32b53bda24931088e435d736df03d37`.
- Historical bridge gate SHA256 `a12f4084906a3dd039a9de6987f93c9013abd47f75e3e785769139fca4867dd5`; retained historical result 6,531/6,531, maximum Top-1 difference `7.68899917602539e-06 m`.
- H-cache source manifest SHA256 `7ee3ca5129603e8751b266d0f31c3fdfc6d22f9fe23af9910aef69b16fd9b4b5`.
- Delete ledgers: SF `9d59ff74e3bd5e7625c2678798abe9c7ddec104a180b3dce62b6ef18658a5a7e`; WF `0f1bcc2dfe9befa332ff1e1c5bc3d096aebec9fae59f80821389d5308b83ca54`.

Scope: old models, old dev80, historical OOF policies and hindsight oracle diagnostics only; not new-model, confirmation, or deployment evidence.
