# MTR WOMD 恢复连接后交付主表与保留项 [C1100]

Tier 1 - 只读既有汇总，若泄露或错批立即保全记录停报，无重发 [C910][C1100]。
Action: read-only receive_after_timeout.py
台北 2026-12-27 09:08。研究规范第 07 版。按本人本轮原话和原委托。只交 MTR WOMD 原 241 保管岗，独占短槽自收到本单至完成下述两步或任一步异常退出。仅向本人交表。速度接口另单，不接续 [C13][C27][C910][C1100]。

前次两号在建立连接前超时，已结单，原目录和旧证不动。统筹已据原始输出独核，不依据缺引的交接草稿。收前次原验收及新定址专项。新接收器只改本机三处定址，真实位置上次未用，本次仍须确认。未重跑造例。原站端请求、核验、保护、研究口径不变。接收器依已核程序读原件，以原包装器编号，原始双流、主表、名单、凭据只在本人独享 handoff02，普通日志只存请求、元信息和索引。原 once 及一切原证严禁复用覆盖 [C952][C959][C960][C961][C962][C963][C967][C968][C998][C999][C1011][C1012][C1013][C1014][C1015][C1016][C1019][C1020][C1027][C1028][C1101][C1102]。

第零步核本单和旁证、全绑定、原口、同账号、独占、无撤回无在途、未用和独享权限。分别使用新编号。第一步从 T5 只作连接确认，使用下行一次，真退零且两流空、主机和请求核符才立即进行第二步。异常保留，停报归还，不换口 [C920][C1011][C1100]。

```text
python -IB -X utf8 cl131_post_seed2_tools\phase_b\ssh_log.py 10.4.42.241 --cmd "nvidia-smi --help >/dev/null 2>&1" --timeout 60
```

第二步只按下行调用一次。行尾注释为出处，未完成前一步不得调用。核实真实退出、五件摘要和原始流，先回行政原证、两号、路径、摘要供统筹收件，再交扫描。按原分工无明文回显 [C1013][C952][C920][C1100]。

```text
python -IB -X utf8 cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\receive_after_timeout.py --approved-once e9216a77a8872ebbbc7f246c76c9cccf9215c3d7eb8402ff37460201531b4e89 72db2c0a1841568656e1d54bc586426f6b8d0b075d47789311ed919d04d56bb3  # [C1013][C952]
```

## 取件范围与失效处理 [C910][C952]

1. 按负责人原话和原分工仅做一次只读交付。只准 MTR WOMD 原保管岗用本单列明的接收器、原 SSH 包装器和原请求。第零步复核本单、原件、原批、未撤回、未占用、当前账户保护及原 241 独占短槽。未满足不发。原岗独占至真退，不交给其他岗。本单没有速度接口、低速或补位计算、补表取数、重开三颗记录、读取真值、重新合并、发封存指令或推送 [C13][C27][C74][C92][C301][C350][C617][C906][C910][C927][C928][C942][C943]。
2. 原首读程序按其设计读取的材料沿原批，本次不调用该程序。合并步骤过去已按已封记录独立核回主表字节并判定。此次先对同次联合的真实退出和验收，核原同批标识和两个控制字段、既有验收码与保留项枚举，再核原表写出凭据和原表摘要。父退出件的 out 摘要对应子进程输出，不是联合验收件的摘要。核对依据是同批目录、身份与时序、放行件、联合验收件中的原成员绑定和出口凭据的主表摘要。无另存的站外主表先验，不把现场内部相符说成站外独立复算 [C92][C116][C301][C326][C342][C913][C916][C917][C918][C952][C957][C958]。
3. 站端首句仅取设备工具帮助丢弃。原账户在本号原路径，只按原请求核所在目录与四个文件元数据，按序只读四个文件各一次。只出原 F 主表及按栏目和类别去重的保留名单。主表逐颗和合并各八项点及原带，保留原状态和空格。不得带出原保留行、保留项逐颗身份、计数、自由文本或任何未列数据。不能从合并验收码推测具体名单。禁列目录、写站、占卡、启动其他作业或重送 [C116][C301][C326][C342][C504][C913][C914][C915][C952][C953][C954][C955][C956]。
4. 不单独调用原请求，不用原日志目录存明文。严核本机独享位置，不改既有权限。只向本统筹回交原岗位的行政证据、受限件相对路径、摘要、命令及未覆盖项。由统筹只对本机已收获准两项交负责人。若本次取件出现重复、发出情况不确定、拒绝、读回不符或收到未知内容，保留首证、停止本单、立即报，未交付前不接续。原有行政终收和科学口径不变 [C13][C301][C617][C910][C920][C927][C930][C939][C942][C952]。

