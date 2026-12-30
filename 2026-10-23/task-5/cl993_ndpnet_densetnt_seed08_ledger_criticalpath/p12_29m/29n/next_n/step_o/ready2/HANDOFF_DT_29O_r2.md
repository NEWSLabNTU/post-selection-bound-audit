# DenseTNT P12　29O 软件核收与本机控制接入交班 [C79][C80][C84]
Tier 1 - 若误把软件核收当作业务凭据，会误用原号，须依原受理、原岗审计及另批业务范围区分 [C01][C03][C79]。
Action: none

**软件已实退，业务未启** [C84][C93]。
台北 2026-12-29，专属域 P12_DT_29O_AUDIT01 的 software 序号 1 对应 P12_DT_INSTALL_29O01，14:38:35 开始、14:38:38 结束，包装器退出 0、实际退出 0，状态 SOFTWARE_READ_BACK，56 件软件核回，控制未写 [C79][C84][C93][C108][C109]。
短口已在原会话交还，本号已用 [C79][C84]。
本件供行政核对与后续独立工程用，不提供重取入口 [C03][C05][C79][C84]。

## 1　第零步及依据 [C09][C10]
先核安装准备第四版、独享审计、接入第二项及补引证第二项各自的原字节、相邻回执末行和填时后对应关系，按原第七版两技能及核对纪律办理 [C01][C02][C03][C04][C05][C06][C07][C08][C20][C21][C22][C23]。
准备阶段原有的不得接站条款保留，实发依据为后到的本号软件令、相邻回执及原统筹同次当班独占交接，适用范围限软件 [C03][C07][C79][C80][C82][C83]。
本岗收到当班无撤回、无同号在途、上次短口已收和长作业不动的直接交接 [C79][C82]。
发前核正式令和回执、31 项普通文件绑定、8 个外层执行角色、原口请求行和时段，原岗被保护的日志位未用，未见与受理理由矛盾的原证 [C79][C80][C81][C82][C83][C106][C107]。
不重新打开以往业务材料，未动运行中作业。本次实退记录限定在原受理用途，不能证明真实业务的访问、计数、时延、峰值或结果 [C79][C84][C88][C93]。

## 2　软件与本机验收计划 [C01][C05]
- 清单逐件核对相对位置、长度和摘要，56 件共 418877 字节，55 份 Python 语法检查，另一份为原 basis 说明。清单规则拒绝重名、跳级与错内容。脚本、先锁计划、包构造和输出见本条 [C12][C24][C25][C41][C42][C58][C59][C60][C61]。
- 同一安装体用虚构文件系统核 65 个目录、56 件、逐字节读回，错设备、父身份、额外写权、链接、单字节差异、重占、短写、损坏读回及容量不足均按计划拒绝。候选通过原命令检查和本机语法解析。此处为验前替身，真实接收另见第 3 节 [C11][C27][C44][C54][C59][C60][C61]。
- 软件依赖按原路径核至实际入口调用。共用表的十二项中七项在本格逐字相同。run_approved.py、foreground_29n.py、joint_budget.py 属共用调度和核收增量，未夹带安装。runtime_n.py、single_r3.py 属另一格。原监督和工作者均已在原入口，不能为接共用层另起父端 [C13][C14][C17][C18][C24][C94][C95]。
- 本机曾核仅读取指定采样事件及拒绝额外延迟打开，原计算观察从工作者装载后开始。语法、导入路径和虚构事件无法证明站端运行库全部兼容，也无法观察原生库的全部系统调用 [C14][C24][C28][C45][C55][C94]。

