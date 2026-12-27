# MTR WOMD 主表与保留项本机差异验收计划 [C900][C902]

Tier 1 - 错批、换列或泄露会误导论文并破坏保管。只做本机差异验收，出错原样保留 [C900][C902]。
Action: none
台北 2026-12-27 02:12。本单只备审。原版验收及已完成的研究不再运行。速度另单，本单不取实际值、不占号 [C900][C910][C902]。

## 第零步 [C900][C901][C902][C903]

分别先核两张相邻凭据存在、原摘要、末行通过、填时后绑定，再核两份正文。原单与接收位置补注一致 [C950][C951][C954][C955]。
第 12741 号只有同批行政状态，联合退出为零、验收码二，未列保留项。原核收和复核也未接真实主表或名单。已准范围内未找到可直接交付成件。原分类器只给去重类别，原口默认把两个流写在共同目录并回显。与派发理由相符，未见矛盾 [C301][C350][C617][C952][C953][C932][C904][C902]。
本次仅补读取边界、原表校验、名单收窄和双流去向。原发布件绑定代码的核对与个人目录上层权限观察已留原件。原父退出所列摘要属于子进程双流，不能充当联合验收文件的历史摘要 [C956][C957][C958][C959][C921][C920]。

## 两项要求的首次核对 [C900][C902]

同目录 request_held.sh 与 receive_held.py 分别为候选请求和接收器。检查脚本 records/check_held.py 的 SHA-256 为 94aa31a747f27dbfc69eec460b06c74972e14e1c67df825d345bf1a8c43126e7，首次运行前取本计划填时后摘要，排他输出 records/check_held.txt。文证入口为 records/doc_held.py [C960][C961][C962][C963][C964][C965]。

|性质和预期来源 [C900][C902]|通过例及预期 [C964]|逐次只改一处的拒例及预期 [C964]|
|---|---|---|
|一。同一完成批的合并、退出、验收、出口及原表逐级绑定。主表仅原四行、原序八组三列和状态与门限，名单仅原栏目和类别 [C301][C920][C921][C922][C923][C925][C926][C935][C936][C932][C900]|用历史行政身份和既有两项声明构造内存四件，原请求仅读四个固定位置各一次。四行原样、空格不填、字节精度不变，名单与手列七对相同，原文及计数均不传 [C964]|只改目录为下一批，在表前拒绝。另单改退出码、发布摘要、验收、出口摘要、主表摘要或字节则按层拒绝。分别只换列名、少一行、错成员、填空或错级别，或只改一处保留标签、原因、末行、返回字段，拒绝整包 [C964]|
|二。原口主机、词检、请求、编号、双流摘要、时间和真退保留，双流和交接只进本人独享位置 [C902][C904][C933][C934][C959]|绑定原口只在虚拟日志根编号，传输替身一次，固定主机参数和原请求字节，普通记录仅有请求、元信息和索引，控制台为空。核原账户、指定新子目录的 synthetic 分支和五件独享、双流与交件回读一致 [C964]|仅改一条允许身份为其他读者，拒绝。仅将输出路径改至普通工作目录，拒绝。两例均不修改真实权限 [C964]|

本机只替换传输及站内文件系统，公开日志替身在 records 下。指定个人接收上层仅按名核权限，创建专用子目录和 synthetic 分支，不列兄弟项。实取分支 once 保留未用，实发必须另经统筹核准，严禁将候选请求单独交给默认日志入口 [C902][C904][C960][C961][C964]。
SUPERSEDED-OK ssh_log.py 保留原岗实际使用版本与本单指定原口，其他分支不替换 [C902][C904][C933]。

