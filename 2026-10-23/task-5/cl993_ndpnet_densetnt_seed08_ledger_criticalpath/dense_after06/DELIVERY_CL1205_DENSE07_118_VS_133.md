# DenseTNT 07 on WOMD | CL1205 | 118 vs 133
Tier 1 - A wrong table can misdirect the baseline decision. The source ledgers remain in place.
Action: read-only

Full table [outputs/TABLES_07.txt](outputs/TABLES_07.txt) and original comparison output [C01][C02][C23]. Compare the six modes over the first 30 frames, with the 133 relay input released in CL1181 [C07][C08][C09][C10].
Shard inventory from the original per-shard checks [C03][C04][C22]. Launch and terminal records [C05][C06][C21]. Existing controls [C24].
Seed 06 inventory and original check records [C11][C12].

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\TABLES_07.txt | fff5d186d30771637b365f66ce56ca5c6fded456cfc72913746e0d1b983f8ae1
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\result_07.json | 51ad9c2e770cad212e494d19350f177ea48be128d00dd783ea6c35c9bfe64d59
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\INVENTORY_07.csv | adc38b2e0d5ca4db70aacc0609f9487f2b160c8bd50938e28eb1af93fd92387e
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\inv07_20261214222512 | 844f5a4b69c3df7481157889a8ea1b700047bf07b249194a032f8d25ba22015a
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\start07_20261214222540 | 3f52f2495a11c51dc10c705da147a5d840b8682612922d80e46bf4d874158e8c
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\state07_20261214222843 | fa687f0d6b2fc423a4425d755ab2b6d73d186013d4f14e1e2358ecc0561353a8
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\code\compare_main_133.py | 6435a53b798a02592bf56224a95456d8d78ee5f28a12f8340920db5e2cc50334
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\scripts\compare118_07_01.sh | 8b57354729aa5f97375db09b2b8d7dd9e0db63020fa0a615159d40eb07f46875
C09 | sha | T5\cl1205_dense_noise_118_conditional_ruling\RULING_CL1205_DENSE118_OWNER_CONDITIONS.md | 6b143d7d9eb0cbc82a2cfb2dca6ebde1e98fa0da1937a070ce7b7e603d72fe4d
C10 | sha | T5\cl1181_release_118_read_cl1156_relay_and_243_order\RELEASE_CL1181_118_READ_CL1156_RELAY_AND_243_ORDER.md | d8c92253b30ceba868be7be252c18000b6b315a32a06ce694bea0a48d3e3bac9
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\INVENTORY_06.csv | c9cad9aedd4f9ad8313085ace9a708230434ae3a9b4e855f43b4a3c202320d43
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\inv06_20261214212612 | 058ec3d2cf69be84e5111c2b6f94f33724d39b4f6537a994c09731ae6f5e628c
C21 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\state07_20261214222843 | regex ^COMPARE_END 0  | exactly 1
C22 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\inv07_20261214222512 | regex  SHARD_CHECK 20261007_s.* rc=0$ | exactly 12
C23 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\TABLES_07.txt | regex ^TYPE all rows 3299254 windows 5858 .* over3_rows 5794 over3_windows 1096 choice 0  | exactly 1
C24 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\state07_20261214222843 | regex ^  .[a-z0-9_]+.: .fails as required | exactly 7
```
