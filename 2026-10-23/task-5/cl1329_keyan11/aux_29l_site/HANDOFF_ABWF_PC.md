# 29L　AutoBot 与 Wayformer 分格接收准备 [C5160][C3904][C3917]

Tier 1 - 错用其他格凭据会误收。只在本机备好逐格绑定与核收，保留人工原证，不占任何新号。现场仍须逐格独立工程令 [C3800][C5160][C3901][C3920]。
Action: none

**首发缺口。** 两格均须以本岗收到的正式点名源码、单格请求、填后交接和相邻回执为准。当前只交独立装配器和验收，未查两岗目录或草稿，未认定其包的完成情况。任一格材料先到即可核该格的实际输入范围、行政回码和时限，再绑定本机收件器，把确切命令、请求和收件器字节交统筹核当次环境、时段及独立执行令。另一格、历史签收或主线完成均不作前件 [C5160][C5114][C3904][C3917][C3920][C3921]。

## P1　第零步与原凭据 [C3900][C3901][C3902][C3903]

派单与相邻回执两件实算相符，末行和填后登记均符。按第 07 版两技能和 v4。原凭据脚本复核三十三件本机依据，包括六对文证、六个既有结束记录及两格原内存接点，逐一核对原绑定。ND01 第 12808 号行政终收已证，认领、请求登记、收件程序与原口对应。原号不复用，未重看 SSH 日志、读取原域回执或取回排序轴 [C27][C1800][C5160][C5161][C3791][C3792][C3793][C3784][C3785][C3903][C3920]。

负责人已同意分格独立，原接点允许分格，原首件只证明同域保管，不能证明另两格已接轴或具备新实发权。并行不改变同批和限列要求。准读原据未见与这些理由相反的观察。保留旧停点 [C3800][C5114][C5160][C3725][C3726][C3791][C3903]。

## P2　各格接点和核收要求 [C3709][C3711][C3712][C3904][C5414]

AutoBot 取 request_ab29l.py，核既存臂、校准、S 原动作行、N6 代理、资格和合法替换数。A26 单独要求旧四格掩码，或同版同集且能绑定原序、资格、层与计数的依据，缺则只留该项。Wayformer 取 request_wf29l.py，核 b7 键、长度、臂列、校准、两代理和合法替换数，不碰速度。两格均须核 A25 对 N6 和 A27 的可证范围。出手位缺时仅交可证增量，H 只取同次已有列，缺列报缺，禁止开新流或补算 [C5160][C3709][C3711][C3712][C3725][C3726]。

接轴只在同域采用已存凭据。各格以本格互异键集按原码点顺序恢复，验完整整数置换和整轴承诺，再独核本格三颗门和原抽。不可把本格遍历顺序或三格交集当原序。PC 不需要键、置换、标签、研究值或受限指纹。此处只指明检查位置，现场未验 [C5411][C5446][C5447][C3791][C5160][C3903]。

最小装配调用为 `bind_abwf_l.bind(cell, order, timeout, template=template, path=path, request=request, pin=pin, handoff=handoff, handoff_pin=handoff_pin, receipt=receipt, receipt_pin=receipt_pin)`。模板为本目录 receive_nd_v2.py 原字节，其他内容均为到件后逐名核定的单格原字节，path 用 T5 相对请求路径。三个摘要分别来自点名请求、填后交接及相邻回执。该函数无文件读取或网络行为，只返候选源字节，放置基准为本目录，不依赖另一格 [C3904][C3905][C3915][C3917][C5414]。

当前适用条件为 AB 或 WF、本格 AUX29L 前缀和两位尾号、原岗 aux_29l_envelope 下具名壳、原 241 包装器、正整数时限和订单加 STORED 的单行协议。人工号及示例时限不作真实约定。绑定只核签收来源及字节，不能代核实际工作体、原域权限或真实时限。若对方已交等效收件器，先比对应关系，不叠加第二层收件。接收前独核请求、命令、执行令、独占时窗及未占位置。收件后要求同号请求、元记录、固定成功行、空错误流、真实退出零、独占回读均一致。认领与行政回执按本格订单分别命名。不明则保留首证停报 [C5160][C5414][C3895][C3904][C3917][C3791]。

