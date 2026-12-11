# CL992-S3 phase B preparation record 04: deploy 1 and step 2 done; plan r4 rehearsed 78 of 78; row F5 stops at NO_VALUE because seed 06's own pace crosses the 10% line; a ruling is needed before step 6

Tier 2 - if this is wrong we lose phase B's step 6 and step 8 writers to REDUCE readings that CL807's own variation causes, or we run them without the CL807 protection; recovered by: step 6 and step 8 do not start until the reviewer rules and a revised plan passes its rehearsal, and steps 3 to 5 go on under plan r3 as the review of prep record 03 allows [C94].
Action: read-only [C01][C02][C03][C04][C05][C06][C07][C08]

Written 2026-12-06 22:10, session 「Wayformer WOMD 建缓存执行」 (executor), skills release `T5\cl635_skills_release_active`, reviewer tools v6 [C09].
Recipient: the reviewer session 「Wayformer 装批修订审查（6）」, through the owner. Governing records: the dispatch [C10], supplement 01 [C11], the acceptance of phase A [C12], supplement 02 [C13], the reviews of prep records 02 and 03 [C14][C15], GO_PHASE_B.md [C16], prep record 03 [C17], plan r4 [C18].

- Inputs: the governing records; 142 wrapper logs #2197, #2199 and #2201; 241 wrapper logs #6148, #6152 and #6154; the records under `s3_exec\phase_b\records\`.
- Write targets: this file and its CLAIMS receipt; `s3_exec\phase_b\` (plan r4, the r4 scripts, three own tools [C06][C07][C08], `records\`).
- Downstream use: the reviewer answers section 4; step 6 waits for that answer.
- Possible spend: on servers, only the read-only 142 calls of section 1 [C51][C88]; deploy 1 and step 2 were covered by GO_PHASE_B.md [C16].

## 1 What ran since GO_PHASE_B.md

1. **Deploy 1 on 142.** #2197 ran 21:00:25 to 21:00:26 [C19]. The request it sent is the builder's script, whose digest was recorded before the send [C20][C21]. It copied 20 files (215,040 B of tar) and printed DEPLOY_OK [C23][C22].
2. **Step 2 on 241.**
   - **Run:** #6148 sent the launch script recorded before the send [C24][C25]. The runner started at 20:59:52 as pid 406176 and finished at 21:28:30 with DONE [C26][C27]. The two later calls, #6152 and #6154, were status reads with the status script recorded before its first run [C42][C43].
   - **Checks:** P1, P2agg and P3 PASS, and P11 PASS on all four metadata roots [C28][C29][C30][C31][C32][C33][C34].
   - **P3:** all 472 scene pickles of the 00008 reconversion match. Two of 477 files differ byte for byte (`conversion_stats.json` and `raw_identity.jsonl`) [C36][C37]. P3 compares the two trees with the path prefixes mapped [C38], and passes.
   - **Manifest:** the P2m manifest holds 48,879 files and has digest 7c0bddd1… [C35]. Step 3 relays it to 142 for P4.
   - **Guard:** it refused one `socket.bind` to `::1` during the reconversion [C39], and the reconversion still passed P3.
   - **Open observation:** df gave /mnt/evo 54,508,478,464 B available both before the runner and after it [C40][C41], although the runner wrote the manifest and the reconversion under `/mnt/evo/thsxw/womd_train/cl992_s3` [C35][C38]. Why the figure did not move is not established. The 11e9 line [C44] is not near either way.
3. **142 reads.** This round's two 142 calls after deploy 1 were read-only: #2199 at 21:52:52 [C51] and #2201 at 22:02:43 [C88]. Their requests are the scripts whose digests were recorded before sending [C52][C53][C80][C81]. 241 has had no call from this session since #6154.
4. Nothing after step 2 has run. At 21:52:54 CL807 CPU-gate shards were running on 142 [C57][C56], so no phase B step may start there. No seed-07 or seed-08 production root existed [C58].

## 2 Plan r4 and its rehearsal

- **Order of records.** The r4 script digests were recorded at 21:51:59, before any of them ran [C45]. The plan's digest was recorded at 21:52:06, before the first r4 run [C46][C47]. After all runs, the nine digests read OK again [C48].
- **Contents.** Plan r4 carries the rest of F1 and F2, the new F5, the 4.2 exemption and the two P10 changes, as the review of prep record 03 asks [C15].
- **Rehearsal.** `rehearse_s3_r4.py`: 78 written, 78 satisfied, none missing, RESULT PASS [C49][C50].
- **142 read #2199.**
  - The module it ran from memory has the digest of the PC file [C54][C55].
  - The seed-06 resume stdout was present, so the resumed share could be left out [C59][C62].

## 3 Row F5 stops: min_commits has no value [C66]

- **The rule** (plan r4, written before the read): the smallest k in r4's set for which, in every share kind, (A) at most 0.5% of seed 06's k-commit windows fall below 0.90 of the kind's pooled pace [C105], and (B) the review's must-reduce case is still compared. If no k meets both, I stop and report; no value is chosen by hand [C60].
- **The result.** NO_VALUE [C66]. Condition B held for every k [C64]. Condition A failed for every k and every kind:
  - the share of windows below 0.90 ranged from 19.3% (k = 60, `N1b|R`) to 35.4% (k = 8, `N2|R`) [C64][C65], against the 0.5% allowed;
  - at k = 60, the largest candidate, A still failed [C63].
- **Consequence.** Step 6 and step 8 cannot run under r4: the plan requires a min_commits value from the 142 read [C61], and the review has them wait for r4 [C95].

### 3.1 Why: seed 06's own pace crosses 0.90, not just short windows

- **Full trailing hours.** In 87 trailing-hour readings taken every 600 s along seed 06's shares, 13 fall below 0.90 of the kind's pooled pace:
  - `N1b|R` 0 of 25, `N1b|S` 0 of 17, `N1|R` 0 of 12 [C67][C68][C69];
  - `N1|S` 4 of 15, `N2|R` 5 of 8, `N2|S` 4 of 10; the lowest reading is 0.831 [C70][C71][C72].
- **Thirty minutes into a share.**
  - `N1b_a1_R` read 0.865 and `N2_a1_S` read 0.878 [C73][C74]. Seed 06 carried no phase B load [C89].
  - At one hour, `N2_a1_S` read 0.832 [C75].
- **The same windows, at different paces.**
  - All 20 seed-06 shares committed their windows in sorted window-id order, with no inversion [C83][C84].
  - Every share begins with the same window id [C85]. The N1 and N1b shares hold 1,915 windows each and the N2 shares 2,915 [C86][C87]. So shares of one kind very likely compute the same windows in the same order. Only the first id and the counts were checked, not the full lists [C85][C86][C87].
  - Yet at 30 minutes `N2_a0_S` read 1.169 and `N2_a1_S` read 0.878 of the same pooled pace [C76][C74].
  - So the spread between shares of one kind does not come from the windows. Whether it comes from the attempt's setting (a0 to a3) or from other load on 142 during seed 06 is not established.
- **A departure of mine from the acceptance.**
  - r3 and r4 compare against the kind's pooled pace over whole shares [C92][C93], and the review described that comparison [C106].
  - The acceptance's first-choice baseline is seed 06's pace for the same share kind "and, within a share, the same windows" [C89].
  - On seed 06's side such a comparison is possible, because its window order is fixed. Whether seed 07 commits the same windows in the same order is not verified: no seed-07 production root existed at the read [C58].
- **Own tools for section 3.1.**
  - `s06_window_order_r4.py` and its builder were recorded at 22:02:09, before their first run [C77].
  - On a local stand-in, the check found the out-of-order share and hid the lower-case `_s` folder [C78][C79].
  - On 142 it ran from memory with the recorded digest [C82].

## 4 Question to the reviewer: the CL807 term after NO_VALUE

**My decision and method.** Step 6 and step 8 wait, as plan r4 says when min_commits has no value [C60][C61]. Steps 3 to 5 go on under plan r3 with the gate scans by hand [C94]. The dispatch's 10% rule stays as written [C91][C104].

**Recommendation: a plan r5 that changes only the CL807 term.** MTR, disk, memory, the gate hold and the 4.2 exemption stay as in r4 [C18].
1. **Baseline.** Seed 06's pace over the same windows of the same share, the acceptance's first choice [C89].
   - For the current seed-07 share, take its commits in the trailing hour, from window id u to window id v.
   - Compare their rate with seed 06's rate between u and v in seed 06's share of the same name.
   - Resumed shares get no comparison, as the acceptance leaves them out [C90].
2. **A reversible CL807 REDUCE.** A REDUCE caused by the CL807 term alone is given back at the first later reading where the CL807 ratio is at least 0.90 and no other rule breaches. A REDUCE from MTR, disk or memory stays permanent, as now [C99].
3. **min_commits 60,** the largest value in r4's set [C105]. Condition B holds for it in every kind [C64]. Condition A cannot be measured for a same-window rate until seed 07 commits.
4. **Cases.** The review's cases stay [C97]. Two cases are added:
   - a share at seed 06's same-window pace, 15% below the pooled pace, gives no REDUCE;
   - a CL807-only REDUCE is given back after one reading at 0.95.

**Reasoning.**
- The pooled comparison fails on seed 06 itself (section 3.1), so no min_commits value can rescue it [C63][C66].
- Same-window pairing takes out whatever in the spread follows the windows.
- The reversible REDUCE bounds the cost of what remains: a false trigger costs one writer for one reading interval of 1800 s [C107], not the rest of the build. A REDUCE that never gives a process back is a rule of my plan r2 [C99], not of the dispatch, which says reduce or pause [C91].
- The review's must-reduce case still gives REDUCE [C97].

**Main risk.**
- Over very likely the same windows, `N2_a0_S` and `N2_a1_S` show that pace can differ by more than 10% for reasons that are not the windows [C76][C74].
- If seed 07 runs below 0.90 of seed 06 for such a reason, phase B runs with fewer writers for long stretches, and N can go up and down between readings. That slows phase B; it does not stop it.
- What would change my mind:
  - seed 06's `CL807_SHARE` lines tying the a0/a1 spread to the attempt setting: then same-share pairing covers it, and the REDUCE can stay permanent;
  - seed-07 readings below 0.90 while no phase B process runs: then the CL807 term should only be recorded, as in the alternative below [C108].

**Alternative.** Record the CL807 ratio at every reading without acting on it, as CL807's own dispatch does for MTR excess during its gates [C108]. MTR, disk and memory would still act. This drops the certificate-throughput half of the dispatch's 10% rule for phase B [C91], so it needs the owner.

## 5 Order from here

1. When the CL807 gate has ended:
   - a gate scan;
   - the MTR baseline under row G3, with B0 if the clean hour does not lie after the gate's end;
   - `GO_PHASE_B_STEP3_BASELINE.md` through the gate.

   At 20:02:08 no gate shard ran [C109][C110], and at 21:52:54 shards ran [C57][C56]. Supplement 02 puts a gate at about four hours [C111]. I read 142 again only when step 3 is due, not to poll, as the owner asked [C96].
2. Step 3 relays the P2m manifest for P4 [C35]. Steps 4 and 5 follow, each with a gate scan by hand [C94].
3. Step 6 after the ruling, plan r5 and its rehearsal; step 8 after it.

## 6 Reading record for this file

- **In full:**
  - the review of prep record 03;
  - `REHEARSAL_S3_r4.txt` lines 79 to 82;
  - `MIN_COMMITS_r4_2199.txt`;
  - `S06_ORDER_2201.txt`;
  - `S06_ORDER_STANDIN.txt`;
  - `STEP2_241_RESULT_6154.txt`;
  - the records `DEPLOY1_142_RECORD.txt`, `PRE_SEND_SHA_step2_deploy1.txt`, `PRE_RUN_SHA_step2_status.txt`, `PRE_RUN_SHA_r4.txt`, `PLAN_DIGEST_RECORD_r4.txt`, `POST_RUN_SHA_CHECK_r4.txt`, `PRE_RUN_SHA_s06_order.txt`, `PRE_SEND_SHA_r4_s06_read_142.txt` and `PRE_SEND_SHA_s06_order_read_142.txt`;
  - the 142 and 241 `meta.json` files cited.

  I wrote plan r4, the r4 scripts and the three own tools in this session.
- **In part:**
  - acceptance lines 22 to 28;
  - plan r4 lines 1 to 50, searched for F5, and lines 36, 40 and 50 whole;
  - `s3_throttle_r4.py` lines 59 to 70, 135 to 157, 405 to 475, plus a name search;
  - `s3_step2_241.sh`, a name search for the reconversion;
  - GO_PHASE_B.md lines 1 to 12 and 47;
  - #2197 `stdout.txt` lines 39 to 68;
  - #2199 `stdout.txt` lines 1 to 22, each cut at 90 or 600 characters, then parsed whole by `choose_min_commits_r4.py`;
  - #2201 `stdout.txt`, parsed whole by `show_s06_order.py`;
  - #6148 `stdout.txt` lines 1 to 12;
  - #6154 `stdout.txt`, the lines cited.
- **Not read:**
  - the 78 rehearsal case outputs, whose verdicts are in the summary;
  - #6152 `stdout.txt`;
  - the logs of other sessions' calls numbered among mine.

SUPERSEDED-OK ssh_log.py ssh_log_cl447_s15.py is a retired variant for CL447 step 15 with a prefix allow-list; the general 241 wrapper is still ssh_log.py, as the dispatch binds. Nothing was sent with the retired variant.

```claims
C01 | exec | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C02 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C03 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\rehearse_s3_r4.py | 023a777be66099f4db3255c2f71334fd7855f7a7b3b80bfd2db528bb4dbd7084
C04 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\make_r4_s06_read_142.py | a8ada175b36bd7000d399f27b4297368c42711a2d8978308a1c577cd90e3aaf9
C05 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\choose_min_commits_r4.py | 2461075c8edfa8eb3a747da972bc480c41560aa998d38742468b8b79b1de7604
C06 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s06_window_order_r4.py | d2c2a9bc88503177bff252eeb62b835f875e0d2935100be9f988fea314431f8d
C07 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\make_s06_order_read_142.py | 46efc710061c0ed1af0855d407e7d585fa019f669625ef7941d473782ef7019d
C08 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\show_s06_order.py | b74c935a17d955df4be3d9c8b7d8b4ecbeef30bf8ea60c0553d1643882bdc454
C09 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C10 | sha | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | c89a2e5f99f6858fef1b943d6b0fedbfbcd649bade3f6df5689bcb6e96fe9751
C11 | sha | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_01_CL992_S3_PHASE_B_SELF_START.md | 61cc4318d8518ca3890c47519d334d09065e3b0871272a4fef5a8e7deb4a8775
C12 | sha | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 7ff9cd058af6d85c6942531fda8afa6b94007ada7b4cfbe59df3db56054cc8dd
C13 | sha | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_02_CL992_S3_MTR_BASELINE_ORDER.md | 3b9f17f605fb09c3d8dc2726620e81c944e711ee124eca36f80b4671b76fabff
C14 | sha | T5\cl992_wayformer_womd_training_package\REVIEW_CL992_S3_PHASE_B_PREP_02.md | 8ec477305aad7d4b01b588c80dda63ac7037494a0d87b8077568d628568e1dbd
C15 | sha | T5\cl992_wayformer_womd_training_package\REVIEW_CL992_S3_PHASE_B_PREP_03.md | 854bb3675a88fa323641ddd181d394527f034148fdd2ae9634e9c8ef10252175
C16 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\GO_PHASE_B.md | e79d96bbeccde2508ce83a13f28abdb1daf3d39beaeab07541eaa947cb9a469b
C17 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\REPORT_CL992_S3_PHASE_B_PREP_03.md | cfe77ad4f56402cca128901a4ef988ff1fd472c13a7346329a53584d5f6befca
C18 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r4.md | 7facba680882b37207afb0f6f5a3375fd71130c3f99f9c6efe64961bebdfd87b
C19 | line | T5\cl471_wayformer_training\remote\ssh142_log\2197_10.2.15.142\meta.json | 4 | contains "2026-12-06T21:00:25+08:00"
C20 | line | T5\cl471_wayformer_training\remote\ssh142_log\2197_10.2.15.142\meta.json | 5 | contains "fde07627f1b893d81048b53b369720dbb0d44293e9847b8f8e85b897750fe71a"
C21 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PRE_SEND_SHA_step2_deploy1.txt | 3 | contains "fde07627f1b893d81048b53b369720dbb0d44293e9847b8f8e85b897750fe71a *scripts/deploy1_142.sh"
C22 | line | T5\cl471_wayformer_training\remote\ssh142_log\2197_10.2.15.142\stdout.txt | 67 | contains "DEPLOY_OK"
C23 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\DEPLOY1_142_RECORD.txt | 2 | contains "files=20 tar_bytes=215040"
C24 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6148_10.4.42.241\meta.json | 5 | contains "09221197105de5ce84b2c153b2f9804e23c7f24c56cc6fd54e988078a7b76ac8"
C25 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PRE_SEND_SHA_step2_deploy1.txt | 2 | contains "09221197105de5ce84b2c153b2f9804e23c7f24c56cc6fd54e988078a7b76ac8 *scripts/launch_step2_241.sh"
C26 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6154_10.4.42.241\stdout.txt | 6 | contains "2026-12-06 20:59:52 +0800 RUNNER_START pid=406176"
C27 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6154_10.4.42.241\stdout.txt | 47 | contains "2026-12-06 21:28:30 +0800 FINISH DONE stopped_at="
C28 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6154_10.4.42.241\stdout.txt | 62 | contains "RESULT P1 PASS"
C29 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6154_10.4.42.241\stdout.txt | 94 | contains "RESULT P2agg PASS"
C30 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6154_10.4.42.241\stdout.txt | 115 | contains "RESULT P3 PASS"
C31 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6154_10.4.42.241\stdout.txt | 67 | contains "RESULT P11_cache_v2 PASS"
C32 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6154_10.4.42.241\stdout.txt | 72 | contains "RESULT P11_cl211_logs PASS"
C33 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6154_10.4.42.241\stdout.txt | 77 | contains "RESULT P11_converted_v2 PASS"
C34 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6154_10.4.42.241\stdout.txt | 82 | contains "RESULT P11_raw_training PASS"
C35 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6154_10.4.42.241\stdout.txt | 96 | contains "MANIFEST /mnt/evo/thsxw/womd_train/cl992_s3/manifests/converted_v2.sha256 files=48879 sha256=7c0bddd130f243be706cdc9172eba50e09a52756ae072f4bd3c120517987765d"
C36 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6154_10.4.42.241\stdout.txt | 102 | contains "P3 scene pickles observed=472 expected=472 OK"
C37 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6154_10.4.42.241\stdout.txt | 101 | contains "2 of 477 files differ: ['conversion_stats.json', 'raw_identity.jsonl']"
C38 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_step2_241.sh | 97 | contains "--reference-prefix $WT/converted_v2 --candidate-prefix $S3/reconvert"
C39 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6154_10.4.42.241\stdout.txt | 117 | contains ""REFUSED", "socket.bind""
C40 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6154_10.4.42.241\stdout.txt | 8 | contains "54508478464  98% /mnt/evo"
C41 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6154_10.4.42.241\stdout.txt | 49 | contains "54508478464  98% /mnt/evo"
C42 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6154_10.4.42.241\meta.json | 5 | contains "d191881ae1a7ec9e7e67a600e2f4d97d9c35dca0e42043885b99e6453fd0a021"
C43 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PRE_RUN_SHA_step2_status.txt | 2 | contains "d191881ae1a7ec9e7e67a600e2f4d97d9c35dca0e42043885b99e6453fd0a021 *scripts/step2_status_241.sh"
C44 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6154_10.4.42.241\stdout.txt | 136 | contains "avail_before=54508478464 need=11000000000"
C45 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PRE_RUN_SHA_r4.txt | 1 | contains "taken 2026-12-06 21:51:59 +0800 (clock read in this call). None of these files has run"
C46 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PLAN_DIGEST_RECORD_r4.txt | 1 | contains "taken 2026-12-06 21:52:06 +0800 (clock read in this call), after PRE_RUN_SHA_r4.txt and before the first run of any r4 file"
C47 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PLAN_DIGEST_RECORD_r4.txt | 2 | contains "7facba680882b37207afb0f6f5a3375fd71130c3f99f9c6efe64961bebdfd87b"
C48 | output | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\POST_RUN_SHA_CHECK_r4.txt | regex : OK$ | exactly 9
C49 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\REHEARSAL_S3_r4.txt | 81 | contains "cases=78 written=78 satisfied=78 not_satisfied=0 missing=[]"
C50 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\REHEARSAL_S3_r4.txt | 82 | contains "RESULT PASS"
C51 | line | T5\cl471_wayformer_training\remote\ssh142_log\2199_10.2.15.142\meta.json | 4 | contains "2026-12-06T21:52:52+08:00"
C52 | line | T5\cl471_wayformer_training\remote\ssh142_log\2199_10.2.15.142\meta.json | 5 | contains "319f73614a6228342531ef3124f7854ea801edeb0c7c2aa0161b5524eec7f7b9"
C53 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PRE_SEND_SHA_r4_s06_read_142.txt | 2 | contains "319f73614a6228342531ef3124f7854ea801edeb0c7c2aa0161b5524eec7f7b9 *r4_s06_read_142.sh"
C54 | line | T5\cl471_wayformer_training\remote\ssh142_log\2199_10.2.15.142\stdout.txt | 7 | contains "LOADED s3_throttle_r4 6c2765806e338a354c6b41acbe26bf62c99b9712d490af576d4b3632268e4e23"
C55 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PRE_RUN_SHA_r4.txt | 2 | contains "6c2765806e338a354c6b41acbe26bf62c99b9712d490af576d4b3632268e4e23 *s3_throttle_r4.py"
C56 | line | T5\cl471_wayformer_training\remote\ssh142_log\2199_10.2.15.142\stdout.txt | 8 | contains ""running": true"
C57 | line | T5\cl471_wayformer_training\remote\ssh142_log\2199_10.2.15.142\stdout.txt | 4 | contains "2026-12-06 21:52:54 +0800"
C58 | line | T5\cl471_wayformer_training\remote\ssh142_log\2199_10.2.15.142\stdout.txt | 12 | contains ""seed_folders": []"
C59 | line | T5\cl471_wayformer_training\remote\ssh142_log\2199_10.2.15.142\stdout.txt | 5 | contains "S06_STDOUT present 21459 bytes"
C60 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r4.md | 40 | contains "If no k meets both, the executor stops and reports; no value is chosen by hand."
C61 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r4.md | 50 | contains "and the 142 read has given a min_commits value"
C62 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MIN_COMMITS_r4_2199.txt | 1 | contains "kinds 6, resumed shares left out ['N1b_a0_S']"
C63 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MIN_COMMITS_r4_2199.txt | 58 | contains "k=60 no"
C64 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MIN_COMMITS_r4_2199.txt | 59 | contains "W=978.24/h windows=7424 below=1438 fraction=0.1937 A=False cap=391 B=True"
C65 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MIN_COMMITS_r4_2199.txt | 21 | contains "W=1796.82/h windows=5816 below=2055 fraction=0.35334"
C66 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MIN_COMMITS_r4_2199.txt | 90 | contains "NO_VALUE"
C67 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MIN_COMMITS_r4_2199.txt | 65 | contains "readings=25 none=0 below=0"
C68 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MIN_COMMITS_r4_2199.txt | 70 | contains "readings=17 none=0 below=0"
C69 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MIN_COMMITS_r4_2199.txt | 74 | contains "readings=12 none=0 below=0"
C70 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MIN_COMMITS_r4_2199.txt | 79 | contains "readings=15 none=0 below=4 min_ratio=0.858421108238073"
C71 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MIN_COMMITS_r4_2199.txt | 84 | contains "readings=8 none=0 below=5 min_ratio=0.8637350051952418"
C72 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MIN_COMMITS_r4_2199.txt | 87 | contains "readings=10 none=0 below=4 min_ratio=0.8314650933080967"
C73 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MIN_COMMITS_r4_2199.txt | 67 | contains "tau=1800 k=423 ratio=0.865"
C74 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MIN_COMMITS_r4_2199.txt | 89 | contains "tau=1800 k=755 ratio=0.878"
C75 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MIN_COMMITS_r4_2199.txt | 89 | contains "tau=3600 k=1430 ratio=0.832"
C76 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MIN_COMMITS_r4_2199.txt | 88 | contains "tau=1800 k=1004 ratio=1.169"
C77 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PRE_RUN_SHA_s06_order.txt | 1 | contains "taken 2026-12-06 22:02:09 +0800 (clock read in this call), before their first run"
C78 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\S06_ORDER_STANDIN.txt | 1 | contains ""N2_a1_S": {"digit_order": {"adjacent_inversions": 1, "equal": false"
C79 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\S06_ORDER_STANDIN.txt | 1 | contains ""hidden": 1"
C80 | line | T5\cl471_wayformer_training\remote\ssh142_log\2201_10.2.15.142\meta.json | 5 | contains "d4cdf5962fe07f07d2413850e9320e7a8c2a76815e538ef1d79c1201d3422e82"
C81 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PRE_SEND_SHA_s06_order_read_142.txt | 2 | contains "d4cdf5962fe07f07d2413850e9320e7a8c2a76815e538ef1d79c1201d3422e82 *scripts/s06_order_read_142.sh"
C82 | line | T5\cl471_wayformer_training\remote\ssh142_log\2201_10.2.15.142\stdout.txt | 2 | contains "LOADED s06_window_order_r4 d2c2a9bc88503177bff252eeb62b835f875e0d2935100be9f988fea314431f8d"
C83 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\S06_ORDER_2201.txt | 22 | contains "SHARES_IN_A_NAME_OR_DIGIT_ORDER 20 of 20"
C84 | output | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\S06_ORDER_2201.txt | regex name_equal=True name_inv=0 | exactly 20
C85 | output | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\S06_ORDER_2201.txt | regex first=.'000431cdddf675e5 | exactly 20
C86 | output | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\S06_ORDER_2201.txt | regex windows=1915 | exactly 16
C87 | output | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\S06_ORDER_2201.txt | regex windows=2915 | exactly 4
C88 | line | T5\cl471_wayformer_training\remote\ssh142_log\2201_10.2.15.142\meta.json | 4 | contains "2026-12-06T22:02:43+08:00"
C89 | line | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 26 | contains "and, within a share, the same windows"
C90 | line | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 26 | contains "Shares that seed 06 resumed, such as"
C91 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 86 | contains "or the certificate throughput falls more than 10% below its baseline, reduce the number of writer processes or pause"
C92 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_throttle_r4.py | 354 | contains "row['baseline'] = baselines[cur['seed_folder']].get('windows_per_hour', {}).get(cur['kind'])"
C93 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_throttle_r4.py | 432 | contains "W = q['intervals'] / q['span_s'] * 3600.0"
C94 | line | T5\cl992_wayformer_womd_training_package\REVIEW_CL992_S3_PHASE_B_PREP_03.md | 97 | contains "Steps 1 to 5 continue under plan r3, with the gate scans by hand that row G1 gives"
C95 | line | T5\cl992_wayformer_womd_training_package\REVIEW_CL992_S3_PHASE_B_PREP_03.md | 99 | contains "Step 6 and step 8 wait for r4 and its passed rehearsal"
C96 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\OWNER_MESSAGE_2026-12-06_SSH_RATE.txt | 2 | contains "提醒：SSH频率不要过高，容易触发沙箱"
C97 | line | T5\cl992_wayformer_womd_training_package\REVIEW_CL992_S3_PHASE_B_PREP_03.md | 55 | contains "Must still reduce: a share 30 minutes old at 80% of seed 06's pace gives REDUCE"
C99 | line | T5\cl992_wayformer_womd_training_package\REVIEW_CL992_S3_PHASE_B_PREP_03.md | 80 | contains "REDUCE never gives a process back (plan r2"
C104 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r4.md | 36 | contains "the 10% rule is not changed"
C105 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r4.md | 40 | contains "the smallest k in {3, 5, 8, 10, 15, 20, 30, 40, 60} such that, for every share kind, (A) at most 0.5% of seed 06's k-commit windows have a rate below 0.90 of the kind's pooled pace"
C106 | line | T5\cl992_wayformer_womd_training_package\REVIEW_CL992_S3_PHASE_B_PREP_03.md | 42 | contains "against seed 06's windows per hour over a whole share"
C107 | line | T5\cl992_wayformer_womd_training_package\REVIEW_CL992_S3_PHASE_B_PREP_03.md | 45 | contains "Readings come every 1800 s"
C108 | line | T5\cl807_wayformer_noise_production\DISPATCH_CL807_S07_S08_GATES_20261206.md | 88 | contains "An MTR excess over 10% is recorded and does not stop or reduce the 07 and 08 gates"
C109 | line | T5\cl471_wayformer_training\remote\ssh142_log\2182_10.2.15.142\meta.json | 4 | contains "2026-12-06T20:02:08+08:00"
C110 | line | T5\cl471_wayformer_training\remote\ssh142_log\2182_10.2.15.142\stdout.txt | 7 | contains ""running": false, "shards": []"
C111 | line | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_02_CL992_S3_MTR_BASELINE_ORDER.md | 18 | contains "each gate should take about four hours"
```
