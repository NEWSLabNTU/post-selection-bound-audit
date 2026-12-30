# 29L　首格原域程序的本机人工验收计划 [C3700][C3701][C3725]

Tier 1 - 误用旧总入口、错误批次或外传逐窗都可能越权。本段只验已装配的单格程序和受控回码，不发站，不触实件。增加跨格顺序凭据另版另验 [C3700][C3800][C3739][C3743][C3744]。
Action: none

## 第零步 [C3728][C3729][C3737][C3738]

同一派单及首段交接再次核相邻回执末行、登记和实算，均相符。上段只到内存请求，原账本岗适配仍需原合法块和原序。旧程序首颗确定窗序，原抽按三份元数据比回。旧九颗入口和旧解码超出本次范围。按新指示只留同域原收件六项身份比回的工程候选，未见针对本段的相反证据。第 07 版和 v4 继续执行 [C3700][C3701][C3725][C3726][C3519][C3202][C3730][C3731][C3734][C3735][C3736][C5126][C5127]。

## 验收计划 [C3746][C3743][C3744]

下列各行共用本目录 verify_site.py，完整路径与先定摘要见末表 C3746。首出 records/verify_site.txt。仅解出请求内封装程序，在内存虚构的文件接口上执行。真实远端命令、系统调用、包装器与时窗不在本机证明范围 [C3746][C3740][C3741][C3742][C3743][C3744]。

- 单格成员。比较实际请求内十一件完整字节、工作程序摘要、固定目标和独占新位置。收件正例相同请求应过，日志请求只多一个空格须拒 [C3746][C3743][C3744][C3730][C3732][C3733]。
- 同批六项。三颗各二件的虚构原收件登记，输入原始字节、大小与身份相符只开各一次。单改一件标识或摘要、少一条登记、再开一件、越权文件均拒。旧收件只解对应身份项 [C3746][C3739][C3730]。
- 每颗 5858 行，后两颗倒序，索引随实际行序递增。前三种替换数一二三循环，单改折、索引、替换序、动作、同键菜单或使对象出现重名键分别拒绝。非所取段含带引号嵌套对象，不能混入投影 [C3746][C3739][C3734][C5124][C5126]。
- 全部两万抽按原构造与三颗承诺比回。合成参照由同种子独立每百抽累进，单改首份承诺拒绝。首尾门开，中颗门闭，基准十六，前后两颗 S、N6、CG 增量为六、二、二，中颗的 S 为十二。手算 A25 交叠、D_A、总差均为四，其余分项为零。A27 三层规模为 1953、1953、1952，各层 W2、W4、W1、S 减 CG 依次为四、二、六、四。所有可用抽同值，带端与点值相同，H 缺。前段缺真位的人工例不再做 [C3746][C3731][C3742][C3739][C3718][C1714][C1641]。
- 域内汇总与回执各独占写一次并回读。只改汇总为已占应拒且保留原件。外侧只认固定行政回码和原口同号双流。单改终端附加内容、包装器退出、登记退出、错误流或请求摘要分别拒收 [C3746][C3739][C3744][C3733]。

## 前提与未覆盖 [C3745][C3740][C3741][C3746]

pack_nd_site.py 是未运行的组包草稿。静读明确原替换只作用于末尾字面量，改用 assemble_nd.py 首次组包。底单与扫描随终交。计时和自身峰值仅本机人工规模，未批准正式工程启动或验证站端权限。首格若需供另两格恢复次序，单列增量，不改变本段验收预期 [C3700][C3732][C3740][C3741][C3745][C3746]。

