# MTR 241　29Q6 外部门独立版本交接 [C800]
Tier 1 - 若来源或口径有误，会误导后续装载审核。保留原件，本版停在本机待审 [C800]。
Action: none

**交给原审核方的两个文件**均在本交接同目录。当前版本 cl149-f3-q6-review-1，仅限普通软件审核。合成首验退出 0。没有对历史安装作认定，也没有发出四笔业务、权限或任何签署 [C800][C835][C840][C841][C846][C847]。
- cl149_gate.py，8172 字节，SHA-256 04f1bd4b92cb20b7a4225b351f052d71361caaaebc3ae1acc62e05f5944fbe14 [C835][C840]。
- PUBLICATION_6.json，SHA-256 87685c77d872a231056b2e5cbfd78a3c289528fc83ec33a6b9943e6f355b4d6a。标明 PENDING_REVIEW、UNVERIFIED、authorization=false，列出源长、版本、导入、依赖与两颗共用消费端身份。审核时使用本件独立回核的摘要，不能靠部署方读取候选后自报可信 [C841][C7818][C840]。

## 0　派发与原据 [C800][C801]
使用第 07 版两技能，版本依据为 T5/cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv [C7013]。本机第二项受第四版核对纪律管辖 [C7012][C800]。
第零步在上级交接处以 intake_link6.py 先核相邻原回执、末行 PASS、填后摘要和派发字节。原证另在 basis_6.py 按本岗逐对核。原始输出为上级 records/intake_link6.txt 及本目录 records/basis6.txt [C802][C803][C804][C807][C800][C801]。
原 29P 的外部门历史发行证据缺口保留，未重查签收。原独立八件分办，现行见证要求门版本与站端映射各自可信。该接口能接新版本，不等同历史释放或实装。三个理由与所列原证未见矛盾。原岗已有拒件、停点及其他岗事项均未重开 [C7175][C7176][C7668][C7669][C7816][C7817][C7818][C7819][C807][C805]。

## 1　原门定义及版本依据 [C800][C826]
- 原冻结件第 79 行要求保留全名单覆盖，在共同可比子集上比较 Top-1 ADE 对 CV 和 minADE@6 对 K=6。复现引用对应方法页第 318 行，两组各自可计算、均值及双侧区间上端严格小于零才合过。失败解释沿方法页第 383 行。本次查到这两项判据，未发现需另定的科学阈值 [C823][C820][C158][C285][C822][C826]。
- 原 CL131 A 说明第 31–32 行、scoring.py 第 26–27 行锚定 CL100 的 ego_scorer.py 与 reference_predictors.py。候选第 53–82 行沿 A 版加载器，复核两源码、依赖来源和原资格摘要。第 192–207 行沿读口传入，直接交给原 score，不重写阈值、参考预测、算术或抽样 [C540][C5820][C5823][C818][C819][C822][C826][C835]。
- 计算顺序沿原评分器第 138、157、178、186 行起各函数。先按窗、录制、车日逐层平均，分别取得模型及参照的日均后再相减，沿原车日配对抽样和原上端下标。无连续有效历史对保留覆盖，缺少可比日或非有限按原门处理。窗三字段和日键来自原名单接口与日键程序，显式时间向量用原手造结构和原采样摘要规则 [C818][C819][C827][C830][C831][C832][C829][C834][C835]。

## 2　验收计划、原始结果与范围 [C837][C838][C839][C840]
先定 PLAN_GATE6.md b7fef4c9b8597abd251ee5b20d62602b3a2559e878a170d0d47a92bf4eca6676，七行逐项正反例、预期与出处见原件。原门回执有效后只执行一次 verify_6.py 3dce96261929f5319b476b5e9a366144a6c17ca3ce86f3f03f335e2afd1b8fb1，脚本、计划和候选运行前后摘要相同。验收输入仅为普通源码、行政凭据、手造窗和手造资格对象 [C837][C838][C839][C836][C840][C846]。
records/verify_6.txt 共 153 行，151 行打印实际与预期。30 行 POS 和 33 行 NEG 均为检查标记，其中 8 行是反例同时确认尚未消费，不能按独立案例重复计数。其余比较包含版本、原稿约束、原件来源及输出绑定。全部七项本机范围通过 [C840][C847][C837]。
- 原版本和原接线。两颗 f3_inputs.py 和 scoring_entries.py 各自同版。原八件依次以核过的普通字节装入测试进程。外部门八个函数、额外的 rehearse 及 CB、NR、scoring 别名对齐。错误资格版本必须拦截。手造输入的改摘要、录制重复、日键分隔错误及错锚点分别拒绝 [C22][C24][C171][C172][C5820][C5821][C5822][C5823][C411][C412][C413][C414][C7165][C7818][C836][C840][C842][C843][C844]。
- 先行身份与读取。四个合成窗的各次成功读取均按原序各一次。摘要、次序、重复窗、时间签名、日期、缺预测、错误用途或未解锁八项均在模拟读取前拒绝。资格对象不一致、单帧不符及资格不全各自拦截。见原输出第 98–128、141–142 行 [C22][C23][C24][C26][C835][C836][C840]。
- 原门。原输出第 129–140 行，新调用与直接原函数的完整返回相等，分层等权与汇池均值可区分。首组上端等零由完整合成调用核，次组等零及非有限用原判定函数单改日差核。保留全名单而共同支持不足时不可计算。数值仅见合成原证 [C818][C819][C836][C840]。
- 待审发行。第 143–153 行，原 software_5.bind 在内存手造映射上接受本版，改源字节、来源、导入或范围均拒。模拟部署映射未写出。PUBLICATION_6.json 由验收脚本第 336–366 行以源字节、实际导入结构及原依赖摘要生成，独占新建后回读 [C7818][C7819][C835][C836][C840][C841]。

