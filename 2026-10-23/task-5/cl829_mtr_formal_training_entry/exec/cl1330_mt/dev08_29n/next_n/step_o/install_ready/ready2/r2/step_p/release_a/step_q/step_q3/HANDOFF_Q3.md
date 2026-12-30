# P06 版本岗　29Q 第三项　五件软件退出定位与可用来源 [C650][C651]
Tier 1 - 错认旧安装或错放行会损害版本归属。保持旧号失败，保留原文件，本机候选独立存放 [C650][C7533][C7556]。
Action: none

**交接结论。** 原号 12861 仍停在 73。缺少首个失败件名与分支，旧证不能恢复。新增最小定位稿 LOCATE_CL131_29Q3.sh 6e6fc98aa6c2df14aafb92b50e547db6fdcc6fc2a4bf2f757d0e9feca140916f [C658]，限另发同范围独立新令后使用。若只为建立可信运行版本，先取可独立归属的部署清单，或另审独立目录方案。只有必须知道旧目录当下哪个位置不符且无其他独立证据时才需考虑新测。新测也不能反证旧号当时的文件状态 [C650][C7539][C7556][C7557][C7558][C663][C664]。

## 0　第零步 [C650][C651]
先核相邻回执存在、给定两摘要、末行通过、填时后摘要与派发本体相等。所引共用三件和本项十一件逐一核符，原五件单、上次版本交接与 29P 交接及其回执均相符。既有元记录与本单所述失败、空双流一致。原量测没有在失败前输出逐件进度，原三件的证明范围与本项五件分开。未见本项理由与原证冲突。只受理一次同单两个通知，未变更已用令或旧拒。未核其他岗进程 [C652][C653][C654][C655][C656][C7014][C7175][C7176][C7533][C7534][C7535][C7539][C7540][C7556][C7557][C7558][C5832][C5878]。
使用第 07 版两技能，版本依据为 T5/cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv [C7013]。沿第四版纪律，只读点名行政原件和普通软件，新增写入本岗接单处和 step_q3。无站点请求、实装、业务程序调用、数据读取、算力支出或新签权。08 数据入口保持原状 [C650][C7012][C655][C667][C669][C670][C671]。

## 1　旧号可排除什么 [C7533][C7556][C656][C663]
旧号台北 2026-12-29 22:38:16 至 22:38:19。meta.json 第 1–10 行只有一项 rc，本岗无另份外层退出可独证。stdout.txt、stderr.txt 均为零行零字节。原请求第 1–73 行为 LF，元记录对应原请求字节。留存 request.txt 第 1–73 行逐行 CRLF，较发送版多 73 字节。两份摘要分别保留。差别限请求存档文本，不能解释站端哪件失败 [C7533][C7556][C7557][C7558][C7559][C656][C663][C669]。
在原脚本正常抵达 Python 正文且退出码原样返回的条件下，直接退 73 仅见下列四处。成功帧在整次 inspect 返回后才写。原首句非零退 69，主机、进程身份或隔离检查退 70，系统读写异常退 71，非普通件退 72，观测到句柄、路径或祖先身份变化退 74。73 不能证明缺件、属主、发行来源或哪件已通过。本次未核实任何现场新状态 [C7533][C656][C663][C7556]。

|原行和新标识 [C7533][C658]|能判定的事实 [C7533]|不能外推的结论 [C650][C7533]|
|---|---|---|
|41 LENGTH [C7533][C658]|打开前报告的长度与原 A 字节长度不同 [C5820][C663]|无法区分换行、截断、扩充或不同版本 [C7533]|
|48 EARLY_EOF [C7533][C658]|尚有未读字节时返回空串 [C7533]|非空短读由循环继续，不能仅因短读归因 [C7533]|
|51 TRAILING [C7533][C658]|按原长读完仍有字节 [C7533]|初检通过后也可能发生变化 [C7533]|
|53 SHA256 [C7533][C658]|长度和尾部通过，读得摘要与发行表不符 [C5820][C7533]|不能确定具体版本或排除并发变化 [C7533]|

