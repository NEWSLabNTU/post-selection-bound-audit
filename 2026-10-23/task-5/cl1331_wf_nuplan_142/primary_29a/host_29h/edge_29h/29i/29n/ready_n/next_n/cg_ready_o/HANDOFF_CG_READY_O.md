# Wayformer nuPlan　开发单臂输入和启动候选 [C6400][C6391]
Tier 1 - 仅交本机软件与合成证据。真实逐颗启用仍须统筹核齐各项后签发 [C6389][C6391][C6400]。
Action: none
台北 2026-12-29 14:30。**补充分析，非登记终点。** 本机三颗虚构输入均接通原单臂程序，新增故障按计划拒绝，未启用真实源 [C6432][C6434][C6435][C6441]。底层按字段限读取、实域同代与独立关闭凭证尚需保管端落实 [C6181][C6245][C6426][C6429][N01]。

## 0　第零步及逆核 [C6400][C6401]
本单、第三版申请和前次单臂交接各自填时正文摘要与末行 RESULT: PASS 核符，三份回执分别列 25、26 和 61 项，零标记 [C6423][C6401][C6390][C6371]。按第 07 版两技能、原岗分工与核对纪律 v4 逐项核普通依据 [C13][C27][C1800][C4038][C6448][C6449][C6420][C6421][C6430]。前次只准程序准备，本次原答为“同意按此范围，核齐后逐颗执行”，只对第三版有效 [C6251][C6252][C6253][C6389][C6391]。签页与签转约束沿用，主对照为 S 减 CG(F0)，CG_S 留作同参诊断 [C6132][C6133][C6136]。未见与本项准备理由相冲突的原证，旧 C2036 保护拒绝保留，未重试或改路，不能据旧入口认定底层读取权限 [C6245][C6181][C6423][C6441][N01]。

## 1　普通来源、时点和逐颗用量 [C6422][C6438]
原清单中编号 23 的普通程序只按语法取 EXPECTED 各颗常量，与 REVIEW 第 2 至 4 行、旧投影及原请求定位互校，不解析或打开其中的业务路径 [C6402][C6403][C6404][C6407][C6410][C6411][C6422][C6430]。原计划、开发终收与原启动只作口径和历史身份参照，旧号、旧许可、旧产物均不接本次 [C6184][C6185][C6409][C6412][C6389]。
- 同源六项是原七件特征及清单、折表、缓存索引、名单、开发整件、组表，逐颗三项是原模型、账首、索引，另需在原域核分片、原序与槽、当代列序与名单及分颗独立投影摘要 [C6182][C6411][C6422][C6425][C6429][C6430][C6438]。
- 依次为 20261006、20261007、20261008，每颗一次整件身份核验，读取器启用一次，逐键取窗 2915 次。计划合计三次整件核验、8745 次逻辑取窗，同一 40 车日的唯一窗 2915 个。物理打开次数另计，以上均为上限与计划口径 [C6389][C6344][C6438]。
- 原程序只收 S0 原生六模式、概率、首个最大值，按原候选顺序核身份与槽，18 位上下文配合其余列组成 36 列。无可换窗保留，按预绑零占位关门，五折和全量回拟共用内存，不重新取窗 [C6180][C6181][C6182][C6406][C6408][C6343][C6425][C6389]。

## 2　交接与阻断 [C6429][C6438]
[入口](launch_ready.py) 由独立监督在原域持久预记后调用 prepare，所得行、游标与同一引擎的 Cohort 交唯一一次 fit_one。run_one 与 launch_one 是相同调用路径，不得另调一次 [C6427][C6343][C6344][C6429]。禁止旧全入口，独立监督另核当次许可、独占、未撤回、真退、私域原字节读回、锁定和对账，再放下一颗，任何歧义即止 [C6389][C6391][C6400][C6429]。
- [保管接口](PORT_READY.md) 列出每个核身时点和方法。需由持有人在原域逐分片核符并只交 S0，旧全菜单调用不可替代。列、名单和分颗投影须有独立同代承诺，不能用主程序自算值授权自身 [C6182][C6425][C6429][C6438]。
- 原接口仅能定位 get、gets 和 close。游标在同一描述符核整件，逐键回执，核同代、覆盖和关闭才放行。当前游标对返回数组的切片不证明底层限取，实端须在源读取前限定前 30 帧目标 XY 和有效位，另证组表逐键同序及关闭。未见持有人原件，不认定已具备实读条件 [C6181][C6245][C6426][C6429][C6389][N01]。
- [候选请求](CANDIDATE_READY.json) 留空当次凭据，列原口参数与逐颗待补项。[行政观察文稿](inspect_241.sh) 的 SHA-256 为 8fe1b831365faa6fe6ada4647f9479e1c2860a38c241efe3c00e8dbefd3aec1b，仅拟核设备总况、唯一新根、父盘、解释器及软件包摘要，未发。原环境对照与现场同代另核，现场核验不代替各颗独立授权 [C6403][C6428][C6429][C6438][C6441]。

