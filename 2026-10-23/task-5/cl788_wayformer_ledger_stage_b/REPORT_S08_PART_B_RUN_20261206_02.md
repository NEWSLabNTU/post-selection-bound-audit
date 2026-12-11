# Seed 20261008 Part B ran once on 142: the owner's include is settled, and access_check, the adjudication receipt and DELIVERY are written

Tier 1 - if this is wrong, seed 08's comparison enters the Amendment 03 bounds, the paired readings and the CL807 08 CPU gate on a misrecorded ruling; the PC keeps the built records, the raw outputs and byte copies of the three written files, so every byte on 142 can be checked against the PC build.
Action: none

Written: 2026-12-06 22:52
Session 「CL462 接续」, under the release `RELEASE_CL788_S08_PART_B_INCLUDE_20261206.md` [C01] and section 3 of the reviewer record [C03][C34]. Research-core and reviewer tools v6 r3 apply.

## Result

Part B ran once and is accepted under steps 2 and 3 of the plan [C33]. On 142 the controller settled the owner's include through access_gate, and both of its modes, adjudicate and verify, returned rc 0 [C21][C22][C23][C24]. The read-back check passes 7 of 7, and the PC keeps byte copies of the three files Part B wrote [C28][C29][C30][C31][C32]. The three stop records and SERIAL_AUDIT keep their bound digests [C41]. No GPU was used: the deploy script runs the deploy step and both controller modes with `CUDA_VISIBLE_DEVICES=''` [C20].

## Step 0 on receipt

- The release hashes to 769e84e7… [C01], and its receipt records that digest and ends in PASS [C04][C05].
- The owner's ruling file hashes to 855f5929… [C02], and the provenance note to c22074e2… [C06].
- The reviewer record hashes to f7fc9703… [C03], and its receipt records that digest and ends in PASS [C07][C08].
- The controller, the records builder, the deploy builder and the wrapper hash to the release's exec digests [C09][C10][C11][C12].

SUPERSEDED-OK OWNER_RULING_S08_INCLUDE_20261206.txt OWNER_RULING_S08_INCLUDE_20261206_PROVENANCE.txt is the reviewer's provenance note for the same ruling, not a revision of it; the ruling file holds the owner's words, unchanged.

## What ran

