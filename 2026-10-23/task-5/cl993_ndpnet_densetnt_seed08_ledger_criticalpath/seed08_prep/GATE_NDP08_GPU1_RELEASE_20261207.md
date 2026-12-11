# Gate: NDPNet seed 20261008 on 118 GPU1, unsigned release c06ce19f

Tier 2 - if this gate is wrong, a multi-day training starts on 118 GPU1 with the wrong seed, card, recipe or inputs, or a deploy step touches a running run; recovered by: the waiter refuses on the bound conditions before any GPU work, and a wrong run can be stopped and relaunched under a new release at the cost of the lost GPU days.
Action: none

Written 2026-12-07 21:24, coordinator session 「科研（6）」, skills release `T5\cl635_skills_release_active`, reviewer tools v6 r3. Delivery [C01] under dispatch [C18]; release [C02]; walk [C09] and evidence [C10].

## Verdict

- The package may go to the owner for signature: every row of the check table holds [N01].
- Seed 20261008 is bound to GPU1 by UUID in the config and in the runner, and the waiter refuses when the config card is not GPU1 or not index 1 [C06][C05][C04].
- The recipe equals the 06/07 one apart from seed, card and private caches: the training entry digest [C13], the seed driver digest [C14] and the model arguments [C15] match the 06/07 launcher, and the seed 20261008 order digest matches the record of the 118 order files [C12].
- The real DenseTNT 20261007 receipt passes the waiter's own check and GPU1 had no compute process at 20:58 [C16][C17].

## Check table

| # | Item | Source | Result |
|---|---|---|---|
| 1 | Delivered digests | sha256 on the PC; delivery claims file ends PASS [C20] | the six package files, release, walk, evidence and probe match the delivery [C01][C02][C03][C04][C05][C06][C07][C08][C09][C10][C11] |
| 2 | Base64 blocks of the deploy script against the plain files | my decode of the three blocks | byte-identical to the plain files [N01] |
| 3 | No destructive command in the deploy set | my scan of the deploy script, the three decoded files, the transport and the status script for rm, pkill, kill, rmtree, os.remove, unlink, mv, sudo | no hit; the one match of the word signal is the waiter docstring saying no process is signalled [N01] |
| 4 | Deploy refuses an existing launcher or output root | deploy script line 5 | refuses before any mkdir [C03] |
| 5 | Order file | config digest equals the 118 order record line 73 | match [C12][C06] |
| 6 | Entry, driver, arguments | launcher of 06/07, lines 19, 21, 23 | match [C13][C14][C15] |
| 7 | Receipt check on the real file | receipt probe output | no problem; supervisor gone; GPU1 apps empty [C16][C17] |
| 8 | Rehearsal scripts with rm and pkill | not in the deploy set | not part of this release; the prefix guard is still owed before any rerun [C19][N02] |

## Accepted risks (owner signs them)

- After the start nothing guards GPU1, the root volume or host memory; they are recorded at deploy and at start only [C02].
- NDPNet 07 on GPU0 and 08 on GPU1 read the same stores; the effect on 07's speed is unmeasured [C02].
- No automatic resume; a crash after the start ends the seed and needs a new release [C02].

## Decisions on the delivery's questions

- Per-epoch time watcher: not required; the release's status readings at deploy, at start and after epoch 1 suffice for the schedule [N02].
- Throughput pre-step: not included; adding it means a new release while GPU1 stays idle [N02].
- Rehearsal scripts: the prefix guard and non-root refusal are added before any of them runs again; they are not run under this release [N02].

## Not read

- The local rehearsal outputs and the acceptance plan rows were not re-run; the waiter code they exercised is the code bound here [N01].

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\DELIVERY_NDP08_GPU1_PREP_20261207.md | 5543cef0610f79230d6ed5e8fdc074d8767700fb5007ab52cefc4e43e4a0be80
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\RELEASE_118_NDP08_GPU1_UNSIGNED.md | c06ce19ffc50a7da0b257778f7131ac788430de46a99f10ad2f40f00e07cf340
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\launcher\deploy_ndp08.sh | d6236a9042e9ab872397829373b027b5d8e53fcbfad6387383f2c967275501a5
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\launcher\ndp08_waiter.py | e428e236ef642c97e19f005da1c08edc4b918ce58873e746452951083a4b721c
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\launcher\run_seed08.sh | 2008bd310c969d26a397e23a494df40e6e36a1b6224bfe818ce078e834fb6562
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\launcher\ndp08_config.json | a982992846c8570acf644fd95e526636e121fcf64db4df82a3f4ee8916d3e905
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\tools\remote118.py | bd1d9ca289de9a6aa561f1dffe71c3b47a7bcaa3a4c3d41ee3636f896587d2e1
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\scripts\status_ndp08.sh | a703c27d1535eab90e0d9590a148dd4a03024023c8027f82f095ff47b00a5c1a
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\WALK_NDP08_WAITER_118_20261207.md | 05f0454e9d7dc9a889a85fe1fbb3f700e219f6859781da4d694343518dbfe454
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\EVIDENCE_NDP08_WAITER_118_20261207.md | 3336371730c3ae4bdfb4d6ad48883539af073fdaf344df9f246409fb3ff8a867
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\receipt_probe118_01.txt | 452d9cec244b0927ecd60c0784ca23885727b9cf1f692525273a43efaae2c760
C12 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\records\seed_windows_118.txt | 73 | contains "9e516fca6f479349c235a7141ced33317e56c34e97a0074e682771620e6ca34d"
C13 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\launch\launch_118_r2.sh | 23 | contains "ac61fa771ced3559a4609f946fe8535cac83a849bf2c90b77c064703759b4576"
C14 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\launch\launch_118_r2.sh | 21 | contains "7b5180346a27c0d28173dd2b8d867117f012976af868d26f264eb90c45ed5cdd"
C15 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\launch\launch_118_r2.sh | 19 | contains "--batch-size 8 --accumulate 4 --workers 2"
C16 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\receipt_probe118_01.txt | regex ^CHECK_RECEIPT \{"problems": \[\] | exactly 1
C17 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\receipt_probe118_01.txt | regex ^GPU1_APPS \[\]$ | exactly 1
C18 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DISPATCH_118_SEED08_LAUNCHER_PREP.md | 200c9c2eaf2f69165693c587b504a8cca0ef0c01672a85ece19e46dd16719e38
C19 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\INCIDENT_WSL_HOME_01_NOTE.txt | ab48b3ae26ff0ba30827848e14a26830cd6246ab15c473646abe73d33ff4afb0
C20 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\CLAIMS_DELIVERY_NDP08_GPU1_PREP_20261207_3.txt | a0ff7f5d04af8161590924e8de4118d3e287fb91fb391bfc9a50bba840504d94
N01 | nocode | the coordinator's own checks in this session (decode of the deploy's base64 blocks against the plain files, destructive-command scan, line comparisons), stated as findings; no statement about what code does beyond the cited lines
N02 | nocode | the coordinator's decisions and recommendations for the owner; not owner rulings
```
