# CL1236 | Wayformer WOMD 08 · P7 现有字节预审 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-15 01:29 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

## 预审结论 [N01]

已核。收下当前可确定的部分。执行方仍为唯一最终生成者。01:28:37 的轮询仍是 WAIT_FINAL_RECEIPT 135。生成器、准备脚本、检查副本、配置与可独立生成的步骤均已送审。未签发正式包，未跑预检、未部署、未占卡。以下结论仅对本页绑定的字节有效。[C01][C11][C14][C15][C16][C34][C35][C43][N01]

- 已核。清单列出的 17 件和输入表的 21 个摘要逐件相符，两组有交集。另据 CL1171 生成逻辑独立拼出步骤 1 与 3 的配置、内嵌归档和外层脚本，逐字节相同。复建程序没有调用候选包。最终包仍须与这些固定摘要相符。后段再挂的 next 为空，指向本颗后段。前序明列已完成的 07，禁止使用默认 06 或重启旧作业。[C03][C04][C06][C10][C16][C20][C21][C27][C28][C29][C30][C31][C32][C33][C34][C35][C36][C37][N01]
- 已核。13 个独立输出落点指向 home 的 08 目录。部署表 34 行中 25 个本机源码摘要已核，3 个来自代码清单和配置的预期值，6 项为现场依赖。所有现场核对栏仍待填。现场先按 CL1220 逐件核已装文件、前序退出与发布件、解释器和输入闸。目录核路径、类型、权限与空间，落地文件还需逐件回核。缺项不得开跑。[C03][C06][C13][C17][C18][C21][C34][C35][N01]
- 已核。生成入口验输入、终态标识、150 轮、检查点、传输包、清单及逐件落地回执。主包、后段包和再挂按原绑定生成。检查副本保持主包与后段的原检查和反例，后段先核旧根再映射至新根。整步脚本的独立基准见上。此处仅审源码，不能预记 M-6、Z 或内嵌检查通过。[C01][C03][C06][C07][C08][C09][C10][C11][C19][C20][C21][C22][C23][C24][C25][C26][C35][C38][C39][C41][C42][N01]

## 交接 [N01]

推断。当前剩余时间由完训和传输决定。P6 的 DONE 仅是生成条件。generate.py 是执行方手动触发的本机入口，不是服务器已预设的自动启动。待真实清单后由执行方依派发一次生成，交回步骤 2、预检参数、发布件、交接、后段、全摘要与原检查日志。需复核实际字节和逐机依赖，再另给放行。不得用占位值替代真实输入。[C01][C04][C11][C13][C14][C19][C43][N01]