## 3　先定验收及观察 [C6424][C6433]
首检脚本 09a974babe106a8b22f6676c62c58c6a4dc0b4fa0d6de3b1d29a4594169dd98f，计划 fefd99ea063b21179dcf766d111f02bd6e8085f611eafc3643eab794a5d5a133，核 36 份普通依据及三颗来源结构，观察和实退 0 分见原文 [C6420][C6421][C6424][C6430][C6431]。新增接线脚本 775c939ecc3972348c850d3c472a8363626c198d0470cd6b064ed9f60501ecae，计划 8abcaed9ff065e8e54d936993b1189b64a01e23385672aedc096a3d7dab34bf7，逐性质一行含预期、来源、正反例，前后摘要一致 [C6432][C6433][C6434][C6435]。
三颗合成各取 10 窗、一次整件核验和一次模拟写回，共 30 次逻辑取窗、10 个不同键。20 个接线反例和 2 个普通来源反例均按预期拒绝，接线故障无写回，实退 0 [C6432][C6434][C6435]。夹具只用虚构平面字节与虚构行，不含实际 H5 格式或数据。合成覆盖共用准备体及单次调用，未验真实主机分支、独立监督实装、源端能力或现场退出，不重复前批 175 项及旧读回例 [C6436][C6437][C6432][C6434][C6370][C6400][N01]。

## 4　前提与破坏性命令扫描 [C6439][C6440][C6441]
逐项用途见 [底单](records/premises.tsv)，本轮 Codex 工具调用和新增文件为扫描输入，原样附 [扫描全文](records/audit_ready_o.txt)，退出 0，未见破坏性或远端命令 [C6439][C6440][C6441][C6442][C6443]。扫描截至候选摘要，人工补核动态装载限原引擎与本机程序，读取为普通行政源和虚构件，写入限本机新目录。后续扫描文件、文稿、摘要读回和 v6 回执属本次工具与交付，未纳入递归自扫。无站点调用或现场读数，没有据目录推断缺件 [C6405][C6432][C6439][C6440][C6441][C6442][C6443][N01]。

