# CL807 seed 20261008: signed release r1, approval record and production start (acceptance plan)

Tier 2. If this is wrong, seed 08 production could start:
- from a release that differs from the signed candidate;
- with an approval record that misstates the owner's words;
- while 07 production still holds the MIG.

Safeguards:
- The signed candidate and its staged code are not changed.
- The approved release and approval record are new files.
- The start script refuses when any digest, the MIG, the MTR binding or an existing destination differs.

Action: none. This plan records checks; the start runs under the owner's signature.

Written 2026-12-07 21:35 (clock read 21:34:27), session 「CL462 接续」 (executor).

Basis:
- the owner's signature [C01] on candidate r1 [C02] and gate record [C03];
- seed 07's tools and scripts [C04]-[C08];
- the staged 08 code [C09]-[C11].

## Scope

In scope:
- the approval record and approved release, built with seed 07's tool adapted to the owner's 08 message;
- the 08 start script, derived from seed 07's by counted replacements;
- one upload of the two new files into s08_production_prep_r1;
- after 07 production has exited and the MIG is free: the production start and its first readings.

Not in scope: the continuation file. As for 07, it is built when a stop needs it, after the 08 parent has written MTR_BASELINE.json, with the s08 wrapper [C10]. The owner's signature authorizes it with no separate request [C01], extending ruling 4 of 11:03 [C18].

## One question for the owner before the start (L6)

Seed 07's start preflight checks the MTR process identity directly. The line is `control.identity(protected)` [C05].
- Once MTR run bb2dada5 has ended, its process is gone and that line raises. The plain 08 script, which is seed 07's form, would then refuse to start.
- MTR is expected to end before 07 production does.

Supplement 03 M1 [C17] says no parent, share or manifest refuses after the bound run's end record exists. It does not name the start preflight.

The derivation therefore writes two scripts that differ in that one line only:
- **plain**: seed 07's form;
- **end-aware**: runs the same identity check through the staged module's own `unless_ended` [C09]. It does not refuse once the end record exists, and prints `CL807_S08_PREFLIGHT_MTR`. With no end record it raises as seed 07's line does.

The owner chooses one before L1. Until then, nothing starts.

## 0 Run order

1. G1 `prepare_s08_approved_release_r1.py` [C12] writes the approval record, the approved release and the upload batch. A rerun must refuse.
2. G2 `derive_s08_production_start_r1.py` [C13], given the two new digests, writes the plain and end-aware start scripts and runs `bash -n` on both.
3. G3 `derive_s08_progress_read_r1.py` [C14] writes the read-only progress read and the local watch, and runs `bash -n` on both.
4. G4 `test_s08_start_preflight_mtr_r1.py` [C15] runs the stub test of the preflight MTR line in both scripts, in the session scratchpad.
5. G5 `diff_s08_launch_local.sh` [C16] writes four diffs against the seed-07 sources.
6. G6 runs df through sftp [C19] (at least 1 TB free on /tmp3), then one sftp upload of the two new files.
7. When the 07 watch reports a state change, one read-only 07 progress read follows. 08 may start only if:
   - exit_code is 0;
   - 20 of 20 shares are finished;
   - production_manifest_exists is true.
8. L1 runs the start script the owner chose, through ssh142 in the foreground. Expected: digests OK, preflight pass, submission receipt.
9. L2 is a read-only progress read about 5 minutes after submission, then the watch at least every 15 minutes.

## 1 Property rows

| Row | Property | Check | Pass / must fail |
| --- | --- | --- | --- |
| A1 | The approved release equals candidate r1 except for three keys: status approved, approval_record, approval_record_sha256 | G1 compares the keys. The candidate must already be in canonical form | three keys / any other difference stops G1 |
| A2 | The entry's own validate_release accepts the approved release for execution and refuses the candidate | G1 calls it from the 08 entry [C11] | approved passes / **must fail**: candidate refused with "separate production approval is required" |
| A3 | The approval record carries the owner's message byte for byte from the signing archive, plus the added text (the line after "批准记录加写："). It names the candidate, the gate record, the s08 wrapper and the entry | G1 copies the text between the archive markers. It stops unless the message names the candidate file with prefix 5d2771ac and the gate digest, and the added text starts with "11:03 第 4 条延伸到 08：" and names b596d01a and s08_production_prep_r1 | as built / a missing marker, name, digest or text stops G1 |
| L1 | The plain start script is seed 07's except the 14 listed replacements, and no seed-07 token remains | G2 counts each replacement and lists leftover tokens; G5 diff | counts as listed, no leftovers / any count off stops G2 |
| L2 | The end-aware script differs from the plain one in the preflight MTR line only | G2 compares the two (same line count, one differing line); G5 diff | one line / more stops G2 |
| L3 | The end-aware line skips the identity check only on a valid end record of the bound run | G4 runs 8 cases plus 4 output checks. Pass cases: E1 no end record, identity passes; E3 valid end record, identity not called; E6 end record written during the check; P1 plain, no end record | E1, E3, E6 and P1 pass / **must fail**: E2 (no end record, process gone), E4 (end record names another run), E5 (terminal state outside END_STATES), P2 (plain line after the end) |
| L4 | The progress read and watch are seed 07's except the listed replacements. The history cache path is kept, because the 08 NAS binding names the same folder. No seed-07 token remains | G3 counts and lists leftovers; G5 diff | as listed / any count off stops G3 |
| L5 | The start refuses on any wrong digest, an occupied MIG, a changed MTR identity before the end record, an existing destination or another production parent | seed 07's checks, kept byte for byte [C05] | preflight pass / any refusal: report, no retry |
| L6 | The owner chooses the plain or end-aware script before L1 | the choice is recorded verbatim in records/ | as recorded / no choice: no start |
| L7 | Order: 08 starts only after 07 production has exited with 20/20 shares and its manifest, and the MIG is free | step 7 read; the preflight's MIG admission and no-other-parent scan | as ordered / 07 exits non-zero: 07's continuation under its own authority first, 08 waits |