进程实际与有效用户检查不核文件属主。ident 只比设备、节点和模式，stamp 另含长度与两种时间戳。早于末轮身份复核的失败可能先退 73。原三件只证包入口、common、scoring 既有位置和摘要，未覆盖五件。保持原 A 清单、已核发行版 cache_build 及其余四个原摘要，未把旧拒同名件或现场观察用作预期 [C5832][C5878][C7165][C411][C412][C413][C414][C7175][C7533][C656]。
本机原 A 五件与原请求的有序文件名、长度、SHA 均一致。依 records/check_q3.txt 第 44–52 行，cache_build、native_rows、semantics、model_adapter 均为 LF，ledger 单独为 CRLF。仅将 ledger 统一成 LF 会少 225 字节。若部署曾统一为 LF，且其余内容逐字相同，预期首错才会是 ledger 的长度。若统一为 CRLF，首件 cache_build 就会较长。均为条件推断，不构成部署事实或改行尾的依据 [C663][C669][C7165][C411][C412][C413][C414][C5820][C7533]。

## 2　最小请求及判读 [C650][C658][C664]
只改 need 签名、原失败分支和上述四个调用的附加标识。按原固定次序检查 cache_build.py、native_rows.py、ledger.py、semantics.py、model_adapter.py。首个 73 输出一行 MT241-Q3 STOP 加空格、白名单文件名、空格、上述类别和 LF。原退 73 保持，不输出观测长度、内容、摘要或前项进度，不继续打开后件。其他原检查、首句、隔离参数、禁卡、禁写、目录链、文件指纹、成功帧不变。原差异见 records/locate.diff [C658][C659][C663][C664][C7533]。
若新令获批，须另绑本件请求身份、独立新号、原岗原口、同主机同进程身份、原始双流及内外退出。只有与预期一致的失败帧、73 与空错流才能用于该次定位，仍保持失败。任何混帧、缺流、未知退出或身份不明都留原证停报。成功也只限双零退、空错流及逐字完整原帧的静态核对。原 origins_q.mounted 第 9、26–30 行只绑旧请求，不能用旧请求冒充新请求或更改原函数。若需把新成功帧接入正式核验，另由新单绑定相同成功标准及新请求身份。本单未签发、未替换接收器 [C621][C650][C658][C663][C666][C7539][C7540]。

## 3　隔离装载的最短路径 [C570][C275][C8517][C666]
现行原件不能直接切到新位置。原 r03_full.sh 第 23 行给搜索目录，software_p.py 第 12–15、69–72、99–104、125–126、140 行固定目录和实址，current_o.py 第 11–12、38–41、55–56、84–85 行独立固定原三件，entry_current_o.py 第 68–70、115–124 行核实际装载路径及内容。只插入搜索目录、混用两个包、预载或链接改向无法同时满足这些条件 [C279][C570][C275][C5832][C8517][C666]。
- 若可信部署方已有原址五件逐件对应，可先与独立 A 字节逐一核对，补入原九件主机映射，三件和包外门归 core、五件归 companion。旧号独立保留。对应材料仍须能说明版本和适用时点，旧失败不能直接改判。原 06 主表不加五个键 [C570][C621][C7534][C7556][C666]。
- 若授权独立部署，由原岗在独立新目录固定同一包的三加五个 A 版文件。按原字节逐件发布和回读，保留各自行尾，旧安装不动。包外门另以独立发布绑定。另版同步登记新目录、三件位置基准、八件实址及门的主机映射、启动搜寻路径、部署绑定与导入审核。旧路径投影和旧回执不移用。新件未获审核前不得改用 [C650][C570][C275][C279][C5820][C5832][C5878][C666]。
- 由原运行岗在干净的同一进程接 preflight、arm 及 LoadWitness。导入前后查实址与字节，核对象来源以及门的 CB、NR 引用，另证其余依赖覆盖。现有固定入口、此前软件位置证明和进程见证不能互相取代。新目录若获独立核准，不需要靠重测旧目录才能证明新目录 [C570][C275][C8517][C650][C666]。