SUPERSEDED-OK CLAIMS_CG_DEV_PREP_AFTER_DECISION_29O.txt 本机准备单程序回执 [C6401]。
SUPERSEDED-OK CG_DEV_PREP_AFTER_DECISION_29O.md 只接第一项与共同条款 [C6400]。
SUPERSEDED-OK OWNER_1308_20261226.txt 原统筹职责 [C13]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 两技能版次 [C27]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 核对纪律全文 [C1800]。
SUPERSEDED-OK owner_primary29h.json 原岗分工沿用 [C4038]。
SUPERSEDED-OK SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229.md 补页的独立选择定义 [C6132]。
SUPERSEDED-OK CLAIMS_SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229_3.txt 该补页第三份回执 [C6133]。
SUPERSEDED-OK signed_heldout_29n.json 签转限制沿用 [C6136]。
SUPERSEDED-OK fitcore.py 原折内外算法接口 [C6180]。
SUPERSEDED-OK worker.py 原开发游标调用位置 [C6181]。
SUPERSEDED-OK inputs.py 原无标签投影与菜单规则 [C6182]。
SUPERSEDED-OK plan.md 原登记总体与种子 [C6184]。
SUPERSEDED-OK WF241_RECEIPT_r2.md 原三颗开发终收仅作历史定位 [C6185]。
SUPERSEDED-OK CLAIMS_HANDOFF_WF_CG_DEV_29N.txt 旧拒仅证尚未核过 [C6245]。
SUPERSEDED-OK owner_29n_cg_direction.json 原同意工程准备回复 [C6251]。
SUPERSEDED-OK ENGINE_29O_CG_DIRECTION_AND_KEEPER.md 前次单臂程序派单 [C6252]。
SUPERSEDED-OK CLAIMS_ENGINE_29O_CG_DIRECTION_AND_KEEPER.txt 前单原核验 [C6253]。
SUPERSEDED-OK cg_single.py 唯一单臂拟合程序 [C6343]。
SUPERSEDED-OK INPUT_CONTRACT_O.json 原绑定格式不变 [C6344]。
SUPERSEDED-OK HANDOFF_SINGLE_CG_29O.md 上游已验程序交件 [C6370]。
SUPERSEDED-OK CLAIMS_HANDOFF_SINGLE_CG_29O.txt 上游原回执 [C6371]。
SUPERSEDED-OK ASK_P09_CG_DEV_ONLY_29O_r3.md 本次批准精准对应第三版 [C6389]。
SUPERSEDED-OK CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r3.txt 第三版核验回执 [C6390]。
SUPERSEDED-OK owner_CG_real_29o.json 本次条件批准原答 [C6391]。
SUPERSEDED-OK REVIEW.tsv 旧开发三颗逐行对应 [C6402]。
SUPERSEDED-OK launch241.py 旧环境核法只作参照 [C6403]。
SUPERSEDED-OK REQUEST_WF241_CUDA.md 旧申请界限 [C6404]。
SUPERSEDED-OK gate_all.py 原委托回执程序 [C6405]。
SUPERSEDED-OK core.py 旧特征生成接口原序 [C6406]。
SUPERSEDED-OK project.py 普通来源对应原表 [C6407]。
SUPERSEDED-OK features_v1.py 上下文列取值定义 [C6408]。
SUPERSEDED-OK CLAIMS_WF241_RECEIPT_r2.txt 原开发行政验收回执 [C6409]。
SUPERSEDED-OK sources.txt 原普通源码清单 [C6410]。
SUPERSEDED-OK realbind.py 只解析固定来源声明 [C6411]。
SUPERSEDED-OK blindfit_launch.sh 原启动约束仅核源码 [C6412]。
SUPERSEDED-OK precheck.py 普通件检查脚本 [C6420]。
SUPERSEDED-OK ORDINARY.json 首检范围 [C6421]。
SUPERSEDED-OK origin_ready.py 本次受限语法解析 [C6422]。
SUPERSEDED-OK start.txt 接单时原件摘要和末行 [C6423]。
SUPERSEDED-OK PLAN_START.tsv 普通件验收计划 [C6424]。
SUPERSEDED-OK projection_ready.py 本岗投影 [C6425]。
SUPERSEDED-OK reader_ready.py 本岗读取器接点 [C6426]。
SUPERSEDED-OK launch_ready.py 本岗候选启动 [C6427]。
SUPERSEDED-OK inspect_241.sh 未签发的行政观察脚本 [C6428]。
SUPERSEDED-OK PORT_READY.md 本岗接口约定 [C6429]。
SUPERSEDED-OK precheck.txt 首检原始观察 [C6430]。
SUPERSEDED-OK precheck_rc.txt 首检退码和时间 [C6431]。
SUPERSEDED-OK exercise.py 新增接线检查 [C6432]。
SUPERSEDED-OK PLAN_JOIN.tsv 新增正反例冻结计划 [C6433]。
SUPERSEDED-OK exercise.txt 新增观察全文 [C6434]。
SUPERSEDED-OK exercise_rc.txt 新增退码及脚本摘要 [C6435]。
SUPERSEDED-OK imaginary.bin 全造正例字节 [C6436]。
SUPERSEDED-OK altered.bin 全造换件反例字节 [C6437]。
SUPERSEDED-OK CANDIDATE_READY.json 仅候选入参与缺证 [C6438]。
SUPERSEDED-OK audit_ready_o.py 本次扫描器 [C6439]。
SUPERSEDED-OK pc_calls.json 本机命令和新增文件底单 [C6440]。
SUPERSEDED-OK audit_ready_o.txt 扫描原文 [C6441]。
SUPERSEDED-OK audit_ready_o_rc.txt 扫描退出及摘要 [C6442]。
SUPERSEDED-OK premises.tsv 逐项用途底单 [C6443]。

