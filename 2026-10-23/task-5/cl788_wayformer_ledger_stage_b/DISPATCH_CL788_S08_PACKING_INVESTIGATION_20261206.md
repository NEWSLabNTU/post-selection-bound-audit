# CL788 seed 20261008: the registered packing investigation on 142 (reads, writes nothing there), then a reviewer record, the owner's disposition and the adjudication

Tier 1 - if this is wrong, seed 08's packing comparison is settled on an incomplete or misaligned count, and every Amendment 03 bound and paired reading for seed 08, and the CL807 08 gate, rest on that settlement; recovered by: the two ledgers, DIFFERENCES.jsonl and RECEIPT.json stay unchanged on 142, the investigation reads them without writing, and the disposition is a separate owner record that can be redone before any access consumes it.
Action: run [C01] (a reader on 142 that writes nothing there)
- To: the session 「CL462 接续」 named in the request [C04]. Language: English.
- Inputs: the request, recorded word for word [C04]; the 08 closeout reading #2180 [C02][C03]; Amendment 03 r10 [C14]; the 07 precedent [C18][C19][C20][C21][C22][C23]; packing.py and packing_gate.py [C24][C25].
- Write targets: `T5\cl788_wayformer_ledger_stage_b` on the PC and the ssh log. Nothing on 142 in this round.
- Downstream use: my reviewer record and disposition recommendation to the owner; the owner's include or exclude record; then Part B writes 08's access_check and DELIVERY; then the CL807 08 CPU gate [C40].
- Possible spend: one CPU process on 142 for a minute or two. Basis: 07's first reader, which hashed the inputs and scanned the full stream, ran from 10:35:48 [C47] to 10:36:49 [C48]; the four-flip readback ran from 10:37:48 [C49] to 10:38:00 [C50]. No GPU.

Written 2026-12-06 19:54. Research-core release `T5\cl635_skills_release_active`, reviewer tools v6 r3.

## 0 What this rests on

1. The request asks for 08's investigation arranged as 07's was: read on 142 the actions above the line and their windows, check the four flips, and hand the result to the reviewer, who writes a record and a disposition recommendation for the owner. The 08 CPU gate waits for this [C04].
2. Reading #2180 (executor's reading taken at 19:36:28 [C46], rc 0 [C51]):
   - the compare receipt has status investigate [C05], max_xy_mm 0.14423… [C06] and four Top-1 flips [C07];
   - the four-window serial audit is all identical [C08];
   - DIFFERENCES has 2,563,170 lines [C09];
   - the certificate terminal is "stopped" [C10], at 18:25:06 [C11], before access_check;
   - access_check.json is absent [C12], and so is DELIVERY.json [C13].
3. The registered rule: a difference above 1 mm keeps the comparison out of scientific reading until the cause is found; a difference above 0.1 mm requires investigation before freeze [C14]. The code applies both as strict greater-than (`packing.py:10` [C15], `packing.py:16` [C16]).
4. The handoff says that for investigate or hold the coordinate rules apply, and that differences, the reviewer investigation and an explicit owner disposition are kept. It also says the 07 include ruling applies to 07 and no further [C17].
5. The 07 precedent, in order:
   - the investigation report r4 [C18] and the machine investigation [C19];
   - the coordinator review [C20];
   - the owner record [C21];
   - the decision record [C22];
   - the adjudication receipt written through access_gate [C23].

## 1 Part A: the investigation (now)

These are properties. The executor writes the acceptance plan: one row per property, the check script with its path and digest, one case that must pass, and one single-field violation that must fail [N02]. The plan's digest is recorded before the first run. The 07 readers are a starting point [C52][C53]; the 08 reader is derived from them.

- **A1 Identity before rows.** No row of DIFFERENCES is read until four digests equal the #2180 values: RECEIPT (000eee38…), DIFFERENCES (9aba6833…), formal INDEX (23f2999d…) and certificate INDEX (ebf1b7ef…). The receipt's own formal, certificate and differences fields must name the same three digests. A script takes the full values from the closeout JSON [C02]. The bundle copies of packing.py and packing_gate.py on 142 equal the PC copies [C24][C25]. Must fail: one digest differs, and no row is read [N02].
- **A2 Scope and headers.**
  - The formal and certificate COMPLETE each name 2,915 windows and 2,563,170 actions, and the two INDEX window lists agree.
  - The HEADER fields model, cache_sha256, code_sha256, K, slots and store are equal, and the packing roles are formal and certificate. This is the identity set compare_ledgers checks (`packing.py:57` [C26]).
