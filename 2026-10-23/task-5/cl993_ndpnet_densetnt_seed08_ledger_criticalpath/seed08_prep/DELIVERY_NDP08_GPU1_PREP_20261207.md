# Delivery: NDPNet seed 20261008 on 118 GPU1, launcher package (nothing deployed)

Tier 1
Action: read-only

Written 2026-12-07 21:03 (PC clock) by the NDPNet/DenseTNT coordination session, executor of the NDPNet half of `DISPATCH_118_SEED08_LAUNCHER_PREP.md` [C01]. For the coordinator 「科研（6）」 to gate, then for the owner to sign the release. The DenseTNT 08 half (GPU0, dispatch property 4) is not part of this delivery.

## State (118 read at 20:58)

- Nothing was deployed, started, signalled or written on 118 under this dispatch; each 118 command of this dispatch was a reading through `tools/remote118.py` [C06]. The 133 line's receipt watcher also listed two 118 files with `ls` through its own ssh call [C60].
- The DenseTNT 20261007 completion receipt has existed on 118 since 20:17:11 [C23].
- The waiter's own `check_receipt()`, lifted from `ndp08_waiter.py` by AST and run read-only on 118, finds no problem in that receipt and its `last.pt` [C18][C26][C27].
- By the waiter's own `supervisor_alive()` test the DenseTNT supervisor (pid 2493035) is gone [C19]; its log ends with SERIAL_COMPLETE [C59].
- GPU1 is index 1 and has no compute process (24 MiB used, 0 %) [C21][C20][C24]. GPU0 carries the NDPNet 07 trainer, pid 4026837 [C25].
- So after the deploy the waiter takes the rehearsed path "receipt and supervisor end before the deploy" (case c12) and starts 08 at once, unless a check at the start fails [C55][C51].
- GPU1 has had no DenseTNT work since about 20:17, when the worker wrote `last.pt` [C23]; between 20:17 and 20:58 the card was not read.

## Files of the package (folder `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep`)

| File | sha256 |
|---|---|
| launcher/deploy_ndp08.sh (carries the next three files in base64; not run) | d6236a9042e9ab872397829373b027b5d8e53fcbfad6387383f2c967275501a5 [C02] |
| launcher/ndp08_waiter.py | e428e236ef642c97e19f005da1c08edc4b918ce58873e746452951083a4b721c [C03] |
| launcher/run_seed08.sh | 2008bd310c969d26a397e23a494df40e6e36a1b6224bfe818ce078e834fb6562 [C04] |
| launcher/ndp08_config.json | a982992846c8570acf644fd95e526636e121fcf64db4df82a3f4ee8916d3e905 [C05] |
| tools/remote118.py (pinned 118 transport) | bd1d9ca289de9a6aa561f1dffe71c3b47a7bcaa3a4c3d41ee3636f896587d2e1 [C06] |
| scripts/status_ndp08.sh (read-only status) | a703c27d1535eab90e0d9590a148dd4a03024023c8027f82f095ff47b00a5c1a [C07] |
| RELEASE_118_NDP08_GPU1_UNSIGNED.md (exact commands, unsigned) | c06ce19ffc50a7da0b257778f7131ac788430de46a99f10ad2f40f00e07cf340 [C08] |
| WALK_NDP08_WAITER_118_20261207.md (step list for the walk) | 05f0454e9d7dc9a889a85fe1fbb3f700e219f6859781da4d694343518dbfe454 [C09] |
| EVIDENCE_NDP08_WAITER_118_20261207.md (what the run keeps and where) | 3336371730c3ae4bdfb4d6ad48883539af073fdaf344df9f246409fb3ff8a867 [C10] |
| ACCEPTANCE_PLAN_SEED08_NDP08.md (one row per property) | fb78bbfd61d57ac8cf093f44c990748ababc45104362dc40a0e4c9b3c794dbd7 [C11] |

## Tests and readings