SUPERSEDED-OK ssh_log.py 原 241 包装器沿用 [C920]，不用其他任务版本 [C921]。

```access
RUN | pc | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\receive_after_timeout.py
RUN | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
RUN | 241 | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\request_held.sh
READ | pc | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
CHECK | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\12741_10.4.42.241\stdout.txt
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records
READ | pc | T5\cl_mainline_private_20261226
CHECK | pc | T5\cl_mainline_private_20261226\mtr_womd_main_held_1227
WRITE | pc | T5\cl_mainline_private_20261226\mtr_womd_main_held_1227\handoff02
READ | pc | /home/thsxw/cl131/
NOWRITE | pc | /home/thsxw/cl131/ # guard constant only [C920] L11–12
READ | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
NOWRITE | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/ # guard constant only [C920] L11–12
READ | 241 | /usr/bin/python3
READ | 241 | /home/thsxw
READ | 241 | /home/thsxw/mtr_womd_first_read_run1
READ | 241 | /home/thsxw/mtr_womd_first_read_run1/root
NOWRITE | 241 | /home/thsxw/mtr_womd_first_read_run1/root # [C952] L156–194 component identities and four reads only
READ | 241 | /home/thsxw/mtr_womd_first_read_run1/root/admin
READ | 241 | /home/thsxw/mtr_womd_first_read_run1/root/joint
READ | 241 | /home/thsxw/mtr_womd_first_read_run1/root/joint/a01
CHECK | 241 | /home/thsxw/mtr_womd_first_read_run1/root/admin/EXIT_joint_01.json
CHECK | 241 | /home/thsxw/mtr_womd_first_read_run1/root/admin/JOINT_step_01.json
CHECK | 241 | /home/thsxw/mtr_womd_first_read_run1/root/joint/a01/MTR_F_EXIT.json
CHECK | 241 | /home/thsxw/mtr_womd_first_read_run1/root/joint/a01/MTR_F_MAIN_PRIVATE.tsv
FORBID | 241 | /home/thsxw/mtr_womd_first_read_run1/root/joint/a01/MTR_F_SUPPLEMENT_PRIVATE.tsv
FORBID | 241 | /home/thsxw/mtr_womd_first_read_run1/root/records_*
FORBID | 241 | /mnt/evo/thsxw/womd_probe/raw
FORBID | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/converted
```



