# Wayformer nuPlan 第 7、10 项签前复核与代码索引

Tier 3 - 连接标签时遗漏登记字段可能无法补救。本件仅汇集本机证据和待决范围。〔[C03] 173、185、297 [C04] 331〕
Action: none

SUPERSEDED-OK after_host22.py 后写的 after_host22_test.py 是独立合成测试，按摘要加载前者。执行候选使用前者，测试不替代入口。〔[C53] [C54] [C55]〕

**第 13 项仍未签。** 原 [INDEX22.json](../INDEX22.json) 和 [SCOPE22.md](../SCOPE22.md) 已撤回送签，保留原字节。本件不产生执行权。按总表 ⑤、原台账和主线复核追到下列补件。此次未接站、未列读留出、未看开发 P_diff 输出、未开封。241 新根未见和 142 原岗未建根的证据边界沿用主线复核第 8 行。本次没有正式留出结果。〔[C01] 307–320 [C02] 6–14、39–45 [C09] [C10] [C47] [C48]〕

## 签前应写清的决定

1. **历史来源。** 沿用 CL1128 第 12–19 行限定的训练录制覆盖。场景归属与 m0 共用索引，不能声称逐训练锚互证。点名 CL999D 原 241 单件 /home/thsxw/cl999_ho7b_decision/transfer/list_ho7b.csv，原 CL999E 标志、属性表、既有独立枚举三元组和历史紧宽命中来源。实际资格仍按新写入逐窗逐位核。原资格、历史命中、当次资格分开留证。〔[C03] 339–343 [C04] 231–253、331、349 [C08] [C24] [C25] [C26] [C30] 21–25〕
2. **A13 的最小缺件。** 开发日期可用原 CL999E 同一缓冲。跨城训练日期需要原端经授权从 [C30] 第 23 行唯一训练登记按原摘要认证，仅投影去重日期、来源摘要和录制数，或交等效的同源认证投影。受托端核验，PC 不接明文。原重叠总数只用于校验，不能回填。旧 AutoBot 同城处置仅作历史对照。O18 同城同日仍单列。〔[C03] 36–37、322 [C04] 124–130、248 [C30] [C31] 8–42、96–124 [C70] 10–11〕
3. **修订 03 拟议处置，尚待采纳。** 仅正式账，逐窗原序 128 动作，尾批 1–128，不补行、不跨窗。建议本次不建单行证书账、不在唯一连接给证书评分、不出任何证书界或衍生输出。修订第 87 行把三项留给 7b。若另选证书须先改相应范围、实现与预算。〔[C07] 7–8、86–87 [C04] 331、342〕
4. **容量与保留。** [C59] 第 32 行按每颗 4,235,606 个动作估算。三本正式账及历史沿 [C58] 第 61 行预算，另列 241 的 H5、程序、临时空间与日志。S3 跨窗暂留每动作六路前 30 帧 xy 与六概率的原 float32 副本，按 366 × 4 字节计，三颗约 18,602,781,552 字节，另计逐窗目标、索引、计算副本及重抽内存。这是净载荷估算，不能当整机峰值。逐动作 Top1 若另留 float64，三颗估 101,654,544 字节，需明定用途、留存期和受托位置。现版仅在同次内存使用，不自行长期保存或补读。〔[C04] 331、342 [C05] 25–27 [C39] [C43] 47–74、107–121 [C58] [C59]〕

## 证据何时取得

