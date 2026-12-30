# 28D NW　Wayformer nuPlan 开发集 A04 历史接口与身份缺口 [C101][C102]

Tier 1 - 误把不同评测窗或不同候选池并在一起会改变范围表。以原域签收区分来源，本件只作本机定位 [C101][C105]。
Action: none
台北 2026-12-28 12:40。已定位全窗索引、速度、采集记录、车日和本模型替换动作的程序接口。未取得能证明本次可读、全窗有序支持等同且候选完整的原域凭据。现有普通文证不足以判定 A04 已交付或可直接共表 [C101][C109][C110][C115][C117][C119][N01]。

## 0　第零步与范围 [C101][C102]

派发和旁证均核原摘要、填时后绑定和末行通过。原便条第 22–47 行沿用指标和验收定义。第 20 行的旧总体由新答甲和派发第 9、16、21–22 行明确改为 nuPlan 开发集。未见与本岗新令相矛盾的普通凭据。NW 前单只定查阅范围，既有停点不动，未取原会话或旧拒件 [C101][C102][C103][C104][C105][C106][C107][C108][C126][C127][C128]。

## 1　能复用到哪一步 [C109][C112]

总表第 81 行仍将范围表列为待核证。行政索引第 6、10 行和 CL1015 的文档回执可定位普通三颗转换和 D2-B，不能证明本次历史缓存可读或已按新分组统计。未在本次可用文证中定位到同时覆盖全窗、实际可换窗、截断前对象数、严格低于 0.05 m/s 的分列、缺失与分位、固定格点、二维表和各量最高百分之一采集记录与车日覆盖的原汇总。先保留缺口，不把未证写成未做 [C101][C103][C105][C109][C110][C112][C113][C114]。

## 2　可交共用程序的定义 [C103][C115]

- **全窗和分组。** policy31/features_v1.py 第 274–287、314–328、392–405 行给出历史索引的 window_id、key.recording_id、vehicle_day、slot_ids 和 candidate_ids。全窗按 window_id 的 UTF-8 字节序，eval_windows 包含不可换窗，windows_index 只含可换窗。convert.py 第 45–60 行核全窗键唯一有序，core.py 第 67–97、118–131 行核录制只落一个车日和两种索引的对应。原始索引先转字典，若有重复可被覆盖，故须以原始有序名单另核无重复、无缺多、逐位一致。最高百分之一覆盖分别按原采集记录和原车日去重，不能以折或日期代替 [C103][C115][C117][C119]。
- **历史与自车。** features_v1.py 第 15、31–35、89–105、196–216、341–347 行给出 S0 的第 0 槽自车，历史 21 帧，索引 0 至 20，锚点 20，间隔 0.1 秒。S0 和外部候选分别用各自的 obj_trajs 和 obj_trajs_mask。位置取第 0、1 列，单位米，航向取第 33、34 列正弦和余弦。自车锚点无效触发原预检停止。按原口径 ego_speed_t0_mps 取锚点第 35、36 列两分量的模，单位 m/s。第 201–207 行上下文末两有效帧差分另有用途。速度三档以 0.5 和 5 m/s 为界，等号归高档，近静止另列。旧短历史补零不能移作 A04 缺失处理 [C101][C103][C105][C111][C115][C119]。
- **距离和导数。** 第 38–50、108–126 行的 dist_last、dist_min 取各对象有效位置到原点的末值和最小值。第 140–144 行的 anchor_dist 另要求锚帧有效。缺锚时，末有效帧不保证就是锚帧。二者也不能改成逐帧减自车再求距，或用第 148–169 行匀速外推最近距离替代。保留原定义和有效帧信息，末帧缺失约定交共用岗固定。现有特征未给出全窗的纵向峰值、最强减速、横摆角速度及侧向峰值。须有全历史与掩码，由共用岗统一差分、跨界角和短历史规则 [C101][C103][C115]。

## 3　实际可换性与最小前件 [C101][C111]

