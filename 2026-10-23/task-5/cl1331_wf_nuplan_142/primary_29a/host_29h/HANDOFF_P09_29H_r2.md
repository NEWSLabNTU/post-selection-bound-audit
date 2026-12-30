# Wayformer nuPlan P09　29H 评分主机与写端接入 r2 [C801][C804]
Tier 1 - 若误把预制返回当成独立核收，会错误放行后续件。保留原版本、手例与未接条件供独立复核 [C801][C803]。
Action: none
台北 2026-12-29 01:45。**补充分析，非登记终点。** 交本机首版 host29h.py 和十个纯造用例。由 142 原岗兼 241 主机和写端，CL812 另任独立读端，双方职责已定。未联调或接站，未取实际批次、标签、日志、私表、封存或评分数据，未签发或核收真实件 [C801][C804][C840][C847][C852][N01]。

## 0　第零步与增量验收计划 [C801][C802][C803]

九份指定材料逐件核符。29H 旁证所记填时后摘要与正文相同，末行 PASS。29A、29D、29G 沿用原交接及旁证。第 07 版两技能对照发布表，已读核对纪律 v4 全文。29G 所述尚缺角色指认已由本轮委任更新，现场凭据仍待接。未发现与新单理由矛盾的原证 [C801][C802][C803][C804][C805][C806][C807][C808][C809][C810][C811][C812][C813][C814][C843][C853][C854]。

先存 PROPERTIES.md、PLAN29H.tsv。九行性质各列脚本、摘要、预期来源、正例和单错反例。首跑 python -IB -X utf8 加 cases29h.py 退出 0。前后 18 件逐项摘要一致。程序与手例相对空文件的完整差异在 delta29h.diff。原 29A 演练、原四件分析、旧重启例与两版预算验收未重做 [C805][C806][C813][C820][C840][C841][C842][C844][C845][C846][C847][C848][C852]。

## 1　双方直接对接位置 [C807][C808][C815][C840]

原演练 roundtrip_r3.py 经 chain.py 钉住 host13.py 与 p7.py。Host 构造时先把 Capture.P7 返回的同一回调接入 Registered 的 full_actions，再由原生产者经 Capture.push 逐窗送入。传入 site.inputs.roster 的是按日词典，Scope.roster 是按窗有序头。旧 integration、join22、fullpass 及 after_host22 用于静核来源与主件次序。此次未把演练入口、演练授权或重启读法带入主机 [C818][C819][C821][C822][C823][C824][C825][C826][C827][C828][C829][C830][C831][C832]。

写端调用 host29h.Host241().use(lib, scope, packs, day, versions, observed, site, emit, order=order, current=current, installed=installed, reader=reader, host_budget=host_budget, read_budget=read_budget)。order 为 Assignment(binding, directory, cut, shape)，由原授权方提供同号专属目录与批次。独立核定的 observed 和授权 binding 须同版同域、同批同代、同三颗同顺序。installed 由受信装载端提供，host 与 p7 各为实际模块对象和核过的源码摘要。原软件清单仍由原服务核，标识相等本身不能认证身份 [C805][C807][C808][C815][C816][C840][N01]。

第 38 行起核两岗 29G 同时点逐池预算、上界和绑定。当前授权由 current(order,stage,bill) 对各检查点单独确认。预算函数本身不签发。原写端先独占 attempt，再经 site.enter(scope) 借用一次。原租约须提供 binding、valid(binding,stage)、release()。首窗前装入原 Capture。编码体长先受核准上界约束，四件核回完整后才有实际长度。不为定预算提前编码 [C806][C807][C808][C809][C815][C822][C833][C834][C840]。

读端仅给 reader.identity 和 reader.lookup(binding,kind)，独立取址核权并返回独立 Binding、用途、原提交标记摘要、正文摘要及原正文 bytes 五元组。标记沿 file29.completion 的原字节。请求只含原 Binding 与用途，未送目录、写端引用、期望正文或摘要。原父端 store 按引用与实际正文逐件比较，只有 confirmed 后可续。用途依次为 primary、prior、forced、bilateral。调用方必须保留原核回者的独立性 [C801][C807][C808][C815][C817][C840]。

## 2　实测和保留 [C841][C844][C847][C852]