| 时点 | 已有依据和仍待实核的事项 |
|---|---|
| 签字前 | 逐项列原件、适用版本、声明、范围及预算。主机版本看 [C17] 与 [C18]。241 以 [C19] 的 64 件为准，使用 port241 222b86ee… 和 phase 0e5b94b2…。142 的实际入口按 [C22] 第 7–12 行和 [C23] 第 2–7 行取适用部分。旧文件同名引用只作沿革。新增分析与收尾见下表，未装入旧 INDEX22。〔[C02] 43 [C04] 333–347 [C20] [C21]〕 |
| 签后，任何确认输入之前 | 受托端按原记录核三份首次成功、分臂拟合与参数、特征列、版本及时间戳。保留 ACCOUNTED_DECLARATION_ONLY 的证据边界。核 own_base 的 MANIFEST 和 33 件，三份历史锚和其余当次取证分列，不以折外选择代替。按实际时间封适用分析代码、摘要、合成凭据。登记提交时间、开发回执时间、本机修改时间不可移作新封存时间。〔[C03] 66、173、185、297 [C04] 330–345 [C11] [C12] 81–107 [C13] [C14] [C15] [C57]〕 |
| 受托构建与独立比较 | 241 同次保留全录制、车日分组、场景与起点、时钟、资格、逐键原组名及两侧 30 位、城市请求和建成数、失败原因与覆盖。先核原序三元组摘要，逐键比原场景资格与新掩码。缺多或错位停止，不取三颗交集补齐，不按枚举行号盲配。没有完整记录的阶段标未得。〔[C04] 349 [C24] 40–78 [C25] 68–103 [C26] 23–40 [C37]〕 |
| 实际前向及回传 | 先核现场环境、服务、阶段签发及有效余量。142 GPU0 指定同一 MIG 允许共享，显存满足当次实际需要即可。241 的依赖证据不能代证 142 的传输环境。每颗真实退出后把原授权、access、done 三原件在同一密文通道先交 241，先验原链再收正文。两端闭合、PC 双退出和读回在执行时核。正式服务、设备当前状态及真实传输未由合成证明。〔[C02] 24–32、43 [C17] [C19] [C21] [C22] [C23]〕 |
| 无标签封存，早于唯一连接 | 三颗共同键与原账顺序、窗口 ID、候选与动作物理行、批次、六路顺序和概率、首选、速度与车日、门和阈值原格、弃权与未定义、五参照、难度和切点、M2 图、匹配与缺额均须保留。四标志与紧宽键、全图与日期投影一并封存。source13.bind 接原 CL999E，Host 接核验过的 wf-exposure-22。两个同名参数不能互换。〔[C04] 331、345 [C15] [C26] [C27] [C28] [C30] [C31] [C32] [C33]〕 |

## 连接标签和附加核对〔[C04] 331、344–345〕

| 接口 | 本机验证过的范围 |
|---|---|
| 主表及支持 | [C37] 及 [C32] 补件按原账本窗口 ID 处理并列。实际合成赢家和供体发生变化。19/44 切点、旧 26/52 整组及单点反例已核。保留全集和独立分母，损失缺失只影响相应对比，四标志逐侧按自身有限支持核显示条件，联合三态计数，紧宽各自仅剔已证命中。〔[C03] 50–52、163–165、318–322 [C04] 245–253 [C16] [C28] [C29] [C38] [C60]〕 |
| P7 与 A13 | [C39] 直接消费同窗动作损失，H_cv、固定阈值、强制 G_direct、G_direct、P_del 和精确随机替换分列，强制项仅诊断。无合格日从覆盖表核。A13 按原全集构图，车辆或日期连接，按边数核 150/92/1。错图只缺块表。跨城日期三值或，另报城市、截尾、中位数、影响日、窗等权和正收益份额。合成三颗四量逐项对上原点值。〔[C04] 81–95、124–130、177–179 [C30] [C32] [C34] [C35] [C36] [C40] [C41]〕 |
| S3 | [C20] 内 writer/base_dataset_provenance_cl133.py 第 591–604、695–705 行已按预测中心负航向转成局部坐标。实际须按已核组同取目标前 30 帧 xy 与掩码，避免二次旋转。用同一三颗原生预测、速度、车日与窗口 ID，按 06、07、08 对应序号 1、2、3，转 float64 计算。自身和供体双口径不借 M2。仅隔离 S3 计算异常，主分析身份与顺序照验。S2 与 S3 共用样本，S4 属开发侧。〔[C05] 13–27 [C06] 69–71 [C19] [C25] [C42] [C43] [C44] [C45] [C46] [C60]〕 |
| 四项预测 | 使用 [C53]，先让 Host.finish 不带回调完成，再由原服务核实私存成功，最后在内存以 [C49] 核同录制两项及 H/J 两项。按原严格方向、完整支持和五档边际处理，无新带。三颗各 101 窗样例只能核前两项。另造全格样例核后两项及不等支持。附加核对异常时主件排序摘要不变，主件保存失败时不触发核对。此次只模拟持久化。〔[C47] 207–209 [C48] 88、92 [C49] [C50] [C51] [C52] [C53] [C54] [C55] [C56]〕 |

暴露重训、安慰剂和 T3 沿原范围排除，不列为本线前提。不存在据此重启前向、补读、跨站发令或新增统计带的权限。〔[C04] 231–253、329 [C05] 27〕

