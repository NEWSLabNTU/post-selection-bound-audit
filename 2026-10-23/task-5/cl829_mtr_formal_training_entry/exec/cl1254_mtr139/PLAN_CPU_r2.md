# CL1254A | Historical pair integrity on 139
Tier 2 - Preserve failed checks and withhold replay on any integrity failure.
Action: run T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\link.py

Research-core and research-analysis, CL635 release, v6. [C01][C02][C03][C04][C05][C06][C07][C08][C09][C10][N01]
CPU only. link.py cpu 139 start, then status with unique receipt names. Use strict SSH and one server tmux. Pin the CL1244 runtime, metadata and origins on 139 before placement and again at launch. Verify each selected shard before use. Preserve all failures [C01][C02][C03][C04][C05][N01].
Compare 07 and the first 3645 windows of 08 only. Reject any mismatched digest, window, key, input, identity, nonfinite output, probability sum outside 1e-6, wrong first maximum or unreachable change. Check coverage and changes against the 139 pairs in C07 of the dispatch. Save each action maximum, changed margins and per-seed extremes, breaking ties in original order. Coordinate exceedances are observations. No model or GPU. Replay requires its own gate and successful integrity review [C11] [C01][C02][C03][C04][C05][N01].

```access
READ | pc | T5\cl1254_139_mainline_candidates
READ | pc | T5\cl1244_mtr_womd_formal_single_compare
READ | pc | T5\cl1239_mtr_position_length_241
READ | pc | T5\cl1245_mtr_womd_primary_path_draft
READ | pc | T5\cl829_mtr_formal_training_entry\exec
READ | pc | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md
READ | pc | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md
READ | pc | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md
READ | pc | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\*
READ | 139 | /var/tmp/thsxw_mtr_womd07_139_20261210
READ | 139 | /var/tmp/thsxw_mtr_womd08_139_20261212
READ | 139 | /home/thsxw/cl1244_mtr_pair_v1
WRITE | 139 | /home/thsxw/cl1254_mtr139
```

```claims
C01 | sha | T5\cl1254_139_mainline_candidates\DISPATCH_CL1254A_MTR139_r2.md | de1a26eb7e89392894066751992f2487eca9732804880d5dff1294f9ef91ed43
C02 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\link.py | 579f82766a16ebddac37068bdb388d6f5aabd70e221eb1e3487d2904502066a8
C03 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\cpu.sh | edec7384cb6acc7ab8a225939e5aca94b59da59e053582e821ead5e4558e0095
C04 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\audit.py | db6f084af1d58d95b9a29f0205a7eafbdbcb47e108e6415102c7d3dd4b7b7e28
C05 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\run.sh | 798994fd40e182d3f1e357e0eb308b1b8f3aea75118ca173a9fcd157960482e3
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\inputs.sha256 | 5bfaa1894bf1618c5c356836cfdb2b2b08df5c944f2d5a814fd02cfed7901e15
C07 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\status.sh | 17212a5e6ad3622796688571a055d1cc5c11f23bd084dd562003e0634e2f56b6
C08 | sha | T5\cl1244_mtr_womd_formal_single_compare\deployment_139.txt | 45cb3872ac4931af2aca10009cbd4ad7ccdbbe8bc64041051813c26eb9aeda02
C09 | sha | T5\cl1244_mtr_womd_formal_single_compare\TABLE_CL1244_SOURCES.tsv | 552120e70d9629c131827bb1e42f990168e50ab96273df9e0ff7c2e5717df5f4
C10 | exec | T5\cl1244_mtr_womd_formal_single_compare\pair44.py | 01edd0b72001fb1c3e051dddc1bc67c09bf38e1b9645a93d388df69ec888e7a3
C11 | line | T5\cl1254_139_mainline_candidates\DISPATCH_CL1254A_MTR139_r2.md | 13 | contains "Only if integrity passes"
N01 | nocode | Scope and intended checks
```
