# MTR nuPlan 开发 06　29J 双卷接口和软件见证交接 [C6000][C6001]
Tier 1 - 本机接头错误会给出错误的准备结论。保留原始输出并停止使用，须按原审批另行核实现场 [C6053][C6054][C1800]。
Action: none
台北 2026-12-29 11:36。118 原岗按第 07 版 research-core、research-analysis 及核对纪律 v4 办理。下列 29j、29j_r2、29j_r3 均相对 T5/cl1332_mtr_nuplan_118/primary_29a/env_29h/29i。只有本机候选和人工验收，不含站端动作、业务接入、真实采样、标签、评分、留出、封存、签发或付费 [C13][C27][C4038][C6000][C6053][C6289]。
**结论**　复验 81 项全部符合，原始输出在 29j_r3/records/accept_29j.txt。下一项只备开发 06 最低可用性判定。独立环境参考及当步真实输入尚待原岗提供，不能据本件认定已经具备现场条件 [C6276][C6277][C6283][C6054][C6201][C6204][C6206]。

## 0　原据、更正与首证 [C6000][C6001][C1800]
原单和相邻回执已核填时摘要及末行。首核在 primary_29a/volume_29j，后续进入 29j。首单 10 件，原引用 28 项，按分工核 42 件普通来源。续单再核首拒、对照和原手例。旧 200 GB 条款由新令撤销，未见其他事实抵触。原预算、静态定位和旧现场观察不重做 [C6008][C6009][C6010][C6013][C6014][C6015][C6050][C6055][C6056][C6057][C6058][C6059][C6219][C6237][C6090][C6091]。
**引注首拒**　29j/PLAN_29J.md 与 CLAIMS_PLAN_29J.txt 均保留。原 C6131 把包外清单误引到第 20 行，独核见 runtime06.py 第 21 行。29j_r2 的同名计划和回执为首次通过件。除自动填时，仅计划第 155 行改动。脚本原件和同层另版字节相同。采用同层另目录是为保留原件、相对根和同名输入。差异、重核及初次诊断在 DELTA_PLAN_29J.txt、records/resume_step0.txt 和 records/diff_plan.txt [C6143][C6144][C6145][C6146][C6147][C6148][C6149][C6150][C6151][C6021][C6022][C6023][C6131][C6216][C6217][C6218][C6220][C6221][C6222]。
**手例首错**　29j_r2/records/accept_29j.txt fbe3ae620faf64435ee9ee78c05089714d062263599d71655e0e91df06633ee2 [C6152]。前 42 项观察均与预期相符。准备下组输入时第 410 行对原字典多取一次索引 0，报 KeyError，余 39 项当次未执行。原脚本 377b44e4ba52936118b9b4ddf22ffa59af5c4ad44a727d7a0d243732a0e902b0 [C6147]。保留 diag_case410.py 和 records/diag_case410.txt 64b34eafa3e1d2abc16d13356ff73bf78f3f120ad22b334a7b642962e985a4c9 [C6154]，第 4 至 14 行显示 args 的第一个元素即原磁盘字典。首次输出单列，不并入末次通过数 [C6153][C6223][C6224][C6225][C6226][C6227][C6228][C6229][C6233][C6234]。
按续令和 E 先留原因、差异及新计划。29j/DELTA_410_29J.txt 第 4 至 8 行给完整差分。仅在 29j_r3/accept_29j.py 第 410 行删除多余的 [0]，定位改为 rows[1][1][0]['body']。差 3 字节。程序比较及计划归一核对见 29j/records/diff410.txt d45aeb6821eb52cd83753818274b393e3a003aefb6279105c98a52f3c7a8803b [C6166]。除自检脚本路径、摘要与自动填时外，计划逐行不变。三件被验程序、输入、条件、项数和预期未变 [C6158][C6159][C6160][C6164][C6165][C6235][C6238][C6239][C6241][C6242][C6243][C6244][C6245][C6246]。
另有本机引注整理表达式多转义，在解析前结束。错误文本在 records/JS_DRAFT_ERROR_29J.txt，诊断在 records/resume410.txt 第 37 至 39 行。修正位置及取文范围见 DELTA_410_29J.txt 第 10、11 行。只用于定位原行，无文件命令执行，未进入被验程序 [C6157][C6159][C6160][C6236][C6240][C6169]。

