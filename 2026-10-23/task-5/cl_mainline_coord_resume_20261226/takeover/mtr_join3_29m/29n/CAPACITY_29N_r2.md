# MTR nuPlan cache capacity, 29N
Tier 0 - a mistake costs offline preparation, recoverable by issuing a corrected estimate.
Action: none
Written 2026-12-29 13:01 UTC+08. Local arithmetic only under 07 and v4 [C01][C24]. No site, subject data, real ledger, scoring or previous test case used in this calculation. [C01][C02][C24][N01]

## Step 0

The assignment and 29M capacity report match their filled digests and passing receipts. No contradiction found for the local calculation. Historical volume sizes are scenarios. The table below establishes no current allocation. [C01][C02][C03][C04][N01]

## 1. Required information

Keep the full query information for all actions in both packings. The walk at lines 51 and 68–70 retains both sets of per-action errors. The r2 loop at lines 224–243 and 438–452 calls scoring lines 51–60 on every action, including deletions. Its weighted error uses all 64 original probabilities without renormalization. The same dependency occurs in the weighted bounds at join3 lines 131–168 and radii lines 63–74. [C05][C06][C07][C08][C10]

Counterexample. Keep the scores and all retained trajectories fixed. On a nonselected replacement, move just one point of an unretained nonwinning mode of positive probability, away from a common reference at that point. With the other modes initially on target and a unit outward shift, the weighted error rises by 1000 times that probability divided by 30 in mm. Even retaining all six winners in addition to Top-1 cannot recover the omitted term. Zero probability on some examples gives no universal size guarantee. [C07][C09][N01]

For every action preserve 64 by 30 by two FP32 coordinates, 64 FP32 probabilities, six ordered kept indices, query order and the original field types. The lowest-index maximizer can be derived from the probabilities, but the cached byte is already checked and retained. A tie can place it outside the six. The native winner for changed queries belongs to each packing. The six-coordinate duplicate can be discarded after its source check. Keep the verified header, index, complete action and input identity binding, authenticated block receipt and formal dependency for a certificate. This permits reconstruction of the four reader fields. Other preflight inputs, such as the frozen package and scale, remain necessary. [C06][C09][C11][C12]

Within the v3 candidate the N6 start and replacement menus use the Top-1 trajectories, and the native mode menu also uses the native six. Arm translations require the full distribution for the native or frozen S row. These smaller requirements do not remove the per-action obligations above. One previous small synthetic comparison covers full fields only. [C10][C11]

## 2. Whole-ledger arithmetic

The assumed 4,975,485 actions per packing give 15,623 bytes per action and 77,732,002,155 bytes per raw body. Six bodies total 466,392,012,930 bytes. Each raw ledger allocates 80,953,233,408 bytes with the old illustrative side files and directory. The historical capacities are 194,055,577,600 on home and 166,962,868,224 on evo. Allow three GiB per ledger in side files, one 4,096-byte directory, 32 GiB for outputs and scratch on home, six GiB headroom on each disk. Other pending commitments are set to zero here. [C03][C12][C13][C14][C16][C18]

|Additional pending dev-08 bytes per disk|Maximum pooled body allocation in bytes, necessary only [C16][C18]|Home and evo body pools at 3+3|Largest identical body per ledger, bytes|Total shortfall for uncompressed placement, lower bound in bytes|
|---|---|---|---|---|
|46,000,000,000|202,446,426,112 (43.4069%)|97,589,698,560 and 104,856,727,552|32,529,899,520 (41.8488%)|263,945,594,880 [C16][C18]|
|0|294,446,428,160 (63.1328%)|143,589,699,584 and 150,856,728,576|47,863,230,464 (61.5747%)|171,945,594,880 [C16][C18]|

Percentages give compressed size divided by logical raw size. Both columns use 4,096-byte block rounding. No occupied bytes are reclaimed in either case. Each old volume fits at most one raw ledger in either scenario. For four raw ledgers on one additional volume the old example needs 328,107,900,928 bytes including four GiB spare. Its availability is unknown. [C14][C15][C16][C18]

For a quick negative decision, at least two of the three formal ledgers must share a disk [C13][C16]. Their smallest two rounded body lengths combined must fit within 108,077,957,120 or 154,077,958,144 bytes, respectively, even before the certificate bodies [C18]. Fitting is inconclusive. For unequal bodies use six individual rounded costs. An allocation passes only if at least one assignment of all six to the two distinct volumes fits both byte and inode budgets per volume, including each file, directory and non-cache reservation [C13]. The original placement function takes distinct side-file sizes [C13]. The new arithmetic helper uses one common planning allowance, and cannot certify actual placement by itself. [C13][C16][C18][N01]

## 3. Minimum information for the next decision

The owner of the existing capacity check should supply current quota-limited free bytes, uncommitted inodes, allocation units, other pending commitments and remaining output, directory and scratch costs per distinct volume [C01][C13]. In the arithmetic helper old and current, other and dev08 are separate pairs. An already allocated charge must not be deducted twice [C03][C16]. There is no current sample or actual compressed length in this handoff. [C01][C13][C16][C18][N01]

