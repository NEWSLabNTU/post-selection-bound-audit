# 29Q 第三项 程序端停止报告 [C7301][C7328]
Tier 1 - 软件清单在目标平台的字节不符，原请求禁用，原件留存 [C7301][C7324][C7325][C7328]。
Action: none
台北 2026-12-29 22:41。**补充分析，非登记终点。** 本机首次跨平台装配验收退 1，停在软件清单核对。当前包不可交作部署。无取号、现场写入、实读或实验。未重跑，未改预期 [C7328][C7329][C7331][C7012][N01]。

## 0　第零步与范围 [C7301][C7302]
先核第三项及共同条款，派单及相邻回执两份摘要、填时后记录、末行 PASS 相合，派单 25 项零标记。第七版两技能和 v4 沿用。本岗原件清单 49 项、含本单 9 组回执相合，未见与申请条件及派发理由矛盾的原证。其他格不核。原 Windows 连接拒绝未重试 [C7310][C7311][C7312][C7313][C7314][C7012][C7013][C6978][C6979][C7141][C7234][C7235][C6391]。

## 1　只读定位与工程边界 [C7317][C7320][C7321]
以原 18 份软件为底。原组表、原持有与独立监督引用保持。首次装包前对照原 worker.py 第 251–263 行，在另版补原解锁摘要、颗号和非草稿核对。未用的持有及构包初稿保留。候选含同一地址与占用事件、原解锁、原域独立排他、描述符五元组、原组表交付与见证接口。其有效性未通过本次验收，禁止作为已获权、已运行或已核收的交付物 [C7232][C7233][C7264][C2034][C2037][C6512][C6181][C7310][C7316][C7318][C7319][C7320][C7321][N01]。
本机 Windows 构包退出零。20 件源码及一份清单共 170389 逻辑字节。候选请求仅为原错定位，未执行。持有人、独立装载、当次实权、跨进程持久排他、实际部署、独立监督、撤读及归档仍未证，终态不作当颗启动前提 [C7301][C7324][C7325][C7326][C7327][C7331][N01]。

## 2　原计划和首拒 [C7315][C7322][C7323]
先定范围及 37 项正反例。脚本 46f4cd769cf9270f15d2748c27f823c3956df53a8e14da1762a2867b2ca8f260 和计划 c98622f3a3f5e8e49376134552570261705f40488d08e913b811a50e8bf21333 均在首次运行前固定，退出后未变。WSL 在核对请求所含 20 项清单逐件来源后，exercise_q2.py 第 157 行触发原解码核对。host_q2.py 第 94、82、71 行报 RuntimeError software manifest。未进入模拟写回、受托交接或任何计划内反例 [C7322][C7323][C7328][C7329]。
清单第一行 root 是反斜杠路径，源码 host_q2.py 第 77 行以 str(ROOT/CODE) 随打包平台序列化。Linux 同一源码按正斜杠取路径。第 82 行要求清单字节完全相等。修正口头初报行号，第 76 行为前一条件末行。首错影响部署件，按 A6 停。本次仅定位，未按自用工具例外修复。建议经统筹解除后在另版中只固定清单根为 POSIX 表示，保留原判据、原错和对照，另目录装包验收 [C7317][C7325][C7328][C7329][C7330][C7012][N01]。

## 3　前提与扫描 [C7331][C7333]
[本岗记录](records/commands_q2.json)含第零步至首错静态定位的 24 条本机命令及 11 批本机编辑，前提底单 93 行。命令 23 为本次验收退 1。命令 24 只读原字段及调用栈。原样扫描无破坏或远程命令候选，扫描退出零仅表示命令已核 [C7331][C7332][C7333][C7334][C7335]。
人工补核本机动态编译仅至原装配器模块。未执行嵌入请求、原工作者或文件交付。解释器及库、门按设计读件、末段扫描与文证本身不递归扫描。无站端编号或新的实物缺件判断 [C7321][C7322][C7328][C7331][C7333][C7334][C6405][N01]。

