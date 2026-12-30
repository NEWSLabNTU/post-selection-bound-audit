# MTR 241　29Q 部署对应和只读脚本本机验收计划 [C601][C602]
Tier 1 - 误把现行软件来源当作加载证明会影响后续判断。保留原版，在本机另存未启用件 [C601][C7175][C7137]。
Action: none

## 0　第零步 [C601][C602][C603][C604]
本单只办第五项。原件和相邻回执的摘要、末行及填时版本均相符。原岗已核独立发行三件和增补五件的版本，第三方仍缺实际装载。两项可以并存。原索引和组表字段可定位，原文没有认定本颗凭据已齐。未发现与这些理由矛盾的原证。其他岗的排期与执行不在本次判断内 [C601][C602][C604][C605][C607][C608][C609][C7137][C7138][C7175][C7176][C7014]。
使用第 07 版两技能，版本依据为 T5/cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv [C7013]。沿核对纪律第四版，先存本计划和原门回执。旧拒保持，普通程序仅读文字，已绑定门按设计读取文证。仅用既有行政证据和内存手例，限本机，不接站、不填实权、不取研究材料、不重测旧项 [C7012][C601][C606][C05][C618][C7175]。

## 1　首次运行范围 [C601][C620][C621][C622]
以本目录为起点。map_q.py 5aef4f45d491dde40ec56c3043fadf83a81a0ff042d234d829cb52eead710dcb [C620] 写未启用 DEPLOYMENT_29Q.json。origins_q.py 2af256b92649b334a729ea2b30f5ac215c32d18b5b6d8a159975f61cc9b95efc [C621] 仅接受内存中由外部核准的版本资料和已保管的原回执。check_q.py ff29a61b5d8bd6db033443cdd68f7713b27b608bc5bc90ec4dae47163f2829c9 [C622] 只在本机模拟。INSPECT_CL131_29Q.sh fc8c025f01d572e747f1f67244549d82ecb3d0ad2d85c2a600a8d83e9a3df373 [C619] 的首句及外壳只比文本，正文在替身上验，现场原口不在本单 [C601][C09][C620][C621][C622]。
下表每行的核对程序均为本目录 check_q.py，版本均依 [C622]。对应装配计算用 [C620]，回读与补证用 [C621]。计划摘要由原门先记录，首次执行顺序为装配再核增量。以脚本前后摘要、实际退零与指定逐项结果核验，单改拒例预先注明 [C601][C7012][C618][C622]。

|项与脚本 [C622]|预期、通过用例及来源 [C601]|单字段反例和预期拒点 [C622]|
|---|---|---|
|Q1 安装目录 [C620][C622]|06 原解包目录和运行模板回到同一目录，15 个模块与原表和现信封一致 [C235][C279][C4063][C8928]|只将参考 bundle 换为 other，拒在 06 root [C622]|
|Q2 08 已收装配 [C620][C622]|原程序的安装目标、16 文件映射和版本汇总与契约、收件及装配一致，限软件源文件 [C245][C247][C260][C310]|只改所收 destination，拒在 08 destination [C622]|
|Q3 A 版来源 [C620][C622]|由 A 表得八件，原三件与已核 06 首步同版，另五件独立保留，不加原表键 [C5820][C5832][C5878][C579][C7165]|只改 cache_build 的映射摘要，拒在 CL131 A cl131.cache_build [C622]|
|Q4 只读脚本 [C619][C622]|替身有完整五件，逐段短读后得到限定帧且句柄全关。仅取原入口搜索目录下的五个普通文件 [C279][C4416][C579][C617][C619]|分别只改主机、祖先可开性、单件链接位、同长单字节、复核时节点，依次退 70、71、72、73、74，均无成功帧 [C619][C622]|
|Q5 独立回读 [C619][C621][C622]|同一请求、双退零、空错误流、精确帧与独立 A 版和原件一致，仅出 STATIC_ONLY [C5820][C7165][C411][C412][C413][C414]|分别只改请求、实际退、包装器退、末字节、错误流、清单，依次拒在 wire、exit、wrapper、stdout、stderr、release [C622]|
|Q6 包外门 [C621][C622]|虚构发行模块与独立投影相符，接回 gate_source 的字节身份，原软件门另验 [C570][C275][C8928]|只改单件发行摘要，拒在 gate release [C622]|
|Q7 解释器 [C620][C621][C622]|两份原锁、解释器和别名沿原版，手例仅补虚构版本 [C610][C4416][C279][C8928]|只改解释器摘要，拒在 python build [C622]|
|Q8 依赖库 [C620][C621][C622]|NumPy 锁沿用，h5py 手例须带独立文证、入口和扩展。部署、导入、同档环境、安装史保持原状 [C09][C275][C7137][C8928]|单独置空扩展、换 h5py 文证字节或改外给摘要，依次拒在 h5py distribution、document h5py、issuer projection [C622]|
|Q9 规范窗序 [C620][C622]|08 I01 正式索引对应同批角色，原窗摘要与独立规范参照分开，后者留缺 [C37][C8822][C310][C200][C201]|仅把正式索引的字段定位换成证书，拒在 08 I01 formal_sha256 [C622]|
|Q10 分组 [C620][C622]|已有原接口及分组来历，未证原表、版本和登记匹配数，保持未启用 [C202][C208][C280][C571][C581]|只将现有申请的 provenance 改为虚构摘要，拒在 08 grouping provenance。约束当前空位，不判未来实交 [C622]|

