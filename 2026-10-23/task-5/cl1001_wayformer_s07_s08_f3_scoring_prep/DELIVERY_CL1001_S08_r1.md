# CL1001 交付 · 种子 20261008（P1–P5）、P6 合成锁定、07 真实 F3 进展
Tier 3 - 本交付报告了一次真实开发目标访问（07 的 F3，负责人已签）；错在这里，会让 07 打分建立在错误的 F3 回执或错误的日志对账上 [C41][C44][C45]。
Action: none

## 0 结论

08 的 P1–P4 全部按计划通过，P5 未签文件 r2 过了 v6 gate，负责人已签 [C21][C22][C41]。
P6 合成锁定通过我的四项核对，合成 Δ 为 43.511 mm（合成目标上的数，不锁定任何东西）[C70][C71][C79]。
07 的真实 F3 已跑完并对账：第 73 条，passed，两个比较的均值和上界都严格小于零，读 795 个窗口 [C72][C73][C74][C75][C77][C81][C82]。
07 的真实打分已于 01:11:09 启动，在 bwrap 视图中运行，尚未结束 [C50][C76]。
08 的真实 F3 和打分在 07 打分对账之后再开始，因为两次交易追加的是同一份 PC 日志 [C04][C05]。

## 1 计划

补遗 04、05 在对应检查首次运行前写好；补遗 06、07 在 07 真实 F3 和真实打分的启动前检查之前写好 [C02][C03][C04][C05]。

## 2 08 的 P1–P4

08 模块集只改种子常数，静态检查 PASS [C06][C07]。
build_seed_bundle 的 r1 失败记录与 07 相同，r2 重建成功 [C08][C09]。
部署经直连管道，241 逐个成员核对 [C10]。
formal、certificate、回执三部分中转，disposition 三件按裁定复制到种子根 [C11][C12][C13][C14]。
08 一开始就用 142 上真实的 CL807 回执，配置为 r2 [C13][C15][C02]。
链 19:30:34 开始，20:01:40 结束；inputs、A1 都 PASS，08 的生产 A1 与 06 相同 [C59][C53][C54][C55][C17]。
生产模式拿 06 的 formal 账本被拒 [C56]。
三个应失败用例都被拒，日志不变，无输出 [C57][C58]。
打分在 bwrap 私有视图中运行（bubblewrap 0.6.1），20:16:29 开始，22:49:31 结束，22:51:44 SCORE_DONE [C60][C61][C62][C18]。
写入顺序、读数（2,915 窗口）、两本账覆盖、主备一致、合成 F3 都 PASS，跑前跑后主机上 /tmp3 都不存在 [C67][C64][C65][C66][C80][C63][C68]。
08 合成排练的 formal 回执见 [C69]。

## 3 P5

08 的 r1 被 gate 的替代检查拒绝：它绑定的裁定记录有了较新的同名文件 _02（Δ_WF 交接，另一条裁定）[C23][C24][C51]。
我把生成器改为 r3：加一条 _02 的摘要声明和 gate 规定的 SUPERSEDED-OK 行，其他不变 [C27][C28]。
08 r2 与 07 r3 都由 r3 生成并过 gate；07 r3 与 r2 只差这一节裁定记录 [C21][C22][C25][C26]。
08 的请求草稿和解锁草稿见 [C29][C30][C31][C32][C33]。
负责人已签两份文件的 F3 节和打分节 [C41]。

## 4 P6 合成锁定

拒收用例（08 回执末位改动）返回码 1，报 receipt digest differs，无输出文件 [C35][C70][C71]。
锁定 23:15:58 开始，23:43:08 写出 JSON；两条路径对三颗都一致，算术核对通过 [C34][C36][C37][C38]。
step 1：df 与 241 上脚本摘要都核对过 [C37][C35]。
我的 ssh_log 客户端在 23:35:54 超时（我把超时设短了），远端进程未受影响，结果靠事后只读读取取回 [C39][C35][C36]。

## 5 07 真实 F3

依据：负责人签字、统筹把关 PASS、P6 先通过 [C41][C37]。
生成器只填放行字段，请求与签字草稿的其余字段相同，由断言保证 [C46][C04]。
启动前只读检查：运行根不存在、无其他打分进程、46 个摘要、7 个导入、H5 只 stat 不打开 [C04][C46]。
00:07:17 分离启动；00:28:49 预留，00:49:44 关闭，返回码 0 [C77][C44]。
对账：PC 日志与基准一致后追加远端后缀，主备一致、ACCESS 打开可用、H5 摘要、绑定、读数六项 PASS [C73][C74][C78][C45][C47]。
F3 判定：Top-1 对 CV 均值 −420.6 mm、上界 −358.1 mm；minADE6 对 K6 均值 −380.3 mm、上界 −334.4 mm；都严格小于零 [C81][C82][C72]。

