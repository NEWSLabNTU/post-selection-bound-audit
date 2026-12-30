# 29N　241 双卷、额外卷原因和开发 07 部署核收 [C7600][C7877]
Tier 1 - 容量、软件和实退证据用于工程排期，错误会造成重发或错配。三次均已退，短口已交还 [C8000][C8005][C8007][C8023][C8024][C8025]。
Action: none
台北 2026-12-29 13:44。第 07 版两技能的绝对原路径及全摘要逐条绑定，research-core 见 C:/Users/12254/.codex/skills/research-core/SKILL.md [C8176][C8178]，research-analysis 见 C:/Users/12254/.codex/skills/research-analysis/SKILL.md [C8177][C8179]，核对纪律 v4 [C27][C1800]。仅补首稿技能引注，原稿及首拒保留。下文本目录仍为上级 29n [C8150][C8151][C7918][C7919][C7920][C8173][C8174][C8175]。 仅给主线统筹。本单没有判定、评分、搬移或实装许可，未动长期作业 [C13][C4038][C5800][C7877]。

## 0　第零步与证据边界 [C7600][C7601]
原派单、容量令、两次恢复、额外盘及最终差异令的正文、相邻回执、填时后摘要与末行均核符。前置检查分别留底。对照原授权、首次错误及原诊断，未见新的依据冲突。另一岗的旧号和跨岗汇总只认已核回执，未追读其他岗日志。原绑定的文证程序与包装器按自身设计读取并记录 [C7602][C7603][C7604][C7605][C7630][C7631][C7632][C7633][C7650][C7651][C7652][C7653][C7667][C7668][C7669][C7670][C7862][C7863][C7864][C7865][C7877][C7878][C7879][C7880][C7883][C7884][C7707]。

## 1　逐笔交接和验收依据 [C3895][C7877]
三笔都由原 118 岗经 T5/cl131_post_seed2_tools/phase_b/ssh_log.py 发至 10.4.42.241，各一次，参数 --timeout 90。以下依次为台北起退、发送 LF 摘要及原件。包装器请求留本是 CRLF，接收器逐字对照换行、原摘要、两流和元记录，远端与本机各退零，三个错误流均为空 [C7679][C7887][C7903][C7684][C7899][C7908][C7913]。
- 第 12823 号 13:12:33–13:12:35。P06_CAPACITY_29N.sh 35daa79d3e2c82f64a0ca081423e09e2d796bc02ef62b87aee3800a3850a3d45 [C7616]。首发前检查、原请求留本、标准输出、错误和元记录及接收原件见 [C7677][C7678][C7680][C7681][C7682][C7683][C7685][C8000][C8047]。
- 第 12828 号 13:25:11–13:25:12。P06_EXTRA_REASON_29N.sh 60081f7edc50259d5e3d17bc9529cf7fe0b91102771a1d68496ae07912ac22db [C5971]。两项均 no_write_access。只说明当次准查锚点不可写，两次统计不能逐设备追溯，物理独立、配额、未体现承诺、历史同一性及用盘权均未证。不复测原双卷 [C7882][C7886][C7888][C7889][C7890][C7891][C7900][C8005][C8006][C5976][C5977]。
- 第 12829 号 13:27:04–13:27:05。P07_VERSION_29N_r2.sh ea3140f9b3e73d4304080d054a02bb6b3e36774cd3cc40e70415f05e1a3bafa5 [C7894]。本颗两种用途和原部署表对照全部 15 件一致。只核列名源码，未加载或实装 [C7901][C7902][C7904][C7905][C7906][C7907][C7909][C8007][C8008]。
R1　原计划 df83827c90963c2a5f64f440175b35663a550875b05ac7d72acc8af563614c9c [C7635] 和回执 [C7636]。本目录 check_mode_29n.py a07a161f81233ba69205ba33a209d5c451c308014ee1d0a6e9367a2de1313706 [C7672]。同版本手例原双卷独立完整通过，改主机拒绝，单改写增量超线不准，配额不明留未知。原整组和前后摘要见 [C7676][C8034][C8035][C8042][C7703][C7704]。
R2　统筹 EXTRA_PLAN.md 04e6e0fe7a0290703f11ebfc9b259f961b79ea1d5a96c0e020cf3adfbbd999bf [C5972] 与 check_extra.py bd64156e9ca7a7f711f04773efd62711166de20efce1ada344e9ad196513b7b3 [C5973] 原手例直接复用。两个逻辑候选可分类，单减一个应拒。各原因和 5 个未证标记由本目录 receipt_extra_n.py 0152937b7a2fedc455e500be798558f32c29291645d86271368b4db64d991a16 [C7899] 独核实回，不追加探测 [C5974][C5975][C8041][C7900]。
R3　07 原计划 ecd4708c8f21624f30028a49b5130d18e51b9d2dea8481acc2ea9d251c2b21da [C7850] 和回执 [C7851]。本目录 accept_member_r2.py 64d5e77456e2f1a85985f5a6907db04a4800206573fbbd6e9ec549e8a349cc20 [C7895]。完整 15 件通过，每件单改一字节及主机、用户、父锚、别名、链接、短读、换件各拒绝，含正例共 23 例。真实接收 receipt_member_n.py aa7100f3ea6ad1f69dcee1de68bb46a2701d1e438c1fb6d38c7ecb6c6cd2cce9 [C7908] 按模板及原表逐件比对 [C7898][C8030][C7902][C7909][C8027][C8028]。

