# 12 月 29 日主线进度与核收　29O [C4038][C5800][C6391]
Tier 1 - 实际运行、合成交接及待核发分列，表内不含研究数值 [C13][C4038][C6391]。
Action: none
台北 2026-12-29 15:04。**241 已通。** 14:58:14 和 14:58:19 的两次观察均真退零，AutoBot、Wayformer 仍在运行，进程计时增加。按上一轮两格实测值继续观察，不占卡 [C6700][C6701][C6704][C6705][C6708][C6709]。

## 一　开发拟合接批 [C6389][C6391]
**负责人已批 P09 的 CG(F0) 开发单臂。实际目标读取零颗，完成零颗。** 批准后已派 142 原程序岗与 CL812 独立岗。三颗来源、真实读取器、独立私存与监督核齐，才在 241 按 06、07、08 逐颗执行。每颗只核开发 H5 一次并按键取 2915 窗，三颗 8745 窗次，去重 2915 窗，限前 30 帧平面目标和有效位。本颗新拟合件私存、读回、封存、真退、两账、归档均核收才进下一颗，异常停报。旧封存不碰。只交行政回执。不给其他臂或留出评分权限 [C6389][C6390][C6391][C6392][C6393][C6394][C6670][C6671]。
- 专用入口已过本机合成。14:44 的 12849 号只完成环境勘验，解释器、版本及发行包目录摘要核符。原程序岗交班的第十六行字段出处漏列，已核原证并交补引，不再接站复测。原读取器路径此前在检查前被拒，未重试 [C6245][C6370][C6371][C6624][C6633][C6634][C6637][C6638][C6695][C6717][C6725]。
- 旧接法只给八个字段，现双方已合验先核十一项、只留原八项。三票与单颗隔离监督在本机另过 26 项。源端输出三份元组，监督要三份原字节，子端接收快照后要形成已核的读取对象。已派双方在同一入口衔接，避免两次调用。五个系统账户只是一种实现，仍需独立监督、实权核身、逐键见证、可撤读的私存与归档 [C6654][C6690][C6698][C6717][C6718][C6726][C6733][C6741][C6742][C6751][C6752][C6762]。

## 二　逐线状态 [C4038][C5800]
| 线与承办方 | 已核 | 当前所缺 | 下次由负责人决定 |
|---|---|---|---|
| P09 留出，142 写端和主机、CL812 回读 | 已装回读 56 件，行政读取接点本机 13 项通过 [C6158][C6259][C6280] | 真实持有人、工程登记、当次独立许可与四笔实际回执。开发主对手在上节，CG_S 仅同参诊断 [C6136][C6198][C6259] | 评分另批。届时 CG(F0) 未齐，等或舍由本人定 [C6136][C6391] |
| P06 开发 06，118 环境岗、241 原岗、统筹核 | 包内 15 件、包外 CL131 三件已核，现行启动接入本机验过 55 项 [C5832][C5878][C6513][C6516] | 缺 cl149_gate 独立发布与安装对应、解释器与两库的独立部署对应，尤其 h5py，另需 Wayformer 评分环境依据和判定进程内实核。已派接原启动末行 [C6328][C6330][C6513][C6627][C6763] | 先判定，再另批评分 [C4038] |
| P06 开发 07，同上 | 本颗 15 件已核，包外来源同步补 [C6077][C6081][C6216][C6763] | 共用版本同上。实际判定须先有 06 评分对账，另核本颗检查点、账本与控制 [C5934][C6627][C6763] | 判定和评分各一笔 [C4038] |
| MTR 开发 08，118 原出具岗与 241 装配岗 | 两句处置已签。12846 号于 14:32:53 完成十六件软件安装与读回，已接回部署清单，替身交接和拒绝例已核 [C5525][C6544][C6549][C6763][C6771][C6772][C6776] | 仍缺该版独立 Signature A 原据、实装对应、独立规范窗序、本颗 A1 与分组及登记匹配数。旧签字不含第 8.6 节，指定材料未查到另签件。总数不能替代匹配数 [C6533][C6627][C6763] | 已签两句保留。判定和评分分别报批 [C5525] |
| MTR 留出，容量岗、118 和接入岗 | 六账原样对上次双卷快照缺约 105.38 GB，尚未扣额外开销。另两处无写权。证书零方向已作合成隔离，仅缺依赖量，独立上界保留 [C6134][C6175][C6176][C6216][C6223][C6251][C6315][C6327] | 压缩率仅随另准的搬账量，按每卷核新实余。若旧副本可回收，仍需先核备份和实退，不预加空间 [C6134][C6175][C6216] | 需搬账按原手续，删除单批。留出构建、前向和接标签未放行 [C6136] |
| P12 AutoBot、Wayformer，统筹值守 | 运行中分别 13745.5 秒、13361.1 秒。工作进程高水位 11.477、12.768 GiB [C6701][C6705][C6709] | 各等本号真退核十九段和整树峰值，不用当前单进程数代最终值 [C5012][C6709] | 只批演练。真实读取逐格请批 [C4038][C5800] |
| P12 NDPNet，原保管岗和科研（十一） | 14:46 独享安装 55 件已核收。九类身份可按首读绑定在当次核，不等补历史签收 [C6642][C6655][C6683][C6754][C6757][C6776] | 原岗备五件控制、独立事件采集和部署回读，科研（十一）共用父及分配接点已交。业务未启动 [C6688][C6754][C6758][C6762][C6767] | 本次演练无需再批 [C4038] |
| P12 DenseTNT，原保管岗 | 14:38 独享安装 56 件已核收。控制已接，原磁盘手例少一块，保留失败 [C6639][C6672][C6683][C6746][C6751] | 原岗另核复查边界，并接原域真实父子退出对账。业务未启动 [C6752][C6760][C6762] | 本次演练无需再批 [C4038] |

