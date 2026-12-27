# CL1273 | Wayformer 开发盲拟合 · 审查方十项复核与实测边界 [N01]
Tier 1 - An unsupported assertion invalidates the decision. Retain evidence and withhold further action on failure.
Action: none

科研（9） · 2026-12-15 15:52 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

**结论。** 06 全量替身在首个时隙发布成功，07、08 只到载入与运行时检查。三颗正式启动仍待审。现有演练不覆盖正式解锁、开发源流式核对和实际读取。不得把一次替身成功当作对正式时限的保证 [C03][C18][C19][C24][C25][C26][C48]。

## 1　时限和运行依据 [C38][C39][C41][C42]
prepare241.py 第 33–42、57–71 行绑定旧证据并在第 70 行写死 28,800 秒，原 check_cl1025_blindfit.py 第 146 行已有这一上限，旧时隙参数不同。REPORT_CL1206_FIRST_r3 第 17、21 行采用首发及周期各 900 秒。supervisor.py 第 179、236、291–305 行和 worker.py 第 352 行约束上限与发布。8 小时是配置上限，没找到由实测推导出这个值的记录 [C08][C09][C38][C39][C41]。
旧 #7360 stdout.txt 第 17、28、39 行三颗全窗演练各用 241.42、248.19、252.90 秒，旧入口和时隙不等同今天配置。今天的首个时隙只说明 06 在该时隙已就绪。未测真实分支增量，也不能扣除 900 秒当作实际计算耗时 [C18][C24][C25][C41][C42]。

## 2、3　覆盖哪些正式分支 [C08][C09][C14][C40]
REPORT_CL1229C.md 第 5–35 行是旧替身的证据，原件另交。CL1271 代码对照与新演练清单分别见 C16 与 C04。今天 06 用原 43 件的主管和工作进程，未经过正式启动脚本与 launch241.py [C04][C11][C14][C15][C16][C18][C27]。
worker.py 第 116–117、190–198、209–210 行涉及真实绑定和放行，第 232、237–247 行载入和核运行时。第 249 行已切阶段，第 251–271 行才走真实分支。第 253–259 行核解锁件及 CM.check_split，第 260–263 行留预约记录，第 264 行核开发源，第 267–271 行读分组并构造读取器。第 273 行是本次替身分支。第 369–386 行说明转阶段后即使尚未打开解锁件，失败也走 3。common.py 第 56–75 行是分割校验。未找到对本次三份正式解锁件实际调用该函数的证据。放置与预核不能代替这一步 [C09][C12][C18][C28][C40][C51]。

SUPERSEDED-OK stat.sh 独立文件属性核对 #9401 用 stat.sh，后写的 status.sh 查询演练进度，两者分别在 COMMANDS_r2.txt 第 1、3 行调用，不是修订关系 [C22][C30][C32][C65]。

## 4　开发文件 [C22][C43][C44]
本次可追到的最近一组实测为 CL1001 #6483，DELIVERY_CL1001_SUPP02_FDE_r2.md 第 43–44、166–168 行记录六次同摘要、各 2,915 窗。access_io.py 第 126–130 行为整件核验。/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer/real/h5/dev-v1-wayformer-full/0.h5 历史 SHA256 为 b31ee1e9dee5d99e2ae2b26febfb26fe03c0e7fb32c0cc079f8fa658725b8560 [C43][C44]。
#9401 仅 stat。stat_241.txt 第 1 行在台北 15:13:54 记录 50,936,357,525 字节，mtime_ns 1795341705404820130，折合 2026-11-22 18:01:45.404820130 +08，inode 44183562。旧回执未给出能配对的三元组，三个字段的变动情况均未知。本轮未开内容，不能凭 stat 宣称现场字节仍相同 [C22][C30][C43][C44]。

