# CL1247 | Evidence to retain for Wayformer WOMD final seed, 241 GPU1 [N01]
Tier 2 - A wrong binding can cost a chain of GPU runs. Preserve failures and require a new coordination decision for recovery outside the existing later-chain rule.
Action: none

科研（9） · 2026-12-15 10:26 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

This corrects the column-header citation in the first inventory [C62]. The previous representative runs establish the code path. The following evidence must refer to the new attempt. Treat a lost response as unknown. A missing precondition blocks its next action [C11][C12][C13][C62].

| Needed by [C62] | Evidence | Written by and condition | Exists only at | Compared by and when | Status |
|---|---|---|---|---|---|
| Landing and seed identity [C06][C07][C12] | Manifest, receipt, checkpoint path, epoch, ordered rows and hashes | Existing relay on successful landing, verify47_02.py L16–end checks bytes [C32][C33] | Before generation | Executor then coordinator against the actual transfer | Kept by the run [C01][C05] |
| Generator authority and predecessor [C12][C13][C14] | Main, later and watcher, packed sources, real site and destinations | Generator transcript and verify47_02.py L16–end [C17][C32][C33] | Before dispatch | Coordinator regeneration and packed comparison complete. First parser failure retained [C34] | Kept by the run [C04][C28][C29] |
| All dependencies on this host [C11] | Per-path expected and observed bytes, absences, Python resolution and fit exit, previous EXIT and release | Inventory and complete_pins.py on readback [C37][C38][C39][C40][C41][C42][C43] | Before writes and after each placement | Executor extends the pinned table. Compare history, PC files and embedded checksum lists on host | Captured at launch by read_241.sh and step wrappers at L12. Keep shell outputs [C19][C20][C21][C22][C23][C48][C49] |
| Resource and collision guard [C11][C26] | Exact tmux names, device UUID, our PIDs, disk and free memory, empty targets | SSH inventory before placement, waiter.py L101–150 and L174–229 during operation [C56][C57] | Live only before launch, samples during segments | Executor checks before each send. Stop on conflict and preserve readings [C35][C63] | Captured at launch by SSH log and kept by the run |
| CPU identity [C08][C09][C24] | Params digest, inner rc, epoch, checkpoint hash, windows, finite and repeat flags | preflight_241.sh L7–13 and preflight_cpu.py L14–end on strict load | Immediately before main | Executor checks full console and params. card_step.py L171–184 requires both success markers [C51] | Kept by the run. CPU arrays have no downstream use [C09] |
| Three steps, predecessor unchanged [C19][C20][C21] | Script identities and return codes, event order, completed branch, two outputs and step EXIT | card_step.py L85–107, L117–131, L171–240 on state changes and completion [C51] | Scripts before execution, outcomes as they occur | Executor reads each event trail after dispatch, coordinator checks preceding release and digests | Kept by the run [C14][C28] |
| First segment and handover [C25][C27] | Waiter launch digest, parameters, timing, peak, header, threshold inputs and two consoles | p7/waiter.py L126–168, ref_xy30.py L163–201, handover.py L73–119 [C56][C58][C53] | On launch and after first completion | Executor reports first speed and peak. Coordinator checks the threshold function against emitted operands [C13][C53] | Kept by the run |
| Main action identity [C59] | S0_COMPARISON.json, row support, header, index, status, reference linkage | action_ledger.py L138–186 before and after R, waiter.py L215–239 [C57][C59] | On comparison and completion | Production R then later_step.py L60–74 checks linked inputs [C52] | Kept by the run, no reconstruction after a stop |
| Subsequent controls [C30] | Peak and threshold, generated release, per-unit params, console, samples, exit, zero R and V and destination digests | later_step.py L61–end, p7g/waiter.py L174–239, noise_r30.py L40–102 invokes noise_wf.py L200–289 [C52][C57][C60][C61] | Failure or completion of each unit | Executor checks order, gate outcomes and all thirteen paths against the actual site. Coordinator checks final manifest [C12][C13][C33] | Kept by the run |
| Later failure and final closure [C29][C31] | Before and after card samples, last error, release identity, previous completions, attempt count, retained names, hold and final EXIT | rearm_chain.py L47–187, rearm.py L163–191, card_step.py L223–240 [C54][C55][C51] | Evidence across failure and rename, before next attempt | Program checks eligibility before moving, executor returns attempts, final paths and digests, coordinator reconciles prefix and remainder | Kept by the run. Any uncertain disposition stops progression [N01] |