## 1　验收计划与结果 [C6161][C6162][C6163][C6167]
实际使用 29j_r3/PLAN_29J.md 88af1a7508d6310a1f66b705ba200bba5402600cc3a1bd89955596ed39139a43 [C6162]，相邻回执 8b71e002766ccd6fb638a9984d1079b892268d7643742709f42be249236c98ce [C6163]。复验前固定二者和 29j_r3/accept_29j.py c7127bcd7d5bd1ade520b0080fc7fec5946bde8ec24a85afb3055b984342f723 [C6161]。命令、顺序及实参见 records/scan_end29j.txt 第 42 行。新版本完整执行一次，原始输出 79ce04d4628c44a2e080b362628203c34b284203e45653e2e1dc9beaba7486f3 [C6167]，末行通过。程序首末及三件被验件摘要复核相同。两版前 42 项逐行相同，后 39 项本次补齐 [C6247][C6248][C6249][C6276][C6277][C6278][C6279][C6280][C6281][C6282][C6283][C6291][C6293][C6294]。
- R1 至 R4 各 8、18、10、6 项。四步均经本步模板选择控制路径，错用他步拒绝。独立核时长、费用、承诺、原双轮和时窗。缺时长、凭据异组、未核余项及失效窗口均拒。人工例不会产生现场准入 [C6116][C6117][C6118][C6119][C6250][C6251][C6252][C6253][C6254][C6255][C6256][C6278]。
- R5、R6 各 5 项。四件预览仅 PC_LAYOUT_ONLY，原六件读回接通时为 PC_REVIEW_ONLY。人工原帧中 3 扇区对应旧表示 1536 字节，日志和其他费合列为 130 字节。错单位、异帧、换读回或历史属性、次步无前件均拒。未验证后三步的真实前序链 [C6120][C6121][C6125][C6126][C6127][C6140][C6257][C6258][C6259][C6260][C6261][C6262][C6263][C6264][C6278]。
- R7 至 R9 各 7、6、16 项。替身测量一次。独立来源缺失、同源替代或部署未明时不测。覆盖解释器、两库及包外四件的路径、字节、对象、父包和业务误导入。输出标明 SYNTHETIC_ONLY，无真实导入或站端装载结论 [C6122][C6123][C6124][C6265][C6266][C6267][C6268][C6269][C6270][C6271][C6272][C6273][C6274][C6275][C6278]。

## 2　下一笔和可审接点 [C6000][C6016][C6017]
首步准备稿 29j/P06_FIRST_29J.md 6ef9c31d20d6f874342c49438dd2f5c2cdd8b0270f686fa04de323b9fba914b7 [C6016]，相邻回执 c4cd4e050faa59f4a3ac14deb2b5a0a94a19890f0a77031b7b9103d77d9fac94 [C6017]。只请统筹接开发 01_s06_f3 的准备稿。06 评分、07 判定、07 评分分别后请。按 6.6 小时的原估算每卷各需十进制 100 GB。第 12774 号旧快照只扣控制量后高出约 93.99 和 66.96 GB，尚未扣齐其他承诺，不作本次准入或选卷。真实两轮需另令临发采集 [C6050][C6051][C6052][C6053][C6054][C6060][C6061][C6062][C6201][C6202][C6203][C6206][C4614]。
**双卷**　29j/sources29j.py c0b20e2bad7d902b2dbef48e3b698e5060e66c1e5d38f6bcc03c29f30ff56043 [C6018] 只装入已固定的普通程序缓冲。29j/volume29j.py aa061b41c2e0bdbabd03a4bf1869770c4d08f6a532f1febb38290bb403a1fa6f [C6019] 的 collect 按步取控制根。首步复用 disks06.disks，后三步只共用逐卷读取方法，另验各自根。Volumes.layout 按 C4610 的 adapt 和 decide 算布局。receive_first 接原预览，review_first 接原终核，review_later 仍走前序核对。没有许可、日志读取或作业启动入口 [C6100][C6101][C6102][C6106][C6107][C6108][C6133][C6136][C6137][C6138][C6139][C3206][C3207][C3208][C3209][C3322][C4606][C4610][C4493]。
本步必须由上游独核原件、分组、窗口、预估及互不重复。分别交 disks、keeper、estimate 的原出处和投影、完整费用、当时刻及凭据。纳秒时长向上取整秒。费用逐笔扣已体现部分，日志独列。以原双轮扇区差核写速，旧字节与合列费用只作同帧等价性检查。未自设有效时长，也不由回执字符串证明保管权或新鲜性 [C6053][C6063][C6064][C6065][C6097][C6098][C6103][C6104][C6105][C6132][C6207][C6208][C6209][C6210][C6211][C5046][C4231][C4120]。
**软件**　29j/load29j.py 4b6904cefb17ace292db3bffccfb18981b280dabe7b4c392b669e2200bb185fd [C6020]。实际候选为 sibling，模拟入口为 simulate。前者只供另批的同环境短进程，按原解释器、搜索根、禁卡和线程设置核主机、解释器及版本。按原 measure 的搜索顺序约束母包路径。同进程对 NumPy、h5py 再比模块对象的名称、来源、入口文件、版本和原测字节。包外 cl149_gate、cl131、cl131.common、cl131.scoring 与包内 15 件只定位解析实址和比对字节，不导入。业务进程中的实际加载仍未证实 [C6081][C6082][C6083][C6084][C6110][C6111][C6112][C6113][C6114][C6130][C6131][C6134][C6135][C6205][C6212][C6213][C6214][C3201][C4607]。
**剩余凭据**　由原环境岗给与本步实测来源分开的完整基准，交统筹独立核认 env_pin。历史主机约束、解释器与 NumPy 的部分依据、h5py 原观察和第 12775 号四件静态源码不能自行填为独立预期。仍缺同范围主机、解释器实址和补丁版、三版本、各入口路径和实址字节的独立确认及部署证明。统筹另核日志初始对账、占用、费用和真实许可，临发再核当次双卷、原历史属性、主备、六件及接收。此处列本单未给的前提，无目录缺件断言 [C6085][C6086][C6087][C6088][C6089][C6099][C6109][C6128][C6129][C6204][C6206][C6215][C3323][C4617][C4618][C6011][C6012]。