## P3　验收计划与 E 项 [C3905][C3906][C3907][C3908][C3909][C3917]

原计划及回执已在首验前固定。两格原统计与原轴验收沿用。首次本机验收器在 AutoBot 叶名比较处退出一，输出 records/verify_abwf_l.txt。只读诊断 records/raw_abwf_leaf.txt 表明原计划第十六行比较叶名，而原验收器抽出带 records/ 的整段字符串。核收程序实际保留原目录。属于验收工具自身字段解析，未判断现场或任何研究量 [C3906][C3907][C3908][C3909][C3910][C3911][C5414][C5420][C5438][C3719][C3720]。

处置先记 leaf/WHY_LEAF.md。另目录仅修脚本根目录并在提取叶名时去掉固定 records/ 前缀。records/leaf/parser.diff 是逐行差异，生成记录 records/make_leaf_l.txt 证可逆。原计划、预期、输入、装配程序和比较项不改。原检查脚本为 C3905，替代脚本为 C3915，路径与各自先定摘要见末表。只复核一次，输出 records/leaf/verify_leaf_l.txt，退出零 [C1800][C3904][C3905][C3906][C3912][C3913][C3914][C3915][C3916][C3917]。

两份虚构候选各自核原口、请求、独占名、单次调用、时限、旧名排除与本格行政行，四个叶名互异。每格十一项反例命中，共二十二项，包括串格与旧号回码。只在内存核候选的静态入口与接收解析，未调实际入口、远端或文件收件。未对两岗尚未点名的包作通过声明 [C3904][C3906][C3915][C3917][C3920]。

## P4　前提底单与命令扫描 [C3479][C3918][C3919][C3920][C3921]

本会话本轮至取页截点，原样附 records/session_abwf_l.json、records/audit_abwf_l.txt、records/premises_abwf_l.tsv。单页二十四条命令和八项新增，唯一非零为上述首次解析错误，无未匹配文件名，无破坏或远程命令命中。六十一行底单按前提节号、背景、工具分列。无本次服务器命令、SSH 记录或现场读数。没有点名应到而未见的本机凭据。待正式点名的两份包未作存在性推断 [C3918][C3919][C3920][C3921][C3909]。

手补扫描未覆盖的嵌套行为。既有文证工具按其绑定读取文件，人工候选仅在进程内生成，差异脚本独占新增另版验收器及差异。采集截点后包括取页器后摘要、采集文件、扫描及底单、本文和相邻回执、records/gate_end_abwf.txt。未逐一记录运行库内部与会话内存编辑，不读其他会话 [C3295][C3296][C3479][C3749][C3913][C3914][C3915][C3916][C3920][C3921]。

SUPERSEDED-OK ssh_log.py 仅核原口代码和固定摘要，本轮未调用 [C3895][C3903][C3917]。