## 2 Coverage boundary

- The approved release is checked against the entry's validate_release on the PC. The entry's 142-side checks run at the parent start: approval record under the task root, its digest, the volume, the disk guard.
- The preflight MTR line is tested with stubs on the PC (G4), not against the real MTR end record. The start script's preflight and submission run once, at L1; the start is not rehearsed.
- After the bound MTR run ends, any later MTR run on GPU 1 is not watched by 08 production. The r2 module binds run bb2dada5 only [C17].

## 3 Stops

Report with no retry, and no edits to the candidate or its staged code, if any of these happens:
- G1–G5 refuses;
- the upload errors;
- the preflight refuses.

An own-tool defect is fixed under a new version name and rerun, with the digest logged before its first run.

```claims
C01 | sha | cl807_wayformer_noise_production/records/OWNER_SIGNATURE_S08_RELEASE_R1_20261207_2128.txt | b45015c1fdc6f99ea7da1f1275835b2fd649402c1ac366a2b03b3795228bac51
C02 | sha | cl807_wayformer_noise_production/records/s08_production_prep_r1/PRODUCTION_RELEASE_CANDIDATE_CL807_S08_r1.json | 5d2771acc39cb069fc12be0439a6155965069c257fda01a4addcbc45226bad84
C03 | sha | cl807_wayformer_noise_production/GATE_CL807_S08_STEP6_RELEASE_R1_20261207.md | 2f09aad60d7c44f9a943733c69c9c836c2c28b4aea948f46f8e72e5f85b97540
C04 | sha | cl807_wayformer_noise_production/records/s07_prep_tools_r2/prepare_s07_approved_release_r2.py | 23c531ee7efb4d52f184e031caf2c2f3afd394a3fa028488560a5d794759bff6
C05 | sha | cl807_wayformer_noise_production/records/start_s07_production_r2_142.sh | 9338db3482112941ab6c8763de0cf06c958ba3ec31ea34aca0fbf865bac01da8
C06 | sha | cl807_wayformer_noise_production/records/s07_prep_tools_r2/derive_s07_production_start_r2.py | a1f75618eae8df011c73f43883a61289cdaaf8c3130cd9f26f0e30ca302bde77
C07 | sha | cl807_wayformer_noise_production/records/read_s07_production_progress_142.sh | 68ae6aa7eb175342f1a6625c3d7a4d76a129439875e62304690aaf91bc0e557f
C08 | sha | cl807_wayformer_noise_production/records/s07_prep_tools_r2/watch_s07_production_r1.sh | 64579094412488a6f870454b76ce8db1ab1fd7fc86e14b37d03bc6100dc927c7
C09 | sha | cl807_wayformer_noise_production/records/s08_production_prep_r1/cl807_mtr_record_r4.py | 80f5407c5e240a9a023a9094f94c89a9da854fbbd203d2bee684f228bef7d6d4
C10 | sha | cl807_wayformer_noise_production/records/s08_production_prep_r1/run_cl807_resume_memory_v5.py | b596d01ac9a36bc6390b39f61ec4fbb86d241060f9a09adfb35362b1d8c9d489
C11 | sha | cl807_wayformer_noise_production/records/s08_production_prep_r1/run_cl807_production_nas_r4.py | 5bfba2c2e961f794bff8d90d86496081f15468511c5feefac5d325a8012244ab
C12 | sha | cl807_wayformer_noise_production/records/s08_launch_tools/prepare_s08_approved_release_r1.py | 7b3f907196b22d61fac86a49bded1430cf10302670d86aee8b9cd3289207fdc3
C13 | sha | cl807_wayformer_noise_production/records/s08_launch_tools/derive_s08_production_start_r1.py | 03a00bac2c67004b435e605fe116a726f7fca8b9f569f82f8ec32700fde32048
C14 | sha | cl807_wayformer_noise_production/records/s08_launch_tools/derive_s08_progress_read_r1.py | a326a222b187965172fcf98ba8d83ef79d90a44dee69a69cf8e5dc61363360a9
C15 | sha | cl807_wayformer_noise_production/records/s08_launch_tools/test_s08_start_preflight_mtr_r1.py | c3232dd60b40a9e458f11d54e46e4b68ce3a65c942503d52b09ad94b3a83e334
C16 | sha | cl807_wayformer_noise_production/records/s08_launch_tools/diff_s08_launch_local.sh | 258dbf6432b63745357d2ed17d48805435c80fe54fc45c0777548294f59edc62
C17 | sha | cl807_wayformer_noise_production/SUPPLEMENT_03_CL807_S07_STEP6_MTR_END_AND_CONTROLS_FIRST.md | 041beb1fa8d11333c66b234fdf33ecb78657741965eb4e473cf7f3f9ccc70cf4
C18 | sha | cl807_wayformer_noise_production/records/OWNER_RULINGS_S07_S08_SUPP01_20261207_1103.txt | ce5e5bf925ec6abf4c4cc26290d87e912983b30f61700cbb441184b8bb607fe8
C19 | sha | cl807_wayformer_noise_production/records/df_s08_prep_142.batch | 9da34f836cefc864e086abb39ce028646cf96674b42ac106db1849126892a73c
```
