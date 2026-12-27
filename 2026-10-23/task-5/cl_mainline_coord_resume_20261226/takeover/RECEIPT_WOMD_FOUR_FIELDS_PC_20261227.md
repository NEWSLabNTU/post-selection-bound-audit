# WOMD 四格只读清点核收与排期 [C1821][C1855]

Tier 1 - 只收结构清单和缺证判断。把动作金额误作执行位移，或把参考软件误作正式部署，会改变排期依据 [C1801][C1810][C1855]。
Action: none
台北 2026-12-27 21:06。统筹核收科研（11）原岗的本机清点。四格五臂均缺证明整列位移已存或可以从已核输入确定恢复的证据。组合、七代表和实际量表均未排入计算。原停项保留，未纳入 MTR [C13][C1801][C1816][C1821][C1855]。

## 一　第 0 步和核收范围 [C1800][C1801][C1821]

本人答复限查列与缺项回报。原岗收到单一派发后，核对原件及回执，交回结构清单。统筹独核派发、回执与送达记录，核用途稿及两份定义的身份和相邻回执。没有发现本次查列理由与已有证据矛盾。补充 03 第十版只按第 30–33、43–54、160 行查列。没有执行其中所述的拟合或计算 [C1801][C1802][C1803][C1804][C1805][C1806][C1807][C1821][C1822][C1823][C1846]。

原岗 HANDOFF_WOMD_FOUR_FIELDS_PC_20261227.md 第 22–45 行为逐臂表，另列每格 p_G。第 47–61 行给逐颗边界、键序和动作编号，第 65–75 行列参数、轴及恢复所需输入，第 79–92 行列组合和七代表的缺口。正文与相邻 PASS、原送核输出、50 项绑定的原字节和引文对应均已核。另核四格的 20 行原臂、4 行去门场与关键段定位，逐行审阅。文证中提示的 SSH 字样指命令扫描范围，未接站 [C1855][C1856][C1857][C1858][C1859][C1909]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 依本单只核点名原定义。补充 02 限第九版相应段落，补充 03 限第十版查列用途 [C1802][C1804][C1806]。

## 二　排期所依的最短证据 [C1810][C1812][C1855]

下列“已存并核实”只到原证所述的表头、键或槽。即使单个动作可以按程序定位，也要另有同颗、同窗、同折的原输入，才可确认位移能确定恢复。缺证不能解释成原域没有这一列 [C1801][C1804][C1810][C1855]。

| WOMD 格 | 已经核到哪一步 | 还差什么，先卡在哪里 |
|---|---|---|
| NDPNet | 首颗主视图首行有 S_abstain、S_action、N6_abstain。另两颗只有种子件摘要线索。见旧表第 36–38 行 [C1810] | 先缺逐颗正式写出与签收、种子件到行的绑定、独立键序、原折实现及三种摘要各自编码。当前接口只说明如何验，不据此接出动作。见原交接第 19–27 行 [C1812][C1814] |
| AutoBot | 首颗表头有 S_F0_action_row，按原义非负表示执行，另两颗的选参说明不证明该列。见旧表第 42–44、53–55 行 [C1810] | products_sha256 到每颗 SEED_AGGREGATES、ARM_GAINS、window_quantities 的成员关系待证。还缺行号到本窗物理动作与轨迹的对齐、各臂评估门位。借菜单另缺部署日序。训练侧选择计数不作评估位 [C1812][C19][C1854] |
| Wayformer | 原约简读法中从零数第 1、2、3、12 槽是 CG、S、借菜单、N6 的增量。候选长度能帮助核支持，金额槽不能给出执行门。见旧表第 45–47、57 行 [C1810][C13152] | 各颗 commit 的 files 与原约简件的对应、最终写端槽义、门位、S 行号、评估计数和原速来源待证。三格速度程序未列本格，不能移用。见原交接第 24 行 [C1812][C19][C1854] |
| DenseTNT | 首颗主视图键并集有 S 两键，未见同名 N6_abstain。不能推出全窗齐备或无等义字段。另两颗也缺逐窗键证。见旧表第 39–41 行 [C1810] | 还需逐颗最终写端、受限封装到原行与门源的签收关系。现有配置与交还记录不能补出 N6 门。见原交接第 25 行 [C1812][C1835] |

