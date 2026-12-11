# Critical path update: WOMD noise rows, DenseTNT hours at the 07 ledger rate

Tier 1 - if a number here is wrong the owner sizes the WOMD noise range on a wrong time and a card waits or two lines collide; recovered by recomputing from the saved scripts before any noise run.
Action: none

Written 2026-12-07 23:22 by the NDPNet/DenseTNT coordination session. It supersedes the duration cells of rows N0, N1 and N2 in section 3 of `CRITICAL_PATH_NDPNET_DENSETNT_20261206.md` [C02]; that file is not changed. Recorded on the coordinator's acceptance of 59.3 h per seed, range 49.8–175.5 h [C03]. Hours are estimates: forwards divided by a measured main-ledger rate on 133. No noise entry exists yet.

| Row | Forwards per seed | DenseTNT hours per seed (59.03/s; range over measured host states) | NDPNet |
|---|---|---|---|
| N0 noise entry | — | design page `DESIGN_N0_NOISE_ENTRY_20261207.md` [C16]; code, local checks and the first hour on 133 not started | same |
| N1 reading subset: N1 and N1b at 0.1 m, N2 at 0.01 and 0.1 m | 12,591,428 [C04] | 59.3 h (49.8–175.5 h) [C04][C05][C06] | cannot estimate: no NDPNet ledger has run |
| N1g (new) zero-amplitude gates R and V | 6,295,714 [C07] | 29.6 h (24.9–87.7 h) [C07][C08][C09] | cannot estimate |
| N2 remaining amplitudes: N1 and N1b at 0.3, 1.0, 3.0 m | 17,978,760 [C10] | 84.6 h (71.2–250.6 h) [C10][C08][C09] | cannot estimate |

- Row N1g was missing from the 12-06 table. The registered zero-amplitude checks R and V cost about two ledger-scale passes per seed [C11] and come before any truth read; they are not inside the 59.3 h.
- Three DenseTNT seeds on one card: reading subset plus gates 266.6 h = 11.1 d; with the three larger δ 520.4 h = 21.7 d [C12].
- Disk: reading subset plus gates at the main row size is 165.8 GB per seed [C13]; 133's `/mnt/p5plus` had 126,842,855,424 B free at 22:20:22 while the 07 ledger was still growing [C14][C15]. The design page section 2 treats this.
- Range ends: 70.17/s is the 06 ledger after 01:16, 19.93/s the 06 ledger with card and CPU shared [C05][C06]; the gates and remaining-amplitude rows use the same two rates [C08][C09].

```claims
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\CRITICAL_PATH_NDPNET_DENSETNT_20261206.md | 89850ec603aa874cf8c4d8790a4b5bcf1d4673771346df62bdc55af6d660c640
C03 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\records\COORDINATOR_MSG_20261207_N0.txt | 2 | contains "说明接受，按每颗 59.3 小时（范围 49.8–175.5）记入关键路径"
C04 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\N0_FORWARDS_20261207.txt | regex ^TOTAL reading subset: 12,591,428 forwards = 3\.8164 main ledgers; 59\.3 h per seed | exactly 1
C05 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\LEDGER_TOTAL_DENSETNT_06FULL_LATE.txt | regex ^DenseTNT rate 70\.17 fwd/s: per seed main 13\.1 h, subset 49\.8 h, rest 71\.2 h | exactly 1
C06 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\LEDGER_TOTAL_DENSETNT_06FULL_SHARED.txt | regex ^DenseTNT rate 19\.93 fwd/s: per seed main 46\.0 h, subset 175\.5 h, rest 250\.6 h | exactly 1
C07 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\N0_FORWARDS_20261207.txt | regex ^TOTAL zero-amplitude gates: 6,295,714 forwards = 1\.9082 main ledgers; 29\.6 h per seed | exactly 1
C08 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\N0_RANGE_OPTIONS_20261207.txt | regex ^rate 70\.17 fwd/s \(06late\): per seed gates 24\.9 h; option A 74\.8 h; option B 145\.9 h; difference B-A 71\.2 h$ | exactly 1
C09 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\N0_RANGE_OPTIONS_20261207.txt | regex ^rate 19\.93 fwd/s \(06shared\): per seed gates 87\.7 h; option A 263\.2 h; option B 513\.8 h; difference B-A 250\.6 h$ | exactly 1
C10 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\N0_FORWARDS_20261207.txt | regex ^TOTAL remaining amplitudes: 17,978,760 forwards = 5\.4493 main ledgers; 84\.6 h per seed | exactly 1
C11 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 24 | contains "零幅核对合计每颗种子约两次账本量级的前向"
C12 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\N0_RANGE_OPTIONS_20261207.txt | regex ^rate 59\.03 fwd/s \(07solo\): three seeds option A 266\.6 h = 11\.1 d; option B 520\.4 h = 21\.7 d; difference 253\.8 h = 10\.6 d \(one card\)$ | exactly 1
C13 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\N0_FORWARDS_20261207.txt | regex ^TOTAL reading subset \+ gates: 18,887,142 forwards = 5\.7247 main ledgers; 88\.9 h per seed; 165\.8 GB at the main row size$ | exactly 1
C14 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense07_concurrency\records\server_13_both.txt | 8 | contains "available_bytes": 126842855424"
C15 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense07_concurrency\records\server_13_both.txt | 8 | contains "start": "2026-12-07T22:20:22"
C16 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\records\COORDINATOR_MSG_20261207_N0.txt | 2 | contains "下一步请交一页噪声入口 N0 的设计"
C17 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\tools\noise_forwards_n0.py | 8ded237640d8a58494d0f8f729fe8392bf58e0ee5e7ade1e19d5b6edeb6c5508
C18 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\tools\noise_range_options_n0.py | 45f7db3688d908fb6bf46706dc8cbc550d86ab3ae30a9f31311e5f4890ea4dc5
```