## 3　下一接点与明确未证项 [C800][C841]
- 当前只交原审核域。独立审核候选字节及原依赖后，原持有人才可给出可信发布摘要。部署岗需独立对实际位置、版本、当次身份与软件闭包出具映射。入口继续沿 software_5.bind 及原进程见证核导入前审核、实际对象、路径与装载前后摘要。只把 06 的合成接点列为已验，07 只证两份共同代码同版，不能承接 06 的单次凭据 [C7816][C7818][C7819][C841][C840][C22][C24][C171][C172]。
- 原匹配表序列化及场景绝对时间字段位置尚未取得原格式证明。工程选择为显式 recording_id、vehicle_day 两列 CSV 或 CSV.gz 和 metadata.timestamps_us 的原 81 个整数微秒。候选第 129–160 行保留原锚点、完整向量摘要与前 51 帧资格输入。若原程序定义使用另一容器或键名，应以对应获准的生产代码核对映射后另审。不推测相对时间单位、不补造采样、不从录制名推日键 [C22][C827][C830][C831][C832][C835][C841]。
- 原资格模块的固定摘要来自原评分器，测试只在验收进程内接手造资格对象。未装入真实资格模块，未验真实名单、站端文件、首次安装、在用导入或真实读取，未给打分权限。应由原执行域按既有规则核真实版本、资格输入与逐笔权限。未把事后才能取得的证据冒充发前事实 [C800][C818][C835][C836][C841][C846][C847]。

## 4　普通定位工具首错与修正 [C808][C812][C813][C816]
本会话第 12 项普通文本查看器退出 1，首份原始输出为空，命令及空输出在 records/first_6.json。raw_6.ps1 的只打印诊断见 records/raw_6.txt，第 18 行报字符串缺终止符，首段第 2 行有五个单引号。生成器没有为 PowerShell 加倍正则内的单引号。没有判定交付物或接触真实目标 [C808][C809][C810][C811][C812][C846]。
按 E 先写 records/cause_6.txt，另存 view_6_r2.ps1 和生成器修正版。比较范围、顺序与正则内容不变。两处精确差异在 records/view6.diff。第 20 项仅补一次，退出 0，原输出为 records/view6.txt。该次修正发生于候选验收前 [C813][C814][C815][C816][C817][C846][C847]。
SUPERSEDED-OK view_6.ps1.txt 原失败查看命令，只存作首错证据 [C809]。
SUPERSEDED-OK reader_6.js.txt 原失败生成器，只存作首错证据 [C810]。

## 5　前提文件和破坏性命令扫描 [C845][C846][C847][C848]
Codex 本会话按命令提交时记录的原始 PowerShell 命令、退出码及新增文件名见 records/calls_6.json。自有 scan_6.py 逐条扫描到验收后回读共 54 项，原样附 records/scan_6.txt。records/premises_6.tsv 的 100 个路径逐行标明前提、背景或工具，前提对应上述节号。没有据此宣称任何应有实件不存在，未作目录遍历。未接站，无服务器命令、SSH 记录或观察时段 [C845][C846][C847][C848]。
十项 Shell 命中均为 Tee-Object 新日志。程序命中为独占写入、原本机文证门、打印、固定源码在内存加载及手造文本替换。未执行删除、覆盖旧件或外发。已绑定工具按自身设计读取所引文件，未逐个追踪解释器、系统库或门内部系统调用。第七版两技能沿原会话已读文本，以发布表为本次版本依据 [C804][C806][C836][C845][C846][C847][C7013]。
尾项手补。扫描脚本与命令底单为工具，扫描时读其所列脚本及各项原输出并新写扫描和前提表，两者支撑本节。随后仅回看扫描、前提表、范围和原诊断，生成本交接及其同目录相邻回执，用原 ticket_6.py 和 gate_all.py 核所引文件并留 records/handoff_gate6.txt，回读摘要。未追踪系统依赖的部分不用于实机结论 [C05][C805][C806][C812][C845][C846][C847][C848]。

