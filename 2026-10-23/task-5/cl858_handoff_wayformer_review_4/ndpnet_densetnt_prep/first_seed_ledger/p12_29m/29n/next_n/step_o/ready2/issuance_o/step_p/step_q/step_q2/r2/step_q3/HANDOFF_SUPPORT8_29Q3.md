# NDPNet support8 受托安装候选及原岗接法 29Q3 [C7600]
Tier 1 - 本机先交普通软件备审，未执行现场操作 [C7600][C7611]。
Action: none
2026-12-29 22:49 台北。可交统筹核发的是八件与受托外层这一笔。没有取实物、发令、占号或安装。真实分配和执规增量由原方另交 [C7600][C7601][C7611][C7626]。

## 0 第零步与独享 [C7617][C7618]
派发与相邻回执、填时摘要、第七版两技能及两岗前件核符，未见与本机备审相抵的原证。原五十五件安装已成功、首笔原号已用并交还。旧命令、旧日志和旧号不复用 [C7600][C7635][C7012][C7013][C7014][C7015][C7560][C7561][C7563][C7564][C1504][C7542][C7543][C7545][C7546]。
原同账户保管人沿专属审计办法，按原持柄核父链和实例，在原支持区排他新备本号独享目录与原程序同字节实例、请求、绑定和空日志。原绑定、新旧身份、独享权限、稳定性、请求及包装器字节核符，检查时日志为空，检查后释放持柄。后续另令时重持复核。完整日志只留原域 [C7296][C7297][C6425][C1229][C3895][C7610][C7611]。

## 1 可核发的唯一单笔 [C7601][C7602][C7603]
- 建议索引 NDPNet / support8 / ND29Q3-SW01 / ND29Q3-local / 1，统筹总索引及原岗独立底单共同绑定。只限 241、180 秒，起止用统筹给定的十进制 Unix 秒、左闭右开。正式单应有唯一运行标志及以下机读行，替换起秒与止秒。相邻 v6 回执及外给两摘要、无冲突、未撤回、同代分配及实际交口须在临发独核 [C7602][C7603][C7296][C7600]。
```text
NDP_INSTALL_ONCE | ND29Q3-SW01 | ND29Q3-local | 1 | 241 | 180 | 起秒 | 止秒 | [C7601] | [C7602]
```
- 本交接为文证，引用均按文件摘要登记。正式运行单将 C7601 登记为 sha，C7602 登记为 exec。两行使用本稿各自同一 T5 相对路径及全摘要。新令及相邻回执置于原统筹目录，文件主名限英文数字、下划线或连字符。真实写址及执行访问仅按新令及受托端获批清单，旧令未覆盖本次 [C7602][C7603][C7563][C7296]。
- 原受托新 PowerShell 先按外给原签核 C7602、C7603、C1229 与当班实际权限。下式仅为另令调用，jobDir 指本稿目录，三个参数为正式单文件名、填时全文摘要和回执摘要 [C7602][C7603][C1229]。
```powershell
. (Join-Path $jobDir 'dispatch3.ps1')
Invoke-NdSupport8 -OrderName $name -OrderSha $sha -ReceiptSha $ack -Issue
```
- 原包装器调用固定为本号私有实例，解释器隔离且禁止字节码，目标 10.4.42.241，仅用 --script 交 support_only.sh 及 --timeout 180。实发前独占并排他消费，异常不重发。完整核原请求、唯一目录、索引和元数据、双流摘要、空错、内外零退和 SUPPORT_READ_BACK 九名逐件摘要、总字节及时间。普通域不得接收完整私有日志 [C7602][C7603][C7604][C3895][C7296]。