- **A3 Full count on the coordinate line.**
  - Every DIFFERENCES row is read once.
  - Report the number of actions with max_xy_mm strictly above 0.1, the windows they fall in with a count per window, and the maximum row or rows.
  - The stream totals (rows, flips, maximum) equal the receipt's.
  - Must fail: a stream whose maximum differs from the receipt's [N02].
- **A4 Each above-line action** is listed with:
  - its window, action identity and input digest;
  - its zero-based position in the window, taken from both INDEX files, with the same position and the same input digest in both;
  - slot and candidate index, max_xy, e(a), e6(a), and both Top-1 indices.
- **A5 The four flips.** For each flip:
  - its DIFFERENCES row;
  - the registered reachability: the formal margin is at most twice the largest probability difference (Amendment 03 section 3 [C27]; `packing.py:22` [C28]);
  - in both ledgers, the stored Top-1 equals the first maximum of the stored six probabilities (section 2.1 [C29]);
  - e(a), e6(a), max_xy, both margins and the largest probability difference, recomputed from the stored shard rows of these four actions and equal to the DIFFERENCES values;
  - in each ledger, the distance between the two selected modes;
  - any overlap of the flips with the above-line actions, and with their windows.

  Each shard's digest is checked against INDEX before its row is read. Stored trajectories have five channels (`adapter.py:47` [C30]). 07's first reader assumed two channels and ended with rc 1 [C31].
- **A6 Nothing changes on 142.** CUDA_VISIBLE_DEVICES is empty. The reader creates no file on 142. The RECEIPT and DIFFERENCES digests are the same at the end.

Part A reads about 2.4 GB once: DIFFERENCES is 1,470,211,802 bytes [C32], and there are two INDEX files of several hundred MB (the certificate INDEX is 465,054,310 bytes [C33]). It does not use the MIG. It may run while CL807 CPU-gate shards run on 142.

Deliver from Part A:
- the machine investigation in 07's schema `cl788-packing-investigation-v1` [C19], containing:
  - status complete, seed 20261008;
  - the packing, formal, certificate and differences digests;
  - counts, crossings and flips;
  - cause_resolved;
  - your recommendation;
  - owner_status pending.

  access_gate reads its status and packing digest (`packing_gate.py:33` [C34]).
- the raw SSH output;
- a report in the form of 07's [C18], giving your recommendation (include or exclude), its reason and one alternative;
- the acceptance plan and its digest record;
- the reader scripts with their digests.

Not opened: labels, truth, scoring outputs, sealed payloads, checkpoints, and any prediction row other than the four flipped actions [N01].

## 2 Part B: prepare now, run after the owner's disposition

After Part A I write a reviewer record with a disposition recommendation for the owner, and the owner's include or exclude is recorded word for word. Prepare the following now, on the PC, with nothing deployed:

- **Owner record.** It follows 07's schema `cl788-owner-packing-disposition-v1` [C21].
- **Decision record.** It follows `cl788-packing-disposition-v1` and holds the fields access_gate checks (`packing_gate.py:23` [C35]; `packing_gate.py:31` [C36]):
  - the packing, formal, certificate and differences digests;
  - comparison, reviewer, owner and rationale;
  - the investigation and owner_disposition paths and digests.
- **An 08 adjudication controller**, derived from the 07 controller's adjudicate (`continue_s07_disposition_s08_certificate_20261206_01.py:66` [C37]). It:
  - binds the 08 formal and certificate INDEX;
  - requires SERIAL_AUDIT all_identical;
  - calls access_gate and writes access_check.json and an 08 adjudication receipt;
  - writes DELIVERY.json through the original delivery with method r7_parallel (`coordinate_full02.py:105` [C38]).

  It leaves out the 07 controller's launch08 and work08 parts, keeps the stopped 08 terminal records unchanged, and writes into a new continuation root.
