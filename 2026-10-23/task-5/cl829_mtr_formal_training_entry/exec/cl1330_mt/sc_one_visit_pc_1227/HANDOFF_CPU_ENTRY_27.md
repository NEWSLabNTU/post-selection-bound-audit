# MTR WOMD　同趟资源前置核验补件 [C1600][C1680]

Tier 1 - 只有同一进程的解释器、可用内存和亲和性均符合才进入原读件流程。本件只交备审与本机证据 [C1680][C1674][C1725]。
Action: none
台北 2026-12-27 17:27。原岗保留旧件，补件替代原交班的拟发请求、契约和入口。两段计算、内容、原口、独享路径与凭据规则不变。未接站，未占真实编号 [C1664][C1665][C1673][C1678][C1711][C1728]。

## 1　第零步 [C1600][C1601]

原第三稿与交班正本及相邻凭据均复核存在、末行通过且填时后摘要相符。原批解释器摘要取自同一发布件。原稿留缺实测，统筹批准在同次请求的原 Python 进程入口一次核齐。各次续批与首证、诊断和实际文件相符，未见相反原证。速度及独立清点请求不动 [C1600][C1601][C1664][C1665][C1670][C1671][C1513][C1679][C1680][C1691][C1717][C1728]。

## 2　唯一备审入口与差异 [C1680][C1678]

- one_visit_resource.sh　55a4d1c34c56bcdb3e70519a799a953861976c09f926a6b5d98a1761abe3a24c，contract_resource.json　f7f8ba88da493bf790ceaaa3dc803786a41834a88cc37c888afdcae320b11d6b，visit_receive_resource.py　7966af94f3120362b5ed223c524b6609c91256177cce1367c8471e52f3b7a1f4，嵌入 resource27.py　a7c122b5ea46ef9d3c60cadb0d36d33d08bfb18fa3e86c1386ec49f9e978f9ea [C1675][C1676][C1677][C1674]。
- 仅本次候选。由统筹另批后才可从 T5 使用下行，末尾井号后为出处。首句沿设备帮助丢弃，不另探测。两计算程序摘要保持原值。撤去注入与重绑可还原原请求，接收器只变更三个绑定，原始差异见 records/resource_delta.diff [C1672][C1673][C1678][C1725][C1664]。

```text
python -IB -X utf8 cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\visit_receive_resource.py --approved-once 7966af94f3120362b5ed223c524b6609c91256177cce1367c8471e52f3b7a1f4 55a4d1c34c56bcdb3e70519a799a953861976c09f926a6b5d98a1761abe3a24c  # [C1677][C1675]
```

- 原前台进入 station 前依序核 /proc/self/exe 字节与发布件解释器摘要、/proc/meminfo 中唯一 MemAvailable 至少二 GiB、进程自身允许 CPU 集非空。读不成或条件不符分别退出 91、92、93，不进入原入口、不报资源读数。现场一核由统筹预留，禁卡。亲和可用与独占安排分列。内存为进入时的工程估算门槛，不承诺后续峰值 [C1674][C1675][C1680][C1513][C1664]。

## 3　验收计划与实际范围 [C1722][C1723]

- 最终计划 CPU_ENTRY_SIX_27.md　febd58d5b7eceb4b6e631534404284daf7c71bbf8282c10de208a4fa977dab71，回执 d56f35728885727a50b68041e69bea719139781c10837d315fc2b5e7a1f848e8，核对脚本 records/verify_cpu_entry.py　af3ccf07c515b62e1516c062618249c68d1a02d5663fcf3d99627146d8d0f2a1。三项正反例与来源见计划。通过文证后六例一遍，退出零。原输出 records/verify_cpu_entry.txt　977b0a5c6e712bd03688d5de0c86c82080642fa08fd2b837c7c0b26811bd84e9。合成件及原流逐件见 records/resource_files_bound.tsv。前后复核资源门、三件、测试输入、计划及脚本不变 [C1722][C1723][C1724][C1720][C1725][C1726]。
- 第 39–51 行正常例在下界通过、同窗先交再收，首行与余表摘要逐一等于原合成归档，两段和替身传输均真退零。第 52–106 行仅换解释器末字节、内存少一 KiB、重复、缺失、亲和为空，依次退 91、92、92、92、93，五例均无任务材料读取、双流空且保留拒件。隔离替身使用自造二进制和相应模拟参照，实办常量另对原发布件。未复跑旧组合 [C1725][C1720][C1706][C1652][C1649][C1671]。

## 4　首拒、修正及前提文件 [C1680][C1711][C1728]