一正九反共 107 行观察与预期。每例单独的本机虚构环境，约定 pc-p09-29h、世代 29、pc-writer 与 pc-reader。正例调用原 Host 构造、push 及 P7 构造与三次回调，原父端接到一个虚构窗及三个指标数组。原写端与计量经过四用途，编码长度依次 7、8、9、12 字节。已替身化的部分为注册计算、批处理、授权、租约、编码、其他主机依赖与独立返回。核回响应在写入前按手例独立预置，未从写出的件取值 [C807][C808][C817][C822][C828][C829][C833][C841][C847][C852]。

等长例仅将预制主件 PC29H-A 改为 PC29H-B 并同步重算摘要和标记，原父端拒于 returned identity。另一例仅丢提交后的核回。两例均停在 HOLD_AFTER_CREATE 和 primary，一次请求、无确认、无后续提交、归还一次。各保留 attempt、primary.body、primary.commit，前后文件身份、大小和修改时点一致。只看手例元数据，未自行回读正文或标记。未证明落盘内容被独立服务核过 [C807][C817][C841][C844][C847][N01]。

另七例覆盖观察代不同、读写同人、P7 来源错误、首次授权不成立、内存不足、装入前失效和主件编码越界。前五种没有占号，后两种仅留 attempt。无原号重试。真实写入能否持久、借用是否无可写别名、跨进程排他与独立接收均未由这些手例证明 [C841][C844][C847][N01]。

## 3　待接 [C801][C806][C840]

原保管域仍须提供正式批次及同一代唯一目录、批次与软件的独立认证、可撤回的真实租约和同代流、原服务与编码上界、主机及读端同一时点的预算实据。CL812 自行提供认证的独立读端。统筹另排双方联调及现场时段。任何未明状态保留原号。本件不含后续边界增量或现场权限 [C801][C804][C805][C806][C815][C840][N01]。

## 4　前提与破坏性命令扫描 [C849][C850][C851][C852]

底单 records/commands29h.json 来自本轮 Codex 执行记录，从接单至审计模板摘要，分列 45 项的前提与支撑节号、背景、工具，另列技能、目录名、34 次命令及六件新增。原始审计 records/audit29h.txt 首跑退出 0，命令头和新增两件源码调用未命中列明破坏或远端动作。手工补核 cases29h.py 第 94、104、346 行只读并装入钉住的本机普通源码、版本和排他写入合成输出。各虚构目录的文件集合见逐例原输出 [C803][C841][C847][C849][C850][C851][C852]。

范围不含解释器和旧模块内部。快照后另有底单与审计、技能和本稿复核、文稿门与旁证。门程序依自身设计核绑定普通文件。无站端命令、读数或缺件目录检索。待接项限本案可证范围，不推断现场不存在 [C803][C835][C850][C851][C852][N01]。

**修订记录。** r2 取代首稿文证。首次文稿核对在 C824 拒绝，原说明第二个文件名未被识别。经统筹解除该文稿停点，改为逐件列理由。原 48 条依据、首错、源码、判据及合成输出原样保留。本次只复核文稿，未重跑手例 [C805][C816][C824][C856][C857][C858]。

SUPERSEDED-OK HANDOFF_P09_29H.md 仅作首错原证，交付采用本件 r2 [C856][C857][C858]。
SUPERSEDED-OK post.py 按既有版本限定，沿原捕获次序 [C816][C822]。
SUPERSEDED-OK after_host22.py 采用 29A 的 C521 与原 23 件版本清单共同绑定的主件提交边界。after_host22_test.py 是测试文件，不替代该入口 [C805][C816][C824]。
SUPERSEDED-OK join_pc.py 使用原故障专项版，只取头部和次序核验 [C825][C841]。
SUPERSEDED-OK roundtrip_r3.py、chain.py、integration.py、host13.py、p7.py、join22.py、fullpass.py、flow.py 只认所列原版来源和本案的指定接口 [C823][C826][C827][C828][C829][C830][C831][C832]。