## 三　按臂复核与排期影响 [C1802][C1804][C1806][C1855]

- S 和 S_donor 都要从同一校准基准认实际执行。S 关门后位移归零，关门前赢家仍须取打分时的原选。借菜单有自己的参数和供体序，不能从 S 或供体比的 donor_indices 推回。两格读取器第 213–226 行以原序、可替换支持和速度调用 first_donor，后者第 243–255 行取池首个。参见第 292–303 行选臂和清空路径 [C25][C1837][C1843][C1848][C1851][C1854]。
- CG(F0) 按本臂的外折岭、尺度与阈值认纵横轴。门前 p_G 沿 CG 的岭与尺度去门。独立 C(F0) 另选参数，不能替换 p_G。即使有评估总次数，它只属汇总。单窗增量为零也不能判定未执行。见原第五版第 32、100、103 行和程序第 218–232 行 [C1804][C25][C1810]。
- N6 要有本折、分层、投影轴、符号、步长、门与最终向量。两份本地树的常规返回截止于 checks，参考本还返回 calibration 与 n6_fixed。内存变量、调试出口和参考本都不能证明原账持久保存。分别见第 437–443、438–444、442–444 行 [C25][C1852][C20][C1848][C1853][C1854]。
- 原速度程序仅覆盖 NDPNet、DenseTNT 和 AutoBot。按场景与折接回本格速度，切点从外折以外的可替换窗取。最低三层与其余七层的分组不能借用选供体的速度分层。程序有定义，原输入和身份未齐时只记录恢复依赖。见第 126、603–617、705–716、1074–1086 行 [C19][C1847][C1850][C1806]。
- 组合先缺底和“底加本窗”里的直接修正部分。训练行的特征须同时排除目标外折和该行所在折，另需权重、继承和逐颗速度组。组合输出留给获准后的同次处理。七代表另要全菜单、物理动作对应、距离与并列顺序、原选、最近代表、沿原参数在缩减菜单重选并重新过门的依据。两条路径目前都不能据旧汇总排入实算 [C1802][C1806][C1855]。

## 四　前提、核对与命令底单 [C1800][C1821]

