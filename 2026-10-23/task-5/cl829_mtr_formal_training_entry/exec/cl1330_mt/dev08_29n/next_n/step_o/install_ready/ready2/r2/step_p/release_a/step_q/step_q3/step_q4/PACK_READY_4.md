# P06　CL131 A 八件独立安装候选　先交版 [C680][C681]
Tier 1 - 错认版本会污染后续部署。候选未发，撤回候选即可，原现场不动 [C680][C7012]。
Action: none

## 0　第零步和状态 [C680][C681]
原令及回执摘要、末行通过和填后摘要相符，原证无与本项相反的观察。第 12862 号台北 2026-12-29 23:00:11 至 23:00:14 元记录第 1–10 行退 73，stdout 第 1 行只报 cache_build.py LENGTH，stderr 零行。原脚本第 44 行在第 45 行打开前拒绝，余四件未核。第 12861 号仍未知，旧目录不查，旧拒保留。使用第 07 版两技能，版本依据为 T5/cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv [C7013]。本岗只交本机普通软件候选，无实装、站点操作、数据或运行权限 [C682][C683][C684][C685][C686][C7574][C7575][C7598][C7607][C7608][C7635][C7636][C7654][C7655][C7656]。

## 1　安装交付 [C680][C701][C702]
- 仅适用这份新安装请求 INSTALL_CL131_29Q4.sh e71a41d0580a722937fe457a60af5e02c5af38e156e304f9a84dff211eae38a1 [C698]。CL131_A_8.zip 84e84f090e53b91a885dff522db28a31123905d7545a926fdd3af7cb0945f3e7 [C695] 已原样嵌入，不另传文件。目标沿原任务父目录下新增 /home/thsxw/cl829_mtr_scoring/p06_cl131_a_29q4_01/cl131。目标未占与否留给获准实际办理时排他核实 [C245][C279][C688][C690][C701][C702]。
- RELEASE_4.json 06e4318b3da830435bcc669a235d67db640130aba1615b5f5fd33811ffa86ee8 [C696]。原 A 表八件共 62537 字节，三件为包入口、common、scoring。另五件为 cache_build、native_rows、ledger、semantics、model_adapter。cache_build 仅取指定恢复版。未转换任何成员行尾，包内没有其他文件 [C411][C412][C413][C414][C5820][C5821][C5822][C5823][C7165][C7169][C7170][C695][C701][C702]。
- 供 118 另版固定的 THREE_4.txt 1f059a9e08e84f88dc06a31a34a4e3e086ea0fd7ee6e48eeb5d76f440ba2faf0 [C697]。只给独立发行源码对应的新预期位置。旧三件安装来源保持原状，原 current_o.fixed 的 three 常量不可原地改。新版由环境岗重新固定本件，将新三件接 core，五件仍由本岗 companion 收，不增原 runtime.modules 的键 [C275][C570][C5832][C680][C696][C702]。
- CONTACT_4.json 9b13e68288e729edefabbbacd76b2f367dc9c7f3677ee81c1fb1f545ed02af14 [C700]，EXPECTED_4.txt 5c9bfd09404a6da340b1f3215acdd96b5c85060592c9e819dea5d4e65d206940 [C699]。readback_4.py 330b18bb6b04c733c98780fdb966636c4bb17cdb7f80a5979690a9df3577065b [C689]。三份摘要由审核岗从本次已定版请求、发布和归档独立给入。原口身份、独立新号与现场时点另核。核双零退、原流摘要、空错流和完整预期帧。仅返回 STATIC8_ONLY，不出运行许可。预期文本不能充当实装回执 [C680][C691][C702]。

若统筹后续另令，原受控口按本件 LF 原请求走非交互 bash 标准输入，单次前台、无参数。首句设备帮助丢弃，禁卡、禁转储，隔离的系统解释器只用标准库。先验主机及原账号、归档和原父目录、可用空间，再排他新建独立目录及包目录、八件各一次，逐字重开读回，核句柄、实址链和目录成员。不访问旧安装，不导入所装程序。退 70 首句，71 环境，72 载荷，73 父目录或空间，74 新目录，75 写入，76 读回。任何未知或异常均保留已建件停报，不删除、不换号重试。实际未办理 [C245][C688][C698][C680][C7598]。

