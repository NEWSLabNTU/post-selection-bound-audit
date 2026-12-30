# NDPNet P12 原岗五件控制与事件接入 [C1570][C1571]
Tier 1 - 仅本机备审，未核发 [C1570][C1577]。
Action: none
2026-12-29 15:03 台北。原保管岗可审 C1575 的 compose、verify、install_once。真实受理仍缺独立事件来源与当次外给授权。未取得原域实件、未生成私件、未接站 [C1570][C1575][C1577][C1582]。

## 0 第零步 [C1572][C1573]
相邻回执、填时正文、两技能 07、纪律 v4、派单二十二件和沿用十二件均已核符。原安装仅完成普通软件，旧号已用。首读和当次身份接法不变，未见本次备审理由与原证矛盾 [C13][C27][C1800][C4038][C5800][C6340][C6585][C6640][C6655][C6718][C6754][C6755][C6756][C6757]。

## 1 受理顺序及原口模板 [C1575][C6429]
1. 统筹先确认本次用途、唯一号、原域角色、授权时段、同代净余与实占、环境核身、独立观察和原保护链。原岗核本次名单、首读锁和当前身份，采用 C6756 的 project 和 compare。混存或身份不明不得开。先以独立上限预留，绝不拿旧安装号或本件当令 [C6196][C6250][C6340][C6714][C6754]。
2. 原控制端组装并独立鉴别原控制全文。trust 为原域绝对位置、外给原控制完整摘要和尝试代号。原岗以 C1228 的 render(*trust) 产生签发程序候选，独立复核者核可信原版及同代参数，先给 issuer_pin。C1575 的 compose 再调用原 assemble_private，原保管程序绑定签发摘要与原登记，原 entry 绑定装配后保管摘要。此步骤只能在已获权的原装配环境按原程序完成 [C6360][C6363][C1247][C6283][C1228][C1575]。
3. 两个原软件字节由原保管人提供。C1575 的 originals 只解析已锁原加载器的两个源锁，不导入。独立审核方另据可信原本、同版原程序与同次已核控制复核三件派生字节，签定全部五个相对名到完整摘要、确切长度和批准上限的映射。不得从待验包生成自己的预期值。授权必须同时覆盖配对源版本、原控制及最终装配版本，防止跨次拼接 [C710][C1211][C1247][C1249][C1575]。
4. 受托端核批准原口、单次用途、保护链和独立来源。在原域以 C1575 作 K、C1228 作 C、C6714 作 J。先核三者及依赖的普通程序身份。下列是调用约定，未填入任何实件或授权 [C1570][C1575][C1228][C6714]。
```python
derived = K.compose(C, J, trust=trust, grant_bytes=grant_bytes,
    epoch=epoch, issuer_pin=issuer_pin, grant_cap=grant_cap)
sealed = dict(bill=bill, table=table, loader=loader, derived=derived,
    pair=pair, approval=approval, issuer_pin=issuer_pin, trust=trust,
    grant_bytes=grant_bytes, epoch=epoch, grant_cap=grant_cap, root=root,
    entry=entry, parent_map=parent_map, index=index, unit=unit, extra=extra)
locks, candidate, growth = K.verify(J, **sealed)
# Separate original target. Installation requires a later one-use order and must not run now [C1570][C1228].
entry_pair = K.install_once(C, J, committed_growth=committed_growth, **sealed)
```
5. bill、table、loader 分别为 C1211、C6626、C710 原字节。pair 按原两件文件名映射字节，approval 按 bill 的原相对名映射三元组。root 是原软件新根下 t5 绝对位置，entry 是其下已批子入口与摘要二元组。parent_map 来自已独核的内存父三件。index 沿 C6714 五元行政字段。原岗须在保护中独立确认本次封装、环境、签发可信性、受理时限和唯一占用，不把内存字典当签名。候选不提供传输，也不应分段上传。原域两端须有独立获准的原口和原控制依赖，未证时停止 [C1211][C1214][C1228][C6340][C6429][C6626][C6676][C6714][C1575]。
6. 仅另令核准后在原目标端受保护上下文调用最后一行。已核控制程序须与原 software.py 同层且位于工作者树之外。原 complete_tree 核旧五十五件、父目录与五个空位，排他新增，逐件读回原字节。计数与读回均符才返回入口。不得覆写旧件或在异常后重发。父调用另由原控制以 parent_inproc.enter 接一次，安装函数不启动工作者 [C1214][C1228][C6429][C6676][C1575]。

