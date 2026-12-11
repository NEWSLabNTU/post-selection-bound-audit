# Research-method correction and Gate F closure recommendation

## Correction issued 2026-10-22

The earlier wording in this note incorrectly promoted selector development and
"recovering a meaningful fraction" of oracle headroom to the research mainline.
That conflated a measurement/strategy instrument with the study's estimand. The
latest frozen protocol and research journal instead define the main question as:
for frozen predictors and a bounded agent-input budget, does post-hoc oracle
agent-selection headroom have predictive validity for the gains of a
preregistered, history-only strategy family? This correction does not amend the
frozen protocol or the user's research journal.

## Research question and falsifiable claims

The project is not primarily a cache-building or selector-development exercise.
It tests whether exact full-outside-swap oracle headroom `H`, computed post hoc,
predicts realized gain `U` for the preregistered history-only strategy family
under frozen predictors, fixed-K input budgets, OOF estimation and vehicle-day
weighting. `H` is not available to a deployed policy and is not a policy input.
Recovery ratio `U/H` is descriptive/secondary; it is not interchangeable with
the predictive-validity estimand.

The central falsifiable claims are:

1. `H` may or may not contain predictive information about `U`; large `H`, positive
   `U`, or a large `U/H` alone does not establish predictive validity.
2. Predictive validity is assessed under the registered OOF/vehicle-day design for
   the frozen strategy family `{S0, R_swap, H_cv, G_direct}`, not by developing an
   open-ended new selector. The exact oracle is a label/benchmark, not a candidate.
3. The registered Top-1 original-slot switch versus same-slot geometry decomposition
   and cost analysis are mechanism/feasibility analyses, not the main estimand.
4. Development evidence cannot substitute for the preregistered confirmation
   analysis; `sealed20` remains closed and is not a confirmation subset.

The current stage is still pre-pilot engineering validation. No result yet tests
these claims. The next minimum scientifically useful engineering experiment is the frozen
15-recording conversion/cache pilot, because it tests whether the registered data
representation, target counts, layer coverage and byte-rate model are executable.
It is not a training experiment and cannot establish predictive validity or
strategy-family efficacy.

The operative split-v2 inventory is: train 139 vehicle-days / 564 recordings;
development full 40 vehicle-days / 146 recordings; confirmation 243 vehicle-days /
243 recordings; and sealed 20 vehicle-days / 20 recordings. Older 80-development
or independent-243-day descriptions must not be used.

## What truly blocks that pilot

The frozen protocol requires Gate F writer/config/schema audit before observing
pilot output sizes. The writer implementation, target-mount atomic semantics,
allocation accounting and HDF5 flush/close behavior now have direct evidence.

For the pilot-stage run, the following are genuine blockers:

- a runnable configuration binding the already audited hard limits and hashes;
- an explicit pilot lifecycle saying which pilot artifacts coexist;
- a bounded location for any server-side run log not already charged to a writer;
- the frozen 15-recording layer-coverage preflight and a separate pilot execution
  authorization.

The following are not legitimate blockers for the current pilot:

- future model-training checkpoints and optimizer state;
- future full 7a/7b action/response-label stores;
- confirmation caches, which remain closed;
- unknown actual future full-data sizes, because the adapter uses enforceable
  pre-write limits rather than claiming those sizes are known.

These items must be accounted before their own future stages, but requiring their
exact byte values before a 15-recording cache pilot would create a new gate not
present in the scientific protocol.

## Recommended conservative pilot lifecycle

1. Preserve every existing ZIP, extracted DB and current artifact; delete nothing.
2. Treat bytes already present on `/mnt/disk1` as reflected in the same-time `df`
   snapshot; do not subtract them again. If any is copied or rebuilt, the copy is a
   new future component and must be charged.
3. Run one writer and one recording transaction at a time. Do not run ScenarioNet,
   Wayformer and AutoBot pilot writers concurrently.
4. Keep all frozen pilot outputs. The writer's existing global budgets and
   per-recording/file hard limits cover their payload, staging and manifests:
   ScenarioNet 0.90 TB; Wayformer 2.25 TB; AutoBot 1.10 TB.
5. Keep the permanent 4 TB reserve. At the verified snapshot, free space was
   8,647,771,299,840 bytes. Each sequential writer budget plus the 4 TB reserve is
   feasible independently; this statement is an engineering feasibility check,
   not a prediction of actual output size.
6. Put server-side control logs in one separately bounded artifact or stream them
   to the client. Do not leave an unbounded log directory. The chosen bound is an
   operational parameter, not a scientific parameter, and must be fixed before the
   pilot config is hashed.

Under this lifecycle, `nonwriter_remaining_peak_bytes` for the pilot should contain
only bounded future server allocations outside the active writer budget. Existing
ZIP/DB bytes are not re-counted; future training/checkpoint/7a/7b allocations are
not part of this run and are neither counted nor asserted to be zero.

## Minimum remaining decision

One operational choice remains: either (A) stream the pilot control log to the
client and include all persistent server metadata inside the writer hard limits,
or (B) retain a server log with an explicit byte cap. Option A is recommended
because it minimizes uncharged server state. This choice does not change the
research protocol, sampling, models, budgets or hypothesis tests.

After that choice is implemented and the config/hash bundle is regenerated, Gate F
can be re-audited for the pilot stage. Pilot execution still requires the separate
authorization already demanded by the frozen protocol.