- **Exclude.** The 07 controller accepted include and no other value (`continue_s07_disposition_s08_certificate_20261206_01.py:78` [C39]). Write the 08 controller to take the owner's recorded value. If the owner rules exclude, report before running.
- **With Part A's delivery**, send the controller, its configuration template, its diff against the 07 controller, and Part B's acceptance plan.

Part B runs once my reviewer record and the owner's record exist. My record will carry Part B's access block (its writes on 142) and its RUN line [N03].

## 3 Order with CL807 (dispatch 46d78c38)

- The CL807 08 CPU gate starts after Part B has written 08's DELIVERY. That dispatch starts the gate once 08's disposition is done [C40], and takes 08's formal ledger "from 08's delivery after its disposition" [C41].
- That dispatch's section 5 says "MIG free" means after the 08 serial audit, compare and access_check.
  - The 08 certificate parent ended as "stopped" at 18:25:06, before access_check [C10][C11].
  - The access_check still to come is written by Part B on CPU: access_gate reads JSON records and hashes DIFFERENCES (`packing_gate.py:8` [C42]).
  - So "MIG free" in that section is reached when bound_certificates finds no live certificate or serial launch (`cl807_gpu_admission.py:31` [C43]) and no process of another job is on the MIG.
  - At #2180 the 08 certificate launch was not alive [C44], and the MIG showed 1 MiB in use [C45]. Both are executor's readings taken at 19:36:28 [C46].
  - The 07 zero-amplitude R/V does not wait for Part A or Part B [N03].

## 4 Stop items

- An identity in A1 or A2 differs.
- A flip is unreachable, or a stored Top-1 is not the first maximum. Either is an integrity failure under section 2.1 [C29]: report it without a recommendation.
- Any step of Part A would write on 142.

```access
READ   | pc  | T5\cl788_wayformer_ledger_stage_b
WRITE  | pc  | T5\cl788_wayformer_ledger_stage_b\*
READ   | pc  | T5\cl471_wayformer_training\cl787_stage_a
READ   | pc  | T5\cl779_wayformer_amendment_03_packing
READ   | pc  | T5\cl807_wayformer_noise_production
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\cl471_wayformer_training\remote\ssh142.py
WRITE  | pc  | T5\cl471_wayformer_training\remote\ssh142_log\*
READ   | 142 | /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261008
READ   | 142 | /tmp3/thsxw_wf/cl788/full02_20261130_r6/bundle
READ   | 142 | /tmp3/thsxw_wf/cl788/full02_20261130_r6/continuation_20261206_01
READ   | 142 | /home/thsxw/cl464
NOWRITE | 142 | /tmp3/thsxw_wf/cl788
NOWRITE | 142 | /tmp3/thsxw_wf/cl807
```