SUPERSEDED-OK JOINT_LIVE_SOURCES_29Q.md 本轮第三项及共同条款 [C7301]。
SUPERSEDED-OK CLAIMS_JOINT_LIVE_SOURCES_29Q.txt 本轮填时回执 [C7302]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 原停点范围 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 第七版技能索引 [C7013]。
SUPERSEDED-OK HANDOFF_HOLDER_29Q.md 原组表交接已收不重跑 [C7232]。
SUPERSEDED-OK CLAIMS_HANDOFF_HOLDER_29Q.txt 原组表文证 [C7233]。
SUPERSEDED-OK native_dev_q.py 原组表解析原字节 [C7264]。
SUPERSEDED-OK ASK_P09_CG_DEV_ONLY_29O_r3.md 原申请范围保持 [C7234]。
SUPERSEDED-OK CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r3.txt 原申请文证 [C7235]。
SUPERSEDED-OK junction_o.py 同一监督单入口 [C2034]。
SUPERSEDED-OK PORT_JUNCTION.txt 监督接点约定 [C2037]。
SUPERSEDED-OK gate_all.py 本次门的确切版本 [C6405]。
SUPERSEDED-OK common.py 历史分域守卫 [C6512]。
SUPERSEDED-OK STOP_CL812_DIAG_29P.md 原 Windows 连接停件未动 [C7141]。
SUPERSEDED-OK owner_CG_real_29o.json 原条件同意 [C6391]。
SUPERSEDED-OK worker.py 原解锁和持久预记的顺序 [C6181]。
SUPERSEDED-OK basis_q2.json 本岗实际使用原件索引 [C7310]。
SUPERSEDED-OK zero_q2.py 本次本机原据核对 [C7311]。
SUPERSEDED-OK step0_initial.txt 派单回执及原摘要读数 [C7312]。
SUPERSEDED-OK initial.txt 原据核对输出 [C7313]。
SUPERSEDED-OK initial_rc.txt 原据退出与脚本摘要 [C7314]。
SUPERSEDED-OK ACCEPT_Q2.md 新增验收边界 [C7315]。
SUPERSEDED-OK live_q2.py 首稿未装包保留 [C7316]。
SUPERSEDED-OK host_q2.py 本次清单生成及核对源码 [C7317]。
SUPERSEDED-OK compose_q2.py 首稿构包器未执行 [C7318]。
SUPERSEDED-OK REVISION_Q2.md 首次装包前补原守卫的原因 [C7319]。
SUPERSEDED-OK live_q2_r2.py 首次装包采用的持有端原件 [C7320]。
SUPERSEDED-OK compose_q2_r2.py 首次实际构包程序 [C7321]。
SUPERSEDED-OK exercise_q2.py 首轮验收脚本 [C7322]。
SUPERSEDED-OK PLAN_Q2.tsv 首轮验收原计划 [C7323]。
SUPERSEDED-OK install_only_q2.sh 首拒请求禁止发送 [C7324]。
SUPERSEDED-OK MANIFEST_Q2.json 首拒软件清单只作定位 [C7325]。
SUPERSEDED-OK compose.txt 首次构包记录 [C7326]。
SUPERSEDED-OK compose_rc.txt 首次构包实退 [C7327]。
SUPERSEDED-OK cases.txt 首拒未改输出 [C7328]。
SUPERSEDED-OK cases_rc.txt 首次验收实退和原件摘要 [C7329]。
SUPERSEDED-OK diagnosis_q2.txt 原清单字段、原函数及拒绝栈 [C7330]。
SUPERSEDED-OK commands_q2.json 本轮本地调用记录 [C7331]。
SUPERSEDED-OK scan_q2.py 本轮命令审计工具 [C7332]。
SUPERSEDED-OK premises_q2.tsv 逐件前提分类 [C7333]。
SUPERSEDED-OK scan_q2.txt 扫描原文 [C7334]。
SUPERSEDED-OK scan_q2_rc.txt 扫描实退及摘要 [C7335]。