## 4　可立即沿用和仍缺的原件 [C666][C7137][C8928]
|对象 [C650]|可用的既有工程接点 [C666]|最小补件 [C7137]|
|---|---|---|
|cl149_gate [C570]|原固定路径、release_parts 和 bind 已可比对。A 表中的测试及旧观察不能替发行源码 [C271][C570][C5820]|发行或部署方交正式源码、独立发布摘要与投影，包含名称、字节长度、摘要、导入明细、范围和 A 清单。部署方另交主机、批次和对应文件映射，原审核方承担导入前审查 [C570][C666]|
|CPython [C610]|deps241.py 第 12–15 行、原启动第 12 行和 request_r2.sh 第 18–19 行的二进制与别名依据可沿用 [C610][C279][C4416]|可信构建方给补丁版和该主机别名至实际解释器文件的对应，实际进程另核 [C275][C7137][C8517]|
|NumPy [C4416]|原 2.2.6、入口与扩展锁已接 documents.numpy，沿原版，不重新索取 [C4416][C7137][C8928]|仍需原岗在实际入口核导入，不能据旧锁代填评分环境 [C8517][C7137]|
|h5py [C614][C615]|原库脚本运行时枚举，原安装的入口、元数据和 RECORD 只能定位 [C271][C614][C615]|同一可信构建清单可兼给解释器与该库的版本、入口、必需扩展模块名、路径、实址、文件摘要和环境对应 [C621][C7137]|

先由发布方和构建方分别补原件，不必等待旧目录定位。三项齐后可用 origins_q.project 在原信封副本接 gate_source、python、h5py 及独立审核摘要。由原岗核 software_p.bind、link_current 和 current_o.review。现有七个文证角色里只有 numpy 已填，另缺的 deployment、imports、wayformer 分别由部署方、导入审查方和评分环境原岗给出。最后一项要该环境主机与三版本。相同可信原件可支持多项，实装、实载和批准仍须各自取证 [C275][C570][C621][C666][C7137][C8517][C8928]。

## 5　验收、前提文件与扫描 [C650][C7012][C667][C669][C670]
**验收计划。** PLAN_Q3.md 70bb4dbf2a30b92365701cb48444fb69b7559079b67ed6f761d72dfeb2b68ae5 [C660]。原门 36 项、无问题，回执 a8392ce7a0df6549cec9bd1fb6f1c3845954c38491de00030b8a0ea6b5cb6b21 [C661]。check_q3.py f43fceb582bb19a9eed13de010f2cf14a625b853b7914e735506c04a5a9d49e0 [C659]。先固化再运行一次，退出零，增量脚本和请求前后摘要一致。原始输出 records/check_q3.txt 13e81fea830447ff40332dc58531bd74aad917796c18cea697cbc2ffa4e75495 [C663]。第 55 行单改长度判据被拒，第 60 行正常帧逐字通过，第 67–143 行五件各四个单改失败均以预定文件名、类别和 73 返回。21 次句柄释放、20 次首错查件及打开顺序均核符。外壳只比字节，Python 正文只跑内存替身，未做主机实验或重复旧验收 [C657][C658][C659][C660][C661][C662][C663][C664][C669]。
**前提文件。** 按本会话实际命令和具名脚本的固定读写生成 records/premises_q3.tsv。前提逐行对应本交接节号，另列工具及背景。原始输入核对见上级 records/intake_assembly_q.txt、本目录 records/prior_q3.txt。普通发布与装载接口按 sources_q3.py 393a6ca6a7b090351aa920aba623ec62d2d463e3203543f20a3a38b476004b50 [C665] 静取原文，输出 records/sources_q3.txt。没有在本次点名必备输入中查到缺件。第 4 节缺的是可归属凭据，未对目录作缺件推定。未核未点名文件、其他任务状态或首次安装历史 [C652][C653][C654][C656][C665][C666][C670]。
**破坏性命令扫描。** Codex 本会话第 1–25 项实际命令与新建路径见 records/calls_q3.json。scan_q3.py 22f5794ef286b909d4ea1c0b38862a286686df239811548d84b01620a04a5de4 [C668]。原样附 records/scan_q3.txt 和 records/premises_q3.tsv。五处命令命中均为 Tee-Object 新记录，无 SSH 命令。Python 命中为排他新建、原门、内存文本转换及替身编译执行。候选外壳作为文字列出。底单 57 行中第 10 项的 cl131/ 是对发行表的匹配表达式，误列为背景路径，未打开该目录。其余 56 个路径按原底单保留。旧 SSH 时点、行号及原流范围见第 1 节 [C05][C657][C659][C667][C668][C669][C670][C671]。
第 26–30 项及封稿补列见 records/tail_q3.json。扫描工具和底单归本节，末尾仅另存该补列和本交接、核摘要、原门出相邻回执与 records/handoff_ticket_q3.txt。未逐项跟踪标准库、门内设计读取和内存排版，无新站端命令。无本轮意外拒绝或 E 项自修 [C05][C657][C667][C668][C669][C670][C671]。

