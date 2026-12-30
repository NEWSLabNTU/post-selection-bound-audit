# Wayformer nuPlan P09　29H 第 2 项写端边界交接 [C871][C874]
Tier 1 - 错把一次回调当成确认会错报交付。保留原版、独立手例与中断证据供复核 [C871][C885][C888]。
Action: none
台北 2026-12-29 01:51。**补充分析，非登记终点。** 统筹联调用本目录 host29h.py。只更换写侧适配，读端签名和原父端不变。27 个新增合成用例通过。未联调 CL812，未接站、取实物、读取现场日志、触及真值、评分或签发。现场同号排他、真实授权与独立核回均待原域证明 [C871][C878][C880][C885][C888][C900][C908][C922][N01]。

## 0　第零步、修订与验收计划 [C870][C871][C872]

本轮点名件与此前边界单所列读写程序合计十件，按指定摘要核符。新旧派单及首轮修订交接的旁证末行 PASS，填时后摘要分别对应原文。两个第 07 版技能与发布表一致，已读 v4 全文。原写端 preflight 接受 Python 等值比较，原系统序列未逐值核型及非空。原读端第二次登记的检查由 CL812 另办。未见与派发理由矛盾的原证 [C870][C871][C872][C873][C874][C875][C876][C877][C878][C879][C880][C881][C883][C902][C922][C923][C924]。

首稿原拒 C824 保留。原文把两个文件写在同一条说明。经统筹解除此文稿停点，另存上级 HANDOFF_P09_29H_r2.md，采用原清单指定的 after_host22.py 并单列理由。v6 全口退出 0，54 条，原绑定、代码、预期与首轮输出未改，未重跑原例。此处独立交第 2 项 [C875][C876][C877][C880][C881][C882][C887][C889][C895]。

本件先存 PROPERTIES.md 和 PLAN_EDGE.tsv。11 行逐项列了用例、单一变化、脚本摘要、预期与管辖出处。首跑 python -IB -X utf8 加 cases_edge.py，退出 0。前后 16 件摘要逐一相同。新增检查只覆盖本单指定的身份与失败留证，独立返回在写入前按虚构值预置，不自行读回写出的回执 [C871][C901][C903][C905][C906][C907][C908][C922]。

## 1　写端接法 [C878][C880][C900]

联调时用 edge_29h 下的 host29h.py 代替上级同名首版。保留 Host241 实例，原样调用 use(lib,scope,packs,day,versions,observed,site,emit,order=order,current=current,installed=installed,reader=reader,host_budget=host_budget,read_budget=read_budget)。沿 reader.identity、reader.lookup(binding,kind)，返回独立绑定、用途、标记摘要、正文摘要、正文原字节。只使用原两项请求参数。版本及身份按原 service_link.Binding，未指定读端部署版本 [C878][C879][C880][C884][C885][C886][C887][C890][C891][C892][C900][N01]。

第 39–76、134–140 行在占号前核登记、所见及范围的世代类型必须是 int 本型。原两份完整绑定各经 file29.pack(asdict(b)) 编码并按原字节和字段比对。三颗顺序和各自整数身份、非空版本字符串均须合格，成员包键和实传系统身份也须是整数。软件、外部依赖及身份项均核类型与非空。原批准及两端真实身份仍由外部受信服务核 [C878][C884][C886][C887][C888][C900][N01]。

**异常保留。** 使用同一实例的 last_confirmed、pending、last_witness 三个字段。分别为最后有后继证据的用途、已进入写入但尚未证明确认的用途、最后可见的相关检查点。字段初始均为空。pending 不能单独证明已写出。父端完成引用和正文比较后才进 confirmed.K，随后仍须经过原 connect29 校验及 Writer.confirmed，故单见该回调不认定核收。旧 state 只作粗分类 [C884][C885][C886][C888][C900]。

第 109–124、161–179、196–202 行仅在同一待核用途已有 confirmed.K 见证时才依据确定后继更新。主件后继取 predictions、after.primary 或 prepare.prior。prior 和 forced 分别取 prepare.forced 与 prepare.bilateral。最后的 bilateral 需原计量完整返回。若看不见后继，保留待核和最后见证。异常原样抛出，不发送第二次，不补读。这些字段只在内存中有效，进程消失后不能恢复 [C885][C888][C889][C890][C900][N01]。

## 2　新增实测 [C903][C905][C908]

本机手例使用原写入、原父端、计量与检查点次序，虚构授权、主机、批处理、流和独立返回。未调用读端实现。合计一正、十九个占号前拒绝、七个单处中断，212 行观察与预期。正例按完整原编码相合，末见 meter.returned，最后确认为 bilateral，无待核。三处世代分别从整数一改为布尔真。另测空白主体、空批次、空范围键、不同末项版本。逐颗分别检查同值浮点系统号、空版本、整数版本、实包浮点身份。十九例均无占号文件 [C884][C885][C886][C888][C890][C900][C903][C908][C922]。

