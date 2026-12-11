# CL417 DESIGN implementation delta draft

Tier 1 - This local implementation is reproducible before approved real evaluation. A mistaken gate can be corrected from the retained synthetic evidence.
Action: none
Written 2026-12-01 18:19

This draft carries the implementation differences for the already confirmed amendment. The scientific inputs are amendment r5, the S3 confirmation and the frozen design. Its incorporation into the existing release dossier requires that dossier's exact paths and digests to be bound.[C01][C02][C03][C29][N01]

The target paper sentence is a descriptive statement about the registered equal-block e(J), e(H) and e(Hdel) for fixed joint-deletion fits. Direction becomes eligible under the ordered repeated-fit terminal rule. Registered sensitivity and placebo rows remain descriptive.[C03][C04][C05]

The implementation adds a receipt-verified first-pair entry, a six-step S3 trigger and independent truth-table oracle, four-support descriptive vehicle jackknife, authoritative cross-model window identity, ordered per-Q reporting, and the separately bound second-pair lifecycle. The same-arm path persists scoring and store before native-identity conversion, then consumes each reference statistic.[C04][C05][C06][C12][C13][C14][C16][C17]

Positive synthetic cases pass from raw per-window input through the normal entry. Required negatives cover arm swap, Y sign loss, remapped recording identity, missing receipts, reference error, failed sealing and unknown consumption. Nominal D5 bands retain their registered precision contract, including exact zero, type-7 quantiles and the unrounded Δ.[C04][C05][C06][C09]

Implementation cost in this dispatch is local CPU work on generated fixtures. The later WALK carries the historical store collection estimate of approximately three minutes per arm at the historical 1,688,922-action scale, labelled as an estimate from the owner's addendum. Current server time, memory, storage and contention await authorised observation.[C27][N01]

A scientific no-band J row yields precision undetermined. An unappended pair yields single-pair direction undetermined. A triggered pair waiting for lawful completion is provisional, an established unavailable pair takes its unavailable terminal, and an available repeat takes the per-Q ordered precision and sign rules. The report retains original first-pair support alongside the three common-support views.[C03][C04][C05]

The local test provider and generated data establish implementation behavior in the stated scope. Real scorer loading, native F3 provenance, registrations and current private-root evidence are distinct dossier inputs to fill before approved evaluation. Candidate binding fields are enumerated in the template.[C06][C11][N01]

