# P06　原岗目录分量和软件清单回执 [C5300][C5301][C5313]
Tier 1 - 错认父目录或软件范围会误放正式步骤。本件交付限定的行政核对 [C5340][C5341][C5388]。
Action: none
台北 2026-12-29 10:25。118 原岗沿第 07 版 research-core、research-analysis 和核对纪律 v4 全文。目录 T5/cl1332_mtr_nuplan_118/primary_29a/env_29h/29i。241 原口单次只读已退还时段，共用日志由统筹保管。未建目录、部署、预约、取研究输入或日志正文、接标签、评分、封存或动用另项付费服务 [C27][C1800][C4802][C5002][C5340][C5341][C5381][C5382][C5315]。

**第 12771 号真实退出为零。** 三处都在抵达目标前遇到缺级。清单及点名二十四件逐件匹配。本次没有测到双卷容量，也不能推出完整运行环境已经签收 [C5350][C5351][C5355][C5356][C5357][C5358][C5361][C5362]。

## 0　第零步及验收计划 [C5300][C5301][C5062][C5063]
执行单、恢复单和原增量计划分别核相邻回执、填时后摘要和末行。step0_c.py 59efa08d866812f138e2111326a4b8e9bb402549c1a6d41852234e6c7c23ec46 [C5303]，原证 records/step0_c.txt ff5a21fca2f107ee9d4ecc9bd6493f2ddb22224d032cd3a211a710d377a5f658 [C5304]。执行单 17 项及 25 个核对对象相符，已核时窗、原本机记录入口和未占。收到上个时段归还的明确交令，未见本项另发、冲突、撤回或与理由矛盾的原证。仅计日志目录名，保留前两笔的原交件与原结论 [C5000][C5001][C5342][C5343][C5344][C5345][C5346][C5347][C5387][C5310][C5311][C5384][C5385]。
沿用 PLAN_PATHS_29I.md 02ec02b3d97527a605a1e329dfc5683e3815a9584517a63f9c1990458b8662cf [C5062]、相邻回执 64ac286420ea5b27ac2505b2b25b463babb1d8b47bae4d375434a792127cf57c [C5063]、verify_paths_i.py 2d9de9e32ce9d3dd5c775a0a460408c0eb418c3043c71d5ef953b84d8629ec68 [C5061] 与原始输出 records/verify_paths_i.txt e467ca5d048fecedb2b684b641696d043b05df591e5b97a76c78da32d84e8cfd [C5064]。P1 至 P4 的正反例和分类手例已在发前验过，本次只核原证未重跑 [C5348][C5349][C5304]。

## 1　确切命令与双流 [C3895][C5381][C5382]
台北 2026-12-29 10:10:06 起讫同秒。前台退零与元记录真实退零另核。原命令见 records/scan_c.txt 第 84 行，终端回执 records/return_paths_i.txt e19bdd9d33d538b2f80d007dcecc3a2c337e1a8afcfeafcc6b038832399d76ec [C5305]。发送 P06_PATHS_MANIFEST_29I.sh b790c56e955aca7afc95308aca75f460d1d540c82a6e5935570cd06512cb2d50 [C5060]。原包装器的本机文本记录采用 CRLF，按同一字节的换行映射核合，发送原件保持 LF [C5304][C5350][C5351][C5352][C5353][C5354][C5381]。
第 12771 号原证见底单第 85 至 88 行和下列绑定。request.txt b8ef96ab72f12d989df4f5f5ceb8fb04dd43e4baa641a22fc644a0775b567d8b [C5306]、stdout.txt c8ad8bb3d3693ca796242f871c3e5095a48b0e8f6ef4e6dd1ef75c2e94ce7dae [C5307]、stderr.txt e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 [C5308]、meta.json 206e781d753c1dd6d5d5fb1b60650e487cce88e1fd84bf8581e4e291b56badf5 [C5309]。原错误流为空，逐项验回程序 receive_c.py acfd078b0409085d8b2da55264e439a0b8985048985ec825712a012dd44f4277 [C5312]，原始输出 records/receive_c.txt 0e2bdd9f108ca84d9b0c29219d5e30ac122d32b17a098ca0042de203a242cb7a [C5313] [C5350][C5354][C5367][C5315]。