SUPERSEDED-OK gate_all.py 核对工具按原安装接点已绑版本 [C05]。
SUPERSEDED-OK HANDOFF_P06_ENVPATH_29N.md 旧观察与可信来源分列 [C271]。
SUPERSEDED-OK current_o.py 按原独立当前基准的输入形状 [C275]。
SUPERSEDED-OK r03_full.sh 只取包、解释器、搜索目录约定，不调用演练 [C279]。
SUPERSEDED-OK native_rows.py 原清单对应的普通源码 [C411]。
SUPERSEDED-OK ledger.py 原清单对应的普通源码 [C412]。
SUPERSEDED-OK semantics.py 原清单对应的普通源码 [C413]。
SUPERSEDED-OK model_adapter.py 原清单对应的普通源码 [C414]。
SUPERSEDED-OK software_p.py 已接收的软件原件与装载接口 [C570]。
SUPERSEDED-OK deps241.py 仅静读本岗对解释器文件的旧锁 [C610]。
SUPERSEDED-OK libs241.sh 只看本岗原库勘验程序文本，不跟读观察 [C614]。
SUPERSEDED-OK buildlibs.py 仅核旧脚本的动态枚举逻辑，不作发行依据 [C615]。
SUPERSEDED-OK ticket_q.py 前单已核的文证门入口，本单另名同字节 [C618]。
SUPERSEDED-OK map_q.py 只作原静态部署对照来源 [C620]。
SUPERSEDED-OK origins_q.py 原勘验流的接点及独立版本投影，不能接收新请求 [C621]。
SUPERSEDED-OK check_q.py 前单内存替身的结构来源，不执行旧项 [C622]。
SUPERSEDED-OK DEPLOYMENT_29Q.json 已收旧部署对照，不取实物 [C627]。
SUPERSEDED-OK PRIMARY_ASSEMBLY_29Q.md 本次仅第三项与共用条款 [C650]。
SUPERSEDED-OK CLAIMS_PRIMARY_ASSEMBLY_29Q.txt 第三项派发原回执 [C651]。
SUPERSEDED-OK intake_assembly_q.py 本轮接收脚本在上一级交接处 [C652]。
SUPERSEDED-OK intake_assembly_q.txt 本轮接单首证 [C653]。
SUPERSEDED-OK request_r2.sh 取既定 241 软件锁，非评分环境实证 [C4416]。
SUPERSEDED-OK SHA256SUMS_CL131_A.txt 原 CL131 A 发布表，限定核本次导入关系 [C5820]。
SUPERSEDED-OK bind131_29n.txt 复用独核三个位置及版本 [C5832]。
SUPERSEDED-OK PRIMARY_BIND_AND_PREP_29N.md 第一项仅用于 06 首步三件工程版本 [C5878]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 原第四版核对纪律 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 第七版发行依据 [C7013]。
SUPERSEDED-OK OWNER_1308_20261226.txt 沿本单指定的工程协调分工 [C7014]。
SUPERSEDED-OK HANDOFF_118_LINK_29OP.md 原 118 岗装配和实际加载的边界，签署沿已收身份 [C7137]。
SUPERSEDED-OK cache_build.py 只用原 A 表对应的指定单件，先前异版仍拒 [C7165]。
SUPERSEDED-OK HANDOFF_29P.md 沿本岗已验版接 29Q，不替换旧拒或重作验收 [C7175]。
SUPERSEDED-OK CLAIMS_HANDOFF_29P.txt 本岗已验相邻回执 [C7176]。
SUPERSEDED-OK INSPECT_CL131_29Q.sh 原失败请求只作逐字比较，不再发送 [C7533]。
SUPERSEDED-OK HANDOFF_29Q.md 上一项版本出处和原权限边界 [C7534]。
SUPERSEDED-OK CLAIMS_HANDOFF_29Q.txt 原版本交接的回执 [C7535]。
SUPERSEDED-OK P06_CL131_FIVE_29Q.md 原单仅用于还原旧核验范围，旧令已用 [C7539]。
SUPERSEDED-OK CLAIMS_P06_CL131_FIVE_29Q.txt 原五件单的已用回执 [C7540]。
SUPERSEDED-OK meta.json 仅本单点名的旧号元记录，原退保留 [C7556]。
SUPERSEDED-OK stdout.txt 仅本单点名的旧号空输出 [C7557]。
SUPERSEDED-OK stderr.txt 仅本单点名的旧号空错流 [C7558]。
SUPERSEDED-OK request.txt 仅本单点名的旧号留存请求文本 [C7559]。
SUPERSEDED-OK entry_current_o.py 只定位同进程观察接点 [C8517]。
SUPERSEDED-OK CURRENT_O_NUMPY.in.json 已有 NumPy 锁的独立接点，保留空位 [C8928]。

