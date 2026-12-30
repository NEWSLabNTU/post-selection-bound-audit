# MTR 241　29Q 第五项本机交接 [C601][C602]
Tier 1 - 把打包路径误当成真实进程已装载会错误放行。原件保留，本件可撤回，所有实际权限均留给原岗 [C601][C7137][C7175]。
Action: none

**现行可采用的范围。** 06 首步包内十五件与已核的 CL131 三件可沿用原工程版本。08 十六件可沿用原安装回读。解释器二进制和 NumPy 锁可直接用作比对基准。五个补充模块有独立 A 版字节，本次新增只读勘验仅覆盖这五个位置。没有实发、实装、接站、研究材料读取、发证或启动操作。没有给 06、07 或 08 新增许可 [C235][C245][C260][C310][C4416][C5878][C601][C609][C619][C626][C627][C639][C641][C8928]。

## 0　第零步与收件 [C601][C602]
派发和回执都与给定摘要相同，末行通过，填时后摘要与实际文件相同。第五项及共用七项按原文逐件核定。原 29P 与 118 的交接和凭据均符。原岗已核的是独立发行身份和不同范围的安装对应，118 的同进程装载、导入审核要求仍在。旧三件核准和新五件的同目录推定相容。I01 有行政定位与仍缺独立规范参照相容。没有发现与本项派发理由矛盾的原证。未判断其他岗运行状态 [C603][C604][C605][C607][C7137][C7138][C7175][C7176][C7014][C5878][C8822]。
使用第 07 版两技能，版本依据为 T5/cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv [C7013]。沿原第四版纪律。原岗只取普通代码和行政记录，本机绑定文证门按既有设计读取。原计划首拒、文证拒件和异版原封保留。CL131 cache_build 只用 29P 已收的 A 版指定单件，既有签署身份沿原接点，不重索 [C05][C06][C07][C569][C618][C7012][C7165][C7175][C7176]。

## 1　两份原安装程序给出的对应 [C235][C245][C626]
**交付入口。** DEPLOYMENT_29Q.json 099eab9c1521c9b70d224043383e590af1b6e1273d6cbabe9cc3005548d8f199 [C627]。p06 与 dev08 分记目标、成员和证明范围。cl131 把已核三件与未核五件分开。origins 和 admin08 只给来源接点，不填实权。按原始目录和对应关系填入，未改动既有环境信封 [C620][C626][C627][C8928]。

|位置与依据 [C609]|本机核到的对应 [C626]|不得外推 [C601]|
|---|---|---|
|06 原部署 d03_scoring_r3.sh 第 5–7、1692–1749 行，r03_full.sh 第 9、11、12、23 行 [C235][C279]|原解包目录接 bundle_s06/candidate_01。只按 06 参考的十五个软件模块逐一回查原清单及 118 当前信封的路径、实址字段和版本。额外成员名仅见于安装指令 [C4063][C8928][C620][C626][C639]|实际比过的旧静态软件件沿原部署交接。未重开原流、重测或把旧观察充当新入口的装载证据 [C276][C7137]|
|08 原 INSTALL_08_241.sh 第 21–44、153–189 行，原契约及 MT08SW29O01 回读 [C245][C247][C260]|程序以 HOME、PARENT、NEW 组成目录。十六个文件名和 SHA 字典、紧凑有序树摘要、请求与归档版本和目的地对应原件。旧票 12846 在台北 2026-12-29 14:32:51 至 14:32:53 仅确认源文件落盘 [C310][C609][C620][C626][C627]|该次没有安装第三方环境、签署或原输入。08 的独立认可及当次实载仍须分开核 [C310][C7137][C7175]|