```claims
C1641 | sha | T5\cl1329_keyan11\aux_28i\aux_i.py | b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d
C1714 | sha | T5\cl1329_keyan11\aux_28i_key\aux_i_key.py | 125b82840ba47b5e19b8c41662f1c2d5951db21c70798c82970428a7d61e6dfd
C3202 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3519 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C3700 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_AUX_PARALLEL_29L.md | 4c9fe8cf9fa5fb2584e53668eb9e236887da3719c91a0ebcc02d11ffb9237f41
C3701 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_AUX_PARALLEL_29L.txt | e40b14edeea9eac7f7de41138c58d6ef7e41a8c819a476aaa501ce653371bf76
C3718 | sha | T5\cl1329_keyan11\aux_29l\records\verify_nd_l.txt | 6f5f02fa6a5f25794720ee919201d16f70d1af78ec01e84ddd3f1e6c14663cd2
C3725 | sha | T5\cl1329_keyan11\aux_29l\HANDOFF_AUX_29L.md | c1292364f0785df010202dbb9020ab2b2493ced033ed74c9f234f32a01195cbd
C3726 | sha | T5\cl1329_keyan11\aux_29l\CLAIMS_HANDOFF_AUX_29L.txt | 701ddb8f9a5e09a2a745e4e4c368ecc947928c30c7cd2172d29586fc5060bde0
C3728 | sha | T5\cl1329_keyan11\aux_29l_site\basis_site.py | 85d7d61a38f3f5d1224b0544002cf8ae82c656edea655f334143a1a59ac30d76
C3729 | sha | T5\cl1329_keyan11\aux_29l_site\records\basis_site.txt | f06385aefb8e6e6abb9ad3db080903902a1c22ed7a00910bb54304b757c61193
C3730 | sha | T5\cl1329_keyan11\four_tables_28g\job_g.py | 05be78b70391f69de32b0e3f7218d4a540490dcd76048a3282d80fe0963f5625
C3731 | sha | T5\cl1329_keyan11\four_tables_28g\old_g.py | 23dd39c0a8f1c9f1fa8e0c5c5e208c689691963c770135bc509a1f13ef9669ec
C3732 | sha | T5\cl1329_keyan11\four_tables_28g\pack_g_r2.py | df52972dad9c5ca137992b4b9c5208797e799c66acd54e48736fbfeb071139c4
C3733 | sha | T5\cl1329_keyan11\four_tables_28g\receive_g_resume.py | 4b87472ca75ec011312514c447cc05a7270909b10f9f9574d8b8d590a6443d01
C3734 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\aux_29l\ndp29l.py | a3f8cb3b2a90dff9c7759de52388689495bfa5e2c39d781893c3fded33771c64
C3735 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\aux_29l\HANDOFF_NDP_29L.md | dd69362835b334bdc7ca87dd97e35744130fefd5618a8056863bea70cff33a82
C3736 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\aux_29l\CLAIMS_HANDOFF_NDP_29L.txt | ae9cda52f218001594aa811db9fe95b3d883b9009e694646fc83e63d1548d380
C3737 | sha | T5\cl1329_keyan11\aux_29l_site\pre_site.py | c2636df066e369c3f7413305d1938421672359a3a31c8f67c7de64908b125845
C3738 | sha | T5\cl1329_keyan11\aux_29l_site\records\pre_site.txt | f6ef50aff5fe88bb228728076144742738ebf9130c1729a994b941785184551d
C3739 | sha | T5\cl1329_keyan11\aux_29l_site\site_nd.py | cdea23a3874f09a256c5a354699335b8494ac876f2476198db22b5a704b5435a
C3740 | sha | T5\cl1329_keyan11\aux_29l_site\assemble_nd.py | 094f162c5e87028748dcd156464d7a11e03c0ef6cb16216bb17fb53c8f0359c2
C3741 | sha | T5\cl1329_keyan11\aux_29l_site\records\assemble_nd.txt | 95ba2953c98950e07e7c51f214b7c6ccef259bb2c7440343d247e3cc3a5f2c15
C3742 | sha | T5\cl1329_keyan11\aux_29l_site\old_draw.py | 019c2de0b15346aac955d8850ade533d8d8c44fb93b6f2c3577f4485adca927f
C3743 | sha | T5\cl1329_keyan11\aux_29l_site\request_nd_site.sh | 1099eeb2a46ed19b51f4a2be69f2c73707a52a352c5ca33bc078c3c836c4ba1c
C3744 | sha | T5\cl1329_keyan11\aux_29l_site\receive_nd_site.py | b857cb61fb982e614cae51d8aa713b09c784362484fa5251f667116538c2d193
C3745 | sha | T5\cl1329_keyan11\aux_29l_site\pack_nd_site.py | 3cf7c783e83b9c7ee853a05c49f35d74c40176b298038651ffa2053298aaccca
C3746 | sha | T5\cl1329_keyan11\aux_29l_site\verify_site.py | 76755b4f207a61aa6a02ea401d08413886eaa1f6f21fc45002e1e9dacaf1cbb1
C3800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_main_29.json | 6385031bacec1b8a57184a80a35c35d97a4648e54133567a4d48833d3f4e6c20
C5124 | sha | T5\cl1329_keyan11\aux_nd_28k\cell_k.py | 3f559c49fd04d6a78706f9e90e926a779ba7b8c3fef506373038601ca86c0cea
C5126 | sha | T5\cl1329_keyan11\four_tables_28g\cells_g.py | e4d8ebd57c316858b52968de4fd9bf9a4eaaba635e93252b419f673c1669b9c8
C5127 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
```
