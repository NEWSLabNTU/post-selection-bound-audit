# 科研十一 · 30E 同时启动的净内存与 A04 已收汇总 [C8800]
Tier 1 - 低估峰值会使同机任务受影响，把接口声明计作实收会误报覆盖 [C8800][C5340][C5412]。
Action: none

## R1 直接测算与第零步 [C8800][C8801]
**现版不能降额起跑** [C8412][C8872][C8877]。 #12879 原采样台北十二月三十日十一时十四分零二至零三秒，可用 43167801344 字节，扣除两格各 6 GiB 未反映增长和系统 8 GiB，DenseTNT 退后不再扣内存，净额 21692964864 字节，距原 32 GiB 还差 12666773504 字节 [C5340][C5341][C8807][C8826][C8846][C8849][C8892]。
按原工作集分期，20 GiB 是该估算下有条件的最小整 GiB 候选，采样仅多 218128384 字节，不能证明现时可用或实际峰值受限 [C8830][C8831][C8870][C8892]。
沿原 CPU 23、八任务位、单线程、无卡和行政增写独立预算 [C5340][C8804]。原时窗与旧资源行不可转作新放行 [C5340][C8804][C8805][C8412][C8800]。
原件、相邻有效回执与两技能第七版已核，按 v4 第零步对照本次理由，派单允许核实需，原批准量和代码均仍锁定，未见要求改动在跑程序的依据 [C8800][C8801][C8802][C8803][C7012][C7013][C8883][C8885]。
如获准换版，须同步改原分项估算、preflight_o 第 112 至 124 行的四项下界、run_approved 第 19 至 49 行的总额、desk_o 的同额核对和 nd_book_30a 第 21、58、200 至 207 行，更新绑定后同代核资源行与独立回显 [C8831][C8872][C8877][C8875][C8412][C8857]。仅改申请或仅扣掉整流预留均不足 [C8830][C8831][C8872][C8877][C8875][C8412][C8857][C8883][C8885]。

## R2 取各阶段峰值的最大值，最后加原余量 [C8889][C8892]
沿原额外余量 5138993031 字节，以下各项单位均为字节 [C8872][C8892]。原预算给每动作 256、每条留存 65536、进程及分配器 2 GiB、拟合与抽样暂存 4 GiB，均是估计，未实测本格 [C8830][C8831][C8872][C8870][C8892]。

| 同时存活范围 | 同阶段计算 | 含原余量的量级 |
|---|---|---|
| 读入和转基底 | 三颗差量 4314902400、首颗菜单 1438300800、四份全轴 11247360、三份视图 4077168，另计动作对象 2533827072、清单 4471259、解码 2 GiB 和进程 2 GiB，共 12601793355，再加当阶段未计临时量 [C8830][C8870][C8892] | 17740786386 加临时量 [C8892] |
| 拟合、固定统计与配对 | 按首菜单和解码退场计，剩余数组 4330226928、动作对象 2533827072、一次抽号 93728000、四世界留存 2553544704、拟合抽样 4 GiB 和进程 2 GiB，共 15953777648 [C5457][C5455][C8870][C8892] | 21092770679 加未计开支 [C8892] |
| 敏感性 | 若解码和清单全留则需 23244725586，若再留首菜单则需 24683026386，另核读入峰与未计开支 [C8870][C8892] | 分别至少 22 或 23 GiB [C8892] |