## 3　原岗审计、首拒及核收 [C03][C07][C79]
- 以同一账户原包装器字节建本岗独享实例。发前及使用期间持有原链和专属句柄，核原实例、命令、位置与未用记录。原程序会完整登记请求，故实例与全量底单均留原岗。本次没有在共用日志占号 [C03][C11][C26][C37][C38][C40][C43][C62][C83][C96]。
- 按先锁计划在虚构记录核两层退出、元记录、双流、索引、重占和继承保护。改一项、增加索引行、外层成功但内层失败均拒。原占用锁的第二句柄被拒，前后空位保持 [C29][C37][C38][C39][C46][C56]。
- 首次受限附件的访问检查通过，提交检查因第 5 行首句引证不在同句而拒。首件和原双流不动，未执行旧稿。原验证计划及诊断见本条 [C31][C32][C33][C48][C97]。
- 按第二项工程裁定仅在该句补原四项引证，另名使用同位置的附件、相邻回执和核准记录，更新对应名称与自身绑定。差异已核，原调用和访问范围未改。新版 250 项访问无拒，22 项绑定含 10 项执行角色，原工具退出 0，相邻 PASS、原摘要对应及十项在原岗复核通过 [C07][C34][C35][C36][C49][C50][C51][C98][C99][C100][C101][C102][C103]。
- 本号经 issue_o_r2.py 的 on_shift 在持柄内核时。回调不取调用方传入的比较值，直接从正式令、回执、当班交接的摘要与本机当前钟重建登记。时段按原令 DT29O_SLOT 行，台北含起不含止。无撤回及现场排他由当班交接核实，不由本机比较自行赋权 [C31][C34][C36][C37][C79][C83][C104][C105]。
- 原口仅发一次，超时参数 180 秒。先核主机身份、解释器、设备隔离、目录与空间，按新树排他写入和核回。接收核命令、实际退出、包装器退出、错误流、元记录、索引、双流、树与角色计数。原岗不转交私有位置、身份指纹或完整日志 [C11][C36][C37][C38][C39][C59][C60][C79][C83][C84][C93]。

## 4　控制接入与最小余项 [C01][C05][C13]
- 仅做本机工程。先锁原控制与目录差异验收，保留原控制，另版 build_clean.render 复用原 render_n 和原入口校验，校验新树 65 个目录的成员集，避免未列程序遮蔽装载。错控制摘要、错版本、重占、期限或余量不足均拒。控制写入前后插入额外项均阻止继续，后插入时保留已写的一件，无重试 [C14][C15][C28][C30][C45][C47][C52][C53][C55][C57]。
- 新增 handoff_control_o.prepare 仅接内存字节。原岗交入已认证的首号签发、登记、等待、留存及回执，按原独享域和本次软件令核上游关系，从独立留存记录取回执摘要，再把原字节和外部同代控制交给原构造器。此函数不读原日志、不签发、不启动。实际接班仍须从原岗持柄且经完整底单核实的来源取值，传入相互吻合的对象本身不能证实来源 [C37][C38][C39][C52][C79][C80][C85]。
- 本机按新计划用虚构记录验证原样传入、同一组绑定、单次原监督调用。登记、尝试、等待、留存关联、行数、内退、布尔退出、错误流、落点及代次十个单改项按计划拒绝。未调用构造出的业务命令 [C85][C86][C87][C88][C110][C111]。
- 统筹在同代资源锁内据实核净额和承诺，确认行含 DenseTNT、86400 秒、34359738368 字节、采样和准入到期。系统余量 8 GiB 共享扣一次，其他任务按正的未反映增长计。原方案的运行期限须覆盖受理及完整墙钟，区别于该行的短准入期限 [C13][C14][C18][C19][C53][C94]。
- 动态原件需由原签发链给出 grant、generation、interpreter、cpu、admitted_ns、expires_ns 与独立控制摘要。资源项为 available、commitments、cores、tasks、threads、scratch、quota、free_bytes、inodes、free_inodes。需给同代实测、实际亲和与辅助线程、已体现的安装量和未体现的临时与日志量，不复用旧快照 [C13][C14][C15][C16][C19][C52][C85][C94]。
- 后续仍需业务专用受理、操作时段和原岗访问核准。原监督为 meter_r3.supervise，原工作者为 batch_n.worker。单父、同批、原观察和六字段保留。整格合格须核真实父子退出、十九段、漏采、失败和共用时间峰值及超额标志。共用三件与本格入口间的正式接法、真实期限及所有计量并未用本次软件部署验证 [C13][C14][C17][C18][C39][C52][C79][C84]。

