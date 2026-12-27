# CL1120 section B • AutoBot training recordings and development keys

Tier 1 - An incorrect roster could invalidate an exposure reuse decision. Both exports can be reproduced from the pinned inputs. [N01]
Action: read-only

CL635 release, discipline v4, reviewer tools v6. PC delivery for section B only. [C01][N01]

## 1. PC files

Both files sit beside this report. Each is sorted as ASCII text with one entry per line, LF endings and no header. The PC readback matched the respective server digest. [C10][C11][C15][C24]

| Item | File | Lines | Duplicate excess | SHA-256 |
|---|---|---:|---:|---|
| A-1 | m0_recordings.txt | 564 | 0 | 9a5d78c999de8b7d2bd0a3859653575a3f5473a1f709d9ad826f141c7a255e98 [C16][C21] |
| A-2 | dev_window_keys.txt | 2915 | 0 | 0841ebaa09cfebcb24c44e4cc3ab297cf9154f0919498f2c3362849a79f1e703 [C17][C22] |

A-1 uses the distinct recording IDs in column four across all 705832 P1 index rows. The pool registry was not used as a substitute. [C05][C23][C25][C30]
A-2 preserves every development authority key. Each key was checked against its own recording, integer actual_anchor_timestamp_us and the literal ego, joined by vertical bars. No development deduplication was applied. [C06][C10][C23][C26][C29][C31][C32]

## 2. Read scope and provenance

Only SSH call 7364 to 243 was used [C13][C19]. Its PC and host clocks are recorded separately in records/verification.txt lines 1 and 8. The command began with a GPU index query redirected to the null device. It read the following three data files in memory and verified their digests before projection. [C10][C12][C13][C14][C15]

- /mnt/disk1/thsxw/cl417_exposure/p1/P1_P2_RESULT.json [C06][C15]
- /mnt/disk1/thsxw/cl417_exposure/p1/SAMPLE_PROVENANCE_INDEX.tsv.gz — path and digest from the bound P1 result [C05][C10][C15]
- /mnt/disk1/thsxw/cl417_exposure/tight_wide_01/db_anchor_census_01/inputs/authority.json — original development input copied for the CL999E positive control [C07][C27][C28][C31][C15]

No server file was created or modified by the export. No census rerun, database access, held-out or confirmation data access or export, truth read, Wayformer collection or cross-line comparison occurred. No reuse decision is made here. [C10][C12][C19][N01]

## 3. Step 0 and acceptance plan

The supplied digest, adjacent PASS receipt and CL999E report matched. The missing roster rationale is consistent with the prior count-only observation. No conflicting premise was identified. [C01][C02][C03][C04]
The original script log now has a supplementary entry. Lines 1–10 reproduce CL999E C59 exactly [C04]. Line 11 matches the supplement script recorded under C17 of the supplement. The development job hash matches line 5. [C04][C07][C20]
PLAN.md and both scripts were hashed before running. The valid fixtures passed and the changed recording and timestamp fixtures were rejected. No export correction, SSH retry or agent delegation was needed. [C08][C09][C10][C11][C04][C19]
The PC sequence was check.py before, ssh_log.py with read243.sh, then check.py 7364 against the recorded response. Counts were measured without target counts. [C11][C13][C15][C19]

Draft receipt CLAIMS_REPORT_CL1120_B.txt retained. Revision 2 adds sentence-level tags to original lines 22, 33 and 44, clarifies export scope on line 34 and adds this note and C33. Data, checks and criteria are unchanged. [C33][N01]

## 4. Premises and destructive-command scan

- Premises for §1 — CL999E projection definitions [C05][C06], production request and PC extraction [C10][C11][C12], raw response and verification [C14][C15], both files [C16][C17].
- Premises for §2 — original control job [C07], SSH log under the C12 directory, request.txt lines 1–53, meta.json lines 1–10, stdout.txt lines 1–3487, empty stderr.txt [C12][C13][C14][C15][C19]. Data ranges are 7–570 and 572–3486 inclusive. [C14][C21][C22]
- Premises for §3 — dispatch and receipt [C01][C02], CL999E report and supplement [C03][C20], archived script log and local preflight [C04], plan and pre-run record [C08][C09]. No required file was missing. [N01]
- Context — CL999E original census, walk, job template, earlier receipts and helper scripts. Wrapper location came from path references in the authorized CL1025 PC directory. Directory names and literal search terms alone are not evidence of input reads. [C19][N01]
- Tools — research-core, ENVIRONMENT, discipline v4, phase_b/ssh_log.py with its normal PC log and index, v6 gate and this session's scan.py [C18][C19]. The raw scan in records/scan_output.txt covers 20 Codex tool inputs through session line 151 plus the SSH request and PC checker. It lists literal filename tokens, not implicit reads. The two angle brackets are null redirection and a positive row-count comparison. The remaining hits are the scanner's own pattern. No destructive command was identified. [C10][C18][C19]
- Outside the scan — this report, local digest reads, gate output, adjacent receipt and handover check. The only dynamic data reference is the P1 index recorded in §2 [C10][C15]. No other server inputs were needed. [C10][C15][N01]