1. Rationale file `records/RATIONALE_S08_INCLUDE_20261206.txt` (9d0a7f95…) [C13]. It holds the quoted rationale of section 3, taken by sed from the reviewer record without the `> ` marker and without the bracketed tag [C14].
2. Records builder, with the section 3 arguments [C34], rc 0 [C15]:
   - `--comparison include`;
   - `--owner "project owner in CL462 continuation chat"`;
   - `--owner-ruling records/OWNER_RULING_S08_INCLUDE_20261206.txt` (the owner's file itself; no second copy of the words was made) [C02];
   - `--reviewer "reviewer session Wayformer packing revision review (6), REVIEW_CL788_S08_PACKING_DISPOSITION_20261206.md"`;
   - `--rationale` the file of item 1 and `--reviewer-record` the reviewer record as handed over [C03][C13];
   - `--out records/s08_disposition_records_20261206_02`.
   It built owner.json e41f56a6… [C16], decision.json 955b0788… [C17] and continuation.json 117a0634… [C18]. The investigation, the reviewer record and the controller are byte copies, dfdcc552…, f7fc9703… and e449a635… [C15][C03][C09]. The owner record carries the ruling word for word as raw_owner_ruling, with seed 20261008, packing 000eee38…, cause_resolved false and retain_all_actions_and_original_e_e6 true [C16].
3. Deploy builder, rc 0 [C19]: `records/deploy_s08_disposition_20261206_02_142.sh`, 462,245 bytes, ab7471f1… [C20]. The builder checked ASCII and the wrapper's DENY and RM patterns before it kept the file [C11]. The plan's dry test measured a 389,749-byte script [C40], and the reviewer record cites that size for the here-document [C38]. The real script is larger because the real reviewer record (35,522 bytes) replaced the short DRY RUN text, and hex doubles each byte [C20][C03]. The here-document still goes through a bash temporary file under /tmp, which the release's access block lists [C01].
4. One send through `ssh142.py` with `--timeout 900`, ssh #2203, local clock 22:45:33 to 22:46:04 [C21][C12]. `CL788_S08_DISPOSITION_DEPLOYED` lists the six digests built on the PC [C42]. `S08_OWNER_DISPOSITION_SETTLED` reports status settled, comparison include, decision 955b0788… and packing 000eee38… [C24]. Adjudicate returned rc 0, and so did verify [C22][C23].
5. Read-back, read-only, ssh #2204 at 22:46:31 by the 142 clock [C25][C26]. The script lists the new folder and hashes the six deployed files, the three written files, the three stop records and SERIAL_AUDIT; it prints the three written JSON files between markers [C25]. At that reading, `ps` showed no controller process left [C43].
6. PC check of the saved read-back, 7 of 7 PASS [C27][C28][C29]. The checks: deployed files equal the PC build [C42]; stop records and SERIAL_AUDIT unchanged [C41]; each of the three copies hashes to the line 142 printed [C28]; access_check is {status settled, comparison include, decision_sha256 955b0788…, packing_sha256 000eee38…} [C28][C30]; DELIVERY has seed 20261008 and method r7_parallel [C28][C32]. The copies are in `records/s08_disposition_142_copies_20261206_02` [C30][C31][C32].

## Files Part B wrote on 142

| Path under `/tmp3/thsxw_wf/cl788/full02_20261130_r6` | Bytes | Modified (142 clock) | sha256 |
|---|---|---|---|
| `continuation_20261206_02/` (six deployed files) | – | 22:45:34 to 22:45:35 | as built on the PC [C42] |
| `seed_20261008/certificate_r7_a01/access_check.json` | 220 | 22:45:59 | ef0e6940… [C30] |
| `continuation_20261206_02/S08_ADJUDICATION.json` | 2165 | 22:45:59 | 35eaf5a2… [C31] |
| `seed_20261008/DELIVERY.json` | 5427 | 22:46:01 | c3e934b6… [C32] |

Each written file has mode -rw-r--r-- [C26]. DELIVERY binds 16 artefacts, among them formal INDEX 23f2999d…, certificate INDEX ebf1b7ef…, compare RECEIPT 000eee38…, DIFFERENCES 9aba6833…, SERIAL_AUDIT db8a39f0… and final_checkpoint.json b8c79ed2… [C32]. Its terminal records operation owner_disposition_after_preserved_investigation_stop, comparison include and cause_resolved false [C32]. Its card field, MIG-1f985427…, is the card the formal and certificate runs used, written by the original delivery; Part B itself ran with no GPU [C32][C20].

## What was not done or read

- I opened no ledger NPZ, label, scoring output or checkpoint; the read-back printed the three small JSON files that Part B wrote [C25].
- Part B wrote nothing under `/tmp3/thsxw_wf/cl807`: the deploy script writes the new continuation folder, and the controller writes access_check, the adjudication receipt and, through the original delivery, DELIVERY [C20][C09].
- The CL807 08 CPU gate has not started [C35][C36]. Its order condition holds now: the reviewer record puts it after 08's DELIVERY [C35], and the CL807 dispatch starts it as soon as 08's disposition is done, steps 1 to 4 at once on CPU [C36][C37]. It needs a bindings file under a new name that adds 08's final checkpoint from this DELIVERY [C39].
- Seed 07's eight CPU shards keep running on 142; my local wait reading at 22:29 showed 1407 of 2915 production records and no shard exited.

## Tooling record

- Two new tools, each run once: the read-back script (31ca310b…) [C25] and the PC check script (366169d2…) [C27].
- I ran `bash -n` on the deploy script through stdin in the shell; it printed BASH_N_OK, and its output is not saved in a file [C20].
- A `grep -P` ASCII count failed on the shell locale; the deploy builder's own ASCII check stands [C11].
- No inline python check was run in this step.

## Files on the PC (under `T5\cl788_wayformer_ledger_stage_b`)

| Role | File | sha256 |
|---|---|---|
| Rationale | `records/RATIONALE_S08_INCLUDE_20261206.txt` | 9d0a7f95… [C13] |
| Builder output | `records/BUILD_S08_DISPOSITION_RECORDS_20261206_02_OUTPUT.txt` | 323f2ab2… [C15] |
| Built records | `records/s08_disposition_records_20261206_02/` | owner e41f56a6… [C16], decision 955b0788… [C17], configuration 117a0634… [C18] |
| Deploy builder output | `records/PREPARE_S08_DISPOSITION_DEPLOY_20261206_02_OUTPUT.txt` | b851a00c… [C19] |
| Deploy script | `records/deploy_s08_disposition_20261206_02_142.sh` | ab7471f1… [C20] |
| Deploy raw output | `records/DEPLOY_S08_DISPOSITION_20261206_02_142_OUTPUT.txt` | 4b477dc4… [C21] |
| Read-back script | `records/read_s08_disposition_after_20261206_02_142.sh` | 31ca310b… [C25] |
| Read-back raw output | `records/READ_S08_DISPOSITION_AFTER_20261206_02_142_OUTPUT.txt` | 2236cc48… [C26] |
| Read-back check | `records/check_s08_disposition_readback_20261206_02.py` | 366169d2… [C27] |
| Check output | `records/CHECK_S08_DISPOSITION_READBACK_20261206_02_OUTPUT_01.txt` | 2417be82… [C28] |
| Copies from 142 | `records/s08_disposition_142_copies_20261206_02/` | access_check ef0e6940… [C30], adjudication 35eaf5a2… [C31], DELIVERY c3e934b6… [C32] |

```claims
C01 | sha | cl788_wayformer_ledger_stage_b/RELEASE_CL788_S08_PART_B_INCLUDE_20261206.md | 769e84e7d5f833aa9b733fa170fc63ea3f8bb6530b66aa2270dc56a0ed9535d0
C02 | sha | cl788_wayformer_ledger_stage_b/records/OWNER_RULING_S08_INCLUDE_20261206.txt | 855f5929008e3ba49d0f3ebad143edc5fb59a71ab0ae50f398bf838f1d6d404f
C03 | sha | cl788_wayformer_ledger_stage_b/REVIEW_CL788_S08_PACKING_DISPOSITION_20261206.md | f7fc9703b362b92da478e494d4c13fb36eb27fd11e355ee076c9e42b45238fba
C04 | line | cl788_wayformer_ledger_stage_b/CLAIMS_RELEASE_CL788_S08_PART_B_INCLUDE_20261206.txt | 2 | contains "draft sha256 after fill: 769e84e7d5f833aa9b733fa170fc63ea3f8bb6530b66aa2270dc56a0ed9535d0"
C05 | output | cl788_wayformer_ledger_stage_b/CLAIMS_RELEASE_CL788_S08_PART_B_INCLUDE_20261206.txt | regex ^RESULT: PASS$ | exactly 1
C06 | sha | cl788_wayformer_ledger_stage_b/records/OWNER_RULING_S08_INCLUDE_20261206_PROVENANCE.txt | c22074e2708424d3b4473caa53abcd349e27a091d89838c3d1f2f8e445fe9907
C07 | line | cl788_wayformer_ledger_stage_b/CLAIMS_REVIEW_CL788_S08_PACKING_DISPOSITION_20261206.txt | 2 | contains "draft sha256 after fill: f7fc9703b362b92da478e494d4c13fb36eb27fd11e355ee076c9e42b45238fba"
C08 | output | cl788_wayformer_ledger_stage_b/CLAIMS_REVIEW_CL788_S08_PACKING_DISPOSITION_20261206.txt | regex ^RESULT: PASS$ | exactly 1
C09 | exec | cl788_wayformer_ledger_stage_b/records/continue_s08_disposition_20261206_02.py | e449a6352268b7b03b990569d2bad03ebf3c7106adb78559f5734115d4025d4b
C10 | exec | cl788_wayformer_ledger_stage_b/records/build_s08_disposition_records_20261206_02.py | 479f8781fa7207e470a732085cab0c3efb94b6c777379d1170d3480e8cd05455
C11 | exec | cl788_wayformer_ledger_stage_b/records/prepare_s08_disposition_deploy_20261206_02.py | f144b95a4e932a4e1fbbea095879014d543c89764cf056cdcc597346896e5a6c
C12 | exec | cl471_wayformer_training/remote/ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C13 | sha | cl788_wayformer_ledger_stage_b/records/RATIONALE_S08_INCLUDE_20261206.txt | 9d0a7f95e0b67acac22462681151f1ed58aba45e0324315f23b614ffcd2b4889
C14 | line | cl788_wayformer_ledger_stage_b/REVIEW_CL788_S08_PACKING_DISPOSITION_20261206.md | 77 | contains "> Owner includes the complete formal/certificate packing comparison for seed 20261008"
C15 | sha | cl788_wayformer_ledger_stage_b/records/BUILD_S08_DISPOSITION_RECORDS_20261206_02_OUTPUT.txt | 323f2ab28d6359da825e0e4b6d16c9a6bcfdf5ede552fbfc1d4cb2bf07a01aab
C16 | sha | cl788_wayformer_ledger_stage_b/records/s08_disposition_records_20261206_02/owner.json | e41f56a6dffebbf3778ee66c9674092f7ab5e075741116ae4be38c593006c982
C17 | sha | cl788_wayformer_ledger_stage_b/records/s08_disposition_records_20261206_02/decision.json | 955b07884435176a3f577ba1626fa5a5a58b4560ea0ca265d36ace0bc1298546
C18 | sha | cl788_wayformer_ledger_stage_b/records/s08_disposition_records_20261206_02/continuation.json | 117a0634684a19ab9c358592e9a51a2affa298b88408641b13c5ee34d2a11ffa
C19 | sha | cl788_wayformer_ledger_stage_b/records/PREPARE_S08_DISPOSITION_DEPLOY_20261206_02_OUTPUT.txt | b851a00c86ace3c4c007ad92ecc171d50b494bdc71038193745d0155ea8c56b5
C20 | exec | cl788_wayformer_ledger_stage_b/records/deploy_s08_disposition_20261206_02_142.sh | ab7471f19ec415529091d982b699d2ee89d393fb585f1d3c112062e82a567063
C21 | sha | cl788_wayformer_ledger_stage_b/records/DEPLOY_S08_DISPOSITION_20261206_02_142_OUTPUT.txt | 4b477dc4aa4f8cd28afc3f66c52185771722d19a050f1da8adc5251ec6cab0d1
C22 | output | cl788_wayformer_ledger_stage_b/records/DEPLOY_S08_DISPOSITION_20261206_02_142_OUTPUT.txt | regex ^CL788_S08_DISPOSITION_STEP \{"mode": "adjudicate", "rc": 0\}$ | exactly 1
C23 | output | cl788_wayformer_ledger_stage_b/records/DEPLOY_S08_DISPOSITION_20261206_02_142_OUTPUT.txt | regex ^CL788_S08_DISPOSITION_STEP \{"mode": "verify", "rc": 0\}$ | exactly 1
C24 | output | cl788_wayformer_ledger_stage_b/records/DEPLOY_S08_DISPOSITION_20261206_02_142_OUTPUT.txt | regex ^S08_OWNER_DISPOSITION_SETTLED .*"comparison": "include", "decision_sha256": "955b07884435176a3f577ba1626fa5a5a58b4560ea0ca265d36ace0bc1298546", "packing_sha256": "000eee38f3ac801ed740c7be57392086d0bb653a77da2dc4740c1a59a99b1e35", "status": "settled"\}\}$ | exactly 1
C25 | exec | cl788_wayformer_ledger_stage_b/records/read_s08_disposition_after_20261206_02_142.sh | 31ca310bb9bb843933f05559d8a4455c4f307048bad17ad93581583502fc0dfd
C26 | sha | cl788_wayformer_ledger_stage_b/records/READ_S08_DISPOSITION_AFTER_20261206_02_142_OUTPUT.txt | 2236cc4834c853d673c3f51ddf04653b3a4b37d32956089ea1e789484641e1e7
C27 | exec | cl788_wayformer_ledger_stage_b/records/check_s08_disposition_readback_20261206_02.py | 366169d26f43b8066f52e61feba7fb1d2860c0bd40581a931a5ada3faaf76cb9
C28 | sha | cl788_wayformer_ledger_stage_b/records/CHECK_S08_DISPOSITION_READBACK_20261206_02_OUTPUT_01.txt | 2417be82055526823e06b2d2fef8b98554afe5eb10b49ea5062608ea9e1f5161
C29 | output | cl788_wayformer_ledger_stage_b/records/CHECK_S08_DISPOSITION_READBACK_20261206_02_OUTPUT_01.txt | regex ^READBACK_RESULT PASS$ | exactly 1
C30 | sha | cl788_wayformer_ledger_stage_b/records/s08_disposition_142_copies_20261206_02/access_check.json | ef0e694064eda5d5aeefb93fffb90e1dff6b582065737166475948612467b694
C31 | sha | cl788_wayformer_ledger_stage_b/records/s08_disposition_142_copies_20261206_02/S08_ADJUDICATION.json | 35eaf5a22ca915e8710dfc9e6a85d619cb45d9cb23e984ebd45e9994ce9efd5f
C32 | sha | cl788_wayformer_ledger_stage_b/records/s08_disposition_142_copies_20261206_02/DELIVERY.json | c3e934b67efe7770ce98ce75d740edd2a9d354abded27f3e43a2df8633764fe4
C33 | sha | cl788_wayformer_ledger_stage_b/ACCEPTANCE_PLAN_S08_DISPOSITION_PART_B_r1.md | c16ef714da60de05942f0f7df38888bd445c4c06d504e8f4d3cba445e410d642
C34 | line | cl788_wayformer_ledger_stage_b/REVIEW_CL788_S08_PACKING_DISPOSITION_20261206.md | 70 | contains "1. Record the owner's words verbatim in a new file under `records/`. Build the records with `build_s08_disposition_records_20261206_02.py`"
C35 | line | cl788_wayformer_ledger_stage_b/REVIEW_CL788_S08_PACKING_DISPOSITION_20261206.md | 81 | contains "Order: the CL807 08 CPU gate starts after Part B has written 08's DELIVERY"
C36 | line | cl807_wayformer_noise_production/DISPATCH_CL807_S07_S08_GATES_20261206.md | 16 | contains "4. The 08 CPU gate starts as soon as 08's disposition is done and does not wait for 07 production"
C37 | line | cl807_wayformer_noise_production/DISPATCH_CL807_S07_S08_GATES_20261206.md | 29 | contains "Seed 08, after its disposition: steps 1 to 4 at once on CPU"
C38 | line | cl788_wayformer_ledger_stage_b/REVIEW_CL788_S08_PACKING_DISPOSITION_20261206.md | 65 | contains "Here-document: the 142 script feeds python a 389,749-byte here-document"
C39 | line | cl807_wayformer_noise_production/DISPATCH_CL807_S07_S08_GATES_20261206.md | 38 | contains "a bindings file under a new name that adds 08's final checkpoint from its delivery"
C40 | line | cl788_wayformer_ledger_stage_b/REPORT_S08_PART_B_PREPARED_20261206_02.md | 41 | contains "The script is 389,749 bytes, ASCII, passes `bash -n`"
C41 | output | cl788_wayformer_ledger_stage_b/records/CHECK_S08_DISPOSITION_READBACK_20261206_02_OUTPUT_01.txt | regex ^CHECK stop_records_and_audit_unchanged PASS  | exactly 1
C42 | output | cl788_wayformer_ledger_stage_b/records/CHECK_S08_DISPOSITION_READBACK_20261206_02_OUTPUT_01.txt | regex ^CHECK deployed_equal_built PASS  | exactly 1
C43 | line | cl788_wayformer_ledger_stage_b/records/READ_S08_DISPOSITION_AFTER_20261206_02_142_OUTPUT.txt | 41 | contains "none"
```
