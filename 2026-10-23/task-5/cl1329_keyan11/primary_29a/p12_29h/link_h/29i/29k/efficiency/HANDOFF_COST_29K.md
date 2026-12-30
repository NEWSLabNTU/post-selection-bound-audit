# P12　整格计量前的单块成本与调用位置 [C3500][C3501]

Tier 1 - 本机人工计时。把短例外推成完成时刻会误排资源，须以原始分段、块形和实际命中率重核。未接站，未动原作业 [C3551][C3555][C3565]。
Action: none

**结论**　八窗出手块，点值仅两步求解与回核就需 18194 毫秒，首抽需 11502 毫秒。两次的 certify 含子调用分别占千分之 988 与 980。在这个块上，单改浮点候选或定权上端都解决不了重调段的成本。原计量没有逐块键分布和实际抽次用时，不能给现场完工时刻，不能凭本件停止或重发 [C3232][C3239][C3288][C3325][C3560][C3562]。

## E1　第零步与先定范围 [C3500][C3501][C3550][C3551]

[第零步](records/zero_cost.txt) 先核派单相邻回执存在、摘要、填后绑定与末行，再核原程序、纪律、发布清单及既有证据。原三窗只到整段计时，原静核未做单块拆时。未见支持免做本次新增测量的等效证据，也没有与派单理由相反的实测。沿原范围，既有实验不复跑 [C3202][C3519][C3371][C3325][C3526][C3529][C3551]。

[定稿计划](PLAN_COST_29K.md) 与[相邻回执](CLAIMS_PLAN_COST_29K.txt) 在运行前固定。程序为 [one_block.py](one_block.py) 和 [cap_cost.py](cap_cost.py)。每级一个新 Windows CPU 子进程，数值库线程环境设为一，限五十八秒。固定同一人工双精度数组的前缀，三十帧双轴，独立非零字段构造五列与十列的嵌套压力块。复用三份行以走原组装，仅计第一颗低速出手块。独立随机列不模拟真实拟合依赖或四世界分布 [C3233][C3552][C3553][C3555][C3556][C3557]。

## E2　实测 [C3558][C3559][C3560][C3561][C3562]

[汇总原输出](records/report_cost.txt) 来自原记录的时间戳差和分数位宽，表内分段为毫秒，按各自未舍入值独立取整。RSS 为该进程的驻留工作集，峰值含解释器、库、造例和键统计，单位字节。不是整格进程树峰值，驻留增量也不能当净分配量 [C3231][C3552][C3561][C3562]。

|人工窗数|点值求解 / 归约|首抽求解 / 归约|进程总毫秒|计时前 RSS|结束 RSS|峰值工作集|原记录 [C3562]|
|---:|---:|---:|---:|---:|---:|---:|---|
|2|625 / 164|两者命中|1417|34562048|35860480|35860480|[两窗](records/cost_2.txt) [C3558]|
|4|1181 / 474|1055 / 1151|4335|36356096|38195200|38535168|[四窗](records/cost_4.txt) [C3559]|
|8|12535 / 5659|8091 / 3410|30331|39399424|42840064|43134976|[八窗](records/cost_8.txt) [C3560]|

三档均实退零。八窗总程超过计划十秒晋级线，十六、三十二窗没有运行。两窗首抽正好重复点值，求解与归约调用分别仅 800 与 300 纳秒。两窗、八窗点值第三步重启后仍有超限，按原规则记入 gap_over。两窗的缓存命中沿同一结果。所有冷例的两步所选证书均走求逆路径，没有测到正交路径。未用超限改变判据 [C3553][C3555][C3558][C3559][C3560][C3562][C3239]。

**怎样计时**　直接取原 paired_h.paired 第 45–66 行加载的两个嵌套代码对象，用同一全局表、原缓存大小和本例冻结布局绑定。先调用 solve，再调 consumed，后者内层取刚算的热键，仍实际执行 reduce.consume 和两次 accept。这样拆分多一次热键查找。每次计时含轻量计数包装，未扣探针开销。首次组装、分数位宽统计、全抽号键统计不计入两个分段。只实算点值和原 schedule 第一抽，未执行其余抽的求解、抽间汇总、定权端、真实训练或现场命令 [C3232][C3233][C3239][C3552][C3558][C3559][C3560]。