## 6 07 真实打分（进行中）

打分只在 F3 通过且日志对账之后生成；请求与签字草稿只差 F3 回执引用和放行字段，由断言保证 [C48][C05]。
启动前检查 49 个摘要通过，score_mask 两个模块与 PC 副本一致；01:11:09 分离启动，跑前 disposition 检查已通过 [C05][C50][C76]。
跑完后收回执（ACTIONS 和 WINDOWS 留在 241），按补遗 07 对账 [C49][C05]。

## 7 FDE 补做（未开始）

负责人同意补做 FDE，裁定：数据集是 nuPlan（旧目录名），三颗都等 Δ_WF 真实锁定回执通过后再跑 [C42][C43]。
我在提问时把数据集说成 AV2，是我说错了，已在裁定记录里更正 [C43]。

## 8 披露

1. 状态读取间隔第三次低于 15 分钟：23:51:32 一次，距上次 13 分 22 秒，只读；此后每次读取前先打印上次开始时刻 [C40]。
2. P6 的状态脚本第一版因注释里有 ssh_log 拒绝的词，在本地被拒，未发送；r2 只改注释 [C39]。
3. 07 真实 F3 和打分按签字中的一次性规则向 cl149 的访问日志追加了后缀，这是派单写禁区的签字例外 [C41][C01][C78]。
4. 我在核对 07 请求与草稿的差异时用了一次 json.tool 做显示，违反了“不做行内检查”的习惯；差异本身由生成器的断言检查 [C46]。
5. 真实锁定的 Δ_WF 放行与 FDE 都要等 07、08 打分回执；我会在 08 打分对账后再交锁定 [C52][C43]。