## 3　前提底单和破坏性命令扫描 [C1800][C6155][C6156][C6168][C6169]
本会话原始底单和词命中附 29j/records/scan_29j.txt dcea46ce0a6d1b57a1f79f9c7908fd0c4b3d46003815fd520aff8e78f5c45e10 [C6156] 及 records/scan_end29j.txt 4a212857eb97553b7c46f5c4d7fb093ae07f8730bd81f9c917ac7261715cad5d [C6169]。扫描程序分别为 scan_29j.py 和 scan_end29j.py。自派单首次定位字节 194916920 至 200412587，再续至 200788100。共 57 加 13 个工具输入。首段两处 SSH 字面来自本机来源脚本注释和扫描说明，次段两处来自引注差异说明和扫描说明。无实际远端命令、删除、覆盖原件或待附站端行段 [C6200][C6230][C6231][C6232][C6240][C6284][C6285][C6286][C6287][C6289]。
扫描按调用记录和文件名提及生成，不能代替操作系统文件追踪。第 0 节依据原批、首拒和差异件，第 1 节依据原计划、原始输出及前后摘要，第 2 节依据准备稿、候选、原模板、预算与历史交接。两段底单中的前提、背景和工具逐行列明。首段预列的停点文稿名由后续更正令接替，本次交付以本稿及相邻回执为准。手工补列脚本内部读取、宿主工具、后续本机撰写、文证与最终摘要。无主动目录搜索或重开旧现场件的需要 [C6014][C6156][C6169][C6288][C6289][C6290][C6291][C6292]。
SUPERSEDED-OK PLAN_29J.md 同名计划逐版保留，29j 首拒，29j_r2 首次合格，29j_r3 仅替换自检绑定 [C6143][C6022][C6162][C6244]。
SUPERSEDED-OK CLAIMS_PLAN_29J.txt 三份旁证各自记当版结论，不混用 [C6144][C6023][C6163][C6248]。
SUPERSEDED-OK accept_29j.py 原件及首次运行版保留作首错依据，完整复验使用单行更正版 [C6021][C6147][C6161][C6242]。
SUPERSEDED-OK accept_29j.txt 首次与更正后的原始输出各保留一份，按各自程序核 [C6152][C6167][C6293]。
SUPERSEDED-OK DISPATCH_NUPLAN_DEV_FOUR_PREP_20261226.md 沿原交接或第 3 项指定版本，既有说明只作来源和旧接口依据，容量与写速以本次批准版为准 [C4490][C6000]。
SUPERSEDED-OK NEXT_RUNTIME_PRIMARY_29I.md 沿原交接或第 3 项指定版本，既有说明只作来源和旧接口依据，容量与写速以本次批准版为准 [C4496][C6000]。
SUPERSEDED-OK desk29j.py 沿原交接或第 3 项指定版本，既有说明只作来源和旧接口依据，容量与写速以本次批准版为准 [C4610][C6000]。
SUPERSEDED-OK HANDOFF_DEV0607_PC26.md 沿原交接或第 3 项指定版本，既有说明只作来源和旧接口依据，容量与写速以本次批准版为准 [C4400][C6000]。
SUPERSEDED-OK HANDOFF_P06_29A_r2.md 沿原交接或第 3 项指定版本，既有说明只作来源和旧接口依据，容量与写速以本次批准版为准 [C6011][C6000]。
SUPERSEDED-OK CLAIMS_HANDOFF_P06_29A_r2.txt 沿原交接或第 3 项指定版本，既有说明只作来源和旧接口依据，容量与写速以本次批准版为准 [C6012][C6000]。
SUPERSEDED-OK BINDINGS_0607.in.json 沿原交接或第 3 项指定版本，既有说明只作来源和旧接口依据，容量与写速以本次批准版为准 [C3322][C6000]。
SUPERSEDED-OK PREFLIGHT_241.in.json 沿原交接或第 3 项指定版本，既有说明只作来源和旧接口依据，容量与写速以本次批准版为准 [C3323][C6000]。
SUPERSEDED-OK witness.py 沿原交接或第 3 项指定版本，既有说明只作来源和旧接口依据，容量与写速以本次批准版为准 [C3201][C6000]。
SUPERSEDED-OK HANDOFF_P06_OUTER_29I.md 沿原交接或第 3 项指定版本，既有说明只作来源和旧接口依据，容量与写速以本次批准版为准 [C4617][C6000]。
SUPERSEDED-OK CLAIMS_HANDOFF_P06_OUTER_29I.txt 沿原交接或第 3 项指定版本，既有说明只作来源和旧接口依据，容量与写速以本次批准版为准 [C4618][C6000]。
SUPERSEDED-OK runtime06.py 沿原交接或第 3 项指定版本，既有说明只作来源和旧接口依据，容量与写速以本次批准版为准 [C4607][C6000]。
SUPERSEDED-OK disks06.py 沿原交接或第 3 项指定版本，既有说明只作来源和旧接口依据，容量与写速以本次批准版为准 [C4606][C6000]。
SUPERSEDED-OK admin_link.py 沿原交接或第 3 项指定版本，既有说明只作来源和旧接口依据，容量与写速以本次批准版为准 [C5046][C6000]。
SUPERSEDED-OK prepare.py 沿原交接或第 3 项指定版本，既有说明只作来源和旧接口依据，容量与写速以本次批准版为准 [C4493][C6000]。
SUPERSEDED-OK entry29.py 沿原交接或第 3 项指定版本，既有说明只作来源和旧接口依据，容量与写速以本次批准版为准 [C4120][C6000]。
SUPERSEDED-OK 01_s06_f3.in 沿原交接或第 3 项指定版本，既有说明只作来源和旧接口依据，容量与写速以本次批准版为准 [C3206][C6000]。
SUPERSEDED-OK 02_s06_score.in 沿原交接或第 3 项指定版本，既有说明只作来源和旧接口依据，容量与写速以本次批准版为准 [C3207][C6000]。
SUPERSEDED-OK 03_s07_f3.in 沿原交接或第 3 项指定版本，既有说明只作来源和旧接口依据，容量与写速以本次批准版为准 [C3208][C6000]。
SUPERSEDED-OK 04_s07_score.in 沿原交接或第 3 项指定版本，既有说明只作来源和旧接口依据，容量与写速以本次批准版为准 [C3209][C6000]。
SUPERSEDED-OK receive06.py 沿原交接或第 3 项指定版本，既有说明只作来源和旧接口依据，容量与写速以本次批准版为准 [C4231][C6000]。
```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C6000 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_VOLUME_ORDER_29J.md | ecc33b9e0214ff8bfc3cc19f3b5bd350267b65d4cc95a44342753f1f56dc0beb
C6001 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_VOLUME_ORDER_29J.txt | 5c67993fa75a14c38ccf133d303d67e98d26d2c5697839b6c9e444b12a961263
C6008 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\volume_29j\step0_volume.py | 37bf52fa0edaa8437ae20c6fef17506d2a90bdfa9ff3817e6b260ae67b1126b8
C6009 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\volume_29j\records\step0_volume.txt | abad154d7fca711c6fe8e46372b59b661441738d71017dcedce3e3a9c236fba2
C6010 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\volume_29j\records\BOUNDARY_29J.txt | 3002040440ae7732f16e24501464b5bcef919eab75b1da3f9f5028108427028d
C6013 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\source_29j.py | c3bc6c1567525322889dc14872f2b5ea0364c6f8779e031f2353c151adffb9db
C6014 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\source_29j.txt | 437cefdb83ce22238d30dc6f111f302289956b2fd04ae8ff060fd7dd70d00365
C6015 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\ORIGIN.txt | 01b152d5f627efb1b0927b5d5ed1f218fb7f4b68e219e8bec8538403d6a492a3
C4557 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_29j.json | b8102c2b05939e8f2653d6db2542d852df6c44804cb83ab60ed0a309c6e142f8
C4550 | sha | T5\cl_mainline_second_use_20261226\NOTE_TO_COORDINATOR_SUPP04_AND_SPEED_20261229.md | 3f21254d7968936abd2bb0611b8641bc3346ac274bf3483f3e1fa179ba43f43d
C4490 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_NUPLAN_DEV_FOUR_PREP_20261226.md | 271e53ab802b8b0c08aecdbfd489b15a8ec91bc758ab598982dbaee65320c5c7
C4496 | sha | T5\cl_mainline_coord_resume_20261226\takeover\NEXT_RUNTIME_PRIMARY_29I.md | d8b20984fcd6ff5f6c5e1351d893b7e7d03a41460291acb314881ff354557a96
C4610 | sha | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | c1267faba86d53bfd94a4329b47151b268800eb42712d506a2ba9304651a6bad
C4614 | sha | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\records\first.txt | 15cdd387c2f423770e021a11f91abe3b0ad7db173239243d8a446cffeeaf5923
C4616 | sha | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\records\desk.diff | 406e3741ab35c892e8c62e443b69c86dba1616c79e6dffb95b943f78237686a9
C4400 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365
C6011 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\HANDOFF_P06_29A_r2.md | 35d4a3ff6d1cf6180cd3340abe6f0b7c9574217f5dcbb8abb93e1479a4896100
C6012 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\CLAIMS_HANDOFF_P06_29A_r2.txt | 4fd8d9d70d7102f1efdec3845c3fa736af9a5372f05656654ac35c49db47321d
C3322 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\BINDINGS_0607.in.json | 62029fbdfeb22b4c387bbea47e403989d5b701bde4545c30429ca0bbb6544f32
C3323 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f
C3201 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158
C4617 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\HANDOFF_P06_OUTER_29I.md | 6c3be62c02e6a6b35e78032cf9af048dd11079d8763afe725b6e976fee9fc51d
C4618 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\CLAIMS_HANDOFF_P06_OUTER_29I.txt | 114c8cb451922e7f8fb175e112209660efefbc08ece255d0964eb4c43d50cc20
C4567 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\verify_primary29j.txt | 96bd876c4f08105a7604a42205d2cdbd1e2265966c2ec9e9a3fd15576e65fde2
C4607 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996
C4606 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\disks06.py | 69dc4635ea075d9783c481b89058aa325aa08be87ef5c50d00ea33d4a4bd09b6
C5046 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649
C4493 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prepare.py | 45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423
C4120 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\entry29.py | f2a568cee62e0e0c603f10fd0ade176d240d02e080f52c647809dce99c4247d8
C3206 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\01_s06_f3.in | 1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd
C3207 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\02_s06_score.in | 3eaa20fe31f7d8427a13c71bd51a6514def9e57832aebc5e1812ad06d5f3a4a3
C3208 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\03_s07_f3.in | 0a69d100a06f7504d8553b25d7f56efd70b15a2bf05fcff8a5ec0df7bb36e97f
C3209 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\04_s07_score.in | 9fef3fea3afaf7ce1befdb73ba51161e55e6b4adf9db93ed7207cf692355dd76
C4231 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33
C6016 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\P06_FIRST_29J.md | 6ef9c31d20d6f874342c49438dd2f5c2cdd8b0270f686fa04de323b9fba914b7
C6017 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\CLAIMS_P06_FIRST_29J.txt | c4cd4e050faa59f4a3ac14deb2b5a0a94a19890f0a77031b7b9103d77d9fac94
C6018 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\sources29j.py | c0b20e2bad7d902b2dbef48e3b698e5060e66c1e5d38f6bcc03c29f30ff56043
C6019 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | aa061b41c2e0bdbabd03a4bf1869770c4d08f6a532f1febb38290bb403a1fa6f
C6020 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\load29j.py | 4b6904cefb17ace292db3bffccfb18981b280dabe7b4c392b669e2200bb185fd
C6021 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\accept_29j.py | 377b44e4ba52936118b9b4ddf22ffa59af5c4ad44a727d7a0d243732a0e902b0
C6143 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\PLAN_29J.md | 8f44016b0d44507270abed01a02c5b9624894cf832ffa0c4934a3d64c97a508e
C6144 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\CLAIMS_PLAN_29J.txt | b78f8797f6526322a24645edcd36a09258822e39989ef1c9e15531d44fb4f282
C6145 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\resume_step0.py | eaf3366284f7b48b34a2a20dbf93244f29eb48116227858ff9cef3d4ac5ffef9
C6146 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\resume_step0.txt | ed3dfa2b18ec71849c6ca677d289c5dc39646486a96617bb317fef2a4c291ea4
C6022 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r2\PLAN_29J.md | 969abd705467a44f14f7ee195b1dcef20c2785576f55d5f9133cc8b583e9e1a2
C6023 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r2\CLAIMS_PLAN_29J.txt | 50628a4b4206b8b7e40b87d3fcd9215488d075406a97e9995edd49fe6162d5a7
C6147 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r2\accept_29j.py | 377b44e4ba52936118b9b4ddf22ffa59af5c4ad44a727d7a0d243732a0e902b0
C6148 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\DELTA_PLAN_29J.txt | 2ba177dee8309f4e4a3025636a81b16addd9c6ff136c9f23f479c3ffd28041ee
C6149 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r2\records\ORIGIN.txt | 1305011004691d94c19e2a86353c25abaf91c754b9872e70f1cc0ad2873b87cb
C6150 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\diff_plan.py | bf271c269ec0c558c3a041af9e81e0b3417fd32e71d54a08b854c7e0fadb0a9c
C6151 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\diff_plan.txt | 24746c4ab27b83ab455c66b45ef8f3bcaefe3a8b851ccc073fcd029f3df9684a
C6152 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r2\records\accept_29j.txt | fbe3ae620faf64435ee9ee78c05089714d062263599d71655e0e91df06633ee2
C6153 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\diag_case410.py | c6a46b0ea3a039eeaa02900334d0bfcd2869187d289f838e603cd310e16a49de
C6154 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\diag_case410.txt | 64b34eafa3e1d2abc16d13356ff73bf78f3f120ad22b334a7b642962e985a4c9
C6157 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\JS_DRAFT_ERROR_29J.txt | 4359f15e6157dd2c1fd8af189d438e956c369eb64bfdce01b225f1b951dbc0dd
C6155 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\scan_29j.py | b9b48a98134b0979b6024044aa3f4508cc41447732b681574bc0208e1d9f30b6
C6156 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\scan_29j.txt | dcea46ce0a6d1b57a1f79f9c7908fd0c4b3d46003815fd520aff8e78f5c45e10
C6158 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\resume410.py | 5eb05e191a4ca83f840a9833db3effa48e7f4e9754fa30a7ef9e9d3c2613ca51
C6159 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\resume410.txt | 714b283092f6b4b7415c1799c2d1c22dd375d8244b904218d3e4b9182598456d
C6160 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\DELTA_410_29J.txt | 89759eab9e9e595ef9b524eaa4ef7ba2afd9609074bc5254bac38c84824cdaa6
C6161 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\accept_29j.py | c7127bcd7d5bd1ade520b0080fc7fec5946bde8ec24a85afb3055b984342f723
C6162 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\PLAN_29J.md | 88af1a7508d6310a1f66b705ba200bba5402600cc3a1bd89955596ed39139a43
C6163 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\CLAIMS_PLAN_29J.txt | 8b71e002766ccd6fb638a9984d1079b892268d7643742709f42be249236c98ce
C6164 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\records\ORIGIN.txt | e14a943b920fa819b6678e61dcfa7b9cea3a888636e14248ac971d96aed1f956
C6165 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\diff410.py | cac206f3dd1c576c1d69c0f3d17eb0c1484224ae803230171008383a74781a59
C6166 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\diff410.txt | d45aeb6821eb52cd83753818274b393e3a003aefb6279105c98a52f3c7a8803b
C6167 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\records\accept_29j.txt | 79ce04d4628c44a2e080b362628203c34b284203e45653e2e1dc9beaba7486f3
C6168 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\scan_end29j.py | d041698d83ec387bdf12613ecf369f9d7f0c8f65cf618c842ebcb0463a6ee60e
C6169 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\scan_end29j.txt | 4a212857eb97553b7c46f5c4d7fb093ae07f8730bd81f9c917ac7261715cad5d
C6050 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_VOLUME_ORDER_29J.md | 4 | contains "新旧不可串用"
C6051 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_VOLUME_ORDER_29J.md | 6 | contains "三倍 b 向上进到 10 GB 整倍"
C6052 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_VOLUME_ORDER_29J.md | 7 | contains "旧样本不得作现准入"
C6053 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_VOLUME_ORDER_29J.md | 8 | contains "首步的采集器不得当其他三步使用"
C6054 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_VOLUME_ORDER_29J.md | 9 | contains "仅下一步 06 判定备请本人决定"
C6055 | line | T5\cl1332_mtr_nuplan_118\primary_29a\volume_29j\records\step0_volume.txt | 2 | contains "C6001 last observed RESULT: PASS"
C6056 | line | T5\cl1332_mtr_nuplan_118\primary_29a\volume_29j\records\step0_volume.txt | 3 | contains "C6001 filled observed"
C6057 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\source_29j.txt | 6 | contains "all cited paths and hashes observed 28"
C6058 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\source_29j.txt | 46 | contains "file keys 42"
C6059 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\source_29j.txt | 97 | contains "RESULT: PASS"
C6060 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | 31 | contains "max(MIN_SECONDS"
C6061 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | 32 | contains "100*GB"
C6062 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | 33 | contains "10*GB*t"
C6063 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | 100 | contains "512*HOUR_NS"
C6064 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | 101 | contains "m['extra']-m['logs']"
C6065 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | 106 | contains "v[k]['writes'],-net[k]"
C6081 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 63 | contains "业务模块只按既有搜索路径定位并核源码摘要，不导入"
C6082 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 29 | contains "module=import_module(name)"
C6083 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 38 | contains "PathFinder.find_spec"
C6084 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 39 | contains "socket.gethostname()"
C6085 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\HANDOFF_P06_OUTER_29I.md | 28 | contains "newslab-server-241"
C6086 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\HANDOFF_P06_OUTER_29I.md | 29 | contains "没有独立锁定补丁号"
C6087 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\HANDOFF_P06_OUTER_29I.md | 30 | contains "h5py 3.16.0"
C6088 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\HANDOFF_P06_OUTER_29I.md | 31 | contains "尚缺完整独立来源"
C6089 | line | T5\cl_mainline_coord_resume_20261226\takeover\records\verify_primary29j.txt | 65 | contains "SOURCE_BYTES"
C6090 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\records\desk.diff | 15 | contains "'floor'"
C6091 | line | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_29j.json | 10 | contains "按写入量重定"
C6092 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\BINDINGS_0607.in.json | 13 | contains "01_s06_f3"
C6093 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\BINDINGS_0607.in.json | 16 | contains "minimum_usability_gate"
C6094 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\BINDINGS_0607.in.json | 17 | contains "custodian_initial"
C6095 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prepare.py | 15 | contains "04_s07_score"
C6096 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\disks06.py | 12 | contains "01_s06_f3"
C6097 | line | T5\cl1332_mtr_nuplan_118\primary_29a\entry29.py | 65 | contains "a['sectors'])*512"
C6098 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 77 | contains "'pending' if kind == 'promise' else 'extra'"
C6099 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 102 | contains "independent reference"
C6100 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\sources29j.py | 25 | contains "def checked"
C6101 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | 34 | contains "def collect"
C6102 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | 36 | contains "Only step 1"
C6103 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | 122 | contains "expected_seconds="
C6104 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | 68 | contains "def _charges"
C6105 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | 119 | contains "fresh_window"
C6106 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | 172 | contains "def receive_first"
C6107 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | 194 | contains "def review_first"
C6108 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | 204 | contains "def review_later"
C6109 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\load29j.py | 68 | contains "independence"
C6110 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\load29j.py | 114 | contains "runtime.runtime_observed"
C6111 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\load29j.py | 120 | contains "backend.loaded(name)"
C6112 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\load29j.py | 123 | contains "admin.runtime_reference"
C6113 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\load29j.py | 128 | contains "scoring_process_attested=False"
C6114 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\load29j.py | 136 | contains "def simulate"
C6115 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\accept_29j.py | 415 | contains "len(seen),81"
C6116 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\accept_29j.py | 215 | contains "R1.control."
C6117 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\accept_29j.py | 221 | contains "R2.duration."
C6118 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\accept_29j.py | 222 | contains "R3.net."
C6119 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\accept_29j.py | 233 | contains "R4.expire."
C6120 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\accept_29j.py | 267 | contains "R5.receive"
C6121 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\accept_29j.py | 319 | contains "R6.full"
C6122 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\accept_29j.py | 373 | contains "R7.distinction"
C6123 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\accept_29j.py | 392 | contains "R8."
C6124 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\accept_29j.py | 403 | contains "R9.object."
C6125 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 232 | contains "entry.preview_06"
C6126 | line | T5\cl1332_mtr_nuplan_118\primary_29a\entry29.py | 131 | contains "desk.review(0,state"
C6127 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | 149 | contains "len(archive)==i"
C6128 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 28 | contains "无此源"
C6129 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 47 | contains "runtime_difference"
C6130 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 92 | contains "business_imported"
C6131 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 21 | contains "OUTER ="
C6132 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | 145 | contains "different_projection"
C6133 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | 167 | contains "def layout"
C6134 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\load29j.py | 131 | contains "def sibling"
C6135 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\load29j.py | 80 | contains "library_preloaded"
C6136 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 33 | contains "spec_template"
C6137 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | 35 | contains "def adapt"
C6138 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | 81 | contains "def decide"
C6139 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | 148 | contains "def review"
C6140 | line | T5\cl1332_mtr_nuplan_118\primary_29a\entry29.py | 102 | contains "ROLES"
C6141 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\P06_FIRST_29J.md | 13 | contains "控制根"
C6142 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\CLAIMS_P06_FIRST_29J.txt | 2 | contains "draft sha256 after fill:"
C6200 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\source_29j.py | 248 | contains "old SSH record"
C6201 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\P06_FIRST_29J.md | 8 | contains "795 窗"
C6202 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\P06_FIRST_29J.md | 11 | contains "10 GB 整倍"
C6203 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\P06_FIRST_29J.md | 12 | contains "93988468736"
C6204 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\P06_FIRST_29J.md | 16 | contains "独立签认"
C6205 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\P06_FIRST_29J.md | 17 | contains "只许实际导入"
C6206 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\P06_FIRST_29J.md | 18 | contains "六件顺序"
C6207 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | 87 | contains "c['total'] - c['reflected']"
C6208 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | 110 | contains "admin.digest(ref['receipt'])"
C6209 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | 111 | contains "admin.pin(obj)"
C6210 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | 112 | contains "proof['fresh_at_handoff']"
C6211 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | 129 | contains "never used to price the disks"
C6212 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\load29j.py | 38 | contains "PathFinder.find_spec"
C6213 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\load29j.py | 46 | contains "sys.modules.get(name)"
C6214 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\load29j.py | 48 | contains "module.__spec__.origin"
C6215 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\load29j.py | 104 | contains "deployed is True"
C6216 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\resume_step0.txt | 10 | contains "retained first refusal"
C6217 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\resume_step0.txt | 14 | contains "claim C6131 failed"
C6218 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\resume_step0.txt | 20 | contains "[21] expected [21]"
C6219 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\resume_step0.txt | 33 | contains "RESULT: PASS"
C6220 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\diff_plan.txt | 11 | contains "script bytes observed True"
C6221 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\diff_plan.txt | 18 | contains "normalized differing lines observed [155]"
C6222 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\diff_plan.txt | 27 | contains "RESULT: PASS"
C6223 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r2\records\accept_29j.txt | 75 | contains "other_body=rows[1][1][0][0]"
C6224 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r2\records\accept_29j.txt | 76 | contains "KeyError: 0"
C6225 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\diag_case410.txt | 4 | contains "return dict(scope=scope"
C6226 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\diag_case410.txt | 6 | contains "raw_disk = packet"
C6227 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\diag_case410.txt | 7 | contains "return [raw_disk,keeper"
C6228 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\diag_case410.txt | 9 | contains "rows.append((svc,args))"
C6229 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\diag_case410.txt | 14 | contains "source 410"
C6230 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\scan_29j.py | 356 | contains "new SSH line range"
C6231 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\scan_29j.txt | 2 | contains "194916920 to snapshot length 200412587"
C6232 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\scan_29j.txt | 61 | contains "call count 57"
C6233 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\scan_29j.txt | 147 | contains "42 of planned 81 not reached 39"
C6234 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\scan_29j.txt | 149 | contains "printed expectations 42"
C6235 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\resume410.txt | 32 | contains "diagnostic L410 observed True"
C6236 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\resume410.txt | 39 | contains "Unterminated group"
C6237 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\resume410.txt | 41 | contains "RESULT: PASS"
C6238 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\DELTA_410_29J.txt | 8 | contains "other_body=rows[1][1][0]['body']"
C6239 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\DELTA_410_29J.txt | 9 | contains "输入、被验件、81 项及其预期、条件均不改"
C6240 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\DELTA_410_29J.txt | 11 | contains "保留 SSH"
C6241 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\diff410.txt | 15 | contains "revised 410 observed"
C6242 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\diff410.txt | 17 | contains "byte diff observed True"
C6243 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\diff410.txt | 18 | contains "observed 3 expected 3"
C6244 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\diff410.txt | 19 | contains "differences observed []"
C6245 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\diff410.txt | 20 | contains "plan complete observed True"
C6246 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\diff410.txt | 29 | contains "RESULT: PASS"
C6247 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\records\accept_29j.txt | 1 | contains "self observed"
C6248 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\records\accept_29j.txt | 3 | contains "last observed RESULT: PASS"
C6249 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\records\accept_29j.txt | 4 | contains "C6023 filled observed"
C6250 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\records\accept_29j.txt | 32 | contains "wrong_control expected wrong_control"
C6251 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\records\accept_29j.txt | 38 | contains "fresh_window expected fresh_window"
C6252 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\records\accept_29j.txt | 55 | contains "R1.control.04_s07_score"
C6253 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\records\accept_29j.txt | 63 | contains "observed duration expected duration"
C6254 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\records\accept_29j.txt | 65 | contains "observed incomplete"
C6255 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\records\accept_29j.txt | 71 | contains "observed fresh_review"
C6256 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\records\accept_29j.txt | 72 | contains "same_obligation"
C6257 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\records\accept_29j.txt | 73 | contains "PC_LAYOUT_ONLY"
C6258 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\records\accept_29j.txt | 76 | contains "observed (1536, 130)"
C6259 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\records\accept_29j.txt | 77 | contains "different_projection"
C6260 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\records\accept_29j.txt | 78 | contains "PC_REVIEW_ONLY"
C6261 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\records\accept_29j.txt | 79 | contains "readback expected readback"
C6262 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\records\accept_29j.txt | 80 | contains "sample expected sample"
C6263 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\records\accept_29j.txt | 81 | contains "history.mtime_s"
C6264 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\records\accept_29j.txt | 82 | contains "order expected order"
C6265 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\records\accept_29j.txt | 83 | contains "SYNTHETIC_ONLY"
C6266 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\records\accept_29j.txt | 84 | contains "R7.parent"
C6267 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\records\accept_29j.txt | 85 | contains "reference expected reference"
C6268 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\records\accept_29j.txt | 86 | contains "independence expected independence"
C6269 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\records\accept_29j.txt | 87 | contains "deployment expected deployment"
C6270 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\records\accept_29j.txt | 89 | contains "observed 0 expected 0"
C6271 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\records\accept_29j.txt | 95 | contains "business_imported"
C6272 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\records\accept_29j.txt | 96 | contains "R9.path.cl149_gate"
C6273 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\records\accept_29j.txt | 103 | contains "R9.bytes.cl131.scoring"
C6274 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\records\accept_29j.txt | 108 | contains "R9.object.numpy"
C6275 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\records\accept_29j.txt | 110 | contains "R9.object.h5py"
C6276 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\records\accept_29j.txt | 112 | contains "unique cases observed 81 expected 81"
C6277 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\records\accept_29j.txt | 113 | contains "planned observed 81 expected 81"
C6278 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\records\accept_29j.txt | 114 | contains "case counts"
C6279 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\records\accept_29j.txt | 115 | contains "C6018"
C6280 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\records\accept_29j.txt | 116 | contains "C6019"
C6281 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\records\accept_29j.txt | 117 | contains "C6020"
C6282 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\records\accept_29j.txt | 118 | contains "self observed"
C6283 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\records\accept_29j.txt | 119 | contains "RESULT: PASS"
C6284 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\scan_end29j.txt | 2 | contains "200412587 to snapshot length 200788100"
C6285 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\scan_end29j.txt | 7 | contains "保留 SSH"
C6286 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\scan_end29j.txt | 16 | contains "new SSH call"
C6287 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\scan_end29j.txt | 19 | contains "call count 13"
C6288 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\scan_end29j.txt | 38 | contains "prospective names"
C6289 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\scan_end29j.txt | 39 | contains "Manual local-only operations"
C6290 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\scan_end29j.txt | 40 | contains "single literal replacement"
C6291 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\scan_end29j.txt | 42 | contains "PC: python -IB"
C6292 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\scan_end29j.txt | 43 | contains "Manual after snapshot"
C6293 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\scan_end29j.txt | 47 | contains "printed first 42 unchanged observed True"
C6294 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\scan_end29j.txt | 48 | contains "later printed cases 39"
```
