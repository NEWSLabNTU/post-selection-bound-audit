# Coverage recomputation decision rules — 2026-10-23

Recorded at: `2026-10-23T02:58:48Z`

Status: diagnostic interpretation agreement for this recomputation only. It is **not** a user-approved amendment to the frozen protocol. The provisional 39–44% result had already been seen, so this is not presented as a fully blind preregistration.

1. Validate each published scenario against a freshly reconstructed `NuPlanScenario` from the same logs/filter. Record the exact integer-microsecond sequence from `get_time_point(i)`, scenario identity, order, length, and real gaps. Report synthetic summary `ts` versus true relative timestamps separately; do not force them to agree.
2. Check stored ego poses using the actual converter coordinate transform, fields, and dtype. Time and identity must agree exactly. For floating-point values, use only an existing documented precision contract; if none exists, report error magnitudes and dtype without choosing a post-hoc tolerance to declare success.
3. Let `T` be the raw-timestamp-qualified reference set under the registered grid and the two requested diagnostic windows. Let `C` be members of `T` whose window is fully covered by one real scenario frame sequence. `T` is not retroactively promoted to the formal source-eligible population when source eligibility is still unresolved.
4. Report `|T|`, `|C|`, added loss, and reasons by split and recording; zero denominators are `NA`.
5. Training: report all losses before Cap500. A final post-cap ID comparison requires a complete vehicle-day and the registered exact ordering; this partial pilot cannot establish a Cap500 conclusion.
6. Development: compare source and scene retained IDs only under the same fixed max-20 rule. Merely having 20 candidates is not a pass. If formal source target eligibility is incomplete, report only the timestamp-level necessary-condition comparison as unresolved.
7. Do not introduce an arbitrary 5% or 10% threshold. If mapping is wrong, repair the mapping first. If mapping is correct but loses preregistered anchors, propose mapping repair or anchor-centered scenario validation; do not automatically change slicing or pause conversion. Complete time coverage is still not Gate C because target/object/map validity remains untested.
8. Explicitly distinguish the 20 Hz source phase from the 10 Hz scenario phase. Do not move `actual_anchor_timestamp_us` to improve coverage.
9. Scope remains the fixed 15-recording pilot, single-process low-priority read-only work. Do not modify the running conversion, budgets, DBs, existing products, or generate replacement scenarios.