## 2　开发和未来空间分别计 [C7701][C4622][C7910][C7911]
home 和 evo 的字节上界依次为 194048991232 与 166958366720，节点上界为 231163740 与 117022553。1017499163 纳秒内写扇区增量均为零。两卷有区别，未证配额。额外盘尚无可计入的第三卷。未取得承诺、额外开支、日志增量、实际节点开支与临发新鲜性，所有余量只给上界 [C8001][C8002][C8003][C8004][C8006][C7730]。
按输入预留、判定、评分三步，沿 29J 纯预算，6.6 小时各卷门槛 100 GB。判定每卷 268435456 B，评分主备 31788548096 和 21289803776 B，每步 home 控制另扣 67108864 B。按写入少优先、同量看净余。下表单位为十进制 GB，每格依次列 home 与 evo 约数，取保留此前写入、输入不重复扣的情形。完整整数、每颗单算、08 延放证书见 records/budget_primary_n.txt 第 51–69 行。08 仅借用估计量，未把四步批权外推 [C4610][C4622][C8010][C8011][C8012][C7911]。
|颗号|输入新增|判定前净余上界|评分前净余上界|依据 [C7911]|
|---|---|---|---|---|
|06|两份已计|193.98 / 166.96|193.65 / 166.69|[C7761][C8044][C8046]|
|07|两份已计|161.79 / 145.40|161.46 / 145.13|[C7761][C8045][C8013]|
|08|45.75 / 45.75|83.85 / 78.09|83.52 / 77.82|[C8014][C8017][C8048]|
08 若单独估算，先只预留正式账，判定前约为 148.23 / 166.96，评分再预留证书后约为 147.90 / 120.94。原两账按 home 正式和 evo 证书计，未搬移。若 06、07 预计写入均留存，先只放正式账仍比 home 参考线少 16149253299 B。未把搬两账作为准备条件。旧全放 home 反例首错由原行政件保留，本次只取原两项字节，未重判 [C5554][C8039][C8015][C8040][C8016][C7808]。
未来六套按原估算每套正文 77732002155 B。原两卷当前合计 361007357952 B，正文仍差 105384654978 B。按整套放置，两卷最多各两套，另需至少 155464004310 B 的整套位置。若先保留 08 两账则最多各一套，另四套正文需 310928008620 B。若前述开发开支全部兑现则两卷各不足一套。还要另计至少 30 个节点、随件与块取整、输出临时量、日志、控制和余量。压缩率未证。建议先取得新增可写独立卷的正式额度与实际可分配量 [C5578][C8038][C8049][C8018][C8019][C8020][C8021]。

## 3　版本与未覆盖项 [C7750][C7694][C7695]
06、07 包各自两步的 15 件相同。跨颗部署位置全部不同，14 件内容相同，唯一版本差是 mtr_binding.py，包清单声明也不同。07 专属绑定已在 12829 单独核回。没有打开清单正文。06 沿 12811 原 15 件及四件包外观察，原三项 CL131 工程认可不扩大为加载核准 [C7690][C7691][C7692][C7693][C5040][C7751][C7752][C7753][C7754][C7723][C7724][C7725][C7726][C7727][C8009][C5831][C8036][C8037]。
余件请原安装或发行方给同 241 环境、解释器与头文件同一发行、两库版本及入口和已列文件的独立出处，含 h5py。另请 cl149_gate 原发行或部署方给主机路径与版本依据。实测主体和独立核方仍分开，实际启动同环境加载待核。不得以原设备读数自证来源。06 判定、06 评分、07 判定、07 评分按原次序分别审 [C5490][C5597][C7760][C7728][C5878][C4622][C4038]。

## 4　首次输出、修订和前提文件 [C1800][C7913]
容量原检查漏掉静审末行计数，独立取原 10 项。次轮替身缺位置参数 mode，统筹另批只补原签名。原始输出、诊断、原因、两次差异与全组首过留存。早期起草缓存键、原交接同名前缀拒件及中间未签发草稿同列 [C7634][C7637][C7638][C7639][C7640][C7654][C7655][C7656][C7657][C7658][C7659][C7660][C7661][C7662][C5907][C5908][C7671][C7673][C7674][C7675][C7676][C7608][C7609][C7610][C7611][C7612][C7613][C7614][C7615][C7645][C7646][C7665]。
额外盘原 184 行错抄岗名，首退 1，按 r3 只恢复 scope 原文，appointment 未动。07 缺文件边，换件误退 0，按同令插回原 06 第 145 行，独立核定 7004 字节。原验收正文未变。保留两项原始输出、诊断及三份差异 [C7866][C7867][C7868][C7873][C7874][C7881][C7885][C8026][C8032][C8033][C7696][C7852][C7853][C7858][C7860][C7861][C8027][C8029][C7892][C7893][C7896][C7897][C8031][C6038]。
SUPERSEDED-OK accept_capacity.txt 与 accept_capacity_exit.txt 是同次原始输出和退出件，各自保留，退出件无替代作用 [C7637][C7638][C7734]。
SUPERSEDED-OK P07_VERSION_29N.sh 保留原错的版本。只发 r2，原版仅供差异核对 [C7696][C7894][C8027]。
本目录 scan_field_n.py e9b668a28ef161b38f8a5ac42b5def4d624bf48c8ae377995013b6e24a1ec216 [C7912] 以本会话起始派单为界，原样附 records/scan_field_n.txt b2545d019dfaa5d370c71649418292f80a86e2864dd0edd43fe818cba128b963 [C7913]。147 条工具输入，字节起止、路径、前提和工具逐行列明，词法命中六处是原拒绝变量名和手工说明。动态文件用手表补齐。现场范围及三条命令分别见原令第 5、5、7 行与底单第 435–437 行。第 3 节用底单第 1、2 节中的软件前提，未取得的原发行件列为缺证，未对外部目录作不存在判断 [C8022][C8023][C8024][C8025][C7630][C7862][C7877]。
底单截止后，显示工具把早期回执缓存定位到本目录，实际位于 primary_29n。保留异常和只打印原值的诊断，另存显示差异后按同三段原文取回，仅用于起草。未重跑检查。另补本交接、原文证工具、相邻回执及哈希读回 [C7914][C7915][C7916][C7917][C7603][C7676][C7665][C7913]。