## 2 开支与独立事件职责 [C6714][C1321]
五件目录均在普通清单内，新增五文件，无需另建这五件的父目录。首装预算按同卷 unit 逐件向上取整，五件批准上限、控制原件上限、三个最多各 65536 字节的观察版本，另加 extra 的字节与节点。沿用单发布者、单读者和串行替换条件。该部分九个节点加外项。extra 须含尚未反映的管理目录及监督、元数据、受托控制、日志和临时增长，按卷合并一次。verify 和 install_once 按尚未反映五件及控制原件的阶段核算，committed_growth 是该阶段原批准上限。若已反映或分卷不得照搬。开支总数仍待实际独立限额和长度 [C6196][C6696][C6714][C1575][C1577]。
独立事件端止于权源。原受托独立观察方须在已批本次进程树内，从真实句柄及调用事件独立取得开闭、失败和子进程覆盖，另持未列件、标签调用、预留、用量变化四项计数来源。先鉴别本代、原请求、实际工作者、时间、序列和范围，再由原观察端以 Projection(grant,pid,authenticate,publish_atomic) 接 push(record,now,final)，保护下同步原子发布。原控制端负责获准位置和不可替换性，工作者的 Issued.snapshot 与 Custody.audit 消费核对。首开前、各开闭核对和尾核均要有及时证据 [C1321][C1323][C1227][C6363][C6429]。
本岗现有普通依据能证明发布和消费接口，未证明独立生产服务、鉴别接口的实际提供者及受保护部署。原工作者自身开柄或资源采样无法补齐四项独立事实。由统筹指定并核准原域独立观察方给上述事实和覆盖承诺，不能自行预填、扩大监听或再模拟其权限。本轮保留该停点 [C1570][C1321][C6363][C6696][C6754]。

## 3 验收、前提及扫描 [C1574][C1576][C1577]
仅验新增部分。自造字节对两源、五件、控制上限与错配共九个单错均按预期拒绝。原加载源码和清单只核普通定义。部署调用顺序及唯一性仅静态核，未调用真实组装或写入，不重测首读或模拟观察权源 [C1574][C1575][C1576][C1577]。
本会话自扫八条本机命令及新增源码。登记逐组列前提、工具和背景，归档及出件在截止后，无站点记录 [C1578][C1579][C1580][C1581][C1582]。