```claims
C1011 | sha | T5\cl_mainline_coord_resume_20261226\takeover\MTR_MAIN_HELD_LINK_CHECK_20261227.md | 7f30e752bdd202250d540bbb9ac0e94e369cd2a5644eeb298685fd88adb50d6f
C1012 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_MTR_MAIN_HELD_LINK_CHECK_20261227.txt | ccbdb1aceb14d7d6e34d63c1213ca98f5365004c3a8258e2f4f76684a5585795
C1013 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\receive_after_timeout.py | e9216a77a8872ebbbc7f246c76c9cccf9215c3d7eb8402ff37460201531b4e89
C1014 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\PLAN_HANDOFF02.md | 020a41eda4604b04f9d8b05dea1abe87248c5acb1e683f901596de50c523c3b1
C1015 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\CLAIMS_PLAN_HANDOFF02.txt | 1469336e6c65c513130a645fca84cae0a5d211f39142e8a882f023b088bfabbe
C1016 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\check_handoff02.py | 138ae30e071a86a9636003dd801ce99e88e4d15f3bdc4ec91dcb372218da154e
C1019 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\check_handoff02.txt | 8ed2ec2e3adbc681d71fea34676bea089dc30dd2009c151a5366268fe45436e1
C1020 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\handoff02.diff | 81507f57404d4a2b43d980f508afec5235c9415adf33eff09458c231c938c99d
C1027 | sha | T5\cl_mainline_private_20261226\mtr_womd_board_1227\connection_outcomes27.py | 630b6614d9307c24d6c9651e6bb854ec9db43ec13b5ddb3994a0ddb50eaddc47
C1028 | sha | T5\cl_mainline_private_20261226\mtr_womd_board_1227\records\connection_outcomes27.txt | c02a15720f56920f934eb9a28763f9892001ac3265a3028ef1a5fd419e9aa77a
C1100 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_MTR_RETURN_0905.json | b5af63b9c44727bece5a2c3da9621449ed6ca4f646c47443c0211c8689f75581
C1101 | sha | T5\cl_mainline_private_20261226\mtr_womd_board_1227\MTR_WOMD_MAIN_HELD_STATUS_20261227.md | d7a861a5216d0e437ec7b96a6ac5bb5e2aba41147a0dbd2c3f6a61318aa9bdf2
C1102 | sha | T5\cl_mainline_private_20261226\mtr_womd_board_1227\CLAIMS_MTR_WOMD_MAIN_HELD_STATUS_20261227.txt | d919bba3450fe14431358797d68797f9d56aed96fad06e5e1a498cca2b0a8ce9
C116 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\joint41.py | 0a705f6a22d74c7cf7bf56fe97aba5009c8d9e78c4613c2a88bd2474f6c1df92
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C301 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12741_10.4.42.241\stdout.txt | 8d448727bf4ea631f062a849c7bcddd85fefe8c81baf83f9b0d2fb188c2df4b7
C326 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\mtr_sink40.py | 711fcaa7b14664335e8112d39c1885d853643e866ea68ac3fb6309ac5089874b
C342 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\check_extra42.py | 9bbc897a9018207391198bcdcc905bc16d48f96cb6edf85bc091515c2427dbe0
C350 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_JOINT_AND_POSTJOINT_PC_20261227.md | fe3b7816571baf38fc2182ac7e97d0f029c31c419bb4d96e44c9f07f94466f67
C504 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\postjoint_pc_1227\held27.py | c0e581eafe7404965722276309b9125f8b7bbc5b02aa4b150e4d43cc66052575
C617 | sha | T5\cl_mainline_coord_resume_20261226\takeover\POSTJOINT_REVIEW_20261227.md | d7c33cd5f6a7491536091bba7ddad08af61aebcd72d150ae5121b677d8a37745
C74 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md | bf9ab52f0fef2209c4a9a4e9c33dc3f8367431f8c88d2a1d430e4d40b146a952
C906 | sha | T5\cl_mainline_owner_mtr_womd_20261226\OWNER_RULING_MTR_WOMD_20261226_1421.md | c5caedf78d3e2904652a3628f27b8c6345491725d2b07675220ef6374dc6b1f3
C910 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_MAIN_HELD_20261227.json | 83a2eaa53ac094ca50d633d8158d7ae23d3a830ccdeb61818f5a2c828cfb10cb
C913 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\mtr_parent29.py | d3b6f1c37ef4b74a9b8a5236f5b22a8d4c991f140a220a1c1ed90861738bd2e4
C914 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\dual.py | 0f6c503067c2e9e82c1621e43816efcfaa1ca060cd946bc8a8b0ca697304a66e
C915 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\joint.py | 88ae5337070ce4e95147db974fd5c5c947de61fc07ac90ff0e9bb9be89f83d14
C916 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\store41.py | a99c7dd7132c0119c2e1b1f82c6744007ac4a3966e923923e216690c5f57a669
C917 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\common41.py | afab1e9e5a995001cfb6a81224ee7d52bb3c773e1ad1a5ce4e766ef8522b6c38
C918 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\parent41.py | 95356fcb8fbe3397730eed710829b9d09b74dc39af7e775e68992b959274ccc1
C92 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\RELEASE.json | c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9
C920 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C921 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log_cl447_s15.py | f899ef3f25e8886589de4f9c46bcf314e0f6d0c2ed6e34c6cc74233a57cec5bc
C927 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MAIN_HELD_PC_20261227.md | c2d4233600cc3721425a7e8ed8fbd7b070cb1cf146f61e134d0e5b8109fb22b7
C928 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_MAIN_HELD_PC_20261227.txt | 77e058dbba6fa0687b614fe306a7281b7bb0b33a0cbf73813460e3d52d64c631
C930 | sha | T5\cl_mainline_threeway_20261226\DECISION_LOCAL_ACL_20261226.md | 3a3ff4b13b4ef384fbb3c44b427b5d7d28234ec9f521f1b7256c1652a3e9b7d7
C939 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\main_scope27_r2.txt | 8b30666cc5ba5faffb16b79a876e375bdfc9414347f47071eed9015498bd2f03
C942 | sha | T5\cl_mainline_coord_resume_20261226\takeover\MAIN_HELD_PC_CUSTODY_20261227.md | 53ed20a56eb4de24d92f85c5bc4c9f5d313834550df036e2f014cd8c3073ac69
C943 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_MAIN_HELD_PC_CUSTODY_20261227.txt | 3c1f23216cb1256f184fce0e37ea3ed5ff7b5bd0b3731370ae99249602a74e3c
C952 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\request_held.sh | 72db2c0a1841568656e1d54bc586426f6b8d0b075d47789311ed919d04d56bb3
C953 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\projection_sign\womdr\projection_sign_joint.py | fcef416ca01d0969fc44625eb93b7107b10036d6f6969329791cbee07831aca2
C954 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\endpoint40.py | 9d1a7dc59b501e2f78f28a10b7267332e30d3ef4f1d96e9e0f001b5ddd617e73
C955 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\executed29.py | c7856e4c379aa5dc64baa1cc48ebfcd9a9d68704820507e5eaf7c33fd6840278
C956 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\paper29.py | 743418030a7118b3b44f916201a531bca2f808f39456aea5ae4ef37e7c400bba
C957 | sha | T5\cl_mainline_coord_resume_20261226\takeover\main_request27.py | de4d4212a4c65ef45f57ac24df778ecd43d74665cfe04025eef3dcaf10687f59
C958 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\main_request27.txt | e6019cfbe80585e3ea4bba9247d74b51007f44adaf4bbe44cf0f044e1fa02748
C959 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\receive_held.py | e4e1a98da89344d11b856a47155c4bf70b3dca33bede2f06d379f0f0c3df91b6
C960 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\PLAN_HELD_PC.md | b09b9f009c67126dd97523fa942a9cd5c4859c24fa5d5db7ad8f2ee86b3dd9fd
C961 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\CLAIMS_PLAN_HELD_PC.txt | fa1987d7e69cd54d0e122a0d22a5658299bb24a1b291525634cf236718008957
C962 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\check_held.py | 94aa31a747f27dbfc69eec460b06c74972e14e1c67df825d345bf1a8c43126e7
C963 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\check_held.txt | 959e8f8673d0299e4a7b828ab7d0cbf835f28b8ee0f175f0c37e5182095c027a
C967 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\HANDOFF_HELD_PC_r2.md | 8f4ff8aa67a3e618c5e5c4705903edc862b2c15da09bacc9c2dd7806a48e78fb
C968 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\CLAIMS_HANDOFF_HELD_PC_r2.txt | 609452de04fae88d7b9e632f54be3947c9492a8bc7d2e232516ac6e4f0016744
C998 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_MAIN_HELD_241_20261227_r4.md | 207a6bf70fabe15d4d3fe39292e9ab27f6eaa55433156a2191c81fa2001fc6a0
C999 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_MTR_MAIN_HELD_241_20261227_r4.txt | 97b96c47f3c124b648f96bf46ee58c6b128ff781bc0586944c7fe64a7c0168d0
```