## 5–7　输入和运行环境 [C04][C20][C21][C35][C36][C38]
INPUTS_39_LIVE.tsv 第 2–14、15–27、28–40 行分别为 06、07、08。每颗六项为特征清单、折划分、账本头与索引、缓存索引、评估窗列表。七件为 eval_windows.csv、windows_index.csv、index_oi.npy、hcv_m_o.npy、hcv_m_i.npy、x_o.npy、columns_v1_0.csv。39 项逐件一致。EVIDENCE_241.tsv 第 2–421 行合计含 333 项运行环境、43 项代码、39 项输入和 5 件演练件 [C18][C20][C21][C23][C29][C33]。
三份现行配置各第 1 行的 ledger_dir 依次在 /home/thsxw/cl812_s06_rehearsal_01/ledgers/formal、cl812_s07_rehearsal_01/ledgers/formal、cl812_s08_rehearsal_01/ledgers/formal，后两项有相同 /home/thsxw/ 前缀。groups_path 均为 /home/thsxw/cl812_s06_production_01/groups.json。prepare241.py 第 33–41、57–71 行与三份绑定一致。plan.md 第 334–347、355–363 行约束做法，具体磁盘路径依据为绑定。第 267 行实际读取分组未在替身中发生 [C05][C06][C07][C09][C13][C38][C49]。
本机 parse43.py 和 PARSE43.tsv 第 2–44 行记录 42 个 Python 用 3.9.13 解析语法树及一个 Shell 用 Bash -n，均通过。未运行这些程序 [C35][C36]。

## 8　指定演练 [C01][C02][C03][C18][C62][C63]
#9402 预核后单次串行，生产清单 1cd6216bf2c49869356bc9cf9d58959bb90515139afc64943c1aeb37445a2fe8，四 CPU 线程、nice 19、ionice 2/7。台北 15:14:24 至 15:39:41 共 1,516.490 秒，三颗各 2,915 窗、五折相符，外层退出码各为 0 [C04][C18][C21][C24][C26][C27][C31]。
- 06 经原主管完整跑合成分支，900.923 秒含等待，公开回执 SHA256 1bfafeca026ca61cd6c7e7d903241f26563db8675379fb96f683edcad7818c5f [C18][C24][C25]。
- 07、08 独立调用原 LabelFree 和工作进程第 237–247 行的同一核验，309.150、305.440 秒。外层超时 28,800 秒。两颗均无全拟合、主管成功或正式时长证据 [C09][C18][C24][C26][C27][C28]。
- 未用正式 runs、authority 或正式预约，未清理，未签发启动。固定请求见 COMMANDS_r2.txt，原始停报规则维持 [C01][C18][C29][C30][C31][C32][C62][C65]。

## 9、10　启动草案和台账 [C03][C37][C45][C48][C60][C61]
审查方暂缓的三条理由与走查已记台账并回读。r2 另列父进程退出码、REFUSED、O4 和人工作业交接。最迟 12/16 02:51 为排程倒推，不能替代审查、环境清单已读或逐颗许可。未到放行状态 [C03][C37][C45][C48][C55][C60][C61]。