**成本落点**　八窗点值七次 certify 共 17984 毫秒，扣除计时的 gram、eigen_floor 和 norms 等嵌套调用后余 16036 毫秒。对应 gram 1619、eigen_floor 262、propose 130 毫秒。首抽六次 certify 共 11276 毫秒，扣除子调用后余 9242 毫秒。包含时长不可再与回核相加。未把余项再分摊给单一底层操作 [C3552][C3560][C3562]。

第三步点值的方向分母最大位数按三档为 118、118、119，原列内积的分母为 6479、12809、25216，下界分母为 6586、12912、25324。八窗首抽仅五窗具有非零次数，内积分母仍达 16051 位。这与逐帧有理数相加后分母增长一致。调用计数随窗数增加不能代表实际位运算成本 [C3288][C3558][C3559][C3560][C3562]。

## E3　复杂度和交给加速方的接点 [C3319][C3260][C3232][C3239][C3288]

1. measured_next 第 139 行在每个世界接 paired_h.paired。设块有 n 个位置、m 为三十倍 n、k 为保留列数。一次冷求解走两次 execute，第三步带原借来起点。归约再核两次可行点与证书。求逆路径单次证书的 Gram 约为 m 乘 k 的平方次标量运算，逆与乘回约为 k 的三次方，方向与原列内积约为 m 乘列数。实际成本还取决于增长的分子分母位数。若走正交路径，会按活动集反复选基求逆，本次不能定价 [C3319][C3260][C3232][C3233][C3239][C3286][C3288]。
2. 原抽号二千行加点值，三档不同次数向量分别为 3、35、1463。对本例单块孤立模拟容量 256 的归约缓存，未命中分别为 3、35、1835。计入首个点值。容量 128 的独立统计不是两层联动命中。若每次归约未命中都按八窗首抽冷成本计，孤立块为 21106 秒，按八窗点值冷成本计为 33386 秒。这两个情景都忽略键间差异和内层命中，并非上下界。仅作量级筛查，不乘真实格数倒推工期 [C3232][C3552][C3560][C3561][C3562]。
3. 优先接 plane_29d 第 155–186 行的原列及缩放列内积、方向和下界。精确内核须保留约分后相等、方向界、权重约束、原列回核和两种证明路径。相同列对及帧权重下的 Gram、逆证据可在求解侧复用。归约侧仍按原列、原次数和见证重新核，不能让同一份缓存替代独立回核。不得仅凭相同窗数跨世界、颗号、块或次数复用 [C3288][C3286][C3239][C3233]。
4. 重调侧可按冻结块及完整次数向量分组，保留原先的点值起点、确定性重启、双起点取优与完整 Part，按原抽号和原块序恢复重复次数、缺失与超限。若将来改接，逐项比原权重与证书、每抽贡献、缺口、原排序同值次序和全部端点。只交建议，未改程序 [C3232][C3239][C3288]。
5. 固定上端按 paired_h 第 97–125 行，在没有未定义抽次时，每世界七项各取点值和最低六十抽，最多 427 次 band 请求。每次未命中遍历二千行，每行跨全部可换位置，共至多 854000 次向量内积，四世界合计至多 3416000 次，另有构向量及排序成本。相同向量可命中缓存。须保留 V 的下包络、固定损失的上包络、三颗与有效次数分母、原分位插值和稳定排序。该段未单独计时，未另写内核 [C3232][C3319][C3561][C3562]。

## E4　前提底单与命令扫描 [C3479][C3563][C3564][C3565][C3566]

本会话的 [记录](records/session_cost.json)、[前提底单](records/premises_cost.tsv) 和[破坏性命令扫描原件](records/audit_cost.txt) 一并保存。截点内二十条命令和六个新增事件，未命中破坏性或远端命令。扫描仅到本次会话截点，不覆盖 V8 或解释器内部。手补为脚本派生的三个本机限时子进程、采集器后摘要、记录、扫描和底单生成、本交接及相邻文证与门检记录。没有应到未到的具名输入，没有现场命令、SSH 行段或现场读数 [C3552][C3553][C3558][C3559][C3560][C3563][C3564][C3565][C3566]。

