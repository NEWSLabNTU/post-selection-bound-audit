# CL1266 | Selected precision comparison on 139
Tier 2 - Withhold conclusions on any refusal or incomplete binding.
Action: run T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\link.py

CL635 release, research-core and research-analysis, v6 [C01][C02][C03][C04][C05][C06][C07][C08][C09][C10][C11][C12][C13][C14][C15][C16][C17][N01].
Use the original logged link for stage once and view for monitoring [C02][C03][C06]. Before placement and activation on 139 verify original dependencies and selected shards individually against the pinned lists and manifests [C03][C07][C10][C11][C12][C13][C14][C15]. Use a new exclusive root and one tmux job with a shared GPU0 deadline under 60 minutes [C03][C04]. Stop on any refusal or mismatch [C01][N01].
The recorded draw has no overlap with the four fixed windows and covers 68 windows with 38,550 actions [C08][C09][C10][C11][C16]. The two late 08 windows and the 06 case are outside scope [C01][C17]. No substitution [N01].
Use the original block and single placements, highest precision with both TF32 switches disabled, and the three specified contrasts against stored outputs [C01][C05]. No matched timing for this draw was identified [N01]. Time both original and highest settings on these same actions with synchronization around adapter forward, including first calls and excluding input preparation [C05]. Preserve exact winner gaps and report partial coverage on interruption [C05][N01]. No formal work or scoring [C01][N01].

```access
READ | pc | T5\cl1266_mtr_womd_highest_139
READ | pc | T5\cl1254_139_mainline_candidates
READ | pc | T5\cl1244_mtr_womd_formal_single_compare
READ | pc | T5\cl1239_mtr_position_length_241
READ | pc | T5\cl829_mtr_formal_training_entry\exec
READ | pc | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\*
READ | 139 | /var/tmp/thsxw_mtr_womd07_139_20261210
READ | 139 | /var/tmp/thsxw_mtr_womd08_139_20261212
READ | 139 | /home/thsxw/cl1244_mtr_pair_v1
READ | 139 | /home/thsxw/cl1254_mtr139
WRITE | 139 | /home/thsxw/cl1266_mtr139_highest
```

```claims
C01 | sha | T5\cl1266_mtr_womd_highest_139\DISPATCH_CL1266_MTR139_HIGHEST.md | 7a5e9b0e95dc07cb917baf069c3cb36ee2199199e5d14d0db16ea6e097936151
C02 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\link.py | 579f82766a16ebddac37068bdb388d6f5aabd70e221eb1e3487d2904502066a8
C03 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\stage.sh | 1d98fbf026e90f1e8800cecc2e4897e67812b2bab83782f9873a076aa92553b0
C04 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\run.sh | 402988846c263fb2b06b38f56b3ec3e98c089432702d3a1bb0c4128a0161667d
C05 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\highest.py | 2bc3ea1128bdf3e4f130329cd0c740dacf11fa1ad1122ae6990805c3f5e3d546
C06 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\view.sh | cdd1ffaee11d4bfdb537fbf3f756250f00094c22850032afc287051503e78c69
C07 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\pins.py | 45fe34ac8d3d78c3913c6418e05c19c48582e9744989f75efe6c1df96eda5d9f
C08 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\draw.py | 73f3215b67b7aaf531eec2222df87e889951814fa0b55d40cbf0bb7bbcb8bc5b
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\draw.json | 789cf0eb9344f0938755453c750270a37a392828fdf96b3caebbde473f397b44
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\07.checked | 7a0ee6f61c991a1e67765beb081e2a51b245deb72b117ea05dcbfbbcedd0a1e3
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\08.checked | e1ae67429a70dd1820dfe5b4c9111dda8b8d3c8dee4e7abba4aa5b44a9917b7b
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\env.sha256 | a44abd390e3965f453facd0911e899dd7fcecebb55a1b556569c94d809266034
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\tools.sha256 | 8d2cc57c505518befb9def10bdf86eb79dd3443df21a8934109a5321dccad590
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\inputs.sha256 | 5bfaa1894bf1618c5c356836cfdb2b2b08df5c944f2d5a814fd02cfed7901e15
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\files.sha256 | 6f0da3d88adb96efb4f572475c9b9a5cfae06783e1713cbce531fdeb68084f51
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\selected.json | 179a7a91fea30ffcc8de3304c452509a4b1df51523ba5ba5e1b57020e77607a2
C17 | sha | T5\cl1239_mtr_position_length_241\REPORT_CL1239_POSITION_LENGTH.md | ac5db3ad6c49aa1c133460cfdd436bddd3334619f81651f893d9ec66ee103c7c
N01 | nocode | Scope, decision and limitations
```
