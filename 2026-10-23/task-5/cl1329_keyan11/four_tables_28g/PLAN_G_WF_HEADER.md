# 三格原域入口的本机增量验收计划 [C831][C835]

Tier 1 - 原行支持、评分轴或保护出口错位会使新表或交接失效。本计划先定仅本机自造验收 [C830][C831][C835]。
Action: none

本件取代未运行的 PLAN_G.md，仅接续同件颗号、过门及抽号补核，旧稿连同旧包、旧脚本留档，旧稿不再执行。尚未开始合成，原口径、数值预期和旧行承诺不动。本次有效候选仅 request28g_wf.sh 与 receive_g_wf.py。新单和原岗说明的填时绑定、摘要和回执均核符。旧入口在解构后直接入组，跨颗均值无法排除串颗，未见矛盾 [C917][C921][C922][C923][C924][C926][C927][C928][C929][C930][C931][C932][C933][C940][C941][C942][C943]。

## 第零步和范围 [C901][C911]

原单、短注、修复单及各自回执已核摘要、填时后绑定及末行 PASS。原单只例外准三份菜单身份。旧表同集合有整列证据，未要求新交集等于旧集合。首错来自算非标记行数，修复前未落请求。三项依据与上述证据未见矛盾 [C831][C832][C833][C834][C835][C836][C901][C907][C909][C911][C913][C914]。

本次新请求及六件固定，直接从请求取工作程序以非主模块名载入。本机不调用发站入口、主程序、原域文件服务或旧试验。旧印行索引直接沿用，模拟用另一份自造整行承诺。绑定工具仅按自身设计读取 [C759][C795][C905][C915][C916][C932][C918][C919][C920][C929][C933][C934][C935]。

## 验收计划 [C831][C935][C1800]

以下每行共用检查程序 check_g_wf.py，路径和 SHA-256 见 C935。自造输入见 C934。合成数值独算绝对差不超过 1e-9、相对容差零。原印行仍须逐字同一。每个反例从通过例只动所列一项，预期拒绝须原因及类型吻合。计划摘要和回执在首次运行前交代，原始输出拟存 records/check_g_wf.txt [C934][C935][C925][C1800]。

|性质及来源|必须通过的自造例或静核|单项变化与预期 [C935][C1800]|
|---|---|---|
|同版与准入|核请求、内嵌工作程序和六件顺序及摘要，核原代码三个身份登记，路径去重共 26，活动只读事件通过|模拟打开事件改写位或改路径，分别拒绝 file [C831][C850][C932][C929][C935]|
|同件核颗|新旧请求仅内嵌模块行及工作程序摘要行有异，前五模块相同。原整数整颗号、实际门、全抽号和首段凭据同符，前缀合成取两抽，正式取原 2000 抽。新收件只认新包|分别串颗、把整数改为字符串，均须 wf-seed。改门、清空通过颗行各拒绝，未过门本来无行时须 wf-unpassed-no-rows。单改全或首段凭据均拒绝 wf-draw，旧包须拒绝 request [C850][C917][C929][C932][C933][C934][C935][C940][C942]|
|分块与顺序|三格各三颗，七个自造键，反序表按键还原，拒用未过门颗偏移|分别改单个替换坐标、外折、身份凭据、块尾、增量、抽号摘要，须依次拒绝 nd-R、key-fold、ab-version、trailing bytes、ab-W、seed-draw [C730][C759][C919][C934][C935]|
|旧行和新总体|旧拆分取后四键，新共同取后六键。按四类字段集逐列独算点、带、旧随机除 H 和分档边界。仅一对正增益为 2，余为负 1，旧随机期望为 2 乘抽中率。新表除 E，按逐窗较小菜单量核六方向等量列及配对带|旧 E 列改一个数拒绝 old-print，单删一键拒绝 key-coverage。抽号保留重复，三抽两端按线性插值。键数仅描述自造覆盖 [C730][C759][C833][C918][C934][C935]|
|总体先行|槽划分可异，去自车名单同集，先存总体再读历史，子档依次 3、1、2|单改同一场景的 Wayformer 自车身份并在其三颗同步，须 POOL_GAP，仅登记缺项，不读历史，总体逐字不动。另改一折拒绝 speed-fold，保留总体 [C795][C831][C919][C929][C934][C935]|
|三臂补列|自造非零校准，稀疏端依次 1、2、3，拥挤端 7、4、2。两尺度高减低为 6、2、负 1，等权配对差为 4、7。逐项核点及带|只改一个对比值拒绝 paired-check。另改一个中档速度使正权层缺端，须保留缺项和空判读 [C795][C831][C920][C934][C935]|
|保护收件|原编号、请求、双流、元记录和退出均符，附项有件与缺件两态各回行政字段，兼容日志换行|逐次单改请求、审计本、包装退出、尾流、错误流、落盘错误流、编号、站退、主机、流摘要、时间，分别按脚本固定原因拒绝，不生成占用及收件 [C831][C854][C933][C935]|