## 2　CL131 独立比较、唯一新增勘验及禁访范围 [C601][C619][C620][C621]
由 A 表的 tools/cl131 逐件取八个摘要，再按原第 23 行搜索目录推到同名安装位置。包入口、common 和 scoring 与原独核三件相同。既有 12803、12811 对应由统筹原决定第一项承接，只用于 06 首步。余五件的摘要和长度来自本机独立原件，实址仍待核。原 06 runtime.modules 键集原封保留，不能将候选路径视作五件已装 [C279][C411][C412][C413][C414][C579][C5820][C5832][C5878][C7165][C617][C626][C627][C639]。

**待统筹核发的原件。** INSPECT_CL131_29Q.sh fc8c025f01d572e747f1f67244549d82ecb3d0ad2d85c2a600a8d83e9a3df373 [C619]。当前禁发。若另批，由原受控 241 口按已核字节给无终端 bash -s 的标准输入，单次前台执行，无参数和第二条请求。首句仅 nvidia-smi 帮助丢弃，随后禁卡和转储。使用隔离的系统 Python 读普通软件字节，避免执行待核的分析解释器及其启动文件。只回原域，原号、主机、请求身份、包装器身份及双流保管由原岗独立核定 [C601][C619][C621][C628][C4416]。
- 仅允许在指定主机和原同身份下固定打开根及 /home/thsxw/cl131/formal_s20261007/code/cl131 的祖先目录句柄，逐级拒跟随链接，不列目录。只读 cache_build.py、native_rows.py、ledger.py、semantics.py、model_adapter.py。先核普通文件和长度，分段读至原长度并核尾部，核 A 摘要，再核同一文件句柄、目录项和祖先节点。共 45,856 字节是正例的五件软件长度。分段核前后身份不能证明原子快照或实际导入 [C411][C412][C413][C414][C7165][C617][C619][C628]。
- 禁止打开其他包成员、已测三件、cl149_gate、目标环境与库、清单所指数据、索引、账、缓存、原窗、分组、日志、权限件、模型、标签及封存材料。禁遍历、导入待测包、站端落件、启动业务、接触其他进程、追加探针或失败后重发。程序只使用系统解释器和标准库，运行条件在本机未作现场证明 [C601][C619][C622][C628]。
- 退出 69 表示首句不通，70 为主机、身份或解释器隔离不符，71 为系统读写错误，72 为非普通件，73 为长度、尾部或版本不符，74 为身份变化。任何异常包括未列退出都保留原证停止。原流核对用 origins_q.mounted，依次给原请求字节、真实退出、包装器退出、原两流、独立 A 表及以五个文件名为键的独立原件字节。仅双退零、错误流空且整帧逐字相符才可回 STATIC_ONLY。包装器、场次、保管链不由帧自证。无本次真实回执 [C619][C621][C622][C628][C639]。

## 3　能沿用的来源与一次列清的实缺 [C09][C7137][C7175][C627]
**软件。** 旧环境观察只作定位。按 29O 原决定可以走本次可信发布、部署对应、实际装载。首次安装历史仍未证，不另作唯一入口 [C09][C259][C271][C275][C7137]。
1. 解释器。原 241 request_r2.sh 第 18–19、60–62 行与本岗 deps241.py 第 11–15、51 行的二进制锁和原启动路径一致，原别名路径可用。须由可信构建或安装岗补 CPython 补丁版及本机别名指向实址和该二进制的对应证明。旧头文件不能独证。NumPy 的原锁、版本、入口与扩展沿第 45–46、68 行，现信封 documents.numpy 已接，不能当评分环境证明 [C279][C4416][C610][C609][C617][C271][C275][C626][C8928]。
2. cl149_gate。原启动目录与原版本接口已有，仍缺发行方的同名正式源码字节、可独核的发布和安装对应、静态导入安全审核。旧路径观察和测试文件均不代填。原软件门仍由 software_p.bind 对独立发布与主机映射，再经 link_current 查交集。五件另按原程序的 companion 核实，原进程证据仍需 LoadWitness [C279][C570][C579][C581][C7175][C275][C626]。
3. h5py。既有安装路径可定位。buildlibs.py 第 36–38 行及 libs241.sh 第 81 行是动态枚举。同目录的入口、METADATA、RECORD 及观测值均不定发行预期。请可信构建或发行岗一次给版本、入口和各必用扩展的模块名、文件版本、路径及实址，并给环境和部署依据。一份可归属的构建记录可以兼证解释器与该库 [C198][C609][C614][C615][C617][C271][C7137][C275]。
4. 接法。origins_q.project 依次收 C8928 原信封字节、受托审核方的独立投影字节、外给投影摘要、三份文证字节字典。投影含 host、scope、origin、gate、python、h5py、documents，示例见 check_q.py 的 example。只把通过者接进内存副本，外给摘要和文证的可信归属由审核方另核。仍由原 current_o.review 核整件。部署、导入审核和 Wayformer 评分机原主机及三版对照尚未填，观察和模拟都不能补权。未代 118 岗批准入口、保管或实载 [C621][C622][C627][C628][C275][C7137][C8927][C8928]。