```claims
C1323 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\install_ready\records\check_ob.txt | 584101a43c3352fd1f9f9d87f42339376441f6b659193eb84a798c823aef05f7
C6626 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\PARENT_ONLY.tsv | 48d9d928ee00a8eb78f76ee7865bc8336fe7b6149a370ad0000cb0a9f5e9bea9
C1211 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\preflight\SOFTWARE.tsv | 8fd6955efcbfcf06b48fab843cfd7e573ed0fe2263f9e378ed80937e6eec2790
C710 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n2\load_n2.py | fdd117e91071bbfc735b24e1cab6ecb16c506d70cc242fd9abc74d655bf4edd7
C1214 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\preflight\software.py | cf3cf1619907ab587661d555ebf78f4cf19caec0dd6967811415e30b8ae7bc82
C1570 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_ND_ORIGINAL_KIT_29O.md | f58e97f7b918c26d284e2c517f5d90d2197a2ae2678b2760c67f6f6ced2380b3
C1571 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_ND_ORIGINAL_KIT_29O.txt | 8cba639f3c6c489490ccc0d6640a0d4c99b38e4a9ab7b39a3086861944a6c483
C1572 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\zero_i.ps1 | f3343c4935cc2f4f5fa63506ebf9954c6e53907dc210044d3a5b3e65d1113570
C1573 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\records\zero_i.txt | 58512971eaf86270e9050940716fc15c35b0591df11cf695c06a3a94d4c457b7
C1574 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\PLAN_I.txt | 11b35679d4e7dde406c5e152e9da748303764367b72cf939defb10ceafde02c9
C1575 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\kit_o.py | d65a97df04196056bb3844cec3ce5f270d177ed36d3daed07adc717d1ded746b
C1576 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\check_i.py | 093361790f64f3ed5c892f1dd618fad02257b711d82cb5216c804325d420ba38
C1577 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\records\check_i.txt | 148429c34cab8171c0928985344997a10eb6e723e81fb494425340b9b3122812
C1578 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\records\prefix.json | c1bd707debd8b9b9af93340c972751a2c3e22f743b0162dfa38bdadca753026f
C1579 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\records\kit_cmd.jsonl | 8ca843e6d720a953e64564e9f4e7d2d4ab83b41b903b0b8890fe0e809ab1caaa
C1580 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\records\register.txt | ebf075e36f4159be94314b85df3722c4f198613a5327fde31298e479ca3e8027
C1581 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\scan_i.py | ca88440e0230a360267b88f5a01f37d096b13bb9d5e1f4523f9ddf8fdf78cdc5
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C5800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary_29n.json | 4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b
C6196 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_BUDGET_29N.md | 60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945
C6250 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\REQUEST_NDP_BATCH_29N.json | 3db4d3e369672f315718adff067c7be4e26fe4baeef24a0e9a051656d395b494
C6340 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_AUDIT_29O.md | a50a4ce6db4d5acfd6ac6085fae9cdbdc2e576f13bd6addf68499d784da97c13
C6360 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\HANDOFF_KEEPER_29O.md | 893c31cbed8e9934215d724bd56f25b922a41584814485bb4ea260e0fcb91794
C6363 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\keeper_n.py | a6db6c096278135490d5f0cc44ba473e92680b0c5163aa355442c65d0d79b626
C6429 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\preflight\WIRE.txt | c91c6b46e02d1958c8a5b73a25426dddbcf7e2c4f54b34bde9c54d886aaaf380
C6585 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ND_SW_ONCE_29O_r2.md | c063aa54e8c367821309e4097d33a471cb2ead1145799b8bd13d714f6c33476b
C6640 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_PRIVATE_CONTROL_READY_29O.md | 2671b80d67d47afe6bd5e5c4cb4b59d8f718ad99d54d5a11cdb08cdd67cdb283
C6655 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\RECEIPT_ND_SW01.md | b83e69d7d716681d54b239f34e63b7cfcc23261a8ee7e7274bb9657df94d2c6a
C6676 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\parent_inproc.py | f40ee86a8363daf6f8d7d79afeba238dc5effb6869d71f5d520026fe7b41381d
C6696 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\HANDOFF_ND_READY2.md | 0983a3ae023033d7871246f6ca70226d66064eac10b703b57389f602a29eb412
C6714 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\join2.py | 4ae07b274eb1a494d1c9c63a1f58a02af0ccbad4f95d980d9fb23e3ebeae4a6b
C6718 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_HANDOFF_BOUNDARIES_29O.md | 5bef7d1a67c87373914260620fb59132351e6210bf59893e08918cf9666f1d23
C6754 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\landing_o\HANDOFF_FIRST_USE.md | 8a296ebc388a60bb3a8741d545592869c8a88edbd68df4a9d8d2cd77c8c1f0db
C6755 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\landing_o\CLAIMS_HANDOFF_FIRST_USE.txt | 6e15adbf405472cac89233bb43607c4e283f321d85e1fb7e1b70a13c5abd5a4e
C6756 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\landing_o\first_use.py | f48a49d26ff641c05a88c7fa40639ce6952bb8d57ac0283e82d6ecbaf848df93
C6757 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\landing_o\records\check_l.txt | 22ec146943e6b3c97d23fc87df82d043aa8de3b53ba6fbeb3bf177cc1f27b6a3
C1247 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\assemble.py | 3de7dee16c38a32422068051385da8714239ddebf6a670e097f3ade31feeb346
C1248 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\CHECKLIST.tsv | ab0b8bcf227f906cdf14cded327aaa90ebf6e801ebbe4e5345ad20388c344cc0
C1249 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ISSUER_INTERFACE.json | 00f638888cf9d24f8876aa2fb6dcd7acf8b4a4170276ba65651eeaf82e3f5121
C1227 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\preflight\issuer_candidate.py | 4b219499e111cf62e043918208f0f68441683cef0d4bf4a33d503b6a8e2f1d23
C1228 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\preflight\control.py | ba79cda570e753407b66a2b352103355eb7e8ca3a9953aa4a2bb3a39125c25f2
C6283 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\owner_bridge.py | 737f3125ec8f109309ae7c8f16d1983f993b027c8af0d056ddaa6d50bfd93c9a
C1321 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\install_ready\observer.py | 68a366336a44d47c74c0bed6ad95b591e508f6bee6ff93488256895945655d7b
C1582 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\records\scan_i.txt | 44653eadd94ead334e2dfbed9cd0847563579eb8282ea76a9cc66efb663ddbb4
```