```claims
C801 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P09_P06_APPOINTMENTS_29H.md | 11e5dfdad26e64e2c534e6a5564b3bbfc14a4b90cdc5d91b1e5876b5dfbebc35
C802 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P09_P06_APPOINTMENTS_29H.txt | 73ffed96d256d03e637eca93e0843f8da4b71ec3fd56de67e3f7a14508200f57
C803 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C804 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C805 | sha | T5\cl1331_wf_nuplan_142\primary_29a\HANDOFF_P09_29A.md | 9d28590e250b80f4eec0f9692a05fa2979a29b4aa8c1b6af6a9334655cf1839d
C806 | sha | T5\cl1331_wf_nuplan_142\primary_29a\resource_29g\HANDOFF_P09_29G.md | bc3de955319e7c3c91102a797cf9a3b818ef68ccc77471ad0fa69235a4b986b7
C807 | sha | T5\cl1331_wf_nuplan_142\primary_29a\file29.py | a3512fe5db650d5e349564707357264447c094aefef0753177024a0bfcb66205
C808 | sha | T5\cl1331_wf_nuplan_142\primary_29a\connect29.py | 60170290a8ee6080e64b887a62488619043ba5ff7a8e16e3628c8cb1d96ab623
C809 | sha | T5\cl1331_wf_nuplan_142\primary_29a\resource_29g\resource29g.py | 5a200bfd044055cb382b8ca0497634c81e1d0b4a62ba526a903f37efa67d37f5
C810 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C811 | sha | T5\cl1331_wf_nuplan_142\primary_29a\CLAIMS_HANDOFF_P09_29A.txt | 84f52ecdb7efc51ea78e63100b828c0d605d3782ccb68f1540e1f8f369263445
C812 | sha | T5\cl1331_wf_nuplan_142\primary_29a\resource_29g\CLAIMS_HANDOFF_P09_29G.txt | ee363e52930e55acafddd4a9bd2e64328d21dcfbe5e3c94c4311f161b6119e79
C813 | sha | T5\cl1331_wf_nuplan_142\primary_29a\writer_29d\HANDOFF_P09_29D.md | 8558a3c5e1a1c53d51236657ed463cc0af3ed9630c6d52163bd5f180c2ed4cd5
C814 | sha | T5\cl1331_wf_nuplan_142\primary_29a\writer_29d\CLAIMS_HANDOFF_P09_29D.txt | 457cae1609b9a7e88559f88a3c3967c2bf42335e6f3bb79eb352d1478fbde848
C815 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\service_link.py | 054f5e2ba3c6be05e7b665c7a19164ac4962dbcaf46da98ab6f2918f6069fc5b
C816 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\VERSIONS.json | 4bd34c2bff0507e7db8269e95d2fd37143c29796345fc0769465a900887969b8
C817 | sha | T5\cl1331_wf_nuplan_142\pc_parent_1228\parent.py | 0b368a6210c57a495f39d008d0371b388ddfc8a05cebaddaa98c13cadb61bbdd
C818 | sha | T5\cl1331_wf_nuplan_142\pc_parent_1228\REPORT_WF_PARENT_PC_20261228.md | 9ec598bc33369953dca7e44c250b29b06a5a0c4b3be149fd63d782e0a51a5544
C819 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\REPORT_WF_EVIDENCE_LINKS_PC_20261228.md | 2a7b3b1c042d227d0a290ae5e4bcbaa28583711b815db058baa93d422ac968ad
C820 | sha | T5\cl1331_wf_nuplan_142\primary_29a\exercise29.py | 4b8d26888c1dfe0f5e289edc5821a31c4ae059caffcfa21be5cd3528f4545e33
C821 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\pins.tsv | 17790a126b6b19c1130f5c9a1063cf40268b504858b10f87f9b1d06829355019
C822 | sha | T5\cl1330_keyan10\wf\approval22\supplement_pc01\post.py | be57e17ac04a14159acb7268e653cbe0b0663753a2eb3ddb0bde07fcc717d9d7
C823 | sha | T5\cl1330_keyan10\wf\approval22\supplement_pc01\roundtrip_r3.py | 08a2719f05dd2ac7867adcd3517a78f3878faff71e1bec94c32ceb656f46d848
C824 | sha | T5\cl1330_keyan10\wf\approval22\addenda\after_host22.py | 93a594dfb6490ac82a44be362474c541eaf8b3059a9287d4221636ed7d1f472d
C825 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\join_pc.py | 3b8c06247ea918a4b2a39b55e54b4b22c2739f0912bd53708180c83e2c805f38
C826 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\a13_22\chain.py | 1293da6c0de0fe58c0d2ca83460c7365ab99a0b23d39341dd027d7d44c82889f
C827 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\audit22\integration.py | 9cbc8c0b3317ff2ac05420e600ed7383618afd2a6b498b582482c7d176c05311
C828 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\a13_22\host13.py | a82f64752f660d659525c6e183928bc806c8d47fa9e3d33f86238609770c2d38
C829 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\wf\nuplan_apply_pc\p7_pc\p7.py | 5fd547dccac625fa5c3438f5344d56f69feed6237f68becced18f604930d6499
C830 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\audit22\join22.py | 3e40f3ea5bba16c36e2b84372a09f62f7bd69947ccd4d07fe67fed5028379c78
C831 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\audit22\fullpass.py | 35461ddadad1ff9584cd2fac3a78b431abc15e6341e8965402d8a0577ea80b9b
C832 | sha | T5\cl1330_keyan10\wf\approval22\calibration_pc01\flow.py | d7365fccccea4d741cf5b2819d4c31854a0ab9ca359eae989fc3ec3028e00cee
C833 | sha | T5\cl1331_wf_nuplan_142\primary_29a\writer_29d\writer29d_py39.py | e6b345e1fb1efdd564a9cc0429123964cf693f930b5e9031082eae24eefbc300
C834 | sha | T5\cl1331_wf_nuplan_142\primary_29a\writer_29d\budget29d_py39.py | 6d1ecf5474cf1f77145e2670c9839ace08a583064b5101cf7a390f7b2ce6d4fa
C835 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C840 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\host29h.py | 0bf6f698d1a90ae9a98bcbaabf81fba9d3c8b8a84b5b97fbf747204305c82525
C841 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\cases29h.py | 6525a0a5fa91cb68822e094fa8f4979f7a56c60df33fe054ed3109953a61d7bc
C842 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\PROPERTIES.md | cb3b56550ec914cd0bad56388e6ab6283b317a44914f842deab54e1d49b7bd7f
C843 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\records\step0.txt | 934163d3960c154893554f0ef7c32c9b261a13da4b52e44ce04bf7fb818847f6
C844 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\PLAN29H.tsv | b6b03d9ed9fedb5c3186e7c2317dfe660624e64d1ba076bb78bc2cbfe2a5c794
C845 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\records\before.txt | 48b26c8c0b68356746dcad1eb2bc810e2318884edfc77d2516c477ba6d8e5e01
C846 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\records\after.txt | 48b26c8c0b68356746dcad1eb2bc810e2318884edfc77d2516c477ba6d8e5e01
C847 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\records\cases29h.txt | 70e5d38b5f6d3eac41cf67103fa7156daa759df66343628743069d5b30942705
C848 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\delta29h.diff | b9f17cb88ff44e824e06f5499581d94af86d78a6348cba1d79894905bc010c06
C849 | sha | T5\cl1331_wf_nuplan_142\primary_29a\resource_29g\audit29g.py | cce0ca0ab89fd028cbe77edcf72053dc765c5e0528a9ea6068d1fde0db92a4c7
C850 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\records\commands29h.json | d4b3287185ef1cbbdef6daa50141e789a894c9b4b6d5deca474eb953245fefb3
C851 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\audit29h.py | 9aa2fe28118d90d6f8b44dc20d2694ba746bb257525ea9fbf9574395955f161c
C852 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\records\audit29h.txt | c89ac946086d07e08df4f3856e48af87afa7fe74f364ea702b29ce209785c2f9
C853 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 1 | contains "research-core 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
C854 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 2 | contains "research-analysis c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
C856 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\records\revision_02\change.txt | 8871efc6a9c365dee1c6a4a8f983f8eaa57b6a41a7c81a2992a14ffc60c7fbd6
C857 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\HANDOFF_P09_29H.md | cfe7fe850d390f7c16ff07423705e872c8626395bc6ca52f1adf463c4463da22
C858 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\records\gate29h.txt | 465072fbbcc99b4505096086124143d78225ebac457c31034fff85e5d5c0d67a
N01 | nocode | 当前现场授权、主机条件与独立核回未由本机工程验证。候选只供后续联调。
```