## 2 位置、原版和增量 [C7548][C7605]
- 仅新增 /home/thsxw/P12_ND_29O01/support_q3 及其 parent 子目录。前者放 outer.py，后者平放下列八件。原 t5 工作者树及父三件不动。站端先查设备帮助，沿原解释器、身份、目录、禁转储、单线程、无 GPU 和容量核定，排他落位且逐件核回。无五件写入或运行命令 [C7601][C7605][C7608][C6458][C6462][C5110][C1211]。
- 八件为 parent_inproc.py、parent_q.py、client_q.py、events_p.py、join2.py、control_q2.py、kit_o.py 和 live_q2.py。确切原版与全摘要见 PARENT_Q2.tsv 及 READBACK.json。第九件为原核过的 outer.py，内含软件助手。独立加载器 deploy_q2.py 以核定字节在内存装入，不增加第十个常驻文件 [C7548][C7604][C7411][C7606][C5114][C5113][C6676][C7268][C7269][C4708][C6714][C7309][C1575]。
- 原请求 88913 字节。八件 79263 字节加外层 20032 字节合计 99295 字节，按 4096 粒度并加两目录各两个块的示例需 135168 字节及 11 节点。真实粒度重算，另计日志、失败留存、元数据和保护开销。加载器 4612 字节在内存，不能把整树额度或临时预留当已测实余 [C7609][C7548][C7605][C7547][C4620]。

## 3 后两段的受控入口 [C7605][C7544][C7547]
- 正式接法在旧原岗调用单上接 phase.py，八件实装回执经外部独核后才可作为 readback_map。按原受托端独核的版本在新进程加载 phase.py，令 F 指该模块，z_bytes 为 C7606 的原字节。安装进程和干净父进程互斥。以下调用各自须另令，不在本轮请求中 [C7605][C7606][C7544][C7261][C7547]。
```python
entry_pair = F.private(z_bytes=z_bytes, readback_map=readback_map, sealed=sealed,
    committed_growth=gross, approved_fields=approved_fields, approved_index=index, approved_trust=trust)
```
- 私域五件需等科研十一的入口前执规增量，受影响派生字节重新独核后才可定版。原两源长度由独立原件提供，旧三件派生构造只作基线，不代本代批准。真实分配、原命令确认与撤回核对由统筹及原岗同代办理。无实件时不造签收 [C7600][C7405][C7406][C7307][C7308][C7310][C1606][C710][C7544]。
- 九角色原依据。native、cache、features 各取独立原引用的 roster、cache_sha、features_sha。三颗各取原清单与对应流的配对锁、长度、来源核回。每件需当前路径与独立身份、摘要、同代整体无标签证明。三颗清单还需各自 source 对应 FACTS.tsv、receipt 和 readback 的内嵌锁和隔离证明。现有清单列的是开前要求，未证本次全覆盖，未读业务件 [C1248][C6756][C7618]。
- 实装后由独立干净父接下式，installed_pair 来自独核实装回执，approved_pair 来自当次批准。沿科研十一的 start 十八参，替代手工另调监督。独立 append 与 account 待第二项，不能以常数或工作者自报补入。唯一真实等待及全树用量后核保持 [C7605][C7547][C5113][C5114][C7600]。
```python
receipt = F.clean(z_bytes=z_bytes, readback_map=readback_map,
    installed_pair=installed_pair, approved_pair=approved_pair,
    attempt=attempt, bill=bill, table=table, parent_map=parent_map, index=index,
    approved_fields=approved_fields, g=g, witness=witness, terms=terms, trust=trust,
    grant_bytes=grant_bytes, grant_cap=grant_cap, append=append, account=account)
```

## 4 验收、工具问题及前提 [C7607][C7612]
- 原计划及摘要已先定。检查本机造目录落位及逐件读回，单改软件、目录已占和回执错均拒，十八形参相符，原包装器静态规则核过。专属支持区核备及单改请求锁反例通过。另核入口语法和离线绑定，单改请求摘要或返回流拒绝。未运行实发入口、Linux 安装或正式监督 [C7607][C7608][C7609][C7610][C7611][C7612][C7613][C7614][C7615][C7616]。
- 自用列名解析首遇 exec 引用取空，先留报错与原值诊断，另稿仅增识该类型，保留全摘要检查，一次改正。另一处附带列名误取不带分隔符的普通观察行，保留输出未重作。两者均没有打开受限研究件或发生权限拒绝 [C7619][C7620][C7621][C7622][C7623][C7624][C7625]。
- 本段 Codex 原始命令三十一条及退出、前提与背景归属、后续封底手列和原扫描见附。新建仅本岗候选目录及已批专属备审区，无远端命令 [C7626][C7627][C7628][C7629][C7630][C7631][C7632][C7633][C7634][C7650]。

