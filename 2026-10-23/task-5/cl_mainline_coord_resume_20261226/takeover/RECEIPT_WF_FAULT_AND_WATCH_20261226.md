# Wayformer nuPlan 旧校准错误隔离核收与两条值守续记

Tier 2 - 若混用新旧副本，原校准算术错误可能让独立结果一并丢失。仅核收同一组本机候选与合成证据，原版本保留 [C03][C10][C20][C41][N01]。
Action: none
台北 2026-12-26 21:00。按工程委托及当前规范收件。未签发新的实验、数据读取或主机操作。补充分析，非登记终点 [C10][C11][C16][C17][C27][C41][N01]。

## 工程核收 [C10][C20][C21]

原岗先对派发和旁证、35 项绑定及清单 29 项，二者有重叠。计划和专项脚本摘要先于首跑。原会话记录中，报计划后才有命令，首次退出 0。原报告填时后摘要与相邻回执一致，文证 36 条、0 旗。原岗命令扫描覆盖 31 次调用，其范围和截点后的手工说明从原报告。未将扫描结论扩大到未审的解释器内部 [C01][C02][C07][C09][C10][C11][C14][C15][C20][C21][C22][N01]。

我独核副本、脚本和已存输出。逐件对 29 项清单，依原三文件与修订副本重建差异，对回交付的差异摘要。首轮 89 行中两行为批次标志，一行为收尾，逐条复核其余 86 条观察和预期。原手例的金额、主件、抽号及正常旧返回另按原输出比对，没有运行评分或再次执行手例 [C01][C02][C03][C04][C05][C06][C08][C12][C13][C84][C86][C89][C90][C92][C93]。

1. 接受当窗释放与依赖隔离。正常、故障两批的三颗各 62 窗，每批 180 组原抽号与上次记录一致。合成 06 首窗登记后注入算术错误，原错误类名和位置保留，随后 59 个有池窗不再挂入该颗失效的校准交接，原生两菜单继续。该颗 62 个校准值记缺，相关强制量和三颗合并记缺，没有把缺项写成零。主件、两个原生菜单及其保管输入、健康两颗的校准与强制量、原照搬与双向拆分七组摘要相同。遗留引用和抹除独立支的反例均被识别 [C01][C02][C04][C05][C06][C08][C12][C13][C16][C17][C20][C35]。
2. 接受指定的身份与权限检查。两批均先确认主件再交接。故障当窗与下一颗仍须交接的窗，抽号改动都被检出。独立赢家行键错位和二次进入也拒绝。权限与身份异常在观察器和错误处理处保留原类型，局部反例不能证明现场授权服务有效 [C01][C02][C04][C05][C08][C12][C13][C20]。

后续本机衔接应成组使用本单三份副本。旧版仅作来源和对照，不混装。此次只验证首个有池窗出错及所列反例。未取得全规模性能、其他出错时点、真实服务、私存回读或现场评分证据。未接研究输入、账本、保护件或标签。此项结案，不增加分析、永久留存、封存、删除、推送或实际评分授权 [C03][C04][C05][C06][C10][C16][C17][C20][C41][N01]。


## MTR 两路原岗续记 [C40][C43][C72][C73]

- WOMD。241 第 12710 号在台北 20:48:48 回报尚无封存项。第 12711 号在 20:57:56 回报 F 日志已封存，查看器仍要求看至 F_product。原 06 父子均在，未见本颗退出，开标签时刻仍为 20:32:27，重复请求为 0。两次行政查看退出 0、错误流空。原岗继续连续值守。取得 F_product 的行政凭据以前，不报主结果实封，不触发依此为前提的后续工作。本颗交接、验收及后两颗均未由此次查看放行 [C55][C56][C57][C58][C59][C60][C61][C62][C63][C64][C67][C70][C71][C72][C73][N01]。
- nuPlan。118 的 08 查因，00 至 07 片的逐片原退出 0 沿用前次记录。后两次原机观察为台北 20:36:16 和 20:56:30，后一件由原岗于 20:58:22 在本机接收。仍见 08 分片和接续进程，未见查因总退出或处置。观察退出不作作业结论。原岗只接同号后续自动回执，剩余自动观察次数未知。未补发探测，未启动开发集 06 或 07 的判定或评分 [C40][C42][C43][C44][C51][C52][C53][C54][C65][C66][N01]。

SUPERSEDED-OK check_womd06_admin_02.py 为第 12710 号既有交接核验，后一个程序只接第 12711 号，不能替换前一件 [C55][C60][C57][C62]。
SUPERSEDED-OK check_womd06_admin_02.txt 第 12710 号的原核验记录，后续记录对应另一编号 [C56][C61]。
SUPERSEDED-OK wire_look540.sh_0002.txt 仅核第 12710 号，后续原编号不替代本次 [C57][C59]。
SUPERSEDED-OK wire_look540.sh_0003.txt 仅核第 12711 号，后续原编号不替代本次 [C62][C64]。