## 2　验收计划与前提文件 [C680][C692][C693]
PLAN_PACK4.md c8e9202bf980a63b6d19f4c4b22b78c656eb08377276c22c243869e2032e607c [C692]，回执 147c5060a0d28950f3a6f100fe6fd8f8748b327f7fa68d58b04236e76f764ffd [C693]。pack_4.py a04844995598aaa25d8f89f67c60c8e2bb65f08e65d03e607529c93e0fc1b949 [C690]，verify_4.py 191e252838cae795e3c7b9a1611d727278d619f1a947d1f744d1f7e1570f2c2c [C691]。各一次退零。八件入包和替身读回与原字节逐件相符。四个安装拒例和九个收件拒例均符合原计划。只在内存替身执行安装正文，外壳按字节核，未在真实系统试办 [C688][C689][C694][C701][C702]。
第零步依据为上级 records/intake_29q4.txt 及本级 records/prior_4.txt。第一节的制作与原始核验见 records/pack4.txt 420af076a9356e544c7f976a5ad289cf6461cad66c5b4f996b30ae1496181e23 [C701]、records/verify4.txt b04a4627b5247d2b9491379e9cb824c0a3bd0d6cae2dc84393ad090b069fc6ba [C702]。第二节计划门原输出见 records/planpack4.txt。门原版按设计读取。此为八件先交，命令扫描和逐行前提底单随本单总交接合交。外包门、先验导入审查、实际同进程与评分凭据均未据此确认 [C05][C657][C683][C686][C687][C694][C680][C7175][C7176][C8517]。

SUPERSEDED-OK gate_all.py 核对工具按原安装接点已绑版本 [C05]。
SUPERSEDED-OK INSTALL_08_241.sh 仅沿用原安装程序的排他新建和原字节回读做法，旧入口禁用 [C245]。
SUPERSEDED-OK current_o.py 按原独立当前基准的输入形状 [C275]。
SUPERSEDED-OK r03_full.sh 只取包、解释器、搜索目录约定，不调用演练 [C279]。
SUPERSEDED-OK native_rows.py 原清单对应的普通源码 [C411]。
SUPERSEDED-OK ledger.py 原清单对应的普通源码 [C412]。
SUPERSEDED-OK semantics.py 原清单对应的普通源码 [C413]。
SUPERSEDED-OK model_adapter.py 原清单对应的普通源码 [C414]。
SUPERSEDED-OK software_p.py 已接收的软件原件与装载接口 [C570]。
SUPERSEDED-OK ticket_q3.py 上一版相同文证门启动程序 [C657]。
SUPERSEDED-OK P06_RELEASE_ISOLATED_29Q4.md 仅本次第一项和共用条款 [C680]。
SUPERSEDED-OK CLAIMS_P06_RELEASE_ISOLATED_29Q4.txt 本次派发相邻回执 [C681]。
SUPERSEDED-OK intake_29q4.py 本岗最近交接处的接单脚本 [C682]。
SUPERSEDED-OK intake_29q4.txt 本轮原第零步输出 [C683]。
SUPERSEDED-OK SHA256SUMS_CL131_A.txt 原 CL131 A 发布表，限定核本次导入关系 [C5820]。
SUPERSEDED-OK __init__.py 同一 A 表的原包入口 [C5821]。
SUPERSEDED-OK common.py 同一 A 表的 common [C5822]。
SUPERSEDED-OK scoring.py 同一 A 表的 scoring [C5823]。
SUPERSEDED-OK bind131_29n.txt 复用独核三个位置及版本 [C5832]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 原第四版核对纪律 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 第七版发行依据 [C7013]。
SUPERSEDED-OK OWNER_1308_20261226.txt 沿本单指定的工程协调分工 [C7014]。
SUPERSEDED-OK cache_build.py 只用原 A 表对应的指定单件，先前异版仍拒 [C7165]。
SUPERSEDED-OK MTR_CL131_A_RELEASE_29P.md 统筹指定 A 版原字节出处 [C7169]。
SUPERSEDED-OK CLAIMS_MTR_CL131_A_RELEASE_29P.txt 指定原版的发行依据回执 [C7170]。
SUPERSEDED-OK HANDOFF_29P.md 沿本岗已验版接 29Q，不替换旧拒或重作验收 [C7175]。
SUPERSEDED-OK CLAIMS_HANDOFF_29P.txt 本岗已验相邻回执 [C7176]。
SUPERSEDED-OK owner_primary_29n.json 仅用本轮共用条款指明的原权限 [C7300]。
SUPERSEDED-OK STOP_CL131_FIVE_29Q.md 保留前次失败及其不可推断范围 [C7574]。
SUPERSEDED-OK CLAIMS_STOP_CL131_FIVE_29Q.txt 原异常交接回执 [C7575]。
SUPERSEDED-OK LOCATE_CL131_29Q3.sh 已耗的五件定位原请求，仅核旧号原因，不重发 [C7598]。
SUPERSEDED-OK HANDOFF_Q3.md 上件定位和独立目录建议，旧目录不再检 [C7607]。
SUPERSEDED-OK CLAIMS_HANDOFF_Q3.txt 上一件行政回执 [C7608]。
SUPERSEDED-OK P06_CL131_LOCATE_29Q3.md 上一号已用原令，只核定位范围，不重发 [C7635]。
SUPERSEDED-OK CLAIMS_P06_CL131_LOCATE_29Q3.txt 已用原令旁证 [C7636]。
SUPERSEDED-OK stdout.txt 本单点名的已用号首件标识，不能充作新安装 [C7654]。
SUPERSEDED-OK stderr.txt 本单点名的已用号空错流 [C7655]。
SUPERSEDED-OK meta.json 本单点名的已用号元记录，保持原失败 [C7656]。
SUPERSEDED-OK entry_current_o.py 只定位同进程观察接点 [C8517]。