## 2　软件口径与尚缺的独立来源 [C5302][C4063][C4607][C5360]
沿统筹部署清单与原核算。第 12771 号只对清单和点名文件逐一比字节摘要，25 件匹配，不能证明目录无额外文件、依赖被正确解析或运行时已获准。第 12768 号软件位置证据独立保留，不能作为自身的预期 [C4293][C4294][C4350][C5302][C5341][C5348][C5358][C5385][C5378][C5379][C5059]。
原参考的 15 个包内入口已与名单逐一比对。八件指定普通源由本机同版核对，直接导入在 access_io.py 第 14、15 行，scoring_entries.py 第 8 行，f3_inputs.py 第 6、7 行。cl149_gate、cl131 及其 common、scoring 子模块来自包外。runtime06.py 第 15、21 行给定搜索根及名单，未证明文件实址或字节 [C5359][C5360][C5313][C5320][C5321][C5322][C5323][C5324][C5325][C5326][C5327][C5363][C5364][C5365][C5366][C5386][C5390][C5373][C5374]。
原访问入口只约束短主机名。见证函数实际需要完整主机、解释器、NumPy 和 h5py 的版本，解释器及模块的路径、实址和摘要。原环境参考仍缺独立的完整值和这四个包外来源，需由统筹核签独立来源和作用域，再与另批的同环境观察逐项比。未沿包外根扩查，未将任一观察抄入参考。日志、消耗和批准另由原岗位按原表核收 [C5375][C3201][C5376][C5377][C5361][C5362][C5378][C5379][C5389][C5046][C4406][C3323][C4063]。

## 3　父目录职责 [C4807][C5041][C5042][C5043]
三处最后可达祖先当时均可写、可进入。home 剩 dev0607_26，evo 剩 cl829_mtr_scoring 及其 dev0607_26，控制侧剩 dev0607_control 和 01_s06_f3。原回执逐项只到首个缺级，更深层按模板列为所需后缀。没有列目录或断言更深层实况 [C5355][C5356][C5357][C5307][C4807][C5341]。
原启动器先进入控制根，核请求和执行脚本后再建 attempt。原评分入口另建两处步骤输出。若补目录，只需上述三条链的五级父目录，仍需另审、另发、另行原位双卷测量。保留原缺项，不能从相邻目录替测，不先占业务号 [C5370][C5371][C5372][C5368][C5369][C5384][C4807][C5341]。

