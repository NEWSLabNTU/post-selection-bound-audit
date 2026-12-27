# MTR WOMD 主表及保留项名单一次只读内交 [C910][C927]

Tier 1 - 已存汇总仅向负责人交付。错批或泄露会影响判断。依原件停止，原始流保全，不重发 [C910][C942][C959]。
Action: read-only receive_held.py
台北 2026-12-27 02:19。研究规范第 07 版。工程与排期按原委托。只交原保管岗一次前台只读取件时段，自收到本单及统筹交槽起至原口真退，原口时限 600 秒。不得启动其余作业 [C13][C27][C910][C952][C959]。

SUPERSEDED-OK doc_held_HANDOFF_HELD_PC.txt 仅用于追溯前次拒绝 [C966]。原岗说明已修订，有效结果见修订稿、修订回执和该次原始输出 [C967][C968][C990]。
SUPERSEDED-OK DISPATCH_MTR_MAIN_HELD_241_20261227.md 首份派发草稿仅因未辨明上述新旧检查输出用途被拦下，未发。此稿取代首稿，原绑定、范围、入口和判据全部保留 [C988][C989]。

SUPERSEDED-OK DISPATCH_MTR_MAIN_HELD_241_20261227_r2.md 第二份未发草稿准备期间收到新的扫描附件。按拒件补齐两批互补底单，此版取代前稿，原件、检查和授权范围无变动 [C991][C992]。
SUPERSEDED-OK premises_held.tsv 首批列交接程序，补充底单列交接修订，原样并列 [C985][C993]。
SUPERSEDED-OK scan_held.txt 两批按会话顺序衔接，首批至第 30372 行，补充扫描从随后输入接续。修订生成辅助有长行解析错，保留首次证据并只加续行 [C986][C994][C995]。
SUPERSEDED-OK calls_held.tsv 两批分列原始调用，前批对应替身，后批对应交接与说明修订 [C987][C995]。

SUPERSEDED-OK DISPATCH_MTR_MAIN_HELD_241_20261227_r3.md 此前第三份草稿命令行两项摘要只有上文出处，文证要求同行标注。现取代该稿，只在行尾加出处注释，原命令参数与核查全部保留 [C996][C997]。
SUPERSEDED-OK CLAIMS_DISPATCH_MTR_MAIN_HELD_241_20261227_r3.txt 仅作第三稿未发原因，不能作有效派发 [C997]。

## 本机核收与唯一入口 [C960][C961]

第零步及差异备审收至两项原计划。原 241 岗先固定计划和检查脚本摘要，再执行一次本机替身。首跑 81 行、76 条观察与预期、20 个预定单项拒例。批次、原出口、主表落在同一条链，错误先于后续读取被检出。原表字节、空格、栏目及七对手列类别核回。异批、错行、空格被填、额外原文均拒。原主机参数与传入字节、虚拟编号、单次模拟调用、普通日志无正文、独享目录和文件八处、双流摘要及读回均符。异用户或错误目录拒绝。替身没有连接服务器，七对只属造例。站端文件与真实名单、实际保护及真退须本次核实 [C952][C959][C960][C961][C962][C963][C964]。

当前账户从 T5 仅调用下行一次。两摘要依次为接收器与请求，先照原纪律核准全部原件与未使用状态 [C910][C920][C952][C959]。

```text
python -IB -X utf8 cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\receive_held.py --approved-once e4e1a98da89344d11b856a47155c4bf70b3dca33bede2f06d379f0f0c3df91b6 72db2c0a1841568656e1d54bc586426f6b8d0b075d47789311ed919d04d56bb3  # [C959][C952]
```

接收器在原进程内从已核字节加载站端格式定义和原包装器。现场唯一原 SSH 作业由接收器调用。保留主机、账号、词检、编号、原参数和元信息。仅对原口两条流指定已打开的独占文件，控制台原回显留在内存，不在普通日志目录落结果或原错误。普通日志新号保留请求与元信息，照例追加索引。本人独享上层只核身份权限，不遍历，真实位置在 T5\cl_mainline_private_20261226\mtr_womd_main_held_1227\once，限原流、错误、主表、名单及凭据五件。读取既有同号参照、脚本、原件和回执以核身。见证按真实 meta 的 rc 和双流，不只看外层返回 [C301][C920][C939][C942][C943][C952][C959][C963]。

原岗首份交接文证因同名源码并用关系未注明而拒绝，保留首次记录。原发布同时绑定两件，联合程序第 14 行从单颗程序导入字段及函数。另稿明确并用，依据该稿与有效回执收件，原计划、首次模拟和两项执行代码未改。沿用原岗所列前提和命令扫描，未执行真实研究步骤 [C92][C953][C965][C966][C967][C968][C980][C985][C986][C987]。

SUPERSEDED-OK projection_sign.py 单颗标记，被联合模块直接导入，两者并用 [C92][C953][C980]。
SUPERSEDED-OK HANDOFF_HELD_PC.md 首稿只引拒绝原因，实际依据后续修订 [C965][C966][C967][C968]。

## 取件范围与失效处理 [C910][C952]