```claims
C05 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C245 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\INSTALL_08_241.sh | a104f28a4324fc4a08f1e4bd2a19da0ce196353e4d8178f21d0393be4d6d49eb
C275 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\current_o.py | 99506aad52cc17ac29665fff0325ecb4e918265c0df012918ae3740ef7e514dc
C279 | sha | T5\cl1332_mtr_nuplan_118\exec\site241\remote\r03_full.sh | 454094fcc9cafbf7f07156af6782b6f3b051626fd56d116d173ee546d5a0f109
C411 | sha | T5\cl131_post_seed2_tools\tools\cl131\native_rows.py | a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa
C412 | sha | T5\cl131_post_seed2_tools\tools\cl131\ledger.py | 45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5
C413 | sha | T5\cl131_post_seed2_tools\tools\cl131\semantics.py | ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289
C414 | sha | T5\cl131_post_seed2_tools\tools\cl131\model_adapter.py | 24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb
C570 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\software_p.py | 35a7c3e5337fbddb7ad8e14bc539f8d32fadfea551e8d6fca6ea8caf0272f883
C657 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\ticket_q3.py | a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b
C680 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_RELEASE_ISOLATED_29Q4.md | b32a1c18171232d85de1908313a1e15434505debc62b0e7a8a8d749476bd9b38
C681 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_RELEASE_ISOLATED_29Q4.txt | 2c72a77cc789c52c1d2ca6c175279ba2ec45ad92bb64eb949e24a8b86c93d9d2
C682 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\intake_29q4.py | 2d526bf169c3be5965918fa6d62d995e810fde7ce57d51abb13e3c7ddd33c2d8
C683 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\records\intake_29q4.txt | 121f8a3da7cf37d149105187d3e2eb29f56ebf0466041278b230c2967c33dd42
C684 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\prior_4.py | d2526c842b0244e14a0587382616e1e35cb6abcb8e9fa74b241b5043a6c0b353
C685 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\records\scope.txt | 4174066cf1ebd25e2cf44b4d7a555fde00d21bfcf9b773e356050986a6d65446
C686 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\records\prior_4.txt | 26fb75d04891b7633eccd5b94de9bb313e56097c251f4ca1704e7e47c1961444
C687 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\ticket_4.py | a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b
C688 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\install_4.sh.in | 3625b0338f6b810e70f4289a937cd72ab5f4a7e25dfe61940fdccb3b617e3110
C689 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\readback_4.py | 330b18bb6b04c733c98780fdb966636c4bb17cdb7f80a5979690a9df3577065b
C690 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\pack_4.py | a04844995598aaa25d8f89f67c60c8e2bb65f08e65d03e607529c93e0fc1b949
C691 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\verify_4.py | 191e252838cae795e3c7b9a1611d727278d619f1a947d1f744d1f7e1570f2c2c
C692 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\PLAN_PACK4.md | c8e9202bf980a63b6d19f4c4b22b78c656eb08377276c22c243869e2032e607c
C693 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\CLAIMS_PLAN_PACK4.txt | 147c5060a0d28950f3a6f100fe6fd8f8748b327f7fa68d58b04236e76f764ffd
C694 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\records\planpack4.txt | ff1378e5fda3bca50555b19769592a24df820614f125b5da24e267cbfb479387
C695 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\CL131_A_8.zip | 84e84f090e53b91a885dff522db28a31123905d7545a926fdd3af7cb0945f3e7
C696 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\RELEASE_4.json | 06e4318b3da830435bcc669a235d67db640130aba1615b5f5fd33811ffa86ee8
C697 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\THREE_4.txt | 1f059a9e08e84f88dc06a31a34a4e3e086ea0fd7ee6e48eeb5d76f440ba2faf0
C698 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\INSTALL_CL131_29Q4.sh | e71a41d0580a722937fe457a60af5e02c5af38e156e304f9a84dff211eae38a1
C699 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\EXPECTED_4.txt | 5c9bfd09404a6da340b1f3215acdd96b5c85060592c9e819dea5d4e65d206940
C700 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\CONTACT_4.json | 9b13e68288e729edefabbbacd76b2f367dc9c7f3677ee81c1fb1f545ed02af14
C701 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\records\pack4.txt | 420af076a9356e544c7f976a5ad289cf6461cad66c5b4f996b30ae1496181e23
C702 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\records\verify4.txt | b04a4627b5247d2b9491379e9cb824c0a3bd0d6cae2dc84393ad090b069fc6ba
C5820 | sha | T5\cl131_post_seed2_tools\SHA256SUMS_CL131_A.txt | ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd
C5821 | sha | T5\cl131_post_seed2_tools\tools\cl131\__init__.py | 989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126
C5822 | sha | T5\cl131_post_seed2_tools\tools\cl131\common.py | 26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa
C5823 | sha | T5\cl131_post_seed2_tools\tools\cl131\scoring.py | 3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231
C5832 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\bind131_29n.txt | 6c828e0d7c9e88219346b580fa2b7c5a0d67f778a973c27958a77e5ff02d128c
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7165 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\release131_29p_source\cache_build.py | fdafc9f08ac28cdb459d041a8a8957e7d470160f1f2f89702495473f49d6bea2
C7169 | sha | T5\cl_mainline_coord_resume_20261226\takeover\MTR_CL131_A_RELEASE_29P.md | de0f4911799e67446ac6143d9c76421b49ca302d44b14e7ec6ae56d6fb00aa1e
C7170 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_MTR_CL131_A_RELEASE_29P.txt | 625485d96521c56289be37b3c9da9803e1c02f33dc2dde5bc73bc55d710d0313
C7175 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\HANDOFF_29P.md | b51dd88cf13b8db93a1cebd876cdbb9b06ac7fff028ffbb8c5a73acf375f584f
C7176 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\CLAIMS_HANDOFF_29P.txt | a7f598247c876870d5589dcf3bd2065377c3a8920caa5c63d36bfc0b502724b3
C7300 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary_29n.json | 4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b
C7574 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\STOP_CL131_FIVE_29Q.md | 1eafa3ebf883495be020ce11d91f70fc01e154d793b1e5a41ba4705fb6ce6753
C7575 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\CLAIMS_STOP_CL131_FIVE_29Q.txt | 4d6d60790fa7e32778aa2d347daee21b68c99b1f43b7c1eef8f6e1f4c0ad9eeb
C7598 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\LOCATE_CL131_29Q3.sh | 6e6fc98aa6c2df14aafb92b50e547db6fdcc6fc2a4bf2f757d0e9feca140916f
C7607 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\HANDOFF_Q3.md | 178d1aec4fcda2b08bcc2bd80d99afa1cdb4cb22952e666412adede5ec41b6f1
C7608 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\CLAIMS_HANDOFF_Q3.txt | cea602fd942dea16548f5cc73970df8660d38ec6b2998c11905ab0dc46b5d51f
C7635 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_CL131_LOCATE_29Q3.md | f94e8f28f7d412b3a8555f1d1dc8cec491fd67869b59f6ee0130b304ce01881c
C7636 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_CL131_LOCATE_29Q3.txt | 79c187f4975bc31111c7c3d58276b9c6937a872d1fb1748641a38fdec9f6e53c
C7654 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12862_10.4.42.241\stdout.txt | 0abc0c5e1e9b4b38024cc85b3de6fc2a02cd99dd35d24121a7fcd1ec801f98ce
C7655 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12862_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C7656 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12862_10.4.42.241\meta.json | 96d8a09f1f746290cafc6d7dc192dfea75b4cc86c4646ae131b4e1cdf0141ffc
C8517 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\entry_current_o.py | f8c8973f9afe8faec12ff7d533d5be9a10896caf95890e1a42763a81dd75f9e3
```
