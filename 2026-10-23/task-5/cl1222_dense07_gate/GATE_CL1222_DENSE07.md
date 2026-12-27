# CL1222 | CL1205 · 07 原表签收，未放行 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-14 22:33 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

已核，已收比较表。按实际提交的七项文件逐一比对 SHA256，交付报告匹配最终 _2 回执，首份根目录设置错误的拒绝记录保留。原比较 22:28:08 退出 0，七项控制在原结果中均为符合预期。以下为本机对交付表、输出和算法定义的交叉核对，未重做前向或重跑比较 [C01][C02][C03][C04][C05][C06][C07][C10][C11]。

| 系统 | 行 | 超 1 mm 行 | 超 1 mm 窗 | 首选不同 |
|---|---:|---:|---:|---:|
| 06 | 3299254 | 5071 | 1147 | 0 [C08] |
| 07 | 3299254 | 5794 | 1096 | 0 [C01][C02] |

复算 07，四类超限行 16 + 246 + 5208 + 324 = 5794。较 06 多 723 行，少 51 窗。窗按全体去重，不能加总各类窗数。超限按前 30 帧六模态坐标最大绝对差。只记录，不作效果解释。08 仍需完整原表核验。未写 BASELINE，不放正幅作业，不改变 CL1205 的跨机参照披露条件 [C01][C02][C08][C09][C11][N01]。

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\TABLES_07.txt | fff5d186d30771637b365f66ce56ca5c6fded456cfc72913746e0d1b983f8ae1
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\result_07.json | 51ad9c2e770cad212e494d19350f177ea48be128d00dd783ea6c35c9bfe64d59
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\INVENTORY_07.csv | adc38b2e0d5ca4db70aacc0609f9487f2b160c8bd50938e28eb1af93fd92387e
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\DELIVERY_CL1205_DENSE07_118_VS_133.md | bb27368153589d2f2bda247dab64e5c9ee6deedef0fd2ea8348d0bd8bfb77e55
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\CLAIMS_DELIVERY_CL1205_DENSE07_118_VS_133_2.txt | 6580dc791d83e90c2d702e036024d0d574eef9b9354577525f0ad98ddb92203f
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\INVENTORY_06.csv | c9cad9aedd4f9ad8313085ace9a708230434ae3a9b4e855f43b4a3c202320d43
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\CLAIMS_REFUSED_ROOT_CL1205_07.txt | f7ecf52a72ffaa57ad4fed3af18d3b1a4ca679864bdcdbbe5caf1bba01117dbc
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\TABLES_06.txt | 659983f6f193d0ee16ad0c84fc944753670ae2960d53ef280a6ed439bb1dc0e1
C09 | sha | T5\cl1205_dense_noise_118_conditional_ruling\RULING_CL1205_DENSE118_OWNER_CONDITIONS.md | 6b143d7d9eb0cbc82a2cfb2dca6ebde1e98fa0da1937a070ce7b7e603d72fe4d
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\state07_20261214222843 | fa687f0d6b2fc423a4425d755ab2b6d73d186013d4f14e1e2358ecc0561353a8
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\code\compare_main_133.py | 6435a53b798a02592bf56224a95456d8d78ee5f28a12f8340920db5e2cc50334
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