- 原验收在第 92 行停止，子进程隔离导入失败，未调用资源门。原输出 check_resource.txt，诊断 resource_raw.txt。原测试、原计划和原始流保留。续批仅在新替身显式定位并核同目录 mock_visit.py，再执行该字节，隔离启动保留。差异 bound_import.diff [C1681][C1682][C1683][C1684][C1686][C1687][C1688][C1691][C1694][C1644][C1706][C1708]。
- 编辑器对短词预期一次，实见两处，原输出 bind_resource_fixture.txt，诊断 binding_raw.txt。按续批把第 20、23 行分开定位，各自仍须唯一，五值及其余断言均保留。差异 bound_editor.diff。随后计划文证因两旧件缺分工说明拒绝，原稿和拒件保留。按续批另名，未运行的检查只调整两行计划名，差异 plan_title.diff。旧拒稿未用于执行 [C1695][C1696][C1697][C1698][C1703][C1704][C1705][C1707][C1709][C1714][C1715][C1716][C1717][C1718][C1719][C1721][C1728]。
- 自用扫描器首次在加载长行时报编码错误，未生成原定文本。首错及随后两条缺件提示原样见 scan_resource_raw.txt 会话第 32893 行。scan_bytes.txt 记录全件可解码、长行多字节边界。按 E 显式编码并转义内嵌文本，核解码后辅助串相同，另名扫描一次通过。差异 resource_scan.diff [C1689][C1690][C1691][C1692][C1693][C1694][C1699][C1700][C1701][C1702][C1711]。
- 自有 Codex 本轮记录第 32748–33025 行及 33026–33119 行，共四十八条命令输入。原样附两段扫描、前提逐行表及原命令。唯一词法命中在第 32776 行的原包装器路径检查表达式。第一个替身未到完成位置，缺原观察与清单。编辑器首拒未出新件，旧计划拒绝无有效回执。目录命令和观察见原扫描及诊断。末段截点之后仅读扫描结果、写本文、用原文证工具和本件相邻回执，作为本地工具补记。未展开绑定软件内部依赖。无现场命令或现场观测 [C1710][C1711][C1712][C1713][C1727][C1728][C1729][C1730][C1698][C1717][C1726][C1625]。
- 仍缺正式实办单、独占时段及当时无冲突、无撤回和新位置独享条件。三项现场状态只在实办同趟内判断，不能以合成通过代填。现停在本机交接 [C1664][C1680][C1728]。

SUPERSEDED-OK mock_resource.py 旧件仅留作隔离导入失败证据，新验收只用 mock_resource_bound.py [C1681][C1688][C1706][C1708]。
SUPERSEDED-OK check_resource.py 旧件只用作失败与比较范围证据，check_resource_bound.py 是未执行的定址稿，实际验收改用 verify_cpu_entry.py，仅接替计划名 [C1682][C1686][C1707][C1720][C1721]。
SUPERSEDED-OK PLAN_BOUND_RESOURCE_27.md 因未说明两旧件用途被拒未执行，最终计划沿用其原有六例与原预期 [C1714][C1715][C1717][C1719]。