```claims
C01 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\ACCEPTANCE_FAULT.md | a2fce9dcedfff5e45687f1a2de1bdd9d81ef51a09d71c62b122ceeec4f826302
C02 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\fault_case.py | d07331fbf5edfd9ec11cc32f09e4910e3c1892efefc76861f0ac42a3fcca3698
C03 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\repair.diff | bac221e0fa5611b7fc3d5ab756ad73a6a062c0c10f5e8f32fddd1556f4f5df2d
C04 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\three_join.py | 089b33085ed84eb9187c08123c4d50d6f55fb2b828b1b3539a3c1599d549dbea
C05 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\join_pc.py | 3b8c06247ea918a4b2a39b55e54b4b22c2739f0912bd53708180c83e2c805f38
C06 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\final_join.py | f31412bae9f29530de54e846519559d107ea9637afdbb7de1535f0edb012083e
C07 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\records\sources.txt | ab21167f248d8598d1addd80dce562618a40ec3084af1c929f71803c541fb909
C08 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\records\fault_first.txt | dff7bf358281a8edca3340608722c0027f30ecc9e05e65b5e142244f42203848
C09 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\prepare_fault.py | 3193b957aba4b975ec0f5dc8b07913098991b9b001cdaba3d00af49977789b21
C10 | sha | T5\cl_mainline_coord_resume_20261226\takeover\WF_JOIN_PC_ACCEPT_AND_REPAIR_20261226_r2.md | 84fa08d62bbd5129d100ff14c627c67cf69ed7ae63c4df6287a1dcd91915538d
C11 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_WF_JOIN_PC_ACCEPT_AND_REPAIR_20261226_r2.txt | 01361794c4091fdc98049e99c3a4096ea48911ad608a8903a382f9bdcf1a93a8
C12 | sha | T5\cl_mainline_coord_resume_20261226\takeover\audit_wf_fault26.py | eeabc07e2fc20dfdbb4fa1edf1b06b43e8f5e558e615872cb67d4de57b451758
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_wf_fault26.txt | 100c8d99d89434fdf0ccef7cf2943950df900f9ffa68cca7a51ede6cd99fb637
C14 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\records\scan_fault.txt | 023d664b2bce2743aba2a54335412f00dc932d9b117da417224626df56f129b9
C15 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\scan_fault.py | f207a2525d5738e7110bcc1b6efa16f3e0f09c62d17e444da7ff1486f0ebe258
C16 | sha | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_FINAL_ADDENDUM_v1.md | 873548c3064853986f7ad090ef6ecaa755053e2717e31693e1f36aff376e002a
C17 | sha | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_CALIBRATION_COSINE_v1.md | e4a3204dc89338b5938cb5f4253dca81e7bcecba11626a1486dcdaeec301cf10
C20 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\REPORT_WF_JOIN_FAULT_PC_20261226.md | 73511e8b9419e4df0768e19c16d3719cc3914e27c9cf7c2975299d928bd4316c
C21 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\CLAIMS_REPORT_WF_JOIN_FAULT_PC_20261226.txt | 0d6db755a942daf58aa860788879fd3dcb9539616728f71b636f6e07cc76198e
C22 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\records\gate.txt | b7a9b33ef441d2e53aa050f7b7505881ef8f288009b9e0004ef3507cb6db2660
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C35 | sha | T5\cl1330_keyan10\wf\approval22\calibration_pc01\flow.py | d7365fccccea4d741cf5b2819d4c31854a0ab9ca359eae989fc3ec3028e00cee
C40 | sha | T5\cl1332_mtr_nuplan_118\return08_20261226_pc01\HANDOFF_MTR_NUPLAN08_CAUSE_20261226.md | b664ec60cf682320722fd49fee68020255d9ec41034d0c0b510085bb7c1eb004
C41 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C42 | sha | T5\cl1332_mtr_nuplan_118\return08_20261226_pc01\CLAIMS_HANDOFF_MTR_NUPLAN08_CAUSE_20261226.txt | 2f90adb567304bfaafd210348ea8be3ed4a495eedde445e1a6eb449cc2e4898e
C43 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_NUPLAN_RETURN_20261226.md | 52355b782980b20b9d2a27c150b5396b95d9095969d54483c7db7cd7f1ef44d8
C44 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_NUPLAN_RETURN_20261226.txt | cc4eef50ff09c5ea19ab612325580eeef4bc047988aee7518cd32df4517a48ca
C51 | sha | T5\cl1332_mtr_nuplan_118\return08_20261226_pc02\increment08.py | 9a7392e3aff7a11abf4a1402123b13cd71a9bdfd972ec36e1818ee5c1a73c3d9
C52 | sha | T5\cl1332_mtr_nuplan_118\return08_20261226_pc02\SCOPE_INCREMENT08.md | 8e5f5dd0d41ea640dc94e6a15f8171e832337ee24a294b9edfd66c6ec256aea1
C53 | sha | T5\cl1332_mtr_nuplan_118\return08_20261226_pc02\records\after_26201552.txt | 6e32d3b915622e299a1eaa8eabfa32e297328b4b1e291c1ac0639ee0a99c18cc
C54 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_after08_w26203606.txt | e81ee12c649dff0a851d458b8d8df619c28eec11a79f7f636a00d6e2dbfed955
C55 | sha | T5\cl_mainline_coord_resume_20261226\takeover\check_womd06_admin_02.py | 3341bee3f0cd8e2fc8759a1f41b4ef95945c5957e77aa1455542f8a1d126bec0
C56 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\check_womd06_admin_02.txt | 8867733f369acad1c46de743a7f536b7ca92f6095366cca063855a94fd67b5ab
C57 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12710_10.4.42.241\meta.json | 9996a33271bc7459e7925399db604cc8aa130bc75dff5dbaa46a81e857c88d9a
C58 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12710_10.4.42.241\stdout.txt | 58fef5530d9fdfa1cb2357226980248bdbe403bbc370bfa394f523aa16d0752f
C59 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\records\wire_look540.sh_0002.txt | 4be0512e3a1f70738cbd3926c72f81d336b0797aac8bbeaa4a6b5a666f1e58b0
C60 | sha | T5\cl_mainline_coord_resume_20261226\takeover\check_womd06_admin_03.py | 0a81caee3ccdaae7765fda7f406202478c4fa0f37d659ac6df2a0eb216e46c60
C61 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\check_womd06_admin_03.txt | 80ddd0eebdb78c5750fa817ac04fb8b362910396d44f5001e0aadf5d7fc834e2
C62 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12711_10.4.42.241\meta.json | 58d6ee10e8902882479e0c91ffbb2575a4d2959d2e3597895992fa4f959c5d91
C63 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12711_10.4.42.241\stdout.txt | 3819dc3c827ad7038790397f539ceea92c6e336d8bd4314b29343146afb66a8e
C64 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\records\wire_look540.sh_0003.txt | 66c7bab76222b86787508d0d19d7c59ade18d5fe05168fa84a8763c57ae85ca8
C65 | sha | T5\cl1332_mtr_nuplan_118\return08_20261226_pc02\records\after_26203606.txt | 5cc31696d3aa70cb952505021a0a99c0d180800d098c5702379efb19bbcf0fc4
C66 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_after08_w26205620.txt | 254debcedfb5ade56dcc3a5f4437608e4e2122c156f72839f2f66d1b8817447d
C67 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\watch\look41.py | 3f10cc3920c6a44b0ecee43ec3f4d73b1045ae4f52e31da0a6a37efb4c48d4f1
C70 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\look540.sh | cca534bc02ba327e586475541b387c9d857443c1be0666fc1ed5b073ace676bd
C71 | sha | T5\cl_mainline_owner_mtr_womd_20261226\OWNER_RULING_MTR_WOMD_20261226_1421.md | c5caedf78d3e2904652a3628f27b8c6345491725d2b07675220ef6374dc6b1f3
C72 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md | bf9ab52f0fef2209c4a9a4e9c33dc3f8367431f8c88d2a1d430e4d40b146a952
C73 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_WOMD_SINGLE06_20261226_r2.md | fbed8c453aa7704d7d8204250d61e199d454aa90b2d14fbcafd1e60e0a632f76
C84 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\pins.tsv | 17790a126b6b19c1130f5c9a1063cf40268b504858b10f87f9b1d06829355019
C86 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\three_join.py | 4b69b0cfbbcc6bb1247853e83fbe1ff589d9f7ecc30571c47cb06bc8817741f0
C89 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\final_join.py | e2f2310e9eda70d1fed791adba352b3d8a554ad7d7b7ff2ad62ea2454f6cc18f
C90 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\join_pc.py | a44187c54d678792514b9aa8e7c8dc1feba4e94e70b849764474b0e0c04d8554
C92 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\synthetic_join.py | 64ab709c68b3cb16c8658136149299813bfbe2008c8a006c9b6771f01bd1bd21
C93 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\records\synthetic.txt | ae9c672decbe376753c8dee54b6f743001add2a1378766493efc5ef0f95ee219
N01 | nocode | 统筹限定本机合成核收范围、原会话顺序和后续分工，未增加现场或科学权限。
```
