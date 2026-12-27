# CL1275 | Read original predictions on 139
Tier 2 - Stop on failed identity, scope or route checks.
Action: run T5\cl829_mtr_formal_training_entry\exec\cl1275_existing\link.py

CL635 release, research-core and research-analysis, v6 [C01][C02][C03][C04][C05][C06][C07][N01].
Use python -IB link.py read 139 original once with the original authenticated logging and fixed source on standard input [C01][C02][C03][C04]. Only CPU, no host writes, model, evaluation inputs or new prediction [C01][C03][C04][C08]. Read the original 68 paired shards by draw and production digest, keeping fixed and random groups separate [C04][C05][C06]. Compare aligned queries, respective winners, ordered six and shared identities with strict thresholds and both winner gaps [C04]. Highest paths were transient and those comparisons stop at identification bounds [C07][N01].

```access
READ | pc | T5\cl1275_mtr_existing_precision
READ | pc | T5\cl1273_wayformer_full_standin\OWNER_CL1273.txt
READ | pc | T5\cl829_mtr_formal_training_entry\exec
READ | pc | T5\cl1244_mtr_womd_formal_single_compare
READ | pc | T5\cl1266_mtr_womd_highest_139
READ | pc | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\cl1275_existing\*
READ | 139 | /var/tmp/thsxw_mtr_womd07_139_20261210
READ | 139 | /var/tmp/thsxw_mtr_womd08_139_20261212
READ | 139 | /home/thsxw/cl1244_mtr_pair_v1
READ | 139 | /home/thsxw/cl1254_mtr139
READ | 139 | /home/thsxw/cl1266_mtr139_highest
```

```claims
C01 | sha | T5\cl1275_mtr_existing_precision\DISPATCH_CL1275_MTR139_EXISTING_r2.md | f018867ffe8655137b809ed729bb1d2018daab399f37057e6bf9ed309692e414
C02 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1275_existing\link.py | 579f82766a16ebddac37068bdb388d6f5aabd70e221eb1e3487d2904502066a8
C03 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1275_existing\read.sh | d9729c14a0cd97a60c7caa9959c6ec7a963ca83998ab2379abe895a282387842
C04 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1275_existing\compare.py | 028d7fb1a1579a2809f824a8a2669017d71e589c8d803f5864c86abc3bcdfbd3
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\draw.json | 789cf0eb9344f0938755453c750270a37a392828fdf96b3caebbde473f397b44
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\inputs.sha256 | 5bfaa1894bf1618c5c356836cfdb2b2b08df5c944f2d5a814fd02cfed7901e15
C07 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\highest.py | 2bc3ea1128bdf3e4f130329cd0c740dacf11fa1ad1122ae6990805c3f5e3d546
C08 | plan | CL1275.CPU.NoWrite
N01 | nocode | Scope, decision and limitations
```