```claims
C01 | exec | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C02 | sha | T5\cl788_wayformer_ledger_stage_b\records\S08_CLOSEOUT_20261206_03_JSON.txt | 576728200d5b340b31fed620a25ae5c64de275302b54c9cc9ef004895a17eb48
C03 | sha | T5\cl788_wayformer_ledger_stage_b\records\S08_CLOSEOUT_20261206_03_RAW.txt | dc0384577347d57711190fce642afa01768ad89b15a0cb6306cd739b5266ab6c
C04 | line | T5\cl788_wayformer_ledger_stage_b\records\REVIEWER_RECORD_MESSAGE_2026-12-06_S08_INVESTIGATION.txt | 2 | contains "请像 07 那样安排 08 的调查：在 142 上只读数出越线动作和所在的窗，核那 4 个翻转，交审查方记录和处置建议给负责人。08 的 CPU 门要等这一步。"
C05 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_CLOSEOUT_20261206_03_JSON.txt | 1 | contains ""status": "investigate""
C06 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_CLOSEOUT_20261206_03_JSON.txt | 1 | contains ""max_xy_mm": 0.14423200863072036"
C07 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_CLOSEOUT_20261206_03_JSON.txt | 1 | contains ""top1_flips": 4"
C08 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_CLOSEOUT_20261206_03_JSON.txt | 1 | contains ""all_identical": true"
C09 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_CLOSEOUT_20261206_03_JSON.txt | 1 | contains ""lines": 2563170"
C10 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_CLOSEOUT_20261206_03_JSON.txt | 1 | contains ""reason": "RuntimeError: comparison requires the registered investigation before access_check""
C11 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_CLOSEOUT_20261206_03_JSON.txt | 1 | contains ""time": "2026-12-06T18:25:06.882+08:00""
C12 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_CLOSEOUT_20261206_03_JSON.txt | 1 | contains "certificate_r7_a01/access_check.json", "present": false"
C13 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_CLOSEOUT_20261206_03_JSON.txt | 1 | contains "seed_20261008/DELIVERY.json", "present": false"
C14 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 9 | contains "above 0.1 mm requires investigation before freeze"
C15 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\packing.py | 10 | contains "INVESTIGATE_MM, HOLD_MM = 0.1, 1.0"
C16 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\packing.py | 16 | contains "if max_xy_mm > INVESTIGATE_MM:"
C17 | line | T5\cl788_wayformer_ledger_stage_b\HANDOFF_CL462_CONTINUATION_20261206.md | 17 | contains "The 07 include ruling applies to 07 only"
C18 | sha | T5\cl788_wayformer_ledger_stage_b\REPORT_S07_PACKING_INVESTIGATION_20261206_01_r4.md | c8da60702c35e7c3216662aad712e9c3de10b6e43fd2124e076ca6dcd75ec2fd
C19 | sha | T5\cl788_wayformer_ledger_stage_b\records\S07_PACKING_INVESTIGATION_20261206_01.json | 8cc396e6f7c33841bb021770c41b36735c52931dfbc691a0648a7c790b9cec29
C20 | sha | T5\cl788_wayformer_ledger_stage_b\COORDINATOR_REVIEW_S07_PACKING_20261206.md | d80444bf702693fb5882bbdb342af84605bd1fadc0360f9197e5077838f21d66
C21 | sha | T5\cl788_wayformer_ledger_stage_b\OWNER_S07_INCLUDE_20261206.json | f0f50c678826d7b5e284dc427b8849c5d58ed39505f4e8166095d46598bba536
C22 | sha | T5\cl788_wayformer_ledger_stage_b\S07_PACKING_DISPOSITION_20261206.json | 1334c120e5356edc8d43d93abaf733245e08fde4dc168aca96c190004f130644
C23 | sha | T5\cl788_wayformer_ledger_stage_b\records\S07_ADJUDICATION_20261206.json | 6a664569cf8705a4303a3f35cdd21460febceba751cf7d40e636706da33bb23f
C24 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\packing.py | 6be592d34b77bff88a830bab083bd6aec306feef8326541aceba4dbe92c58457
C25 | sha | T5\cl788_wayformer_ledger_stage_b\code\packing_gate.py | 9119af799c85100e1df7f6c95dbbefdf98fdfa5f6047986f6a6c51cceda10b45
C26 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\packing.py | 57 | contains "common = ('model', 'cache_sha256', 'code_sha256', 'K', 'slots', 'store')"
C27 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 20 | contains "A change for which the reference margin exceeds twice that largest difference cannot arise from consistent data"
C28 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\packing.py | 22 | contains "return reference_margin <= 2 * max_probability_difference"
C29 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 14 | contains "the stored Top-1 equals the first maximum recomputed from the stored probabilities"
C30 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\adapter.py | 47 | contains "trajectory.shape != (count, MODES, FUTURE, 5)"
C31 | line | T5\cl788_wayformer_ledger_stage_b\REPORT_S07_PACKING_INVESTIGATION_20261206_01_r4.md | 134 | contains "returned rc=1 because my reader incorrectly assumed the stored trajectory had two channels"
C32 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_CLOSEOUT_20261206_03_JSON.txt | 1 | contains ""bytes": 1470211802"
C33 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_CLOSEOUT_20261206_03_JSON.txt | 1 | contains ""bytes": 465054310"
C34 | line | T5\cl788_wayformer_ledger_stage_b\code\packing_gate.py | 33 | contains "if (evidence.get('status') != 'complete' or evidence.get('packing_sha256') != packing_sha"
C35 | line | T5\cl788_wayformer_ledger_stage_b\code\packing_gate.py | 23 | contains "required = dict(schema='cl788-packing-disposition-v1', packing_sha256=packing_sha,"
C36 | line | T5\cl788_wayformer_ledger_stage_b\code\packing_gate.py | 31 | contains "evidence = json_verified(ruling['investigation']['path'], ruling['investigation']['sha256'])"
C37 | line | T5\cl788_wayformer_ledger_stage_b\records\continue_s07_disposition_s08_certificate_20261206_01.py | 66 | contains "def adjudicate(cfg,original,base):"
C38 | line | T5\cl788_wayformer_ledger_stage_b\records\coordinate_full02.py | 105 | contains "def delivery(work, seed, certificate, action_root, terminal, method):"
C39 | line | T5\cl788_wayformer_ledger_stage_b\records\continue_s07_disposition_s08_certificate_20261206_01.py | 78 | contains "raise ValueError('owner inclusion was not settled')"
C40 | line | T5\cl807_wayformer_noise_production\DISPATCH_CL807_S07_S08_GATES_20261206.md | 16 | contains "The 08 CPU gate starts as soon as 08's disposition is done and does not wait for 07 production"
C41 | line | T5\cl807_wayformer_noise_production\DISPATCH_CL807_S07_S08_GATES_20261206.md | 39 | contains "from 08's delivery after its disposition"
C42 | line | T5\cl788_wayformer_ledger_stage_b\code\packing_gate.py | 8 | contains "def access_gate(packing_path, packing_sha, formal_sha, certificate_sha, decision=None):"
C43 | line | T5\cl807_wayformer_noise_production\code\cl807_gpu_admission.py | 31 | contains "def bound_certificates():"
C44 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_CLOSEOUT_20261206_03_JSON.txt | 1 | contains "{"alive": false, "path": "/tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261008/certificate_r7_a01/launch.json""
C45 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_CLOSEOUT_20261206_03_RAW.txt | 28 | contains "1MiB / 40443MiB"
C46 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_CLOSEOUT_20261206_03_RAW.txt | 2 | contains "2026-12-06T19:36:28+08:00"
C47 | line | T5\cl471_wayformer_training\remote\ssh142_log\2157_10.2.15.142\meta.json | 4 | contains ""start": "2026-12-06T10:35:48+08:00""
C48 | line | T5\cl471_wayformer_training\remote\ssh142_log\2157_10.2.15.142\meta.json | 6 | contains ""end": "2026-12-06T10:36:49+08:00""
C49 | line | T5\cl471_wayformer_training\remote\ssh142_log\2158_10.2.15.142\meta.json | 4 | contains ""start": "2026-12-06T10:37:48+08:00""
C50 | line | T5\cl471_wayformer_training\remote\ssh142_log\2158_10.2.15.142\meta.json | 6 | contains ""end": "2026-12-06T10:38:00+08:00""
C51 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_CLOSEOUT_20261206_03_RAW.txt | 47 | contains "[ssh_log] #2180 host=10.2.15.142 rc=0"
C52 | sha | T5\cl788_wayformer_ledger_stage_b\records\investigate_s07_packing_20261206_01_142.sh | bd33dc0992b7ae6c25a30001b7cbbb102d991934c8870269291b5bdc2df321a6
C53 | sha | T5\cl788_wayformer_ledger_stage_b\records\read_s07_four_flips_20261206_02_142.sh | 50399ccb9690e0d3b9bf6a32a25b65feb142924757dc4aed310429d1dd6c61e1
N01 | nocode | a requirement on the executor or a statement of what the reading covers, not an assertion about what existing code does
N02 | nonacceptance | names must-fail cases the executor writes into its own acceptance plan; the cases themselves are in that plan, not here
N03 | nocode | a judgement or a forward reference of the reviewer's, stated with its basis; no existing file records it
```
