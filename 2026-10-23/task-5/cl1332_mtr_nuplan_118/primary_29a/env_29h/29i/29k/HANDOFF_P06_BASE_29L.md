# P06　29L 第一支安装证据交接 [C6600][C6601]
Tier 1 - 若混同现场安装候选与独立认可，后段会失去有效基准。仅交原证，保留独核与后续许可 [C6650][C6651][C6652]。
Action: none
台北 2026-12-29 12:04。118 原岗的 241 前台短口已交还。原号 12803，实发一次，原口和远端均退 0。交统筹独核 INSTALL_CANDIDATE_ONLY。无新增请求、第二支、部署、评分、标签、共用试验日志访问或支出。P12 原两笔未动，双卷与后四笔各自按原批 [C6650][C6651][C6652][C6653][C6669][C6670][C6671][C6680][C6707][C6712][C6717][C6718][C6721]。

## 0　第零步 [C6600][C6601][C1800]
按第 07 版两技能及 v4，step0_29l.py 核正式件、相邻末行和填时 SHA-256。preflight_29l_b.py 核全单 16 个摘要、原任命、29K 交接、原账号及脚本，原 98 项和统筹独核只收原证。前件与本次第 2.1 节单次放行相符。未见事实矛盾 [C13][C27][C4038][C5180][C5181][C5186][C5188][C5189][C6602][C6603][C6606][C6607][C6654][C6655][C6656][C6657][C6658][C6659][C6660][C6724]。
原岗以统筹本次前台独占交接、本会话记录、原口编号和本岗未用记录核对，未见撤回、重复或冲突。未另查站点和其他作业。预核草稿 preflight_29l.py 未运行。运行前发现它会把生成检查脚本时的源码字符串误计作发送，原因留在 records/preflight_origin_29l.txt。实际版逐项标记本地提及，继续核直接执行，前提与预期不变，首轮输出 records/preflight_29l.txt [C6604][C6605][C6606][C6661][C6662][C6663][C6664][C6665][C6710][C6653]。

## 1　验收和原始记录 [C6412][C6413][C6414][C5186]
方案沿 PLAN_29K.md 和既有手例，98 项原证通过，未重验。原核对脚本 check_29l.py a64834d5fcbceeda93b0287667b95339450907d3083ae5b76faa5076cf3de26a [C6609] 的输出 records/check_29l.txt 283bc13f44f489bc92a6f7d95386898edd83726e7539f1e87f0542a2ca927bb1 [C6614] 只核本次已存记录。计入须原号、原路径、时窗、实发字节、原两流、真实退出与完整单帧均符合。不能用本机退出替远端退出 [C6666][C6667][C6668][C6669][C6670][C6671][C6672][C6673][C6674][C6675][C6676][C6677][C6678][C6679][C6698]。
原始命令在 T5 为 `python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/P06_BASE_29K.sh --timeout 90`。台北 2026-12-29 12:01:06 受理，12:01:07 退出，编号 12803。实发请求 e39495d184dab9764d5fab7cf427ca0f93f65e50f0bb2b23f9293abfdea5bde7 [C5182]。原始请求本机记录 request.txt 89f15aca57804139a6f114eee91e7082db0f41f934c5db5268680bf5a7622d3c [C6610] 仅由 LF 转 CRLF 造成字节差异。原 meta.json f45b55e65d32594e44f7287496abf4f28766d11cd21f0666c0e7ee6c7421c9c3 [C6613] 保留实际发送的 LF 摘要。原通道执行摘要和终端尾行见 records/return_29l.txt [C3895][C6608][C6668][C6669][C6670][C6671][C6672][C6673][C6674][C6675][C6720]。
原证根 T5/cl131_post_seed2_tools/phase_b/ssh_log/12803_10.4.42.241。stdout.txt 2c2d8c1ab6b0e74c34ee4438e68b94c0cddaed38b940a637250a6473cdc22374 [C6611] 为单帧 4153 字节，stderr.txt e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 [C6612] 为空，均与元记录一致。保留原件，未将标准输出复制为独核件或真实装载请求 [C6676][C6677][C6678][C6679][C6719][C6652]。

