# MTR WOMD　资源核验原六例另名计划 [C1600][C1680]

Tier 1 - 核对必须先于任务材料，失败不进入原流程，不能改变两段结果或隐藏真实退出 [C1680][C1664]。
Action: none
台北 2026-12-27 17:25。第零步复核第三稿与原交班的正本、相邻回执末行及填时后绑定，原来源和旧件摘要相符。原批解释器身份可从本机发布件固定，上一件仅有版本且未核真实资源。补件只处理该差异。未见理由与证据冲突，不接站 [C1600][C1601][C1664][C1665][C1670][C1671][C1513][C1679][C1680]。

本件仅接替原计划的验收脚本、替身定址和记录位置。首拒在隔离替身导入，诊断与授权保留。旧编辑器对短词计数失败，原两行各有用途。按统筹续批逐句定位第 20、23 行，每句唯一。第 92 行、全部断言和六例不变，原实办三件及资源门不变。仅再执行本机六例一次 [C1683][C1684][C1686][C1688][C1691][C1694][C1696][C1698][C1703][C1704][C1705][C1706][C1707][C1720][C1708][C1709]。

## 验收计划 [C1680]

- 新请求 one_visit_resource.sh　55a4d1c34c56bcdb3e70519a799a953861976c09f926a6b5d98a1761abe3a24c，契约 contract_resource.json　f7f8ba88da493bf790ceaaa3dc803786a41834a88cc37c888afdcae320b11d6b，受限接收器 visit_receive_resource.py　7966af94f3120362b5ed223c524b6609c91256177cce1367c8471e52f3b7a1f4。抽取同一请求里的正式资源门，用本机合成进程映射虚拟解释器、内存及亲和，模拟解释器参照另取自造二进制摘要。先独立核实际注入常量与原发布件。原入口只在替身进程中换成原同窗合成办理链，票、传输与权限观察全在新替身目录。仅验这一增量，不复跑旧套件 [C1672][C1673][C1674][C1675][C1676][C1677][C1678][C1681][C1644][C1682][C1706][C1707][C1720]。
1. records/verify_cpu_entry.py　af3ccf07c515b62e1516c062618249c68d1a02d5663fcf3d99627146d8d0f2a1。本进程解释器。原 SHA 来自已核发布件，正例合成二进制与合成参照匹配才读下一项。单改解释器末字节退出 91，拒绝前不探内存、不进原流程、双流空 [C1513][C1680][C1674][C1681][C1682][C1706][C1707][C1720]。
2. records/verify_cpu_entry.py　af3ccf07c515b62e1516c062618249c68d1a02d5663fcf3d99627146d8d0f2a1。可用内存。单值且在二 GiB 下界正好通过。只少一 KiB 应退 92。单改为重复行或单删该字段也应退 92。保留其他内存字段，不拿它们替代，不查亲和、不进原流程、双流空 [C1680][C1674][C1681][C1682][C1706][C1707][C1720]。
3. records/verify_cpu_entry.py　af3ccf07c515b62e1516c062618249c68d1a02d5663fcf3d99627146d8d0f2a1。进程亲和。可用一个核通过。只改成空集合应退 93，不进原流程、双流空。三项齐全按序只查一次，沿原同窗正常办理与先交后收，前后进程及传输均实际零退。合成首行与余表按原存档摘要逐字节核对。只改单一亲和字段的拒例不得有首行或余表 [C1680][C1674][C1681][C1682][C1706][C1707][C1720][C1652][C1644][C1649]。

## 前提与范围 [C1680]

本机只在本目录与 records 内另名。原交班及合成索引作为对照，候选差异、验收定义及本计划在首跑前定稿。记录在 records/verify_cpu_entry.txt 与 resource_standins_bound。无实权、实号或真实文件接触。前提与本轮命令扫描在补件结尾附上，原段沿原有扫描 [C1661][C1662][C1663][C1664][C1671][C1678][C1680][C1681][C1682][C1706][C1707][C1720]。

SUPERSEDED-OK mock_resource.py 旧件仅留作隔离导入失败证据，新验收只用 mock_resource_bound.py [C1681][C1688][C1706][C1708]。
SUPERSEDED-OK check_resource.py 旧件只用作失败与比较范围证据，check_resource_bound.py 是未执行的定址稿，实际验收改用 verify_cpu_entry.py，仅接替计划名 [C1682][C1686][C1707][C1720][C1721]。
SUPERSEDED-OK PLAN_BOUND_RESOURCE_27.md 因未说明两旧件用途被拒未执行，本件沿用其原有六例与原预期 [C1714][C1715][C1717][C1719]。