1. 本模型 K 为 31。历史合法池中，实际占用数为非空槽数减自车一位，L 为外部候选数，N 为占用数加 L。此式只在原槽和外部列表完整且无重复交叠时还原截断前非自车对象数。满槽但无外部候选仍不可换。锚帧无效候选的距离排名靠后，不能仅据排名删除或更改其动作顺序。nuPlan 留原数，不套用 WOMD 分组 [C101][C105][C111][C115][C116]。
2. 计划第 303–307 行及 features_v1.py 第 183–193、210–236、274–287 行给出槽满、L 为正、N 等于 K 加 L 的可换域。还须以实际合法菜单为证。convert.py 第 174–225 行核不可换窗无替换、可换窗候选唯一、占用槽号及对象一致、每个槽与候选的对应行唯一且齐全。原有 score_store_r4.py 第 50–66 行和 native_scores_r4.py 第 12–45 行只作身份对照的源码出处，本次不能调用评分读取来补证。缺菜单身份列未知，不按数量、是否有正收益或其他模型推定 [C111][C115][C116][C117][C121][C122]。
3. **交原开发历史缓存和动作身份保管端。** 先核原开发用途、历史专用来源及加载版本、原全窗有序签收、窗与录制及车日映射、三颗各自对应的候选与合法动作核验凭据。common.py 第 20、46–50 行和 assemble.py 第 52–66、88–109 行有特征绑定，convert.py 第 271–282 行另存缓存来源。特征绑定本身不能代替原缓存同源证明。原域如已有纯行政签收就沿用，无权或缺项即留缺 [C101][C117][C118][C120][N01]。
4. **接入限度。** features_v1.py 第 281–287 行先调用外部 load_window 才筛返回键。未在本单核到该读取端的历史隔离证明、原件签收、可读权限或可指定的个人持有人。不得打开混存件再取历史。仅当原保管端确认身份与权限、共用程序合成验收和当次原域手续均齐，才具备后续归约条件。对外只交汇总 [C101][C103][C105][C115][N01]。

## 4　前提和命令留痕 [C123][C124][C129]

依第 18 行，共用程序验收归科研（11）。本岗无另列科学验收项。仅运行一次 python -IBS -X utf8 cite_nw.py，退出 0。附本轮命令底单及 records/citations.txt 原输出，逐件标明前提、背景、工具。28 件为普通源码、方法、行政文件和工具。所附 19 条本机命令及辅助定义中，列明的破坏性或现场命令头均无命中。前两条据本轮输入照录，其余取自本轮工具调用记录。扫描不覆盖解释器内部。截点后仅在新目录新增底单、留痕、正文及回执，核本机摘要并由原 v6 工具按设计检查绑定。未运行应用、读实物、读旧档或接站，无现场命令与读数。未获原件见第 3 节，未为缺项另查目录 [C101][C123][C124][C125][C129][C130][C131][C132][C133][C134]。