```claims
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C3295 | sha | T5\cl958_reviewer_tools_v6\r3\commit_gate.py | 784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb
C3296 | sha | T5\cl958_reviewer_tools_v6\r3\review_rules.py | 1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505
C3479 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\pages_j.js | ce062d64553d196601fd1d8e482a0edc04ab4e174a18e28f71d366787d8c791d
C3709 | sha | T5\cl1329_keyan11\aux_29l\entry29l.py | fbbb897f5dd741dbe5716b3ae1bfd7f833d9787ec6a1371b3072a0c163bbc55a
C3711 | sha | T5\cl1329_keyan11\aux_29l\request_ab29l.py | 194efd0c9f8c2554965f050ef23a3fa7b855c278a5b39b83064fbee99382a597
C3712 | sha | T5\cl1329_keyan11\aux_29l\request_wf29l.py | 1353dd9e7b2d0c6fdc11f3a201837e35fdb71fcaf16908b348d1085018e332ce
C3719 | sha | T5\cl1329_keyan11\aux_29l\records\verify_ab_l.txt | fd38b30f44a969a5bfa44c7f7f68c7e5945c907905197cff45f9048b16fad0f7
C3720 | sha | T5\cl1329_keyan11\aux_29l\records\verify_wf_l.txt | b06fc96071cb306a67820cefb78438ab0b70eb0021200488ded0a3947f282047
C3725 | sha | T5\cl1329_keyan11\aux_29l\HANDOFF_AUX_29L.md | c1292364f0785df010202dbb9020ab2b2493ced033ed74c9f234f32a01195cbd
C3726 | sha | T5\cl1329_keyan11\aux_29l\CLAIMS_HANDOFF_AUX_29L.txt | 701ddb8f9a5e09a2a745e4e4c368ecc947928c30c7cd2172d29586fc5060bde0
C3749 | sha | T5\cl1329_keyan11\aux_29l_site\gate_site.py | 43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569
C3784 | sha | T5\cl1329_keyan11\aux_29l_site\records\claimed_nd_site.json | 48eb2670f416dde87b5aeefe4f985c771d786d94ca88dcc18ae3478ba97771b9
C3785 | sha | T5\cl1329_keyan11\aux_29l_site\records\admin_nd_site.json | 40d11ed4862c6221f5a7aa641f00ac65d98bcd70e390d8806d209ee80f34480c
C3791 | sha | T5\cl1329_keyan11\aux_29l_site\records\HANDOFF_ND01.md | 1f8107ecc3b963399d1abdc319ce4eb4d8e6db0e67a46c28e186e357b443e96d
C3792 | sha | T5\cl1329_keyan11\aux_29l_site\records\CLAIMS_HANDOFF_ND01.txt | 3392b579dd096a50c6cc60a591fbc7ac1ca4c38794a65e27835b6424d3fbec10
C3793 | sha | T5\cl1329_keyan11\aux_29l_site\records\gate_end_nd01.txt | 154e5bbbb0cd7aff04861d26ad58273e5e55b701bab9c9de0e8c1b5794c2bacb
C3800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_main_29.json | 6385031bacec1b8a57184a80a35c35d97a4648e54133567a4d48833d3f4e6c20
C3895 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C3900 | sha | T5\cl1329_keyan11\aux_29l_site\zero_abwf_l.py | f4f3a80862fff7c728b09d7066d128adbc55d7d3ea905d7499041095a8af7ade
C3901 | sha | T5\cl1329_keyan11\aux_29l_site\records\zero_abwf_l.txt | 53715beabf2e9bedf1f396077fbe816dc5ddcb36016a3c4bc7e1b8f4d47f2ae6
C3902 | sha | T5\cl1329_keyan11\aux_29l_site\credentials_l.py | 72f078decbf6cf6369a880b27475b8e1ea37717369a8be5e22251daf70dba7c5
C3903 | sha | T5\cl1329_keyan11\aux_29l_site\records\credentials_l.txt | 355f4a9f08792d7f69b86e29cad4bc095c3774697168c37a7d3bb3e7851cf818
C3904 | sha | T5\cl1329_keyan11\aux_29l_site\bind_abwf_l.py | ae370bc55c267a6de277f73e2d237b0273152fd7230a96ef8b479ca6e1ed4950
C3905 | sha | T5\cl1329_keyan11\aux_29l_site\verify_abwf_l.py | 799492d77e19f7ae3ef0e6d0a55134025610d13c47194042482357007759745b
C3906 | sha | T5\cl1329_keyan11\aux_29l_site\PLAN_ABWF_PC.md | 232da984b992628cd2211ad64dfde16eab2543f53756649cf0c8e2c1196fca4a
C3907 | sha | T5\cl1329_keyan11\aux_29l_site\CLAIMS_PLAN_ABWF_PC.txt | 8c82a7a3390ca41d7b93fa3d5cfbad8e598ec70996a5de314779c48c0e40e8d8
C3908 | sha | T5\cl1329_keyan11\aux_29l_site\records\gate_plan_abwf.txt | a999d66f12f3e1d1f8cf6877bbf62bbf01e63e49406cc7097aa53178d7e1eaa4
C3909 | sha | T5\cl1329_keyan11\aux_29l_site\records\verify_abwf_l.txt | 2dfb2d4a04136becb91361bcbf7680e6b4dbd51f6fde6367e643584537fefe52
C3910 | sha | T5\cl1329_keyan11\aux_29l_site\raw_abwf_leaf.py | 620f0a9ed34ce5160a510ff9378f66554cd7b4ea4a1d73d62edaee10db02d887
C3911 | sha | T5\cl1329_keyan11\aux_29l_site\records\raw_abwf_leaf.txt | 72ec3b429ad74deed45100845568209239da15fd1e508db9f4a4437a8a8da75e
C3912 | sha | T5\cl1329_keyan11\aux_29l_site\leaf\WHY_LEAF.md | aec1a04469d515840cefdfc588cc9b57398eae49261f3dd7623af7a09abf870b
C3913 | sha | T5\cl1329_keyan11\aux_29l_site\make_leaf_l.py | d377152b1cb38f6d6d88b7629f297113658203eb9afc9f37f516c8cee6667cb0
C3914 | sha | T5\cl1329_keyan11\aux_29l_site\records\make_leaf_l.txt | 01564bcfab1e9b48fd53b37217f1c6db15694a71295ee77899362a4c7e995a87
C3915 | sha | T5\cl1329_keyan11\aux_29l_site\leaf\verify_leaf_l.py | d3f4cddbed74c2e00ede0244fe298e467cc1a3ab87092d4435f6ab49a66a43df
C3916 | sha | T5\cl1329_keyan11\aux_29l_site\records\leaf\parser.diff | cc3470b24c592334cd1bc4051c70cc2c80838c1df4c64515f66664aa82dfd92f
C3917 | sha | T5\cl1329_keyan11\aux_29l_site\records\leaf\verify_leaf_l.txt | 5b20805632e2621bf02df242e459c99a36500187f3d580369a69dc50703baf43
C3918 | sha | T5\cl1329_keyan11\aux_29l_site\records\session_abwf_l.json | 379b4a61ca10f360b1d33d2670a4bc9a9fba7909bd073005b3bfbc28893e2bde
C3919 | sha | T5\cl1329_keyan11\aux_29l_site\audit_abwf_l.py | 9dbd3602314bdbc7da552f46974b3c021ef95297950d9003134fd72b5028b648
C3920 | sha | T5\cl1329_keyan11\aux_29l_site\records\audit_abwf_l.txt | 4914e9ceda6f1e21ca4c3fd5d48dd6ff8a99d19249f74cbe3cccc3e2d8a2aa58
C3921 | sha | T5\cl1329_keyan11\aux_29l_site\records\premises_abwf_l.tsv | 0ef44ba272fdeb1f8b07fdfb6b6d4215c837255aa3b3cb30404ece7fdbe7ae79
C5114 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_aux_29l.json | 6e26bd29e13ba275e853521550eb6cdafb2dfff7461a13347aebe4d4432e14df
C5160 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_AUX_PARALLEL_29L.md | 4c9fe8cf9fa5fb2584e53668eb9e236887da3719c91a0ebcc02d11ffb9237f41
C5161 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_AUX_PARALLEL_29L.txt | e40b14edeea9eac7f7de41138c58d6ef7e41a8c819a476aaa501ce653371bf76
C5411 | sha | T5\cl1329_keyan11\aux_29l_site\axis_nd.py | 3508efe3b18b1c30384c01a2570ffc3524cddb5a6d237052afe4a1461dc8cac4
C5414 | sha | T5\cl1329_keyan11\aux_29l_site\receive_nd_v2.py | e8cde34c0a8de18dcbd673e94df9c2d25dc57bb8e2b52e60dc5a3f6576bcab66
C5420 | sha | T5\cl1329_keyan11\aux_29l_site\records\verify_site.txt | 95f2317d7313c9f64770a62be2cbddc8145d2ad46ba38403eb60bb3b111c6fb3
C5438 | sha | T5\cl1329_keyan11\aux_29l_site\records\verify_v2.txt | 3963f6d0483a2b125b7a534907dc1582dbcdc7895e430d938beaed0e10cb778f
C5446 | sha | T5\cl1329_keyan11\aux_29l_site\HANDOFF_ND_SITE_V2.md | 5a61fa48b463b0b36b7fdd9b2759171f98c031559ebde120681dd8c0c12576c8
C5447 | sha | T5\cl1329_keyan11\aux_29l_site\CLAIMS_HANDOFF_ND_SITE_V2.txt | 39c1910da1ffec76a143478a98e6496569b4d8fb7d6129a4b05a4637b2f670f7
```
