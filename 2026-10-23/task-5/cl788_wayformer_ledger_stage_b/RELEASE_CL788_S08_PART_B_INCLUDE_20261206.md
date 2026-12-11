# CL788 seed 20261008 Part B: the owner ruled include; run Part B once, as section 3 of the reviewer record says

Tier 1 - if this is wrong, seed 08's comparison enters the Amendment 03 bounds, the paired readings and the CL807 08 CPU gate on a misrecorded ruling; recovered by: Part B writes a new folder and two new files on 142 with mode x, and a later owner record with a new controller and continuation root can supersede them before any scientific reading [C07][C09].
Action: approve [continue_s08_disposition_20261206_02.py e449a635… C01] (Part B on 142, once)
- To: the session 「CL462 接续」, through the owner. Language: English.
- Inputs: the owner's ruling [C05][C06] and its provenance [C15]; the reviewer record [C07] and its receipt [C08][C16].
- Write targets: as the access block below, which is the reviewer record's.
- Downstream use: seed 08's owner and decision records, access_check, adjudication receipt and DELIVERY; then the CL807 08 CPU gate [C14].
- Possible spend: one CPU process on 142 for a few minutes, as the reviewer record says [C09].

Written 2026-12-06 22:19. Research-core release `T5\cl635_skills_release_active`, reviewer tools v6 r3.

## 1 The owner's ruling

The owner ruled include, in the words held in `records\OWNER_RULING_S08_INCLUDE_20261206.txt` [C05][C06]. The ruling names section 3 of the reviewer record, whose section 0 recommends include with cause_resolved false and every action and its original e(a) and e6(a) retained [C10]. The file holds the owner's words and nothing else, so that the records builder can take it as the raw ruling [C12][C15].

## 2 What runs

The include branch of the reviewer record's section 3 governs [C11]:
1. Step 1's file of the owner's words exists: pass `records\OWNER_RULING_S08_INCLUDE_20261206.txt` as `--owner-ruling` to `build_s08_disposition_records_20261206_02.py` [C02][C12][C17]. Record no second copy [N03]. The other arguments are those section 3 lists [C17]. The rationale file holds the quoted text of section 3 without its bracketed tag [C13].
2. Build the deploy script with `prepare_s08_disposition_deploy_20261206_02.py` [C03] and send it once through `ssh142.py` [C04] with `--timeout 900` [C18].
3. Accept and read back as plan steps 2 and 3 say; keep PC copies [C24].
4. Any refusal: report it and rewrite nothing [C25].

The CL807 08 CPU gate starts after Part B has written 08's DELIVERY [C14].

Step 0 on receipt: the reviewer record's receipt ends in PASS and records f7fc9703… [C08][C16]; this file's receipt likewise records the digest of the bytes received [N03].

SUPERSEDED-OK OWNER_RULING_S08_INCLUDE_20261206.txt OWNER_RULING_S08_INCLUDE_20261206_PROVENANCE.txt is the reviewer's provenance note for the same ruling, not a revision of it; the ruling file holds the owner's words only.

```access
READ   | pc  | T5\cl788_wayformer_ledger_stage_b
WRITE  | pc  | T5\cl788_wayformer_ledger_stage_b\*
READ   | pc  | T5\cl471_wayformer_training\remote\ssh142.py
WRITE  | pc  | T5\cl471_wayformer_training\remote\ssh142_log\*
RUN    | pc  | T5\cl788_wayformer_ledger_stage_b\records\build_s08_disposition_records_20261206_02.py
RUN    | 142 | T5\cl788_wayformer_ledger_stage_b\records\prepare_s08_disposition_deploy_20261206_02.py   # builds on the PC the script that runs on 142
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
NOWRITE | 142 | /home/thsxw/cl464/venv310/bin/python   # the interpreter is executed, not written [C19][C20]
NOWRITE | 142 | /tmp3/thsxw_wf/cl807   # the controller writes access_check and the adjudication receipt, delivery writes DELIVERY [C21][C22][C23]
FORBID | 142 | /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261008/formal/*.npz
FORBID | 142 | /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261008/certificate_r7_a01/ledger/*.npz
```