## 2　只交首支候选 [C6651][C6652]
本次为开发 01_s06_f3，主机 newslab-server-241。解释器别名实址与锁定程序相符。Python 安装头文件为 3.10.22，NumPy 安装记录为 2.2.6，h5py 为 3.16.0。原程序对两库指定入口与元数据及 NumPy 原扩展核 RECORD 中的摘要、长度与覆盖。本次只读安装文件，未导入两库或业务模块。回传解释器一件、模块六件、安装依据六件，共 13 个不同路径，路径与实址相符 [C6680][C6681][C6682][C6683][C6684][C6685][C6686][C6687][C6688][C6699][C6700][C6701][C6702][C6704][C6722][C6723][C6614]。
- 与现有摘要相符的七件为解释器、NumPy 入口和原扩展、cl149_gate、cl131、cl131.common、cl131.scoring。包外四件只说明与前次字节一致 [C6689][C6690][C6692][C6693][C6694][C6695][C6696][C6703]。
- h5py 入口、解释器头文件、两库各自的 METADATA 和 RECORD 共六件，核本次路径和摘要格式，未把本次观测当作此前独立锁定值。请统筹依据原安装与部署来源独核。尚未取得真实加载见证或审批结论。无本次列名缺件，未作其他位置存在性判断 [C6691][C6725][C6726][C6727][C6728][C6729][C6688][C6697][C6652]。

## 3　前提与破坏性命令扫描 [C1800][C6615][C6616]
原样附 scan_29l.py 4d73932417f211ede2d4b04f05f71859aa062ecde64a7d3a3407e4d8f8e42a34 [C6615] 及 records/scan_29l.txt bc715560fc820b3be073f17bc25f4090d5d4afa68e20c18d93827e0f45989050 [C6616]。本人会话从本单首次定位字节 205937832 至快照长 206342184，共 16 条工具输入。第 8 行词面命中为阅读技能的检索式。第 14 行为唯一实际通道调用，第 20 行为扫描代码中的名称。无其他站端调用、文件删除或进程操作 [C6705][C6706][C6707][C6708][C6709][C6712][C6718]。
底单分第 0 节前提、验收与第 1 至 2 节原证、第 3 节扫描、背景及工具。第 72 至 77 行列完整命令、请求 1 至 183 行、原输出第 1 行、空错误流、元记录 1 至 10 行和实际时点。原包装器依设计建本人调用目录、写回请求与双流、元记录、追加索引。未打开共用索引内容。按会话与文件名提及扫描，手补动态路径、工具内部读及快照后文证、摘要核对。未做操作系统级追踪 [C6710][C6711][C6712][C6713][C6714][C6715][C6716][C6717][C6718][C3895]。

SUPERSEDED-OK ssh_log.py 本单只认受理号 12803 所用的原口，其他站点程序无关 [C3895][C6600]。
SUPERSEDED-OK preflight_29l.py 核前未运行的首稿只供对照，实际核对取 preflight_29l_b.py [C6604][C6605][C6606]。