**08 原凭据。** 仅给行政定位，不追开下列材料 [C37][C82][C581][C8822]。
- 规范窗序。I01 报告第 132 行 C2905，MAP_08_ADMIN.json 的 C2.batch 指向同批，正式索引、账头、账、缓存和输入回执分别定位到原 indices.formal、headers.formal、ledgers.formal、cache 和 inputs_receipt。核到身份、检查点、正式索引及缓存版本。证书字段和原 windows 摘要分开。保管岗仍需同批受控映射、独立 CL807 规范序列基准和覆盖、重复、遗漏、不符凭据。走正式 INDEX 所绑 HEADER 到缓存 INDEX，按窗号 UTF-8 排序，交 prior.ordinal_reference，在原 observed_mapping 消费。未重排实窗 [C37][C200][C201][C310][C571][C609][C620][C626][C8822]。
- 分组。06 的 d03 第 1696 和 1700 行只定位旧 S03_INPUTS 和 dev_bindings。原 rehearse_mtr 第 70、156–162 行只证字段关系。08 原角色是本颗场景清单、provenance、原请求的 groups 版本及同一 A1。在原域按录制和锚点到场景，再按场景和中心对象到组，交 support_p.group_map。原 scoring_entries 第 83–91 行在受控访问前核唯一性与完整性。当前申请这些位置仍空，另缺本颗 A1 及其有序身份、五输入绑定和独立登记匹配数。既有 C125 申请继续使用，不借旧颗或总窗数，不重索已核签署 [C82][C202][C208][C235][C280][C571][C581][C609][C626][C627][C7175]。