```claims
C3202 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3231 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\meter_h.py | d295d70d54061af7c4efbbf2381fb4b89255e173de61ad8403498603508f67ce
C3232 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\paired_h.py | 27934c8bd26314aae4f876be5b8cdbdbdd798f7c6da30302f20cf6a6e1c4369b
C3233 | sha | T5\cl1329_keyan11\primary_29a\block_29g\blocks_29g.py | f9c50d792304a9665217227d8126ed67efd6071e0ba4f6acaa442eeed80395a4
C3239 | sha | T5\cl1329_keyan11\primary_29a\block_29g\reduce_29g.py | 596d5b1865fd1fd83c5e35a414ae0537bba3387e96b1903b413c7aa65f2ad7fa
C3260 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\chain_i.py | 91026305205d4f1fe458332b9da1985035d5e1870948fba9b40511cdcdf76949
C3286 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\exact16.py | 377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc
C3288 | sha | T5\cl1329_keyan11\primary_29a\plane_29d_r2\plane_29d.py | 2f4f76959970cb597d562ed1bbd81d7cc24264a9b41786f14723a1235fc28b71
C3319 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\measured_next.py | 6417f833ecd36c2951d18c90de47c266aaa4ac932d7d4426549e2c8b9535629b
C3325 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\records\wait_next.txt | 2da2667fa770a68cb64ba37633ee81a58e2487d2d55da07d52d480dba31e9322
C3371 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\HANDOFF_FULL_NEXT.md | a3ca0be1a7e206e6f5a2099b93bdd3ce397496d109dc1dca3320494c934fe29e
C3479 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\pages_j.js | ce062d64553d196601fd1d8e482a0edc04ab4e174a18e28f71d366787d8c791d
C3500 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_METER_FIRST_29K.md | 2a35fca11abba2173159cfda3db9c0596c7967e6ad01dd91f3c72a798bd3785f
C3501 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_METER_FIRST_29K.txt | 6f541b36c76c5953641397975a030a6af2b72811266b241cbe7fa126c7277362
C3519 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C3526 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\HANDOFF_METER_29K_r2.md | 50ca4b371fc85ae4cf8ce9a72a21f8c95896c55fc458df88db5589a28cbddb6c
C3529 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\CLAIMS_HANDOFF_METER_29K_r2.txt | f5e54b36a8db40f6cc30e1e5565b4dfc73a45c2bab3d435479ede8f552686a7a
C3550 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency\zero_cost.py | 4ebb926713af891b30840f3f5fd0ead875e1b0b01370e630e7a9a84e3824d175
C3551 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency\records\zero_cost.txt | f753fb0778340eed8cbbed45dd095ff04a794d133a2b8858777adb882ad18f2c
C3552 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency\one_block.py | 384bdf89c4306c8112ba58ff793ce78d7781b8244c3a18d76a80c2368855a472
C3553 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency\cap_cost.py | 12fa1c3b84005c4cf4911ccfd2c7cf22cb77eda536ad5adc41d39f64cc8ac341
C3555 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency\PLAN_COST_29K.md | 384cb7eca94ef6d89acea0c3e5a040a7bdf436bb178880a06889478902e6745a
C3556 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency\CLAIMS_PLAN_COST_29K.txt | cd1c205f92c3b9b6807862baab458a83fdcd3c1fa829ca0d6799194716e3fc2f
C3557 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency\records\gate_plan_cost.txt | dcd818dd1ebaf2d51efb48798ba293a305e6e057e3edfe12369caa564d853d5f
C3558 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency\records\cost_2.txt | abd2ceb9a9f61a1cba06ed00dcc752e4e88c2c32cd4197b61e95bbec4aff91a3
C3559 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency\records\cost_4.txt | 08a0832fb4f4ee44aa6b6385cd847d33bc90f7e5bc2f909385783b7454eae0d3
C3560 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency\records\cost_8.txt | bb6873c7647115513363ab731a70f359e3053fea09c3a563f9634f344eb36831
C3561 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency\report_cost.py | 02ac4507f12f6179c9db479b4f2b86b973ec59bab3918812ef8b851baea9d40c
C3562 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency\records\report_cost.txt | 8642f7eb51cc3f23bdd8dc570d3fa433571931383e63296358bd9aaca86cbf8f
C3563 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency\records\session_cost.json | b664a0a4a51f648fef422977b88fedcb0c63c0469657198acf039901c9224db4
C3564 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency\audit_cost.py | abbb456f72895bba00fe1510d35fdd00958382eb32cd6132de0766b24e04fbea
C3565 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency\records\audit_cost.txt | 45497ccd20713ddc98a669f394dcc36c64e6c9da438a9e3988852e0bab6eab62
C3566 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency\records\premises_cost.tsv | 3b18c6d66f49c3e82d522bd54749c7956b2b183ca7e53f5b41a5d0ce63828f84
```