SUPERSEDED-OK owner_primary29h.json 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C4038][C7600]。
SUPERSEDED-OK P06_VOLUME_ORDER_29J.md 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C4622][C7600]。
SUPERSEDED-OK REPORT_CACHE_29M.md 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5578][C7600]。
SUPERSEDED-OK HANDOFF_P06_DEPLOY_29L.md 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5597][C7600]。
SUPERSEDED-OK PRIMARY_STATUS_29M_r4.md 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5756][C7600]。
SUPERSEDED-OK owner_primary_29n.json 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5800][C7600]。
SUPERSEDED-OK ssh_log.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C3895][C7600]。
SUPERSEDED-OK d03_scoring_r3.sh 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5040][C7600]。
SUPERSEDED-OK WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5045][C7600]。
SUPERSEDED-OK HANDOFF_P06_ORIGIN_29L.md 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5490][C7600]。
SUPERSEDED-OK desk29j.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C4610][C7600]。
SUPERSEDED-OK test_placement_29m_r2.txt 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5554][C7600]。
SUPERSEDED-OK diag_29n_capacity_raw.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5907][C7600]。
SUPERSEDED-OK diag_29n_capacity_raw.txt 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5908][C7600]。
SUPERSEDED-OK P06_EXTRA_REASON_29N.sh 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5971][C7600]。
SUPERSEDED-OK EXTRA_PLAN.md 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5972][C7600]。
SUPERSEDED-OK check_extra.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5973][C7600]。
SUPERSEDED-OK extra01.txt 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5974][C7600]。
SUPERSEDED-OK extra01_status.txt 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5975][C7600]。
SUPERSEDED-OK EXTRA_HANDOFF_29N.md 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5976][C7600]。
SUPERSEDED-OK CLAIMS_EXTRA_HANDOFF_29N.txt 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5977][C7600]。
SUPERSEDED-OK bind131_29n.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5831][C7600]。
SUPERSEDED-OK bind131_29n.txt 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5832][C7600]。
SUPERSEDED-OK PRIMARY_BIND_AND_PREP_29N.md 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5878][C7600]。
SUPERSEDED-OK P07_VERSION_29N_r2.sh 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6038][C7600]。