```claims
C101 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md | d0795d032a6209bad063ea8baeed10f31bb9b062847ebd293fe7c1fe4e18255c
C102 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.txt | 5fcdad5589ce6377e2714f05bbdca17de026345fb4077303bcf8d1d624e91ff3
C103 | sha | T5\cl_mainline_range_table_20261224\NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.md | 1ba0d3576973573575ca2867fae170ca9f993340ee853397d1b592ab587b00fc
C104 | sha | T5\cl_mainline_range_table_20261224\CLAIMS_NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.txt | dc63a752b72a89f0ca8b952ba2ab0a2ce7d8ddd7f3c1b76fe5dc7c01720eef67
C105 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_A04_diagnostic_28d.json | d97dc02f01f1483523ef3f017c8268e33d032e14e1ae60f9409692219587045d
C106 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_AUX_NUPLAN_DEV_INDEX_20261228.md | 9a54bd49a04d012526c36e33b6114721ef1e7b29d10de4c9ce230d22b0f045c7
C107 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_AUX_NUPLAN_DEV_INDEX_20261228.txt | 07e029c1c37a874dc38e6870f77377f180153b5b509731c28062e78ef1d8a389
C108 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\aux_nuplandev_28.json | 5562c7e7e2cbe9c93b16fa361c6cc2091de366af24289682cfb9545ed9beee38
C109 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_REGISTER_20261228_r3.md | 7eda3b6e6b11f958e31435579448e8510af800a70184c4e298ccc2a99d5c2001
C110 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_AUX_REGISTER_20261228_r3.txt | e7868b1bd9464116ce487c827ac6ca1779ffe16f875383aa990ca2b1c567928c
C111 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C112 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\ledger_locations_aux28.txt | 25f5ee7b09fed74ff846486928fad45d8a6aeb369e6c71692da6b3e8268748d3
C113 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\aux_ledger_add28.txt | 62ac2c5b6c4a237a1d4e2d7100615f66fd256d4be8966f8eb1af77d3429f0d0f
C114 | sha | T5\wayformer_posttraining_ports\policy31\cl1015_convert\CLAIMS_REPORT_CL1015_WF31_CONVERT_r2.txt | 969f9b6c6c44a627dfc9f3f7debdbf20c69fd2b363d57d8891faadb98e681f7f
C115 | sha | T5\wayformer_posttraining_ports\policy31\features_v1.py | c3ddc603dcdf54f1e73695b4a4056bbdbffebcec1ffee9166ffe9fe5a7aba9e3
C116 | sha | T5\wayformer_posttraining_ports\policy31\contract.py | f3abcc321cd2749ce61c7ec45a743916cbd60dedbced1aed65f4b84093aaa5b2
C117 | sha | T5\wayformer_posttraining_ports\policy31\convert.py | 031c4bd5cc435553be85546567f43679e14f4a9260bd789d2df0196ee20544ce
C118 | sha | T5\wayformer_posttraining_ports\policy31\common.py | 9d29275ec4eb41a03832110871870c0d26f5584f977cc8c3ce0dd4fc57528881
C119 | sha | T5\wayformer_posttraining_ports\policy31\core.py | f8c4fcd6e4c10e4a1bdd8719660ca3ab8b6c180f178ea001e369d7f690abfc50
C120 | sha | T5\wayformer_posttraining_ports\policy31\assemble.py | abf4168400a9d90d2f6c3f0b5b654513c6a89911fe413c02e0bb502c3665aec1
C121 | sha | T5\wayformer_posttraining_ports\policy31\cl1012_r1\score_store_r4.py | b9abfa665e7d39a7fa382e19e0b282649d277546b6305242048d23e6938bf6fd
C122 | sha | T5\wayformer_posttraining_ports\policy31\cl1012_r1\native_scores_r4.py | 93d6981dd738cc4baf7a4795c3d45fd66f73d7a5603611d10b7262b39a37a639
C123 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C124 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C125 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C126 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C127 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_aux_matrix28.json | 1acd744353c8153b761c1d742d4c60ca760dd8a7aefe7d8d1eebcbcd894df76b
C128 | sha | T5\cl1347_coordinator_20261226\HANDOVER_TO_CODEX_COORDINATOR_20261226.md | 07a108e8a30ffd4f92bd0712907a2e15696e4ec3fa5498996655a41254edeaa1
C129 | sha | T5\cl1331_wf_nuplan_142\range_a04_28d\SCOPE_NW.md | 78961191467fc33d55c76129eb1f63f7b88dc639a0f2bb1b688f346af24bcb4a
C130 | sha | T5\cl1331_wf_nuplan_142\range_a04_28d\cite_nw.py | f04b13a224450121ece1d80db6519cf59a7c47bd22948e3da3a51a0e23e34925
C131 | sha | T5\cl1331_wf_nuplan_142\range_a04_28d\records\inputs_nw.json | 29892ee9a756037c512f369a02bb2beeba44138c7e668067ad5aed3196beaa42
C132 | sha | T5\cl1331_wf_nuplan_142\range_a04_28d\records\citations.txt | b00ff5beca728afba1d161a8930c8ea5bbe38ff02ef2714e38ad13d1fbec96bd
C133 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 1 | contains "research-core 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
C134 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 2 | contains "research-analysis c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
N01 | nocode | 只报本岗现有普通文证与缺项，实际签收、历史输入权限及后续手续均由原域和统筹核定。
```