If independently authorized later, count encoded lengths at the source using the same encoder and source validation, in matched formal and certificate windows. The formal predictor uses adjacent rows. The certificate predictor needs the matching original formal bytes. Use the shorter of the encoded and raw sizes per window and the exact side lengths, with the actual receipt serialization and rounded volume allocation [C12][C13]. Reporting only counts and lengths requires no copy of the body [C12][N01]. If inspecting a sample, a conservative upper bound adds all unsampled raw lengths, and rejection needs a lower bound. An extrapolated compression factor alone cannot settle placement. All staged bytes still need prior local verification. No remote fallback after a label access. [C03][C05][C12][C13][N01]

## Acceptance, premises and tools

The independent arithmetic ran once with no arguments. It accepted the planned exact-fit case and rejected the one-byte-short case [C16][C17][C18]. Both checks used only constructed sizes [C16][C17][C18]. Exit zero, empty error stream, unchanged program digest. Old tests were not executed. [C16][C17][C18][C19][C20]

Section 1 premises are C05–C12. Section 2 uses C03 and C12–C18. Section 3 uses C01, C03, C05, C12–C13 and C16–C18. Other method drafts, the earlier join handoff and the session record are background. Missing field measurements are explicitly left open. The Codex scan covers the twelve local command and three file-change entries through the arithmetic and receipt inspection. Zero direct destructive or remote tokens. Session export, scan tool copy and execution, clock display, document preparation, claim verification and readback are subsequent tooling outside that scan. Research-core 2c40ce9e and research-analysis c1a08d44 were used. [C21][C22][C23][C24][N01]

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29N.md | c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_PRIMARY_29N.txt | e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64
C03 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_cache_29m\REPORT_CACHE_29M.md | dcb0e2fa27ddc5f792d5cccb539bdf0d4f5476b8ee1891c1f5776827be47a0b7
C04 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_cache_29m\CLAIMS_REPORT_CACHE_29M.txt | 734a8309c37d3736b5036716aefd1cc6f20168c51195e4cc3fe3556d77b2943b
C05 | sha | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_HELDOUT_20261225_r2.md | 7adefbf80f80fe0c14a836c785dda13177f34f435b7189b5ac3ed7bde4008ac4
C06 | sha | T5\cl1332_mtr_nuplan_118\exec\heldout_chain\join_r2\code\join_mtr.py | f95ae347b719480fb94897030a7b4099864e3919fe457c85409745017ddfea75
C07 | sha | T5\cl1332_mtr_nuplan_118\exec\heldout_chain\join_r2\code\wfledger\scoring.py | e0ebe722bf1861dc9e1d5b383eb99248f703571f7384df78f393dabba40b84ac
C08 | sha | T5\cl1332_mtr_nuplan_118\exec\heldout_chain\join_r2\code\wfledger\radii.py | d528264fd298ca8728b451a0ef90c602ae8c0ef643981b6d8eae494d6cb9ddfc
C09 | sha | T5\cl1332_mtr_nuplan_118\exec\heldout_chain\join_r2\code\wfledger\ledger.py | feea10688b83e40c69594fbe72fe0cd0e971ec6a7f9b7fbd365be47f0a265567
C10 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\join3.py | 2a5e1e082a8d8d2ce0b0584e3b572938d4297af0bbb97959066b2afccb6487a9
C11 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\HANDOFF_BRIDGE_r2.md | c78c517e67dcb1a11a592feb24c5b5ba15616dd006d5a4bfc233d7adc9081921
C12 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_cache_29m\cache.py | 6dd054a5a71d8170683c3ef313a9a08d2cc1e7dbae43a4dbd80986d70801e418
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_cache_29m\placement.py | 1d768f2ff0b51e5abec2c4ee05e230e4670e03629d836c520c9bcdb14adbdb2d
C14 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_cache_29m\check_placement.py | 51fe08fb069bf3f31dbf2177d3215122bf042e0875d31b6b3ee4c76d7e775182
C15 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_cache_29m\records\layout01.txt | caeba83b4ec078acf7a2e5eb75f3e0684045eacd8152b95583ec85fbc1995688
C16 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\limits.py | 8c93ca9d867f3ae70802747355a1f4dc9b6d6e4b11aab49af5152d6332a0c1d2
C17 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\ACCEPTANCE.md | e30e1b047b10ba0c140e14b002aa3662246100450dc9ce99f77dd6947467561a
C18 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\records\limits.txt | e831d97b58dd75d7508b4f4165ce5638953a7f38adb6843e48b7542811750702
C19 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\records\err.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C20 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\records\status.txt | 7a52a692426828aa858c373d572415eb6dbcbc1117bc62d07018af9b0d040693
C21 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\records\session.jsonl | 8ce76960d4a655cc329951ff42d1074fc2a032b7a51b5c0e29e72c3636c0e95b
C22 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\scan.py | 531c36cb5712ad08673529835862694315c2538b637d7a455c75adba52714a0a
C23 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\records\scan.txt | 39d869205fdfee5705a227c43c65c414bce253ce5e046a1396af42196fd76929
C24 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | Local review scope, analytic reasoning, limitations and recommendations.
```
