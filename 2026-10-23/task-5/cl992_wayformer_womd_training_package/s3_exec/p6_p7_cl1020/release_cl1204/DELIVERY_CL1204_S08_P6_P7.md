# Wayformer WOMD 20261008 | P6 landed and P7 PC package ready for review [C01][C21]
Tier 1 - A binding error would delay the chain. Hold the package and preserve all evidence.
Action: none

Written 2026-12-15 10:12 Taipei for 科研（9） under CL1204, CL1236 and the preview gate, active skills CL635 and reviewer tools v6 [C23][C24][C25].

## P1 and P6 [C17][C18][C19][C20][C21][C26]

The finished run reached epoch 150 and step 570150. The checkpoint was rehashed on 142. SSH timeouts first affected the 241 space query and then the 142 export. The original relay reconnected before any payload was received. No duplicate relay or partially received block was needed. The transfer passed the PC checks and 241 readback of six blocks and 33 files at /mnt/evo/thsxw/womd_eval/wf_p6_cl1020/s08. The last space reading was 87631437824 available bytes [C01][C17][C18][C19][C20][C21][C26].

## Reviewed inputs and final package [C01][C02][C22]

PC invocation from the package directory was python -I -B -X utf8 -u release_cl1204/generate.py after DONE. The transcript records all child invocations. The preview index lists preparation code, independent steps, input bindings, check copies and diffs. No generator edits or repeat trials [C01][C03][C07][C22][C25][N01].

- Main pause, start and resume point to the completed waiter_s07_later and its release. Steps one and three match the independent 08 bytes. The later step and re-arm watch the 08 chain with no successor for re-arm [C01][C08][C09][C10][C11][C12][C25].
- The PC checks passed M-6 9/9, Z 11/11, main packed comparison 5/5 and later packed comparison 4/4. Negative controls and stand-in seals stay in check outputs under records/cl1204_final. No stand-in enters the launch package [C01][C03][C04][C05][C06].
- The final index covers 20 files including preflight, parameters, release sidecar, both configurations and dependency table. The CPU preflight has not run. No P7 send, reservation, deployment, label access, training change, file deletion or process termination [C02][C13][C16][N01].

## Items for the next release [C14][C15][C16][C23]

The 241 predecessor exit was completed and the release hash matched its launch. No 08 P7 output was visible. The writable /home/thsxw/wf_p7_cl1020 parent had 1546321444864 free bytes. Its production sets directory is missing. Include creation of /home/thsxw/wf_p7_cl1020/sets in the future authorized package. No directory was created there. The table lists all 13 destinations. Seal hashes and first-segment speed remain pending [C14][C15][N01].

The 241 dependency table is a predeployment inventory. Live per-file checks, including the interpreter, cache and fit exit outside this read scope, need the corresponding authorization. Verify the actual host before activation and capture placement readback for new items. Await separate review and release including the strict eight-window CPU preflight before main send [C13][C16][C23][C24][C25][N01].

```claims
C01 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\generate_cl1204_01.txt | f9d07fcf5b9942ff53c2ab76c84e904380e21d8181d03d6902fe4afaeeca1f93
C02 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\final\SHA256SUMS.txt | 578b02a7b1a2d52246c5ef7497401b81b8ea131cddaee1ca3234fe850f7dd10f
C03 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\generate.py | de9e89f835a4b228cf8e282543e0956397002b088a5a61d88389558c80f2f0a7
C04 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\checks\check_m6.py | a31900e1b1c21ebf72b341b8b7cc46f4edf76423547d3d57d7f34ade7c3c5a86
C05 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\checks\check_z.py | d2756fe19be37b5f10f4d5dcb10c375ac8b865d4896414699e434470ade799b4
C06 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\checks\compare_packed.py | c5521c462fd94992804cbea921959c800f49702568c43397d6ce379cc6ec236f
C07 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\prepare_cl1236_01.txt | 34b6b992261a88b43850f738185be13430ff7cda76bfec687ad2c44ca19bbfbd
C08 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\final\main\step_1_pause_241.sh | 5491f18ca54cb50b16c7f3ad20655606e1b563c7a7ba096610a2774ea9559860
C09 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\final\main\step_2_start_241.sh | 08afcaa34556dc51c05c9769b96f2cd764c79591c68aea6a7cccee040ec86723
C10 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\final\main\step_3_resume_241.sh | db7489d4ea5056c847c41700d28ab7c76b82bc5fc29b427a8ee754321402a3f2
C11 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\final\later\step_later_241.sh | 2daf3a1a9e81b8cc28aa3264506e587e4d8e926f8fbadee54e1357a0c1822144
C12 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\final\rearm\step_rearm_chain_241.sh | c8e373a3e125bd8e632eeaff97f1a6f72a776bad051a55b1b07b9384dc51465b
C13 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\final\main\preflight_241.sh | 57f5ffa2aa8f56911c47848c6e0561fb18c36ac137b8e2082165174bbff1dbf9
C14 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\read_cl1204_241_01.txt | 259b056c876ad3fca3d9eab68bbc7c3fb86ee8a40825ea69990e26bddf5e07e5
C15 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\destinations.tsv | deb7d2300e9d508c06533aac1d744eb2b86b88d0d3008a2a9effcc2955cde142
C16 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\final\dependencies.tsv | 10b60c73a2e6f51270babe0abb493e594c38654d28228a80bf959de322402d2c
C17 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\wait_p6_s08\terminal.txt | 96e6b4a31cac377e1e5082c4d248c5e174185ae0ac301c0d934ec765b0d668d7
C18 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\wait_p6_s08\chunks.json | 7df67f8898093502a185039c847bf0b9a8daeb7e59e18ddae816fbbafc0f5849
C19 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\wait_p6_s08\events.log | 5f781ae5a324425028cc3509110cf229d7b67afcf8a3b9d7181d586345236e24
C20 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\p6_s08\MANIFEST.json | 8d2a5e3b8810ec4928b9b4b875f90de07b4b5bf529e72f0709abc1c0072dadfc
C21 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\p6_s08\LANDING_RECEIPT.json | e8a20dafe37aa596d58aee6d23c2a7fd768c5053c190b5cfcbd3a03c597035e4
C22 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\PREVIEW_SHA256.txt | 53e58a4ea4bc6c8ae8115593f764d6750064faaa96e92d423ac0ff1e00fb80aa
C23 | sha | T5\cl1204_wf_womd_s08_p6_p7_supplement\SUPPLEMENT_CL1204_WF_WOMD_S08_AFTER_P6_r3.md | 6ee2f8cbedefbd99b5f84b8d5cb30d6179574a1328069813d1bc4b716354bcb5
C24 | sha | T5\cl1236_wayformer08_p7_preparation\DISPATCH_CL1236_WF08_P7_PREPARE_NOW_r3.md | 6af499aac49ad3c075b7a0534c33e26ce51fb6d33a9f343040b00f2c9dbed1af
C25 | sha | T5\cl1236_wayformer08_p7_preparation\GATE_CL1236_P7_PREVIEW.md | 038a5a46ce6108ddb16f3c35c2150e71c707d5b5327748401faa2d7a4a1c385e
C26 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\scripts\wait_p6_s08.py | fb785a007561dfe01b2d5557589f0a26cc0b433104e01e38e36bf8395b3eb3ee
N01 | nocode | Executor scope, invocation, actions withheld and future handoff
```