```claims
C900 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MAIN_HELD_PC_20261227.md | c2d4233600cc3721425a7e8ed8fbd7b070cb1cf146f61e134d0e5b8109fb22b7
C902 | sha | T5\cl_mainline_coord_resume_20261226\takeover\MAIN_HELD_PC_CUSTODY_20261227.md | 53ed20a56eb4de24d92f85c5bc4c9f5d313834550df036e2f014cd8c3073ac69
C910 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_MAIN_HELD_20261227.json | 83a2eaa53ac094ca50d633d8158d7ae23d3a830ccdeb61818f5a2c828cfb10cb
C901 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_MAIN_HELD_PC_20261227.txt | 77e058dbba6fa0687b614fe306a7281b7bb0b33a0cbf73813460e3d52d64c631
C903 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_MAIN_HELD_PC_CUSTODY_20261227.txt | 3c1f23216cb1256f184fce0e37ea3ed5ff7b5bd0b3731370ae99249602a74e3c
C950 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\step0_held.py | 84113098fc9db7e7d511aa4dce72026748e56cc18cc92404100288deb5805c12
C951 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\step0_held.txt | d4339dedd7a30fa501ed9679c01275b5b8724efcfbfb9476ff9a43c3d204d9dd
C954 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\custody_held.py | c5f3d4cd744fe729fb03e8bc0fa19b44e452afb5630fdc43758ff570f1f9841a
C955 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\custody_held.txt | 1b4602ef24751052c1676a0c189679d84b6c8754aa7bb54c52a3e44cf11b21fd
C301 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12741_10.4.42.241\stdout.txt | 8d448727bf4ea631f062a849c7bcddd85fefe8c81baf83f9b0d2fb188c2df4b7
C350 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_JOINT_AND_POSTJOINT_PC_20261227.md | fe3b7816571baf38fc2182ac7e97d0f029c31c419bb4d96e44c9f07f94466f67
C617 | sha | T5\cl_mainline_coord_resume_20261226\takeover\POSTJOINT_REVIEW_20261227.md | d7c33cd5f6a7491536091bba7ddad08af61aebcd72d150ae5121b677d8a37745
C952 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\source_held.py | ea1c3de394bf27c4e89bc4e06c5f9ebb6facd3e3bf066bfaf5e976578ef98a90
C953 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\source_held.txt | c85376e7af068c45d85ea3ac91d8f8eaed99e519150958fdb5739ed2c17e7068
C932 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\postjoint_pc_1227\held27.py | c0e581eafe7404965722276309b9125f8b7bbc5b02aa4b150e4d43cc66052575
C904 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C956 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\refs_held.py | da82e1b0f29c3f25964da35cb29f5d14fade4ee04029d557c52f3ad85059f69f
C957 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\refs_held.txt | 1ab24630182369ab9da5428fa00398850fa775803f5d52243caef6cf94c30373
C958 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\observe_held.py | e00a0d480bc26771787bcc4d0f61e53a2c92fda6fd549128d06c7f9ee63e8284
C959 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\observe_held.txt | a66ddeb4c2bf430f99c2aa8f4b5f0fb0348b17aeb80059617be9630b04ea0c63
C921 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\parent41.py | 95356fcb8fbe3397730eed710829b9d09b74dc39af7e775e68992b959274ccc1
C920 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\joint41.py | 0a705f6a22d74c7cf7bf56fe97aba5009c8d9e78c4613c2a88bd2474f6c1df92
C960 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\request_held.sh | 72db2c0a1841568656e1d54bc586426f6b8d0b075d47789311ed919d04d56bb3
C961 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\receive_held.py | e4e1a98da89344d11b856a47155c4bf70b3dca33bede2f06d379f0f0c3df91b6
C962 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\layout_held.py | 6e2a4d2abefa97db22ffa6fb18581477af192dd97c3b583f3fe2f7bd7801c87b
C963 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\layout_held.txt | a73f23fe27b9563b5e5b98406d22185dad1b79626b64f90023e53ac00298f36b
C964 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\check_held.py | 94aa31a747f27dbfc69eec460b06c74972e14e1c67df825d345bf1a8c43126e7
C965 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\doc_held.py | 47da9d9a30a19679395318cd636ca4eb900db9e787664ce94542b84c6fe19d9c
C922 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\mtr_parent29.py | d3b6f1c37ef4b74a9b8a5236f5b22a8d4c991f140a220a1c1ed90861738bd2e4
C923 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\check_extra42.py | 9bbc897a9018207391198bcdcc905bc16d48f96cb6edf85bc091515c2427dbe0
C925 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\mtr_sink40.py | 711fcaa7b14664335e8112d39c1885d853643e866ea68ac3fb6309ac5089874b
C926 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\check_records42.py | 8b59a38789fa07f65532e91c7a537ff68cd2463c8a0db3090fa8927ddcdbd510
C935 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\dual.py | 0f6c503067c2e9e82c1621e43816efcfaa1ca060cd946bc8a8b0ca697304a66e
C936 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\joint.py | 88ae5337070ce4e95147db974fd5c5c947de61fc07ac90ff0e9bb9be89f83d14
C933 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\carrier26_r2.py | f74b2efbf96230118428301fca1eaf446010cded0e5dfe3259ddeef95587f228
C934 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\look_all0.sh | c24fc70fee5df3ed1fbaf8bab78809cbc94ddf906b7868b979d29b7a514adc59
```