```claims
C01 | sha | T5\cl1273_wayformer_full_standin\DISPATCH_CL1273_WF241_FULL_STANDIN_r2.md | 2af96f7dc733fa84fd631056e9db82a17d09eb7f207e3b4b85b31851bb281188
C02 | sha | T5\cl1273_wayformer_full_standin\CLAIMS_DISPATCH_CL1273_WF241_FULL_STANDIN_r2.txt | abc66ef5de47d5a11bfbbb9f4261e93a127a80127bdd2eb40fdc54867d074429
C03 | sha | T5\cl1273_wayformer_full_standin\OWNER_CL1273.txt | 8d2d4ba958a0d17c3561a3d9f2799d8c93d1585743abfea4dcef2c7d299c9dca
C04 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229b_offline\production.manifest.sha256 | 1cd6216bf2c49869356bc9cf9d58959bb90515139afc64943c1aeb37445a2fe8
C05 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_place\20261006.json | a94915972f50fcebf7bfc64a605ded7ce1a45c1aa17e5b9b3088087bb9ecc85f
C06 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_place\20261007.json | 6ebed4e21c9ea6f5ec0b0cad8483c3e99490cad61df9bc626098ae4f0c07a98b
C07 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_place\20261008.json | 4fd1c852a419e7e80f111671fb47dee3db7077cc064cab82a81215be54a62f21
C08 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229b_offline\supervisor.py | 9284c359e7ec8885503da13dde3090406fc5c6951948896e139b376c070b1be8
C09 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\worker.py | 15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30
C10 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\inputs.py | 9c1414183e27af43bdb50461a49aac8eaa784dcd03d6cc9e644aac72e4a65af9
C11 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\launch\blindfit_launch.sh | 6e7a282dbc7b733a5471376bd5d381708669fd02a8917db4fde8756d83831c35
C12 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271a_readonly\REPORT_CL1271A_READONLY.md | de4e2cd7a84352c178dc64f85761763159f932fa14288a37b89238c371cb093c
C13 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1267a_members\REPORT_CL1267A_MEMBERS.md | 8caab604a0c0757bfb7804b3c85c727c08483ad254291e05f43e0e0e6b4a71b6
C14 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\REPORT_CL1229C.md | 50782edf68608219b09dc12b67d9aec700ec327cea46e210ebfd0747da9518ed
C15 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\launch241.py | 4f3c7b1f0fef5021fbff03736b36587261d9912b4d54e54d7a34848bf8294ed7
C16 | sha | T5\cl1271_wayformer_b_issuance\REPORT_CL1271_B_IDENTITY_AND_CODE43.md | 7c22a1d6b9096997b29aa5c3588c7c391cbafeb44c85c059a65cd1c206fa6862
C17 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_place\sign.json | e794f27487d55718dc6563a7ba961e5b6fdcb636dd370c235bfba5437ef9853c
C18 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\REPORT_CL1273_STANDIN.md | b81acca94257216f3c00b2e48ec34a1778d44263be31a68944cfbcf1cb099fd1
C19 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\CLAIMS_REPORT_CL1273_STANDIN.txt | 7862ec44e45d4ad4dbbff726932a5601459fcae56cddb7f6c0a316751b5d57a4
C20 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\INPUTS_39_LIVE.tsv | 7bec4ec0d2c35b9ece62a7d6a7980cff57f490e9851075173a1985a411ca0084
C21 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\EVIDENCE_241.tsv | 0010e7a6668bdd3d1fe4a48932bcc1285c0c0e10dc3e32eac071b93323928507
C22 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\stat_241.txt | f2c9a12565245176366371d806845fab40b86adf34f8d2e2ad72920c93a25fe0
C23 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\PREFLIGHT_241.json | 42094117b4532f3b7dfa9ed9c16adec1d13aaaeececb5c88a19e3be40fa160ec
C24 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\OUTCOMES_241.json | 6e40ad4464f4805d63f3820f6c8a023cdc9ef385e80d5e25977ec2c0b650f5f1
C25 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\PUBLIC_20261006.json | 1bfafeca026ca61cd6c7e7d903241f26563db8675379fb96f683edcad7818c5f
C26 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\status_008.txt | 9f9b96e277433e390ac582589f8edc035f1b93c52488c5a896f26ab58664b7b1
C27 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\series_r2.py | cdd791864d945f64c472fb41f3be038ccf545016bba61cc3cfad47bd8072000b
C28 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\load.py | ce2a7a56bfcdbbae6b9479835acf24a3191a50fdc0d4d64e5f73bf3d6aecb804
C29 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\stage.py | d2cfa4a83363e39080674fedbaa45bb140f88696495885d261e63276a49006c7
C30 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\stat.sh | 66757c1d1582f8a5ff6c8a0b195af3868096d40dd9527e632715cf6a8ce9c56a
C31 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\activate_r2.sh | 06d8fb6974d430645689cf959b2c47b83fe4f5a64c0e984db828d1bca3c21c17
C32 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\status.sh | cd4513d942853cea5d601bbdd2f446490630ed944abbaa9ede41377cd6efb947
C33 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\reconcile_241.py | b3be7a2f2f0943624b5cd5ad07f9b5d482a7c71ec002231a36d6a2363d5a1920
C34 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\outcomes_241.py | fb4d4b7d061c2b79da02b34b99a2393db2706663298de62e7761feb33e760c18
C35 | sha | T5\cl1273_wayformer_full_standin\parse43.py | 38f5ca9bdacc9d80329210e2ac21c62c3f2d3d72790be62d7b5ca4af2f80dd04
C36 | sha | T5\cl1273_wayformer_full_standin\PARSE43.tsv | 56de6f9d11213f052f32f87bf71d04a1399f13f4892412394a186448267ec08e
C37 | sha | T5\cl1273_wayformer_full_standin\LEDGER_CL1273_READBACK.txt | 14c7d17dec45d446836ad448980dd80f46a4534197578384159e32e1bf580e1c
C38 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\prepare241.py | 252835378f24e11c8f5b7caa8275cf9cd6414ee9da06dbeb61982cc53057fc65
C39 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\REPORT_CL1206_FIRST_r3.md | f9f284d3fc131df76d9310a76b8e46f38ad5d6927f5e809775f2e01c9c3b41c4
C40 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl131\cl131\common.py | 26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa
C41 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\blindfit_wf_a01\check_cl1025_blindfit.py | 8c72d74c3981d688eee6393fd0f610c02d31dc825c8e5e8802f86ce59000974f
C42 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7360_10.4.42.241\stdout.txt | cf0634c411f36e577176d6f3e30570591e3c0a9f9d7a36a0b5107e070bd69423
C43 | sha | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\DELIVERY_CL1001_SUPP02_FDE_r2.md | fe82a27c10e96d7ad8557035188b50ed551514e48a93cb3023ae37d02e069735
C44 | sha | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\records\bundle_s08\candidate_01\access_io.py | 67bd2eca56b5e368cbfef116428d1830a5f165ad6b928fd8d53cf2ea162d6bf3
C45 | sha | T5\cl1267_wayformer_b_live_and_issuance\GATE_CL1267_B_FINAL_AND_7B_SCHEDULE.md | 1abfc93b116d9cbc6f108140af7fb3ac9e81bede1c78d41d004024518aeea0a0
C46 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\REPORT_CL1206C_LOG_r2.md | dccdfd4e26ddb3d4e41aef1ba799e2e1a7cddc63479dd029b7271c3a90f9f879
C47 | sha | T5\cl1226_wf_unknown_exit_and_B\SIGN_CL1226_B_241_FIRST.md | 56c6692315eb04ae45bcf5e2d9b66b5df2b3d02b8b8c31b2c997c226d105e237
C48 | sha | T5\cl1226_wf_unknown_exit_and_B\ADDENDUM_CL1226_O4_UNKNOWN_EXIT_r3.md | 25edf593ede7c4e7c290beeccfa497234c703f1e77bd968ddb2b7bf375ec0ebf
C49 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\plan.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C50 | sha | T5\cl1271_wayformer_b_issuance\OWNER_CL1271_REVIEW.txt | 7e5daac7f5e254ba04f62353548acb1e57df7487ddf1a38e448d9a2c6b29da72
C51 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271a_readonly\REPORT_CL1271A_READONLY.md | de4e2cd7a84352c178dc64f85761763159f932fa14288a37b89238c371cb093c
C52 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271a_readonly\derive.py | ee4837f086e72505f00d61c8662d4a7bd13dcdd666120d369f81a12198439f6a
C53 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271a_readonly\ARGUMENTS.tsv | 0f2bf09c0237a38063bdfd876de3eca5361f6aed285b222a176b0af7a7aa25a2
C54 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229b_offline\supervisor.py | 9284c359e7ec8885503da13dde3090406fc5c6951948896e139b376c070b1be8
C55 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\receipt.py | 3ba1a4bc4cdc22f90d735eda7e55aad1de4bde9b52f9fb91e38489d0fe08e8ef
C56 | sha | T5\cl1227_wf_o4_b_owner_record\REPORT_CL1227_TIMESTAMP.md | b45df95bc81dcecafa64fc8d485b5118ad2e6f743d87372af89e19623a73d5f5
C57 | sha | T5\cl1267_wayformer_b_live_and_issuance\LOCK_OBSERVATION_CL1267.txt | e8bd74b8e86a4de88b9c580b110ec3ab0b3c1900f39994c0be58a02acac3a2bd
C58 | sha | T5\cl1271_wayformer_b_issuance\CODE43_CL1271.tsv | dd992124eb77e17ffd6d9948ba724dc69095c3116c2ea50fac0e813388d47a0c
C59 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\REPORT_CL1229C.md | 50782edf68608219b09dc12b67d9aec700ec327cea46e210ebfd0747da9518ed
C60 | sha | T5\cl1271_wayformer_b_issuance\DRAFT_CL1271_THREE_B_LAUNCH_ORDERS.md | bc84c255783003097dea9de0ba1492134cfc6cae0a6755b26d41807e19e68024
C61 | sha | T5\cl1278_cross_environment_review\OWNER_ENV_SIGNOFF.txt | 4577a89493f14b42d9b48e5ad5a5448516fef22a195cf4181b8b0f0972a41f95
C62 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\PLAN_CL1273_ACCEPTANCE_r2.md | e1a4d2b63451544a76a171897e7ae306281688bea396ba7ea94936b317d922f9
C63 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\CLAIMS_PLAN_CL1273_ACCEPTANCE_r2.txt | 5f55d05c35c74044992aec59746c1909dc65fcc9a3947f03e806548d59c2c09b
C64 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\stage.py | d2cfa4a83363e39080674fedbaa45bb140f88696495885d261e63276a49006c7
C65 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\COMMANDS_r2.txt | 5ade953471b0f1e92e9758bfad9538d270fc3ae45b4788a4e08439602608e958
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