```claims
C1600 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_SC_GIVEWAY_241_PC_20261227_r3.md | 7f54cebf3f29518129dc5858bf6470afe6c4fe7c18240ffbfe0051152b10ac64
C1680 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\resource_order.txt | b5b2a05423a4b848439aad759ddb6e3df54ed77b0302f0b2410699f07a79ae15
C1664 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\HANDOFF_VISIT_27.md | 7bb4ce34203741b0f180aa836a7adfc56a343f1a999f4c6d91a9872869764cac
C1601 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_SC_GIVEWAY_241_PC_20261227_r3.txt | d0004ec0b2e52cf6a803eca21801371c53f8fea4480c984c09bc913df38c9f32
C1665 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\CLAIMS_HANDOFF_VISIT_27.txt | 9feed2db8cdc0d01aace8649096cf7de607239c886cef9e204f9fb7c80d5f5c1
C1670 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\resource_zero.py | 14df35b4d5a85db384737c0cd69a73c460ed977b66861320f5ec60a2c2a583b0
C1671 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\resource_zero.txt | 8d01e84e109f1636b23aefd8f59ca7768c6f2d2abbdf98d351f73b2afd355f0b
C1513 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\RELEASE.json | c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9
C1679 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\resource_order.py | 1e0d07bf380ee016796abcfe741ecd0165c44a0d9ff2fd9d3da7a75a6c2ec67e
C1683 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\PLAN_RESOURCE_27.md | f9afe3ccb9eecb81dbbf2ecdfc10201f9d6957f3fc1119ec1bb43b46c3561cb2
C1684 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\CLAIMS_PLAN_RESOURCE_27.txt | c8267d3db57ca03bbdf6653665f5ca25060d2d3cef12ead7b61c2fd0abb7acee
C1686 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\check_resource.txt | 68a5df36ecbdaad50f855dd62f1b01d8ef0a7c67cb45b3389c8aaa9ab993fd0f
C1688 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\resource_raw.txt | 5033d5b6b32f51e4ad6fc5c5b86e60590fa72f96338ca58f9d494e818aae2298
C1691 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\scan_resource_raw.txt | d5fcd10a0b33387344c1dff97544718ab157dc6bbf7c0724cfcc115cba784f52
C1694 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\resource_cause.txt | 9f38cdbc212bc15c9d99323e7b3c0344019e0b8cdc094afad03e7c3049a59f02
C1696 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\bind_resource_fixture.txt | b7242d4e91382c71489b672d1332371229ee9a73dffc07a0cfc76ab43aeac585
C1698 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\binding_raw.txt | 00ee59c5b1be08aec91567b4bd042e13bd0ea50229b3a06c1cb353f47897405c
C1703 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\binding_cause.txt | dab553e67fc8eb32db6581cbee2e3c8aca021b49b3ed2f520d90929bf2d7d48b
C1704 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\bind_fixture_lines.py | 6bb361d513b42b6e10d846b054d8df730d1d8094a2702947d443cd4304c8111b
C1705 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\bind_fixture_lines.txt | 827254d91cbe687aa2b6e400a3d9c1d058e3ae0a184929a63cea3dd2f5114f16
C1706 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\mock_resource_bound.py | eb14d3181ff93dd0e62fc763069a6026f0b5ff599933c3e2d4dda9485303cae7
C1707 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\check_resource_bound.py | f02f1a61e525c7deb893ad50fb2307c1a91257efe71bbc72c285d0781d1fd61e
C1720 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\verify_cpu_entry.py | af3ccf07c515b62e1516c062618249c68d1a02d5663fcf3d99627146d8d0f2a1
C1708 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\bound_import.diff | ab55bb6af646b343ebe028d7a57969790950d1c1b02c6472c7ef3ebd644e36d3
C1709 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\bound_editor.diff | 99d5d23612745d0a9e4cf714f30d601a0a239e5503b33b88dd4de84afb11636d
C1672 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\resource_build.py | 620c4d8cadc3e750323d40245d27ef577f7e8c3b0ae00567c33784af6a55a179
C1673 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\resource_build.txt | 843e0c3ec762ac53244dd0c0a94046d59566d20690f7b441ca02097811b6642f
C1674 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\resource27.py | a7c122b5ea46ef9d3c60cadb0d36d33d08bfb18fa3e86c1386ec49f9e978f9ea
C1675 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\one_visit_resource.sh | 55a4d1c34c56bcdb3e70519a799a953861976c09f926a6b5d98a1761abe3a24c
C1676 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\contract_resource.json | f7f8ba88da493bf790ceaaa3dc803786a41834a88cc37c888afdcae320b11d6b
C1677 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\visit_receive_resource.py | 7966af94f3120362b5ed223c524b6609c91256177cce1367c8471e52f3b7a1f4
C1678 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\resource_delta.diff | e575fac37e5a40fabb2dc68e193fe89c647530b637b42c88b1cfde26add4f4a1
C1681 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\mock_resource.py | bf4c0f97d4751207f295d17aea64e87a418fab0a463b44eb1362e6c27a2a5ac6
C1644 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\mock_visit.py | b76a1e8bf323dba627907df5f32a169f16816907e05f0bdf39f66be61882416c
C1682 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\check_resource.py | c519f0fffc2253749d0ea96f113d2db98386730352e847bc276f9593214fb2cb
C1652 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\standin_files.tsv | 8a8a1f2d879983941152a8c05b27c8743e43100637b6a6c90e1e4d3a95177ad9
C1649 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\check_visit.txt | 5c37cab3b90da04836f3fc3edf761d8db213d2508314e1117c8046c1fb361a17
C1661 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\scan_visit_final.txt | 9e4fd4923ec447580acc545e2384d8325a0c2394c9df1d90155d025b0785f164
C1662 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\premises_visit_final.tsv | f00ecd1d3a5a55d358ae756ecbf39c1abef62dbcd4f131eebb36d5a97e65a175
C1663 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\calls_visit_final.tsv | dd9a414f53677161b6b7366b24f7dec90c0fe9c1eee945dbf9df19995364fedf
C1721 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\plan_title.diff | fac21f5906f10a0d0ea3af9c9acbff321fdc7c46a550a51a5d9d7e53fce6e4af
C1714 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\PLAN_BOUND_RESOURCE_27.md | 7f6e958b315452d4e9f33850dbc7ac5eee8ea3b2b5f83f50d697638a838f3749
C1715 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\paper_PLAN_BOUND_RESOURCE_27.txt | 2a826ddc8c5de1d7e02a158c9423ea775f1c385e779d57136b7773405b2c53de
C1717 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\resource_doc_observe.txt | 60c06c7664187b87e156c330d9332983bbaf92a3155f801b9f079dec8100ef57
C1719 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\bind_plan_title.txt | 6f132d11a74387e9e44482bfe85498bf4a86a3dc5051c13e1f72ea7da31956dd
```