资源已分格预批。每格一核、32 GiB，行政新增先按 64 MiB 与 64 节点，超额逐维上调，其他私域另算，已落不重扣。12852 号在 14:52:48 只核家目录可用量与计费状态，未证实统一有效额度。统筹和环境岗临发核同代实余、旧承诺与新增占用。任一格齐即发，双齐并发 [C6196][C6685][C6693][C6718][C6723][C6767][C6769][C6770][C6773]。

## 三　辅助 [C6223]
补充 04 与 A24 沿前表，未增加现场结论，相关工程不占主线执行权限 [C6200][C6204][C6223]。

## 四　前提及核对底单 [C1800]
第零步核原批、纪律、两技能第七版、人员及上列正文和相邻回执。未发现与本表批准范围相反的原据。后续派发、收件与实际执行分开。核对工具依自身设计读取绑定件。原岗私有证据不出域 [C13][C27][C1800][C4038][C5800][C6391][C6725][C6733][C6762][C6776]。
命令与文件改动底单分两段 431 加 39 项，扫描无破坏性命令词命中。未展开原程序内部和各岗各自会话。截点后仅本表及扫描、收件核实、文证与台账。本轮本机路径定位、字段与模板生成错误按原证留存，未用来发站。引用格式拒件保留，原请求不为修文重发 [C6455][C6525][C6530][C6567][C6624][C6721][C6734][C6735][C6736][C6737][C6738][C6739][C6740][C6777][C6778][C6779]。
241 行政观察的请求中，12836、12838、12840、12842、12844、12847、12850、12853 各 1 至 110 行，12837、12839、12841、12843、12845、12848、12851、12854 各 1 至 141 行。另三号 12846、12849、12852 分别 1 至 1079、41、89 行。各号元记录第 1 至 10 行、标准输出全件、错误流空，观察时点按各自元记录。两专属安装底单按原保护级核收 [C6549][C6638][C6672][C6683][C6693][C6708][C6709][C6723]。
独立补查子岗曾在一次 Select-String 命令中多列未点名的相对路径 cl1308_not_used_placeholder。该子句无可见输出，因静默抑错不能断言未打开。这条查证已停报排除，未重试。原命令、范围和输出见[停报记录](records/STOP_SCOPE_D_P09_DELTA_29O.txt) [C6424]。
SUPERSEDED-OK accept_mtr_install_pc29o.txt 只证本机辅助首错，原值说明和成功另版分别保留。上版本表仅因首错同源更新提示退回，本版补齐指向 [C6525][C6530][C6532][C6781]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C5012 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_ACTIVE_29K_r2.md | 3e837531e82324b859b26488758fee0a42ba4e9cdfd7afb26a66ebf9637887af
C5525 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_MTR_08_SIGN_29M.txt | 2dc269c712b500dd745d28e218f68949fead82ac8913a4082b24cfae727ba9a3
C5800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary_29n.json | 4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b
C5832 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\bind131_29n.txt | 6c828e0d7c9e88219346b580fa2b7c5a0d67f778a973c27958a77e5ff02d128c
C5878 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_BIND_AND_PREP_29N.md | 74f6c68806aef20d0b156072a22fe2eb3b953e4fc5bde1fd975dc8b6c3727287
C5934 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p06_later_29n\envpath\HANDOFF_P06_ENVPATH_29N.md | bbc0111f9cd1f70fddc39396815ae9e37851908bc764ecc55b6e269e84904fcf
C6077 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\accept_member_r2.txt | 087480af403712a3b735fcfdde4dd0c51368758266cb9324503a3dad69943342
C6081 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\env_and_disk_29n.txt | 4f956d705aa1821143e5b8b49eecc0c8e5b73445b038d8951a7a3cf9dbc5d596
C6134 | sha | T5\cl_mainline_second_use_20261226\NOTE_TO_COORDINATOR_50II_AND_HELDOUT_SPACE_20261229.md | 2bd514b205fd58b1e97e754ad6a9d6a0b3c1f0a2fe8e4729f69c0564bc1a29c5
C6136 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\signed_heldout_29n.json | 30f1d64fdc49ebc26f069d52fff8b696c4ff44b597236743c2daf1d65eb3de8a
C6158 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\check_real12832_29n.txt | 8eb38295c6c82f9f03d533904b98bb486ea47503027ec50bf829f4f65856c7e4
C6175 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\placement_n\PLACEMENT_ORDER_UPDATE.md | 8811b42d2cb88de9f22ed3a3ffac676f6ed97f7aa04d66f20ff0b50eab163a7c
C6176 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\placement_n\CLAIMS_PLACEMENT_ORDER_UPDATE.txt | 14af7a3bba552a13ce20d9a773d71781ca786c49639840a10376a9f8d6a9742e
C6196 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_BUDGET_29N.md | 60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945
C6198 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\HANDOFF_P09_ORIGIN_NEXT_N.md | 6715dcde0756b1e149597f58cf0035d162ac09efa404fc22c35b53def543342b
C6200 | sha | T5\cl_supp04_paired_futures_20261229\next_n\records\result.txt | 740f0982ce0a9d485f2e1c19d5a1c1b4b411cf3f4d2c16eca93912115ef9c9a3
C6204 | sha | T5\cl_supp04_paired_futures_20261229\next_n\HANDOFF_50II_29N.md | 7377b71193626f8708987ba003d58bfd664568ec4556f94af12b72617ac076b0
C6216 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\HANDOFF_FIELD_29N_r2.md | 4dd2e203c17600ecc65ae5dec92d2d5a422e502913f8f3bdaf552c99e907b949
C6223 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_STATUS_29N_r2.md | 149855fc4b37995d85723691d037f13c3617ce9b6df3ed52a6f4e581256f063e
C6245 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\CLAIMS_HANDOFF_WF_CG_DEV_29N.txt | 4630df4ad35ec7815301ba1f71376a069b357eb4cf8813f90230753b2d70e40d
C6251 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_29n_cg_direction.json | be0b87c0a60734103e13516c0522b29a2f63cda05a8421ba8761dfc5c8ca9b12
C6259 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\control_adapter\HANDOFF_P09_CONTROL_ADAPTER.md | e489708d97b5b5fe30f99d596b7f1f1de7862fc6f86f1e4b66cb29ab0b3d4501
C6280 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\control_adapter\records\first.txt | bd4387edeeaa8ff73bf76c4f229eb1fe7430b5bfa9e9e6d7b360330815930661
C6315 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\next_n\step_o\HANDOFF_JOIN_O.md | fbece5183c1f260262707176bcbcb3ef4b32b941ecdc00fb1814ef66f73e7f61
C6327 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\check_29o_bound.txt | b4aad27dc78f1621ccfba2abb7f3fc5a02c259153a22842bb9e993a45aa5a76a
C6328 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\HANDOFF_P06_SOFT_N.md | ae59dc5afc3c4878f59e8a9e9380883c8e6c628cdee64e0d7ec38a8f3d9e9920
C6330 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_CURRENT_BASE_AND_P12_MEASURE_29O.md | 6f4bc209a86de3e845eef8e2eb2f06f8302ed0f7c4dd4803718fb0e86b0eb3ec
C6370 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\step_o\HANDOFF_SINGLE_CG_29O.md | 481efadb0ba842457d12934630960777c94cb25ede7067f3945809ef8f5772e1
C6371 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\step_o\CLAIMS_HANDOFF_SINGLE_CG_29O.txt | 726f18617dbcf0d98203be8bb1b4bba49d17b6d1778761e60d1b94f3be30f56e
C6389 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ASK_P09_CG_DEV_ONLY_29O_r3.md | b6b497b739a36c5590b3367bf5b02e11d7f61c362e175054b46e03121ef3d370
C6390 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r3.txt | ba334d55518e17a73c747e7acfc270852c80a5f33fb8d5ba9688a1f71af96d92
C6391 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_CG_real_29o.json | 39c4ba35b2fdbea4eebca9f6c3c01a8ccd07cca00f8f484b446da900884b0760
C6392 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CG_DEV_PREP_AFTER_DECISION_29O.md | bb1cd75d1f713700acc92fcbd15bbfad0d10fc0116d24a8a607e86f068305833
C6393 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_CG_DEV_PREP_AFTER_DECISION_29O.txt | 9302fef8310a4ae587d66333a23638deec789142af3bd631c32f3b169b64171e
C6394 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\issued_cg_dev_29o.json | 78137003f9e7839fac9ec402107b015f784383c2104f0c2cb435365c4fecf0ba
C6424 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\STOP_SCOPE_D_P09_DELTA_29O.txt | 519a8a37ae980999d74f0c2eeec4c836b4e67a8612cec7e084f9b37f21dee9be
C6455 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\coord_prepare_path_29o.txt | 6de6326be3008d34a97cfea95d755f7e696528558e38ba172c33170339b64170
C6513 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\HANDOFF_P06_CURRENT_O.md | 1dcb2c4179fa45a53b1272d05285b70f7b6f935891866165edf74023d1e86897
C6516 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\records\accept_current_o.txt | ced43b9c950a7f334c70b45a1c34d8feabdca4b9d8aa9d291c13a6adf388a4df
C6525 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\accept_mtr_install_pc29o.txt | 4a655d6f8ceb861a6efffec4d7a22e0bdf78bbd7bdc582fc16430bc3b3358e95
C6530 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\accept_mtr_install_pc29o_reason.txt | 8c1559f7796af2f5728c57098302d26a219e8c16b57fcbe433b6f26d1646565b
C6532 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\accept_mtr_install_pc29o_r2.txt | b7389d8b930ad0d4c2ae5d23d26b1e46a36009bb8b2fcecfa4c319b650b803d2
C6533 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\HANDOFF_INSTALL_CONTACT_08.md | 5ae507c954d9df5a593f7c656bfc7df71bfc06714ed604a747898857d74f423f
C6544 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12846_10.4.42.241\stdout.txt | c0f4890832dd320cad942a5d017cb5414c9a45851e5de627f163a6e77a2e8b42
C6549 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\receive_MT08SW29O01.txt | 312925ab5986f00da9f3288d7de628b111cd2f403b6a9feab662036d4814c3a9
C6567 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\nd_29o_reference.txt | 6dc6e3cf9610e0017df028d36843078d1c1133a5c243a5818b039a8c58253186
C6624 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CG_DEV_ENV_ONCE_29O_r4.md | b26f6ee319734dfcc19023b23a02346df6cd9422f547c8ebbc5e8f7ed46f9330
C6627 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_PREP_LIVE_LINKS_29O.md | 71dab0e3cdd06edab71606e4262862c4d4160c4b21691e436d59461e08fde57d
C6633 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12849_10.4.42.241\meta.json | 08d68d4687a7712ff5f71562597bb9dcc247a746e7eeca7e424b16b61858936c
C6634 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12849_10.4.42.241\stdout.txt | a1523650499afa083c6efbe1e6f1d5690e45a09edcd65d3929441d3a468c8d47
C6637 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\check_env_12849.py | 1ce31004d86eb83036430f08f6cbca6ee597b743a680f6c7f753a40bef1d9df9
C6638 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\check_env_12849.txt | 7b0bee5861fe50e06c6e1daa572f68e4fbe9b03863c803cce2281b4585fd7461
C6639 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\DT_ADMIN_CONFIRM_29O.json | 1d3fe9e5e803cf952ae1e69e3c2cdc76f2fdcebd13c114a54f8d8c6333fd8633
C6642 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\ND_ADMIN_CONFIRM_29O.json | 29bce53ea9c4eaa1769ece281214a7e868ca44d047b96a9dde77db00d1cf012c
C6654 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\access2\holder_o.py | a1a9b22ed961b8f53a3f356f794eff4b97eacd50ed66381e6283bb07aee56f6a
C6655 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\RECEIPT_ND_SW01.md | b83e69d7d716681d54b239f34e63b7cfcc23261a8ee7e7274bb9657df94d2c6a
C6670 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CG_DEV_SOURCE_ORDER_29O.md | ba8a9efdb53f55c45d7f5d88a6fe45aad05c4d59e4b8a371c1ae79e207090988
C6671 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_CG_DEV_SOURCE_ORDER_29O.txt | a874d62b8f46aa51a927f1c28e835ef7fbead9516950dc4ef74a5a918d256bf8
C6672 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\ready2\HANDOFF_DT_29O_r2.md | 265f71110e954ca5754b9ee537289b33817291949fcc40732263243e44555e23
C6683 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\dual_install_control_o.txt | 706702174550b3991a779dc90e8f6c3952a1e18031a1ad257a2a889ee1e3a74d
C6685 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12852_10.4.42.241\stdout.txt | cf16e57520ab99fb32857db55b2e9959331021c6540638e23b8ccb0dd2895f88
C6688 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\HANDOFF_READY2.md | 6043648ac2f9b28a8b279b97b836729cf8b12a2ed64fb9e3097c9b2963da69e1
C6690 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\access2\HANDOFF_PORT_ACCESS2.md | 59e90265967c9699161ea97a292ee322ba28261a0a6fb94d147892fc88c84356
C6693 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\check_home_12852.txt | 32c6b18b23da24f72c5e68cbd6863ac39553cfd9b0cdea5897ac36442f81078c
C6695 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\env01\CLAIMS_HANDOFF_CGDEV29O_ENV01.txt | 4eeafe877d60b6dc38c723be35449c689415268e425300d559e82c882b41add7
C6698 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\ready2\HANDOFF_CG_READY2.md | face87e796ed81040e4309bd69d49c86c99a82cce8817371f15c82af5f7658b4
C6700 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12853_10.4.42.241\meta.json | ec7db923a53724d07c02ae00c95e76f4758c2c776ecc65c5d8d739ec3dd01514
C6701 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12853_10.4.42.241\stdout.txt | 49ae81615391ed690b9b5a38d984b15b294a9e92ba8749e65462211ff3dcf2e8
C6704 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12854_10.4.42.241\meta.json | ff85d947537d2bf7697a2d97fcdd351fd53b3c1237ff28c1953f1a2bd2eaab43
C6705 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12854_10.4.42.241\stdout.txt | bf9bde49249f4dd41b331eda74e4f08d7e1644614cd95fd5fc0dc27875370b8c
C6708 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_scope_29K_23.py | ffbc0223e3cf97e77a6768f821cd8fee30d613ecf73e059bd01c3be506788330
C6709 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\P12_scope_29K_23.txt | a340feede8f6194d92db9c0b59fbe205d9dcf4319c5438588c3ff7b8d31ed71e
C6717 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\check_pair_ports29o.txt | cc35cee1738d2ab8f924b93c4c86c94c6e040f9d58cebea9408b7274c16681fe
C6718 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_HANDOFF_BOUNDARIES_29O.md | 5bef7d1a67c87373914260620fb59132351e6210bf59893e08918cf9666f1d23
C6721 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\CLAIMS_PLAN_LINKS.txt | a6c5d7e6709f98a344a0fceefc84a5fcdc0432987a7bde7bcd42c4a193840cca
C6723 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\HANDOFF_P12Q_29O01.md | 3587955f138624d863b50fcbf27228cd284ec851f7019987a3f2f2d339cce50d
C6725 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\late_orders29o.json | ab507f9961e5961f6f7d9db706f4c1254de5202c228eb01cb2aeedf2097db443
C6726 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\HANDOFF_CG_ORDER2.md | f9ef3aea457c0b5660bc361ebd2304184e9544c94a536be546159f86827526c6
C6733 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\late_check29o.txt | a330e66184b2265ef4faa6499b0d2ef24fdc707efea379ab43576c0a8687fbc3
C6734 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\coord_29o_ops_part1.jsonl | 269206253bd01cf8f975b820981140fe7b708eef3fb1d01d4a7d4222075c03d5
C6735 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\coord_29o_ops_part2.jsonl | 4534d95a651772b87a6cc169f6dab1184ea5b35207c3cebb9805e74c990e95b7
C6736 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\coord_29o_ops_part3.jsonl | b99ffe23c9329c05dee363f005899be137c0c2d132fcc8d3257d94b603df0f75
C6737 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\coord_29o_ops_part4.jsonl | d0a055040fa44ece868e99bab0bf982ae452e10474509029fcf0f380ed3e0484
C6738 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\coord_29o_ops_part5.jsonl | b67d0b854a53ae6eac9b327725907542e127bdda6adc7cee9c4c8841c92c9adf
C6739 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\coord_29o_audit.py | b7dd906d913a73e5d913909dcd2579f871e51566f3abb87cd45ef8e7122d4fe3
C6740 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\coord_29o_audit.txt | a05799a515a3941ea2db6ad9b32e4f37a7e87ace3c407b07c00be735a607e532
C6741 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\child_o.py | 3e716f2f3196689fe3bbf69330f983092a1f7746d1dfa6e2a940ecf756c5cd29
C6742 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\source_batch.py | 11d986dafe67467751b269399d5b97c3c1552a8f0fb0b4bede6773514e383a60
C6746 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\ready2\records\room_pc.post | 9b143d9d740df06f47adea876ea171c0d9ad35115f27d7f64e2488a6ea577ee0
C6751 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\edge_check29o.txt | e4ef61e36b1e0fc4efb5945570c48f9560f7243decdaaac6a939dd3bdbaae429
C6752 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_LANDING_PORT_29O.md | e05909e8759366dbe0ce07905695242b4da26950921ca11a80ec93a71226db6f
C6754 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\landing_o\HANDOFF_FIRST_USE.md | 8a296ebc388a60bb3a8741d545592869c8a88edbd68df4a9d8d2cd77c8c1f0db
C6757 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\landing_o\records\check_l.txt | 22ec146943e6b3c97d23fc87df82d043aa8de3b53ba6fbeb3bf177cc1f27b6a3
C6758 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_ND_ORIGINAL_KIT_29O.md | f58e97f7b918c26d284e2c517f5d90d2197a2ae2678b2760c67f6f6ced2380b3
C6760 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\ready2\CONTROL_READY_DT_29O.md | 05dccc0cb5237c920d19cb45b875ee04ead8d36a1bd838d73e5f0a0827792f80
C6762 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\delivery_actions29o.json | 4b62042dff5e7e68d72a475c59171f499850784f4e575237b5f20d3b728b862a
C6763 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\HANDOFF_DEV08_LINKS_R2.md | bbada27ffb1669547167c12f5701066d3836c1765a66992cac3559c26d4bbef0
C6767 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\HANDOFF_BOUND.md | 0f19a35ab0f14792c9e8fd3d235b429750eb93799f29f479ef8db67c72f6d440
C6769 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\reserve_o.py | d04b4fddff03aaf9127b42379cfff1c5306652e894babef2c782f9c3459fa328
C6770 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\ALLOCATION_O.txt | 8cec0c203180113e8a1c6424280cebe5e1e97e44cc9f06429ae08965a1398df3
C6771 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\records\bind_receipt.txt | 9a1fc8cff47b69755dadd14fa12671961f8ce64e359d76050d8d0eaab5ea36dc
C6772 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\records\check_links.txt | 767a38a49332c46bf064c473a7eeda1821ee145c2acb045028384f5d5ec585a7
C6773 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\records\check_bound.txt | a21ee26ff5484b05b96c96ab77163a4af0b48a4810761ee9f822aae1dfbd5604
C6776 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\check_final29o.txt | a7c7df7bd8eafdefeaf7b8d55f1a253f7f9e8599d141ce5fb7c974d33c6e30f0
C6777 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\coord_end_29o.jsonl | 87673193bba627c2b4fe9e58155b248e21fcd07a4bed1d340a5198fb08444fe9
C6778 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\end_29o_audit.py | 35fe93931ad5c86df68d788c64b1a68b81a7551bc5de833140d728c1a43b63f1
C6779 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\end_29o_audit.txt | 4a36cb2abce96ebccfa9fe8adbd8f1c976253d99f51524daef7621345d371e45
C6781 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\PRIMARY_STATUS_29O_first_refusal.txt | 7eb868d44965bcff42c5b972e62cfdfcc211ed3ad044512510739a903674f027
```
