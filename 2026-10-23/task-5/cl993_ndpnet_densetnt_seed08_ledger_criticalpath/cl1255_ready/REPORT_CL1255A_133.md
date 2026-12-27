# DenseTNT 08 | CL1255A original host diagnosis on 133
Tier 1 - The selected keys cannot establish whole-ledger or cross-host identity. Preserve the records.
Action: read-only

## Result

All 47 selected actions from 34 windows matched the original 133 rows. All six native modes in order matched by little-endian float64 bytes for the first 30 frames, all six raw scores matched by bytes and the first-choice indices matched by integer value. Maximum absolute coordinate difference was 0 m and maximum absolute score difference was 0 [C01][C05][C07][C08][C60][C61][C62][C63].

| Group | Replayed | Exact combined | Evidence |
|---|---|---|---|
| D global coordinate maximum | 1 | 1 | [C05][C61] |
| R mean first-choice distance above 1 m | 18 | 18 | [C05][C62] |
| S0 original over-list | 28 | 28 | [C05][C63] |

No previously covered keys identified, none substituted or repeated. The first two were the global coordinate maximum and the largest R first-choice mean. There were no omitted candidates or missing manifest items [C01][C05][C08][C09][C13][C64][C65][C66]. The priority sample and original ledger are specific to this host. No claim for other rows, later frames, other machines or a noise baseline [C15][N01].

## Execution

The first PC plan lacked two claim tags. Its refusal is retained. The corrected plan passed before staging [C01][C02][C14]. On 133, all 26315 original pins and six newly placed files matched prior to activation. Total 26321 matches, zero missing, conflicts or unchecked items within this manifest. Verification times and GPU UUID are bound in the receipts [C03][C04][C06][C10][C11][C65][C67]. The original environment was used in place. Only the diagnostic directory received new server files [C01][C03][C04][C07][N01].

One tmux job ran from 12:13:27 to 12:13:31 on 2026-12-15 at UTC+08. Wall time was about four seconds at log resolution. The activation check began at 12:12:01. The job ended with exit code 0. The terminal record includes the server log digest and the individual comparison results. The local report builder verified the captured log against that digest [C04][C05][C12][C13][C68].
```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1255_ready\PLAN_CL1255A_133_r2.md | f1b0ee3d3f3a40030c2e6344a3b6ee4322a3f5a8c591f8eb5acbf7853a9b2943
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1255_ready\CLAIMS_PLAN_CL1255A_133_r2.txt | fa625500efd2975b938a13c9e338176b621615f8676811ca18b1b0a893013e21
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1255_stage01 | 60a269005fa9125a2be70660c6273e441270ce4ae4500b3c12d6eab0d43f9ae8
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1255_start01 | 9ae0b78d380a2a3614882767063b45fcc7098f4af989b68463ed636cc3aceffc
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1255_status01 | 1815c108cb1fe5f5f1f49086cc39a84796424192e43a7279af6695fe08640e9c
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1255_ready\active.tsv | 624e27540f8f205af56685f3df8fea1dd0e479cfdad0a2ed7921bb9cedb45bed
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1255_ready\replay.py | 0a295ec70647337f1c2d36e62ce62722c39f2f6510ecc5d18fb148dbc11192ce
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1255_ready\selected.json | 2fd18ccdc309150d3461e16a8f0c1854b67cb09d2cc0f58108e2b6f4766ad12d
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1255_ready\prior.json | b7f464e39ec41062e735a03d6f67485afd905a1e372b4b757eb6ae8803d106ff
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1255_ready\original.sha256 | 33a248ce11a945687f5783082f2c73d41d8aa0e7f301d1015130de25d801478a
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1255_ready\job.sha256 | 320388fed16d3139df02ac808ad40bc0ffc6c0eaadd2ab5717739f914f5fd81c
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1255_ready\status.sh | a9fe5e47e250cf20b5400cd02464df5bd3c480a4461e31ab4982a622a5a5a0bb
C13 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1255_ready\finish.py | 1776f8fef88e5fc3692bfc5a5611c1d9484b674e6381a42a88e5f5845a2ad92e
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1255_ready\CLAIMS_PLAN_CL1255A_133.txt | 6af6bb55b71c37fb1924d14e37c6d569dcb62d5ca9b55e6c573a4cac88390acd
C15 | sha | T5\cl1255_dense08_133_reproduction\SUPPLEMENT_CL1255A_OWNER_r2.md | e086cdad8b0933d5dc3c43ac38d1b9e51bdd746d6737768439fd5ece9f08484a
N01 | nocode | Scope, review of prior evidence, decisions and estimated duration
C60 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1255_status01 | regex ^COMPLETE 47$ | exactly 1
C61 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1255_status01 | regex ^RESULT .*"group": "D", "xy_equal": true, "scores_equal": true, "top_equal": true, "max_xy": 0[.]0, "max_score": 0[.]0, | exactly 1
C62 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1255_status01 | regex ^RESULT .*"group": "R", "xy_equal": true, "scores_equal": true, "top_equal": true, "max_xy": 0[.]0, "max_score": 0[.]0, | exactly 18
C63 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1255_status01 | regex ^RESULT .*"group": "S0", "xy_equal": true, "scores_equal": true, "top_equal": true, "max_xy": 0[.]0, "max_score": 0[.]0, | exactly 28
C64 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1255_status01 | regex ^BEGIN  | exactly 47
C65 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1255_ready\active.tsv | regex MATCH | exactly 26321
C66 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1255_status01 | regex ^BEGIN 1 R$ | exactly 1
C67 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1255_start01 | regex ^MATCH 26315$ | exactly 1
C68 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1255_status01 | regex ^END rc=0  | exactly 1
```