```claims
C01 | sha | T5\cl1204_wf_womd_s08_p6_p7_supplement\SUPPLEMENT_CL1204_WF_WOMD_S08_AFTER_P6_r3.md | 6ee2f8cbedefbd99b5f84b8d5cb30d6179574a1328069813d1bc4b716354bcb5
C02 | sha | T5\cl1204_wf_womd_s08_p6_p7_supplement\CLAIMS_SUPPLEMENT_CL1204_WF_WOMD_S08_AFTER_P6_r3.txt | c3c14e317639be1bfb58ba9ec4bfc201dc54edbab8cc9d79979d7bb4ab663c15
C03 | sha | T5\cl1204_wf_womd_s08_p6_p7_supplement\SITE_S08.json | fb6bbbff58930c2e0fda2523cdf16f49122e9b9390c17fd988191393c2b6290f
C04 | sha | T5\cl1171_approval_wf_womd_s08_generators_sets_on_home\APPROVAL_CL1171_WF_WOMD_S08_GENERATORS_SETS_ON_HOME_BY_SHA.md | c1634b60f3e7312b50ff5892ff7ec0e4db492c907f4288c7de6fe94439478393
C05 | sha | T5\cl1171_approval_wf_womd_s08_generators_sets_on_home\CLAIMS_APPROVAL_CL1171_WF_WOMD_S08_GENERATORS_SETS_ON_HOME_BY_SHA.txt | b5eab9d58090ab9f8462e81cc7f4893e9b8657a1bb075aad10f39cccceb13414
C06 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1162_home\make_main_first.py | 9e7d37e8adf4653ed1717b0b81a6f565cbc9ca28fbf5ce6a80f18fda69d279f5
C07 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1162_home\make_main_release.py | 1ed667a7a86634c6f3dac2241d2f256cddf39bec9b65f0d1c110aa7ceb180b80
C08 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1162_home\make_later_release.py | ae5bf8bb7f59dc3d9dbeecee3ccb17f606af4dee99ad9a3ce8c371ab5ab19a4a
C09 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1162_home\make_cl1058.py | e1087001742c053c3c63b95ae65ffc7b901dc70e251a06b4212dea449afb8623
C10 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1064\make_rearm_chain.py | adad5c7be4e9ffc9a2210a67281a49638cbf79c3bb23e4acf30d1b74e44974c8
C11 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\scripts\wait_p6_s08.py | fb785a007561dfe01b2d5557589f0a26cc0b433104e01e38e36bf8395b3eb3ee
C12 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2927_10.2.15.142\stdout.txt | a698bfae6a69a4da6dc486ad11380acfa7715e1ce33776f1f4e012aab282c888
C13 | sha | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md | 0f2d1fdb01712ae412806b4e0efedcbd6278d978906e45a44a9f857f8fe0f426
C14 | sha | T5\cl1236_wayformer08_p7_preparation\DISPATCH_CL1236_WF08_P7_PREPARE_NOW_r3.md | 6af499aac49ad3c075b7a0534c33e26ce51fb6d33a9f343040b00f2c9dbed1af
C15 | sha | T5\cl1236_wayformer08_p7_preparation\CLAIMS_DISPATCH_CL1236_WF08_P7_PREPARE_NOW_r3.txt | cb9aafc0b0af7a40f08c83bdf1986c16c51efd233d69a49ad40955582ec0c062
C16 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\PREVIEW_SHA256.txt | 53e58a4ea4bc6c8ae8115593f764d6750064faaa96e92d423ac0ff1e00fb80aa
C17 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\dependencies.tsv | 2eb8bc69f7c54f2b53cc0f62f8ebcdfc8c8d4330778045fc8d9d8c4ce04cc5ea
C18 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\destinations.tsv | deb7d2300e9d508c06533aac1d744eb2b86b88d0d3008a2a9effcc2955cde142
C19 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\generate.py | de9e89f835a4b228cf8e282543e0956397002b088a5a61d88389558c80f2f0a7
C20 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\inputs.json | 6fda5e12674c7bab61b5ae4b714bcfa865884c416706109f64c71f36fe0ebf7b
C21 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\prepare.py | 4deb2cd1c7c3ca043509d33f02c2b62f2d1d6954d8a3b5d61d9dc2c2ee33a61b
C22 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\checks\check_m6.diff | d49738e489dcf11c19b8dc364082881f72b88071a6f56d86ad309edb23abf08b
C23 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\checks\check_m6.py | a31900e1b1c21ebf72b341b8b7cc46f4edf76423547d3d57d7f34ade7c3c5a86
C24 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\checks\check_z.diff | 78add3aa871987ec92c1e498d83d91666c213e6520cb0cb6e75f8575b205e640
C25 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\checks\check_z.py | d2756fe19be37b5f10f4d5dcb10c375ac8b865d4896414699e434470ade799b4
C26 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\checks\compare_packed.diff | 6f850520d579e2159390d8d2b50c5e99a0d39f29bc807af8e38e6b72b5973204
C27 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\checks\compare_packed.py | c5521c462fd94992804cbea921959c800f49702568c43397d6ce379cc6ec236f
C28 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\independent\step_1_pause_241.sh | 5491f18ca54cb50b16c7f3ad20655606e1b563c7a7ba096610a2774ea9559860
C29 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\independent\STEP_1_PAUSE.json | 4f11892435b643ed29b5742f838939d1bbefd1716e4086e3a667e6933d523035
C30 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\independent\step_3_resume_241.sh | db7489d4ea5056c847c41700d28ab7c76b82bc5fc29b427a8ee754321402a3f2
C31 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\independent\STEP_3_RESUME.json | 49e357d78107bbc10d2b7c8d86eddbcb4fcd9e7a7c700b0fcbd5204b7987272f
C32 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\independent\step_rearm_chain_241.sh | c8e373a3e125bd8e632eeaff97f1a6f72a776bad051a55b1b07b9384dc51465b
C33 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\independent\STEP_REARM_CHAIN.json | 8b61e4eba69561063c87ca1a14920da61c4ed77a90bf21445816462cbaddafd8
C34 | sha | T5\cl1236_wayformer08_p7_preparation\verify_preview.py | 080327c197234da113c6d0179fea3088ed463b54da0170dab88291ceadecbd4c
C35 | sha | T5\cl1236_wayformer08_p7_preparation\REBUILT_CL1236.txt | ce95ca73e6a32347ae7b6143013bbf437e0850e59d24bba6893650d3a48ac1ff
C36 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1162_home\card_step.py | 2540f4d74d983fa5cf6c8fb2d8b8ea5d24f701c72ff6c3b51b0635a435179095
C37 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\make_handover_package.py | 8f157f46a710aaa45e0f28bac2420d0603e4230d2cc00029a0b1be6cb8ac20cb
C38 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p6\land.py | 4682de6dca8c8e9438965d0d5f36445db869aefd30b7dbfd6291a40bca2d6f21
C39 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\line_todo_20261211\p1\DRAFT_READ_P1_WAYFORMER_WOMD08_142.sh | fc10ca29ce7fe0f1ee057d8c80d096dde261161dce45456a0170433b0098350b
C40 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2930_10.2.15.142\stdout.txt | a698bfae6a69a4da6dc486ad11380acfa7715e1ce33776f1f4e012aab282c888
C41 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p6\make_p6.py | 39536e56e73981b2d29bbcc16a194ea7d5dfd9fe4a43fcece73c027a2f9c4a15
C42 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1058_rehearsal\check_fz.py | 6457653fd7e0583ac1b77f3a996e5f50d5d402ba5b05b91c85575ef2a28ebd6b
C43 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2931_10.2.15.142\stdout.txt | a698bfae6a69a4da6dc486ad11380acfa7715e1ce33776f1f4e012aab282c888
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