```claims
C01 | sha | T5\cl1120_dispatch_wf_census_rosters_142_and_autobot_export\DISPATCH_CL1120_WF_CENSUS_ROSTERS_142_AND_AUTOBOT_EXPORT.md | b4692d7d7fe0002292f0bb9ae9c5ce32bf091e61db524294faee8a2c7defa97c
C02 | sha | T5\cl1120_dispatch_wf_census_rosters_142_and_autobot_export\CLAIMS_DISPATCH_CL1120_WF_CENSUS_ROSTERS_142_AND_AUTOBOT_EXPORT.txt | f878a2fb810d77a13bcea556ad7b29016b4105a5b953a389e4898433b328a613
C03 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\REPORT_CL999E.md | dc177f9d7a66749b40a4099a32f3d4fb904a3a4f78696693e7bdaf757c0c1e33
C04 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl1120_export\records\before.txt | 5ed6f025776cb0a985db25eddfe4aa93d2511475cbac527d924230e2c850b8db
C05 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\code\assemble_exposure.py | e68a3968291d5767af42e81cb1131e8c9837b0b55deb74902d425d1d4e080a99
C06 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\code\ho7b_db_anchor_census.py | e951c6d7275befed28f0ac5007d6760c2ed7a7d46c69ab80010dba29cd6b6cfb
C07 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\scripts\e4_243_job.sh | 1de19f4f173943ae4a1a2dac2f2ede5acbe5d17fd708225072da5ee5a01f4f57
C08 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl1120_export\PLAN.md | 08579e13cb45663550f11f3487899a1d4f534aa29372dd3cf2cf7e8ca436968a
C09 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl1120_export\records\pre_sha.txt | 3fd01a1328424e8eef37fa6a1d7fea0fd138dcee9c680330e36dc85a22fec3ef
C10 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl1120_export\read243.sh | 41df028d65479cb40055d1ca7d99b28933eb3d0de64e4e6d001ac7d3fafde4f1
C11 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl1120_export\check.py | 0d59569f7cdef60e05365c32a749bfb11d38f84868632ef8c574d1a4b0dce1f8
C12 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7364_10.4.42.243\request.txt | c634f3a878490c1954addf3937d931fc671c1141f12c899a543e9c388b268edb
C13 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7364_10.4.42.243\meta.json | 84101e2f3c6c4004a4c9ab6f0921c1cc149f030f3ad589567d3de8112e6c0720
C14 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7364_10.4.42.243\stdout.txt | 51ba37923b1c2d3a098b5ab7a86efd49f402be987b3df28edd90a89f388c6d97
C15 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl1120_export\records\verification.txt | 7181dc3370e8e72cda1049a51be66959f7fcd37c92a65623d09d614f7a6e7461
C16 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl1120_export\m0_recordings.txt | 9a5d78c999de8b7d2bd0a3859653575a3f5473a1f709d9ad826f141c7a255e98
C17 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl1120_export\dev_window_keys.txt | 0841ebaa09cfebcb24c44e4cc3ab297cf9154f0919498f2c3362849a79f1e703
C18 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl1120_export\scan.py | 10fe9979ad280ccc178b677b7efb04f500fc77c229e2729ecbc50c14e51c2c89
C19 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl1120_export\records\scan_output.txt | 9ede1c517fc21dd891ed694041270c52df29cb8bd7df9c90a606111abd60c4e1
C20 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\REPORT_SUPP01_CL999E.md | 068c44f681f8367d7d8ac84ae762abdf634ef48fcca04385a76a2dbd4694fefe
C21 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl1120_export\records\verification.txt | 16 | contains "m0_recordings.txt rows 564 duplicates 0 sorted yes LF"
C22 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl1120_export\records\verification.txt | 18 | contains "dev_window_keys.txt rows 2915 duplicates 0 sorted yes LF"
C23 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl1120_export\records\verification.txt | 12 | contains "P1_ROWS 705832 DEV_ROWS 2915"
C24 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl1120_export\records\verification.txt | 20 | contains "PASS"
C25 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\code\assemble_exposure.py | 143 | contains "m0_recs = {rec for _r, _s, _sc, rec, _d in csv.reader"
C26 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\code\ho7b_db_anchor_census.py | 236 | contains "actual_anchor_timestamp_us"
C27 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\scripts\e4_243_job.sh | 9716 | contains "DEVRUN=/mnt/disk1/thsxw/cl417_exposure/tight_wide_01/db_anchor_census_01"
C28 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\scripts\e4_243_job.sh | 9754 | contains "copy dev inputs"
C29 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl1120_export\read243.sh | 41 | contains "check(wid =="
C30 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl1120_export\read243.sh | 35 | contains "recs.add(recording(rec))"
C31 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\code\ho7b_db_anchor_census.py | 160 | contains "authority = load(IN"
C32 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\code\ho7b_db_anchor_census.py | 247 | contains "and wid =="
C33 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl1120_export\CLAIMS_REPORT_CL1120_B.txt | b23fdae977ae0fa7eca92528870378ddb72933f6e6715d4a9294a04a4720b8f3
N01 | nocode | Scope, recovery, step zero assessment and packaging notes of the section B executor
```