```claims
C05 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C271 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p06_later_29n\envpath\HANDOFF_P06_ENVPATH_29N.md | bbc0111f9cd1f70fddc39396815ae9e37851908bc764ecc55b6e269e84904fcf
C275 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\current_o.py | 99506aad52cc17ac29665fff0325ecb4e918265c0df012918ae3740ef7e514dc
C279 | sha | T5\cl1332_mtr_nuplan_118\exec\site241\remote\r03_full.sh | 454094fcc9cafbf7f07156af6782b6f3b051626fd56d116d173ee546d5a0f109
C411 | sha | T5\cl131_post_seed2_tools\tools\cl131\native_rows.py | a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa
C412 | sha | T5\cl131_post_seed2_tools\tools\cl131\ledger.py | 45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5
C413 | sha | T5\cl131_post_seed2_tools\tools\cl131\semantics.py | ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289
C414 | sha | T5\cl131_post_seed2_tools\tools\cl131\model_adapter.py | 24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb
C570 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\software_p.py | 35a7c3e5337fbddb7ad8e14bc539f8d32fadfea551e8d6fca6ea8caf0272f883
C610 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\review5\code\deps241.py | 9ea67514df1de7e1a78cb1fb770ecc7be6912567f5163dbae5ad2d474a4e3e60
C614 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\libs241.sh | 11dffca118ce6d4fe8d02c2bd073f37fe6c8c8a11205f172f7c20539084b7b04
C615 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\buildlibs.py | 728314e4f58321ffb68aa5b2ed74365ed39c71650199d8ab3319e15d84ab71ef
C618 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\ticket_q.py | a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b
C620 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\map_q.py | 5aef4f45d491dde40ec56c3043fadf83a81a0ff042d234d829cb52eead710dcb
C621 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\origins_q.py | 2af256b92649b334a729ea2b30f5ac215c32d18b5b6d8a159975f61cc9b95efc
C622 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\check_q.py | ff29a61b5d8bd6db033443cdd68f7713b27b608bc5bc90ec4dae47163f2829c9
C627 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\DEPLOYMENT_29Q.json | 099eab9c1521c9b70d224043383e590af1b6e1273d6cbabe9cc3005548d8f199
C650 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_ASSEMBLY_29Q.md | dc1a3ca99df1510bb4f46e10c0ae3f44efb33641c4209ec1e770deaec375e2ee
C651 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_ASSEMBLY_29Q.txt | e99287d880c67f0daf88fd670ed5f37889dd53e40a9150ad737822e189188af9
C652 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\intake_assembly_q.py | 530e6132e385a4a64bde5fed295a2158419949d38d91e95cf64fbd8e5718e777
C653 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\records\intake_assembly_q.txt | 420aacedef32b38dd4f09b07584977426eb3d9ac23b6c10d1bcbee617097ec09
C654 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\prior_q3.py | c29b1e21b89652e6f592339650b4b40af84af179f7507804cbff62a8ebcbc171
C655 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\records\limit.txt | 766e170cdd94ee831ee9d5832178deee9c3b4bc3b44cbc54851e91f0d9db87f4
C656 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\records\prior_q3.txt | d154d79efed61312410d4568941b01a3e55fce50208dd4f53eeb248d0b8f721e
C657 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\ticket_q3.py | a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b
C658 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\LOCATE_CL131_29Q3.sh | 6e6fc98aa6c2df14aafb92b50e547db6fdcc6fc2a4bf2f757d0e9feca140916f
C659 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\check_q3.py | f43fceb582bb19a9eed13de010f2cf14a625b853b7914e735506c04a5a9d49e0
C660 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\PLAN_Q3.md | 70bb4dbf2a30b92365701cb48444fb69b7559079b67ed6f761d72dfeb2b68ae5
C661 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\CLAIMS_PLAN_Q3.txt | a8392ce7a0df6549cec9bd1fb6f1c3845954c38491de00030b8a0ea6b5cb6b21
C662 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\records\plan_ticket_q3.txt | f0785b6a09de02f42d0d89d2da5172450e27f7fc848945ee40a076b0bde442b4
C663 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\records\check_q3.txt | 13e81fea830447ff40332dc58531bd74aad917796c18cea697cbc2ffa4e75495
C664 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\records\locate.diff | 4b99e1af9d32ecb01e3329aa7625065abe5c6bcef8b40c0a77851edec977ecc5
C665 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\sources_q3.py | 393a6ca6a7b090351aa920aba623ec62d2d463e3203543f20a3a38b476004b50
C666 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\records\sources_q3.txt | b6bdffeafd3aeb0a1e5d06c40934770d14682fbcec9eed28811b9142cdd6bf2c
C667 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\records\calls_q3.json | c8a1b90fab24849a748437dff63aeed6928d97a4f62456e3842a6b0746d9405c
C668 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\scan_q3.py | 22f5794ef286b909d4ea1c0b38862a286686df239811548d84b01620a04a5de4
C669 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\records\scan_q3.txt | 7e14f2381d312c4ce17da0c5a27349943f23ebd3c2c154d8326ed245d9c47e48
C670 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\records\premises_q3.tsv | 02c7693b4941c8072f195896e9fe6e8115a4de06decb7e816fb405651cd9027e
C671 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\records\tail_q3.json | 97706e022546b92d0bdd7a863bf1d14ebc3ebf4a90d8240f615daa9e69619878
C4416 | sha | T5\cl1328_wf_origin\nuplan_service241_import_pc01\short01\request_r2.sh | e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5
C5820 | sha | T5\cl131_post_seed2_tools\SHA256SUMS_CL131_A.txt | ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd
C5832 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\bind131_29n.txt | 6c828e0d7c9e88219346b580fa2b7c5a0d67f778a973c27958a77e5ff02d128c
C5878 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_BIND_AND_PREP_29N.md | 74f6c68806aef20d0b156072a22fe2eb3b953e4fc5bde1fd975dc8b6c3727287
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7137 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\HANDOFF_118_LINK_29OP.md | 73c10b5936ffacda3fa165a84355b9d677352d37a3f6c744f715b9f7bb043608
C7165 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\release131_29p_source\cache_build.py | fdafc9f08ac28cdb459d041a8a8957e7d470160f1f2f89702495473f49d6bea2
C7175 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\HANDOFF_29P.md | b51dd88cf13b8db93a1cebd876cdbb9b06ac7fff028ffbb8c5a73acf375f584f
C7176 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\CLAIMS_HANDOFF_29P.txt | a7f598247c876870d5589dcf3bd2065377c3a8920caa5c63d36bfc0b502724b3
C7533 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\INSPECT_CL131_29Q.sh | fc8c025f01d572e747f1f67244549d82ecb3d0ad2d85c2a600a8d83e9a3df373
C7534 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\HANDOFF_29Q.md | 4e8e474855bcb553be55e26b0d13fedbc2b1c9cd53502cee26e1fa4e58642bb4
C7535 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\CLAIMS_HANDOFF_29Q.txt | 3775250d0c5f2e3654967f713c78b3b7d54b8756c597d9c78b1f7b84d15701b7
C7539 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_CL131_FIVE_29Q.md | 148b51f4bd0eb383ed001efb0b350171173c2e49cf533aea53fb255eb915b70e
C7540 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_CL131_FIVE_29Q.txt | c031869ac03e1a8d6bc09a5fed3e16c444857f788b2029febf7f79391e067049
C7556 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12861_10.4.42.241\meta.json | 36f480183eb258f355ef54d3b46426b7690af6070d121e0055f347a573ff3b23
C7557 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12861_10.4.42.241\stdout.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C7558 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12861_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C7559 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12861_10.4.42.241\request.txt | 37b14849dfb11322c35f6650de48598df0fd9da5c65508f778e1f0b63e416de7
C8517 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\entry_current_o.py | f8c8973f9afe8faec12ff7d533d5be9a10896caf95890e1a42763a81dd75f9e3
C8928 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\records\CURRENT_O_NUMPY.in.json | a7769c00362de0d42d187fe7d82cf11276918a9b5eee156e34c0b1452293c9cf
```