- The plan digest was recorded at 19:34:03, before the first rehearsal run [C12].
- Static checks of runner, config and waiter constants: 4/4 cases as planned, RESULT PASS [C13][C14].
- Local rehearsal in WSL on a stand-in tree, through the same waiter, runner and deploy generator: 19/19 cases and 180/180 checks, RESULT PASS [C15][C16].
- The cases cover the success path in the real order, the must-fail cases of properties 1 to 3, SSH loss with its must-fail (no `setsid`), a receipt while GPU1 is busy, a receipt read mid-write, the receipt-before-deploy order, the optional pre-step and an altered deploy digest (plan rows P1 to H) [C11].
- Input identity on 118 with the waiter's own code: no problem, 0.083 s, 111,064,602 bytes hashed, 100 stores [C17].
- Receipt, supervisor and GPU1 checks on 118 with the waiter's own code: the State section above [C18][C19][C20].
- Step-1 readings of 118: `records/read118_01.txt`, `records/read118_02_cache.txt`, `records/tools118_01.txt`.

## Commands for the release (not run)

The release file [C08] holds the digest check, the deploy command and the status readings. The deploy prints the waiter log 5 s after the launch [C22]. With the receipt already present, that log should hold RECEIPT_OK and GPU1_FREE, and STARTED if the start came within those 5 s; otherwise the first status reading shows it [C51][C55][C53]. A REFUSED line, a FAILED digest line or a non-zero EXIT stops the line under the release's own rule [C08].

## Walk and evidence: what changed since they were written

- WALK is unchanged [C09]. Its last row listed the real 07 receipt content as not exercised [C30]. The receipt probe has now run steps W7 (supervisor test), W8 (receipt check) and W9 (GPU1 compute apps) with the waiter's code on the real 118 files [C18][C19][C20].
- Still not exercised: N3, real training on GPU1, which lies after the spend [C57]. It is the 06/07 entry with the same arguments except seed and card [C09].
- EVIDENCE is unchanged [C10]. Per-epoch training time is not kept by the run [C31]. A read-only PC watcher that reads the line count of `gpu_memory.jsonl` every N minutes would bracket it [C31]; I have not built it.

## Deviations and my errors

1. **WSL incident, mine.** The rehearsal's `setup_tree.sh` deleted the WSL default user's home `/home/thsxw` in the local Ubuntu-22.04, as root, 20 times between 19:35:39 and 19:39:43 [C58][C49][C42]. The raw evidence is `records/INCIDENT_WSL_HOME_01.txt`, named in that note. The content before 19:35 is lost. The repair the coordinator ordered is blocked at its first step: WSL cannot start because the original `ext4.vhdx` is attached to Windows as disk 1, read-write [C43][C44]. I did not detach it. The release path runs from the PC through the 118 transport and does not use WSL [C06][C08].
2. **Plan steps 2, 5 and 6 ran r2 scripts.** The plan names `make_fixture.py`, `run_cases.sh` and `check_cases.py` [C33][C34][C35]. After `make_fixture.py` failed on the PC's Python 3.9.13, E note 01 replaced them by `make_fixture_r2.py`, `run_cases_r2.sh` and `check_cases_r2.py` [C32][C48][C46][C47]. The r2 files differ by the newline fix and the fixture_r2 path; no check item was removed and no expected value changed [C32]. The plan file is unchanged; I wrote no plan addendum.
3. **Order.** Plan steps 7 and 8 (deploy generator; identity probe on 118) [C36][C37] ran at 19:35:44 to 19:35:52 [C40], while step 5 ran (19:35:27 to 19:39:43) [C38][C39] and before step 6. Step 7 reads the launcher files and step 8 reads 118; neither reads rehearsal output [C36][C37].
4. **Inline python.** One diagnostic used an inline `python -c` to print the Python version [C52]. At about 20:57 a stray `python -B -` ran with an empty stdin and executed no code [N01]; it is in the session transcript, not in a record.
5. **Receipt probe r1 not used.** `scripts/receipt_probe118.sh` from `tools/make_receipt_probe.py` was generated but not sent to 118. Its r2 puts nvidia-smi first on 118, per the standing rule, and is the one that ran [C26][C27].
6. **Other line (133).** The DenseTNT 07 solo addendum carries "19:2x" instead of a clock time [C45]. I will disclose it again in the 133 delivery.

## Decisions for the coordinator and the owner