SUPERSEDED-OK gate_all.py 核对工具按原安装接点已绑版本 [C05]。
SUPERSEDED-OK f3_inputs.py 仅接原 06 装配导入 [C22]。
SUPERSEDED-OK access_io.py 仅接原 06 访问边界对普通程序的导入 [C23]。
SUPERSEDED-OK scoring_entries.py 限原先行门调用关系 [C24]。
SUPERSEDED-OK preconditions.py 限下一步的门消费条件 [C26]。
SUPERSEDED-OK MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md 仅沿复现计划到门定义的引用 [C158]。
SUPERSEDED-OK scoring_entries.py 07 程序同名不同目录分记 [C171]。
SUPERSEDED-OK f3_inputs.py 07 程序同名不同目录分记 [C172]。
SUPERSEDED-OK DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md 仅沿方法设计到失败解释的引用 [C285]。
SUPERSEDED-OK native_rows.py 原清单对应的普通源码 [C411]。
SUPERSEDED-OK ledger.py 原清单对应的普通源码 [C412]。
SUPERSEDED-OK semantics.py 原清单对应的普通源码 [C413]。
SUPERSEDED-OK model_adapter.py 原清单对应的普通源码 [C414]。
SUPERSEDED-OK REPORT_CL131_A.md 原 A 版软件出处 [C540]。
SUPERSEDED-OK P06_LINK_29Q6.md 本次只办第二项和共用边界 [C800]。
SUPERSEDED-OK CLAIMS_P06_LINK_29Q6.txt 本单相邻原回执 [C801]。
SUPERSEDED-OK intake_link6.py 同单第零步，放在上级接点 [C802]。
SUPERSEDED-OK intake_link6.txt 同单第零步底单 [C803]。
SUPERSEDED-OK ego_scorer.py 沿原评分软件，保留原计算顺序 [C818]。
SUPERSEDED-OK reference_predictors.py 沿原两参照程序 [C819]。
SUPERSEDED-OK WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md 仅采用原门严格判据和失败解释 [C820]。
SUPERSEDED-OK REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md 正式冻结的最低可用性定义 [C823]。
SUPERSEDED-OK REPORT_CL_v1_01.md 限原评分器的接口与版本说明 [C827]。
SUPERSEDED-OK test_ego_scorer.py 仅原手造结构说明，不调用原测试 [C830]。
SUPERSEDED-OK f1_city_facts.py 仅沿日期与车辆分离规则 [C831]。
SUPERSEDED-OK build_dev_inputs.py 仅沿名单字段与完整时间摘要格式 [C832]。
SUPERSEDED-OK SHA256SUMS_CL131_A.txt 独立八件原清单 [C5820]。
SUPERSEDED-OK __init__.py 同一 A 表的原包入口 [C5821]。
SUPERSEDED-OK common.py 同一 A 表的 common [C5822]。
SUPERSEDED-OK scoring.py 同一 A 表的 scoring [C5823]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 原第四版核对纪律 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 第七版发行依据 [C7013]。
SUPERSEDED-OK cache_build.py 只用原 A 表对应的指定单件，先前异版仍拒 [C7165]。
SUPERSEDED-OK HANDOFF_29P.md 沿历史缺项及既有拒件记录 [C7175]。
SUPERSEDED-OK CLAIMS_HANDOFF_29P.txt 原交接有效回执 [C7176]。
SUPERSEDED-OK P06_RELEASE_ISOLATED_29Q4.md 八件独立分工 [C7668]。
SUPERSEDED-OK CLAIMS_P06_RELEASE_ISOLATED_29Q4.txt 对应原回执 [C7669]。
SUPERSEDED-OK HANDOFF_FIX_5.md 原软件接点修订说明 [C7816]。
SUPERSEDED-OK CLAIMS_HANDOFF_FIX_5.txt 对应原修订回执 [C7817]。
SUPERSEDED-OK software_5.py 仅采用原版见证的消费接口 [C7818]。
SUPERSEDED-OK ENTRY_CONTACT_5.json 原版接线说明，限软件 [C7819]。

