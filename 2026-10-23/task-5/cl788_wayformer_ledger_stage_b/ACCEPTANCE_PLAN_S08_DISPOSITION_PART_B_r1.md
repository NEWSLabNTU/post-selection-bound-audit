# Acceptance plan: seed 20261008 Part B (owner disposition, access_check, DELIVERY), r1

Dispatch: `DISPATCH_CL788_S08_PACKING_INVESTIGATION_20261206.md` aa4a2da6, section 2. Executor: session "CL462 接续". Written 2026-12-06 about 21:25 +0800.

Scope: the Part B tools prepared on the PC (nothing deployed). Part B runs on 142 only after the reviewer record and the owner's record exist; the reviewer record carries the access block and the RUN line. If the owner rules exclude, I report before running.

## Files under test (PC, `T5\cl788_wayformer_ledger_stage_b`)

| File | sha256 |
|---|---|
| `records/continue_s08_disposition_20261206_02.py` (controller) | e449a6352268b7b03b990569d2bad03ebf3c7106adb78559f5734115d4025d4b |
| `OWNER_S08_DISPOSITION_TEMPLATE_20261206.json` | 65ff99ccd79fc4fca3536e67d7b71a1ec980337c7b9d2857f18452b30f25d948 |
| `S08_PACKING_DISPOSITION_TEMPLATE_20261206.json` | 097bb04aa88a5f1643ca689edb032c1ebf2420396f67f43c98942253b6a69ef1 |
| `CONTINUATION_S08_DISPOSITION_TEMPLATE_20261206_02.json` | 276179681860330c9fdd46a77152dd08cb5fc91f6ed7985dc12c3fb9f7e5c8f2 |
| `records/build_s08_disposition_records_20261206_02.py` (fills the templates from the owner's words) | 479f8781fa7207e470a732085cab0c3efb94b6c777379d1170d3480e8cd05455 |
| `records/prepare_s08_disposition_deploy_20261206_02.py` (142 deploy script builder) | f144b95a4e932a4e1fbbea095879014d543c89764cf056cdcc597346896e5a6c |
| `records/CONTINUE_S07_TO_S08_CONTROLLER_20261206_02.diff` (against 07 controller 72422a07) | 3c4f83900cac8fce3c49583343ed411922abe0e72a8375ddd468cd41aefe47be |

Check scripts:

| Script | sha256 |
|---|---|
| `records/test_s08_disposition_standin_20261206_02.py` (S) | 5bddd8ed804d4d36ef9c0d8566206678790d36d87297a1b0e736f2b26bc0f8ad |
| `records/test_s08_deploy_builder_dry_20261206_02_r3.py` (D) | 731546e8754dbdc29f6010b787bf5910d9a7ceaef0635d9c05d29dfedee066f3 |

S runs the controller on a synthetic tree, with the real `packing_gate.access_gate` (9119af79), `wfledger` storage/packing, `coordinate_full02.delivery` (237d5921), the r6 helpers (af9c4aa2) and the builder's `build()` on the three real templates. D builds a DRY RUN records folder in a temporary folder and runs the deploy builder on it; everything is deleted at the end.

## Properties

| Property | Check | Must pass | Must fail (one field changed) |
|---|---|---|---|
| B1 Owner record follows `cl788-owner-packing-disposition-v1` and binds seed 20261008, packing 000eee38, investigation dfdcc552, cause_resolved false; the ruling text is taken word for word | S (records built from the real template); builder refuses any FILL_ left or unknown | S P1: settles through access_gate | S F8: owner `investigation_sha256` changed → access_gate "reviewer investigation and owner disposition do not bind this rule"; S F11: owner seed 20261007 → controller refuses |
| B2 Decision record follows `cl788-packing-disposition-v1` with the fields access_gate checks (`packing_gate.py:23`, `:31`): packing, formal, certificate, differences digests (Part A A1 values), comparison, reviewer, owner, rationale, investigation and owner_disposition path and digest | S | S P1 | S F8 (above) |
| B3 Binds the 08 formal and certificate INDEX | S | S P1 | S F9: formal INDEX changed after the configuration → bind "observed=… expected=…" |
| B4 SERIAL_AUDIT all_identical, seed 20261008, and it is the attempt's own file | S | S P1 | S F2: all_identical false → "08 serial audit does not pass"; S F3: same bytes at another path → "08 serial audit path differs" |
| B5 access_gate result settled with the owner's recorded comparison; include and exclude both handled (07 accepted include only) | S | S P1 include, S P2 exclude | S F1: configuration exclude, owner include → "configuration does not carry the owner recorded comparison" |
| B6 Writes access_check.json, S08_ADJUDICATION.json and DELIVERY.json (original `delivery`, method r7_parallel); `verify` re-checks all three | S | S P1, P2: adjudicate and verify both succeed; access_check status settled; DELIVERY seed 20261008, method r7_parallel | S F12: DELIVERY method changed after adjudicate → verify "08 final delivery differs" |
| B7 No second write | S | – | S F4: access_check exists → refused; S F5: DELIVERY exists → refused |
| B8 Stopped 08 records (S08_SCOPE.terminal 6663eba5, certificate terminal 17394690, continuation terminal c2875db1) unchanged; checked at start and after the writes | S | S P1/P2: digests before = after | S F6: S08_SCOPE.terminal changed → "bound artifact differs" |
| B9 Controller identity bound by the configuration | S | S P1 | S F10: controller_sha256 changed → "continuation source differs" |
| B10 cause_resolved equal in owner record and investigation | S | S P1 | S F7: owner cause_resolved true → refused |
| B11 A refusal writes nothing | S (every F case checks that no access_check, adjudication or DELIVERY was added) | – | all S F cases |
| B12 Deploy script: six digest-bound files into a new `continuation_20261206_02`, adjudicate then verify, `CUDA_VISIBLE_DEVICES=''`; hex payloads; ASCII; `bash -n` clean; the wrapper's DENY/RM patterns find nothing | D | D P1 (payloads decode to the built bytes), D P2 (exclude with `--exclude-reported`) | D F1: exclude without the flag → "REFUSED: owner ruled exclude"; D F2: owner.json changed after build → "payload reference differs"; D F3: existing output → FileExistsError |
| B13 No launch08, work08, GPU or child process in the 08 controller | the diff 3c4f8390 (07 launch_eight, work08, gpu_preflight, Popen removed) | read in the delivery | – |

Expected outputs of the counted runs: `records/S08_DISPOSITION_STANDIN_LOCAL_OUTPUT_01.txt` ending `STANDIN_RESULT PASS` (14 cases) and `records/S08_DEPLOY_BUILDER_DRY_LOCAL_OUTPUT_01.txt` ending `DRY_RESULT PASS` (5 cases).

## Not covered locally (stand-ins)

- The controller copy has two lines changed (ROOT, PYTHON). The r6 `ensure_source`, `install_imports`, `BUNDLE`, `run_stage_b_r6.verify_bundle` and `coordinate_full02.R7_SHA` are replaced, because the real ones bind 142 paths. These run for the first time on 142 in the real Part B run.
- Ledgers, receipts and stop records are synthetic; the real 08 files are read only on 142.

## Real run on 142 (after the reviewer and owner records; the reviewer record gives the RUN line)

1. Build the records with the builder from the owner's words and the reviewer record, then build the deploy script. If the owner ruled exclude: stop and report.
2. Send once through `ssh142.py`. Accept when: `CL788_S08_DISPOSITION_DEPLOYED` lists the six digests built on the PC; `adjudicate` rc 0 with `S08_OWNER_DISPOSITION_SETTLED`; `verify` rc 0.
3. Read back, read-only: access_check equals {status settled, comparison as ruled, decision_sha256, packing_sha256 000eee38}; DELIVERY seed 20261008, method r7_parallel; the three stop records keep their digests. Keep PC copies.
4. Any refusal: report it and rewrite nothing.