## 4　验收计划、前提文件与扫描 [C601][C7012][C623][C624][C639][C640]
计划 PLAN_29Q.md 2d60c8eb0cb87640eda82c013f485709b193c27ffc483f6ead11fb8c19ab148f [C623]，相邻回执 2ad2e21ec27c4c00c574d8edaa78a5927918be852f61e8dd9505f79efef7c576 [C624]。先核 64 项、零问题，再各运行一次。map_q.py 5aef4f45d491dde40ec56c3043fadf83a81a0ff042d234d829cb52eead710dcb [C620] 退零，原输出 records/map_q.txt。check_q.py ff29a61b5d8bd6db033443cdd68f7713b27b608bc5bc90ec4dae47163f2829c9 [C622] 退零，原输出 records/check_q.txt。10 项正例和 21 个单改反例均符合计划，前后摘要一致。外壳只核文本，内嵌 Python 只在内存替身跑。没有实机行为、加载或实时环境结论 [C618][C619][C620][C621][C622][C623][C624][C625][C626][C627][C628][C639]。
**E 项单列。** 本机扫描首稿 scan_q.py 在第 38 项报 KeyError 623，首退 1，首份原输出 records/scan_q.txt。raw_scan_q.py 原值诊断 records/raw_scan_q.txt 显示 fixed[38] 与 roles[4] 引了计划编号，路径表从 622 跳到 624。原第 36 项只新增该计划。按 records/repair_q/reason.txt 先记原因，另存 scan_fixed_q.py，仅从原记录补路径对应和另名输出。精确差异 records/repair_q/scan.diff。修正版使用同一份原底单一次退零。未改变原检查、输入、预期或接点 [C629][C630][C631][C632][C633][C634][C635][C636][C637][C638][C639]。
SUPERSEDED-OK scan_q.py 仅为原扫描失败证据，正式底单用单独修正版 [C629][C632][C636]。
原样附 records/calls_q.json、records/repair_q/scan_fixed_q.txt、records/repair_q/premises_q.tsv。来源为 Codex 本会话随调用保存的 29Q 第 1–42 项命令和新增路径。前提表 95 行标用途和节号。8 处 shell 命中里七处 Tee-Object 各写新记录，第 30 项的大于号是匹配安装源码内 SUMS 的文字。Python 命中分别是列本岗普通程序名、排他新建文件、调用既有门、替换内存字符串、载入新模块定义及执行模拟正文。只读了原普通程序文本与行政证据。未由未命中的名称推断真实文件不存在，没有应有而在本机失踪的指派原件 [C605][C608][C609][C616][C618][C620][C622][C629][C630][C636][C639][C640]。
补列第 43–55 项和封稿尾项见 records/repair_q/tail_q.json。该段为扫描工具、首错、诊断、编辑、差异及原输出，最后另存交接和回执，工具沿原门。未逐个跟踪标准库、门内按设计查询或内存排版。无本次服务器命令、SSH 行范围和现场观察。旧时刻只引原软件行政回读 [C05][C260][C310][C618][C630][C632][C633][C637][C639][C640][C641]。

