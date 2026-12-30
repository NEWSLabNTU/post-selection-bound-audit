# 29Q6 第二项外部门同口径候选验收计划 [C800]
Tier 1 - 若版本或门条件有误，会误导部署审核。保持待审状态可隔离影响 [C800]。
Action: none

使用第 07 版两技能，版本依据为 T5/cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv [C7013]。纪律第四版，原件不改 [C7012]。
第零步已对本单及旁证、原交班及对应凭据核实。原缺历史发行对应，独立八件与外部门分办，现有消费端只认证软件接口，均未发现原证矛盾。原停件保留 [C800][C801][C803][C807][C7175][C7176][C7668][C7669][C7816][C7817][C7819]。
本次只核同目录 cl149_gate.py 04f1bd4b92cb20b7a4225b351f052d71361caaaebc3ae1acc62e05f5944fbe14 [C835]。按第二项用给定普通程序和全合成输入，输出限本目录新建 records 与 PUBLICATION_6.json。无实签、安装、外发、真值读、接站及卡时。只交原审核范围的待审版本与差项 [C800][C835][C836]。
原评分与参照的来源是 A 版程序行 26–27，原冻结页行 79 与方法页行 318 同管两比较。原程序按窗、录制、车日聚合，两侧日均相减。车日成对抽样沿原函数，取两侧区间的上端。测试只在本机资格依赖处接手造对象，真实加载仍需原资格文件。原匹配表封装与时间字段位置未获现场证明，候选显式接两列录制日键及原绝对时间列，不猜缺值 [C818][C819][C820][C823][C826][C827][C830][C831][C832][C5823][C835][C836]。

## 新增验收一次 [C800][C836]
下列各行脚本相对本计划。每行单改拒例分别独立，已验部分沿原证。拒例指按计划拒绝该输入或判为未通过，若偏离则中止 [C7012][C836]。
|性质及出处 [C800]|脚本与 SHA-256 [C836]|应得及正例 [C836]|单改反例 [C836]|
|---|---|---|---|
|原版本与资格依赖 [C818][C819][C5823][C827]|verify_6.py 3dce96261929f5319b476b5e9a366144a6c17ca3ce86f3f03f335e2afd1b8fb1 [C836]|两原源码、原加载器与原钉值逐字对应|只把资格路径指到普通评分源码，必须拒摘要|
|原接线与名单 [C22][C23][C24][C26][C171][C172][C7165][C831][C832]|verify_6.py 3dce96261929f5319b476b5e9a366144a6c17ca3ce86f3f03f335e2afd1b8fb1 [C836]|两颗输入及调用方各自同版，别名、接口、名单顺序、日键和窗键一致|只改一个录制使其重名必须拒，另测单改输入摘要、日键分隔或锚点|
|先行身份及读口 [C22][C23][C24][C5822]|verify_6.py 3dce96261929f5319b476b5e9a366144a6c17ca3ce86f3f03f335e2afd1b8fb1 [C836]|合成四窗逐一对应，先行只做身份与资格，已核读口各窗一次|各以单个字段改变身份摘要、次序、重复窗、时间签名、日期、预测映射、用途或锁位，均在消费前拒|
|原资格与配对支持 [C818][C819][C823][C830]|verify_6.py 3dce96261929f5319b476b5e9a366144a6c17ca3ce86f3f03f335e2afd1b8fb1 [C836]|合成有效帧完整，资格和模拟掩码相等，全名单保留|单改一帧掩码或资格必拒。单改一窗历史掩码到无相邻有效对，配对仅余一日，原门不可计算|
|分层等权与原比较 [C818][C819][C820][C823]|verify_6.py 3dce96261929f5319b476b5e9a366144a6c17ca3ce86f3f03f335e2afd1b8fb1 [C836]|两日三录制四窗，第一日同录制误差为零和半米，另一录制半米，第二日为零，静止参照误差一米。逐层日均和合并窗均不同，新调用与原函数完整返回相等，两组均通过|只把第二日第一模式改成与静止参照相同，首比较上端等于零，另一比较通过，合门拒|
|第二比较与区间 [C818][C820][C823]|verify_6.py 3dce96261929f5319b476b5e9a366144a6c17ca3ce86f3f03f335e2afd1b8fb1 [C836]|同一手例两组均值及上端严格为负，以原算法的抽样次数、种子和上端下标为准|只改第二组第二日差为零，上端等零即拒。单改为非有限也拒|
|待审发行和原消费口 [C7818][C7819][C5820][C835]|verify_6.py 3dce96261929f5319b476b5e9a366144a6c17ca3ce86f3f03f335e2afd1b8fb1 [C836]|逐字绑定大小、导入和清单，原 06 接口只接手造内存映射，历史未证且无实权|单改源字节、来源、导入清单或范围皆拒|
原件来源按清单列示。仅测试进程在内存按原字节装入 A 版，资格替身不写入候选。模拟站点信息不落地。真实对应和独立审核均在本单之外。计划和原回执一并绑定，原始输出留 records/verify_6.txt [C800][C836][C834]。

