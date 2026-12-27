# CL1254A | Four selected placements on 139 GPU0
Tier 2 - Preserve failed checks and withhold replay on any integrity failure.
Action: run T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\link.py

Research-core and research-analysis, CL635 release, v6. [C01][C02][C03][C04][C05][C06][C07][C08][C09][C10][C11][C12][C13][C14][C15][C16][C17][C18][N01]
CPU exit and coverage are recorded in finalcpu_139.out. The dispatch and C29 define the two maxima per seed, in original order. The scope is the four distinct rows in selected.json [C06][C19]. Historical coordinate failures stay recorded. No evaluation, formal run or transfer of prediction inputs [C01][C02][C03][C04][C05][C06][N01].
Use link.py stage 139 placement once. Compare pinned dependencies on 139 before writing, after placement and before each seed. The environment baseline is the original on-host MTR runtime, with production identities, training chain and separate input and prediction pins. Server tmux runs both seeds sequentially, with one shared wall budget under 30 minutes including checks. Cache paths are confined to the diagnostic root. No other process is controlled [C01][C02][C03][C04][C05][N01].
Reuse recorded S4b and the original constructor through adapter creation. Rebuild the original block and single row. Compare every returned field bytewise, stop on mismatch. Exchange the target with row zero or the last other row, with the multiset preserved. Compare each observed run to its unobserved counterpart. Record the first difference among agent and map MLP outputs, valid token attention, fusion and prediction heads. Align by point masks, valid token offsets and query ordinal. No replacement, no inference about unobserved operators [C01][C02][C03][C04][C05][N01].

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
C03 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\stage.sh | 6dacc316b058d4ab356f2938ff2f9a503ba86b89cf70066343ecb3f4517d84a7
C04 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\gpu2.sh | dc8c04f01b58708fbec7f16cfa6993a553dcaeefe45331ad87befe03eb73fe74
C05 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\replay.py | aa79fadef1931b96a447c5d0f9557ed90893a0d1c1c15999c2dbe68ad0b15e06
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\selected.json | 179a7a91fea30ffcc8de3304c452509a4b1df51523ba5ba5e1b57020e77607a2
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\finalcpu_139.out | a9b7ffc3a5c23cbed08092909ee75bb4910533214a5208cece57e0af6c2c4b35
C08 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\gpuview.sh | 18838ba8ffdec22fecc7b35a98db85c542879cf2f8d1a5fa93b89bcf9a79c9e5
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\history.sha256 | d8f05dbee33e2deb6d29bc3d3a35d74c4442a23e3e1e729342bac0b5576cca10
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\pred.sha256 | ef4e6413c56ea51c47a71b4344703f3ea3f71081d2dbe4f9dfc5cc551c229924
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\env.sha256 | a44abd390e3965f453facd0911e899dd7fcecebb55a1b556569c94d809266034
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\tools.sha256 | 8d2cc57c505518befb9def10bdf86eb79dd3443df21a8934109a5321dccad590
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\gpu_files.sha256 | b81a4a0143dc727ceadf6183108a5477e8aa69dcd8893e6797bda8908f222de9
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\inputs.sha256 | 5bfaa1894bf1618c5c356836cfdb2b2b08df5c944f2d5a814fd02cfed7901e15
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\pinned_139.out | 1dd6adf05a98bdda6f102e7cc29b1c55600d5f3e805f03e9220629d326b922b2
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\env1_139.out | 5c0226f99941e71bff28aad256405b380ea598ccbee2a369ca93f526147316b4
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\bound1_139.out | 3dc5dc40c733fd9154788039f2c3c8d64e9f00d9ad00a71e710fe11c56032fb5
C18 | sha | T5\cl1254_139_mainline_candidates\ADVICE_CL1254_139_LOCAL_WORK.md | ef067f461f6083217b8396c53bde2ec7beab8ee7b5a2a62c905437861ce7d1fd
C19 | line | T5\cl1254_139_mainline_candidates\DISPATCH_CL1254A_MTR139_r2.md | 12 | contains "at most four cases"
N01 | nocode | Scope and intended checks
```