```claims
C1600 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_SC_GIVEWAY_241_PC_20261227_r3.md | 7f54cebf3f29518129dc5858bf6470afe6c4fe7c18240ffbfe0051152b10ac64
C1680 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\resource_order.txt | b5b2a05423a4b848439aad759ddb6e3df54ed77b0302f0b2410699f07a79ae15
C1674 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\resource27.py | a7c122b5ea46ef9d3c60cadb0d36d33d08bfb18fa3e86c1386ec49f9e978f9ea
C1725 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\verify_cpu_entry.txt | 977b0a5c6e712bd03688d5de0c86c82080642fa08fd2b837c7c0b26811bd84e9
C1664 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\HANDOFF_VISIT_27.md | 7bb4ce34203741b0f180aa836a7adfc56a343f1a999f4c6d91a9872869764cac
C1665 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\CLAIMS_HANDOFF_VISIT_27.txt | 9feed2db8cdc0d01aace8649096cf7de607239c886cef9e204f9fb7c80d5f5c1
C1673 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\resource_build.txt | 843e0c3ec762ac53244dd0c0a94046d59566d20690f7b441ca02097811b6642f
C1678 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\resource_delta.diff | e575fac37e5a40fabb2dc68e193fe89c647530b637b42c88b1cfde26add4f4a1
C1711 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\scan_resource_finish.txt | ec2ac68e5169a243882a9f459e98c492f497001e9ca4668e1b9fbcdf2d52fcb0
C1728 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\scan_entry_end.txt | ad5c575a8570df6d76db3b347edd6b84b60872f64ff40cf6f920c53b134f10d3
C1601 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_SC_GIVEWAY_241_PC_20261227_r3.txt | d0004ec0b2e52cf6a803eca21801371c53f8fea4480c984c09bc913df38c9f32
C1670 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\resource_zero.py | 14df35b4d5a85db384737c0cd69a73c460ed977b66861320f5ec60a2c2a583b0
C1671 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\resource_zero.txt | 8d01e84e109f1636b23aefd8f59ca7768c6f2d2abbdf98d351f73b2afd355f0b
C1513 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\RELEASE.json | c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9
C1679 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\resource_order.py | 1e0d07bf380ee016796abcfe741ecd0165c44a0d9ff2fd9d3da7a75a6c2ec67e
C1691 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\scan_resource_raw.txt | d5fcd10a0b33387344c1dff97544718ab157dc6bbf7c0724cfcc115cba784f52
C1717 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\resource_doc_observe.txt | 60c06c7664187b87e156c330d9332983bbaf92a3155f801b9f079dec8100ef57
C1675 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\one_visit_resource.sh | 55a4d1c34c56bcdb3e70519a799a953861976c09f926a6b5d98a1761abe3a24c
C1676 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\contract_resource.json | f7f8ba88da493bf790ceaaa3dc803786a41834a88cc37c888afdcae320b11d6b
C1677 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\visit_receive_resource.py | 7966af94f3120362b5ed223c524b6609c91256177cce1367c8471e52f3b7a1f4
C1672 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\resource_build.py | 620c4d8cadc3e750323d40245d27ef577f7e8c3b0ae00567c33784af6a55a179
C1722 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\CPU_ENTRY_SIX_27.md | febd58d5b7eceb4b6e631534404284daf7c71bbf8282c10de208a4fa977dab71
C1723 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\CLAIMS_CPU_ENTRY_SIX_27.txt | d56f35728885727a50b68041e69bea719139781c10837d315fc2b5e7a1f848e8
C1724 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\paper_CPU_ENTRY_SIX_27.txt | 292d61fdd038a23a40fa963c3b297390e758a81dfe899c79766f0e0f0883f0ac
C1720 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\verify_cpu_entry.py | af3ccf07c515b62e1516c062618249c68d1a02d5663fcf3d99627146d8d0f2a1
C1726 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\resource_files_bound.tsv | 65d5713fc17610992491ecb240bb513cd6b6f823d797c0f44d7902a04d0ee7f6
C1706 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\mock_resource_bound.py | eb14d3181ff93dd0e62fc763069a6026f0b5ff599933c3e2d4dda9485303cae7
C1652 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\standin_files.tsv | 8a8a1f2d879983941152a8c05b27c8743e43100637b6a6c90e1e4d3a95177ad9
C1649 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\check_visit.txt | 5c37cab3b90da04836f3fc3edf761d8db213d2508314e1117c8046c1fb361a17
C1681 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\mock_resource.py | bf4c0f97d4751207f295d17aea64e87a418fab0a463b44eb1362e6c27a2a5ac6
C1682 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\check_resource.py | c519f0fffc2253749d0ea96f113d2db98386730352e847bc276f9593214fb2cb
C1683 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\PLAN_RESOURCE_27.md | f9afe3ccb9eecb81dbbf2ecdfc10201f9d6957f3fc1119ec1bb43b46c3561cb2
C1684 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\CLAIMS_PLAN_RESOURCE_27.txt | c8267d3db57ca03bbdf6653665f5ca25060d2d3cef12ead7b61c2fd0abb7acee
C1686 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\check_resource.txt | 68a5df36ecbdaad50f855dd62f1b01d8ef0a7c67cb45b3389c8aaa9ab993fd0f
C1687 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\resource_raw.py | a342ecee8999586dac09ddbc0e1179490ed68ea3530cb0a84c943555a7b7dbe9
C1688 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\resource_raw.txt | 5033d5b6b32f51e4ad6fc5c5b86e60590fa72f96338ca58f9d494e818aae2298
C1694 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\resource_cause.txt | 9f38cdbc212bc15c9d99323e7b3c0344019e0b8cdc094afad03e7c3049a59f02
C1644 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\mock_visit.py | b76a1e8bf323dba627907df5f32a169f16816907e05f0bdf39f66be61882416c
C1708 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\bound_import.diff | ab55bb6af646b343ebe028d7a57969790950d1c1b02c6472c7ef3ebd644e36d3
C1695 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\bind_resource_fixture.py | 8036ed32acf854cab4e5ad6842fad68e6d0cb4f78c794ca08194270eb8757136
C1696 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\bind_resource_fixture.txt | b7242d4e91382c71489b672d1332371229ee9a73dffc07a0cfc76ab43aeac585
C1697 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\binding_raw.py | 2d2e032cdf5ba3f4385e34e5f53824e5d632da3a2f836331bca6615b070dd8df
C1698 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\binding_raw.txt | 00ee59c5b1be08aec91567b4bd042e13bd0ea50229b3a06c1cb353f47897405c
C1703 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\binding_cause.txt | dab553e67fc8eb32db6581cbee2e3c8aca021b49b3ed2f520d90929bf2d7d48b
C1704 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\bind_fixture_lines.py | 6bb361d513b42b6e10d846b054d8df730d1d8094a2702947d443cd4304c8111b
C1705 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\bind_fixture_lines.txt | 827254d91cbe687aa2b6e400a3d9c1d058e3ae0a184929a63cea3dd2f5114f16
C1707 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\check_resource_bound.py | f02f1a61e525c7deb893ad50fb2307c1a91257efe71bbc72c285d0781d1fd61e
C1709 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\bound_editor.diff | 99d5d23612745d0a9e4cf714f30d601a0a239e5503b33b88dd4de84afb11636d
C1714 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\PLAN_BOUND_RESOURCE_27.md | 7f6e958b315452d4e9f33850dbc7ac5eee8ea3b2b5f83f50d697638a838f3749
C1715 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\paper_PLAN_BOUND_RESOURCE_27.txt | 2a826ddc8c5de1d7e02a158c9423ea775f1c385e779d57136b7773405b2c53de
C1716 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\resource_doc_observe.py | b36b4b203273b05226787c3c893842516a41ef5768154ba14fe77dde0d11fa57
C1718 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\bind_plan_title.py | 3b346a0f7f9bb1bfbee547c8f56cc3e9a1e8b1bf3035146e23fb13adf90534ee
C1719 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\bind_plan_title.txt | 6f132d11a74387e9e44482bfe85498bf4a86a3dc5051c13e1f72ea7da31956dd
C1721 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\plan_title.diff | fac21f5906f10a0d0ea3af9c9acbff321fdc7c46a550a51a5d9d7e53fce6e4af
C1689 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\scan_resource_stop.py | 13b9dfb5c595021e96b91ab1f6017d10fef3c823635bc552793f9b7bb430fb06
C1690 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\scan_resource_raw.py | b257a13e2e5693247a1560f92c37306c5c236c38c768ca5e3516d625ff21f339
C1692 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\scan_bytes.py | ec1194003dc7fdb46015ef9e80406d959031a5a9f012b05876c0d1cf17eca6c2
C1693 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\scan_bytes.txt | dd9b4cfc322d6c09403ab0317d4784413255e9d3a10d664b018d74ba08c2c3d9
C1699 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\write_scanner_fix.py | f4488194726b3f93434f3d7c18cfc3ddffd874b8215abfd50ba851e8d13c1b3b
C1700 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\write_scanner_fix.txt | 5c37e04540127365b17327690b5eb4185601f3c92ce545a989c7d9a614325cd0
C1701 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\scan_resource_finish.py | 7b4f200a56f90a1f147f96898777f742a50d924d06fb808823d71ad37526deeb
C1702 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\resource_scan.diff | 93acb92bf15ebb25a5e0831bb540d0469f2a03012e3fc59daf3b8a2d28321d37
C1710 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\scan_resource_finish.py | 7b4f200a56f90a1f147f96898777f742a50d924d06fb808823d71ad37526deeb
C1712 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\premises_resource_finish.tsv | c881ed6b7dca920ccf5afa541189d8412334ade1485e2da86ca118584eb3174d
C1713 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\calls_resource_finish.tsv | 273295d44a9b32bc5d3055b3f6537012b9018ffdea66f7cb81db81bbf394b256
C1727 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\scan_entry_end.py | 484b20a533c81fa031e4c8a4f141cb3510d27fde435b2fa5ab15ff8c3bddb0eb
C1729 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\premises_entry_end.tsv | 7d41078b0199fc0b22d3a3f10cd261b49cc8838f16951238d37a6c4711e88c22
C1730 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\calls_entry_end.tsv | b0ce27513c8938841e96b9ea8bdf93f42d71a13e4ddb1a703a5b75dda9396e04
C1625 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\paper.py | bec0d1375454ece2406906e94daefde91153fdca16e906d7939e785b40551d07
```