```claims
C01 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\DELIVERY_CL1204_S08_P6_P7.md | fbd0636afa9096f59437e4e298530bd7816acf6ea1a47c739cafdf73f3aa9019
C02 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\CLAIMS_DELIVERY_CL1204_S08_P6_P7.txt | 5aa0d79e085923911ad76a4cb10820498a007e80f30b05ca88a5a1ab27cec095
C03 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\final\dependencies.tsv | 10b60c73a2e6f51270babe0abb493e594c38654d28228a80bf959de322402d2c
C04 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\final\SHA256SUMS.txt | 578b02a7b1a2d52246c5ef7497401b81b8ea131cddaee1ca3234fe850f7dd10f
C05 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\read_cl1204_241_01.txt | 259b056c876ad3fca3d9eab68bbc7c3fb86ee8a40825ea69990e26bddf5e07e5
C06 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\p6_s08\LANDING_RECEIPT.json | e8a20dafe37aa596d58aee6d23c2a7fd768c5053c190b5cfcbd3a03c597035e4
C07 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\p6_s08\MANIFEST.json | 8d2a5e3b8810ec4928b9b4b875f90de07b4b5bf529e72f0709abc1c0072dadfc
C08 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\final\main\preflight_241.sh | 57f5ffa2aa8f56911c47848c6e0561fb18c36ac137b8e2082165174bbff1dbf9
C09 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7\preflight_cpu.py | 91ae1700a4324b1ae0bc8546a6a333b88dbf5c8f9d3390f7e06074f157a2083e
C10 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\DELIVERY_P5B_CL1014_05_20261211.md | 23a506a711e277f40c8bb3cc6bbacd5cf9c260b85edfed36230d18896fcab9db
C11 | sha | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md | 0f2d1fdb01712ae412806b4e0efedcbd6278d978906e45a44a9f857f8fe0f426
C12 | sha | T5\cl1204_wf_womd_s08_p6_p7_supplement\SUPPLEMENT_CL1204_WF_WOMD_S08_AFTER_P6_r3.md | 6ee2f8cbedefbd99b5f84b8d5cb30d6179574a1328069813d1bc4b716354bcb5
C13 | sha | T5\cl1171_approval_wf_womd_s08_generators_sets_on_home\APPROVAL_CL1171_WF_WOMD_S08_GENERATORS_SETS_ON_HOME_BY_SHA.md | c1634b60f3e7312b50ff5892ff7ec0e4db492c907f4288c7de6fe94439478393
C14 | sha | T5\cl1173_gate_wf_womd_s07_later_chain_complete\GATE_CL1173_WF_WOMD_S07_LATER_CHAIN_COMPLETE.md | 44eec1fbd37b3e187402280510aeb299ccd8d64b6197de318bd316e7cf80597d
C15 | sha | T5\cl1236_wayformer08_p7_preparation\GATE_CL1236_P7_PREVIEW.md | 038a5a46ce6108ddb16f3c35c2150e71c707d5b5327748401faa2d7a4a1c385e
C16 | sha | T5\cl1058_gate_cl1038_wfwomd_main_first\RELEASE_CL1058_WFWOMD_S07_MAIN_FIRST_r4.md | 50c609c990be52eeecd36658c183a951d1a4cb37b72e0d02ddf9a7d941229485
C17 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\generate_cl1204_01.txt | f9d07fcf5b9942ff53c2ab76c84e904380e21d8181d03d6902fe4afaeeca1f93
C18 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\OWNER_RULING_20261212_P6_P7_SIGNATURE.md | 617f94b02a560f3004894c21122d91051a1549d46b787cd257818a817d9b3979
C19 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\final\main\step_1_pause_241.sh | 5491f18ca54cb50b16c7f3ad20655606e1b563c7a7ba096610a2774ea9559860
C20 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\final\main\step_2_start_241.sh | 08afcaa34556dc51c05c9769b96f2cd764c79591c68aea6a7cccee040ec86723
C21 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\final\main\step_3_resume_241.sh | db7489d4ea5056c847c41700d28ab7c76b82bc5fc29b427a8ee754321402a3f2
C22 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\final\later\step_later_241.sh | 2daf3a1a9e81b8cc28aa3264506e587e4d8e926f8fbadee54e1357a0c1822144
C23 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\final\rearm\step_rearm_chain_241.sh | c8e373a3e125bd8e632eeaff97f1a6f72a776bad051a55b1b07b9384dc51465b
C24 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\final\main\PREFLIGHT_PARAMS_S08.json | d4ec40e769d9a8d77a7d22ecdd9c71bade664d9a662f2e28fa58ee28a49711fc
C25 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\final\main\RELEASE_P7_S08.json | f737ec8ac6695a6a1685fc3513244aa80268b19a7db58e7fa129f8b71b31ea81
C26 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\final\main\WAITER_CONFIG_S08.json | a236dda67ef8f52f119a72e34ad03734bb89dac9206100c274eaf1353b2bab1b
C27 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\final\main\HANDOVER_CONFIG_S08.json | 50d1f302697bfcd93b675f7e53ef39a9c3d81c1eab85875879940b665b320c6f
C28 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\final\main\STEP_2_START.json | f65eaa9cadd6795cfe0cb405350f1c3f3083766add5c1b2ba95dfc8c2d4eacfa
C29 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\final\rearm\STEP_REARM_CHAIN.json | 8b61e4eba69561063c87ca1a14920da61c4ed77a90bf21445816462cbaddafd8
C30 | sha | T5\cl1063_gate_cl1058_f1_z_wfwomd\RELEASE_CL1063_WFWOMD_LET_GO_AND_LATER.md | 01d4b7b79bcb0e7d22023d14f2fa6cd3af792a9b3e33da93f278a6502dee5480
C31 | sha | T5\cl1095_release_cl1064_chain_rearm_wfwomd\RELEASE_CL1095_WFWOMD_CHAIN_REARM_r2.md | a5714ad4fa3884066e9d4610c20676dac89d916f025065c4dd9b16201ef9516d
C32 | sha | T5\cl1247_wayformer08_p7_gate\verify47_02.py | a531cb719e7170c8ff3e4076bba8bd1fff2528cec8d4ec8cd828c2d3464ece65
C33 | sha | T5\cl1247_wayformer08_p7_gate\verify47_02.txt | c6599bccc5bf67f82dc8ae14ac997031b54d570ce1ba4f2de6543188575bd184
C34 | sha | T5\cl1247_wayformer08_p7_gate\verify47_01.txt | 54210dbbd3b92b8a6efa0edd90572cb3ef4bf1dd4b357cc837d7ae7793ecf3a7
C35 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\DELIVERY_CL1247_241.md | 38c32f072857cfd48d2134afc6181cb57240e1dddcdeb12b0a4ab27526b30343
C36 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\CLAIMS_DELIVERY_CL1247_241.txt | c216286557fe8df2508cd73e48fdf9d70cac0a44c34ca91588f79657a3f11a33
C37 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\complete_pins.py | 8ca5019aa39c017ba20edd60dee576cbabe3384cfafc3f97f8a3c968361826f9
C38 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\live.txt | 1dd50c18d1c876bf6e2cbba445d286cc94b109060b69a6f42bbba84844ce6fcb
C39 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\compare_r2.txt | 04b87bc2168c99231ff18fe213f4486b2b3e7236468736514798f5944515b93f
C40 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\fit_status.txt | b47d8eb9d7687c58f069e4b4fed7e086b208b5f6dc63fbe32d9839ba6567355c
C41 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\inventory.json | 132856aba600f0a2471411076a5fe86a5496b1b18620cae4bc2b52cc6f93a99a
C42 | sha | T5\cl1089_gate_cl1019_wf31_fit_return\GATE_CL1089_CL1019_WF31_FIT_RETURN.md | da924411e752ec6fc84077cc0d48d5a7968c9cf1a880570c141368c3702b0575
C43 | sha | T5\wayformer_posttraining_ports\policy31\cl1019_fit\records\EXIT.json | 4b70c6fe24163c857c692a909d1f4740b1850935750f06a858939b8e43d16759
C44 | sha | T5\cl1247_wayformer08_p7_gate\DISPATCH_CL1247_WF08_DEPENDENCY_READ_r2.md | e76529c74ad0c2a3eafde947db40da02206f6a999774564935dd19bc46fb34bb
C45 | sha | T5\cl1247_wayformer08_p7_gate\CLAIMS_DISPATCH_CL1247_WF08_DEPENDENCY_READ_r2.txt | d3899b0270ac2d762cbbad02fe340f63b02ed8f729ca1815cc03fa63b096de08
C46 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\DELIVERY_CL1247_PINS_r3.md | 3c9c077adcaf642af8923359860583c3764024a2ec6aa7e95fbe3a840127654a
C47 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\CLAIMS_DELIVERY_CL1247_PINS_r3.txt | 026501c785bac9f1b8b2c9e7d728ad114c02729a632c23fe3e6f4054721bfad6
C48 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\live_pinned.tsv | d8220427c1842f988a988baf65b1ac2a6b8732832d4a965ca6e27cfeab6aa008
C49 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\complete_pins.txt | 1e4df2b2d1071356198b1faf415f15e030d38e52234d67bef86f149985ad775c
C50 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1166_REHEARSAL_S08_SETS_ON_HOME_20261214.md | 85562be7a5fd4c8d305a386dd8d7c7b86ad4869878b24e4243df2bea8c8185a0
C51 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1162_home\card_step.py | 2540f4d74d983fa5cf6c8fb2d8b8ea5d24f701c72ff6c3b51b0635a435179095
C52 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1162_home\later_step.py | 7f0f82bc8d0041e271db50cb61167f16aeea5828738a5d2242f57c76a8933e0c
C53 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\handover\handover.py | 3431505206ec72a0a2a28b94f8cc382b61aa485b3333e8d0223158ef59766ba2
C54 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1064\rearm_chain.py | 1d9e2aa0fd018674b453c1122b0d47a1fa601677def4fca611c20223247e1657
C55 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1055\rearm.py | e042e9f11f51a572ea376aa281744353e9f09532f800e663e63b7c89eac20948
C56 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7\waiter.py | 896d36d039faaf7c52d8f45928a47bef6b54905231437937b76ea3fb7cb39930
C57 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\waiter.py | 62bdb63a13bf573dbb77aed633a79ac496a4d9a007f25f692406ee4da1c9d06c
C58 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7\ref_xy30.py | e5e30cf44a05cec987a11a800134f5578d23ff79d4e648e344c68ca64d3b7393
C59 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\action_ledger.py | d46f53970b7158bdbadc3b3b8026f8ce6948fe63c1cd33aef6d10cf50905a001
C60 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\noise_wf.py | 65b7112a6727a4b94e31713c45d11fe128e5d452547c161c1b808fff046b1b01
C61 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\noise_r30.py | 08412f04673b09c5d2592f1dd0cbe5f3b1137a9cfe9c705ca3e0508ae7c6b520
C62 | sha | T5\cl634_replay_case_e2\SKILLS\pre-launch-gate.md | 7547992648e6fe18053c54ddb4039ba8012a07c84c31984b2b6a8e5ce6ec6b74
C63 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9322_10.4.42.241\stdout.txt | 21af6818a0e77da0ec9cb00b30fd436c03c5428f01203c7ba18dabacd1d1525b
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