## 4　前提底单与破坏性命令扫描 [C1800][C5315]
本岗 Codex 会话记录用 scan_c.py e05cf048fbc49df2b9809e4b8b7718848595fc5a78095a7f0be69df12f818da6 [C5314] 扫描，自本件派发至本机收件快照。原样附 records/scan_c.txt 6f30cb8ac3999725098e386354211b46ca7c0e592c186027298c3a671de2378b [C5315]。第 2 至 19 行为范围及 15 次工具输入，词面命中为空。第 20 至 83 行逐项分类前提、背景和工具，原普通工程只作背景。第 84 至 94 行补原实发、行段、时间与动态路径。人工核对仅有本令一笔只读，无破坏性命令。包装器按设计在本机记账，不读共用索引正文 [C5380][C5381][C5382][C5383][C3895][C5045][C5315]。
该快照不追踪子程序。后续独立空目录准备另记，本件补读仅限列明的普通源、原回执和交接文件，文证按绑定工具自身设计核字节与行。没有用目录列名代替旧时点证据 [C5315][C5383][C1800][C5341]。
SUPERSEDED-OK runtime06.py 仅沿 29I 第 1 项与 29H 交接指定的原版核对增量，原收件和既有测试不重做 [C4607]。
SUPERSEDED-OK witness.py 仅沿 29I 第 1 项与 29H 交接指定的原版核对增量，原收件和既有测试不重做 [C3201]。
SUPERSEDED-OK ADMIN06_29D.in.json 仅沿 29I 第 1 项与 29H 交接指定的原版核对增量，原收件和既有测试不重做 [C4406]。
SUPERSEDED-OK PREFLIGHT_241.in.json 仅沿 29I 第 1 项与 29H 交接指定的原版核对增量，原收件和既有测试不重做 [C3323]。
SUPERSEDED-OK P06_ENV_29H.in.json 仅沿 29I 第 1 项与 29H 交接指定的原版核对增量，原收件和既有测试不重做 [C4807]。
SUPERSEDED-OK prepare.py 仅用本轮指定的原部署稿、原接收工程或原日志包装器核历史时点和接口，其他版本不适用 [C5041]。
SUPERSEDED-OK desk.py 仅用本轮指定的原部署稿、原接收工程或原日志包装器核历史时点和接口，其他版本不适用 [C5042]。
SUPERSEDED-OK HANDOFF_DEV0607_PC26.md 仅用本轮指定的原部署稿、原接收工程或原日志包装器核历史时点和接口，其他版本不适用 [C5043]。
SUPERSEDED-OK admin_link.py 仅用本轮指定的原部署稿、原接收工程或原日志包装器核历史时点和接口，其他版本不适用 [C5046]。
SUPERSEDED-OK ssh_log.py 仅用本轮指定的原部署稿、原接收工程或原日志包装器核历史时点和接口，其他版本不适用 [C3895]。
SUPERSEDED-OK access_io.py 只用该次软件包所列的本机普通同版源码核身份及接口 [C5320]。
SUPERSEDED-OK scoring_entries.py 只用该次软件包所列的本机普通同版源码核身份及接口 [C5321]。
SUPERSEDED-OK registered_scores.py 只用该次软件包所列的本机普通同版源码核身份及接口 [C5322]。
SUPERSEDED-OK preconditions.py 只用该次软件包所列的本机普通同版源码核身份及接口 [C5323]。
SUPERSEDED-OK packing_gate.py 只用该次软件包所列的本机普通同版源码核身份及接口 [C5324]。
SUPERSEDED-OK scoring.py 只用该次软件包所列的本机普通同版源码核身份及接口 [C5325]。
SUPERSEDED-OK f3_inputs.py 只用该次软件包所列的本机普通同版源码核身份及接口 [C5326]。
SUPERSEDED-OK storage.py 只用该次软件包所列的本机普通同版源码核身份及接口 [C5327]。
```claims
C5300 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_COMPONENTS_29I.md | 2843b1fec75ac4f9fd5ba79e4e383238a0815e99ba1619e83021ede6a7d4f7ca
C5301 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_COMPONENTS_29I.txt | d22ccbb25c14561432f8e6392438903e0f79f41a4f4c94a8350fed4588ab8faa
C5302 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\software_primary29i.txt | 0ff93c0bba3eb695c5c58c69bb44de3df0cbbc3dc45db9f7ccec00ae11762b64
C5060 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\P06_PATHS_MANIFEST_29I.sh | b790c56e955aca7afc95308aca75f460d1d540c82a6e5935570cd06512cb2d50
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4802 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C5002 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_resume_29i.json | 1c4b42cccadab2712de105a5409ee88cdf4b39cef7305fd37670d5a1b1574e02
C5000 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESUME_PRIMARY_29I_r2.md | 28d154b6a7a86cbee459adc097e85544790422bf3e38aed36c1df5100f9e5180
C5001 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESUME_PRIMARY_29I_r2.txt | 97bbd1b5dcec7d0675c3dcb70203f94b2c77f777609f766851ae3b21f98ca460
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C5061 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\verify_paths_i.py | 2d9de9e32ce9d3dd5c775a0a460408c0eb418c3043c71d5ef953b84d8629ec68
C5062 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\PLAN_PATHS_29I.md | 02ec02b3d97527a605a1e329dfc5683e3815a9584517a63f9c1990458b8662cf
C5063 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\CLAIMS_PLAN_PATHS_29I.txt | 64ac286420ea5b27ac2505b2b25b463babb1d8b47bae4d375434a792127cf57c
C5064 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\verify_paths_i.txt | e467ca5d048fecedb2b684b641696d043b05df591e5b97a76c78da32d84e8cfd
C3895 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C5306 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12771_10.4.42.241\request.txt | b8ef96ab72f12d989df4f5f5ceb8fb04dd43e4baa641a22fc644a0775b567d8b
C5307 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12771_10.4.42.241\stdout.txt | c8ad8bb3d3693ca796242f871c3e5095a48b0e8f6ef4e6dd1ef75c2e94ce7dae
C5308 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12771_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C5309 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12771_10.4.42.241\meta.json | 206e781d753c1dd6d5d5fb1b60650e487cce88e1fd84bf8581e4e291b56badf5
C5320 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb
C5321 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3
C5322 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\registered_scores.py | 74459d6e5716784bdb3c448908eecfb132f72e04295888a5fe9cebfccee887f9
C5323 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60
C5324 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\packing_gate.py | 9119af799c85100e1df7f6c95dbbefdf98fdfa5f6047986f6a6c51cceda10b45
C5325 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\scoring.py | 0b5cd29df584a2491e69c55aa114da418c5a4c683398e1fcacc778013f9fd07e
C5326 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\f3_inputs.py | 8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064
C5327 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\wfledger\storage.py | 3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65
C4063 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_REFERENCE_29H.json | a4b4367f82530c0f6ff421caff600a95711eb88edabf0b9b200f9344614d70b0
C4293 | sha | T5\cl_mainline_coord_resume_20261226\takeover\dep29i\dep.py | c42a3d7cf24db5ce412a0f36354fd1fedb05fc5740ebe28701a4182050528fe8
C4294 | sha | T5\cl_mainline_coord_resume_20261226\takeover\dep29i\records\dep.txt | 4ecf1ce002c233b7230a677d0af90e6931d23abbfbd2345dd2e534fea49f52b7
C4350 | sha | T5\cl_mainline_coord_resume_20261226\takeover\software_primary29i.py | 2d32649e69dfc60024d8ce96f0ee7e08f6a3b16db1e76b9cf358f66f9e5eb196
C4607 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996
C3201 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158
C4406 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\ADMIN06_29D.in.json | 0c41ca60f6986ca5ac20a2c48c64eb17913abc895096ce0a41030d09849f47a6
C3323 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f
C4807 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\P06_ENV_29H.in.json | 0f3327aceb50aac03938b5b317dfecabb396f563c34b39c0a0e66a1fbbacc0fd
C5041 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prepare.py | 45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423
C5042 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\desk.py | 8f7bce5743064e9bef0837788967ecf44a54e1e5aad9dc599afb0079e9600baf
C5043 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365
C5045 | sha | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md | bdfd614325522acca5300bdc8be1ea93abcac7d07d0c540bebce20d20dbf740e
C5046 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649
C5059 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_i.txt | df34fe1bc41ffd070a7d449d2efd4f8c18e5254b7d4c339948cc70563893d518
C5303 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\step0_c.py | 59efa08d866812f138e2111326a4b8e9bb402549c1a6d41852234e6c7c23ec46
C5304 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\step0_c.txt | ff5a21fca2f107ee9d4ecc9bd6493f2ddb22224d032cd3a211a710d377a5f658
C5305 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\return_paths_i.txt | e19bdd9d33d538b2f80d007dcecc3a2c337e1a8afcfeafcc6b038832399d76ec
C5310 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\HANDOFF_P06_29I.md | 9ed1b802e8908984c839be4fedad75623c53d69356e0fede90880f1659bae080
C5311 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\CLAIMS_HANDOFF_P06_29I.txt | b3b065f00691050331bc0266c03cea59f003c678e22b2194fe5bd18d1059e7a1
C5312 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\receive_c.py | acfd078b0409085d8b2da55264e439a0b8985048985ec825712a012dd44f4277
C5313 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_c.txt | 0e2bdd9f108ca84d9b0c29219d5e30ac122d32b17a098ca0042de203a242cb7a
C5314 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\scan_c.py | e05cf048fbc49df2b9809e4b8b7718848595fc5a78095a7f0be69df12f818da6
C5315 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\scan_c.txt | 6f30cb8ac3999725098e386354211b46ca7c0e592c186027298c3a671de2378b
C5340 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_COMPONENTS_29I.md | 4 | contains "独占按既定口"
C5341 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_COMPONENTS_29I.md | 6 | contains "二十四件字节"
C5342 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\step0_c.txt | 2 | contains "RESULT: PASS"
C5343 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\step0_c.txt | 23 | contains "components count observed 17 expected 17"
C5344 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\step0_c.txt | 61 | contains "all named files observed True expected True"
C5345 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\step0_c.txt | 66 | contains "number from names only, next 12771"
C5346 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\step0_c.txt | 69 | contains "within order observed True expected True"
C5347 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\step0_c.txt | 72 | contains "RESULT: PASS"
C5348 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\verify_paths_i.txt | 34 | contains "P2 exact ordered file and SHA pairs observed True"
C5349 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\verify_paths_i.txt | 45 | contains "RESULT: PASS"
C5350 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_c.txt | 19 | contains "number, host, true exit observed (12771"
C5351 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_c.txt | 22 | contains "observed seconds 2026-12-29T10:10:06+08:00"
C5352 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_c.txt | 24 | contains "wire observed b790c56e"
C5353 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_c.txt | 26 | contains "PC text log exactly CRLF observed True"
C5354 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_c.txt | 31 | contains "stderr bytes observed 0 expected 0"
C5355 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_c.txt | 41 | contains "measured home MISSING depth 3 wx True"
C5356 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_c.txt | 45 | contains "measured evo MISSING depth 3 wx True"
C5357 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_c.txt | 49 | contains "measured control MISSING depth 4 wx True"
C5358 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_c.txt | 51 | contains "ALL_LISTED_MATCH"
C5359 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_c.txt | 56 | contains "inner names observed"
C5360 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_c.txt | 72 | contains "outer and libraries observed"
C5361 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_c.txt | 73 | contains "pending entries in PC reference"
C5362 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_c.txt | 75 | contains "independent origin and same environment guards observed True"
C5363 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_c.txt | 78 | contains "ordinary direct import C5320 14 cl131.common"
C5364 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_c.txt | 79 | contains "ordinary direct import C5320 15 cl131.scoring"
C5365 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_c.txt | 82 | contains "ordinary direct import C5321 8 cl149_gate"
C5366 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_c.txt | 93 | contains "ordinary direct import C5326 6 cl149_gate"
C5367 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_c.txt | 109 | contains "RESULT: PASS"
C5368 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | 89 | contains "primary.mkdir()"
C5369 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | 90 | contains "backup.mkdir()"
C5370 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prepare.py | 150 | contains "cd %s"
C5371 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prepare.py | 152 | contains "mkdir attempt"
C5372 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 44 | contains "子目录保留给原入口新建"
C5373 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 15 | contains "cl131/formal_s20261007/code"
C5374 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 21 | contains "OUTER ="
C5375 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 38 | contains "newslab-server-241"
C5376 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 38 | contains "PathFinder.find_spec"
C5377 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 39 | contains "socket.gethostname()"
C5378 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 40 | contains "independent_source"
C5379 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 47 | contains "runtime_difference"
C5380 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\scan_c.txt | 19 | contains "call count 15 lexical flags by byte offset []"
C5381 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\scan_c.txt | 84 | contains "T5 PC actual command C5300"
C5382 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\scan_c.txt | 89 | contains "observed 12771 2026-12-29T10:10:06+08:00"
C5383 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\scan_c.txt | 93 | contains "No dynamic expansion"
C5384 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_i.txt | 68 | contains "home_parent_missing"
C5385 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_i.txt | 73 | contains "software position observation POSITIONS_ONLY"
C5386 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_c.txt | 94 | contains "ordinary direct import C5326 7 cl131.common"
C5387 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\step0_c.txt | 62 | contains "file count observed 25 expected 25"
C5388 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_COMPONENTS_29I.md | 5 | contains "原装包清单"
C5389 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 38 | contains "environment_pin"
C5390 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_c.txt | 96 | contains "local ordinary source matches original C5327 observed"
```