## 5　前提文件及命令扫描 [C10]
- 本岗 Codex 会话按命令前缀和第 1 至 108 项分段保存，写件正文对应实际文件。前提第 1 至 4 条、背景和工具的逐项角色在底单。专属记录以角色代称，实位及完整版本由原岗保管。没有以待查文件不存在作出交付判断 [C63][C64][C65][C66][C67][C68][C69][C70][C71][C72][C73][C74][C75][C76][C77][C78][C89][C90][C92][C93]。
- 首段核 78 项及 27 份脚本，再核 14 项及 6 份脚本，最后核 16 项及 4 份脚本。末段扫描器首次运行前发现需计入上一段扫描器，另名按四件做，保留未运行草案与原因。原检查、底单与分段结果未改 [C63][C64][C65][C66][C91][C92][C93]。
- 第 101 项对应本号唯一正式调用，原请求全件、双流、元记录及索引由原岗按原口核验。正文行范围按固定头及原长度推得，未再取日志。命中的大于号用于帮助输出导向空设备。其余命中包括本机运行器、原口程序名、内存文本替换、匹配起点、专属写入、语法解析、审核与虚构文件操作 [C11][C37][C38][C39][C61][C64][C66][C79][C84][C93]。
- 已绑定程序按自身设计读取指定软件。词面扫描不涵盖系统库内部及缓存显示，末段后手补工具用途为底单、审计脚本与前后输出、本交接及分段原文、原门检及其相邻回执读回。未另取现场状态 [C10][C64][C66][C90][C91][C92][C93]。
SUPERSEDED-OK ssh_log.py 原通用实例限作软件基准，专用旁版不用于本次，实际调用为原岗独享的同字节实例 [C03][C11][C37][C79]。
SUPERSEDED-OK commands.json C67 保存 start、writer、runner 三项公共定义，commands1.json 至 commands6.json 按编号承载第 1 至 108 项调用并引用这些定义，六段与前缀由扫描程序配合使用，分段不能替代前缀 [C63][C65][C67][C68][C69][C70][C71][C72][C89][C92]。

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_DT_INSTALL_PREP_29O_r4.md | b2e73b9f469a9ec91e2b52e9bbe4ee3f4d374e6f61cc19f01f9305add5a92985
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_DT_INSTALL_PREP_29O_r4.txt | 55250d95a9dc8c80320616dabf11e95028b4f0a81af7886c59bd69c0ea8921c3
C03 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_AUDIT_29O.md | a50a4ce6db4d5acfd6ac6085fae9cdbdc2e576f13bd6addf68499d784da97c13
C04 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_AUDIT_29O.txt | 51ea966ba9ade49caf17ea45ff9b575d5aa2e80dec7b607bcddaf11b9723524a
C05 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PACKAGE_CONTACT_29O.md | e04f6b1433b7f389ad0faa68da4f82dd35df73df2b3aa5e1727c6241206b2fca
C06 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PACKAGE_CONTACT_29O.txt | 64873655d1660c6ce48b3c0d0960f6c6af0e5f07761dcec4b9b764949e3f5e88
C07 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_PRIVATE_ANNEX_REVIEW_29O.md | 5f32e3c8e6bf90fc0e96d0ae0e6d76cbafa422f65b6d6eadf026538acff6c334
C08 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_PRIVATE_ANNEX_REVIEW_29O.txt | 3d203ed11837e9624ed81a9e46e1a7684ce7304d965346b5f2800ac0bd1929fe
C09 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C10 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C11 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\SOFTWARE.tsv | 739bc5174f019ff98cec82db701df716cb0fc18f7b8794310046a7271d745231
C13 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\CALLS_29O.txt | 36431f8aba244718a8ada56c9699f48663f2a6617ff7088f9a8defecea793959
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\launch_dense.py | a287e5c5b417d07b9e758d0fc94e8e1e447aa9bd1d90e88de1aeedea50a4d440
C15 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\render_n.py | 0cf906934ac7600696f2c0e66e3ae026d6e80deb363e34ddd862000024821790
C16 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\REQUEST_DENSE_ENTRY_29N.json | 4ae97d764adda682efdeafdf2aaf1495cb087a52fbb697abf3fb3b48eafb6218
C17 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\joint_n\fit_r3\meter_r3.py | 9f49c6ef2a0ba92546cf4d243bcc2353ce09abd378fa532db34ddcf13613f4c8
C18 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\HANDOFF_29O.md | e9439793c4b294e3d5443de28a8f14d11136f5ac52ee20b5613920ab17203136
C19 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_BUDGET_29N.md | 60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945
C20 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\records\step0_o.post | 843c34996d9b3557a2cfe2fd7c04a9f2d25934e2d3819e7f26444e2d18b5b0a2
C21 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\records\step0_a.post | 04e25e6848c6bbf6b3d7a3a04ed04a236ed243a73fa5c256cbf91b83c1ef9769
C22 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\records\contact.post | e4cb63a153aec63796957c481f70c57d1e495ae35b3e7509054b5a8e8c58d307
C23 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\records\review_order.post | 9c963929a420963887587525ee905a31dc303f74b71da91be09507a2df08bd57
C24 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\records\software.post | 1c02d33f136a8a025dacf53a47bfc21086a2963e9e3869eb4fbb43579f91f3ef
C25 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\records\pack.post | e2cca9ba664f076d4e66d7d52c986cd19cf6b6b7043ad20d9a378697be3f7899
C26 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\records\private.post | 5599773647f2dce75a0835bd627cfbb48faf45fb71b5d999924a204e917b9bf1
C27 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\records\install.post | 24fd2b823db097b083400c0e27d21688139d7ba41a16ee01cdb6a7c45b4fc9db
C28 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\records\control.post | eafd4f028584a0fbe36318678db25744103482b84c1cfb7cbd6d822f8b820068
C29 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\records\verify_contact.post | a795bd593f17abc9d3acc975558b16f83082384d5e2323ce4cb3798792b5f26b
C30 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\records\clean.post | 5336a840501f5e3c3aa2560f27ecc1920187d90699c4672602c73d144817706e
C31 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\records\private_draft.post | 5259dc828c7df1076ca929e69acb2111f06ce069a0efbe2cdabf493033588a90
C32 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\records\private_review.post | 040baaf9d05541b1a82a3189d625362ae89a6d5af99f894d2c1335940910243c
C33 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\records\diagnose_gate.post | 2aad9573bd0ef99b3e32c15116a0c7bfce3c6f501c0e8c56c68b5e3950514ddc
C34 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\records\revised_draft.post | a59692b36f415efaf391ec6b786d68d7b365f4398e0709afc02e449917d6a29f
C35 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\records\revised_gate.post | ac05f019390415b3bb575971c248d146494d6f4de94ffd9ab29cd2345275e227
C36 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\issue_o_r2.py | 70d35b85b87624c0cfb12471f3a9eb2d7c78ae6ffdbaed1619c95d16422b8921
C37 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\contact_o.py | 234bfc3473dc4d2f905045a47546202ccbdf99f21500b4b26c1999e97f348144
C38 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\custody_o.py | 9ab63a5cd959a02bfe53b51bde48b7f648ac83f4e69ee9f598c37ac3da375514
C39 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\journal_o.py | fec5087ba37ac9f7708d9480d4bfbb34eb30748d8aff65c06eec4a6eb72748dc
C40 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\private_o.py | 6a54723a86b539edd8006df663a2c6f34fee65114ab665de5411e02724296314
C41 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\software.plan | dd3b1a5b29bc75d5201f63343800876b504644ae20862e38e540f7df02f8860a
C42 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\pack.plan | ca85b940d4edf2e60127b1a07363c504e62ff220615a9bda65c59c79a180ec23
C43 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\private.plan | 941f4680eec91b3cffdb93c3e5a298bc9d12df7c4a4730048c523b1d9a9daada
C44 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install.plan | 788e75ed54eeac163d4ed9c7d5ed8b436d1feba38b8315f1d60f95125f0bbe20
C45 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\control.plan | aa9e6a0d84cb7168ce1d1c7bed0b5f911ae96752997f7776ad1c256544575eda
C46 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\contact.plan | d59e602ff6fb0504f4f98ce43ef4b610dd4870f5729d0a2f7ff787b791893769
C47 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\clean.plan | ff137e192cc3800ba876a85317c4308178cdebbb5dd81cecbd64217946b49eb2
C48 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\access.plan | 810f481d5f3af1fa99610061adc5bbed23dcb80ddc9cd93b214be16b51e6452d
C49 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\repair_scope.txt | dabacda8df8dfc0e03fae6c3b8c530075935e8d6814c16158543f515638e2f5e
C50 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\review.plan | eb16e00c7a04a4f8f752875fc60675583cf22da26e7315ea2e486ea3e81c9bfe
C51 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\page_review_o.py | 684e2840999d4fb42a3510b2ceefea98052ba742f330e97119c214468a9c48d0
C52 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\build_clean.py | 35a34cd9e59418dc29ec47af1164df66fd25114ef6848b485cfef9798aa99c79
C53 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\control_clean.py.in | ea0cb3483091aa88843ee9072bb1e82fa4ffe74f2b2cee6ab42554c7845482ab
C54 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\verify_install_o.py | 29ad1f22413655964d11eac9d5968f8c48999c4438c045ff1c77b46ddfac2249
C55 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\verify_control_o.py | ce097b85f226e9a534a93b65ee5fa27169f9a81c33f6b44e2688a186089caf6a
C56 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\verify_contact.py | 0344c1033939cd74245d944330c43e8b39f4aa5f909b0dedd5d1efa99bb29d26
C57 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\verify_clean.py | 4c92ce228e27cc31f9c35070d48683d170919140198dd59b0e26a4ece4297391
C58 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\software_o.py | 89febbb4aecd2c70e588ed848447a63d7f3245bff8f2976f3f3840781b379e52
C59 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\tree_o.py | 66b29606e13fe8ef9e352949302038fbb23d31151c5caf30f4845d2ad234fc61
C60 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_o.py.in | f31228c61406818d02664ed10ae77724efc9052b5b6af270cfcda0d474151e03
C61 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\pack_o.py | bfe9037f1777725bdfa8786680d9e976a6b060358a26ae5b3ae6218532e38076
C62 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\seal_o.py | 2331461550af5941d2e9652ba152498267f3aacdb16c2c739bde69d5a6b3adfd
C63 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\audit_install_o.py | c5cc8c2201995ba193dc7826a4356d5dac3d170b0cc3b09a439cb581e930fdd8
C64 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\records\stop_inventory.post | caaa2b309d68034e368df9a0cd2d7de3b75b11533d62dfe5ce2ed6e7ae8c545c
C65 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\audit_tail.py | 9b6c49ffe218d7547978e6eebca125d4db194f740f579a4dc0812803f5df2eb0
C66 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\records\tail_inventory.post | 3398c90737a732cb89ba3f7b8318df14da98850be0e80aaac75323f6eb6c222f
C67 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\records\commands.json | 0612d63dc48fea8ce33b45eb16e7c668208bdb79b5a03f90c4839323e277aff2
C68 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\records\commands1.json | d2baa7787f0128eb462f78f37968dd686368843f41077337c6cfaa5438f90ce9
C69 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\records\commands2.json | c68f3158e065da7b454bd25204eba0f1db23aeb366b924f0a8c1809acaf36805
C70 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\records\commands3.json | 0bceefc0e642a45ef9f1c702c521ef00a46e8154198f78d43588b189e292a7cf
C71 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\records\commands4.json | 6f2cad18cd1683484f03397532055d49142fdc7b6094a2162e75e8d1a2a30822
C72 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\records\commands5.json | a4db69755bbd61756d04a6e7362288a6104985b19bd33c525f95146b17560d6a
C73 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\records\premises1.json | aeada903c1013e629460baf1bd65387f95aff417fd251866f236a82c08701440
C74 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\records\premises2.json | aec8f05ebb2ab86477e29ee3e73495765c4f3eead88ba61ab1223cdec7fe6e02
C75 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\records\premises3.json | bc01179feb6f5dc57a4a5d8c0e30b98b7dbd8339e8b5878e149b28e3267b427f
C76 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\records\premises4.json | 7b9b6a905de17ee470e712f81523218222c77d9a994e031d9bda30f038590794
C77 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\records\premises5.json | f89b8237c5c19fd9a145024b9d16a7e6ec608d9bcd8fe8380347f45f0cee2a18
C78 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\records\premises6.json | 51978f7342deffc182f1cb4808a59b5b98197c5eadf61f2682d81e9d2dc408b4
C79 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DT_SW_INSTALL_29O.md | 4259d1817075a28480b5e0af5fbf1532636abf651e618f81556d1d4d66c7617b
C80 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DT_SW_INSTALL_29O.txt | baaad26dd63c34362ba44c0be58c23e4def35f2808269430e91cd9466ce5802d
C81 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\step_zero_sw.py | a6606c674890a271015c2d39f72978b5e993856878cdab1ec6ea55673ce1a5dd
C82 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\duty_sw.plan | f6b779d95a8ac712acb3ad08e579603c5c1152ead8b79bf67c68d4424989988e
C83 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\records\duty_sw.post | 743e7ef8516eb069b35c6702f48852fb3882d78662e53b1526471971f923f310
C84 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\records\issue_once_sw.post | 8aca79e584d9bd964bf7c46dad9b3935a673f1ccc98f0dd3fcd09a2e34f5f1e5
C85 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\handoff_control_o.py | ee901361e691100edd0d123e46b36c27ed4b637f42783d56f38faeb440d76319
C86 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\verify_control_link.py | e078197afd2f8955aafd1307c2f06f924532c7a04f4dfd3485810aba0cfc9527
C87 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\control_link.plan | 8fa2bde1e8ce6b95df152764ab0eb8c61de40697757ad67c8d5a2fe7e1dd7964
C88 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\records\control_link.post | 985ec337cec6f8d24ef90b941aae2cbc351db0a9204c7e3b45d9246a767e662e
C89 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\records\commands6.json | 0490a1bd98856ae0831511d46e2d5b55d74bb31b267ef3ebbd2daca76c683f21
C90 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\records\premises7.json | 8cc48e7f2898cb5bcaa28a4b4981738167b1368b47ec870cc557f6cbe7cb4e60
C91 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\audit_before_first.txt | 9f85e6e09e702460d47c32a584294af8091336509e915aab7cb8435afcdab429
C92 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\audit_sw_r2.py | 75755df98b0fa2b70b03caaf07e3146bbb1a514a1da1741bab2c570058a988df
C93 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\records\sw_inventory.post | db147a31eb9ba53f53f4f13c7455cd7c3a0161008f1a92b55c8c1e6de48089f3
C94 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\HANDOFF_DENSE_29N.md | 73714deff258d36a7833680250272305875fee3ec3b519ea023bc1b0a0c6b7ce
C95 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\CLAIMS_HANDOFF_DENSE_29N.txt | f3c42ef0f937c81bd584db6c7ff4af30fd8bf1e0b8c717e3fbd1a159feeaf9a8
C96 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\records\private.post | 75 | contains "PC candidate 294172"
C97 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\records\diagnose_gate.post | 5 | contains "original category 44 line 5"
C98 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\records\revised_draft.post | 19 | contains "unchanged current-duty logic observed= True expected= True"
C99 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\records\revised_draft.post | 29 | contains "binding count observed= 22 expected= 22"
C100 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\records\revised_gate.post | 4 | contains "access counts [('250', '0')]"
C101 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\records\revised_gate.post | 7 | contains "receipt observed= RESULT: PASS expected= RESULT: PASS"
C102 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\records\revised_gate.post | 8 | contains "correspondence observed= True expected= True"
C103 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\records\revised_gate.post | 9 | contains "actual exec roles observed= 10 expected= 10"
C104 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\issue_o_r2.py | 72 | contains "def independent(_untrusted_comparison):"
C105 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\issue_o_r2.py | 77 | contains "return resolve(doc,proof,order_pin,proof_pin,self_pin,datetime.now(timezone.utc))"
C106 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\records\duty_sw.post | 38 | contains "pins observed= 31 expected= 31"
C107 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\records\duty_sw.post | 48 | contains "private approval ten roles + sealed receipt observed= True expected= True"
C108 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\records\issue_once_sw.post | 1 | contains "SOFTWARE_READ_BACK"
C109 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\records\sw_inventory.post | 22 | contains "paired exit and projection observed"
C110 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\records\control_link.post | 19 | contains "one original supervisor on same control observed= 1 expected= 1"
C111 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\install_ready\records\control_link.post | 22 | contains "PC RETAINED TO CONTROL LINK PASS"
```