```claims
C01 | sha | cl857_cl417_handoff_session_2/gate_cl844/DISPATCH_CL770_IMPLEMENTATION_CONFIRMED.md | 31b4abe69ab54d1eb5d395c2b1776f182d53ee3fe08f3d0f8126452dca5aaee2
C02 | sha | cl857_cl417_handoff_session_2/gate_cl844/RULING_AND_ADDENDUM_CL417_S3_R5_CONFIRMED.md | e292b86cfc9d9d3bbb1deb2774bf4b81895c9a4d33513c2ce8d4859b51981998
C03 | sha | cl844_cl417_design_amendment_01/AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r5.md | 2d9ffe7decfd111ba68bfd0476f7bfdda2060e9c0d1c27415ffeb4d5273d2a3d
C04 | output | cl770_cl417_eval_implementation/cl770_amendment01_impl/records/parent_acceptance_03/00.stdout.txt | regex ^STATISTICS_TERMINAL_PASS  | exactly 1
C05 | output | cl770_cl417_eval_implementation/cl770_amendment01_impl/records/parent_acceptance_03/02.stdout.txt | regex ^RELEASE_SYNTHETIC_PASS 484$ | exactly 1
C06 | output | cl770_cl417_eval_implementation/cl770_amendment01_impl/records/parent_acceptance_03/01.stdout.txt | regex ^P7_P8_PASS  | exactly 1
C07 | sha | cl770_cl417_eval_implementation/cl770_amendment01_impl/records/parent_acceptance_03/pre_run.json | 9f77b3102bcd3bec5cdc3c166f744d5b4e6bf9b5b70c759cf32cab706cd0843f
C08 | sha | cl770_cl417_eval_implementation/cl770_amendment01_impl/ACCEPTANCE_IMPLEMENTATION.md | 2245f3c5cc00a5e68a2a3c61d2d99701c589d4a836fe3bfe9a848ad29afb5c42
C09 | sha | cl770_cl417_eval_implementation/cl770_amendment01_impl/IMPLEMENTATION_LOCK_r2.json | 57cad4cc4ef4c2ed9a563d358b6b4b14387a68881c73a97ce0c9aa3ef3676294
C10 | sha | cl770_cl417_eval_implementation/cl770_amendment01_impl/IMPLEMENTATION_r2.diff | d2a61e1fab04e2341a26b5292f176fc1abdc877c6bda8ba8845d99f2408a388f
C11 | sha | cl770_cl417_eval_implementation/cl770_amendment01_impl/CANDIDATE_CONFIG_TEMPLATE_r2.json | 77d7f6ae1202842d56b8b64bb1f2a244080c871dabb8e954cbb10716d7963f07
C12 | exec | cl770_cl417_eval_implementation/cl770_amendment01_impl/amendment01/release.py | f28b152325218dfa52fba84bc3a42724ac19981e81856e2ca951a280dea85258
C13 | exec | cl770_cl417_eval_implementation/cl770_amendment01_impl/amendment01/same_arm.py | 3669b211b2248c9cf45d1f355e5c5dcbe8067bc5b42cd56ba133c3d51678d6f5
C14 | line | cl770_cl417_eval_implementation/cl770_amendment01_impl/amendment01/coordinator.py | 73 | contains "def score_after_audit"
C15 | line | cl770_cl417_eval_implementation/cl770_amendment01_impl/amendment01/same_arm.py | 200 | contains "def score_and_store"
C16 | line | cl770_cl417_eval_implementation/cl770_amendment01_impl/amendment01/same_arm.py | 293 | contains "types.FunctionType(original.__code__, namespace"
C17 | line | cl770_cl417_eval_implementation/cl770_amendment01_impl/amendment01/evidence.py | 126 | contains "def verify_pair"
C18 | line | cl770_cl417_eval_implementation/cl770_amendment01_impl/amendment01/publication.py | 27 | contains "def publish"
C19 | line | cl770_cl417_eval_implementation/cl770_amendment01_impl/amendment01/statistics.py | 94 | contains "def vehicle_jackknife"
C20 | line | cl770_cl417_eval_implementation/cl770_amendment01_impl/amendment01/terminal.py | 38 | contains "def terminal_statement"
C21 | output | cl770_cl417_eval_implementation/cl770_amendment01_impl/records/scope_audit.stdout.txt | regex ^SCOPE_AUDIT_PASS 51 47$ | exactly 1
C22 | sha | cl770_cl417_eval_implementation/cl770_amendment01_impl/records/SCOPE_AUDIT.json | 7bcb5eac5641730209d387396e8ef2c5219a06ee113067adc1834ed545b70d45
C23 | sha | cl770_cl417_eval_implementation/cl770_amendment01_impl/records/input_bindings.json | e33ba4bd30dc6387e5be22bf0c4896fee553fc4dbf2249017c8a57025a7f11af
C24 | line | cl169_seed3_posthoc_replication/cl169_store.py | 51 | contains "def collect(ES, ledger_dir, truth, L, SCORE_FRAMES, log=print)"
C25 | line | cl173_label_converter/code/cl173/convert.py | 118 | contains "if system not in SYSTEMS:"
C26 | line | cl131_post_seed2_tools/tools/cl131/scoring.py | 134 | contains "def score_ledger"
C27 | sha | cl770_cl417_eval_implementation/RULING_CL770_GATE_FOLLOWUP_20261130_ADDENDUM_01.md | 7a8964b80fd7a509d5af20e8fd60205e2c3bdd79093878b4de43f7ef8dcbc903
C28 | sha | cl770_cl417_eval_implementation/cl770_amendment01_impl/records/parent_acceptance_03/RESULTS.json | 405a61e6d3171152d89101b75eec2c5d0c56e94953bef4c01923558b121c859c
C29 | sha | cl410_rulings_1539_freeze_exposure/EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
N01 | nocode | Draft production binding checklist, limits of this local delivery, and future review sequence. These are procedures and scope statements, not claims that real execution occurred.
```