```claims
C05 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C22 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\f3_inputs.py | 8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064
C23 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb
C24 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3
C26 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60
C158 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C171 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s07\candidate_01\scoring_entries.py | c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3
C172 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s07\candidate_01\f3_inputs.py | 8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064
C285 | sha | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a
C411 | sha | T5\cl131_post_seed2_tools\tools\cl131\native_rows.py | a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa
C412 | sha | T5\cl131_post_seed2_tools\tools\cl131\ledger.py | 45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5
C413 | sha | T5\cl131_post_seed2_tools\tools\cl131\semantics.py | ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289
C414 | sha | T5\cl131_post_seed2_tools\tools\cl131\model_adapter.py | 24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb
C540 | sha | T5\cl131_post_seed2_tools\REPORT_CL131_A.md | 5b368db303f6a3fc924ad686d847139c6dad8c2a6bfe45aba3db78cf2704d8e8
C800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_LINK_29Q6.md | d9cbe60ee4892f7b6f3cee0ba2287b7ea1881c38f13a3c2260ed71642daee520
C801 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_LINK_29Q6.txt | 00d1723c367b541329592fd06a35aa4b57c1643b230dc22efe121840936d24d9
C802 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\intake_link6.py | 63507b7bbe64682baaca0de073dda79683036a346cb0cee909b3cb8c5bdb9ecf
C803 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\records\intake_link6.txt | cdd7e21dc385fa49941b5047cf0c0f0d0d08f9ee4c80ae8b680618470347871a
C804 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\basis_6.py | 3a23689451293c342ec7b19ebae5ed5f83cebbdea0c23338f2ca34cc0356b6a8
C805 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\records\scope6.txt | b31b62baf23ec7e6062be7a4fb8c84ddaedbc2d5adeda284b5c25b3f8ba2eb1e
C806 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\ticket_6.py | a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b
C807 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\records\basis6.txt | c65e7e36be045c41dc29cbc46d495f7648bbd11da8d921eac1983043ee898a78
C808 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\records\first_6.json | fca43e5e11d77d3214019f3f6b5495cf0d6402393d24b3b4c797afde56321fd3
C809 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\records\view_6.ps1.txt | 0da04f0be2e2b9b3b5b8ef05bac67957438d005c4117ece06439e05e440ac3f6
C810 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\records\reader_6.js.txt | 5a9bf2ae523e163beb761e17a451226c50a6c289f5ef55f1fb3f961afc85cb35
C811 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\raw_6.ps1 | 792fc37c5fa57917c3cad02e2a34367c11e15fda6f1b9fa41d385836ab2f17e4
C812 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\records\raw_6.txt | 1228e94f180486bbdad8bfb558abc009a437d00e62ab6cdc9471db4058299c46
C813 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\records\cause_6.txt | 10be4969ee14b350c5f26bd3822a9d387cc1c17337882c35b399d84297168f27
C814 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\view_6_r2.ps1 | 274721b4b6bd6208a986184e16d1fd680fb54d976efd0fe2f15157fe31f88722
C815 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\records\reader_6_r2.js.txt | 7471b795ad2146e2bcbab7ba2b6f53a57a5a8b4919a1b50ffaea3bbe8ab173de
C816 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\records\view6.diff | 866c87824ce3ac568b0fb85e4864571bc664b172fd2e107dc6b7014f4e6c9186
C817 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\records\view6.txt | 63094e73060efb3c61a2543a5ad6fad6d739686c8beca4e601d42f6db0fdf887
C818 | sha | T5\cl100_f3_scorer\ego_scorer.py | 2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5
C819 | sha | T5\cl100_f3_scorer\reference_predictors.py | c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb
C820 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C822 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\records\source6.txt | 4499c4ffad94039c73ea7ed6afca8de29ff6c417518f06b762b692f8a6c08c2e
C823 | sha | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd
C826 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\records\methods6.txt | 1814e8963570b590e8ad6c37fff026b916f3e44b7b99fd2e3decd93bbe821757
C827 | sha | T5\cl100_f3_scorer\REPORT_CL_v1_01.md | b2660d17b8c787970cfd0022ac81c29048f74eb72b26e48a69cc649b08f77e3e
C829 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\records\method_pointers.txt | 31fda4c356adc8d8a5401c26bd1fa057c1cf9dea9a901e9934d8d451b65de2f8
C830 | sha | T5\cl100_f3_scorer\tests\test_ego_scorer.py | 03f8bcd30f410229f06153e4b7b7c894f8e84ed9b202cb26d1339c6a222d73c6
C831 | sha | T5\plan_2026-10-31_first_training\f1_facts\f1_city_facts.py | f2b1dd20a1d8eb43c5d42335f0f83e30618557b7dd793dc4d277478042e4ee29
C832 | sha | T5\cl63_serial_driver\dev_inputs\build_dev_inputs.py | d83e48e240d251a7bf3cc587eb4205fea0fdb02540308f48955318df99b5c442
C834 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\records\pc_6.txt | bec138c79b91bcfc12019784c50f95b698d8a8e4e0716e6e9534e74e8beb0660
C835 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\cl149_gate.py | 04f1bd4b92cb20b7a4225b351f052d71361caaaebc3ae1acc62e05f5944fbe14
C836 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\verify_6.py | 3dce96261929f5319b476b5e9a366144a6c17ca3ce86f3f03f335e2afd1b8fb1
C837 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\PLAN_GATE6.md | b7fef4c9b8597abd251ee5b20d62602b3a2559e878a170d0d47a92bf4eca6676
C838 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\CLAIMS_PLAN_GATE6.txt | aa297a28e662448bcabbde6d395f0b7cb4b7ae2a60f03c6e4ec0b1e0b2ab0a04
C839 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\records\plan_gate6.txt | 6aaae1b891b5b6d5cb8d7cba609bdb3e5c5236562b136aa607a77b722eb1d5a5
C840 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\records\verify_6.txt | 8f0b5b398dbb5d87643bf643aba7ed4bedac0388479771c973877496f091d192
C841 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\PUBLICATION_6.json | 87685c77d872a231056b2e5cbfd78a3c289528fc83ec33a6b9943e6f355b4d6a
C842 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\records\mock_6.csv.gz | 8240c99605af3f34a07e03fc848273993dac9340a68e9faa64c7da6215725dd2
C843 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\records\pairs_6.csv | e33b209e5e7984dd69a94473d0cdb5f45f0610150b1742d61d5d2d2dbdaf220e
C844 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\records\repeated_6.csv | b9daf234cf7b8d3d4685e0369d6f4264fd4136915911443e58928db8205a2b82
C845 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\scan_6.py | fd818eac3e4342a6729b47ce9f962db09b1232258553d88ddbadfebfcf08870d
C846 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\records\calls_6.json | 4552279b0ea01b34890360750bf7eff1eecef350e7a2c17cc0b89d0e569cc1ac
C847 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\records\scan_6.txt | 860e06797db6927b60f5786e7aeaae9a97661fd8c4a5870a258cd705535533f8
C848 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\records\premises_6.tsv | 521b75e4ed3306c555593297d4902c206b13123554f5d19ca802ca89aff31169
C5820 | sha | T5\cl131_post_seed2_tools\SHA256SUMS_CL131_A.txt | ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd
C5821 | sha | T5\cl131_post_seed2_tools\tools\cl131\__init__.py | 989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126
C5822 | sha | T5\cl131_post_seed2_tools\tools\cl131\common.py | 26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa
C5823 | sha | T5\cl131_post_seed2_tools\tools\cl131\scoring.py | 3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7165 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\release131_29p_source\cache_build.py | fdafc9f08ac28cdb459d041a8a8957e7d470160f1f2f89702495473f49d6bea2
C7175 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\HANDOFF_29P.md | b51dd88cf13b8db93a1cebd876cdbb9b06ac7fff028ffbb8c5a73acf375f584f
C7176 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\CLAIMS_HANDOFF_29P.txt | a7f598247c876870d5589dcf3bd2065377c3a8920caa5c63d36bfc0b502724b3
C7668 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_RELEASE_ISOLATED_29Q4.md | b32a1c18171232d85de1908313a1e15434505debc62b0e7a8a8d749476bd9b38
C7669 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_RELEASE_ISOLATED_29Q4.txt | 2c72a77cc789c52c1d2ca6c175279ba2ec45ad92bb64eb949e24a8b86c93d9d2
C7816 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\HANDOFF_FIX_5.md | b9269b3a4815ae6f8cce603b307335a95345222aa34797365dd699f3bc1922ba
C7817 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\CLAIMS_HANDOFF_FIX_5.txt | f46ee77b48c0feb7dd51457cc6be34ce33f61756c6ea053e597166c1bd05a3f1
C7818 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\software_5.py | b135741a0619cf0420f81050aa7308a40f4f7c4942621723c605c54c24b3d203
C7819 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\ENTRY_CONTACT_5.json | 223b7ed0ed8fbdeb3d75be138ea6573ff5ac6e076a1fe930cf810ac5e1d34137
```