## 2　前提和扫描 [C7012][C606][C609][C617]
原发单、岗位分工与核对规则为第零步前提。上表各行来源为该项前提。版本线索取自指定交接、普通程序和同岗软件，未打开其指向的实件。记录 intake_q、prior_q、locations_q、stage_q 的同名原输出均在 records 目录。另存 Codex 本岗命令记录、破坏性操作扫描与逐路径前提表，随正式交接交付。本次没有现场观察、SSH 记录或操作费用 [C601][C602][C603][C604][C605][C607][C608][C609][C616][C617][C7012][C7014]。

SUPERSEDED-OK gate_all.py 核对工具按原安装接点已绑版本 [C05]。
SUPERSEDED-OK HANDOFF_DEV08_LINKS_R2.md 原安装及接口已核，签署身份由 29P 另证 [C06]。
SUPERSEDED-OK CLAIMS_HANDOFF_DEV08_LINKS_R2.txt 原接点回执，不作本次签署凭据 [C07]。
SUPERSEDED-OK P06_CURRENT_BASE_AND_P12_MEASURE_29O.md 第一项规定当前可用版本及部署与装载边界 [C09]。
SUPERSEDED-OK REPORT_DEV08_I01_r2.md 仅取 I01 回执行政引文，未跟读实件 [C37]。
SUPERSEDED-OK C125_REQUEST.tsv 三类保管角色沿原登记 [C82]。
SUPERSEDED-OK cl807_forward.py 规范窗序算法沿原软件 [C200]。
SUPERSEDED-OK dev08_entry.py 原装配的元数据函数及核对接口 [C201]。
SUPERSEDED-OK f3_inputs.py 08 装配使用的导入与五项角色 [C202]。
SUPERSEDED-OK scoring_entries.py 08 判定入口来源，未调用 [C208]。
SUPERSEDED-OK d03_scoring_r3.sh 06 原发程序的目录和清单，仅读源码 [C235]。
SUPERSEDED-OK INSTALL_08_241.sh 08 已收软件的安装程序，仅读源码 [C245]。
SUPERSEDED-OK INSTALL_CONTRACT_08.json 08 当次安装契约 [C247]。
SUPERSEDED-OK HANDOFF_P06_CURRENT_O.md 原有环境接点，沿用既定软件基准 [C259]。
SUPERSEDED-OK receive_MT08SW29O01.txt 08 原安装回读的行政核件 [C260]。
SUPERSEDED-OK HANDOFF_P06_ENVPATH_29N.md 旧观察与可信来源分列 [C271]。
SUPERSEDED-OK current_o.py 按原独立当前基准的输入形状 [C275]。
SUPERSEDED-OK HANDOFF_P06_DEPLOY_29L.md 仅取旧部署行政交接，不调旧记录 [C276]。
SUPERSEDED-OK r03_full.sh 只取包、解释器、搜索目录约定，不调用演练 [C279]。
SUPERSEDED-OK rehearse_mtr.py 只用原程序的分组连接定义 [C280]。
SUPERSEDED-OK CONTACT_BINDING_08.json 原装配的客体与安装票，登记只沿后续独立订正 [C310]。
SUPERSEDED-OK native_rows.py 仅限原发布清单列出的同版软件，以原导入源码为据 [C411]。
SUPERSEDED-OK ledger.py 仅限原发布清单列出的同版软件，以原导入源码为据 [C412]。
SUPERSEDED-OK semantics.py 仅限原发布清单列出的同版软件，以原导入源码为据 [C413]。
SUPERSEDED-OK model_adapter.py 仅限原发布清单列出的同版软件，以原导入源码为据 [C414]。
SUPERSEDED-OK ticket_p.py 原文证启动工具逐字复用，独立存于新目录 [C569]。
SUPERSEDED-OK software_p.py 已接收的软件原件与装载接口 [C570]。
SUPERSEDED-OK support_p.py 已收 08 原字段和分组接口 [C571]。
SUPERSEDED-OK MODULES_29P.json 先用已验八件和三个既有安装路径 [C579]。
SUPERSEDED-OK EVIDENCE_REQUEST_29P.json 原未启用的四项取证接口 [C581]。
SUPERSEDED-OK PRIMARY_RUNWAY_29Q.md 仅限原发布清单列出的同版软件，以原导入源码为据 [C601]。
SUPERSEDED-OK CLAIMS_PRIMARY_RUNWAY_29Q.txt 仅限原发布清单列出的同版软件，以原导入源码为据 [C602]。
SUPERSEDED-OK deps241.py 仅静读本岗对解释器文件的旧锁 [C610]。
SUPERSEDED-OK buildlibs.py 仅核旧脚本的动态枚举逻辑，不作发行依据 [C615]。
SUPERSEDED-OK P06_REFERENCE_29H.json 原第一步包目录与模块明细 [C4063]。
SUPERSEDED-OK request_r2.sh 取既定 241 软件锁，非评分环境实证 [C4416]。
SUPERSEDED-OK SHA256SUMS_CL131_A.txt 原 CL131 A 发布表，限定核本次导入关系 [C5820]。
SUPERSEDED-OK bind131_29n.txt 复用独核三个位置及版本 [C5832]。
SUPERSEDED-OK PRIMARY_BIND_AND_PREP_29N.md 第一项仅用于 06 首步三件工程版本 [C5878]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 原第四版核对纪律 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 第七版发行依据 [C7013]。
SUPERSEDED-OK OWNER_1308_20261226.txt 沿本单指定的工程协调分工 [C7014]。
SUPERSEDED-OK HANDOFF_118_LINK_29OP.md 原 118 岗装配和实际加载的边界，签署沿已收身份 [C7137]。
SUPERSEDED-OK CLAIMS_HANDOFF_118_LINK_29OP.txt 原 118 交接相邻回执 [C7138]。
SUPERSEDED-OK cache_build.py 只用原 A 表对应的指定单件，先前异版仍拒 [C7165]。
SUPERSEDED-OK HANDOFF_29P.md 沿本岗已验版接 29Q，不替换旧拒或重作验收 [C7175]。
SUPERSEDED-OK CLAIMS_HANDOFF_29P.txt 本岗已验相邻回执 [C7176]。
SUPERSEDED-OK MAP_08_ADMIN.json 只取 C2 正式索引角色和缺项，不沿旧签名状态 [C8822]。
SUPERSEDED-OK project_current.txt 原投影尚未填写的角色 [C8927]。
SUPERSEDED-OK CURRENT_O_NUMPY.in.json 已有 NumPy 锁的独立接点，保留空位 [C8928]。