```claims
C01 | exec | T5\cl788_wayformer_ledger_stage_b\records\continue_s08_disposition_20261206_02.py | e449a6352268b7b03b990569d2bad03ebf3c7106adb78559f5734115d4025d4b
C02 | exec | T5\cl788_wayformer_ledger_stage_b\records\build_s08_disposition_records_20261206_02.py | 479f8781fa7207e470a732085cab0c3efb94b6c777379d1170d3480e8cd05455
C03 | exec | T5\cl788_wayformer_ledger_stage_b\records\prepare_s08_disposition_deploy_20261206_02.py | f144b95a4e932a4e1fbbea095879014d543c89764cf056cdcc597346896e5a6c
C04 | exec | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C05 | sha | T5\cl788_wayformer_ledger_stage_b\records\OWNER_RULING_S08_INCLUDE_20261206.txt | 855f5929008e3ba49d0f3ebad143edc5fb59a71ab0ae50f398bf838f1d6d404f
C06 | ruling | T5\cl788_wayformer_ledger_stage_b\records\OWNER_RULING_S08_INCLUDE_20261206.txt | 1 | contains "08 纳入（include）。按 REVIEW_CL788_S08_PACKING_DISPOSITION_20261206.md 第 3 节的步骤，交「CL462 接续」跑 B 部分。"
C07 | sha | T5\cl788_wayformer_ledger_stage_b\REVIEW_CL788_S08_PACKING_DISPOSITION_20261206.md | f7fc9703b362b92da478e494d4c13fb36eb27fd11e355ee076c9e42b45238fba
C08 | line | T5\cl788_wayformer_ledger_stage_b\CLAIMS_REVIEW_CL788_S08_PACKING_DISPOSITION_20261206.txt | 2 | contains "draft sha256 after fill: f7fc9703b362b92da478e494d4c13fb36eb27fd11e355ee076c9e42b45238fba"
C09 | line | T5\cl788_wayformer_ledger_stage_b\REVIEW_CL788_S08_PACKING_DISPOSITION_20261206.md | 9 | contains "Possible spend: one CPU process on 142 for a few minutes"
C10 | line | T5\cl788_wayformer_ledger_stage_b\REVIEW_CL788_S08_PACKING_DISPOSITION_20261206.md | 15 | contains "**Include** the complete formal/certificate packing comparison for seed 20261008, with cause_resolved false"
C11 | line | T5\cl788_wayformer_ledger_stage_b\REVIEW_CL788_S08_PACKING_DISPOSITION_20261206.md | 69 | contains "If the owner rules **include**:"
C12 | line | T5\cl788_wayformer_ledger_stage_b\records\build_s08_disposition_records_20261206_02.py | 116 | contains "p.add_argument('--owner-ruling', required=True, type=Path)"
C13 | line | T5\cl788_wayformer_ledger_stage_b\REVIEW_CL788_S08_PACKING_DISPOSITION_20261206.md | 77 | contains "> Owner includes the complete formal/certificate packing comparison for seed 20261008"
C14 | line | T5\cl788_wayformer_ledger_stage_b\REVIEW_CL788_S08_PACKING_DISPOSITION_20261206.md | 81 | contains "Order: the CL807 08 CPU gate starts after Part B has written 08's DELIVERY"
C15 | sha | T5\cl788_wayformer_ledger_stage_b\records\OWNER_RULING_S08_INCLUDE_20261206_PROVENANCE.txt | c22074e2708424d3b4473caa53abcd349e27a091d89838c3d1f2f8e445fe9907
C16 | output | T5\cl788_wayformer_ledger_stage_b\CLAIMS_REVIEW_CL788_S08_PACKING_DISPOSITION_20261206.txt | regex ^RESULT: PASS$ | exactly 1
C17 | line | T5\cl788_wayformer_ledger_stage_b\REVIEW_CL788_S08_PACKING_DISPOSITION_20261206.md | 70 | contains "1. Record the owner's words verbatim in a new file under `records/`. Build the records with `build_s08_disposition_records_20261206_02.py`"
C18 | line | T5\cl788_wayformer_ledger_stage_b\REVIEW_CL788_S08_PACKING_DISPOSITION_20261206.md | 71 | contains "with `--timeout 900`"
C19 | line | T5\cl788_wayformer_ledger_stage_b\records\prepare_s08_disposition_deploy_20261206_02.py | 29 | contains "-I -B - <<'PY'"
C20 | line | T5\cl788_wayformer_ledger_stage_b\records\prepare_s08_disposition_deploy_20261206_02.py | 47 | contains "command=['/home/thsxw/cl464/venv310/bin/python','-B',str(script),mode,'--configuration-sha',CONFIGURATION_SHA]"
C21 | line | T5\cl788_wayformer_ledger_stage_b\records\continue_s08_disposition_20261206_02.py | 101 | contains "access=base.write(attempt/'access_check.json',result)"
C22 | line | T5\cl788_wayformer_ledger_stage_b\records\continue_s08_disposition_20261206_02.py | 107 | contains "receipt=base.write(HERE/'S08_ADJUDICATION.json',status)"
C23 | line | T5\cl788_wayformer_ledger_stage_b\records\coordinate_full02.py | 122 | contains "report = base.write(work/'DELIVERY.json', proof)"
C24 | line | T5\cl788_wayformer_ledger_stage_b\REVIEW_CL788_S08_PACKING_DISPOSITION_20261206.md | 72 | contains "3. Accept and read back as plan steps 2 and 3 say"
C25 | line | T5\cl788_wayformer_ledger_stage_b\REVIEW_CL788_S08_PACKING_DISPOSITION_20261206.md | 73 | contains "4. Any refusal: report it and rewrite nothing"
N03 | nocode | an instruction to the executor; not an assertion about what existing code does
```
