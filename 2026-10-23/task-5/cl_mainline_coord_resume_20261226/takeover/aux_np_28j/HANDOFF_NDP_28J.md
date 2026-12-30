# 28J NDPNet 原写出接点与三项交接追查 [C01][C12][C17]

Tier 1 - 把源码约定当作真实交接会误开后续步骤。本件只交程序映射和本机手例 [C01][C03]。
Action: none
2026-12-28 22:58 台北。输入为点名的原程序、行政件及虚构结构，写入仅限本机新目录，无现场和实件操作 [C01][C27]。

## 第 0 步 [C01][C02][C14][C15]

派发和本岗前提核符，四份相邻回执末行通过且填时后摘要一致。沿第 07 版与核对纪律 v4。处置按较新的四项决定第三节，旧表状态不覆盖该决定。W15 原停点保留，不追十窗，N2 的 07、08 仍按未跑登记。未见本岗工程理由与原文冲突 [C01][C02][C03][C04][C14][C15]。

## 一　从原签发到实际移交仍差哪一步 [C03][C07][C10][C11][C12][C13]

- A04。CL1118 原核验第 89–93 行限定 S0 和名册。T1 候选第 194–211 行先记逐窗有效性，再只对有效窗追加速度和历史。第 245–252 行按资格筛回行序，第 327–339 行的逐窗字段白名单未直接列锚速与历史。不能从这一路导出全池锚速及历史。下一跳是原输入构建岗同批原序与全池历史、锚速来源，以及主视图接收岗的资格对应 [C03][C10][C12]。
- A05。合同第 71 行把可比范围限定在最终计分窗及候选门内。旧辅助程序第 79–93 行按 14 槽重排，不可直接当 K31。候选第 333 行有 U32 和动作名，第 419–426 行的补表分支允许在主交接后单独失败。两处均不证明等次数行及同分母已交。下一跳为实际 K31 成表端及其接收岗的同批行与分母登记，不能以动作总量推算 [C03][C07][C11][C12]。
- A20。科研（11）交接第 50 行指到的候选在第 327–351 行把逐颗元记录与行、部件绑定。第 359–376 行要求外部运行时，先取得 paper_summary 接收函数。第 397–409 行先 private 写出，再 runtime.accept 逐颗接收并由 accepted 回验。第 415–419 行另有同次论文表确认。可请统筹按同一配置绑定分追逐颗接收登记与汇总接收登记，后者不能代前者。程序没有给本岗实际部署证明、移交号和具名双方，不据缺证断言未生产。原锁未动 [C01][C03][C12][C13][C27]。

## 二　新接点与适用边界 [C05][C06][C07][C08][C09][C17]

- W16。CL1180 第 25、32–34 行区分共用零幅输入与全帧核对。r4 第 84–88 行虽给零幅流设默认档，第 493–494 行仅写截段。原输入共用和短段产物都不能补原判、V、配置或实际改版签发。新接口排除零幅和主账，不改此门 [C04][C06][C08][C09][C17]。
- W17、W19。[bridge.py](bridge.py) 的 arm 保留 r4 第 63–65、84–88、370–371 行的原档序和短名，原序接入 28I 时转十进制字符串。layout 按第 112–136 行逐槽或联合排列。N2 要求调用方提供原 actions 四元组，保持其序并去 O，不猜合法动作。check_keys 核逐窗动作键和落点键的重复与覆盖，不假定数据库遍历序 [C06][C07][C09][C17]。
- r4 第 402–428、447–459、474–507、514–524 行区分全池流序、选窗后位置、每项一次模型调用、分窗分臂提交与末尾合计。check_timing 可单核目标臂，允许其他臂轮转。投影可分开核，不要求其他颗到齐。没有据此给后继程序推断批界 [C09][C17][C18]。
- W18、W20。project 对解码元信息、生产回执和独立清单投影。wire 返回新的两个字典，直接供原 assess 使用。新件只补本颗本臂身份及引用，引用约定为同一摘要标识。已有记录冲突则报缺。只有另交同身份、同引用的库存声明才复制明确的证明字段。未补造许可、登记、完成或封存，不改变原范围。仅核结构一致性，无法认证独立来源或原动作集合本身 [C05][C06][C09][C17][C18]。

## 三　验收与命令底单 [C16][C18][C19][C20][C21][C22][C27]

[计划](PLAN.md) 先定，首轮新接点 55 项观察符合预期，退出码 0。计划、两份新程序及原接口摘要运行前后一致。只调用旧接口接手例，未复跑旧测试。详见 [首份输出](records/checks.txt) 和 [执行记录](records/run.txt) [C16][C17][C18][C19][C20][C21][C22]。

