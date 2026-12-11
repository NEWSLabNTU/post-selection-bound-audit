# Seed 20261008 Part B prepared on the PC (owner disposition → access_check, adjudication receipt, DELIVERY); nothing deployed

Session 「CL462 接续」, for dispatch `DISPATCH_CL788_S08_PACKING_INVESTIGATION_20261206.md` (aa4a2da6…) section 2. Goes with the Part A report `REPORT_S08_PACKING_INVESTIGATION_20261206_01.md` (15a2ef64…). Nothing of Part B was sent to 142.

**Result.** The 08 controller, the three templates, the records builder and the deploy-script builder are ready, along with the diff against the 07 controller and the acceptance plan. The controller takes the owner's recorded comparison, include or exclude. Under the plan, both pass on a local stand-in tree (14/14 cases), and so does the deploy-script dry test (5/5). Part B runs only after your reviewer record (with its access block and RUN line) and the owner's record exist. If the owner rules exclude, the deploy builder refuses until I have reported (`--exclude-reported`).

## Files (all under `T5\cl788_wayformer_ledger_stage_b`)

| Role | File | sha256 |
|---|---|---|
| 08 controller (derived from the 07 adjudicate, `continue_s07_disposition_s08_certificate_20261206_01.py:66`) | `records/continue_s08_disposition_20261206_02.py` | e449a6352268b7b03b990569d2bad03ebf3c7106adb78559f5734115d4025d4b |
| Diff against the 07 controller (72422a07) | `records/CONTINUE_S07_TO_S08_CONTROLLER_20261206_02.diff` | 3c4f83900cac8fce3c49583343ed411922abe0e72a8375ddd468cd41aefe47be |
| Owner record template (`cl788-owner-packing-disposition-v1`) | `OWNER_S08_DISPOSITION_TEMPLATE_20261206.json` | 65ff99ccd79fc4fca3536e67d7b71a1ec980337c7b9d2857f18452b30f25d948 |
| Decision record template (`cl788-packing-disposition-v1`) | `S08_PACKING_DISPOSITION_TEMPLATE_20261206.json` | 097bb04aa88a5f1643ca689edb032c1ebf2420396f67f43c98942253b6a69ef1 |
| Configuration template (`cl788-s08-disposition-continuation-v1`) | `CONTINUATION_S08_DISPOSITION_TEMPLATE_20261206_02.json` | 276179681860330c9fdd46a77152dd08cb5fc91f6ed7985dc12c3fb9f7e5c8f2 |
| Records builder (fills FILL_ values from the owner's words and the reviewer record) | `records/build_s08_disposition_records_20261206_02.py` | 479f8781fa7207e470a732085cab0c3efb94b6c777379d1170d3480e8cd05455 |
| Deploy-script builder (derived from `prepare_s07_s08_continuation_deploy_20261206_01.py`) | `records/prepare_s08_disposition_deploy_20261206_02.py` | f144b95a4e932a4e1fbbea095879014d543c89764cf056cdcc597346896e5a6c |
| Acceptance plan | `ACCEPTANCE_PLAN_S08_DISPOSITION_PART_B_r1.md` | c16ef714da60de05942f0f7df38888bd445c4c06d504e8f4d3cba445e410d642 |
| Plan digest record (21:18:09, before the counted runs) | `records/PLAN_DIGEST_RECORD_S08_PART_B_r1.txt` | 07e586ae8901a2a4671c94e0e30ab44f3fdfd1e6dd78e83f75de45d46df93b8a |
| Stand-in check (counted run) | `records/S08_DISPOSITION_STANDIN_LOCAL_OUTPUT_01.txt` | 6ccf52ffa24e150af81b52a589a3d09773ee4e9c1403bd317667f78d6752e3f5 |
| Deploy dry check (counted run) | `records/S08_DEPLOY_BUILDER_DRY_LOCAL_OUTPUT_01.txt` | d66b434ddc7103ec6443aa4792148456ef459e8332d7659cf576d1f718d46f6a |

## What the 08 controller does, and how it differs from 07

- It binds the 08 formal INDEX (23f2999d…) and the certificate INDEX (ebf1b7ef…).
- It requires SERIAL_AUDIT all_identical for seed 20261008. The audit is bound by digest (db8a39f0…), and its path must be the attempt's own file.
- It calls `access_gate` with the decision record and requires settled with the configuration's comparison. The configuration's comparison must equal the owner record's. The investigation's cause_resolved must equal the owner record's.
- It writes `seed_20261008/certificate_r7_a01/access_check.json`, `continuation_20261206_02/S08_ADJUDICATION.json` and `seed_20261008/DELIVERY.json`, the last through the original `coordinate_full02.delivery` with method r7_parallel. `verify` re-checks all three, read-only.
- It refuses if 08 access_check or DELIVERY already exists.
- The three stop records are bound by digest and checked at start and after the writes: S08_SCOPE.terminal 6663eba5…, certificate terminal 17394690…, continuation terminal c2875db1….
- Removed from the 07 controller: launch_eight, work08, gpu_preflight, the subprocess/Popen child and the 07 include-only check (07 line 78). The 08 controller starts no process and uses no GPU. The deploy script sets `CUDA_VISIBLE_DEVICES=''`.
- The investigation payload is the Part A JSON byte for byte (dfdcc552…). Its cause_resolved is false, so the owner template carries false. An owner ruling that says otherwise would mean a report, not an edit.

## Checks (plan rows B1–B13)

- **Stand-in** (`records/test_s08_disposition_standin_20261206_02.py` 5bddd8ed…), 14/14 PASS.
  - It runs the controller on a synthetic tree in a child process, with real code for `access_gate`, wfledger, the original `delivery`, the r6 helpers and the records builder on the real templates.
  - P1 include and P2 exclude both settle: adjudicate and verify succeed, DELIVERY records method r7_parallel, and the stop records are unchanged.
  - F1–F12 each change one field and are refused with the expected message, and none writes anything: comparison differs, audit not identical, audit at another path, access_check exists, DELIVERY exists, stop record changed, cause_resolved differs, owner investigation digest differs, formal INDEX changed, controller digest differs, owner seed 20261007, DELIVERY changed before verify.
- **Deploy dry test** (`records/test_s08_deploy_builder_dry_20261206_02_r3.py` 731546e8…), 5/5 PASS.
  - The script is 389,749 bytes, ASCII, passes `bash -n`, and the wrapper's own DENY/RM patterns find nothing in it.
  - The six hex payloads decode to the built bytes.
  - Refused as expected: exclude without the flag, owner.json changed after the build, an existing output file. Exclude with the flag builds.
  - Everything was written in a temporary folder and removed; the records used text marked DRY RUN.
- **Stand-ins, not covered locally.** The controller copy has two lines changed (ROOT, PYTHON). The r6 `ensure_source`/`install_imports`/`BUNDLE`, `run_stage_b_r6.verify_bundle` and `coordinate_full02.R7_SHA` are replaced, because they bind 142 paths. Their first real execution is the Part B run on 142.

## Tooling record

- **Payload encoding.** Payloads are hex, not base64 as in 07. Base64 text can contain a word the ssh142 wrapper refuses (for example `+su/`); hex cannot.
- **Development runs before the plan, all kept:**
  - stand-in `records/S08_DISPOSITION_STANDIN_DEV_01_OUTPUT.txt` (f50a17da…, 14/14);
  - dry test r1 `test_s08_deploy_builder_dry_20261206_02.py` (cc835569…, output `_DEV_01` c7472a66…): P1 failed on the harness's own `bash -n` call;
  - r2 (f9ae0c86…, output `_DEV_02` 3627ae09…): printed each condition and showed that the `bash` on Python's PATH is not Git bash and cannot open a `C:` path;
  - r3: reads the script on stdin, 5/5.
  - The module under test, the cases and the expected values did not change.
- **Discipline slips (rule 10, own checks run inline instead of as scripts):**
  1. A one-line `python -c` read of `PRODUCTION_BINDINGS_CL788.json` to find `PYTHONHASHSEED`. It was replaced by the script `cl807_wayformer_noise_production/records/show_required_env_s06_s07_local.py`, whose output is saved.
  2. `python -m py_compile` on the 08 controller draft (e449a635…). It wrote `records/__pycache__/continue_s08_disposition_20261206_02.cpython-39.pyc` at 21:10:53. I left that file in place; it is not part of any delivery.
- **Wrong header times in my own records.**
  - The Part A report's header says "Written: 2026-12-06 21:15". The file was last written at 21:00:40.
  - This plan's header says "about 21:25". It was written by 21:17:46, and its digest was recorded at 21:18:09.
  - Neither file is rewritten.

## Order

The CL807 08 CPU gate starts only after Part B writes 08's DELIVERY. Under the dispatch's section 3, the 07 zero-amplitude R/V does not wait for Part B.