```claims
C6401 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_CG_DEV_PREP_AFTER_DECISION_29O.txt | 9302fef8310a4ae587d66333a23638deec789142af3bd631c32f3b169b64171e
C6400 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CG_DEV_PREP_AFTER_DECISION_29O.md | bb1cd75d1f713700acc92fcbd15bbfad0d10fc0116d24a8a607e86f068305833
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C6132 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229.md | 7c1efebb95ec9503dbd27361239b4e627767bf415f0ab4fe3bc8916d5d66f861
C6133 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\CLAIMS_SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229_3.txt | 81934f938c483d6ebe93370fbd10e6089da39be46728b1b3bf5af44f26496cf5
C6136 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\signed_heldout_29n.json | 30f1d64fdc49ebc26f069d52fff8b696c4ff44b597236743c2daf1d65eb3de8a
C6180 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\fitcore.py | 90ab50ec12b19031ed4af292ce143d402e60db510e2284eff1f665b6188296e5
C6181 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\worker.py | 15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30
C6182 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\inputs.py | 9c1414183e27af43bdb50461a49aac8eaa784dcd03d6cc9e644aac72e4a65af9
C6184 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\plan.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C6185 | sha | T5\cl1330_keyan10\wf\WF241_RECEIPT_r2.md | 612f6c8dcfa465b254dff36dfe5b93021344540810793d066f13be969196d9ce
C6245 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\CLAIMS_HANDOFF_WF_CG_DEV_29N.txt | 4630df4ad35ec7815301ba1f71376a069b357eb4cf8813f90230753b2d70e40d
C6251 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_29n_cg_direction.json | be0b87c0a60734103e13516c0522b29a2f63cda05a8421ba8761dfc5c8ca9b12
C6252 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ENGINE_29O_CG_DIRECTION_AND_KEEPER.md | 927ab958ea2a70f20db66db773e97bb651a146912eec907e3ae794c48f950dc4
C6253 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ENGINE_29O_CG_DIRECTION_AND_KEEPER.txt | d706bb9e79e571745b25eae9fffac5b42f16f7db7823b343931a92433f02dc44
C6343 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\step_o\cg_single.py | 7c33b337283449fda040972c7aa44bc34f882b60f4eaf7759802460784cc0ae6
C6344 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\step_o\INPUT_CONTRACT_O.json | 222eacbd10c7a0e6c4b6fcf7e061d70f276714c61d5eba0a60e70e867633d979
C6370 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\step_o\HANDOFF_SINGLE_CG_29O.md | 481efadb0ba842457d12934630960777c94cb25ede7067f3945809ef8f5772e1
C6371 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\step_o\CLAIMS_HANDOFF_SINGLE_CG_29O.txt | 726f18617dbcf0d98203be8bb1b4bba49d17b6d1778761e60d1b94f3be30f56e
C6389 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ASK_P09_CG_DEV_ONLY_29O_r3.md | b6b497b739a36c5590b3367bf5b02e11d7f61c362e175054b46e03121ef3d370
C6390 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r3.txt | ba334d55518e17a73c747e7acfc270852c80a5f33fb8d5ba9688a1f71af96d92
C6391 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_CG_real_29o.json | 39c4ba35b2fdbea4eebca9f6c3c01a8ccd07cca00f8f484b446da900884b0760
C6402 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\REVIEW.tsv | 3b06d5441f3112e182a81d92be3f8f06d164e9a53e352e8845a29f0e94f693b0
C6403 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\setB\launch241.py | 4b08d5532032c448417ca728af5d679aa95ca022f44f68ea793b71cac432bccf
C6404 | sha | T5\cl1330_keyan10\wf\REQUEST_WF241_CUDA.md | d600edf6d2dd982cb63eb822cce3d0d5c0c6ceb0a1ecc98f081076390ccc8d93
C6405 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C6406 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl162v12\cl162\core.py | 9650470ad37c7748c40030811652e6c4d6b6f3ddbe8eac18847f3b7f6b25743a
C6407 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\project.py | c0baa99343468fad7086dd5bc248d2720fcfa4233864960313f0bd5554913e8c
C6408 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\frozen\cl162v12\cl162\features_v1.py | 7d21365fd2d8f6d708bb010bbca80b22cd143c514b0805a13eeaf5939a12f7af
C6409 | sha | T5\cl1330_keyan10\wf\CLAIMS_WF241_RECEIPT_r2.txt | ab0a90cb0664d9b9686c05c25f5517304dc85f936b2dc7623d4addcd0baf8c1f
C6410 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\sources.txt | 592fd193d3c3d0641730f4c6c05595197d09d93b44ac251cecff520ca29f6775
C6411 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\setB\cl449\realbind.py | 4975fe41ac15c66761e4be6cf64dc85aceb9126fc5f4287f334b7968eb79bc48
C6412 | sha | T5\cl1302_keyan10_preparation\site\b\launch\blindfit_launch.sh | ed2d7505c3d154a839d9d74ea9274c1d3a8e3d4f503c22659301397c821edd22
C6420 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\precheck.py | 09a974babe106a8b22f6676c62c58c6a4dc0b4fa0d6de3b1d29a4594169dd98f
C6421 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\ORDINARY.json | 4893f4f7a6764beb6cc3768e713fdd41cd8eedcc7f5db89d0eb3a716fa6ab33c
C6422 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\origin_ready.py | a5dc293c802ae266552aa62bbf9c5bdc384b84c07b833b522a3b98091a73717c
C6423 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\records\start.txt | f0cdc091d1962031ee035990369d6497744552adb22251f10194a0172d66ff24
C6424 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\PLAN_START.tsv | fefd99ea063b21179dcf766d111f02bd6e8085f611eafc3643eab794a5d5a133
C6425 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\projection_ready.py | fee051490c9ec2d2f5fd190b4f039e9a72f46f77deca170643e7a1b9a4248e49
C6426 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\reader_ready.py | 504e2e98fbfd74314ac8bdc21422c184a58857ff966c95b240da140c9abf8571
C6427 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\launch_ready.py | 391a95bae8aeb1f44e6cd664db8fe697260d8298fc75eeec053f6d7a268f307e
C6428 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\inspect_241.sh | 8fe1b831365faa6fe6ada4647f9479e1c2860a38c241efe3c00e8dbefd3aec1b
C6429 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\PORT_READY.md | 7d25bad04fd1e2730c98405872277ebcfeea556f13f7f95938ec6a832d90a1d5
C6430 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\records\precheck.txt | 1726cc9b85542d2fa1aea1407517fecb5fc2bf16103ce390d578533a9c07573e
C6431 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\records\precheck_rc.txt | bba2a14fc0b91159a20190eaae91d294773516a8510e4b27bba77e2f0b42fbbf
C6432 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\exercise.py | 775c939ecc3972348c850d3c472a8363626c198d0470cd6b064ed9f60501ecae
C6433 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\PLAN_JOIN.tsv | 8abcaed9ff065e8e54d936993b1189b64a01e23385672aedc096a3d7dab34bf7
C6434 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\records\exercise.txt | 7b75c2554a0fc85c86c625ecf97def7cc2c893eebe48c4b3b5d83ea9fe91eb14
C6435 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\records\exercise_rc.txt | 34287242b329b5e7e458c96011339d36a009155f0159d7a1b683ca8937314b51
C6436 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\records\imaginary.bin | 3e8a53643aa2bb8bb8b27d0459117887589d4c033e715ea587fb36a9f124b9af
C6437 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\records\altered.bin | 11b54fb16e7d4c7b36cf77c8a3d47f59efb0e51102f1c2c1c6b0e2e3630a2739
C6438 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\CANDIDATE_READY.json | 9b9247076edea971966249321cb31106e5ce0f77bdbea8ff57bc33a5aaffd435
C6439 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\audit_ready_o.py | ce87c23dc1638e3fc12189c4579f6c3e9379521ad96932458c12894dfbfb7a69
C6440 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\records\pc_calls.json | 732939b6c44899cf2877d448ed579f465703ed52681a915b417fa9cc8ff28450
C6441 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\records\audit_ready_o.txt | f007debb4492ac84fa041a7787fc31f4a5f04673f67777c35a18ac74a056622b
C6442 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\records\audit_ready_o_rc.txt | 98d9c4452bcb806707a805b50d39442e0a84e7ce769f7a600832debda107ae57
C6443 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\records\premises.tsv | a3c9315c2aa8dd05e8607b083879d193917f11eef4541ae6d5320315ba6cbf1c
C6448 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 1 | contains "research-core 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
C6449 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 2 | contains "research-analysis c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
N01 | nocode | 本岗范围、待核缺项和工程建议。未代签或判断现场状态。
```