```claims
C7301 | sha | T5\cl_mainline_coord_resume_20261226\takeover\JOINT_LIVE_SOURCES_29Q.md | 2e20834dc08c465aca24c6e27d41f02a0069e8e487cd42c1c3ce0bdf0ebb8d0a
C7302 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_JOINT_LIVE_SOURCES_29Q.txt | 5d4bdfad336777bc3bd0b7358338c99504296f9bc6f690327721d8748d7f3f22
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7232 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\HANDOFF_HOLDER_29Q.md | 8f291ff997198c0f1bc0b47a423609b2a60d5e402db1a771b172c0eafc324abd
C7233 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\CLAIMS_HANDOFF_HOLDER_29Q.txt | db05ccc909127bf771f42947abe3c67b63f85ae444f94ab8f68742b6d889eb64
C7264 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\native_dev_q.py | 98a08261b26be3489194770341597eec0aee7acf7d32562c3f0419714ebf58a1
C7234 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ASK_P09_CG_DEV_ONLY_29O_r3.md | b6b497b739a36c5590b3367bf5b02e11d7f61c362e175054b46e03121ef3d370
C7235 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r3.txt | ba334d55518e17a73c747e7acfc270852c80a5f33fb8d5ba9688a1f71af96d92
C2034 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\junction_o.py | 4686837e3d6e2ccb287c47debf01eb5392bfe6ed6b835e7603f3b871fbd3967b
C2037 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\PORT_JUNCTION.txt | 02206e7c8d3ba8488732bfd920e8363314322da5af45595653768be3b07336de
C6405 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C6512 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl131\cl131\common.py | 26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa
C7141 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\diag_p1\STOP_CL812_DIAG_29P.md | 4bd65dca1e0716ebf5cb37ef9610cbf3b02f531724540ad380bb379d139f37fc
C6391 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_CG_real_29o.json | 39c4ba35b2fdbea4eebca9f6c3c01a8ccd07cca00f8f484b446da900884b0760
C6181 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\worker.py | 15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30
C7310 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\basis_q2.json | 5370206c41ce8d266918bf5f9a04d0915fb98bb79aaf240ed3a93dece5f59e5f
C7311 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\zero_q2.py | 37120fe73747c4fa11eefef384838c4649d3f4947cc003c8a1c4d7723df25a5e
C7312 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\records\step0_initial.txt | 9472213a2c347cafe5273c264a4247a507c2c61aed4bf29be33bbfdb10e7524a
C7313 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\records\initial.txt | 766873a31afdbfac97386c14967f80f0651c007881afecb769d8080f90e50c05
C7314 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\records\initial_rc.txt | 11d2744784585a9901079012e6f57361159cf77d444bfbad64c4c0c51195bb9f
C7315 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\ACCEPT_Q2.md | 308a0cde584f032e946fe17daf7a290ffd60260c82362c13fa45d0304000fb7e
C7316 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\live_q2.py | 1f45e916bf3445d1eb1a6bfd776498ee64736e3321c6838f0f25871b428c6a00
C7317 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\host_q2.py | 4d576c2e0750334b93ef085311dca61a1078a0a0eca4311c7d502d3a63e65125
C7318 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\compose_q2.py | c3f148bd983cea9585478d7c63f3f9da28a0f65628819985702792c057c4d42c
C7319 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\REVISION_Q2.md | 31cd09ba85325cb59c744880e35a5c354780bf6fad8552d17f241d5e8c0b5af9
C7320 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\live_q2_r2.py | 590fe712bab04ffe286d1e7136f2e7b91a952747e7d649a561bc69fc2a57391d
C7321 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\compose_q2_r2.py | a0603015862a94d1c2d708c5708eb4a35b575d4c5c76d0a203c4660406b9564a
C7322 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\exercise_q2.py | 46f4cd769cf9270f15d2748c27f823c3956df53a8e14da1762a2867b2ca8f260
C7323 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\PLAN_Q2.tsv | c98622f3a3f5e8e49376134552570261705f40488d08e913b811a50e8bf21333
C7324 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\install_only_q2.sh | c13201e2bfd1f85352a7ebf1c5a24b34f939c2c2c61f06c22dcd81597342c48b
C7325 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\MANIFEST_Q2.json | a3dee2a99219d2ae12be3f6953a81e556ba5b6f778fe36a2b225853c1f39bfd4
C7326 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\records\compose.txt | ec1e541c5feed3a4246e75d967172b963bd7c8285871b2589a8bb60bd63ab3d4
C7327 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\records\compose_rc.txt | 8c2f32b43f305dd7dca4c5d424654b8045ee872f1918efd2a0e6f6c7b4e61829
C7328 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\records\cases.txt | 4e3ca1fee72b5b583ed6395b4792163806a58b25875d0d78b433dccdd169f48b
C7329 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\records\cases_rc.txt | e4988367262d1f2a3181cd9ab3e3257e61727616795b3413b82a6de92a1d9146
C7330 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\records\diagnosis_q2.txt | 5ef073d6a4f525f0a755335647d60d55b8146a5662291d2d3eefa82cf73a9c7d
C7331 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\records\commands_q2.json | fab58c85dfee3f40ecd17c35f4c486a968a2f1a4ee75c8232214e9f0f517f824
C7332 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\scan_q2.py | e79be714d468b0445baa5c8eaebecc81d9f24e6c9c52480eec8925b29d47764f
C7333 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\records\premises_q2.tsv | f330ff683c8676597b76097e47f2e5c3404e2b130335eaa6a4c0e133d31bca5e
C7334 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\records\scan_q2.txt | 9f407076de3bfa8399adb02c63e6d6ce821c8c1878fbf9d0ddd9636d1d8213fe
C7335 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\records\scan_q2_rc.txt | 4e0268084cd3bda010aa82462b18ac7827a31447f8d2a0e50e1b39691d68b49e
C6978 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 1 | contains "research-core 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
C6979 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 2 | contains "research-analysis c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
N01 | nocode | 本岗职责边界、未验证部分与审查建议。
```