## 前提文件与扫描 [C1800][C935]

前提为原令与短注、原三格程序、已核索引、固定包、接收与自造输入。背景为原交接，工具为绑定核对及文证。脚本、计划、首次运行和本机命令的逐件底单及破坏性命令扫描随本次终交合附。真实文件、原域可用资源、退出与接收均未测 [C772][C806][C901][C903][C905][C907][C911][C916][C932][C933][C934][C935][C925]。

```claims
C730 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
C759 | sha | T5\cl1329_keyan11\four_tables_28f\table2.py | 347c3d068e245d8185993f5e30c71031b01ca43843fc17608902d44adf5fef30
C772 | sha | T5\cl1329_keyan11\four_tables_28f\HANDOFF_T2_28F.md | e29a265e078c0d4a2b501471d2a59caabcce8fee6d0fc1efa7918b3cec8ed4c1
C795 | sha | T5\cl1329_keyan11\four_tables_28f\extensions.py | 92938f040f6ca54ade1a4765a2363da469f901ec1723684c28d39e1f039a06fe
C806 | sha | T5\cl1329_keyan11\four_tables_28f\HANDOFF_MORE_28F.md | 9bf5ba4a184e858e8ea5b6dd36ece8d45839a1e43d5a032aa2a39318baf19a5b
C830 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_28g.json | 31b63d4daaf216aafe7df69118657959d90471c9d0065d87b90d058cd17f0324
C831 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_THREE_WOMD_ORIGINAL_28G.md | d0239b3a233f16962b1505a4d6035143b35b32855ab4ac0f1add960673192336
C832 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_THREE_WOMD_ORIGINAL_28G.txt | 19649cbf857e16f1502e340349500e5988f854fb8a150f7b75cbbd89f2c79001
C833 | sha | T5\cl_mainline_coord_resume_20261226\takeover\BRIDGE_AB_OLD_SUPPORT_28G.md | 3643535e6cb2fa3a9ec65ce8f917d9fe782196ea2fe4fca07943a0c5cf196e86
C834 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_BRIDGE_AB_OLD_SUPPORT_28G.txt | c1544952e981f0686dfec226b08d12a9c3f70e6fd56e142ee8ac0b097f4de474
C835 | sha | T5\cl_mainline_coord_resume_20261226\takeover\REPAIR_PACK_COUNT_28G.md | 04ec91c78812e9cc259588273e43c4b1279cc2b0a03daa43e665197e3c723143
C836 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_REPAIR_PACK_COUNT_28G.txt | 567b5f6706de33d3269af5cf5c56dac56be13f47dbdd7a57ffad1339af279fe1
C850 | sha | T5\cl1329_keyan11\deep_1225\deep_02.py | 72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2
C854 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C901 | sha | T5\cl1329_keyan11\four_tables_28g\records\zero_g.txt | c2b2b671a10b4a0de7928b6b4347bb747fd56fcb03067fa405ba877b3832ca1b
C903 | sha | T5\cl1329_keyan11\four_tables_28g\records\bind_g.txt | 80734e66f479b1773727f10b3b96972edff69d62f62b52ff303414179e13740e
C905 | sha | T5\cl1329_keyan11\four_tables_28g\records\index_g.txt | b47050a2663cf4f82fb999d8a3d9345da51ca1e63066187d74c51e7baa326d29
C907 | sha | T5\cl1329_keyan11\four_tables_28g\records\bridge_g.txt | da9ec2c6eff73e99569d2f40b6c744be4beabb4895179e53d75ecc64cb5524ab
C909 | sha | T5\cl1329_keyan11\four_tables_28g\records\pack_g.txt | adbd01c4d9ee8a373c687234a9a44200b3aeb35ac1dd3c4672b8b47102d581ba
C911 | sha | T5\cl1329_keyan11\four_tables_28g\records\repair_zero.txt | 56b8d06d505bcf806e8016c041e9bfa5be0ddba1403a9759daa32f4cdb5a58ae
C913 | sha | T5\cl1329_keyan11\four_tables_28g\records\marker_observation_g.txt | c3566d874ff15d296a2c4fed6e2cb4359210a761f972c6f88e3be97f6e676e73
C914 | sha | T5\cl1329_keyan11\four_tables_28g\records\marker_change.diff | 4c5373ee2aa1933be388e482bde3cc4c01c1f1dcbc910b23b600eebc6b422f2e
C915 | sha | T5\cl1329_keyan11\four_tables_28g\pack_g_r2.py | df52972dad9c5ca137992b4b9c5208797e799c66acd54e48736fbfeb071139c4
C916 | sha | T5\cl1329_keyan11\four_tables_28g\records\pack_g_r2.txt | 29c27af99e5c3d454d22f07e9479bed5e2a42a19b1ce558db076c52593210ac2
C917 | sha | T5\cl1329_keyan11\four_tables_28g\request28g.sh | 1ba8f453f6fe57eba8bf329c4e786f0151756bcd76e52b51280f967fb8df3927
C918 | sha | T5\cl1329_keyan11\four_tables_28g\old_g.py | 23dd39c0a8f1c9f1fa8e0c5c5e208c689691963c770135bc509a1f13ef9669ec
C919 | sha | T5\cl1329_keyan11\four_tables_28g\cells_g.py | e4d8ebd57c316858b52968de4fd9bf9a4eaaba635e93252b419f673c1669b9c8
C920 | sha | T5\cl1329_keyan11\four_tables_28g\additions_g.py | 6aabb2055a26cb571442b541190b15464400a4ead67a6e9da3176f61b36ad609
C921 | sha | T5\cl1329_keyan11\four_tables_28g\job_g.py | 05be78b70391f69de32b0e3f7218d4a540490dcd76048a3282d80fe0963f5625
C922 | sha | T5\cl1329_keyan11\four_tables_28g\receive_g.py | 3ba1a504891319447b0759a20edd6ed5cd0abe0ccee18bea74176ccf8c6b399a
C923 | sha | T5\cl1329_keyan11\four_tables_28g\synthetic_g.py | 76ced645d749d85b941e48d3553c533d7d2fb5ea916cb6f1b189d39b3bc4afb4
C924 | sha | T5\cl1329_keyan11\four_tables_28g\check_g.py | 26679977358baee16e9518041b31966538b6c2d19b3846244d0df46408deb682
C925 | sha | T5\cl1329_keyan11\four_tables_28g\gate_g.py | 43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569
C926 | sha | T5\cl1329_keyan11\four_tables_28g\PLAN_G.md | cd9434f7805d843fe2e5a9d1b7b8f7903fba3d23770bebde3e545c7200c2cba0
C927 | sha | T5\cl1329_keyan11\four_tables_28g\wf_zero_g.py | 9c46ca3f5c71d7adc8650c29b784e6f28f5705d93186e1f9bfaaed9638aa12de
C928 | sha | T5\cl1329_keyan11\four_tables_28g\records\wf_zero_g.txt | 9948aeb860cbfa6d4752956d2686ec1a6dea4c25211661f6dc65de82490e8d52
C929 | sha | T5\cl1329_keyan11\four_tables_28g\job_g_wf.py | 7f1d2eb7a4dd5aad70de5739ae3b68f6d1e2d9ef2fcd4dce2b12a07ca7fbc97c
C930 | sha | T5\cl1329_keyan11\four_tables_28g\pack_g_wf.py | 1659e1f50ea4067ae5c5aa3aa4f81de9d89b257414b0364fae4160530993fd47
C931 | sha | T5\cl1329_keyan11\four_tables_28g\records\pack_g_wf.txt | a3c83975b8136be9c8ae632a699de2ad2dcc1ff9dd83f18e8f5a38a4bcebafec
C932 | sha | T5\cl1329_keyan11\four_tables_28g\request28g_wf.sh | ed624d5a3ee9d2f41eeb8ca81381bb455e0c2779811f2c5d72648e955a71f13f
C933 | sha | T5\cl1329_keyan11\four_tables_28g\receive_g_wf.py | 7751cfdddcf987722d6fc65337698d58c2abdeba03036823f3cf27c3b65cd695
C934 | sha | T5\cl1329_keyan11\four_tables_28g\synthetic_g_wf.py | 5f9a587910131801ab1b6b984ce8a4f1abc96620e22af79564fb181d27ea6a5c
C935 | sha | T5\cl1329_keyan11\four_tables_28g\check_g_wf.py | 6c9b3a07546f7621b553c7aab2a842404e36b1e57fead22af651be65f66f2f3f
C940 | sha | T5\cl_mainline_coord_resume_20261226\takeover\MATCH_WF_SEED_BEFORE_28G.md | f0ba711f42b250b4d69058ed803c4a0dc838f7673fb8fcc2494f1dfa4f965759
C941 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_MATCH_WF_SEED_BEFORE_28G.txt | ccb1997d183814046f9f768ddb5af5fddf03635cd958bfa06442ceeadc3688a8
C942 | sha | T5\cl1328_wf_origin\womd_schema_28g\HANDOFF_WF_SCORED_SCHEMA_28G.md | 0cda7e41d38c935f2f1b1cc6d0ac73d0eb220956d726f56c5f3e1f0afeecf1a5
C943 | sha | T5\cl1328_wf_origin\womd_schema_28g\CLAIMS_HANDOFF_WF_SCORED_SCHEMA_28G.txt | 1b86cfa69b7ef6a5d7d7ac3bbc40441d667d02a839b4976c1297271da7c56ebb
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
```