```claims
C01 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/DISPATCH_CL1001_WAYFORMER_S07_S08_F3_SCORING_PREP.md | 9149c9212462bd5504e3aed684e3346a774948622ba016214efcc2cebc6bc36d
C02 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/PLAN_PART_B_ADDENDUM_04.md | 9437eb7c1353859881907cf853e990ced294139f3c1c8a7fe22b49215e64b613
C03 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/PLAN_PART_B_ADDENDUM_05.md | 34dd175a953395c981a3002ed8b78a9fa2f169d2b860648b4ed9bb17650f1659
C04 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/PLAN_PART_B_ADDENDUM_06.md | b4b8fd8cd9ec4204118bb0dfd641588e0a081bf9fedcd4d5d7eebddb6a03e1d7
C05 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/PLAN_PART_B_ADDENDUM_07.md | 6c6727c54335b134f320c8e2842183282e6fcdf4a1f3d9648a346432a9a57bbb
C06 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/bundle_s08/P1_DIFF_vs_06.diff | ddad134c22554844c7040ed658b3f1351edc6114a9767788b7d4c8bd014b53d3
C07 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/P1_STATIC_s08_OUTPUT.txt | 1600318f5d3218616fbf365a8137916e7bf7b99245b479ae04974878e9fb8892
C08 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/BUILD_BUNDLE_20261008_OUTPUT.txt | d4452a7cc48e1ba5a65a6a1a23dc880bb619538cced1a7825daddcd2b3c9c7a6
C09 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/BUILD_BUNDLE_20261008_OUTPUT_r1_FAILED.txt | 1b971b45a9af5602c910bc6be86cc5f558e449c9fbe8e521c724653a5e2a8f68
C10 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/SEND_deploy_s08_01.json | 727efc2014019a812d65d401a70aea35ee4383b0b3ad428c866c5701e2670233
C11 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RELAY_s08_formal_MANIFEST.txt | d956e1c5ffcddaaea9bc6c3ae6525aaf150352070b14b66a1bffd0b9ab433c76
C12 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RELAY_s08_certificate_MANIFEST.txt | 3f7a3962d558d3d836c516d1a74b3ce12e88312f01a8ff4e0e5d4b8486da34a4
C13 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RELAY_s08_receipts_MANIFEST.txt | 09367455d17637c23d02606ede65d6f30bd3bc53c22540aace20fa27764734a2
C14 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RELAY_s08_disposition_r3.txt | b9a56598f2cbead77166e228730d39f1e80d9ee87642d7fe2057c6c24abba7fb
C15 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/P4_CONFIG_s08_r2.json | b62173e34d7ea6e94e50e4e66989c3948263fd574caf2b5efdc3f341d665ecf9
C16 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/EXPECT_s08_r1.json | 2fd011fc26a43a2efb1b2d556829f5a2a7e333783d1beb4b2edffc849f1b7d35
C17 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/chain_s08_c1.sh | d2d9cb2979463daad4a5c1529fa50fdf02faa0b6a21f7d8da24e955c10a11a1c
C18 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/score_run_s08_s1.sh | 1d7ea50473fb0f56e5a97cde9ff61fb09e9fba6cc0e02b025c265c076920c7bc
C19 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/SEND_upload_pipe_s08_c.json | b0d3989e147c95457b12352ba2636c85aa80b980390b437ba111de58329ec8bd
C20 | sha | cl131_post_seed2_tools/phase_b/ssh_log/6356_10.4.42.241/stdout.txt | 9c169e969625a0da0eeea3419b39930ae5f38b9d91a49ee12d0ddd60669bc9af
C21 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/p5_s08/UNSIGNED_CL1001_S08_F3_AND_SCORING_r2.md | 8bd24bc49423a625a8a8a4ac1dcdc69db7fd899b3dd8a00c47b3bee14cc61367
C22 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/p5_s08/CLAIMS_UNSIGNED_CL1001_S08_F3_AND_SCORING_r2.txt | 82bbf50d65f80c5b7baac692a6655cc69a9b0442822aa24c883f484731914ccd
C23 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/p5_s08/UNSIGNED_CL1001_S08_F3_AND_SCORING_r1.md | f1c4a01e291d473f525462c2e592e67cb7ffc1103644ba6304d810dc285b254f
C24 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/p5_s08/CLAIMS_UNSIGNED_CL1001_S08_F3_AND_SCORING_r1.txt | 074aeb9526a3108911b0651b0885d6f3f3350ec3aca399e076fa7e318a00adb8
C25 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/p5_s07/UNSIGNED_CL1001_S07_F3_AND_SCORING_r3.md | a3784ab9c848fbc63fa7a4012299146b948cff9ad286ad8c7b416a004f361476
C26 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/p5_s07/CLAIMS_UNSIGNED_CL1001_S07_F3_AND_SCORING_r3.txt | 6baabda1c59f5ac1adac369d051ccfbaf9a828a92ba03a2fedab113ae0a7296d
C27 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/exec/make_p5_doc_r3.py | eaa0f4e0c76b15c2152c817d7cc3bb5597948931d63b42323db9116858e0f302
C28 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/MAKE_P5_DOC_r2_to_r3.diff | 2a37bfea2a074baf4adeca781cc35b202187f25b794e077f3d33391877931236
C29 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/p5_s08/F3_REQUEST_DRAFT.json | 126794a21ca55e3a0de7c49c824dc4b8cff19f03dd25a19b1a63b43881b71ee4
C30 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/p5_s08/SCORING_REQUEST_DRAFT.json | ca39ecd79f6272f5330d487927aeb8c1ce6a85892c0823ecc1bb1519959ed630
C31 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/p5_s08/minimum_usability_gate.unlock.DRAFT.json | 526c1ff717506199639e17045053e6bcaaa37a5eb89cd454da067cefc2305057
C32 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/p5_s08/scoring.unlock.DRAFT.json | 2e711103d81517a3347c81f32486d90b0e5d60b261063b48757e73c62ff392b3
C33 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/p5_s08/P5_REQUESTS_DIFF_vs_06.txt | d71b4ad85364b053fa75fdc0d6b261b78861577cb4bb50a6d56b5ab8adb96723
C34 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/delta_wf_lock_synth_01/DELTA_WF_SYNTHETIC.json | e747cfec83fa5a7b5582cd7c11c64b6805d1e41eb050d467403a69bba2abbbb1
C35 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/delta_wf_lock_synth_01/stdout_6351.txt | ab127abf6b72eb1100fe7ec6e22fbfe7d29b087648681453320d55e6b2c5c7b0
C36 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/delta_wf_lock_synth_01/stdout_6362.txt | d0152315c02848562e3a6e80383389d245e629da3b3b239ecb6e5438ec9d0dbe
C37 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/EXTRACT_P6_SYNTH_OUTPUT_01.txt | 1042fbc63e59bd30457528fb6a2661bd0e2fcf8d5e771b5b4dec4b7a236f0376
C38 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/exec/extract_p6_synth.py | cdb3aead07cc5837d3c98c0335fed7baec7bc9708b8ed149b9b2748c8e720dda
C39 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/P6_SYNTH_CLIENT_TIMEOUT_NOTE_01.txt | aafc6d2f9cd06e7c599e2e5310c8147e53466951359efbeac81f717888c46469
C40 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/STATUS_INTERVAL_SLIP_03.txt | 94e984ddfea4e586facecd6ef22a38c78d4121048d059d1e13b18ae4c1b19e87
C41 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/OWNER_SIGNATURE_P5_S07_R3_S08_R2_20261207.txt | 287b57a58b5c73c544f751b5b7548cc5aed328419a0d1965390c8de08dc57cd4
C42 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/OWNER_REQUEST_FDE_EXPLORATORY_20261207.txt | 55c3a42a1d921490cdcfe6cb228cacdc9a1d79b6dc77a682276f31536eb2320b
C43 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/OWNER_RULING_FDE_20261207.txt | 6cd90eb6e6bcfdaa3bdd9d58c6ba92bf3da68312a51a9281a71ca04a314195f1
C44 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RECONCILE_REAL_F3_S07_OUTPUT_01.txt | 5126b09f03afed51185601b46a6f1f4ee342035dda17404a9ddceae70cb8b583
C45 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/real_f3_s07_01/RECONCILED.json | 2a8fb9fbc6cfd33eeb5d921a115dc87783af25a73b7512688ad2a360688d7d0f
C46 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/exec/gen_real_f3.py | ef29b3e02041055af83e7833794cd692fde41ff27d250463412d589ab50fcb0d
C47 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/exec/reconcile_real_f3.py | 48be03d174fdf95f9ce12b864f319be13acdc409be8e2e1e5c99e5642bfe52be
C48 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/exec/gen_real_score.py | 5fafb72a86e7714537f9f4f1c39efbb3a7ed58aa59b43f5a286e3a9ef59bf892
C49 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/exec/reconcile_real_score.py | 3328497bbfc7a0546b321d09c8e3c7bb12908dd88146bb189185bc471b0a5d0d
C50 | sha | cl131_post_seed2_tools/phase_b/ssh_log/6394_10.4.42.241/stdout.txt | 0a3999f4dceebdff6a627515580d19bb0e3347ac0b20ed547f7480e7ecd51b38
C51 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/OWNER_RULINGS_IN_CHAT_20261207_02.txt | dff8f0f437a08c0ff0ef91fd2aec6696e078e0859ffe5e85b4f24bbf595652cc
C52 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/DISPATCH_DELTA_WF_LOCK_REAL_RUN_20261207.md | f0ad147007a7a32167adedb6b429aefad141ab82c11d958f534feb30454af7b2
C53 | output | cl131_post_seed2_tools/phase_b/ssh_log/6356_10.4.42.241/stdout.txt | regex RESULT inputs PASS | exactly 1
C54 | output | cl131_post_seed2_tools/phase_b/ssh_log/6356_10.4.42.241/stdout.txt | regex RESULT a1 PASS | exactly 1
C55 | output | cl131_post_seed2_tools/phase_b/ssh_log/6356_10.4.42.241/stdout.txt | regex PRODUCTION_A1 5b9acfa2865f6d51fc5ab2d7dbf5bf7414d25fe34c6a5f71f9d1c004612279c9 | exactly 1
C56 | output | cl131_post_seed2_tools/phase_b/ssh_log/6356_10.4.42.241/stdout.txt | regex P1_RUNTIME_REFUSAL caught ValueError: production requires the registered 20261008 formal ledger and checkpoint | exactly 1
C57 | output | cl131_post_seed2_tools/phase_b/ssh_log/6356_10.4.42.241/stdout.txt | regex REFUSAL .* log unchanged and no output | exactly 3
C58 | output | cl131_post_seed2_tools/phase_b/ssh_log/6356_10.4.42.241/stdout.txt | regex CHECK mustfail_.*_refused .* PASS | exactly 4
C59 | output | cl131_post_seed2_tools/phase_b/ssh_log/6356_10.4.42.241/stdout.txt | regex CHAIN_DONE 2026-12-07 20:01:40 | exactly 1
C60 | output | cl131_post_seed2_tools/phase_b/ssh_log/6356_10.4.42.241/stdout.txt | regex BWRAP_VERSION bubblewrap 0.6.1 | exactly 1
C61 | output | cl131_post_seed2_tools/phase_b/ssh_log/6356_10.4.42.241/stdout.txt | regex END score_bwrap rc=0 2026-12-07 22:49:31 | exactly 1
C62 | output | cl131_post_seed2_tools/phase_b/ssh_log/6356_10.4.42.241/stdout.txt | regex SCORE_DONE 2026-12-07 22:51:44 | exactly 1
C63 | output | cl131_post_seed2_tools/phase_b/ssh_log/6356_10.4.42.241/stdout.txt | regex CHECK host_tmp3_absent observed=false expected=false PASS | exactly 2
C64 | output | cl131_post_seed2_tools/phase_b/ssh_log/6356_10.4.42.241/stdout.txt | regex CHECK read_counts observed=\[2915, 2915\] .* PASS | exactly 1
C65 | output | cl131_post_seed2_tools/phase_b/ssh_log/6356_10.4.42.241/stdout.txt | regex window_coverage observed=\[2915, 2915, true\] .* PASS | exactly 2
C66 | output | cl131_post_seed2_tools/phase_b/ssh_log/6356_10.4.42.241/stdout.txt | regex primary_equals_backup observed=\[true, true, true\] .* PASS | exactly 2
C67 | output | cl131_post_seed2_tools/phase_b/ssh_log/6356_10.4.42.241/stdout.txt | regex CHECK order .* PASS | exactly 1
C68 | output | cl131_post_seed2_tools/phase_b/ssh_log/6356_10.4.42.241/stdout.txt | regex RESULT rehearsal PASS | exactly 1
C69 | output | cl131_post_seed2_tools/phase_b/ssh_log/6356_10.4.42.241/stdout.txt | regex INFO formal receipt sha256 e19176e2859e0942d0998cbddbf7de2c65a8d3c469bad2c64bdd0a90454a95ac | exactly 1
C70 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/EXTRACT_P6_SYNTH_OUTPUT_01.txt | regex RESULT p6_synthetic PASS | exactly 1
C71 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/EXTRACT_P6_SYNTH_OUTPUT_01.txt | regex ^CHECK .* PASS | exactly 4
C72 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RECONCILE_REAL_F3_S07_OUTPUT_01.txt | regex ^F3_PASSED True$ | exactly 1
C73 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RECONCILE_REAL_F3_S07_OUTPUT_01.txt | regex ^CHECK .* PASS$ | exactly 6
C74 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RECONCILE_REAL_F3_S07_OUTPUT_01.txt | regex ^RESULT reconcile PASS$ | exactly 1
C75 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RECONCILE_REAL_F3_S07_OUTPUT_01.txt | regex ^F3_READ_WINDOWS 795$ | exactly 1
C76 | output | cl131_post_seed2_tools/phase_b/ssh_log/6394_10.4.42.241/stdout.txt | regex START score_bwrap 2026-12-08 01:11:09 | exactly 1
C77 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RECONCILE_REAL_F3_S07_OUTPUT_01.txt | regex "number": 73 | exactly 1
C78 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RECONCILE_REAL_F3_S07_OUTPUT_01.txt | regex ^RECONCILED pc_log f1ed53d7c373ac4f0ee2a76dd5f77ee998b5acb32fb3d099ef5ccae39dd622ac$ | exactly 1
C79 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/delta_wf_lock_synth_01/DELTA_WF_SYNTHETIC.json | regex "delta_wf_mm_display": "43.511" | exactly 1
C80 | output | cl131_post_seed2_tools/phase_b/ssh_log/6356_10.4.42.241/stdout.txt | regex CHECK f3_passed_synthetic .* PASS | exactly 1
C81 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RECONCILE_REAL_F3_S07_OUTPUT_01.txt | regex "top1_vs_cv": \{"computable": true, "mean_mm": -420\.62.*"passed": true.*"upper_mm": -358\.06 | exactly 1
C82 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RECONCILE_REAL_F3_S07_OUTPUT_01.txt | regex "minade6_vs_k6": \{"computable": true, "mean_mm": -380\.25.*"passed": true.*"upper_mm": -334\.40 | exactly 1
```