三颗逐次逐窗，槽外数 L 为正时当窗行数 m 为 63 加 31L，空外池最多 63 行 [C5455][C8885]。每次逻辑读取 2933m，4 MiB 只限单个传输片 [C5330][C5331][C5447]。上窗、分片和拼接同时存在时按三份最大块计，另有传输、索引、转换和不可写副本 [C5330][C5455][C8832][C8892]。两份基础索引缓冲按原只读回放，不能把旧预算的一份完整二进制流 9676711982 当作常驻 [C5330][C5331][C5443][C5447][C8833][C8832][C5455][C8849][C8885][C8892]。
转基底三份信号 8435520 和堆叠视图 1359056，删投影后才抽号，清引用不保证内存已退 [C5455][C5457][C8892]。四世界按序算并保留结果，按两套校正与残差交叠估 224947200 [C5457][C5428][C8909][C8892]。教师分片上限 64 限先验，本格四十个先验的一次广播差量为 19200 × (1 + 31L)，平方、范数与菜单另计 [C5454][C5455][C5457][C5428][C8907][C8908][C8903][C8911][C8892]。
学生全可换轴方阵估 84344072，三角及两索引估 126477144，配对单世界频数引用估 51952000 [C5429][C8922][C8828][C8892]。保留的预测视图、折内底数组、按块有理数证书和缓存均须在原留存与暂存项内核算，以上拆项不重复相加 [C5424][C5429][C8922][C8828][C8829][C8870][C8892]。
**20 GiB 的必要条件**为读入与转基底各自未计峰值不超过 3734050094，后段未计量及跨段残留合计不超过 382065801 [C8892]。缺获准的最大单窗、私有对象与库临时量上界、分配器跨段驻留上界 [C8830][C8885][C8892]。若解码全留，按 22 GiB 对照该次净额仍差 1929355264 [C8885][C8870][C8892]。

## R3 先行两格时限与复用 [C8836][C8837]
两格原令的 172800 秒是本机 SSH 子进程硬超时 [C8836][C8837][C8827]。远端前台和监督调用未见同值的硬终止，超时不能据以认定远端退出 [C8840][C8839][C8844][C8827]。后两格的 86400 秒为另批预算 [C8827][C8836][C8837][C8839][C8840][C8844][C8804][C8877]。
#12880 和 #12881 在台北当日十一时十四分三十九至四十秒、十一时十五分零九至十秒分别见 AutoBot 与 Wayformer 运行中，已历整秒分别为 86731 和 86372 [C8807][C8826][C8846][C8849]。工作者峰值各为 12426248192 和 13847605248，已反映占用不再重复扣 [C8846][C5340]。原岗只在进程内保管，所核命令和交件未见签明可跨作业复用的计算中间量 [C8807][C8826][C8846][C8849][C8847][C8843][C8883]。

## R4 A04 八格原收件 [C8886][C8887][C8888]
WOMD 五格和 nuPlan 开发三格逐行出处、保管岗与可用内容见 records/a04_held_e.tsv [C8887][C8888]。已有回件中八格均未附可核的 28D01 原基表、28E 增量或独立签收数值，不推断原岗另存情况，不填零 [C5412][C5413][C5395][C5402][C5404][C8887][C8888]。
WOMD AutoBot、NDPNet 可交旧表一对象分档和四态速度向量定义，手例的向量个数不作实收 [C5404][C8887]。其余原接口保留全窗、资格未知、已证空菜单和缺速的区别 [C5412][C5404]。未重新取材，A24 等原岗核名单 [C5412][C5404][C8887][C8888][C8800]。

## R5 验收范围与前提 [C7012][C8895]
本轮只核本机原记录、源码和静态算式，无新业务程序、实读、接站或重跑 [C8800][C8894][C8895]。原存核对脚本、原始输出及摘要逐项见底单，算式核原四项和余量，收件核八格顺序和整表回读 [C8887][C8892][C8895]。未核现场对象或重新测量 [C8800][C8886][C8887][C8889][C8892][C8894][C8895]。
静核工具在事件 61 因本机 Python 不支持该路径切片退出 1 [C8809][C8894]。按纪律 E 先留原值与差分，仅把同一父目录改为单项取法后一次核符 [C8816][C8817][C8818][C8819][C8826]。另有未运行的字典键草稿，先记字符串键差异再按原范围执行 [C8808][C8809][C8816][C8817][C8818][C8819][C8826][C8880][C8881][C8882][C8883][C8894]。
本会话原扫 1 至 114，前 48 属 30D，本次 49 至 114 为 49 条命令和 17 次新增，未见破坏性或外联命令 [C3479][C8891][C8894]。底单 189 行，已手补分页后核、快照、审计、排版、文证门及回执 [C8895]。绑定工具按原设计读取依赖，扫描未展开解释器内部 [C3479][C8891][C8893][C8894][C8895][C8890][C3295][C3296]。