```claims
C7600 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29N.md | c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37
C7601 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_PRIMARY_29N.txt | e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64
C7602 | sha | T5\cl1332_mtr_nuplan_118\primary_29n\step0_29n.py | 29576a5220084690d9c123cc37aaba6fc64f35c3d85e25b8276f202837b5f489
C7603 | sha | T5\cl1332_mtr_nuplan_118\primary_29n\records\step0_29n.txt | 90681990b6686e00516dc8bc617bd32b2d81ff9f1ff12e4e70a187d1ea22a926
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C4622 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_VOLUME_ORDER_29J.md | ecc33b9e0214ff8bfc3cc19f3b5bd350267b65d4cc95a44342753f1f56dc0beb
C5578 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_cache_29m\REPORT_CACHE_29M.md | dcb0e2fa27ddc5f792d5cccb539bdf0d4f5476b8ee1891c1f5776827be47a0b7
C5597 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\HANDOFF_P06_DEPLOY_29L.md | ab8b4210379643924121ef1a2f80d3d091f3c1d3d9030a8fdb6f4fc96d68877c
C5756 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_STATUS_29M_r4.md | fb994603e3e911a436180c41ae14961eed08ecfa5bfcb4c74a088a36c4c6c68e
C5800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary_29n.json | 4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b
C3895 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C7604 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\basis29n.py | c7dda6e1c6fa1986282471feb0fc083c753aa5c5c2f388319d6c90937e1fcf36
C7605 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\basis29n.txt | e7c0932bc1ad0c8d22dc8a5016a6837aa0b90f450399e0662b2d9889838d233f
C7608 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\author_first.txt | dd79ae80429d91a7efb9f03332452b9f136a55eadddb829b3c7a139f80bb9e97
C7609 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\diag_author.py | 78051883522caac7a06f7dab0279c8eb4509df1f229c4fd40529ddd5980ddad2
C7610 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\diag_author.txt | 49f17a29393d6bacde837c455273b29cb8d3f9c3a847b4c26250334519f42356
C7611 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\author_fix.diff | 8b2920794c38bed8c57599b4f130a451917d48547af3058d9cbc8523043dbf43
C7612 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\input_loc.py | ac9fa2e46b547c93195d6600f77d3ce6cd5f1930c8f9477d459097c2c89f8798
C7613 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\input_loc.txt | bd5c6384e7af2dbec2f1aa10112b7fdf86977fd087c845cb3e3df38a4b6ba4dd
C7614 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\author_original_js.txt | d6ec29927c0cfe56e74e5b7e5ffd8752c000a2508852367c532d7cabacb80dd1
C7615 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\author_local_js_r2.txt | a97f2fd09691f88066fdef22d5a5c711f7ab4c28e2399d715580048577fcc3f4
C7616 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\P06_CAPACITY_29N.sh | 35daa79d3e2c82f64a0ca081423e09e2d796bc02ef62b87aee3800a3850a3d45
C5040 | sha | T5\cl1332_mtr_nuplan_118\exec\site241\remote\d03_scoring_r3.sh | 3c09888670a906ee223316bf89ea3d62179566dfd33e2c5881a732ebc5690230
C5045 | sha | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md | bdfd614325522acca5300bdc8be1ea93abcac7d07d0c540bebce20d20dbf740e
C5490 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\HANDOFF_P06_ORIGIN_29L.md | 73055eb2e89e29980ed50b2853373442908979d7e83ce556366b3d981629c8b1
C4610 | sha | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | c1267faba86d53bfd94a4329b47151b268800eb42712d506a2ba9304651a6bad
C5554 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\test_placement_29m_r2.txt | a6a8a04b3ee54eecaaaa31e082aa8d56e0d706de29d9282571da64ea6c79ef11
C7625 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\sources_29n.txt | e9a372efe95df90bb3e71e2a10c01ba3a4ff7c8fb3ca843c50e60a1135b68d7e
C7630 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CAPACITY_ORDER_29N.md | f21a542559dc9e9506c46286b1f9e3cf9752f68d4c8033c61c5e17ec9ef713f2
C7631 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_CAPACITY_ORDER_29N.txt | 980ff96afbdf9a9a744d16d88f6a341f37219a4a902d8654431830167cd29df7
C7632 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\step0_capacity.py | bbf1389ea89503b70640615a45da6370883ed2ed7414daeee6d5a0a11bb38cb5
C7633 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\step0_capacity.txt | cea6ad23fcc8cd50852f22b4cc536eac6db07eb018bc1bcc9c3ea8cd03132c08
C7634 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\accept_capacity.py | 4ed53e30182ca27411c9033b9917e619e35464b0c538fbb53006efceda63f261
C7635 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\PLAN_CAPACITY_29N.md | df83827c90963c2a5f64f440175b35663a550875b05ac7d72acc8af563614c9c
C7636 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\CLAIMS_PLAN_CAPACITY_29N.txt | 5f8de276ac9939d0b23a81e6449c9775711a4e2158ef5189c8fdc92b3f268336
C7637 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\accept_capacity.txt | 31636c522191333fd4960cb1a56dbb0fa2dbf0177c4ee8aa50709982c2636fb5
C7638 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\accept_capacity_exit.txt | 4afdd809c77310c598d374137307962953d0aa51b9e574e6dc6f2b6a6892f2bd
C7639 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\diag_capacity.py | 194cca236875e7937310bf71722b7530b64a2c40bca4ecebaea62837bb677b36
C7640 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\diag_capacity.txt | da4e2de4593f600230e8209926b8fbe43dcf7381b54ae4ef1fb063730c052673
C7645 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\HOLD_CAPACITY_29N.md | b88ac2f0790822b61a9d41fe102b19bac7580501cf9c6662d887df3d188aca18
C7646 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\hold_gate_first.txt | 59a44c9ebdb58a525f0818028887c0696b4089712a09daa6c390f0c49616d1ff
C7650 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECOVERY_PC_PRIMARY_29N_r2.md | a1e442faeb173709c03271498c959402cef184be2061e57e0845ea0d8f841709
C7651 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECOVERY_PC_PRIMARY_29N_r2.txt | 01124a9729cec8600023bcb78bfa121727f6a9e81e735121eda0c2d60850c288
C7652 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\step0_recovery.py | 6be26d63375eee5af14a3fff5efc8b7cb0848554c9762c4f94a9d6cad6eff34e
C7653 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\step0_recovery.txt | dd84e7d4d17f99f4b1879057018e82ac19f2198b879f7806a59fe2b234a47ebb
C7654 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\COUNT_REASON_29N.txt | 39034308f32ed63b2f4863b872608973a9155873ff1b707d5a71040e7b26e194
C7655 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\judge_count_29n.py | 8c2e7bb7e6d3c1a5d9a08a167962cb1d1eed5375ce0c7f2283891bfa5e0fdd81
C7656 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\verify_count_diff.py | 9e3317ca87c35df99e1f6320fd5a1601191757e20ca610bcf6a4aacae5ff09c2
C7657 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\verify_count_diff.txt | 3142ac18e48642b0b2cfda854eb7fd8b289eb045c416e7e023f8cb3a2e30836b
C7658 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\count_29n.diff | b1f6bdd3e1694d9014dd2c4a478e5418a77f4a9f270f8913f590eb0dc9a38d60
C7659 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\judge_count_29n.txt | a3c965be2b428bd65a6e0537ad8a4bc77988b77d9660d2b447725a1b76a8e87c
C7660 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\exit_second_29n.txt | fa24aaa6530b389e054f451ad4cf773be635b11542e28a39afff41df8a9d8e0d
C7661 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\source_entry_diag.py | 7693f9c847a921c97586f4b6efa7a058d99bd78857db0a7a40a5ea6d00a2a02a
C7662 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\source_entry_diag.txt | 065b3a8b7042ed642dff07e50f84581458710e20c5623d6626924948b9ce7781
C7667 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CAPACITY_FIXTURE_29N.md | 84e127626b496a3200c448b0294529b46b68f69662da344bf59a2437cbcae3e1
C7668 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_CAPACITY_FIXTURE_29N.txt | e001298d1ba819d4fd9cce453b41f5b0c4b65ed8bf8cdb58bd1c8b2f31d644c5
C7669 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\step0_fixture.py | 24299773bf6a246445ee6a413c9ce9d239350ce5f0c79ff5ef6f27365839766e
C7670 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\step0_fixture.txt | 7dbe0ae02389ccdddd4dc96ac08e201f0dd86c148c16ba603e3d7df83f86e1b9
C5907 | sha | T5\cl_mainline_coord_resume_20261226\takeover\diag_29n_capacity_raw.py | e4981b6ec563b3ed9f2c353433c731885c40b6e2057b04956c262c27e48dea67
C5908 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\diag_29n_capacity_raw.txt | fc19a53b42d7304bdf2a141444d234a0bf507d781c1873c1aad9acf8a0165dd2
C7671 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\MODE_REASON_29N.txt | d11c22d1cdc70c75fcdd0b6bd51de921a887594619d593f437b33b15efea3451
C7672 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\check_mode_29n.py | a07a161f81233ba69205ba33a209d5c451c308014ee1d0a6e9367a2de1313706
C7673 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\mode_delta.py | 030d207faeba58661826e209e0204f69227a311e315b31768c29532c50fef3df
C7674 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\mode_delta.txt | 343c601054ce68c2ad31bd5a9e2ff4e0f146797b40e62b41dff0dd0fe0801e98
C7675 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\fixture_mode.diff | c3a6576a1077e043396f000c0343deb9a6ad160484ffdea88d767433b61c9abd
C7676 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\check_mode_29n.txt | e88f31ad8ac191fe542b4dd96e8a1f85aabbd7eec6953bfef21b6c30db785f7a
C7677 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\preflight_n.py | 76bd8c510ae77c6d4876b2daeeb6201fa0c6c6de2a7d5c137a5a57b20578665d
C7678 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\preflight_n.txt | 077fefb116655967aa2d782a3e18b7db74b0d31e71c681b926668100cc33c065
C7679 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\capacity_terminal.txt | fe3449e0da5a21560863374be1a231308132c5bf44184469896aeb35947f417e
C7680 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12823_10.4.42.241\request.txt | acad3b9c9c346c0d0cb61e755b6445323ce169b70f4b408df1ad2fdd45aab90a
C7681 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12823_10.4.42.241\stdout.txt | 9fc306f978b9e74a133fce54a2fb3c3d75512c8304f1d550a94a0ff947256c9e
C7682 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12823_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C7683 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12823_10.4.42.241\meta.json | fbd362fc0d2f806fb63c4267e6b9c1ccfcd686c928d34c21cb847749ec406b8e
C7684 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\verify_actual_n.py | 01ea1d520c8a78b0515703e7e8dc00e83c2093e9b065799e26601b4add1c099e
C7685 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\verify_actual_n.txt | ff8113872b5007c441ab60dbf11c6af48e12831641b23f42ae84aa4cf3c4eff0
C7808 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\REQUEST_DEV08_F3_29M.md | fc1ba7e9b47a957992e4152aad71e57c05c662208c6d39cb750834bd9af8a21b
C7690 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\review\01_s06_f3.bindings.in | 9428ffa0f59645f299cc146b47606a2af43c2dd33115606dcfa09811282184ff
C7691 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\review\02_s06_score.bindings.in | f0a663237bb14cf7075ddf753800980e00916a13c69941db3d0c93dd788d676d
C7692 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\review\03_s07_f3.bindings.in | 37c8cf9c9659ef0cc67c5363af69e0f137b25fcf8b63c68b171218b55152c61a
C7693 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\review\04_s07_score.bindings.in | f7bbdec0053016f6132eda3126f45431288f721fd5dc3b53cc6cf38c3b2f61ee
C7694 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\origins_n.py | 7e0dcf8ba500523c81f038571b0ad1aefbdd95f77d7d1fc5c265bb382b358bdc
C7695 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\origins_n.txt | 8bcb45dca852f4cc8b694b386caddbc88b16280d1cf06dcd691dbfe5c55c8f19
C7696 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\P07_VERSION_29N.sh | 725b1c646f38800bbfe41d199abdfd16242dada4f46d911b0b5574c2fea43800
C7852 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\accept_n07.py | eb5a80433d5a1bf74959cf66d5812806b12597c32061a4549f179d1616df8a73
C7850 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\PLAN_SOFTWARE_29N.md | ecd4708c8f21624f30028a49b5130d18e51b9d2dea8481acc2ea9d251c2b21da
C7851 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\CLAIMS_PLAN_SOFTWARE_29N.txt | 823b4abf0d1662a60aca1eb6e6e07f887763e2b51dac7534c7d375fc30cbc0d5
C7853 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\accept_n07.txt | 5ff32752c7f77480f1db3351187a5feafcc1f59ffd9528c9424ac6ce79555398
C7858 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\exit07_versions.txt | 7b2bf335190218604e0d76bb46f00a347b831b6360e1130b841447b57469f3bd
C7862 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_EXTRA_29N_ORDER_r3.md | 539d5f954e8040e9edf8de2e38ad9704754bc423185b68f2497a74382d25f9a9
C7863 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_EXTRA_29N_ORDER_r3.txt | 5c810071668ab54d3d35c98c1867cdb6981c54ec52ad749da70865aa00afe46d
C7864 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\extra_zero_n.py | 04f30326dc308cad03996759f6c141e3988d2dd4088bdf2d154615eaabf2599d
C7865 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\extra_zero_n.txt | e206c7ac76f624e182c3a7fad35072b1f9dc3cce389d8c2526b67c06479ab260
C7860 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\diag_edges07.py | a3eaa603b420c4a3d68cb70024cb72698cc346cdabd95390dc81571a0031e681
C7861 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\diag_edges07.txt | fe0c2acf0d31cf4c0e3344cb72d20b4bce0872d1bc919d8048198b2886a76c26
C5971 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\P06_EXTRA_REASON_29N.sh | 60081f7edc50259d5e3d17bc9529cf7fe0b91102771a1d68496ae07912ac22db
C5972 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\EXTRA_PLAN.md | 04e6e0fe7a0290703f11ebfc9b259f961b79ea1d5a96c0e020cf3adfbbd999bf
C5973 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\check_extra.py | bd64156e9ca7a7f711f04773efd62711166de20efce1ada344e9ad196513b7b3
C5974 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\records\extra01.txt | f742d0fb1e00070327723ab042ab561017fe2f9c3f09c1c582fe6e14d1315771
C5975 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\records\extra01_status.txt | f403b225e45f73de217cd76c018020ad500fe34865c7ebc9fe6b04fb50919a53
C5976 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\EXTRA_HANDOFF_29N.md | 3845bf7e84564df13e6fd168f7af9db7d4f5cbab701b21ba787a735d3e3f8835
C5977 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\29n\CLAIMS_EXTRA_HANDOFF_29N.txt | 96c58e0b7e9a6a1af2d4446e585d830cd841e65d8791d0ca0a61785e14048b10
C5831 | sha | T5\cl_mainline_coord_resume_20261226\takeover\bind131_29n.py | f7fae0513abaf5342b520edb5ba27fda9cc3bd44641203ed412b59e9872f928c
C5832 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\bind131_29n.txt | 6c828e0d7c9e88219346b580fa2b7c5a0d67f778a973c27958a77e5ff02d128c
C5878 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_BIND_AND_PREP_29N.md | 74f6c68806aef20d0b156072a22fe2eb3b953e4fc5bde1fd975dc8b6c3727287
C7866 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\pre_extra_n.py | 8e3e5ee61ce9f619a6c4eaf8aa740a67e188e97122d5627dfa7bbd894ec77e5a
C7867 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\pre_extra_n.txt | abe777aa1a7106510afaa242292a7002bb1a912f687aa5b67f6f89d5dd1f3ec5
C7868 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\extra_pre_exit.txt | 2e965b9c81ffbcae455d1e57d42eb9ff8c136f080070f9b39bdf2ad869a9cf40
C7873 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\diag_scope_extra.py | 5df2e2f145819d08e1c99032f08eec302ddecb8cf8c498c6effa355835d85f2d
C7874 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\diag_scope_extra.txt | 3a11bead152fb287ae5756da06285c47e765834b9d8d6ac68c82706504fd098e
C7877 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_DELTA_ACTIONS_29N_r3.md | 5cc339bff63849380bac0f21a34e133dadb02115fb4f61933949ad4c2e0ae661
C7878 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_DELTA_ACTIONS_29N_r3.txt | f9d8a393b8e22961eedc188de99f5e68f794cbd6bf6d725fa0deb9bd38101d8f
C7879 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\delta_zero_n.py | e307a6f4d7ebc726c0854e2ac7c55d6d53cdc154236edd7e4b78b6f11bc64ed2
C7880 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\delta_zero_n.txt | 2d3aea4ac6d07cde6c5a56c7544b7b31e7679bd75cfcc12d10477871a4f01da4
C6038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\P07_VERSION_29N_r2.sh | ea3140f9b3e73d4304080d054a02bb6b3e36774cd3cc40e70415f05e1a3bafa5
C7881 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\DELTA_REASON_N.txt | 305012f4a1740e3302691ea39bdb5af53093a876e29863db2bcd82f18db11245
C7882 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\pre_scope_r2.py | 9b74433fecf9173519369c7059abea28e6eda711eff6db8d4d4ea3498e0351f1
C7883 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\delta_basis_n.py | fe25f0880da50686141234751bf801594240606eed84938579f5c731824ad0db
C7884 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\delta_basis_n.txt | 24ff111ef5b5c9d6dfea5e0165df1607e4c8beeacec158bf1595eb2b585cd6ce
C7885 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\scope_n.diff | 8e568c32454780338f38ca73ba8a2a72401e8cf32cd658fecc68c02279609f8b
C7886 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\pre_scope_r2.txt | f098316778f1ba4f85e122be8cc4ca12ef314397c61b45e4deb2fca0cd3ffe2a
C7887 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\extra_terminal.txt | e422350e16a949dc0c22cc3d642a790515ac4c7a00b0d3adcd6f5725fcd95e69
C7888 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12828_10.4.42.241\request.txt | 371e259060dc339657800e7852c4a5283d94c420410ec49b169cd9919b7f51ae
C7889 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12828_10.4.42.241\stdout.txt | a21eb0d95f7fa9b39f5c8cfba8a18860885fc80d6c1e32b4ec950bcfae29e440
C7890 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12828_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C7891 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12828_10.4.42.241\meta.json | 847e3194b47f106f9bf2edc2916a6b6fe195e9974218b2ce7679f2a3344aca21
C7892 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\revise_member_n.py | 8070ac47238fac8b60d3601c197715097b5178ee75349b8d0a70198ef2306ed9
C7893 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\revise_member_n.txt | 5a0bdf75fd6d812c44d17d7e465aa2018f9cdb10a68d1509ec7e37ba8cd48cb7
C7894 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\P07_VERSION_29N_r2.sh | ea3140f9b3e73d4304080d054a02bb6b3e36774cd3cc40e70415f05e1a3bafa5
C7895 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\accept_member_r2.py | 64d5e77456e2f1a85985f5a6907db04a4800206573fbbd6e9ec549e8a349cc20
C7896 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\P07_VERSION_29N_r2.sh.diff | 6010863a559e7f8de16f0f4f96019546535774e90e872525916e336255eb3da8
C7897 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\accept_member_r2.py.diff | 613eae6bc39bf2f6a04ce0662c98dfa14b0cdf87ff34acb0c2360bb33ac97dc5
C7898 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\accept_member_r2.txt | 087480af403712a3b735fcfdde4dd0c51368758266cb9324503a3dad69943342
C7899 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\receipt_extra_n.py | 0152937b7a2fedc455e500be798558f32c29291645d86271368b4db64d991a16
C7900 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\receipt_extra_n.txt | aa730bbdb5b52cff86ae78c514ba9adad3a3e69b2e121470c1f88fd7c7d34a3a
C7901 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\pre_member_n.py | 8c7911b5853cab2374344fb87b72c4e2cde605633e6ef6ab7a1fa8d343412ca4
C7902 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\pre_member_n.txt | 20e9fda0972c5c323e4fa2643ff8560b010726ba8610b727fcef51656bf9f9af
C7903 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\member_terminal.txt | 7e1895cced6b15fe6023b31e3567fbdc45a928c2b13625e96ff47fbf737ccf1d
C7904 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12829_10.4.42.241\request.txt | d04d9e79b4e2bc2b57bb079ab92cbed9121953ae3598e7c79347533695031c65
C7905 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12829_10.4.42.241\stdout.txt | c92f9004aef6432b513b443b4366fbd34f8b9b1b2ecd0c89305ecee58155d12e
C7906 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12829_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C7907 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12829_10.4.42.241\meta.json | 224b2618e377273a7dd451f1ef110d5327e5052b651e3f59953463a0bf77f86d
C7908 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\receipt_member_n.py | aa7100f3ea6ad1f69dcee1de68bb46a2701d1e438c1fb6d38c7ecb6c6cd2cce9
C7909 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\receipt_member_n.txt | ca1c4089092e5c702c43a76d3af2fd2d69b2859832b09b3daea3cc3733ce0ec9
C7910 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\budget_primary_n.py | 289ec79d9947515aab51c37eac5f817832511596a97332c77d80e07daf1be3ea
C7911 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\budget_primary_n.txt | 34ada72cbec9266d2701312fa8c6064e245865c92b97b231e044ec045c95baf8
C7665 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\RETURN_ENTRY_29N.md | b2cc870bd45469de8b3b41e6ece1c37f625c74a19c09a6fe0c1f677b6de56480
C7912 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\scan_field_n.py | e9b668a28ef161b38f8a5ac42b5def4d624bf48c8ae377995013b6e24a1ec216
C7913 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\scan_field_n.txt | b2545d019dfaa5d370c71649418292f80a86e2864dd0edd43fe818cba128b963
C7914 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\first_view_n.txt | 47e816b3f78ff059ccef48e0298f01251615d0d17419cefaa069fa248fc9a9e1
C7915 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\view_diag_n.py | 49f8e403a4c1cabcbd75c538df9b3773de42d1cc2fefeb62f1e26e10e945018e
C7916 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\view_diag_n.txt | 1780e66972b834ecb96e8c9583a703d3d4af0fd2e0ec7f694454fa6af864c169
C7917 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\view_n.diff | cd8dc28ed5bb7227843171f8f22e74225ff81919ba2f0cc586aea99e3126837b
C7701 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29N.md | 5 | contains "按原可用卷证据核有无第三块可申请本机盘"
C7703 | line | T5\cl_mainline_coord_resume_20261226\takeover\CAPACITY_ORDER_29N.md | 5 | contains "本用户配额只读"
C7704 | line | T5\cl_mainline_coord_resume_20261226\takeover\CAPACITY_ORDER_29N.md | 6 | contains "未知配额保持未知"
C7707 | line | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | 10 | contains "241 环境由 118 原岗量、统筹核"
C7723 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\sources_29n.txt | 34 | contains "bundle_s06/candidate_01/mtr_binding.py"
C7724 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\sources_29n.txt | 60 | contains "bundle_s07/candidate_01/mtr_binding.py"
C7725 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\sources_29n.txt | 28 | contains "bundle_s06/candidate_01/candidate_manifest.json"
C7726 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\sources_29n.txt | 54 | contains "bundle_s07/candidate_01/candidate_manifest.json"
C7727 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\HANDOFF_P06_DEPLOY_29L.md | 4 | contains "包内 15 件逐件匹配"
C7728 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\HANDOFF_P06_DEPLOY_29L.md | 19 | contains "真实 REVIEWED_ENV_29K.json"
C7730 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_VOLUME_ORDER_29J.md | 7 | contains "旧样本不得作现准入"
C7734 | line | T5\cl_mainline_coord_resume_20261226\takeover\RECOVERY_PC_PRIMARY_29N_r2.md | 10 | contains "后者无替代作用"
C7750 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29N.md | 5 | contains "列 06 和 07 不共用项及实际可发请求"
C7751 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\origins_n.txt | 113 | contains "06 two purposes same software observed True"
C7752 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\origins_n.txt | 114 | contains "07 two purposes same software observed True"
C7753 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\origins_n.txt | 119 | contains "member mtr_binding versions different"
C7754 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\origins_n.txt | 131 | contains "manifest declaration difference only"
C7760 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\HANDOFF_P06_ORIGIN_29L.md | 15 | contains "安装出处"
C7761 | line | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md | 22 | contains "在 241 重建索引"
C8000 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\verify_actual_n.txt | 34 | contains "13:12:33+08:00"
C8001 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\verify_actual_n.txt | 54 | contains "1017499163"
C8002 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\verify_actual_n.txt | 69 | contains "194048991232"
C8003 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\verify_actual_n.txt | 83 | contains "166958366720"
C8004 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\verify_actual_n.txt | 85 | contains "unresolved 2"
C8005 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\receipt_extra_n.txt | 41 | contains "13:25:11+08:00"
C8006 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\receipt_extra_n.txt | 64 | contains "no_write_access"
C8007 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\receipt_member_n.txt | 51 | contains "13:27:04+08:00"
C8008 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\receipt_member_n.txt | 127 | contains "07 original static observations 15/15"
C8009 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\receipt_member_n.txt | 84 | contains "07 actual mtr_binding observed"
C8010 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\budget_primary_n.txt | 45 | contains "268435456"
C8011 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\budget_primary_n.txt | 46 | contains "31788548096"
C8012 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\budget_primary_n.txt | 48 | contains "100000000000"
C8013 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\budget_primary_n.txt | 60 | contains "129666588672"
C8014 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\budget_primary_n.txt | 61 | contains "45748733107"
C8015 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\budget_primary_n.txt | 62 | contains "148233149261"
C8016 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\budget_primary_n.txt | 66 | contains "-16149253299"
C8017 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\budget_primary_n.txt | 68 | contains "-21911895491"
C8018 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\budget_primary_n.txt | 74 | contains "105384654978"
C8019 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\budget_primary_n.txt | 75 | contains "310928008620"
C8020 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\budget_primary_n.txt | 76 | contains "466392012930"
C8021 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\budget_primary_n.txt | 77 | contains "1432939680"
C8022 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\scan_field_n.txt | 160 | contains "call count 147"
C8023 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\scan_field_n.txt | 435 | contains "request.txt 1-273"
C8024 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\scan_field_n.txt | 436 | contains "request.txt 1-155"
C8025 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\scan_field_n.txt | 437 | contains "request.txt 1-169"
C8026 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_DELTA_ACTIONS_29N_r3.md | 5 | contains "appointment 不改"
C8027 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_DELTA_ACTIONS_29N_r3.md | 6 | contains "批准把 C5460 第 145 行原字节插入"
C8028 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_DELTA_ACTIONS_29N_r3.md | 7 | contains "拒绝换件与别名"
C8029 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\accept_n07.txt | 133 | contains "changed observed (0,"
C8030 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\accept_member_r2.txt | 133 | contains "path_change"
C8031 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\revise_member_n.txt | 40 | contains "independent bytes observed (7004"
C8032 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\pre_extra_n.txt | 118 | contains "scope observed False expected True"
C8033 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\pre_scope_r2.txt | 118 | contains "scope observed True expected True"
C8034 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\check_mode_29n.txt | 36 | contains "P06_CAPACITY_29N_ONLY"
C8035 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\check_mode_29n.txt | 58 | contains "RESULT: PASS"
C8036 | line | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_BIND_AND_PREP_29N.md | 5 | contains "仍缺 cl149_gate"
C8037 | line | T5\cl_mainline_coord_resume_20261226\takeover\records\bind131_29n.txt | 38 | contains "INDEPENDENT_LOCAL_3"
C8038 | line | T5\cl_mainline_coord_resume_20261226\takeover\mtr_cache_29m\REPORT_CACHE_29M.md | 26 | contains "每套四文件，一个目录"
C8039 | line | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_STATUS_29M_r4.md | 20 | contains "尚未搬账"
C8040 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\budget_primary_n.txt | 65 | contains "120936147517"
C8041 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_EXTRA_29N_ORDER_r3.md | 5 | contains "合计须为二"
C8042 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\check_mode_29n.txt | 53 | contains "write over line observed False"
C8044 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\budget_primary_n.txt | 52 | contains "193981882368"
C8045 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\budget_primary_n.txt | 59 | contains "161790681088"
C8046 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\budget_primary_n.txt | 53 | contains "193646338048"
C8047 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\verify_actual_n.txt | 33 | contains "12823"
C8048 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\budget_primary_n.txt | 69 | contains "-22180330947"
C8049 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\budget_primary_n.txt | 71 | contains "77732002155"
C8173 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\FIELD_REASON_N.txt | b144c9cf64f9eb3cbd40c003c8f6939c745347876af76ef3049f80fc30b52d82
C8174 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\bind_skills_n.py | 7ac0d86c8bcb5ddbfff8c849234ebd9a5ff5462e5dab16a31eece1dae7b5f073
C8175 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\bind_skills_n.txt | 43b67b8858f678e77c5ef6810a994c4f5ba3b95fe0799e28b2d548bfe868b367
C8150 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_SIGN_AND_ENGINE_29N.md | 201f4cc74507c08905872c051412234177a1a09ed2c779379ae419ac5fc71d52
C8151 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_SIGN_AND_ENGINE_29N.txt | 84b9e8ad8241c6cc71c7659f7a8e21b98cb55f9983bf3117d950b93b878a50a9
C7918 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\HANDOFF_FIELD_29N.md | 8dff326c2e7063392436c397f990d6db7e77d486bd9bc82ed298da3307cff04c
C7919 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\CLAIMS_HANDOFF_FIELD_29N.txt | f583b93255f192ff05e6e963ae0c1c01604367ce5ea66ed1bf0ea7760ce44bcf
C7920 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\first_field_29n.txt | 7cd4207f26f19f070ddab52ac5c804d0718305e19d7ecaf500727ea547245a46
C8176 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 1 | contains "research-core 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
C8178 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\bind_skills_n.txt | 57 | contains "C:/Users/12254/.codex/skills/research-core/SKILL.md observed 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
C8177 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 2 | contains "research-analysis c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
C8179 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\bind_skills_n.txt | 61 | contains "C:/Users/12254/.codex/skills/research-analysis/SKILL.md observed c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
```
