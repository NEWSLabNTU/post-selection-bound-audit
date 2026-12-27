# MT-CL1308-a01 | 241 CPU origin
Tier 3 - Wrong data scope or duplicate access invalidates this attempt. Preserve failures and hold the affected stage.
Action: none

CL635 release, research-core and research-analysis, pre-launch-gate, v6 [C10][C11][C12]. Executor record for owner lines 1–5 and request lines 10–22 [C01][C02][C03]. Effective independent receipt with suffix _2 covers the unchanged CPU entry [C04][C05][C06][C07][C08]. The owner-directed one-time input boundary precludes rehearsal on real records or opening later inputs [C01][C02][N01]. No additional reviewer approval or whole-chain rehearsal asserted [N01].

| Step | Input | State | Failure | Cost and disposition | Exercise |
|---|---|---|---|---|---|
| 241 staging, stage.template | reviewed package and 267 dependencies | private new root with code, GPU hidden | root occupied, drift, capacity, import | hold before registration | #9517 exit zero, quota unknown [C13][C14][C15][C21] |
| 241 operator then launch_cpu.py 99–121 | exclusive root, release, code, probe | isolated fresh interpreter, lock, no data mounts for probe | wrong host, modes, pins, free bytes, memory, priority or elapsed validity | hold with no START | probe observed, actual release pending [C14][C16] |
| Parent 122–137 | bound path map and host metadata | START durable before path inspection, private origin, new namespace, fresh interpreter and cleared environment | partial write, duplicate inode, path or mount error | consumed on START, preserve partial or unknown state | no real rehearsal [C09][C16] |
| Child cpu_origin.py 124 onward and origin241.py 93–108 | read-only package, start, configs, membership, orders | independent dictionaries, low CPU and I/O priority, no visible GPU | wrong digest, key, order, config or memory exhaustion | hold, no retry | probe ends before this point [C16][C17][C18] |
| Child origin241.py 109–156 | original identity streams, receipts, H5 via cpu_origin.py 44–114 | two-column map, expected keys, observed roster | digest or stat change, physical count, hard link, ego mismatch | hold, no reread | not exercised [C17][C18][C19][C20] |
| Child 115–123, parent 137–145 | coverage, private output and actual child exit | fsynced private projection, roster, candidate, then EXIT | shared disk full, interruption, nonzero process status | preserve partial state including HOLD when possible | not exercised [C16][C17] |
| Parent 85–97 and 139 onward | rechecked dependencies, private file set and digests | CLOSED linked to EXIT then administrative output | drift, interrupted or ambiguous publication | no reuse or replay, hold for reconciliation | not exercised [C16] |
| Collection | parent waits for child without a run time limit, separate receipt read | launch and receipt digests, no job control | connection loss or uncertain final status | retain root, withhold all later units and do not launch again | no previous attempt under this number [C13][C14][C16][N01] |

DESIGN. Scope is one origin unit independent of card availability [C01][C02]. Accept a private ordered ego roster for later training projections after complete identity agreement and verified closure [C16][C17][C18]. No inference about model quality, historical consumption, scoring or later stage readiness follows [C02][C06][N01].

```claims
C01 | sha | T5\cl1309_keyan10\OWNER_CL1309.txt | 4ab66b753f2476a93af6e57ccc06f4f745ee8b97bbefb2358943383f0d14b3c6
C02 | sha | T5\cl1308_keyan10\REQUEST_MTR_T_CL1308.md | 5da57a41ee7ff5f9ec80c85df4bab5a16e3c758658ca49962432dd8a2dc57b4a
C03 | sha | T5\cl1308_keyan10\CLAIMS_REQUEST_MTR_T_CL1308.txt | e6fc84f8483c88e990fd0a2747934c2b91a28573b135f67cd92a43c2b81b2afd
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\REVIEW_r2.md | 9d648e78d828007636ad22d0e47a92f2c06119d03195b16b833ad1e730ef7042
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\CLAIMS_REVIEW_r2.txt | 73632f2bade10e3379107764072008450b3f6c90b4e4006b3483855d97e1b4cc
C06 | sha | T5\cl1309_mt_independent_review\REVIEW_MT_CL1308_CPU.md | cc5b799f39f2c17a84956be96eb0bb125ff37018cabbbc4bd6e97741e1a9a840
C07 | sha | T5\cl1309_mt_independent_review\CLAIMS_REVIEW_MT_CL1308_CPU_2.txt | 6cb9f9480e6c314ab5c0ce6f0d1fcfcae065722a41046f7b78874f0d956247f0
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\PACKAGE.tsv | 42ccf8464d5034fa63345190b0ac8f70ec2aece92037a4811c252fafe28deaff
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\EXPECTED_SCOPE.json | 25a39acaf7d36bad6ed7c689d8f2a3906d3bb37a5d80c57067b7f4b48c28ae05
C10 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C11 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C12 | sha | T5\cl634_replay_case_e2\SKILLS\pre-launch-gate.md | 7547992648e6fe18053c54ddb4039ba8012a07c84c31984b2b6a8e5ce6ec6b74
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\stage.template | 913ee3c6803c5327e99d3cdea1a1ab866bb6d4501e6d9944f5f56a3493c371e5
C14 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9517_10.4.42.241\stdout.txt | 67ee813eaed1d17485323f8d96f03a344d7ec635d006eca5fd4c96e1c95d8c5c
C15 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9517_10.4.42.241\meta.json | dca19d651bee3a153e9bfa8b4650e5f6d1ba715136994bd2de591120ea5865a4
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\launch_cpu.py | e17c45efe49c66541646eb15b7b8f74a413a5ee2d790b8583b081995c5bc307f
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\cpu_origin.py | a8ecf14796cbbc1f6893c7085fc8a0c45b6ac1389b941dfcd0d3d84c410760a5
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\origin241.py | 05a63fe7343fee59f023715b4e1430cbdbe59b90962423b5094405ac94dcc3f4
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\history.py | 46f08aba655ade38e6a39cc2286e83158f700137f99fd85875305369dc7c9ccd
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\projection.py | 4e267a98eb37c5c47d52917edc926c6e34726ac0e7de596c47bcb08ad6e505fc
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\CLAIMS_STAGE_r3.txt | 2825246de00642523b52de5ffc2ee98b5308026e614e20559917a472037bf7d7
N01 | nocode | Scope, administrative limits and remaining conditions
```