```claims
C6600 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_BASE_ONLY_29L.md | 2a41a2f2b1f427f337f31f89a967f1f150db1231f8becac0f655c2f244b78a3b
C6601 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_BASE_ONLY_29L.txt | 96cc36ed70d265c0f0ccbad58cfcafd45fb4be3f0bf58e345e22a544223396b5
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3895 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C5180 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\HANDOFF_P06_29K.md | a6ba224f5f0dd807575491ef3ccd460403685819484554732d3ad5e3c6cefe36
C5181 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\CLAIMS_HANDOFF_P06_29K.txt | 6c04330c17abdaee76163fff447708c8bf21e1b917027b4d78fdc9af492a5df4
C5182 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\P06_BASE_29K.sh | e39495d184dab9764d5fab7cf427ca0f93f65e50f0bb2b23f9293abfdea5bde7
C5186 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\accept29k.txt | c547cf1e8d25c29c45f9d74f543a0f1a2e87207f6f757b5b121da147adef3509
C5188 | sha | T5\cl_mainline_coord_resume_20261226\takeover\verify_29l_base.py | e234125f7112a7cea80c56a3dd38fdc89f4afce6fa010aca1aff746efdb73251
C5189 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\verify_29l_base.txt | b04a1ea7d745fa1b5a17b8fad988711bdd0d78557ba5ef5a49fb0494feed104e
C6412 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\accept29k.py | 2a0e98bc89badb9e8651782ad9d198f2ec9ab247e5489fba82b3ee39e36d8604
C6413 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\PLAN_29K.md | e257d6584f3aded01ac31bd6132d31abf0d25fb878da7938b766ccdaa39dc6de
C6414 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\CLAIMS_PLAN_29K.txt | 6d261b8af0d8fb0ae83374730062d3246f2ad084db51fb84c05be30abd5dbfec
C6602 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\step0_29l.py | 29033721454d6b3976d1555c794960128981d58d0fac6b75c11e8b050b1e971a
C6603 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\step0_29l.txt | a7d1927e93795ecc6b3c825e0edbe3fc5febd8c4505a0c678d25e15609a2445f
C6604 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\preflight_29l.py | b33a4bcd9c1689947bf92b52dbc67036cf678f33414b91d57b9580c8dbda6740
C6605 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\preflight_origin_29l.txt | ba6c53ff2485b9db318d52235ce409f2b81ee70c44c3d3b5867e40a2af5301b3
C6606 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\preflight_29l_b.py | 90cbbfafd9155f8ffc0f6540a5e317dec9753ef759b8bb1c508cb09d8ee6ed5e
C6607 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\preflight_29l.txt | 123dda6983f8f08991403fa4903d093b94c99890b48c8de4014b26e72747ca28
C6608 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\return_29l.txt | 734960dcf6682fe90bd681fbe9d133cb5ab2f74a6a9a9e60f8d8542083aa6d51
C6609 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\check_29l.py | a64834d5fcbceeda93b0287667b95339450907d3083ae5b76faa5076cf3de26a
C6610 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12803_10.4.42.241\request.txt | 89f15aca57804139a6f114eee91e7082db0f41f934c5db5268680bf5a7622d3c
C6611 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12803_10.4.42.241\stdout.txt | 2c2d8c1ab6b0e74c34ee4438e68b94c0cddaed38b940a637250a6473cdc22374
C6612 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12803_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C6613 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12803_10.4.42.241\meta.json | f45b55e65d32594e44f7287496abf4f28766d11cd21f0666c0e7ee6c7421c9c3
C6614 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\check_29l.txt | 283bc13f44f489bc92a6f7d95386898edd83726e7539f1e87f0542a2ca927bb1
C6615 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\scan_29l.py | 4d73932417f211ede2d4b04f05f71859aa062ecde64a7d3a3407e4d8f8e42a34
C6616 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\scan_29l.txt | bc715560fc820b3be073f17bc25f4090d5d4afa68e20c18d93827e0f45989050
C6650 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_BASE_ONLY_29L.md | 4 | contains "之前受理本段一次"
C6651 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_BASE_ONLY_29L.md | 6 | contains "仅第 2.1 节的完整安装候选"
C6652 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_BASE_ONLY_29L.md | 6 | contains "无安装认可"
C6653 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_BASE_ONLY_29L.md | 2 | contains "原 P12 两笔长连接保留不动"
C6654 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\step0_29l.txt | 4 | contains "last observed RESULT: PASS"
C6655 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\step0_29l.txt | 5 | contains "draft sha256 after fill"
C6656 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\preflight_29l.txt | 42 | contains "number observed 16 expected 16"
C6657 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\preflight_29l.txt | 57 | contains "earlier appointment observed True"
C6658 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\preflight_29l.txt | 61 | contains "old acceptance observed RESULT: PASS"
C6659 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\preflight_29l.txt | 66 | contains "ACCEPTED_CHECK 21"
C6660 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\preflight_29l.txt | 73 | contains "original account observed True"
C6661 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\preflight_29l.txt | 95 | contains "prior original invocation identifiable observed []"
C6662 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\preflight_29l.txt | 99 | contains "unused next observed True"
C6663 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\preflight_29l.txt | 101 | contains "No withdrawal received"
C6664 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\preflight_29l.txt | 105 | contains "after appointment before deadline observed True"
C6665 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\preflight_29l.txt | 108 | contains "RESULT: PASS"
C6666 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\accept29k.txt | 132 | contains "TOTAL PC cases 98 unique 98"
C6667 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\accept29k.txt | 139 | contains "RESULT: PASS"
C6668 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\check_29l.txt | 27 | contains "P06_BASE_29K.sh --timeout 90"
C6669 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\check_29l.txt | 28 | contains "wrapper exit observed (True, 0)"
C6670 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\check_29l.txt | 29 | contains "#12803 host=10.4.42.241 rc=0"
C6671 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\check_29l.txt | 36 | contains "number host real exit observed (12803"
C6672 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\check_29l.txt | 37 | contains "2026-12-29T12:01:06+08:00 2026-12-29T12:01:07+08:00"
C6673 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\check_29l.txt | 38 | contains "on time observed True"
C6674 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\check_29l.txt | 39 | contains "request wire observed"
C6675 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\check_29l.txt | 40 | contains "file CRLF rendering only observed True"
C6676 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\check_29l.txt | 41 | contains "stdout bytes digest observed"
C6677 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\check_29l.txt | 42 | contains "stderr bytes digest observed"
C6678 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\check_29l.txt | 43 | contains "stderr length observed 0"
C6679 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\check_29l.txt | 48 | contains "single canonical frame observed True"
C6680 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\check_29l.txt | 50 | contains "kind observed INSTALL_CANDIDATE_ONLY"
C6681 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\check_29l.txt | 51 | contains "01_s06_f3"
C6682 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\check_29l.txt | 53 | contains "host observed newslab-server-241"
C6683 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\check_29l.txt | 55 | contains "python installation header observed 3.10.22"
C6684 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\check_29l.txt | 57 | contains "numpy lock observed 2.2.6"
C6685 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\check_29l.txt | 59 | contains "h5py-3.16.0.dist-info/"
C6686 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\check_29l.txt | 60 | contains "six modules observed"
C6687 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\check_29l.txt | 61 | contains "six installation records observed"
C6688 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\check_29l.txt | 62 | contains "distinct objects observed (13, 13)"
C6689 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\check_29l.txt | 65 | contains "python prior bytes observed"
C6690 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\check_29l.txt | 68 | contains "numpy prior bytes observed"
C6691 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\check_29l.txt | 71 | contains "h5py observed"
C6692 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\check_29l.txt | 75 | contains "cl149_gate prior bytes observed"
C6693 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\check_29l.txt | 78 | contains "cl131 prior bytes observed"
C6694 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\check_29l.txt | 81 | contains "cl131.common prior bytes observed"
C6695 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\check_29l.txt | 84 | contains "cl131.scoring prior bytes observed"
C6696 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\check_29l.txt | 91 | contains "native prior bytes observed"
C6697 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\check_29l.txt | 108 | contains "expected no approval or deployment conclusion"
C6698 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\check_29l.txt | 111 | contains "RESULT: PASS"
C6699 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\P06_BASE_29K.sh | 129 | contains "sha256="
C6700 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\P06_BASE_29K.sh | 131 | contains "seen==set(files)"
C6701 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\P06_BASE_29K.sh | 138 | contains "python_alias"
C6702 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\P06_BASE_29K.sh | 151 | contains "PY_VERSION"
C6703 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\P06_BASE_29K.sh | 157 | contains "continuity checks only"
C6704 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\P06_BASE_29K.sh | 162 | contains "INSTALL_CANDIDATE_ONLY"
C6705 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\scan_29l.txt | 2 | contains "205937832 to snapshot length 206342184"
C6706 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\scan_29l.txt | 8 | contains "Tier 1"
C6707 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\scan_29l.txt | 14 | contains "direct command True"
C6708 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\scan_29l.txt | 20 | contains "direct command False"
C6709 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\scan_29l.txt | 23 | contains "call count 16 lexical flags"
C6710 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\scan_29l.txt | 69 | contains "First preflight draft never executed"
C6711 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\scan_29l.txt | 70 | contains "No index contents read"
C6712 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\scan_29l.txt | 72 | contains "One submitted command"
C6713 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\scan_29l.txt | 73 | contains "request.txt lines 1-183"
C6714 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\scan_29l.txt | 74 | contains "stdout.txt lines 1-1"
C6715 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\scan_29l.txt | 75 | contains "stderr.txt lines empty"
C6716 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\scan_29l.txt | 76 | contains "meta.json lines 1-10"
C6717 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\scan_29l.txt | 77 | contains "observed 12803"
C6718 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\scan_29l.txt | 78 | contains "No further station requests"
C6719 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\check_29l.txt | 45 | contains "stdout bytes 4153 lines 1"
C6720 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\return_29l.txt | 2 | contains "10.4.42.241 --script"
C6721 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_BASE_ONLY_29L.md | 6 | contains "短口即还"
C6722 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\preflight_29l.txt | 76 | contains "isolation observed True"
C6723 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\preflight_29l.txt | 78 | contains "standard only observed"
C6724 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\HANDOFF_P06_29K.md | 18 | contains "P06_BASE_29K.sh"
C6725 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\check_29l.txt | 87 | contains "header observed"
C6726 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\check_29l.txt | 94 | contains "numpy.METADATA observed"
C6727 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\check_29l.txt | 98 | contains "numpy.RECORD observed"
C6728 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\check_29l.txt | 102 | contains "h5py.METADATA observed"
C6729 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\check_29l.txt | 106 | contains "h5py.RECORD observed"
```
