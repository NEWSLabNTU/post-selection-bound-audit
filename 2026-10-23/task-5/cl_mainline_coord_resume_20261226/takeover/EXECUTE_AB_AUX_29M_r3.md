# 29L　AutoBot 单格 A25 至 A27 实算 AUX29L-AB01 [C3800][C5801]
Tier 1 - 严格按本格已批范围处理旧记录，仅回管理状态 [C5801]。保留真值及评分停点 [C13][C3800][C5160][C5801]。
Action: run
台北 2026-12-29 12:36 [C5801]。统筹批准同一原统计保管岗科研（11）在台北 2026 年 12 月 29 日 13:05 前受理一次 [C5801]。仅低优先单线程 CPU，与两项 P12 原前台并行，不得干预其工作 [C5801]。按两技能 07 及纪律 v4 先核第零步、授权、填时原件与相邻回执、所有请求和依赖、权限仍有效、同号未占、无冲突和撤回 [C5801]。待统筹交接 241 受理口后才发，领取唯一编号后回报，不用第二套收件器 [C13][C27][C1800][C3800][C4038][C5160][C5161][C5539][C5614][C5615][C5801]。

1. 在 T5 原命令 python -IB -X utf8 cl436_womd_reader_implementation/s12/records/aux_29l_envelope/receive_ab_once.py AUX29L-AB01 00015020b3acb09f0a1227e2a737bbbc389ae704594c07c067e6709e6eb6727d 仅一次 [C5801]。仅 C5604 通过 C3895 对 10.4.42.241 按 --script 原样发 C5603，外限 3900 秒，工作进程限 3600 秒 [C5801]。首句只取设备帮助丢弃，禁卡 [C5801]。在原根核主机、身份、解释器、余量和本号未占，至少 16 GiB 可用内存和 10 GiB 盘，排他建本号专属目录，只落原封装和进程双流、退出、同域汇总和行政件，双文件读回 [C3895][C5603][C5604][C5600][C5601][C5602][C5605][C5606][C5607][C5608][C5610][C5612][C5613][C5801]。
2. 只按第 12762 号已收 28G 的 receipt.json 取本格 inputs 绑定，按第 12808 号本批 ND01 仅取 receipt.json 的 axis 排序置换和全轴摘要，在 241 原域校验共同窗轴 [C5801]。三颗各取 ab-arm、ab-q 和 ab-meta 九个原件各一次，核原主表门、原抽号及摘要、CSV 资格、原行、原折和整轴前后一致才归约 [C5801]。同一窗表取 H_top1，按原可换窗补 S 减 CG(F0) 对 H 的均值之比和同抽 95% 带 [C5801]。A26 无原同集证明即留缺，禁止补用身份表 [C5801]。 不读标签、混存、轨迹、其他身份表、速度、审计正文或其他模型，不拟合，不另开流，不调用旧总入口，无 A24 权限 [C3800][C5100][C5160][C5262][C5455][C5514][C5517][C5307][C5322][C5411][C5415][C5600][C5607][C5609][C5611][C5613][C5801]。
3. 仅原有保护级汇总，原域外只收固定成功行、编号与审计管理回执，禁传研究值、身份、逐窗和受限指纹 [C5801]。核真实退出零、空错、请求原件、回执和来源，按原要求交行政记录、前提及命令扫描 [C5801]。不明保全原号及首次证据，停报、不重发、不补读，不扩大到根内其他文件 [C13][C1800][C5614][C5600][C5601][C5602][C5605][C5606][C5607][C5608][C5610][C5612][C5613][C5801]。
SUPERSEDED-OK ssh_log.py 原 241 日志通道与本次收件器的绑定相同，绑定摘要和编号必须沿用本件，cl447 专项不适用 [C5801]。两处根名只在本地命令检查字符串中，写仅在本机审计目录 [C3895][C5455][C5505][C5517][C5801]。
SUPERSEDED-OK EXECUTE_AB_AUX_29M.md 首稿遗漏原通道版本依据，保留首拒，原执行物未改 [C5618][C5619][C5801]。
SUPERSEDED-OK EXECUTE_AB_AUX_29M_r2.md 二稿仅第 2 行首句未贴计划引用，补引后本稿生效，原拒件保留 [C5620][C5621][C5801]。
```access
READ | pc | /home/thsxw/cl131/
NOWRITE | pc | /home/thsxw/cl131/  # [C3895] ssh_log.py:12,36-58 literals only [C5802]
READ | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
NOWRITE | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/  # [C3895] ssh_log.py:12,36-58 literals only [C5802]
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
READ | 241 | /proc/meminfo
READ | 241 | /home/thsxw/cl1329_b2_01
READ | 241 | /home/thsxw/cl1329_b2_01/item28g01
READ | 241 | /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed
READ | 241 | /home/thsxw/cl1329_b2_01/AUX29L-ND01
RUN | 241 | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\request_ab_once.sh
RUN | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
WRITE | pc | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\records
RUN | pc | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\receive_ab_once.py
WRITE | 241 | /home/thsxw/cl1329_b2_01/AUX29L-AB01
NOWRITE | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python  # [C5603] lines 1-23,43-56, writes to new private child only [C5802]
NOWRITE | 241 | /proc/meminfo  # [C5603] lines 1-23,43-56, writes to new private child only [C5802]
NOWRITE | 241 | /home/thsxw/cl1329_b2_01  # [C5603] lines 1-23,43-56, writes to new private child only [C5802]
NOWRITE | 241 | /home/thsxw/cl1329_b2_01/item28g01  # [C5603] lines 1-23,43-56, writes to new private child only [C5802]
NOWRITE | 241 | /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed  # [C5603] lines 1-23,43-56, writes to new private child only [C5802]
NOWRITE | 241 | /home/thsxw/cl1329_b2_01/AUX29L-ND01  # [C5603] original axis only [C5802]
```

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_main_29.json | 6385031bacec1b8a57184a80a35c35d97a4648e54133567a4d48833d3f4e6c20
C3895 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C5100 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_SEPARATE_CELLS_29C.md | 017b2aa7378f5f0517b34a5918799eba59b5c274cbab0d2a78544041557340f0
C5160 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_AUX_PARALLEL_29L.md | 4c9fe8cf9fa5fb2584e53668eb9e236887da3719c91a0ebcc02d11ffb9237f41
C5161 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_AUX_PARALLEL_29L.txt | e40b14edeea9eac7f7de41138c58d6ef7e41a8c819a476aaa501ce653371bf76
C5262 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_WOMD_THREE_28G_COMPLETE_r3.md | f61d355c40e1d18748d990cc66eb88c87149a90d73cdd7435490aff1c733d4ec
C5307 | sha | T5\cl436_womd_reader_implementation\s12\records\aux_29l\autobot_projection_29l.py | 2f72545e64663eeb69f93cd0dd532649835b7266d2ccf6fa6cc3416862384853
C5322 | sha | T5\cl1329_keyan11\aux_29l\request_ab29l.py | 194efd0c9f8c2554965f050ef23a3fa7b855c278a5b39b83064fbee99382a597
C5411 | sha | T5\cl1329_keyan11\aux_29l_site\axis_nd.py | 3508efe3b18b1c30384c01a2570ffc3524cddb5a6d237052afe4a1461dc8cac4
C5415 | sha | T5\cl1329_keyan11\aux_29l_site\old_draw.py | 019c2de0b15346aac955d8850ade533d8d8c44fb93b6f2c3577f4485adca927f
C5455 | sha | T5\cl_mainline_coord_resume_20261226\takeover\EXECUTE_NDP_A25_A27_29L_r5.md | 3135757a1a085c55cac9e0648fe4323d72f668ca224db0af8980ee9cf70d7a51
C5505 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12808_10.4.42.241\meta.json | 08f9c21dc755995dd6cbb53a21648eda599eebd54f2b51c013958a189436c6a9
C5514 | sha | T5\cl1329_keyan11\aux_29l_site\records\HANDOFF_ND01.md | 1f8107ecc3b963399d1abdc319ce4eb4d8e6db0e67a46c28e186e357b443e96d
C5517 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\check_ND_29L.txt | 3dca6548693a383616660e2799b7b62a6fa5e9d13f217bbff46e2a5ebb628a7c
C5539 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\P12_scope_29K_09.txt | 121df5c6b8adecf42066a428153e80550ae30d1319db6982c245271ed685ac4c
C5600 | sha | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\HANDOFF_AB_29L_ENVELOPE_r2.md | 4c46f3c1e1e026d26ae386652d1511ca6f26827fa1c227d656ae547de5dbc720
C5601 | sha | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\CLAIMS_HANDOFF_AB_29L_ENVELOPE_r2.txt | 6d70e95d3b7e798f0ec767f5fc5b0b0e48e0cc3b98ca099fa4c33da0bff54cad
C5602 | sha | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\PACKAGE_AB.json | 42b6ba0b2ef48125eed759a60d7e72d543a4d862348837f270ddd95fb84040e7
C5603 | exec | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\request_ab_once.sh | 00015020b3acb09f0a1227e2a737bbbc389ae704594c07c067e6709e6eb6727d
C5604 | exec | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\receive_ab_once.py | cdcaa64e11fee14a03a446af2f2ab6243496a230e1b67bdf61cf1be0e55791e0
C5605 | sha | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\records\envelope_e.stdout.txt | a8d1e17133a0f7186db1dcb140c6dd618f518e5caffa54e00f3f443034e15d6e
C5606 | sha | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\records\command_scope_ab.txt | 399e7b8024599604f7b67284ce2c898ccf256124b1a466d1723fead9a0ed5e71
C5607 | sha | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\site_ab.py | 22e603e4e037ad7ee98e054d83aaa9bd96abce74a4f86d695a3da1e8cd006f50
C5608 | sha | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\assemble_ab.py | b239016bd7a7eb012eaafa61dac98a41dc25f0092c61d7e7258a9b50ec48a4fb
C5609 | sha | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\records\draw.stdout.txt | 58751b47bb645da99bec6a655dcb70da5ef3ccfc702c5607628494ad32a31460
C5610 | sha | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\check_envelope_ab.py | 186822d0b2ac6b10f04f3be007bd2155e5cc1305156d43100a0c6963cbbc2235
C5611 | sha | T5\cl436_womd_reader_implementation\s12\records\aux_29l\remaining\bridge_ab29l.py | d2fc05134905bbe498e3085dd8f3040d41c380be3956012a76ad52935d500367
C5612 | sha | T5\cl_mainline_coord_resume_20261226\takeover\check_ab_envelope_29m.py | 329faca8aaedfdf7ccb7fcacee0de879dc4f506c7042c9674ef2012e8f2b8761
C5613 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\check_ab_envelope_29m.txt | 63fc1619d39a2db4bc9bb9a43b56d38c1dfe10d261ea37248ae35b65801fe5cf
C5614 | sha | T5\cl1329_keyan11\aux_29l_site\HANDOFF_ABWF_PC.md | 4756c002116eb82f8555badebd0445c54e085ce5ce051144ce57308aa3dabf31
C5615 | sha | T5\cl1329_keyan11\aux_29l_site\CLAIMS_HANDOFF_ABWF_PC.txt | dc674669c8a0a8ee3121be449abd162ce67d9e24131e617de22611e3a8e9c7ff
C5618 | sha | T5\cl_mainline_coord_resume_20261226\takeover\EXECUTE_AB_AUX_29M.md | d20901d40cb7d842993f2dca1bc05b04b91e67981618e6020efdcc1dae2c6fb9
C5619 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\refusal_ab_envelope_29m.txt | 15d7305f6375a638746f288e75c67633e0a6f264dcab5b303ffd320e9dcfd1ce
C5620 | sha | T5\cl_mainline_coord_resume_20261226\takeover\EXECUTE_AB_AUX_29M_r2.md | 2c31f14114274b61135a6abc1431ed0896d44d9e38a6a976c3a02aba04b5417f
C5621 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_EXECUTE_AB_AUX_29M_r2.txt | 66000f37dba02a8d016b41551729eaabe7043b38e8afbc616f14f5c1fdfd1f0f
C5801 | plan | AB29L.P1-P3
C5802 | plan | AB29L.P3-private-only
```