```claims
C3295 | sha | T5\cl958_reviewer_tools_v6\r3\commit_gate.py | 784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb
C3296 | sha | T5\cl958_reviewer_tools_v6\r3\review_rules.py | 1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505
C3479 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\pages_j.js | ce062d64553d196601fd1d8e482a0edc04ab4e174a18e28f71d366787d8c791d
C5330 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\client_q.py | 288dac210246e2b732e786e56125450aefe7d8423339b9d03e9585b0c11e6319
C5331 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\parent_q.py | 09cd6f4d1bc0804125740bf679606768929c5b8cd10cabf54c45eed061d85a30
C5340 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ND_BOOK_30A.md | 8cc50d0d82285f56b1b0104d8333835a892b6caebcffc78aa60ba42e7d3328ba
C5341 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ND_BOOK_30A.txt | ec76e44bb500e034165bb99db4a852947382152f337c5811d1890c7de36ded61
C5395 | sha | T5\cl1329_keyan11\aux_30d\records\admin_d.txt | 75d3c227667f59d68927febc2776b257babc951f2d60ba5dde7c95f06fef90bc
C5402 | sha | T5\cl1329_keyan11\aux_30d\records\ports_d2.txt | 461c27a304144572a634d8fe9ddb3d1f3c0d2a1c601b41dc3eaf79ef0300d244
C5404 | sha | T5\cl1329_keyan11\aux_30d\records\forms_d.txt | bb6c8d0a601ccc6272e6212dee1d7608172569ad5d05c2797cf9a7e37c20b046
C5412 | sha | T5\cl1329_keyan11\aux_30d\HANDOFF_D.md | 0f76c9ae0ae31433064b3e3567fb40553af45f771c70e8926b83f4e2ad15b48e
C5413 | sha | T5\cl1329_keyan11\aux_30d\CLAIMS_HANDOFF_D.txt | 49586bcca1da87de2d74f9c04b0d48e202caf64fdfe26ae995391f53dd28c76a
C5424 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\packet_fields_j.py | 7f0c7291d1697621e5db6f1c19267ea63cd415e1cab0d0cf005021d637b54219
C5428 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\r3\fit_n_r3.py | e7494f82a46ad9b74e974c3d9485aee62cf7fae867b0a8a9fad2f85d9e4e9f3a
C5429 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\chain_i.py | 91026305205d4f1fe458332b9da1985035d5e1870948fba9b40511cdcdf76949
C5443 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\engine.py | dc3759e46cf301b7911aee379f04781e815710eaf932ea0ab01b337fd17a6810
C5447 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\reader_n.py | 79a546750d92ca081096cdb171e6a7f03903b8b6bc911ce9a7b7347ef6799cdc
C5454 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\joint_n\teacher_r3\single_r3.py | cbeded58a8fdc023edbd29bb668af3f5d492fd665d5f2763a743091753b9ead9
C5455 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\ndp_m.py | 16480e6dcec13cbf5f716c399af717bc849b70c280cc03f18335716bf67ee6d3
C5457 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_f029_29m\r2\job29r2.py | a89ac8a4119869e1bea592762c6433ada5a44c35d1f0972c490b504889e0d5e6
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C8412 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\nd_book_30a.py | ccb10f5ca53fec7345b070935053a89600dcab5fdcaa7b345bd4789e5b65eb0e
C8800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DIRECT_30E.md | a415a6b12185db8654400037a41f81ffb4ffa8f4156789db13d2a52539c837e7
C8801 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DIRECT_30E.txt | 40ed21ff83331029930239dc0fcc46350023296ca5c917cc0f22347200a2850d
C8802 | sha | T5\cl1329_keyan11\direct_30e\zero_e.py | 5e507e8e72d1c7d56b0f0ce3e53fb1a2ca94974e7c615535f4bd5768065ad00a
C8803 | sha | T5\cl1329_keyan11\direct_30e\records\zero_e.txt | fb178222cf8caf3e91637d987e94c72d6b9260c246864a6cb3d4d5619f7f68bc
C8804 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_BUDGET_29N.md | 60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945
C8805 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_BUDGET_29N.txt | f0edb78049d8f814f3232a89759ac1cbbef25aff7ce50bf19d85ddb6622bd3c7
C8807 | sha | T5\cl1329_keyan11\direct_30e\records\book_e.txt | 90ab9f7e5db6edf9a833d5f911c5c3b901c739ef571adeb34d89e6b1ccfd715e
C8808 | sha | T5\cl1329_keyan11\direct_30e\stages_e.py | f5194df097541a6cf27d743a960a55f7327b2d2b5ebd08770f4d9608e2859ac7
C8809 | sha | T5\cl1329_keyan11\direct_30e\records\stages_e.txt | eda25624e47afa0201ec94c5ba35e23c0035b8b7f4e3547c098d3e62d8d6f251
C8816 | sha | T5\cl1329_keyan11\direct_30e\diagnose_e.py | 1a8c7d79d12c866068c8c40b61d3ac4db3ea4b6fb1bf4d3e86bb5bf58c289b96
C8817 | sha | T5\cl1329_keyan11\direct_30e\records\diagnose_e.txt | 11316346b942c3079512bd737c888f2f614582ce24251e0c7596406c6db9de91
C8818 | sha | T5\cl1329_keyan11\direct_30e\records\fix_e.txt | beef4400e7673647b4f6c7e276209c59a960fd6914e03568b08a9bdab333bbe0
C8819 | sha | T5\cl1329_keyan11\direct_30e\stages_e2.py | 332c10783d58b7c2592cec4e22d0e3e59ef7877bc303707fabb198353ddf79e4
C8826 | sha | T5\cl1329_keyan11\direct_30e\records\stages_e2.txt | 8dc003498ef8edc7aca616183ddafe198d544f082bc48c882aa7729e12146c3e
C8827 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C8828 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\paired_h.py | 27934c8bd26314aae4f876be5b8cdbdbdd798f7c6da30302f20cf6a6e1c4369b
C8829 | sha | T5\cl1329_keyan11\primary_29a\block_29g\reduce_29g.py | 596d5b1865fd1fd83c5e35a414ae0537bba3387e96b1903b413c7aa65f2ad7fa
C8830 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\demand.py | 36ba268e2640ee0b9441e2674dd864c0489c0e3ce14852a6abc0ae03b036d421
C8831 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\run_budget.py | 77098e407ea46ec1783fa5a4a1031fce0495dc97bb017f9cf33d8a4e32d8454b
C8832 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\r9_input.py | 421a4f0aa5c289ec986d30042499175318fc477be4772bec3e84834495271fdb
C8833 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n2\owner_n2.py | 6ac8c9676f912fcf08d5fc32078f57c3082d7e8d2271612f61a2edacd1ffab55
C8836 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_AB_FOREGROUND_29K_r2.md | 5fa2be8cbdb7d1be5ceb06d35461991fbd645aea168e5a3c1c20b87e476ee6bf
C8837 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_WF_FRONT_29K.md | 935da7a47a94a11cd19c473d7aa769a662a84acefe8d0183302622c10bbefa19
C8839 | sha | T5\cl_mainline_coord_resume_20261226\takeover\wfmeter29k\start.sh | d76ad68ffa4339b36f46a7322e21da40f9a6716e5fe5a2ee7ba3174892b225ba
C8840 | sha | T5\cl_mainline_coord_resume_20261226\takeover\abmeter29k\r5\foreground.sh | c46ca527c2f4e19fafdaa1f68d92e289cdb75cf6cf4866e86f0b35aba9aab17b
C8843 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29k\worker_wf_k.py | 74247c4156e925360edb918fb63d37317b9647e2861e0a02447ad8def6a44577
C8844 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\supervise_p12_open.py | ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e
C8846 | sha | T5\cl1329_keyan11\direct_30e\records\memory_e.txt | 816ce4e6d0522e178b8f693ea199d49c73fa44095fba2c27156cfe14252049bc
C8847 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\29k\worker_ab_29k.py | 513545139d439a27785d9e62c109e9c4c700d6c68fd09c0d467a220d65438b1a
C8849 | sha | T5\cl1329_keyan11\direct_30e\records\life_e.txt | 252604db5871d3a73aa450b8fdf9b44b598a9213c78eebcde97e54e0ecdce4f9
C8857 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\nd_issue_30a.py | 4a78ec0124c73617a598a951d1c4fcca99b006bfdfcea9f14fbb12616d95a6c7
C8870 | sha | T5\cl1329_keyan11\direct_30e\records\detail_e.txt | c0285ad5aadf4a73b751fc1121b39d3d9de7a95a44fe52160a60cec6f4dc0259
C8872 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\preflight_o.py | 83fff191b12f7a9469a583c91cedccdd7fe1c4b707f7684504a06f2b408cd7b8
C8875 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\desk_o.py | 89097db33764166efb9648ac8e0fbd0890200ff98859b2247aaea7a6bc4dd926
C8877 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\run_approved.py | 4a561096b09eb1c331e96dd81d6f9fb022101423d68febe9a510787064fa8b66
C8880 | sha | T5\cl1329_keyan11\direct_30e\terms_e.py | af10ae6407bad313c081497b67b47f1469a967a5cc3a09aa2aa5f4f1f70ad8ff
C8881 | sha | T5\cl1329_keyan11\direct_30e\records\terms_note_e.txt | 690b64494691d7e2387dbf5e84987b174a4db92f1f27bddbe2c5bb08f933236a
C8882 | sha | T5\cl1329_keyan11\direct_30e\terms_e2.py | 9b6e7aec53cbefe5a063fbdc7fb8feaffafcca9176a76466c4490a967ba8e6d6
C8883 | sha | T5\cl1329_keyan11\direct_30e\records\terms_e2.txt | d4758656f18dfead182bb09144c2e8fde81e349be61fab5fadeaaf02ad2596f1
C8885 | sha | T5\cl1329_keyan11\direct_30e\records\limits_e.txt | a6950ad956343c7d53fb5530d773e11cfac97bc47ab6bf5af298a6dc6cdeed45
C8886 | sha | T5\cl1329_keyan11\direct_30e\held_e.py | 9d798727f4dc16c6501fefd85cec9998055a49a13b01d4a230713ec80d8c0b47
C8887 | sha | T5\cl1329_keyan11\direct_30e\records\held_e.txt | 6f2ce1e015777e47531ed4e10809455971a063a873babededf09c64dd5830f01
C8888 | sha | T5\cl1329_keyan11\direct_30e\records\a04_held_e.tsv | b971cc7bb6c31a5b624cf103d04a63e6d5e0ee39003ed06aab9d4521f9c2f5ca
C8889 | sha | T5\cl1329_keyan11\direct_30e\calc_e.py | ad9d61f662468408e1a6f6f2d3ae57bfc4f1a466d281eba061d379ff55fbd3b6
C8890 | sha | T5\cl1329_keyan11\direct_30e\gate_r.py | 1518e0ca00807c1f7ada975240041ebece076de09ee8f80085eeb05cec7f5a89
C8891 | sha | T5\cl1329_keyan11\direct_30e\records\session_e.json | b2ad001d6db261e28ee3c08bcb0560c8205e38f9bcf69b5958bfe933d9e6ef3a
C8892 | sha | T5\cl1329_keyan11\direct_30e\records\calc_e.txt | a6a0cf1896f7b196a03f8ab68b04a15f5ce668097b8f05d2228d1a960c8d277d
C8893 | sha | T5\cl1329_keyan11\direct_30e\audit_e.py | df158a4fc594682e68c9ed3c8aaf6d63a91f25eb866cdac4a69388b44cd58129
C8894 | sha | T5\cl1329_keyan11\direct_30e\records\audit_e.txt | b5d9f0606019f2f17169635dd52861165fd5ca995bcdfd1c934b8dc0ac2be944
C8895 | sha | T5\cl1329_keyan11\direct_30e\records\premises_e.tsv | 54b5620f5f67d72be8b94b2599acf3ac398bcce844aac226613328e4cc946dae
C8903 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl243_core.py | 5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8
C8907 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl253_core.py | e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2
C8908 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl259_core.py | 1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68
C8909 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\analysis_core.py | 7f1d6e0349f81cf6af88cc50285bd141653e4ee1f1f3b572018a802ecba66267
C8911 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl240_core.py | 00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40
C8922 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\student28c.py | e4814ed48b685c015bcdf598c08e0b24fdaded62c9a659d0cc882d6ac23007ca
```