- Gate this package; if it passes, the owner signs the release [C08].
- Per-epoch time: build the read-only watcher described above, or accept the gap [C31].
- The optional throughput pre-step is not in this release [C50]. Including it needs a new config, deploy script and release, and keeps GPU1 idle meanwhile.
- After the signature I run the release's steps 1 to 3 and report the deploy record, the first status reading and, after epoch 1, the first-epoch memory peak on GPU1 [C08][C10].

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DISPATCH_118_SEED08_LAUNCHER_PREP.md | 200c9c2eaf2f69165693c587b504a8cca0ef0c01672a85ece19e46dd16719e38
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\launcher\deploy_ndp08.sh | d6236a9042e9ab872397829373b027b5d8e53fcbfad6387383f2c967275501a5
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\launcher\ndp08_waiter.py | e428e236ef642c97e19f005da1c08edc4b918ce58873e746452951083a4b721c
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\launcher\run_seed08.sh | 2008bd310c969d26a397e23a494df40e6e36a1b6224bfe818ce078e834fb6562
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\launcher\ndp08_config.json | a982992846c8570acf644fd95e526636e121fcf64db4df82a3f4ee8916d3e905
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\tools\remote118.py | bd1d9ca289de9a6aa561f1dffe71c3b47a7bcaa3a4c3d41ee3636f896587d2e1
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\scripts\status_ndp08.sh | a703c27d1535eab90e0d9590a148dd4a03024023c8027f82f095ff47b00a5c1a
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\RELEASE_118_NDP08_GPU1_UNSIGNED.md | c06ce19ffc50a7da0b257778f7131ac788430de46a99f10ad2f40f00e07cf340
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\WALK_NDP08_WAITER_118_20261207.md | 05f0454e9d7dc9a889a85fe1fbb3f700e219f6859781da4d694343518dbfe454
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\EVIDENCE_NDP08_WAITER_118_20261207.md | 3336371730c3ae4bdfb4d6ad48883539af073fdaf344df9f246409fb3ff8a867
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\ACCEPTANCE_PLAN_SEED08_NDP08.md | fb78bbfd61d57ac8cf093f44c990748ababc45104362dc40a0e4c9b3c794dbd7
C12 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\ACCEPTANCE_PLAN_DIGEST.txt | 1 | contains "RECORDED 2026-12-07 19:34:03 +0800 before the first rehearsal run"
C13 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\static_cases_01.txt | regex ^4/4 AS EXPECTED$ | exactly 1
C14 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\static_cases_01.txt | regex ^RESULT PASS$ | exactly 1
C15 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\check_cases_01.txt | regex ^cases present 19/19; checks 180/180$ | exactly 1
C16 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\check_cases_01.txt | regex ^RESULT PASS$ | exactly 1
C17 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\identity_probe118_01.txt | regex "problems": \[\], "seconds": 0\.083, "bytes_hashed": 111064602, "stores": 100 | exactly 1
C18 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\receipt_probe118_01.txt | regex ^CHECK_RECEIPT \{"problems": \[\], "receipt": \{"epoch": 30, | exactly 1
C19 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\receipt_probe118_01.txt | regex ^SUPERVISOR \{"launch": \{"pid": 2493035, .*"alive": false\}$ | exactly 1
C20 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\receipt_probe118_01.txt | regex ^GPU1_APPS \[\]$ | exactly 1
C21 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\receipt_probe118_01.txt | regex ^GPU1_INDEX 1$ | exactly 1
C22 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\launcher\deploy_ndp08.sh | 260 | contains "sleep 5"
C53 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\launcher\ndp08_waiter.py | 274 | contains "say('STARTED', supervisor=ident)"
N01 | nocode | Describes a command I ran by mistake, not what any code of the package does.
C23 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\receipt_probe118_01.txt | regex 2026-12-07 20:17:(09\|11)\.\d+ \+0800 /home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007/formal_20261007(\.complete\.json\|/last\.pt)$ | exactly 2
C24 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\receipt_probe118_01.txt | regex ^1, GPU-911e7491-9515-5b40-860a-2a3e24c60be8, 24 MiB, 0 %$ | exactly 1
C25 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\receipt_probe118_01.txt | regex ^GPU-24d17003-cd42-7adc-fa80-2da689e6f151, 4026837, 21436 MiB$ | exactly 1
C26 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\tools\make_receipt_probe_r2.py | 432485303512b72c9f86c7fc083e3ca007ee606673cb812c5daa54883616903d
C27 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\scripts\receipt_probe118_r2.sh | 39100cc30cea4d28bb787f48cd4d0bcd94d475521c3f0a76728a52024caeaef7
C30 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\WALK_NDP08_WAITER_118_20261207.md | 76 | contains "Real DenseTNT receipt content of 07"
C31 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\EVIDENCE_NDP08_WAITER_118_20261207.md | 26 | contains "not kept by the run"
C32 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\E_NOTE_01_make_fixture.txt | 53ca860a0dc2d59545aa26320a5298ab71139d6b96feb832eb58891b51fe835b
C33 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\ACCEPTANCE_PLAN_SEED08_NDP08.md | 62 | contains "rehearsal/make_fixture.py records/read118_01.txt rehearsal/fixture"
C34 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\ACCEPTANCE_PLAN_SEED08_NDP08.md | 65 | contains "bash rehearsal/run_cases.sh rehearsal/cases_01"
C35 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\ACCEPTANCE_PLAN_SEED08_NDP08.md | 66 | contains "rehearsal/check_cases.py rehearsal/cases_01"
C36 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\ACCEPTANCE_PLAN_SEED08_NDP08.md | 67 | contains "tools/make_deploy_ndp08.py launcher/ndp08_waiter.py launcher/run_seed08.sh launcher/ndp08_config.json"
C37 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\ACCEPTANCE_PLAN_SEED08_NDP08.md | 68 | contains "tools/remote118.py scripts/identity_probe118.sh identity_probe118_01.txt"
C38 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\run_cases_01.txt | 1 | contains "PC_START 2026-12-07 19:35:27 +0800"
C39 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\run_cases_01.txt | regex ^EXIT 0 PC_END 2026-12-07 19:39:43 \+0800$ | exactly 1
C40 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\identity_probe118_01.txt | 1 | contains "PC_START 2026-12-07T19:35:51"
C42 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\INCIDENT_WSL_HOME_01_NOTE.txt | ab48b3ae26ff0ba30827848e14a26830cd6246ab15c473646abe73d33ff4afb0
C43 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\repair_step1_blocked_01.txt | add6976ff3a15ba259264c67bb427eddb550bbc2e24c118baf125cb9c4b26b48
C44 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\repair_step1_blocked_01.txt | 18 | contains "the original WSL disk is attached to Windows itself as disk 1, read-write"
C45 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense07_concurrency\ACCEPTANCE_PLAN_DENSE07_SOLO_ADDENDUM.md | 3 | contains "Written 2026-12-07 19:2x (PC clock)"
C46 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\rehearsal\run_cases_r2.sh | 52a14ebbdabca61020c9293e383c8a2459df84fb05f51edbf3a829e181d97851
C47 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\rehearsal\check_cases_r2.py | 70cf2276c86602aa6e88fcd9e0d2895a4a83cf38167b7c1675c62258375de0e4
C48 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\rehearsal\make_fixture_r2.py | a8331e90ad548e4e9ff382e8bd0498dfb409e439f8bb7451921b8c312e70e7f4
C49 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\rehearsal\setup_tree.sh | 16 | contains "rm -rf /home/thsxw /mnt/renegade /opt/standin"
C50 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\RELEASE_118_NDP08_GPU1_UNSIGNED.md | 15 | contains "the optional throughput pre-step (the config has no"
C51 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\RELEASE_118_NDP08_GPU1_UNSIGNED.md | 40 | contains "RECEIPT_OK and possibly STARTED"
C52 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\E_NOTE_01_make_fixture.txt | 10 | contains "with an inline `python -c`"
C55 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\ACCEPTANCE_PLAN_SEED08_NDP08.md | 56 | contains "the likely real order, receipt and supervisor end before the deploy"
C57 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\WALK_NDP08_WAITER_118_20261207.md | 72 | contains "N3 real training on GPU1"
C58 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\INCIDENT_WSL_HOME_01_NOTE.txt | 7 | contains "It ran 20 times between 19:35:39"
C60 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense07_concurrency\records\receipt_check_08.txt | regex ^COMMAND .*ls -l --time-style=full-iso /home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007/formal_20261007/last\.pt /home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007/formal_20261007\.complete\.json"\]$ | exactly 1
C59 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep\records\receipt_probe118_01.txt | regex ^SERIAL_COMPLETE formal$ | exactly 1
```