```claims
C7600 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_ASSEMBLY_29Q.md | dc1a3ca99df1510bb4f46e10c0ae3f44efb33641c4209ec1e770deaec375e2ee
C7601 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\support_only.sh | 1d131d439c1d6ff8cbab8120d9e288870998c178d0943c27d8d3ecf00c79d59c
C7602 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\dispatch3.ps1 | 401ecb1f8f086271b933dd11d5452a2b6bcda1098216a31b4f5b4c0d28255ab3
C7603 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\support_bind.py | d405e04d236f620754ef6a8a545c3f109189e5ddb6ae578361d974c2d1d26336
C7604 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\READBACK.json | d562a78a8cac0d02fd61950df510399ca9f55f0a9d2f0e863ab331e37995eb53
C7605 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\phase.py | df542e45da8c18898dfd314c7f72ed2c6fe30e4d7dc5731a5a56aaa9ce79775b
C7606 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\deploy_q2.py | f9a7216a09117e83c674f706e80a7a23afb2ecabbec402051b0e1d27cde3298b
C7607 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\PLAN3.txt | c570541a43d6b92900c68cd327e4195c5150874414fdeb56b8f94128051e5230
C7608 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\make3.py | 575bbb6c22730aa01a8cd560201e06adb403a1011702893d314b789162439012
C7609 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\records\make3.txt | b58fdb2b57e91761352db9eb97425ef2e1def2f769c18e32f6660dd896468d5e
C7610 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\stage3.ps1 | dff7ecb28cda2534a42c041bdf37923ec45d853c80b1f0c028e747b9e308bda4
C7611 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\records\stage3.txt | 63bedf458ded70ba5bf13f9c470b28b50a1aef41211a0f76e99b81f13a425a0b
C7612 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\PLAN_ISSUE.txt | 5a376dd6ce96eea1e7ead07bd54889a4c2a50313509fbc3033f568b7e79a59b6
C7613 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\check_issue.py | 03beacf68e1f893648426685c2d18284f3d3bcb035ccbf6be0339863ca2543b6
C7614 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\records\check_issue.txt | a5a9fae887678f043c926dd7b866c1feb679d6657f596d66ca28126bf5101f82
C7615 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\parse.ps1 | 9e38bd0cde13603b864bd7dbe9b33e08b2a72ba71807b924bf5310a2d6ea37a2
C7616 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\records\parse.txt | 8f98dd93211959208f3e10ab90ab36d0510f7d220a3e1eb19ccf5b7732e28765
C7617 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\zero3.py | 8e94916a734969dc25926543cdaccd554d2aba31c32947cc078b7e53b47ac563
C7618 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\records\zero3.txt | a03215c21b88226c71029b59e866561915fa2c2a52274ab5edd157816b9653fe
C7619 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\records\first.txt | 3a56d3c11b062f5a25cb4edf9de5480a3efa1bf3c2bcc1a66eda3126eba97daf
C7620 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\records\diagnosis.txt | 2754ace7a12b45146105a88be194f799b54ec44d6efe583a4cc9ee4f9a7c0424
C7621 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\records\lookup0.ps1 | 1b6bebc57079457c1ecebc4da9e38483a7ea8e63037c58ad1da3250a4a5139ba
C7622 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\lookup_r2\cause.diff | 4a1913676555163ae628bc29e905d1377770641247034fac6a73d6a867a44f0f
C7623 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\lookup_r2\lookup1.ps1 | a6eeab0c53c5addd9b0aa7a13390895b7cc1595d083b501e8d8f7398595e8fe7
C7624 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\records\lookup1.txt | 531872b853e05f8cec967910a36fc2983c3786671bacc265f66946040c198fce
C7625 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\records\extra.txt | bffdb985d719ccb3ddb74c838a1556a7f6cd118d01f8025b6652c6f784589843
C7626 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\records\register.txt | e5c0db5ed5f56025d528d4022ba6dc0dde85203c422477394c1f9dec33bdd212
C7627 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\audit3.py | 88d696b29f4ed0868350695edf5530fad118abebf04291aba7600127a621d3cd
C7628 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\records\cmd0.jsonl | ed461649b1d1c2bb70aeb409e0819bc55e4a09e560ffcfe3365618cff7e187c4
C7629 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\records\cmd1.jsonl | 9d0cde54a2d3547a2d9c98808cccc333ee663506b4e599953c825a6d6c73077b
C7630 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\records\cmd2.jsonl | d64db81d6d8065efd95e1e8168c05fa556aefecbf6f28094825f29facb8b576f
C7631 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\records\cmd3.jsonl | 98a0c9e8597e920c937241e72cc024adfb40d6b92eb2d70a9da1de3670282d40
C7632 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\records\cmd4.jsonl | 676743624dc476c8d0bf67d342419df55c6eb2d1d4b94d4195803567a58c4d0b
C7633 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\records\cmd5.jsonl | 949bede3418e972d45249ef9f9517430c03cc8e9c746b6de2583ad11e66d1ecd
C7634 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\records\cmd6.jsonl | 7ea9ea8758e11b70ff9a55f483f75582f7e5274cd1352a3b463bfa8b1c3a471f
C7635 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_ASSEMBLY_29Q.txt | e99287d880c67f0daf88fd670ed5f37889dd53e40a9150ad737822e189188af9
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7015 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C7560 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\RECEIPT_ND_SW01.md | b83e69d7d716681d54b239f34e63b7cfcc23261a8ee7e7274bb9657df94d2c6a
C7561 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\CLAIMS_RECEIPT_ND_SW01.txt | 968a26abc2777fa84ef312422aa2e1337f587e767e6c7243726c424237c84b70
C7563 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ND_SW_ONCE_29O_r2.md | c063aa54e8c367821309e4097d33a471cb2ead1145799b8bd13d714f6c33476b
C7564 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ND_SW_ONCE_29O_r2.txt | 3979829913416e8fa3350ba1109d3040ecf047219ebdfc3229314a27576e8456
C7296 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_AUDIT_29O.md | a50a4ce6db4d5acfd6ac6085fae9cdbdc2e576f13bd6addf68499d784da97c13
C7297 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_AUDIT_29O.txt | 51ea966ba9ade49caf17ea45ff9b575d5aa2e80dec7b607bcddaf11b9723524a
C7542 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\HANDOFF_ND_JOINT_R2.md | fab7ccba2516a2cf6439b954181b8c215a1a49dd97d2e4ebf76e956f54d47544
C7543 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\CLAIMS_HANDOFF_ND_JOINT_R2.txt | 05860b9a539ac03be1747a705a2b5ee85ece216bc6453aab0cccd027eeac081f
C7544 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\CALL_R2.txt | 2617a6fc4c0225db5944cca096322700cbd79941bde5c6d11bbd325869a92a11
C7545 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\HANDOFF_LIVE_Q2.md | ca21d1bd6cb04147fe500f03ca8f5b20d944da75040fb66d42319dc28ab954e4
C7546 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\CLAIMS_HANDOFF_LIVE_Q2.txt | d849f9866e46bba27fb3167311a4f52aa6f0bc2bc6d61c7a58246173374b758f
C7547 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\CALL_LIVE_Q2.txt | 7018cd9df943d73d28cb7a8c0bf1b724cb5822e1430f05d299511d3eb6aa2a80
C7548 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\PARENT_Q2.tsv | abacdb54fb3ff0a92258cdd66b4b8a15d7e74a82a4d87eee0f7c9d3b34ca65cc
C3895 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C6425 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\preflight\HANDOFF_NDP_PREFLIGHT_29O.md | 7843a6dcd5cacbada595492b8ea180206c62ca3226816b88009df8c80e00cd71
C6462 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\install_ready\compose.py | 99539387894477935f8f528426e8dc34c42a16eab36fc5590e92a451cdbc953e
C1229 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\preflight\hold.ps1 | 86af900254369e16782c251ab5a24c9e625129f81040656ff477fe22d5a717ce
C1248 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\CHECKLIST.tsv | ab0b8bcf227f906cdf14cded327aaa90ebf6e801ebbe4e5345ad20388c344cc0
C1504 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\nd29o_sw01_admin.txt | 3fd33bd137ae081d84776f48899aceea430de8a5fc3e4edb600399a0e09846da
C7405 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\issuer_joint.py | 8069264860287563a34355ce77b5b9c7afd091ea74d4e4522416705e27ee5be6
C7406 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\control_joint.py | c184e9dcff045a6000564af3f680a1ff106ac155ab1f28de978d308b0b01811e
C7411 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\outer.py | 1728793e5e766df2b39c1456cfca0354e596de6cfac8ac884e2735696f932f69
C7310 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\owner_q2.py | ea9f60f072babc3b45e5dd961d42da99254e52adae4dcf90bed950833fab83b3
C7307 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\keeper_n.py | 8bd766168178f5148efdc76f057d22480bb7311378e8b0251b480cf5c6f62e5a
C7308 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\assemble.py | 2e4282cff7add8cebe8dde02bbe8e0ffe4bd31c099d0c928a985e942773ad5f1
C7261 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\CALL_Q2.txt | 61add995ce8d302a3cf10a6ed602576fe3fbcd3104a5702a9c52d09963bdfe23
C6756 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\landing_o\first_use.py | f48a49d26ff641c05a88c7fa40639ce6952bb8d57ac0283e82d6ecbaf848df93
C1606 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\owner_p.py | 09170a423a17b16e11e3c6c8c8cc8c81d3c489299069e99b96e8f6d32564c00a
C710 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n2\load_n2.py | fdd117e91071bbfc735b24e1cab6ecb16c506d70cc242fd9abc74d655bf4edd7
C4620 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\reserve_o.py | d04b4fddff03aaf9127b42379cfff1c5306652e894babef2c782f9c3459fa328
C5110 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\PARENT_ONLY.tsv | 48d9d928ee00a8eb78f76ee7865bc8336fe7b6149a370ad0000cb0a9f5e9bea9
C5113 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\live_q2.py | 17b5657b388918d3d9d094a124554562bd2e9b19ce89de11b9fd227d2b9a5d71
C5114 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\deploy_q2.py | f9a7216a09117e83c674f706e80a7a23afb2ecabbec402051b0e1d27cde3298b
C1211 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\preflight\SOFTWARE.tsv | 8fd6955efcbfcf06b48fab843cfd7e573ed0fe2263f9e378ed80937e6eec2790
C1575 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\kit_o.py | d65a97df04196056bb3844cec3ce5f270d177ed36d3daed07adc717d1ded746b
C6714 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\join2.py | 4ae07b274eb1a494d1c9c63a1f58a02af0ccbad4f95d980d9fb23e3ebeae4a6b
C7268 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\client_q.py | 288dac210246e2b732e786e56125450aefe7d8423339b9d03e9585b0c11e6319
C7269 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\parent_q.py | 09cd6f4d1bc0804125740bf679606768929c5b8cd10cabf54c45eed061d85a30
C7309 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\control_q2.py | 2a2cc2c465fe7665f6ec92e96f8c069835bd7990944785043f30eea0029160ef
C4708 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\events_p.py | bed6d2311e55574d3f479ee60d3db606ed2e9c782f031791e8dbbed1701b4a46
C6676 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\parent_inproc.py | f40ee86a8363daf6f8d7d79afeba238dc5effb6869d71f5d520026fe7b41381d
C6458 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\install_ready\remote.py.in | fd69fd2d4b5ad9a9acd3ce9f59ac352a03f2faf8afdc7814f9a5b8626b8c4409
C7650 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\records\audit3.txt | 51e783967e88ac592ae9aef4daabf93b0abbc3bae3d5915b7744e5db0aac41b7
```