- 第一节的权限、原分工及签收前提为本人原答、派发与回执、送达、本次交接及文证原件。原岗第零步、身份核对、原文定位及前提逐项表见交接第五节。原岗核了 37 件、9 对回执及 15 份源码的 113 个位置。统筹核的是来源、结构及上述关键分歧，没有重跑原岗脚本 [C13][C1801][C1821][C1822][C1823][C1855][C1856][C1859][C1903][C1905][C1907]。
- 第二、三节的前提为原表头与旧交接、三份指定定义、两格本机软件与参考本。原表及定位词、相邻回执、软件身份对应见三份静态核对原始记录。DenseTNT 的旧范围文件仅用于核程序出处。背景为规范第 07 版、核对纪律、旧停项和旧接口单。无另列性质、替身或实测。没有从目录猜测缺件 [C1808][C1810][C1812][C1814][C1802][C1804][C1806][C19][C20][C25][C13098][C1835][C1837][C1842][C1843][C1844][C1830][C1831][C1846][C1854][C1858][C27][C1800][C1816][C1818]。
- 工具。统筹来源、版本、收件三个脚本及原始记录均附对应摘要。科研（11）工具与间接读取清单按其第五节逐件对应。其余检查均限本机文字及摘要，服务器观察、研究数值、逐窗内容、真值、受限实物、补算和模拟均不在本次核收内 [C1845][C1846][C1853][C1854][C1857][C1858][C1855][C1859]。
- 命令扫描。统筹本轮 Codex 记录到收件核对输出回读为止，底单原样另附，共 94 条命令、7 项文件新增。第 70 项命中的是在四个点名源码里匹配字符串 del SS，并未执行删除。未见破坏性操作。工具未展开的读取按上列前提、原岗第五节和派发所列件补齐。另有本人答复与原岗进度核对、文书复核，未另派实物检查。快照之后的工具活动为本底单与扫描、手核词项、本文及相邻回执、核收摘要回读和本机工作记录。原岗扫描单列 [C1865][C1866][C1867][C1909][C1855][C1823]。
- E 项。首次生成本机索引时，辅助函数少一个右方括号，解析即停。只打印原文定位后补齐该括号，路径、算法和预期不变。原错、诊断与差异原样另附。未重写答复，未影响交付检查 [C1820][C1846]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C13098 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 267040b9982aa3a2ed48eb5225f96023666e97c41abd241f13a9a7b59d922d6e
C13152 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_same_windows_1226\columns.py | c225a753c9062980b575fd9a45f5b1a1dde5dea8d08fff480291b34b9f94f976
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C1801 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_WOMD_FOUR_FIELDS_20261227.json | 81e57fa9121a4758fbcda4570e678cd25a3470165367d641d64ac430564b553f
C1802 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r10_THREE_TABLES.md | 3f840ce0e47efcffb85c73ddaa187c6d02b0dd4bd1080fc9e08a1a646b7c468e
C1803 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r10_THREE_TABLES.txt | 42980a9c0fa39502fdd3dbf72b5e51034113706cbc993eedc20db8c7cb1653bd
C1804 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C1805 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.txt | 8db9a3c9abd6028a2d90b7e9de2ed6f5b81afbcc9cb52b41e152c3b3d6705a2c
C1806 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C1807 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.txt | e5cc1661b790058f460bb18bcc7f2a32d0affc3b4508a524e7f2dd8c91d48fd4
C1808 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\STEP1_WOMD_R5_20261226.md | ec87f7ca30353ac57e4e168922694e7312d3892ccd23a53150124ecd7b8f4e8f
C1810 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\FALLBACK_COLUMNS_HANDOFF_20261226.md | 7bf6445eae0e9946925370f1f0950eca45cb212d729bfe9849a7dd870025dd22
C1812 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_custody_1227\HANDOFF_CUSTODY_PC_20261227.md | c64b245ad5f1bc61af86e673df630cb70f268285e68d2ecd02305dd47a119769
C1814 | sha | T5\cl1329_keyan11\b2_1226\pc_ndp_first_binding_1227\HANDOFF_NDP_FIRST_BINDING_PC_20261227.md | a3edc87c3987c263240ef1a98ee72253184fdb6ea88b756ebf00d1d543be3d5a
C1816 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLOSE_CUSTODY_PC_20261227.md | b42f4407444af6473106ddd39dee520ed2a590001177a92d1b2a49475c3802fc
C1818 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_NDP_FIRST_BINDING_PC_20261227.md | 20dd18416efa7cd12e81b108c5fd5ad0745f79500e36504f0c84a8dc24fc0560
C1820 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\columns27_tool_note.txt | 7b2d5442c02350d939987c9e8caae07f7160a750cb8f46f11f622b407689e403
C1821 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_WOMD_FOUR_FIELDS_PC_20261227.md | d8a3c643781cbd3e06669b2147f6bb9ea42314d9104a1131a4e1a020a91931f6
C1822 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_WOMD_FOUR_FIELDS_PC_20261227.txt | 10061f52143297c279d459be5430ad90d612c05c81e835c8c31249b92709e301
C1823 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\womd_four_fields_sent27.json | 1a36250737fb98affbec5880fa254952efb991d48068ded3c62b9e2854f8db20
C1830 | sha | T5\cl_mainline_operations_20261222\DENSE_SUPPLEMENT_SCOPE_20261222_r3.md | 56752c07dbf8e4dffceaf275bed3b4d1428b16cd07aba2c15033c64820250b0b
C1831 | sha | T5\cl_mainline_operations_20261222\CLAIMS_DENSE_SUPPLEMENT_SCOPE_20261222_r3.txt | 7c71ffe571b0a47542cd47d5d701177a12c2591d269758834e828de30f421795
C1835 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main_candidate_CL1318.py | 76f42e625658c69535c9ed8fdc28584e843221fd9e3da1945c3e0dffd8e36968
C1837 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 520f92d4f31bf653d0872ed0b2630c73815e634de444cbfebb7ae8f64d48ca5e
C1842 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\policies\policies.py | 23fa02647aa2c3fc865d7d3c90c65d8f9f347d82ad8f598907323a9829b4b455
C1843 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 520f92d4f31bf653d0872ed0b2630c73815e634de444cbfebb7ae8f64d48ca5e
C1844 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\policies\policies.py | 23fa02647aa2c3fc865d7d3c90c65d8f9f347d82ad8f598907323a9829b4b455
C1845 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\pc_columns_sources27.py | c86564e4c07ff4c01ce35d1c5c0c734d3d827c1ed25d0ddc94a3193b34ac7ae7
C1846 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\pc_columns_sources27.txt | c8496592713d4a4060ba18965f6c9348766e2ab296a8fa09484644b4127e1ccd
C1847 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl243_core.py | 5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8
C1848 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl259_core.py | 1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68
C1850 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl243_core.py | 5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8
C1851 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl259_core.py | 1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68
C1852 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | 86a21dc86c56e60a3065a674b97ef1758e834a86cc1b1b23cbd851f6accc9707
C1853 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\pc_fields_versions27.py | 03da8f0adf8ad2eae9fee51e06376b8b4207867ce882743e7f76d383d7dac248
C1854 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\pc_fields_versions27.txt | 4bb3e1e3df82b5158db758b87d46c6de722a92ee191a94424ffebe8e8b8a7536
C1855 | sha | T5\cl1329_keyan11\b2_1226\pc_fields_four_1227\HANDOFF_WOMD_FOUR_FIELDS_PC_20261227.md | 23da35626dcd41920df14ec2052b0f61e5c3b3fa3c02339c3fe3b5dffd61f358
C1856 | sha | T5\cl1329_keyan11\b2_1226\pc_fields_four_1227\CLAIMS_HANDOFF_WOMD_FOUR_FIELDS_PC_20261227.txt | 39404c34845d77ace4414c72caef5e519cef1f2461586b5843adeffce66f5285
C1857 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\pc_fields_receipt27.py | 960f72dbafec05302ef2012a2c2e8c8ff8a2ab955cf6d37dac8298d1c738b491
C1858 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\pc_fields_receipt27.txt | 08e433eb0c45379577e22c8da28d064a9eab7135a283b28b187eb1489e89ba73
C1859 | sha | T5\cl1329_keyan11\b2_1226\pc_fields_four_1227\records\handoff_gate01.txt | d64e7cfdf48f04e95042f73e70846925f474fd8f5a034fa482317861e645e152
C1865 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\own_fields27.jsonl | 8b9d14f95b1509318887da43728a46c625cbe58a95351cdaff36b498d53bbbd2
C1866 | sha | T5\cl_mainline_coord_resume_20261226\takeover\scan_fields27.py | 1af953fbcb68da3c369edc175adb244533a59977e7a2d7725961fb9fd20b953c
C1867 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\scan_fields27.txt | 5af7ec1d295c053b83e323d9537c8476ab30b8736a792af21273fe458b3f9e6a
C19 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
C1903 | sha | T5\cl1329_keyan11\b2_1226\pc_fields_four_1227\records\zero_fields01.txt | 952f432531c18ede4a28915626c92f877def6ba1b115da80f8eae33dd364a2da
C1905 | sha | T5\cl1329_keyan11\b2_1226\pc_fields_four_1227\records\identity_fields01.txt | 55c93cc6e33c7dc413c44634c06cb30aae1c701cf5140512bfc3201bfdaa8e2d
C1907 | sha | T5\cl1329_keyan11\b2_1226\pc_fields_four_1227\records\index_fields01.txt | a6edb8d80a0a233729bdadf533762d98d09a72908c78a067fc4c1c2fbe8e4da5
C1909 | sha | T5\cl1329_keyan11\b2_1226\pc_fields_four_1227\records\scan_fields01.txt | 533c2c2047be61e9b4200a5d898d93586a4edfe151c1390406f5ea7ad62c5a09
C20 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468
C25 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
```