1. 按负责人原话和原分工仅做一次只读交付。只准 MTR WOMD 原保管岗用本单列明的接收器、原 SSH 包装器和原请求。第零步复核本单、原件、原批、未撤回、未占用、当前账户保护及原 241 独占短槽。未满足不发。原岗独占至真退，不交给其他岗。本单没有速度接口、低速或补位计算、补表取数、重开三颗记录、读取真值、重新合并、发封存指令或推送 [C13][C27][C74][C92][C301][C350][C617][C906][C910][C927][C928][C942][C943]。
2. 原首读程序按其设计读取的材料沿原批，本次不调用该程序。合并步骤过去已按已封记录独立核回主表字节并判定。此次先对同次联合的真实退出和验收，核原同批标识和两个控制字段、既有验收码与保留项枚举，再核原表写出凭据和原表摘要。父退出件的 out 摘要对应子进程输出，不是联合验收件的摘要。核对依据是同批目录、身份与时序、放行件、联合验收件中的原成员绑定和出口凭据的主表摘要。无另存的站外主表先验，不把现场内部相符说成站外独立复算 [C92][C116][C301][C326][C342][C913][C916][C917][C918][C952][C957][C958]。
3. 站端首句仅取设备工具帮助丢弃。原账户在本号原路径，只按原请求核所在目录与四个文件元数据，按序只读四个文件各一次。只出原 F 主表及按栏目和类别去重的保留名单。主表逐颗和合并各八项点及原带，保留原状态和空格。不得带出原保留行、保留项逐颗身份、计数、自由文本或任何未列数据。不能从合并验收码推测具体名单。禁列目录、写站、占卡、启动其他作业或重送 [C116][C301][C326][C342][C504][C913][C914][C915][C952][C953][C954][C955][C956]。
4. 不单独调用原请求，不用原日志目录存明文。严核本机独享位置，不改既有权限。只向本统筹回交原岗位的行政证据、受限件相对路径、摘要、命令及未覆盖项。由统筹只对本机已收获准两项交负责人。若曾发出或不确定、拒绝、读回不符或收到未知内容，保留首证、停止本单、立即报，未交付前不接续。原有行政终收和科学口径不变 [C13][C301][C617][C910][C920][C927][C930][C939][C942][C952]。

SUPERSEDED-OK ssh_log.py 原 241 包装器沿用 [C920]，不用其他任务版本 [C921]。

```access
RUN | pc | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\receive_held.py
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
WRITE | pc | T5\cl_mainline_private_20261226\mtr_womd_main_held_1227\once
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
C959 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\receive_held.py | e4e1a98da89344d11b856a47155c4bf70b3dca33bede2f06d379f0f0c3df91b6
C960 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\PLAN_HELD_PC.md | b09b9f009c67126dd97523fa942a9cd5c4859c24fa5d5db7ad8f2ee86b3dd9fd
C961 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\CLAIMS_PLAN_HELD_PC.txt | fa1987d7e69cd54d0e122a0d22a5658299bb24a1b291525634cf236718008957
C962 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\check_held.py | 94aa31a747f27dbfc69eec460b06c74972e14e1c67df825d345bf1a8c43126e7
C963 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\check_held.txt | 959e8f8673d0299e4a7b828ab7d0cbf835f28b8ee0f175f0c37e5182095c027a
C964 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\doc_held_PLAN_HELD_PC.txt | 3e0081b66d248abb1de5613e6d7716785aa3837c9a8ae8fb979688a695c21277
C965 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\HANDOFF_HELD_PC.md | af1bf3505a2601e5ae6884c39506027e21e0b5a52dec9de18b7fe5012b229afd
C966 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\doc_held_HANDOFF_HELD_PC.txt | a9905813459d760fbebbeaa1abe72d66eab9a0b758deb741c41bf838d55a1f4a
C967 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\HANDOFF_HELD_PC_r2.md | 8f4ff8aa67a3e618c5e5c4705903edc862b2c15da09bacc9c2dd7806a48e78fb
C968 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\CLAIMS_HANDOFF_HELD_PC_r2.txt | 609452de04fae88d7b9e632f54be3947c9492a8bc7d2e232516ac6e4f0016744
C980 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\projection_sign\womdr\projection_sign.py | c223652409978cdb92478568b430623b0026fb4ac0b73663f2b7af0b46c79244
C985 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\premises_held.tsv | c1d10c8016dd16cf55e958d0046f77eaf1162e8773b4e0c38e5ada82efeb2d02
C986 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\scan_held.txt | 2b42abac426a7c439cdcdf431d8c89aaa08383614d467a73adb645c5f6edbb6f
C987 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\calls_held.tsv | 3f510e5be9fb2dffc4ea2535589d15f1cb043e21ea4fe281d15bb93ab543c422
C988 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_MAIN_HELD_241_20261227.md | 99c3f5771cd871d9cd5383fc7139de5d1fceb344bb0e1fa983423f0fde9e9c97
C989 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\main_held_241_gate01.txt | c4051c8d0dd182183f4ff0ad8bf51f2417a9c9bcc36088f914a18bcb1fb633fd
C990 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\doc_held_HANDOFF_HELD_PC_r2.txt | 6905c512136b8d2821eb8729f490e8a1ebb6b81b8b772cd0cf2ae3e05dbfdc72
C991 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_MAIN_HELD_241_20261227_r2.md | 297635daff4aec2c245e12dcf5db9fde1452970545071370676c73709e37bc34
C992 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\main_held_241_gate02.txt | 0f44e2d4190cc6346273cbebae666bb2fb20c5c0216d07b4d9f40e97802ab924
C993 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\premises_held_r2.tsv | 10d7acb05535f83072cee4b39ff296bd62e57d3724cf956a5cc9238565f5f8a2
C994 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\scan_held_r2.txt | bda9106e09106f29d3536690daae7aec5957d8233a4551ac5b811c6241ad4539
C995 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\calls_held_r2.tsv | 8be0ea4e7ebb01dcf6d836888442d81776bacc23c94fb3c4c23aec27ff4b915e
C996 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_MAIN_HELD_241_20261227_r3.md | 10899ccdd75a4c97b0ff90e7c48e5bffd12c56e1729f0755f234ddf32c7b07b0
C997 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_MTR_MAIN_HELD_241_20261227_r3.txt | eead35c2b73740dddad0e0917679dc18f7f04a6d5c87805d8d0574459139ebf5
```
