# CL788 seed 20261008 packing: reviewer record, disposition recommendation for the owner, and Part B approved to run once after the owner's record

Tier 1 - if this is wrong, seed 08's formal/certificate comparison is admitted to (or kept out of) the Amendment 03 bounds, the paired readings and the CL807 08 CPU gate on a misread investigation; recovered by: the two ledgers, DIFFERENCES, RECEIPT and the three stop records stay unchanged, Part B writes a new folder and two new files on 142, all with mode x, and a later owner record with a new controller and continuation root can supersede them before any scientific reading.
Action: approve [continue_s08_disposition_20261206_02.py e449a635… C01] (Part B on 142, once, after the owner's record exists)
- To: the owner (the disposition), then the session 「CL462 接续」 (Part B). Language: English.
- Inputs: the request [C05]; dispatch aa4a2da6 [C10]; the Part A delivery [C06][C07][C08]; the Part B delivery [C09].
- Write targets: this file on the PC; on 142 the new folder and the two files in the access block below.
- Downstream use: the owner's include or exclude record; Part B's access_check, adjudication receipt and DELIVERY for seed 08; then the CL807 08 CPU gate, which starts once 08's disposition is done [C68].
- Possible spend: one CPU process on 142 for a few minutes. Basis: the 07 deploy and adjudication ran from 11:10:22 [C64] to 11:10:45 [C65]; Part A, which hashed the same DIFFERENCES and INDEX files, ran from 20:55:21 [C66] to 20:56:47 [C67]. No GPU.

Written 2026-12-06 21:48. Research-core release `T5\cl635_skills_release_active`, reviewer tools v6 r3.

## 0 Recommendation to the owner

**Include** the complete formal/certificate packing comparison for seed 20261008, with cause_resolved false [C11]: every action and its original e(a) and e6(a) stay in all registered bounds and paired readings, and inclusion is not a claim that downstream readings are invariant [C12].

Reasons, each checked against the raw output (section 1):
- The coordinate maximum is 0.14423 mm [C13]. It is above the 0.1 mm investigation line and below the 1 mm hold line; the registered rule asks for investigation before freeze, not a hold [C14][C15][C16]. The investigation is complete [C17].
- 7 actions are above the line [C18], in 2 windows [C19], out of 2,563,170 actions [C20]. Each keeps the same Top-1 in both ledgers [C21][C22][C23][C24][C25][C26][C27], and the largest e(a) among them is 0.0011980 mm [C28]. Their difference lies in the non-selected modes.
- The 4 Top-1 flips [C29] are near-ties: formal margins from 7.450580596923828e-08 [C30] to 2.682209014892578e-07 [C31], each reachable under the registered rule [C32][C33]. The stored Top-1 is the first maximum in both ledgers, and the recomputed metrics equal DIFFERENCES, with no integrity failure and no mismatch [C34][C35]. One flip is an exact certificate-side tie [C36].
- A flip switches between two existing modes. The flips' e(a) lie between 118.57 mm [C37] and 377.81 mm [C38], and each matches the distance between the same two modes inside the formal ledger: 377.80129 mm against 377.80159 mm for the largest [C38][C39], 118.57555 mm against 118.57474 mm for the smallest [C37][C40].
- No flip shares an action or a window with an above-line action [C41][C42][C43].
- 08 is lighter than 07: fewer above-line actions and windows and a lower maximum, with the same number of flips and no overlap in either. 07 had 18 actions [C44] in 4 windows [C45], a maximum of 0.46781 mm [C46], 4 flips [C47] and no overlap [C48], and 07 was included [C49].
- access_gate admits include under investigate with an unresolved cause; it reserves a resolved cause for a hold [C50].

Main risk: inclusion carries the four flips' large e(a) into the paired readings. That is the registered treatment (the actions are retained with their e(a), not repaired) [C12]. What would change my mind: a flip that is unreachable or whose stored Top-1 is not the first maximum (an integrity failure under section 2.1 [C51]), an overlap between flips and above-line actions, or an identity or alignment difference between the two ledgers. Part A found none of these [C34][C41][C56][C57].

Alternative: exclude. It drops seed 08's paired comparison from Amendment 03, although the evidence points to floating-point packing differences at near-ties, which is the case in which 07 was included [C49] [N01].

The coordinator's view (include: 7 above-line actions in 2 windows, maximum 0.14423 mm, 4 reachable flips, no overlap, lighter than 07) [C05] agrees with my reading of the raw output, which I checked independently [N01].

**Owner decision needed:** include or exclude for seed 20261008, in your own words. The executor copies them word for word into owner.json [C53].

## 1 Part A gate (dispatch section 1)

| Item | Evidence | Result |
|---|---|---|
| A1 identity before rows | The reader binds RECEIPT, DIFFERENCES and both INDEX files, and checks the receipt fields, before the first row is parsed [C54]; the 142 script embeds the reader file byte for byte [C55], and #2195 ran that script [C66] | holds; the four digests equal the dispatch values [C56] |
| A2 scope and headers | Event `A2_scope_headers_window_lists` with COMPLETE and INDEX scope, equal window lists and header identity [C57] | holds |
| A3 full count | Reader counts strictly above 0.1 mm [C58]; stream totals checked against the receipt [C59]; counts in the JSON [C18][C19][C13] | holds |
| A4 above-line actions | The 7 entries list window, action, input digest, positions from both INDEX files, slot, candidate, max_xy, e(a), e6(a) and both Top-1 [C60]; CROSSINGS file [C61] | holds |
| A5 four flips | DIFFERENCES row, registered reachability, first maximum, recomputed metrics, mode separation and overlap per flip [C32][C33][C34][C35][C39][C40][C41] | holds |
| A6 nothing changes on 142 | Snapshot same and digests same at the end [C52]; reader rc 0 [C62]; #2195 rc 0 [C63] | holds |
| Acceptance plan | Digest recorded at 20:51:55 [C69], before the run at 20:55:21 [C66]; stand-in run 17/17 with every must-fail case refused [C70] | holds |
| Machine investigation | Schema, status complete [C17], seed [C71], digests, counts, crossings, flips, cause_resolved [C11], recommendation [C72], owner_status pending [C73] | complete |

## 2 Part B gate (dispatch section 2)

| Item | Evidence | Result |
|---|---|---|
| Owner record, schema `cl788-owner-packing-disposition-v1` | template [C74] binds packing 000eee38… and investigation dfdcc552…, cause_resolved false | ready |
| Decision record, schema `cl788-packing-disposition-v1` | template [C75] holds the fields access_gate checks [C76][C77] | ready |
| Controller binds the 08 INDEX files and SERIAL_AUDIT | [C78][C79][C80] | ready |
| access_gate, access_check and adjudication receipt | [C81][C82][C83] | ready |
| DELIVERY through the original delivery, r7_parallel | [C84]; the original writes DELIVERY.json [C85] with mode x [C86] | ready |
| Takes the owner's recorded value; include and exclude | [C87][C88]; the 07 controller took include and refused anything else [C89] | ready |
| No launch08 or work08; new continuation root; stop records kept | diff regenerated by me and equal to the delivered one [C90]; new folder created by mkdir, which refuses an existing folder [C91]; stop records checked before and after the writes [C92] | ready |
| A second write is refused | [C93] | ready |
| Checks | Plan digest recorded at 21:18:09 [C94]; stand-in run 14/14 [C95]; deploy dry run 5/5 [C96] | holds |

What the local stand-ins do not cover, and why that is acceptable here: the 08 controller's load path (ensure_source, install_imports, verify_bundle and the r7 bind) is the 07 controller's code with two added checks [C90][C97], and it binds the same four original files with the same digests as the 07 configuration [C98][C99]. The 07 adjudication ran through that path on 142 and settled with rc 0 [C100][C101][C102]. The 08 formal INDEX digest is the one the 07 controller verified [C103].

Files the original delivery binds: at the 08 closeout reading the seed folder held model_check.json, final_checkpoint.json and formal.gpu.json [C104], and the attempt held CERTIFICATE_RESULT.json [C105], parallel.gpu.json [C106] and audit.gpu.json [C123] (executor's reading at 19:36:28 [C107]); Part A read the formal and certificate HEADER, INDEX and COMPLETE at 20:55 [C57]. If delivery stopped after access_check and the adjudication receipt were written, a rerun would refuse [C93]; plan step 4 says to report and rewrite nothing [C108].

Here-document: the 142 script feeds python a 389,749-byte here-document [C109][C110]. Bash 5.1 [C111] writes a here-document larger than the pipe buffer to a temporary file under TMPDIR and removes it [N02]. The 07 deploy did the same [C112]. The access block lists /tmp for that file.

## 3 Part B run (after the owner's record exists)

If the owner rules **include**:
1. Record the owner's words verbatim in a new file under `records/`. Build the records with `build_s08_disposition_records_20261206_02.py` [C02], using `--comparison include`, `--owner "project owner in CL462 continuation chat"` (the 07 value [C113]), `--reviewer "reviewer session Wayformer packing revision review (6), REVIEW_CL788_S08_PACKING_DISPOSITION_20261206.md"`, `--reviewer-record` this file as handed over, and `--rationale` a file holding the text of the quoted line below, without the bracketed tag [N03].
2. Build the deploy script with `prepare_s08_disposition_deploy_20261206_02.py` [C03] and send it once through `ssh142.py` [C04] with `--timeout 900` (basis: the spend line above).
3. Accept and read back as plan steps 2 and 3 say [C114][C115]. Keep PC copies.
4. Any refusal: report it and rewrite nothing [C108].

Rationale for the decision record (include):

> Owner includes the complete formal/certificate packing comparison for seed 20261008 after the completed label-free investigation and the reviewer record. The coordinate result is investigate, below the hold line. The four Top-1 changes are reachable near-ties between existing modes and share no action or window with the above-line actions. Every action and its original e(a) and e6(a) are retained in all registered bounds and paired readings. The arithmetic cause remains unresolved; no claim of scientific invariance is made. [N03]

If the owner rules **exclude**: Part B does not run under this record. The deploy builder refuses without `--exclude-reported` [C88]. The executor reports, and I write a separate record on what an excluded DELIVERY means for the CL807 08 gate before anything runs [N01].

Order: the CL807 08 CPU gate starts after Part B has written 08's DELIVERY [C68]. Part B is one CPU process and may run while the CL807 07 shards run on 142 [N01].

## 4 Process notes

- The Part A report carries no claims block and no CLAIMS receipt [C116], while the 07 report went through the gate [C117]. Every number of it that this record uses I checked against the raw output and the JSON, so the disposition does not depend on it [N01]. Future reports on this line go through the gate.
- Header times: the Part A report says written at 21:15 [C118], and the file was last written at 21:00:40; the Part B plan says about 21:25 and was written by 21:17:46. The executor reported both and rewrote neither [C119][C120].
- Rule 10: the executor reported a one-line `python -c` read and a `py_compile` run, which left a .pyc in `records/__pycache__` [C121]. Neither touches a delivered file [N01].
- My own slip: before this record I ran one inline `python -c` to print the fields of one flip event. I replaced it with the saved scratch tools `show_s08_raw.py`, `tab_s08_events.py`, `cmp_s08_json.py` and `diff_s08_flips.py` and rederived every value from them [N01].

## 5 Reading record

Read in full: the Part A report, the Part A acceptance plan and its digest record, the reader `s08_packing_reader_20261206_01.py`, the 142 script (its reader part checked byte for byte against the reader file), the script builder, the stand-in R4 output, the raw output (its events tabulated by script), the machine investigation JSON (compared field by field with the raw events by script), the CROSSINGS file (by script); the Part B report, the 08 controller, the delivered diff (regenerated), the three templates, the records builder, the deploy builder, the Part B acceptance plan and its digest record, the stand-in test and the deploy dry test with their outputs; `packing_gate.py`; `packing.py` lines 8-24; the dispatch aa4a2da6; the 07 owner record, decision record and continuation configuration. [N01]

Read in part: `coordinate_full02.py` lines 1-40 and 95-140 (delivery and its caller); `run_full_ledger02.py` lines 1-75 (write, bind, event); the 07 investigation JSON (counts); the 08 closeout JSON (presence entries and listings); the 07 deploy output (settle line and rc); Amendment 03 r10 lines 9, 14 and 20. [N01]

Also read, as context: the executor's development outputs, which are not counted runs [C94]. The stand-in development run equals the counted run apart from temporary names and digests; dry runs r1 and r2 failed P1 on the harness's own `bash -n` call, with the builder digests unchanged [N01].

Not read: nothing on the PC that this record depends on [N01].

Not opened, by role: prediction rows other than the four flipped actions, labels, truth, scoring outputs, sealed payloads, checkpoints [N01].

```access
READ   | pc  | T5\cl788_wayformer_ledger_stage_b
WRITE  | pc  | T5\cl788_wayformer_ledger_stage_b\*
READ   | pc  | T5\cl471_wayformer_training\remote\ssh142.py
WRITE  | pc  | T5\cl471_wayformer_training\remote\ssh142_log\*
RUN    | pc  | T5\cl788_wayformer_ledger_stage_b\records\build_s08_disposition_records_20261206_02.py
RUN    | 142 | T5\cl788_wayformer_ledger_stage_b\records\prepare_s08_disposition_deploy_20261206_02.py   # builds on the PC the script that runs on 142 (its lines 25-52)
RUN    | 142 | T5\cl788_wayformer_ledger_stage_b\records\continue_s08_disposition_20261206_02.py
READ   | 142 | /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261008
READ   | 142 | /tmp3/thsxw_wf/cl788/full02_20261130_r6/bundle
READ   | 142 | /tmp3/thsxw_wf/cl788/full02_20261130_r6/bundle_r7
READ   | 142 | /tmp3/thsxw_wf/cl788/full02_20261130_r6/coordinate_full02.py
READ   | 142 | /tmp3/thsxw_wf/cl788/full02_20261130_r6/continuation_20261206_01
READ   | 142 | /home/thsxw/cl464
WRITE  | 142 | /tmp3/thsxw_wf/cl788/full02_20261130_r6/continuation_20261206_02
WRITE  | 142 | /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261008/certificate_r7_a01/access_check.json
WRITE  | 142 | /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261008/DELIVERY.json
WRITE  | 142 | /tmp   # bash here-document temporary file, created and removed by bash
NOWRITE | 142 | /home/thsxw/cl464/venv310/bin/python   # the interpreter is executed, not written [C109][C122]
NOWRITE | 142 | /tmp3/thsxw_wf/cl807   # the controller writes access_check and the adjudication receipt, delivery writes DELIVERY [C82][C83][C85]
FORBID | 142 | /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261008/formal/*.npz
FORBID | 142 | /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261008/certificate_r7_a01/ledger/*.npz
```

```claims
C01 | exec | T5\cl788_wayformer_ledger_stage_b\records\continue_s08_disposition_20261206_02.py | e449a6352268b7b03b990569d2bad03ebf3c7106adb78559f5734115d4025d4b
C02 | exec | T5\cl788_wayformer_ledger_stage_b\records\build_s08_disposition_records_20261206_02.py | 479f8781fa7207e470a732085cab0c3efb94b6c777379d1170d3480e8cd05455
C03 | exec | T5\cl788_wayformer_ledger_stage_b\records\prepare_s08_disposition_deploy_20261206_02.py | f144b95a4e932a4e1fbbea095879014d543c89764cf056cdcc597346896e5a6c
C04 | exec | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C05 | line | T5\cl788_wayformer_ledger_stage_b\records\REVIEWER_RECORD_MESSAGE_2026-12-06_S08_PART_A_DELIVERED.txt | 2 | contains "统筹看法：7 个越线动作在 2 窗、最大 0.14423 mm，4 个翻转都可达，翻转和越线不重叠，比 07 轻，建议纳入。"
C06 | sha | T5\cl788_wayformer_ledger_stage_b\REPORT_S08_PACKING_INVESTIGATION_20261206_01.md | 15a2ef64992b8eee4b56b323b044b26f5948d25b2e070a4610cd7b33ce4a4398
C07 | sha | T5\cl788_wayformer_ledger_stage_b\records\S08_PACKING_INVESTIGATION_20261206_01.json | dfdcc55274978afede858b1a4bbf8d627c05246726ad825db6bf726f141d36cb
C08 | sha | T5\cl788_wayformer_ledger_stage_b\records\S08_PACKING_INVESTIGATION_20261206_01_RAW.txt | 2a04669683890740ac324c528670438e47b8efce073d61ef20aad0e31556070e
C09 | sha | T5\cl788_wayformer_ledger_stage_b\REPORT_S08_PART_B_PREPARED_20261206_02.md | f89d091ee3f946bd28163e9b3bd34c58cd60558ecd182eca25146e15ee20ac71
C10 | sha | T5\cl788_wayformer_ledger_stage_b\DISPATCH_CL788_S08_PACKING_INVESTIGATION_20261206.md | aa4a2da6af4f3cf936f860c64c016d24a1cd5f2ffc5f1f310aa5a2c84fbaa9d5
C11 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_PACKING_INVESTIGATION_20261206_01.json | 3 | contains ""cause_resolved": false"
C12 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_PACKING_INVESTIGATION_20261206_01.json | 320 | contains "Retain every action and its existing e(a), e6(a). Inclusion is not a finding that downstream scientific readings are invariant."
C13 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_PACKING_INVESTIGATION_20261206_01.json | 229 | contains ""maximum_mm": 0.14423200863072036"
C14 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 9 | contains "above 1 mm between the two passes means the comparison does not enter scientific reading until the cause is found; above 0.1 mm requires investigation before freeze"
C15 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\packing.py | 14 | contains "if max_xy_mm > HOLD_MM:"
C16 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\packing.py | 16 | contains "if max_xy_mm > INVESTIGATE_MM:"
C17 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_PACKING_INVESTIGATION_20261206_01.json | 497 | contains ""status": "complete""
C18 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_PACKING_INVESTIGATION_20261206_01.json | 221 | contains ""coordinate_over_0_1_mm_actions": 7"
C19 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_PACKING_INVESTIGATION_20261206_01.json | 222 | contains ""coordinate_over_0_1_mm_windows": 2"
C20 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_PACKING_INVESTIGATION_20261206_01.json | 219 | contains ""actions": 2563170"
C21 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_PACKING_INVESTIGATION_20261206_01.json | 29 | contains ""top1_flip": false"
C22 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_PACKING_INVESTIGATION_20261206_01.json | 59 | contains ""top1_flip": false"
C23 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_PACKING_INVESTIGATION_20261206_01.json | 89 | contains ""top1_flip": false"
C24 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_PACKING_INVESTIGATION_20261206_01.json | 119 | contains ""top1_flip": false"
C25 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_PACKING_INVESTIGATION_20261206_01.json | 149 | contains ""top1_flip": false"
C26 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_PACKING_INVESTIGATION_20261206_01.json | 179 | contains ""top1_flip": false"
C27 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_PACKING_INVESTIGATION_20261206_01.json | 209 | contains ""top1_flip": false"
C28 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_PACKING_INVESTIGATION_20261206_01.json | 50 | contains ""e_mm": 0.0011979513270308668"
C29 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_PACKING_INVESTIGATION_20261206_01.json | 256 | contains ""top1_flip_actions": 4"
C30 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_PACKING_INVESTIGATION_20261206_01.json | 5385 | contains ""formal_margin": 7.450580596923828e-08"
C31 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_PACKING_INVESTIGATION_20261206_01.json | 3762 | contains ""formal_margin": 2.682209014892578e-07"
C32 | line | T5\cl788_wayformer_ledger_stage_b\records\s08_packing_reader_20261206_01.py | 279 | contains "if not (row["flip_reachable"] is True and rule):"
C33 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\packing.py | 22 | contains "return reference_margin <= 2 * max_probability_difference"
C34 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_PACKING_INVESTIGATION_20261206_01_RAW.txt | 19 | contains ""integrity_failures": [], "loaded_prediction_rows": 8, "metric_mismatches": []"
C35 | line | T5\cl788_wayformer_ledger_stage_b\records\s08_packing_reader_20261206_01.py | 419 | contains "if not checks[role]["stored_top1_is_first_maximum"]:"
C36 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_PACKING_INVESTIGATION_20261206_01.json | 5379 | contains ""certificate_margin": 0.0"
C37 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_PACKING_INVESTIGATION_20261206_01.json | 3760 | contains ""e_mm": 118.57554712209405"
C38 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_PACKING_INVESTIGATION_20261206_01.json | 5383 | contains ""e_mm": 377.80128968843525"
C39 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_PACKING_INVESTIGATION_20261206_01.json | 5408 | contains ""formal_selected_modes_mean_distance_mm": 377.80159209838564"
C40 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_PACKING_INVESTIGATION_20261206_01.json | 3785 | contains ""formal_selected_modes_mean_distance_mm": 118.57473533180483"
C41 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_PACKING_INVESTIGATION_20261206_01.json | 227 | contains ""flip_and_coordinate_over_actions": 0"
C42 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_PACKING_INVESTIGATION_20261206_01.json | 228 | contains ""flip_and_coordinate_over_windows": 0"
C43 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_PACKING_INVESTIGATION_20261206_01.json | 220 | contains ""common_windows_even_if_different_action": 0"
C44 | line | T5\cl788_wayformer_ledger_stage_b\records\S07_PACKING_INVESTIGATION_20261206_01.json | 406 | contains ""coordinate_over_0_1_mm_actions": 18"
C45 | line | T5\cl788_wayformer_ledger_stage_b\records\S07_PACKING_INVESTIGATION_20261206_01.json | 407 | contains ""coordinate_over_0_1_mm_windows": 4"
C46 | line | T5\cl788_wayformer_ledger_stage_b\records\S07_PACKING_INVESTIGATION_20261206_01.json | 414 | contains ""maximum_mm": 0.46781492130212987"
C47 | line | T5\cl788_wayformer_ledger_stage_b\records\S07_PACKING_INVESTIGATION_20261206_01.json | 440 | contains ""top1_flip_actions": 4"
C48 | line | T5\cl788_wayformer_ledger_stage_b\records\S07_PACKING_INVESTIGATION_20261206_01.json | 412 | contains ""flip_and_coordinate_over_actions": 0"
C49 | line | T5\cl788_wayformer_ledger_stage_b\S07_PACKING_DISPOSITION_20261206.json | 7 | contains ""comparison": "include""
C50 | line | T5\cl788_wayformer_ledger_stage_b\code\packing_gate.py | 38 | contains "if receipt['status'] == 'hold' and ruling['comparison'] == 'include' and not evidence.get('cause_resolved'):"
C51 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 14 | contains "the stored Top-1 equals the first maximum recomputed from the stored probabilities"
C52 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_PACKING_INVESTIGATION_20261206_01_RAW.txt | 20 | contains ""holds": true, "snapshot": {"added": [], "changed": [], "removed": [], "same": true}"
C53 | line | T5\cl788_wayformer_ledger_stage_b\records\build_s08_disposition_records_20261206_02.py | 128 | contains "ruling = a.owner_ruling.read_bytes().decode('utf-8').rstrip("
C54 | line | T5\cl788_wayformer_ledger_stage_b\records\s08_packing_reader_20261206_01.py | 245 | contains "emit("A1_identities_verified_before_rows", dict(identities=identities, receipt=receipt))"
C55 | line | T5\cl788_wayformer_ledger_stage_b\records\build_s08_reader_script_20261206_01.py | 142 | contains "if embedded != text:"
C56 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_PACKING_INVESTIGATION_20261206_01_RAW.txt | 3 | contains ""status": "investigate", "top1_flips": 4"
C57 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_PACKING_INVESTIGATION_20261206_01_RAW.txt | 6 | contains ""window_lists_equal": true"
C58 | line | T5\cl788_wayformer_ledger_stage_b\records\s08_packing_reader_20261206_01.py | 272 | contains "if x > LINE_MM:"
C59 | line | T5\cl788_wayformer_ledger_stage_b\records\s08_packing_reader_20261206_01.py | 284 | contains "if (count, len(flips), maximum) != (receipt["actions"], receipt["top1_flips"], receipt["max_xy_mm"]):"
C60 | line | T5\cl788_wayformer_ledger_stage_b\records\s08_packing_reader_20261206_01.py | 371 | contains "emit("A4_above_line_action", dict("
C61 | sha | T5\cl788_wayformer_ledger_stage_b\records\S08_PACKING_CROSSINGS_20261206_01.jsonl | 0521ea81fb1f4511a40e52ffa2fb395a368a6ad1954397444fd565ec13ff0e2f
C62 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_PACKING_INVESTIGATION_20261206_01_RAW.txt | 22 | contains "=== reader rc=0"
C63 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_PACKING_INVESTIGATION_20261206_01_RAW.txt | 24 | contains "[ssh_log] #2195"
C64 | line | T5\cl471_wayformer_training\remote\ssh142_log\2160_10.2.15.142\meta.json | 4 | contains ""start": "2026-12-06T11:10:22+08:00""
C65 | line | T5\cl471_wayformer_training\remote\ssh142_log\2160_10.2.15.142\meta.json | 6 | contains ""end": "2026-12-06T11:10:45+08:00""
C66 | line | T5\cl471_wayformer_training\remote\ssh142_log\2195_10.2.15.142\meta.json | 4 | contains ""start": "2026-12-06T20:55:21+08:00""
C67 | line | T5\cl471_wayformer_training\remote\ssh142_log\2195_10.2.15.142\meta.json | 6 | contains ""end": "2026-12-06T20:56:47+08:00""
C68 | line | T5\cl807_wayformer_noise_production\DISPATCH_CL807_S07_S08_GATES_20261206.md | 16 | contains "The 08 CPU gate starts as soon as 08's disposition is done"
C69 | line | T5\cl788_wayformer_ledger_stage_b\records\PLAN_DIGEST_RECORD_S08_PART_A_r1.txt | 5 | contains "recorded_at: 2026-12-06T20:51:55+08:00"
C70 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_READER_STANDIN_R4_LOCAL_OUTPUT.txt | 26 | contains "STANDIN_TOTAL 17 UNEXPECTED 0"
C71 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_PACKING_INVESTIGATION_20261206_01.json | 496 | contains ""seed": 20261008"
C72 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_PACKING_INVESTIGATION_20261206_01.json | 413 | contains ""recommendation": "include""
C73 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_PACKING_INVESTIGATION_20261206_01.json | 325 | contains ""owner_status": "pending_owner_disposition""
C74 | sha | T5\cl788_wayformer_ledger_stage_b\OWNER_S08_DISPOSITION_TEMPLATE_20261206.json | 65ff99ccd79fc4fca3536e67d7b71a1ec980337c7b9d2857f18452b30f25d948
C75 | sha | T5\cl788_wayformer_ledger_stage_b\S08_PACKING_DISPOSITION_TEMPLATE_20261206.json | 097bb04aa88a5f1643ca689edb032c1ebf2420396f67f43c98942253b6a69ef1
C76 | line | T5\cl788_wayformer_ledger_stage_b\code\packing_gate.py | 23 | contains "required = dict(schema='cl788-packing-disposition-v1', packing_sha256=packing_sha,"
C77 | line | T5\cl788_wayformer_ledger_stage_b\code\packing_gate.py | 31 | contains "evidence = json_verified(ruling['investigation']['path'], ruling['investigation']['sha256'])"
C78 | line | T5\cl788_wayformer_ledger_stage_b\records\continue_s08_disposition_20261206_02.py | 85 | contains "(attempt/'ledger/INDEX.json',cfg['certificate08_sha256'])):base.bind(p,expected)"
C79 | line | T5\cl788_wayformer_ledger_stage_b\records\continue_s08_disposition_20261206_02.py | 86 | contains "if Path(cfg['serial_audit08']['path'])!=attempt/'SERIAL_AUDIT.json':raise ValueError('08 serial audit path differs')"
C80 | line | T5\cl788_wayformer_ledger_stage_b\records\continue_s08_disposition_20261206_02.py | 88 | contains "if audit['all_identical'] is not True or audit['seed']!=SEED:raise ValueError('08 serial audit does not pass')"
C81 | line | T5\cl788_wayformer_ledger_stage_b\records\continue_s08_disposition_20261206_02.py | 97 | contains "result=access_gate(attempt/'compare/RECEIPT.json',cfg['packing_sha256'],"
C82 | line | T5\cl788_wayformer_ledger_stage_b\records\continue_s08_disposition_20261206_02.py | 101 | contains "access=base.write(attempt/'access_check.json',result)"
C83 | line | T5\cl788_wayformer_ledger_stage_b\records\continue_s08_disposition_20261206_02.py | 107 | contains "receipt=base.write(HERE/'S08_ADJUDICATION.json',status)"
C84 | line | T5\cl788_wayformer_ledger_stage_b\records\continue_s08_disposition_20261206_02.py | 108 | contains "delivery=original.delivery(EIGHT,SEED,attempt/'ledger',attempt,status,'r7_parallel')"
C85 | line | T5\cl788_wayformer_ledger_stage_b\records\coordinate_full02.py | 122 | contains "report = base.write(work/'DELIVERY.json', proof)"
C86 | line | T5\cl788_wayformer_ledger_stage_b\records\run_full_ledger02.py | 64 | contains "with Path(path).open('x', encoding='utf-8'"
C87 | line | T5\cl788_wayformer_ledger_stage_b\records\continue_s08_disposition_20261206_02.py | 91 | contains "if owner['seed']!=SEED or owner['comparison']!=cfg['comparison']:"
C88 | line | T5\cl788_wayformer_ledger_stage_b\records\prepare_s08_disposition_deploy_20261206_02.py | 76 | contains "if cfg['comparison'] == 'exclude' and not a.exclude_reported:"
C89 | line | T5\cl788_wayformer_ledger_stage_b\records\continue_s07_disposition_s08_certificate_20261206_01.py | 78 | contains "raise ValueError('owner inclusion was not settled')"
C90 | sha | T5\cl788_wayformer_ledger_stage_b\records\CONTINUE_S07_TO_S08_CONTROLLER_20261206_02.diff | 3c4f83900cac8fce3c49583343ed411922abe0e72a8375ddd468cd41aefe47be
C91 | line | T5\cl788_wayformer_ledger_stage_b\records\prepare_s08_disposition_deploy_20261206_02.py | 38 | contains "ROOT.mkdir()"
C92 | line | T5\cl788_wayformer_ledger_stage_b\records\continue_s08_disposition_20261206_02.py | 77 | contains "for ref in cfg['preserved_stops'].values():check(ref)"
C93 | line | T5\cl788_wayformer_ledger_stage_b\records\continue_s08_disposition_20261206_02.py | 96 | contains "raise ValueError('08 access_check or DELIVERY already exists: reconcile instead of writing again')"
C94 | line | T5\cl788_wayformer_ledger_stage_b\records\PLAN_DIGEST_RECORD_S08_PART_B_r1.txt | 2 | contains "recorded_at 2026-12-06 21:18:09 +0800"
C95 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_DISPOSITION_STANDIN_LOCAL_OUTPUT_01.txt | 30 | contains "STANDIN_TOTAL 14 PASS 14"
C96 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_DEPLOY_BUILDER_DRY_LOCAL_OUTPUT_01.txt | 9 | contains "DRY_TOTAL 5 PASS 5"
C97 | line | T5\cl788_wayformer_ledger_stage_b\records\continue_s08_disposition_20261206_02.py | 59 | contains "base.install_imports()"
C98 | line | T5\cl788_wayformer_ledger_stage_b\CONTINUATION_S08_DISPOSITION_TEMPLATE_20261206_02.json | 11 | contains "run_full_ledger02.py", "sha256": "af9c4aa2d19e32ee067dc50833e553f60f18f8bcfed8510a089c15e898da9b6a""
C99 | line | T5\cl788_wayformer_ledger_stage_b\CONTINUATION_S07_S08_20261206_01.json | 9 | contains "run_full_ledger02.py", "sha256": "af9c4aa2d19e32ee067dc50833e553f60f18f8bcfed8510a089c15e898da9b6a""
C100 | line | T5\cl788_wayformer_ledger_stage_b\records\S07_DISPOSITION_S08_CONTINUE_SUBMIT_20261206_01_RAW.txt | 3 | contains "S07_OWNER_DISPOSITION_SETTLED"
C101 | line | T5\cl788_wayformer_ledger_stage_b\records\S07_DISPOSITION_S08_CONTINUE_SUBMIT_20261206_01_RAW.txt | 4 | contains ""mode": "adjudicate", "rc": 0"
C102 | line | T5\cl788_wayformer_ledger_stage_b\records\S07_DISPOSITION_S08_CONTINUE_SUBMIT_20261206_01_RAW.txt | 9 | contains "[ssh_log] #2160 host=10.2.15.142 rc=0"
C103 | line | T5\cl788_wayformer_ledger_stage_b\CONTINUATION_S07_S08_20261206_01.json | 7 | contains ""formal08_sha256": "23f2999d931aea3be7bf47bd66779e51d908a7cc11ec2df4e437e9023b04a798""
C104 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_CLOSEOUT_20261206_03_JSON.txt | 1 | contains ""model_check.json""
C105 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_CLOSEOUT_20261206_03_JSON.txt | 1 | contains "certificate_r7_a01/CERTIFICATE_RESULT.json", "present": true"
C106 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_CLOSEOUT_20261206_03_JSON.txt | 1 | contains "certificate_r7_a01/parallel.gpu.json", "present": true"
C107 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_CLOSEOUT_20261206_03_RAW.txt | 2 | contains "2026-12-06T19:36:28+08:00"
C108 | line | T5\cl788_wayformer_ledger_stage_b\ACCEPTANCE_PLAN_S08_DISPOSITION_PART_B_r1.md | 58 | contains "4. Any refusal: report it and rewrite nothing."
C109 | line | T5\cl788_wayformer_ledger_stage_b\records\prepare_s08_disposition_deploy_20261206_02.py | 29 | contains "-I -B - <<'PY'"
C110 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_DEPLOY_BUILDER_DRY_LOCAL_OUTPUT_01.txt | 4 | contains ""bytes": 389749"
C111 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_PACKING_INVESTIGATION_20261206_01_RAW.txt | 1 | contains "bash 5.1.16(1)-release"
C112 | line | T5\cl788_wayformer_ledger_stage_b\records\prepare_s07_s08_continuation_deploy_20261206_01.py | 28 | contains "-I -B - <<'PY'"
C113 | line | T5\cl788_wayformer_ledger_stage_b\OWNER_S07_INCLUDE_20261206.json | 3 | contains ""owner": "project owner in CL462 continuation chat""
C114 | line | T5\cl788_wayformer_ledger_stage_b\ACCEPTANCE_PLAN_S08_DISPOSITION_PART_B_r1.md | 56 | contains "2. Send once through `ssh142.py`."
C115 | line | T5\cl788_wayformer_ledger_stage_b\ACCEPTANCE_PLAN_S08_DISPOSITION_PART_B_r1.md | 57 | contains "3. Read back, read-only:"
C116 | sha | T5\cl788_wayformer_ledger_stage_b\REPORT_S08_PACKING_INVESTIGATION_20261206_01.md | 15a2ef64992b8eee4b56b323b044b26f5948d25b2e070a4610cd7b33ce4a4398
C117 | line | T5\cl788_wayformer_ledger_stage_b\records\GATE_S07_PACKING_INVESTIGATION_20261206_01_r4_RAW.txt | 38 | contains "RESULT: PASS, digest after fill equals file on disk"
C118 | line | T5\cl788_wayformer_ledger_stage_b\REPORT_S08_PACKING_INVESTIGATION_20261206_01.md | 6 | contains "Written: 2026-12-06 21:15"
C119 | line | T5\cl788_wayformer_ledger_stage_b\REPORT_S08_PART_B_PREPARED_20261206_02.md | 60 | contains "The file was last written at 21:00:40."
C120 | line | T5\cl788_wayformer_ledger_stage_b\REPORT_S08_PART_B_PREPARED_20261206_02.md | 62 | contains "Neither file is rewritten."
C121 | line | T5\cl788_wayformer_ledger_stage_b\REPORT_S08_PART_B_PREPARED_20261206_02.md | 58 | contains "It wrote `records/__pycache__/continue_s08_disposition_20261206_02.cpython-39.pyc` at 21:10:53."
C123 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_CLOSEOUT_20261206_03_JSON.txt | 1 | contains "certificate_r7_a01/audit.gpu.json", "sha256": "b61af892a5dbb6de3a01b8c0a6873d130bf49fc528622734367cf01eb9c0eda6""
C122 | line | T5\cl788_wayformer_ledger_stage_b\records\prepare_s08_disposition_deploy_20261206_02.py | 47 | contains "command=['/home/thsxw/cl464/venv310/bin/python','-B',str(script),mode,'--configuration-sha',CONFIGURATION_SHA]"
N01 | nocode | a judgement of the reviewer's, or a statement of what the reviewer read or did, stated with its basis; no existing file records it
N02 | nocode | documented behaviour of bash 5.1 (here-documents larger than the pipe buffer use a temporary file); not a file on this PC
N03 | nocode | an instruction to the executor or a text for it to copy; not an assertion about what existing code does
```