主件确认入口中断时无已证用途，主件待核。到 predictions 后中断，主件已证且无待核。在 read.prior 中断只确认到主件，prior 待核。进入 prepare.forced 后中断只确认到 prior 且无待核。在 confirmed.forced 入口中断也只确认到 prior，forced 待核。最后一次响应丢失与归还异常都只确认到 forced，bilateral 待核，最后见证分别是 lookup.bilateral 与 confirmed.bilateral。各例都未重复请求。另两条主件可选后继只作源码核对，未另开重复手例 [C885][C888][C889][C900][C903][C905][C908][C922]。

## 3　差异、工具首错与审计 [C904][C910][C922]

起草差异时，内存排版工具的片段只含注释前缀，整行定位失败，未生成第一份差异。原输出、原始值与排版文本在 records/edit01。按 E 先记原因，在 records/edit02 另存修订和排版差异。仅给两侧补齐同一注释后缀，保留全部九处替换，排版一次。未改交付程序、验收预期或原有检查。audit_edge.py 按旧行逐块还原 writer_edge_02.diff，九处原行及还原后的完整新源行一致 [C872][C879][C900][C904][C910][C911][C912][C913][C914][C915][C921][C922]。

前提清单为 records/commands_edge.json，来源为本会话从收到解除至本次手例输出摘要的直接命令和新增记录，逐项标了前提与支撑节号、背景、工具。共 41 项及两技能、18 次本机命令和 14 件直接新增。审计首跑退出 0。records/audit_edge.txt 原样保留，命令头及新增两件程序未命中列明的破坏性或远端调用。手工核 cases_edge.py 第 74、80、270 行仅装入钉住的普通源码及清单，排他记录合成输出。合成目录只检查本例占号与拒绝时的空目录 [C872][C883][C894][C903][C908][C920][C921][C922]。

扫描不覆盖解释器、原模块内部、内存排版、快照后的底单、审计、文稿、文稿门与回执。排版操作已另列。门工具依原设计读绑定的普通件，首版绑定见上级修订回执。不含站端命令、读数或现场缺件判断。联调、实装和现场取证由统筹另定 [C871][C881][C893][C910][C915][C920][C922][N01]。

SUPERSEDED-OK HANDOFF_P09_29H.md 只保留首错版本为依据，原工程正式交接取 r2 [C875][C876][C880]。
SUPERSEDED-OK after_host22.py 沿原版本清单中的主件提交回调边界，测试文件不替代它 [C887][C889]。
SUPERSEDED-OK reader29h.py 仅指派单原读端签名及静态依据，不主张这是联调实装版 [C871][C878]。
SUPERSEDED-OK host29h.py 上级同名文件仅为原版核对依据，本件同目录文件为联调候选 [C879][C900][C904]。

