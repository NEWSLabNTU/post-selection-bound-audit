# CL807 seed 20261007: signed release r2, approval record and production start (acceptance plan)

Tier 2 - if wrong, seed 07 production starts from a release that differs from the signed candidate, with an approval record that misstates the owner's words, or before the three controls; the signed candidate and its staged code are not changed, the approved release and approval record are new files, and the start script refuses when any digest, the MIG, the MTR binding or an existing destination differs.
Action: none (this plan records checks; the start runs under the owner's signature)
Written 2026-12-07 13:56 (clock read 13:55:22), session 「CL462 接续」 (executor). Basis: the owner's signature [C01] on candidate r2 [C02], gate record [C03]; seed 06's forms [C04][C05].

Scope: the approval record and approved release (seed 06's form), the 07 start script derived from seed 06's by counted replacements, one upload of the two new files into the r2 folder, and, after the 08 chain exits and the three controls of supplement 01 have run under their own plan [C06], the production start and its first readings. Not in scope: the continuation file. It is built from seed 06's form [C07] when a stop needs it, after the parent has written MTR_BASELINE.json, under ruling 4 and the owner's added sentence, with no separate request [C01].

## 0 Run order

1. G1 `prepare_s07_approved_release_r2.py` [C08]: approval record, approved release, upload batch. A rerun must refuse.
2. G2 `derive_s07_production_start_r2.py` [C09] with the two new digests: `records/start_s07_production_r2_142.sh`; `bash -n`.
3. G3 diff of the start script against seed 06's, to `records/DIFF_START_S06_TO_S07_PRODUCTION.txt`.
4. G4 one sftp upload of the two new files (df first; at least 1 TB free on /tmp3).
5. At the 08 exit: the 08 receipts read [C10]; then the three controls in order, each with its read-back and checks [C06].
6. L1 the start script through ssh142, foreground: digests OK, preflight pass, submission receipt.
7. L2 a read-only status reading about 5 minutes later, then every 15 minutes.

## 1 Property rows

| Row | Property | Check | Pass / must fail |
| --- | --- | --- | --- |
| A1 | The approved release equals candidate r2 except status approved, approval_record and approval_record_sha256 | G1 compares the keys; the candidate must already be in canonical form | three keys / any other difference stops G1 |
| A2 | The entry's own validate_release accepts the approved release for execution and refuses the candidate | G1 calls it from the r2 entry | approved passes / **must fail**: candidate refused with "separate production approval is required" |
| A3 | The approval record carries the owner's message byte for byte from the signing archive, the added sentence, and names the candidate, the gate record and the r2 wrapper | G1 copies between the archive markers; it stops unless the message names both digests and holds the added sentence once | as built / missing marker, digest or sentence stops G1 |
| L1 | The start script is seed 06's except the listed replacements, and nothing of seed 06 remains | G2 counts each replacement and lists leftover 06 tokens; G3 diff | counts as listed, no leftovers / any count off stops G2 |
| L2 | The start refuses on any wrong digest, an occupied MIG, a changed MTR process, an existing destination or another production parent | seed 06's checks, kept byte for byte [C05] | preflight pass / any refusal: report, no retry |
| L3 | Order: production starts after the 08 chain exit and the three controls, never while a control holds the MIG | the controls run in the foreground; L1 follows the third control's exit | as ordered |

## 2 Coverage boundary

- The approved release is checked against the entry's validate_release on the PC; the entry's 142-side checks (approval record under the task root, its digest, the volume, the disk guard) run at the parent start.
- The start script's preflight and submission run once, at L1; there is no rehearsal of the start.

## 3 Stops

- G1 or G2 refusing, an upload error or a preflight refusal: report, no retry, no edits to the candidate or its staged code.
- A control failing its own checks is handled under supplement 01 and does not hold production [C11].

```claims
C01 | sha | cl807_wayformer_noise_production/records/OWNER_SIGNATURE_S07_RELEASE_R2_20261207_1353.txt | 607cf595e7f77276ef3bb2c0f49550f3bc8641bf939971e67665005f348ef6fb
C02 | sha | cl807_wayformer_noise_production/records/s07_production_prep_r2/PRODUCTION_RELEASE_CANDIDATE_CL807_S07_r2.json | 5569ad7d1aa4566a3ee9523fdeface2364fd87c609158d4c559e462e3e174308
C03 | sha | cl807_wayformer_noise_production/GATE_CL807_S07_RELEASE_R2_20261207.md | f097bc3e6170a62a5d8d10c722dcb50648548586982ef72f2eac95f5160e9d23
C04 | sha | cl807_wayformer_noise_production/records/prepare_s06_record_release.py | 03fb549a310aee5fac510907bc53b581da4b8a8518b9f6286006e129ea8683dc
C05 | sha | cl807_wayformer_noise_production/records/start_s06_record_r4_142.sh | e96b230483809841592c9f604eec0d37f4eea557d1fb2a339a43335092b36768
C06 | sha | cl788_wayformer_ledger_stage_b/s07_s08_controls_20261207/ACCEPTANCE_PLAN_S07_S08_CONTROLS_r1.md | e490f59b819d63f2478692295f55eb8691b8f2738ca8a88b1bc1284226a9dd01
C07 | sha | cl807_wayformer_noise_production/records/prepare_s06_memory_continuation_v5.py | 920cc268cda735ae4c7b98b86eaae0cb6684e217689e0bacb0f8a05f95c6824d
C08 | sha | cl807_wayformer_noise_production/records/s07_prep_tools_r2/prepare_s07_approved_release_r2.py | 23c531ee7efb4d52f184e031caf2c2f3afd394a3fa028488560a5d794759bff6
C09 | sha | cl807_wayformer_noise_production/records/s07_prep_tools_r2/derive_s07_production_start_r2.py | a1f75618eae8df011c73f43883a61289cdaaf8c3130cd9f26f0e30ca302bde77
C10 | sha | cl807_wayformer_noise_production/records/read_s08_gpu_receipts_142.sh | 19ea15a8f6468c89e5a6d859fa5b0df3edcfb933179a718e1788916769ce1bf7
C11 | line | cl807_wayformer_noise_production/SUPPLEMENT_03_CL807_S07_STEP6_MTR_END_AND_CONTROLS_FIRST.md | 37 | contains "does not hold 07 production"
```