[前提与尾段补录](records/register.txt) 覆盖步骤、命令和未自动记录项。[扫描](records/scan.txt) 来自本次保留的第 1–20 条 shell 输入及四份脚本，不打开旧会话文件。工具按自身设计读入列明依据 [C23][C24][C25][C26][C27]。

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PARALLEL_28J.md | 50e2011539102ad3d02f1ae22912b78db26aff5102c9eaee505d04de375160b8
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_PARALLEL_28J.txt | e697e81efcf715ab1a7f1d2e26cc32142fbba352ae413940c068ae0fe7ba2408
C03 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_51_OWNERS_28I.html | 68e090368e586dd8a27763f276cd0ca23699c5cd91836c90d15abbc5a52635df
C04 | sha | T5\cl_mainline_coord_resume_20261226\takeover\FOUR_DECISIONS_28I_r3.md | 6a09a4ffc3f0ab538f15eee76a248e2fd56d1e0f1ea447ad52e64c9e50532d77
C05 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ndp_ready_28i\HANDOFF_NDP_READY_28I.md | 898ae8c5b5ff60459359da71f6810d8bf1d4366aae65a05175bfa461130fbbce
C06 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ndp_ready_28i\ready.py | 8c6b591ef95ccbb239e68608876cd70e4fe3abc4361ae85b5ae61b07c5f0990a
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C08 | sha | T5\cl1180_dispatch_243_next_ndpnet_zero_n1\DISPATCH_CL1180_243_NEXT_NDPNET_ZERO_N1.md | 375cdb490de0605ec562b301a8c2229af6c2af819d82fe7882dd98ac45a6b688
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\code\n0_ledger_r4.py | b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461
C10 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\verify.py | 4bad2bdfb7bde81aa5c5cf4f021ce43f91c3118de0a65de587eed94fde6b2e54
C11 | sha | T5\cl436_womd_reader_implementation\code\womdr\items18.py | 0d06e9c3d0bf69a2d6643596bd19456eee9ead89a7b390dab67e021122a1cb3a
C12 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 267040b9982aa3a2ed48eb5225f96023666e97c41abd241f13a9a7b59d922d6e
C13 | sha | T5\cl1329_keyan11\b2_1226\pc_ndp_first_binding_1227\HANDOFF_NDP_FIRST_BINDING_PC_20261227.md | a3edc87c3987c263240ef1a98ee72253184fdb6ea88b756ebf00d1d543be3d5a
C14 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28j\pre.ps1 | 29f6659766c1319a4be017de85680765404fddd149fe1176ba367a6d1ee98669
C15 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28j\records\pre.txt | 519683ecc16bb5b343713e3d0b28376084698deade14d738f344382735616904
C16 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28j\PLAN.md | 653a03ba37d55332e0aa3e729d5c922f3df3f3dde869a7964cb65ae6164fe022
C17 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28j\bridge.py | 4559e8a8184e1402ec7b3f41104cec63ae4aff1aa1d351bd561cd6ab4d9ca05a
C18 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28j\checks.py | b43d8c3db2eebcfaf77f35872b9f09ae6f99e5508888648e7958fe07d5da2398
C19 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28j\records\pins.txt | bc7edf1188be14e2c35e157b562dd7e2e2462036194dd3c5603183c4b641c663
C20 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28j\run.ps1 | d4a5c495d068bc24c9eea58dc3b0429e941116e15ae60f4598a79f777d2e4467
C21 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28j\records\run.txt | 8140c953b2adc191603f1d50c787ca7d0a8906bdd13c67f7dd6ca02888e03d21
C22 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28j\records\checks.txt | 0bf8e3d06b233605ed8d8dd4aa9097ad98d235467a678b9c0d4ab9c544ed2e45
C23 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28j\scan.py | 2af1ec35cc3185b578c96fee7bd5c140e916212bb9b114869e502fb2945cb3bb
C24 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28j\records\commands1.jsonl | 142e3e0f499828e67f65a1b79792968c6c55bb261acfeaea5b05a46ac036e442
C25 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28j\records\commands2.jsonl | ae73b98b74cd69d38b46c0a55ad94e2b0e373fc17d183cedbe6bfbd5c71a054b
C26 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28j\records\scan.txt | 5471b3f9c2b7b75752cdee9ef0f0ce0fc91a94dccbe5b774311213727ea7bede
C27 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_np_28j\records\register.txt | c0f77cc20de6fc289f5db3a828eb9bfa3c070a73ec3766b26ce3fe140bbc1475
```