SUPERSEDED-OK gate_all.py 核对工具按原安装接点已绑版本 [C05]。
SUPERSEDED-OK HANDOFF_DEV08_LINKS_R2.md 原安装及接口已核，签署身份由 29P 另证 [C06]。
SUPERSEDED-OK CLAIMS_HANDOFF_DEV08_LINKS_R2.txt 原接点回执，不作本次签署凭据 [C07]。
SUPERSEDED-OK P06_CURRENT_BASE_AND_P12_MEASURE_29O.md 第一项规定当前可用版本及部署与装载边界 [C09]。
SUPERSEDED-OK REPORT_DEV08_I01_r2.md 仅取 I01 回执行政引文，未跟读实件 [C37]。
SUPERSEDED-OK C125_REQUEST.tsv 三类保管角色沿原登记 [C82]。
SUPERSEDED-OK access_io.py 08 程序同名不同目录，仅核导入和 Reader 的调用关系 [C198]。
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
SUPERSEDED-OK site241.py 本岗原软件，限版本定位 [C611]。
SUPERSEDED-OK contract.py 本岗原软件，限版本定位 [C612]。
SUPERSEDED-OK worker241.py 本岗原软件，限版本定位 [C613]。
SUPERSEDED-OK libs241.sh 只看本岗原库勘验程序文本，不跟读观察 [C614]。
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
C198 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\pc08\access_io.py | 62e7a10f5daa43ded0f161656526858ba1684921d331f3bf1814a712ae00112e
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
C611 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\review5\code\site241.py | 7fd253745a6e718dbe9658524e15933cb55f7e5048b0786a391a42c882be3910
C612 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\review5\code\contract.py | e6336eb66a793f7f9ecd3766a6c2ee208fe25465fe9361c0073c675a7ccbfa8c
C613 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\review5\code\worker241.py | bc6532846e2ee0bf29852586f4a1a6b8701a5f91ae57cbaa552ea3ba838324eb
C614 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\libs241.sh | 11dffca118ce6d4fe8d02c2bd073f37fe6c8c8a11205f172f7c20539084b7b04
C615 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\buildlibs.py | 728314e4f58321ffb68aa5b2ed74365ed39c71650199d8ab3319e15d84ab71ef
C616 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\stage_q.py | 98fec1988e990db5893691db2dc4badb4563a5305d75ee184c536526439e4508
C617 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\records\stage_q.txt | 75c67492a3c7685dcb0212fd1964721a83e11e3257fc555940c817078a1c50ab
C618 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\ticket_q.py | a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b
C619 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\INSPECT_CL131_29Q.sh | fc8c025f01d572e747f1f67244549d82ecb3d0ad2d85c2a600a8d83e9a3df373
C620 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\map_q.py | 5aef4f45d491dde40ec56c3043fadf83a81a0ff042d234d829cb52eead710dcb
C621 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\origins_q.py | 2af256b92649b334a729ea2b30f5ac215c32d18b5b6d8a159975f61cc9b95efc
C622 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\check_q.py | ff29a61b5d8bd6db033443cdd68f7713b27b608bc5bc90ec4dae47163f2829c9
C623 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\PLAN_29Q.md | 2d60c8eb0cb87640eda82c013f485709b193c27ffc483f6ead11fb8c19ab148f
C624 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\CLAIMS_PLAN_29Q.txt | 2ad2e21ec27c4c00c574d8edaa78a5927918be852f61e8dd9505f79efef7c576
C625 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\records\plan_q_ticket.txt | bc50f62a7ce4ff93f92a8143d1419fd3d3f073a160c6dc6caf30f46c749b42d9
C626 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\records\map_q.txt | 915c313d224cb6cb41ca9af9fba66d1c568d1abfaf094624878ffbcc6a47fc51
C627 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\DEPLOYMENT_29Q.json | 099eab9c1521c9b70d224043383e590af1b6e1273d6cbabe9cc3005548d8f199
C628 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\records\check_q.txt | d8b0b3a8285fd2cabae42a034ca4f2a9d6217e15d2167c3705b021d6e18bbd63
C629 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\scan_q.py | 76dcbd8c79cddbb33fd0935b5477128ea0c8ee48f94a710c18d40e43486f7b37
C630 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\records\calls_q.json | 7518ddd9df31d5b2cecc6849ca86a2b4ca940a57645485ae3f296ba6dbaddbf1
C631 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\raw_scan_q.py | 1bd27abc6ce868f6aec98933dbb7c7c00cbc585aa6a147ec4877c3a0b6740186
C632 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\records\scan_q.txt | 1c961cf392a497ecbf9f360fc2ad9732666fb046d9da11ae252ca50b24d832ca
C633 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\records\raw_scan_q.txt | db74d5636359f8736bf5c810b3cf33b56c2fe37a72abc97d4fdb71baa7eef3da
C634 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\records\repair_q\reason.txt | 705d3ba8f115bf46baff8f273608a9d7f0aa6522c8231aa49010605312d7162b
C635 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\edit_scan_q.py | c4364ee73b484bb9d22f4e93253ecba572d1acd8f458aa71c8432785dc667c75
C636 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\scan_fixed_q.py | 274d1b2dca10a047f8d0ea30266cb4b7727452f7ff37f4100d29d7bf1a0c65d3
C637 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\records\repair_q\scan.diff | 8e4c6e1133cfba700a8de1c0af578b38de9a375a1bf892867e5c1c436c7aee12
C638 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\records\repair_q\edit.txt | b4191b482214040233e815ec6af59df9f179d76d1dacfa01045a6cc9d36c1596
C639 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\records\repair_q\scan_fixed_q.txt | 6a3aae8c97b689425ea2a4ef4079a014baad9a781e1407afd674cccc7610700c
C640 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\records\repair_q\premises_q.tsv | 2e113c923edaa554d3c33249ccf0483bd458f8ade9dbcd440aa3229fb13e47d5
C641 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\records\repair_q\tail_q.json | 9351858ae444e6b9daa7b33649ee7e82969831ec38034eaaa5d4c561999c81a6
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