```claims
C870 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P09_EDGE_29H.txt | 854e13bf16a7fc10e205d2b060e54730d5ec7ffd39a2ff4fafab8f9172332cd6
C871 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P09_EDGE_29H.md | 2792a271956a46c8b41b7b295f8feb9308ae01b6515edaf221c438a307f46c92
C872 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C873 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P09_P06_APPOINTMENTS_29H.txt | 73ffed96d256d03e637eca93e0843f8da4b71ec3fd56de67e3f7a14508200f57
C874 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P09_P06_APPOINTMENTS_29H.md | 11e5dfdad26e64e2c534e6a5564b3bbfc14a4b90cdc5d91b1e5876b5dfbebc35
C875 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\records\gate29h.txt | 465072fbbcc99b4505096086124143d78225ebac457c31034fff85e5d5c0d67a
C876 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\HANDOFF_P09_29H.md | cfe7fe850d390f7c16ff07423705e872c8626395bc6ca52f1adf463c4463da22
C877 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\records\cases29h.txt | 70e5d38b5f6d3eac41cf67103fa7156daa759df66343628743069d5b30942705
C878 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\reader29h.py | bac5278d8caa5770d563a81625cbbef98409065d47560d1e38bdd4747e41bf0b
C879 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\host29h.py | 0bf6f698d1a90ae9a98bcbaabf81fba9d3c8b8a84b5b97fbf747204305c82525
C880 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\HANDOFF_P09_29H_r2.md | e0c7387eef99f1c47164a2e4d378dccd0ce79939a0b9968af7960400760a3bd3
C881 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\CLAIMS_HANDOFF_P09_29H_r2.txt | 04e77580edae4a19aac8811d626aee5892d97845b5fec0d3729ca7a9a42bc148
C882 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\records\revision_02\v6_r2.txt | dd6f2c38a51a32aa47a1ebef63b83c377ee94942db2553c9d8dc43ffb5dc46ee
C883 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C884 | sha | T5\cl1331_wf_nuplan_142\primary_29a\file29.py | a3512fe5db650d5e349564707357264447c094aefef0753177024a0bfcb66205
C885 | sha | T5\cl1331_wf_nuplan_142\primary_29a\connect29.py | 60170290a8ee6080e64b887a62488619043ba5ff7a8e16e3628c8cb1d96ab623
C886 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\service_link.py | 054f5e2ba3c6be05e7b665c7a19164ac4962dbcaf46da98ab6f2918f6069fc5b
C887 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\VERSIONS.json | 4bd34c2bff0507e7db8269e95d2fd37143c29796345fc0769465a900887969b8
C888 | sha | T5\cl1331_wf_nuplan_142\pc_parent_1228\parent.py | 0b368a6210c57a495f39d008d0371b388ddfc8a05cebaddaa98c13cadb61bbdd
C889 | sha | T5\cl1330_keyan10\wf\approval22\addenda\after_host22.py | 93a594dfb6490ac82a44be362474c541eaf8b3059a9287d4221636ed7d1f472d
C890 | sha | T5\cl1331_wf_nuplan_142\primary_29a\writer_29d\writer29d_py39.py | e6b345e1fb1efdd564a9cc0429123964cf693f930b5e9031082eae24eefbc300
C891 | sha | T5\cl1331_wf_nuplan_142\primary_29a\writer_29d\budget29d_py39.py | 6d1ecf5474cf1f77145e2670c9839ace08a583064b5101cf7a390f7b2ce6d4fa
C892 | sha | T5\cl1331_wf_nuplan_142\primary_29a\resource_29g\resource29g.py | 5a200bfd044055cb382b8ca0497634c81e1d0b4a62ba526a903f37efa67d37f5
C893 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C894 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\audit29h.py | 9aa2fe28118d90d6f8b44dc20d2694ba746bb257525ea9fbf9574395955f161c
C895 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\records\revision_02\change.txt | 8871efc6a9c365dee1c6a4a8f983f8eaa57b6a41a7c81a2992a14ffc60c7fbd6
C900 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\host29h.py | 6478df60a0acfb63f4cdda2688b15fa3dc74280b6646a1ad959599873016dc65
C901 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\PROPERTIES.md | 20535f06e7027a1695e6402c938487f60936a839469cd6a99d0af61c8e0eab06
C902 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\records\step0.txt | aefcaeaaee71f84aa6c72af7671bda44110f6e7a37be65b0475ff62a52712898
C903 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\cases_edge.py | 18889a0545809eb2b7a6d77420c7de62f5e75d8ec3f3c25f15f35348e2d072c9
C904 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\writer_edge_02.diff | 0aeb9d9fcd281818a7ce692511ed02efe2c23e624c3a5ab0291ea70ea5ad94af
C905 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\PLAN_EDGE.tsv | 0a8dd5b8b0d7c6ea2440aa738a6a85c17aeb985165ac956410301696bc1f0195
C906 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\records\before.txt | 06bc3800cf15adeaaeda9c80eebbd2a2f104f1053f1efbc1f9bccef0bd29d3da
C907 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\records\after.txt | 06bc3800cf15adeaaeda9c80eebbd2a2f104f1053f1efbc1f9bccef0bd29d3da
C908 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\records\cases_edge.txt | 0ceb41482df941583420a3294dcdd90fdbb92644af9fa7f13a4915a39350305c
C910 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\records\edit01\first.txt | 5e2b31f93522d75ccf0c7e07c028d811a092c956720dbb3e53760771926f4f7f
C911 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\records\edit01\printed.txt | 031ddca05052b18cca1020f0b8c3baa9eae95ca0f641bda798b4c6d39091fc6b
C912 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\records\edit01\render01.txt | ce1ceff5d11ff8cec8c55e4423154f34ced3d951acd092e7f9e133923a40300b
C913 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\records\edit02\why.txt | 0c9f9f5733d6d09f92cf0cb11b799d86e9dbe856e101be3c12c24fc88a4ae7cb
C914 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\records\edit02\render02.txt | a2e0872ea474bb6bcbdf7a6234d11b77e6e928ec05777f5c99e4baf6736fe17f
C915 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\records\edit02\render.diff | 17359935678c8c9b574291f06aefc779240ed77ea434234266d4cd7764ad4c3a
C920 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\records\commands_edge.json | 49fc907014d9c070f3c9f88a1c1f6a56df3514a6eebfed9fe1f37ab56471807c
C921 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\audit_edge.py | 53a4c3558ed2ddd6d7f3dd06d6ec654b8aa60640dd123d670e52968b4e8b059b
C922 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\records\audit_edge.txt | 2f5948a135b01fc8553086286b08475ca8a1dd6f09a4c3ed89c69f3abf3865b2
C920 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\records\commands_edge.json | 49fc907014d9c070f3c9f88a1c1f6a56df3514a6eebfed9fe1f37ab56471807c
C921 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\audit_edge.py | 53a4c3558ed2ddd6d7f3dd06d6ec654b8aa60640dd123d670e52968b4e8b059b
C922 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\records\audit_edge.txt | 2f5948a135b01fc8553086286b08475ca8a1dd6f09a4c3ed89c69f3abf3865b2
C923 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 1 | contains "research-core 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
C924 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 2 | contains "research-analysis c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
N01 | nocode | 只交本机写侧工程增量。独立核回联调、实际服务条件与现场授权均未在本件验证。
```