## MTR nuPlan 独立进度

06 的 F3 只拟在原回执后同次另留匹配支持原生均值和计数，含失败时能否留取仍待明确。失败仍停。该量不能充当开发全集 S0。正式评分为另一用途，保留先正式后证书的原顺序，首次增益延后、同次半径和证书描述仍需按原条款处置。07 的 118 GPU1 候选按本次实际增量检查，七作业预算与权限未签。以上仅本机合成，未占用 WF 设备，未等待 08 作非标签准备。〔[C01] 315 [C61] [C62] [C63] [C64] [C65] [C66] [C67] [C68] [C69] 153–155、167、169、177、257〕

```claims
C01 | sha | T5\cl_mainline_board_20261222\MAINLINE_BOARD_20261222.md | 281ae9341ae52be08c63a6c7be6043d0c03ecdf70a7a8b3ec708d94b6f8a3189
C02 | sha | T5\cl_mainline_operations_20261222\WF_AUDIT_1049_r3.md | a064bbdefa35a339b32b70576132553a87bac42f69ab7631c4344ab9857f8ac8
C03 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C04 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\plan.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C05 | sha | T5\wayformer_plan_amendment_01\AMENDMENT_01_WAYFORMER_NUPLAN_v1_0.md | 756e5335b1564ba310a140b7e929b4215e99ac495313c93bc7ecd18902d0a1df
C06 | sha | T5\cl785_wayformer_amendment_02_r4\AMENDMENT_02_WAYFORMER_NUPLAN_v1_0_DRAFT_r8.md | 691d068a77959d0f8af11b3aa20df9128c1965eb468341e6821b940abe64fb0c
C07 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
C08 | sha | T5\cl1128_gate_wf_e1_mapping_and_what_it_proves\GATE_CL1128_WF_E1_MAPPING_AND_WHAT_IT_PROVES.md | 1d1f6d2857a9038404fc7508f75a3390ea01fc8efa6713f37b319ab33ce9e6e7
C09 | sha | T5\cl1330_keyan10\wf\approval22\INDEX22.json | 55fd2b090abc193a38a0383bf633f30549bb33cde4b535dd4451e1211012d21a
C10 | sha | T5\cl1330_keyan10\wf\approval22\SCOPE22.md | 022bdba8ab9ba35e222abc1ab7ab08987f2be065b1791854f667a50ec03073a8
C11 | sha | T5\cl1330_keyan10\wf\approval22\desk22.json | 9b0b270a050f58c2661561e05f91bc2640b0341303feacbe1229fefe4a024b48
C12 | sha | T5\cl1330_keyan10\wf\approval22\desk22.py | 31e4f2e08a92452fcaf07f1c9958ed3f8d00c6e5453cb6ac2c11b86b321cce8c
C13 | sha | T5\cl1330_keyan10\wf\approval22\archive22.py | 38f7449df427e3e95233a755171937ebb8e469b8ef077361bf4d5d33f45ffa7a
C14 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\wf\nuplan_apply_pc\WF241_OWN_BASE_CATALOG.json | c5f56c9bc4e241d1d71f334624e3a61cdcb2a13b63b1678bd470c786e90f4fb4
C15 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\wf\nuplan_apply_pc\ref22\REF22.tsv | 117a6251a962ccf81341bff15a88263b7d0548bed60170baa91c6cf860bd7fb3
C16 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\wf\nuplan_apply_pc\ref22\TIE01.txt | 8185de7e74be3ab2a635a53db03d3f84b0d43add17178e3af5382e578571d618
C17 | sha | T5\cl1330_keyan10\wf\approval22\addenda\ROLES22.json | 2ee41dca0e27f79b2c4e5bd7069ada5de35de6d605f6d64c59fb55f3daacbaa3
C18 | sha | T5\cl1330_keyan10\wf\approval22\addenda\roles22.py | 74c50580f3ddb97f5903b5e747330673659c8f2fbf30d8f25199c1647fe06daf
C19 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r2\COLD.tsv | f0b3c3104d35562a306a6e0efb1c874ee8cdafef2bfe2cf677f1c86d1f80b13d
C20 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r2\COLD.zip | 7bb54e976aeafb17fc8869d349c752fefcd537884431463710f959287e3b02bb
C21 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r2\trust241.py | 1bdd7b0a33af1931ea2e007c4e024201d93984d6e26948062e75b9b7b8a597bb
C22 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\r2\PINS.tsv | 1259e13b744110a9e74d91ebd31eb5b391dfb13e97735633ace276b0f423b0a0
C23 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\mig142_pc_r1\site142_r3\INDEX142.sha256 | f07b85ebf79a2363732fe83eb948388674b91913c55e486f8735e9a95739f842
C24 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\reference241.py | b8e96f57db5dd40f6acb5bb91b0cf5bea4da774eb887ae2eacc7b35c53c70b98
C25 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\build142.py | 0cda383a1bdc5d94848072ff084ba098d40a29f12ad659d59c43b6a4cd92d44d
C26 | sha | T5\cl1328_wf_origin\nuplan_item7_pc22\projection22.py | a37b5fc9696b3f49d89d165807c6b0c00818f91b99694352ca7076f7d78f54cb
C27 | sha | T5\cl1328_wf_origin\nuplan_item7_pc22\to_stage22.py | f9572557b1c868dcc2a3b556db862d5e84cc8f42f0738f543dc907707c0ba26f
C28 | sha | T5\cl1330_keyan10\wf\approval22\addenda\exposure_r2.py | 585f2397b415137682ef28c75fd2198ab0a430b273a5cd76ccfed3bbd64e7302
C29 | sha | T5\cl1330_keyan10\wf\approval22\addenda\check_r2_02.txt | 6cd007bb6f38b64a9200adf07ae902111e52ef836d89c19ac63308b9f2403975
C30 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\a13_pc\A13_SOURCE_r2.md | c559739d499d4acbbc1e8ef41c43c17f29c94b73359053ff1453523e5b5e48d2
C31 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\a13_pc\source13.py | c437660405b6e48e7c9d39ed9ec143f095dde54250e4521ba83dadaa0035b0ad
C32 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\a13_22\BINDINGS.tsv | b29ea0e5fe870209186a200fa38273d1e3e63d3ad4dd43fd8c41478e50b66edb
C33 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\a13_22\host13.py | a82f64752f660d659525c6e183928bc806c8d47fa9e3d33f86238609770c2d38
C34 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\a13_22\a13_r2.py | a404e831c864c3e16a11dc0c73ac124dbbde6d1f995926f3d2c1687bebb3dc38
C35 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\a13_22\run01.txt | 6b43e679b8b56d08d4bb34eefe107b37e38e1e516adbc3db78a35413fdb1d308
C36 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\a13_22\edges01.txt | 9884fe94b3ae8fec266e9583d17f32dbaa7f811959182daca794f40535da70f5
C37 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\audit22\BINDINGS.tsv | 7a46237f55d9a969d131169a591144d35e0598312ead7d03bf2229b006f6f408
C38 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\audit22\boundary02.txt | bae1d5dc1729b5cc8dd10c5a742aada59cc9e3333a19e5b14c13a373a6381ec1
C39 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\wf\nuplan_apply_pc\p7_pc\p7.py | 5fd547dccac625fa5c3438f5344d56f69feed6237f68becced18f604930d6499
C40 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\wf\nuplan_apply_pc\p7_pc\FLOW01.txt | 0642aa021e6a983b152964c014add6f08d8da2fdb44179f8903efa8d24ab8d98
C41 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\wf\nuplan_apply_pc\p7_pc\EDGE01.txt | a570109cde39ecb46fd9493d3333f49846d0c19e0d6857b0e8e852dca5462066
C42 | sha | T5\cl1328_wf_origin\nuplan_s3_pc22\r3\BINDINGS.sha256 | ea80bde2042311559b41c6bc2c9e8169b243116cd0a51463d0edd785906c9c61
C43 | sha | T5\cl1328_wf_origin\nuplan_s3_pc22\r3\same_pass.py | 0ad630ae77707e0c5f335529980bc46bd7364c89400c7f46062609b863aecb7c
C44 | sha | T5\cl1330_keyan10\wf\approval22\addenda\s3_isolation22.py | 6ab6288562b078ed1c7fecfa9259d3c095db7c0c1333878dbd7a6389ee8ace7f
C45 | sha | T5\cl1330_keyan10\wf\approval22\addenda\isolation02_log.txt | 23692daa2b3d349855a4001ae436d18b87f39cd574a6b382604320a148a8b21c
C46 | sha | T5\cl_mainline_operations_20261222\WF_S3_REPLAY.txt | 0baceeed14045d029f3d2a7f51af1fb8ac4f9fe00327db5888252d2d0db66322
C47 | sha | T5\cl_mainline_selection_note_20261221\SELECTION_NOTE_20261221.md | 69db356b40bea267a9f0865c30b8f81982b8eb37579390dfdbedd51420f64c33
C48 | sha | T5\cl_mainline_synthesis_20261221\ledger_positions.tsv | d65060b74490305ece463d961469a1619bf2e6483bf0ed37b67c9b7e16ee982b
C49 | sha | T5\cl1330_keyan10\wf\approval22\addenda\predictions22.py | cc9e3df254954e8965db1dffaa185e50ed16758c6ae0dd29e16066ea84be4e00
C50 | sha | T5\cl1330_keyan10\wf\approval22\addenda\test_predictions22_01.txt | f1812c1bd67734c620e8d395ad1e1a4fe4c886ffa9978394723a56c087ae3c64
C51 | sha | T5\cl1330_keyan10\wf\approval22\addenda\positive_cells22.py | 83a649256436434adff75a44a26702a68a81e906c20d61714dea2016afc32ae5
C52 | sha | T5\cl1330_keyan10\wf\approval22\addenda\positive_cells22_01.txt | 08527865311b0d0737a7ce1065b1ecbf05f8e4dae8b4e455a039078c053f6b42
C53 | sha | T5\cl1330_keyan10\wf\approval22\addenda\after_host22.py | 93a594dfb6490ac82a44be362474c541eaf8b3059a9287d4221636ed7d1f472d
C54 | sha | T5\cl1330_keyan10\wf\approval22\addenda\after_host22_test.py | 949a10e0a8d6b18b781954606c191be2871a4b4564a8b6483956d6fc950e11c0
C55 | sha | T5\cl1330_keyan10\wf\approval22\addenda\after_host22_01.txt | ea5ff50d0ad1cc62237600bd270fde9d846d7dc532ea398b8c6a7c422d550041
C56 | sha | T5\cl_mainline_operations_20261222\WF_SYNTHETIC_COMBO.txt | aacd6e4c523b58ee95ad2b3113e9db111e659d8e06d4caae737ab93856ca8650
C57 | sha | T5\cl1330_keyan10\wf\WF241_RECEIPT_r2.md | 612f6c8dcfa465b254dff36dfe5b93021344540810793d066f13be969196d9ce
C58 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\REPORT_CL1206_GATE_SUPPLEMENT_r2.md | ef5e392410df17f9585aff64016b1b3f82ae7d1c08963584e3965722e30ff6b1
C59 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\REPORT_CL1206_FIRST_r3.md | f9f284d3fc131df76d9310a76b8e46f38ad5d6927f5e809775f2e01c9c3b41c4
C60 | sha | T5\cl_mainline_operations_20261222\S3_P7_JOINT_PC_R2.txt | 87e1d4d0864bff3952f93f56027a45108f8af8f3425b573443dab085f5d7088a
C61 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\pc_accept01\PRE_F3.sha256 | cdb2f4879858ff99e0d41a951a911a7a263f3352787b1a026d94aaa3a83f0a98
C62 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\pc_accept01\PRE_SCORE.sha256 | 702b754c933e593c40cb1f0f0f18d4b83e7f9fd5f4d71ef18de07e662477876e
C63 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\pc_accept01\PRE_07.sha256 | fda7c930f30cb0ef2f18427e9646d6a815817bfea69801db9a0cc805ff336061
C64 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\pc_accept01\RUN_F3.txt | da25ec413336991568f75610b42a7c7604872e20f3023d4571cecc67391da479
C65 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\pc_accept01\RUN_SCORE.txt | 8c5765f784e80e0d2daae1aa7a2c4033df55df6362e21e39a5858a164cf35aab
C66 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\pc_accept01\RUN_07.txt | 913433c4adc8c2972de40907aa5849fbdd0e174cea2d3838d219ac6c6a0cd5e9
C67 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\resource07\BOUNDARY_07.txt | ca01b22bc35892bf20a74fd83709262b52bdb9ee27780475616784b7c68efab1
C68 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\SCOPE_MTR06_PC.md | abb8aae8c105c74a19892634efb7cf1a4018b168fffa4c49d15836ac16253bd2
C69 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C70 | sha | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_05_CL999G.md | 13a2a6b1a3a66fea4682d88d30250c9a5a4ac90ccb958decfbd761a8c86f1e35
```
