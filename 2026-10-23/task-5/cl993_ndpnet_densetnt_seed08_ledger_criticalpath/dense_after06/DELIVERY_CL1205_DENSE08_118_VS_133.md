# DenseTNT 08 on WOMD | CL1205 | 118 vs 133
Tier 1 - A wrong table can misdirect the baseline decision. The source ledgers remain in place.
Action: read-only

Full table [outputs/TABLES_08.txt](outputs/TABLES_08.txt) and original comparison output [C01][C02][C23]. Compare the six modes over the first 30 frames, with the 133 relay input released in CL1181 [C07][C08][C09][C10].
Shard inventory from the original per-shard checks [C03][C04][C22]. Launch and terminal records [C05][C06][C21]. Existing controls [C24].

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\TABLES_08.txt | 1f84d713bf6cd81a2301b0bf4e27b4dc754b23df06e23c7b25d540153e7a4b65
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\result_08.json | 74c8208bf18555368ea7ab9887622e4f84d973de9b0138f3cb5ac22e811c3f0e
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\INVENTORY_08.csv | cf7a9fec9ba2b1b39c801f7d35a04697043f8291ec7cc4ed5ec31d8fa7ec131b
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\inv08_20261215024120 | 2cb84590c8f8af44c966eaa1f7c89f79d813bffdc942943b39d09a25d04b7563
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\start08_20261215024128 | 2f1fc44f20beea22d964634fd9099e108dd055465b46aa69365d3cef6378065a
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\state08_20261215024506 | e735578af8cab922e3bd7cd6f3c055502946410258850dfc536e921f17080d48
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\code\compare_main_133.py | 6435a53b798a02592bf56224a95456d8d78ee5f28a12f8340920db5e2cc50334
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\scripts\compare118_08_01.sh | dc5154ce5eeff720676bf82c6724c17edf9b1c89bab56ac87076ecc485c86ad7
C09 | sha | T5\cl1205_dense_noise_118_conditional_ruling\RULING_CL1205_DENSE118_OWNER_CONDITIONS.md | 6b143d7d9eb0cbc82a2cfb2dca6ebde1e98fa0da1937a070ce7b7e603d72fe4d
C10 | sha | T5\cl1181_release_118_read_cl1156_relay_and_243_order\RELEASE_CL1181_118_READ_CL1156_RELAY_AND_243_ORDER.md | d8c92253b30ceba868be7be252c18000b6b315a32a06ce694bea0a48d3e3bac9
C21 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\state08_20261215024506 | regex ^COMPARE_END 0  | exactly 1
C22 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\inv08_20261215024120 | regex  SHARD_CHECK 20261008_s.* rc=0$ | exactly 12
C23 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\TABLES_08.txt | regex ^TYPE all rows 3299254 windows 5858 .* over3_rows 11416 over3_windows 1395 choice 0  | exactly 1
C24 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\state08_20261215024506 | regex ^  .[a-z0-9_]+.: .fails as required | exactly 7
```