SUPERSEDED-OK f3_inputs.py 仅接原 06 装配导入 [C22]。
SUPERSEDED-OK access_io.py 仅接原 06 访问边界对普通程序的导入 [C23]。
SUPERSEDED-OK scoring_entries.py 限原先行门调用关系 [C24]。
SUPERSEDED-OK preconditions.py 限下一步的门消费条件 [C26]。
SUPERSEDED-OK scoring_entries.py 07 程序同名不同目录分记 [C171]。
SUPERSEDED-OK f3_inputs.py 07 程序同名不同目录分记 [C172]。
SUPERSEDED-OK native_rows.py 原清单对应的普通源码 [C411]。
SUPERSEDED-OK ledger.py 原清单对应的普通源码 [C412]。
SUPERSEDED-OK semantics.py 原清单对应的普通源码 [C413]。
SUPERSEDED-OK model_adapter.py 原清单对应的普通源码 [C414]。
SUPERSEDED-OK P06_LINK_29Q6.md 本次只办第二项和共用边界 [C800]。
SUPERSEDED-OK CLAIMS_P06_LINK_29Q6.txt 本单相邻原回执 [C801]。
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
C22 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\f3_inputs.py | 8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064
C23 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb
C24 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3
C26 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60
C171 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s07\candidate_01\scoring_entries.py | c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3
C172 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s07\candidate_01\f3_inputs.py | 8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064
C411 | sha | T5\cl131_post_seed2_tools\tools\cl131\native_rows.py | a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa
C412 | sha | T5\cl131_post_seed2_tools\tools\cl131\ledger.py | 45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5
C413 | sha | T5\cl131_post_seed2_tools\tools\cl131\semantics.py | ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289
C414 | sha | T5\cl131_post_seed2_tools\tools\cl131\model_adapter.py | 24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb
C800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_LINK_29Q6.md | d9cbe60ee4892f7b6f3cee0ba2287b7ea1881c38f13a3c2260ed71642daee520
C801 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_LINK_29Q6.txt | 00d1723c367b541329592fd06a35aa4b57c1643b230dc22efe121840936d24d9
C803 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\records\intake_link6.txt | cdd7e21dc385fa49941b5047cf0c0f0d0d08f9ee4c80ae8b680618470347871a
C807 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\records\basis6.txt | c65e7e36be045c41dc29cbc46d495f7648bbd11da8d921eac1983043ee898a78
C818 | sha | T5\cl100_f3_scorer\ego_scorer.py | 2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5
C819 | sha | T5\cl100_f3_scorer\reference_predictors.py | c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb
C820 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C823 | sha | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd
C826 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\records\methods6.txt | 1814e8963570b590e8ad6c37fff026b916f3e44b7b99fd2e3decd93bbe821757
C827 | sha | T5\cl100_f3_scorer\REPORT_CL_v1_01.md | b2660d17b8c787970cfd0022ac81c29048f74eb72b26e48a69cc649b08f77e3e
C830 | sha | T5\cl100_f3_scorer\tests\test_ego_scorer.py | 03f8bcd30f410229f06153e4b7b7c894f8e84ed9b202cb26d1339c6a222d73c6
C831 | sha | T5\plan_2026-10-31_first_training\f1_facts\f1_city_facts.py | f2b1dd20a1d8eb43c5d42335f0f83e30618557b7dd793dc4d277478042e4ee29
C832 | sha | T5\cl63_serial_driver\dev_inputs\build_dev_inputs.py | d83e48e240d251a7bf3cc587eb4205fea0fdb02540308f48955318df99b5c442
C834 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\records\pc_6.txt | bec138c79b91bcfc12019784c50f95b698d8a8e4e0716e6e9534e74e8beb0660
C835 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\cl149_gate.py | 04f1bd4b92cb20b7a4225b351f052d71361caaaebc3ae1acc62e05f5944fbe14
C836 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\verify_6.py | 3dce96261929f5319b476b5e9a366144a6c17ca3ce86f3f03f335e2afd1b8fb1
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