```claims
C05 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\HANDOFF_DEV08_LINKS_R2.md | bbada27ffb1669547167c12f5701066d3836c1765a66992cac3559c26d4bbef0
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\CLAIMS_HANDOFF_DEV08_LINKS_R2.txt | a66fcfaf96ec597e09063ad93dd743bdd0eb93a2658ebe916201184bb638e071
C09 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_CURRENT_BASE_AND_P12_MEASURE_29O.md | 6f4bc209a86de3e845eef8e2eb2f06f8302ed0f7c4dd4803718fb0e86b0eb3ec
C37 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\REPORT_DEV08_I01_r2.md | 25f2cf3b11bf8a3aeefd027020cdccf67a42107baa5a3ada3c00fa0a1b319e77
C82 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\joint_n\C125_REQUEST.tsv | af75433331e1251a8f77e8514b913a3193a958e23f922c4afae88b90b841e7ba
C200 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\cl807_forward.py | 2bcc7ed73f4bfa4d6159f85c401b1c73db6e2b42607bf84df89f4ede2ca51d5d
C201 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\dev08_entry.py | 971fe9e6642c56357f21eec4f7c29820e54ff7f4fedbd5fb4303d2d9b4411a6c
C202 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\f3_inputs.py | efc0049c918068dd12a9adffbb21aa0fcb84c2b40244fcfa9cb7d9a3cfa27998
C208 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\scoring_entries.py | 8358608423e3acfeaaadfcb3f33a6c44dc80c481300e9770d7cb2d44d1a5ceca
C235 | sha | T5\cl1332_mtr_nuplan_118\exec\site241\remote\d03_scoring_r3.sh | 3c09888670a906ee223316bf89ea3d62179566dfd33e2c5881a732ebc5690230
C245 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\INSTALL_08_241.sh | a104f28a4324fc4a08f1e4bd2a19da0ce196353e4d8178f21d0393be4d6d49eb
C247 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\INSTALL_CONTRACT_08.json | 6728e5f07c7a7708743b32359f22b4ba7d883af83e31835d3aa50dc0495a946c
C259 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\HANDOFF_P06_CURRENT_O.md | 1dcb2c4179fa45a53b1272d05285b70f7b6f935891866165edf74023d1e86897
C260 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\receive_MT08SW29O01.txt | 312925ab5986f00da9f3288d7de628b111cd2f403b6a9feab662036d4814c3a9
C271 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p06_later_29n\envpath\HANDOFF_P06_ENVPATH_29N.md | bbc0111f9cd1f70fddc39396815ae9e37851908bc764ecc55b6e269e84904fcf
C275 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\current_o.py | 99506aad52cc17ac29665fff0325ecb4e918265c0df012918ae3740ef7e514dc
C276 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\HANDOFF_P06_DEPLOY_29L.md | ab8b4210379643924121ef1a2f80d3d091f3c1d3d9030a8fdb6f4fc96d68877c
C279 | sha | T5\cl1332_mtr_nuplan_118\exec\site241\remote\r03_full.sh | 454094fcc9cafbf7f07156af6782b6f3b051626fd56d116d173ee546d5a0f109
C280 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\rehearse_mtr.py | f4a559317e3e59732cf4ac18c0ed19ec3465eb8ba7b25af4d459347845b52fb7
C310 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\CONTACT_BINDING_08.json | 7c9506ee5058e4d5063d129c5b47b72b58430cdaf1cf23768d51f3e33182084e
C411 | sha | T5\cl131_post_seed2_tools\tools\cl131\native_rows.py | a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa
C412 | sha | T5\cl131_post_seed2_tools\tools\cl131\ledger.py | 45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5
C413 | sha | T5\cl131_post_seed2_tools\tools\cl131\semantics.py | ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289
C414 | sha | T5\cl131_post_seed2_tools\tools\cl131\model_adapter.py | 24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb
C569 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\ticket_p.py | a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b
C570 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\software_p.py | 35a7c3e5337fbddb7ad8e14bc539f8d32fadfea551e8d6fca6ea8caf0272f883
C571 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\support_p.py | 56ff9641855ebb1c64f9ee7787b25ccd6034171ca8f179c5cc7e03f94e41fc61
C579 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\MODULES_29P.json | f590662c6c4ec92ceadfbeec2847e9fcf2feef3f4de0ee471835b3a86810c6ff
C581 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\EVIDENCE_REQUEST_29P.json | 501b7956a8e8166277304e4514a61075993f347a2f606173562fb92ec5b73728
C601 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_RUNWAY_29Q.md | 7e0f470dab5cf8f650baf1829bf4bd6364895674c373cc97d9c4704a24ce6d9e
C602 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_RUNWAY_29Q.txt | 96e711b694768cd025d1895420c877f20d60fa5aec6fdb26a7c39988247b0f84
C603 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\intake_q.py | 23c379c32b18b85f4604ce9d52ca0a20ace4b8471f7e73253ad44cb95f55fb2a
C604 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\records\intake_q.txt | cd04ab278bec490fe71b77fccec96275bcc254575d6cae2daf8170cfb17b5e2d
C605 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\prior_q.py | d1f87323bd79307205494c0c13d9e251e912b3c7d21b618960f24fa48a147b7b
C606 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\records\scope_q.txt | 63f4b647239e5e178267beb496654af1d837befade31dadf8a507ee3141157ed
C607 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\records\prior_q.txt | a8e2f3b873ff634137a4d391768e996491fe290b1231f5e10b6a5bc16bd45e9b
C608 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\locations_q.py | ffb15684d99cd27ac373f2868fe908c3a154e1bec8a37de03eca52c093f54491
C609 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\records\locations_q.txt | f1f704e26fca0013fcf51ac47ee8fb30fb545b4868594367d34f02f81f440bd0
C610 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\review5\code\deps241.py | 9ea67514df1de7e1a78cb1fb770ecc7be6912567f5163dbae5ad2d474a4e3e60
C615 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\buildlibs.py | 728314e4f58321ffb68aa5b2ed74365ed39c71650199d8ab3319e15d84ab71ef
C616 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\stage_q.py | 98fec1988e990db5893691db2dc4badb4563a5305d75ee184c536526439e4508
C617 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\records\stage_q.txt | 75c67492a3c7685dcb0212fd1964721a83e11e3257fc555940c817078a1c50ab
C618 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\ticket_q.py | a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b
C619 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\INSPECT_CL131_29Q.sh | fc8c025f01d572e747f1f67244549d82ecb3d0ad2d85c2a600a8d83e9a3df373
C620 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\map_q.py | 5aef4f45d491dde40ec56c3043fadf83a81a0ff042d234d829cb52eead710dcb
C621 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\origins_q.py | 2af256b92649b334a729ea2b30f5ac215c32d18b5b6d8a159975f61cc9b95efc
C622 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\check_q.py | ff29a61b5d8bd6db033443cdd68f7713b27b608bc5bc90ec4dae47163f2829c9
C4063 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_REFERENCE_29H.json | a4b4367f82530c0f6ff421caff600a95711eb88edabf0b9b200f9344614d70b0
C4416 | sha | T5\cl1328_wf_origin\nuplan_service241_import_pc01\short01\request_r2.sh | e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5
C5820 | sha | T5\cl131_post_seed2_tools\SHA256SUMS_CL131_A.txt | ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd
C5832 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\bind131_29n.txt | 6c828e0d7c9e88219346b580fa2b7c5a0d67f778a973c27958a77e5ff02d128c
C5878 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_BIND_AND_PREP_29N.md | 74f6c68806aef20d0b156072a22fe2eb3b953e4fc5bde1fd975dc8b6c3727287
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7137 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\HANDOFF_118_LINK_29OP.md | 73c10b5936ffacda3fa165a84355b9d677352d37a3f6c744f715b9f7bb043608
C7138 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\CLAIMS_HANDOFF_118_LINK_29OP.txt | cc63cf8262ea5ffb9b7000aebb5b15d347ba01f69df7e1981c9237950c643614
C7165 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\release131_29p_source\cache_build.py | fdafc9f08ac28cdb459d041a8a8957e7d470160f1f2f89702495473f49d6bea2
C7175 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\HANDOFF_29P.md | b51dd88cf13b8db93a1cebd876cdbb9b06ac7fff028ffbb8c5a73acf375f584f
C7176 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\CLAIMS_HANDOFF_29P.txt | a7f598247c876870d5589dcf3bd2065377c3a8920caa5c63d36bfc0b502724b3
C8822 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\MAP_08_ADMIN.json | a2de390f40bf2bbd91f56ad162087f01b284ce7af157233f5d553013be41a402
C8927 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\records\project_current.txt | 66eb71105ad09c831be66fb98f65fe95f0cc65fef4deaea4a9f9514bb1845e8e
C8928 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\records\CURRENT_O_NUMPY.in.json | a7769c00362de0d42d187fe7d82cf11276918a9b5eee156e34c0b1452293c9cf
```
