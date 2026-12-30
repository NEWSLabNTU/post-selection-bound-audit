# 118 开发 08 槽序无标签查因　新物理批两支并行令 [C13][C3083][C3086]

Tier 2 - 只在原样本做两支，原阈值与停点不变 [C3170][C3171][C2461][C2462]。
Action: release run118.py
台北 2026-12-28 01:46。原 118 岗按第 07 版、核对纪律 v4 和本人第 6、7 项答复。批准两笔各一次，核第 0 步、身份、未用、无撤回、无同件在途后即并行，分柄前台值守 [C3170][C3172][C13][C27][C1800][C2590][C2591][C2592][C3083][C3086][C3087]。单项异常原号停报不补发，共用异常停相关未发项，已有作业不打断 [C3170][C3173][C1800]。

1. T5 下 python -IB -X utf8 加 [C2042] 原绝对路径、对应请求绝对路径、收件名和 --timeout 28800。精度 [C3221] 对 dev08_cause28_r2_D01.txt，几何 [C3222] 对 dev08_cause28_r2_G01.txt。经 [C2043][C2048] 原口，首句 nvidia-smi。各占独立新目录 [C3170][C3171][C3166][C3167][C3168]。
2. 仅 08、100 窗、每窗 32 动作、四种次序，原无标签开发输入、权重、顺序表、证书检查配置及程序依赖 [C3171][C3170][C3166][C3221][C3222]。正式索引只核 HEADER 的代码身份，精度另核原 B01 的 SUMMARY 和 DETAIL。按请求写专属目录并核回，沿原缓存。禁读标签、账本分片或其他颗，不签过线、拷账、评分、留出或其他实验 [C3170][C3171][C2457][C2461][C2462][C2463][C2489][C2620][C2905][C2906][C3076][C3077][C3083][C3221][C3222][C3166]。
3. GPU1 01:36:42 既往样本可用 23670 MiB，主存 117921054720 字节。D01 三工 10752 MiB 和 48 GiB，G01 四工 4608 MiB 和 12 GiB。两卷各按请求 40000000000 与 500000000000 字节底线。实发前合计 15360 MiB、60 GiB 加其他未体现承诺，已占不重扣，无空卡门。两支够即同启，只够一支就先发能容纳者。统筹未另派同卡任务。脚本额外量零不替代统筹实核，按各请求内两次实测，不另开口 [C3170][C3172][C2191][C2192][C3163][C3221][C3222][C3166][C3168]。
4. 验收计划 S08.KEY 按 A 至 D 核原键、层、64 查询、有效数和控制 [C3171][C3170][C2461][C2462][C2920][C2922][C3166][C3168]。S08.FREE 按 F 核资源和前提 [C3172][C3170][C3166][C3163]。S08.EXIT 按 E 核各工、进程、分支、SSH 与本机真退和出处。D1 至 D4 未过而退出 3 仍停报，工程异常单列。几何核退即交干预绑定稿，不等精度。合判再等三份同序表。本令不含干预和合判，不改 P01 或 B01 结论 [C3173][C3170][C1800][C2461][C2462][C3083][C3086][C3221][C3222][C3166][C3168]。

SUPERSEDED-OK run118.py 原口与参数 [C2042]。
SUPERSEDED-OK transport.py 限包装器第 42 行所调函数 [C2042][C2043]。

前批两笔在启动模型之前因版本模块与函数重名退出 1，原号及原证停止保留 [C3196][C3197][C3180][C3181][C3173]。本次是新物理批 DEV08_CAUSE28_R2，逻辑方法键不变。新请求只改第 8、24、141 行，版本模块取别名及新批根。两支完整外层替身与两个版本故障均核回，独核科学包逐字相同，旧号不发 [C3171][C3172][C3173][C3198][C3199][C3221][C3222][C3223][C3224][C3225][C3226][C3227][C3228]。

```access
READ | pc | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py
READ | pc | T5\cl820_labdrive_loader\exec\transport.py
READ | pc | T5\cl776_server118_survey\exec\records\known_hosts_118_ed25519
READ | pc | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\b01_diagnostic_1228_r2\REQ_D01.sh
READ | pc | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\b01_diagnostic_1228_r2\REQ_G01.sh
READ | pc | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\b01_diagnostic_1228\PLAN_CHECK28.txt
READ | pc | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\b01_diagnostic_1228\check28.py
READ | pc | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\b01_diagnostic_1228\records\check28.txt
READ | pc | T5\cl_mainline_coord_resume_20261226\takeover\
READ | pc | T5\cl1332_mtr_nuplan_118
WRITE | pc | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\b01_diagnostic_1228_r2
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_cause28_r2_D01.txt
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_cause28_r2_G01.txt
RUN | pc | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py
RUN | 118 | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\b01_diagnostic_1228_r2\REQ_D01.sh
RUN | 118 | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\b01_diagnostic_1228_r2\REQ_G01.sh
RUN | 118 | T5\cl1332_mtr_nuplan_118\exec\score_gates\gate_evidence_mtr.py
RUN | 118 | T5\cl1332_mtr_nuplan_118\exec\s08_seed\tools\ledger_4090_s08_pc.py
RUN | 118 | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\formal_model_118.py
READ | 118 | /home/thsxw/mtr_eval_118_20261212
READ | 118 | /home/thsxw/labdrive_home/mtr_formal/nuplan
READ | 118 | /home/thsxw/cl820/cl823/venv
READ | 118 | /home/thsxw/mtr_formal_118/smoke_v1/entry
READ | 118 | /home/thsxw/cl820/cl823/src
READ | 118 | /home/thsxw/labdrive_home/mtr_formal/nuplan/20261008
NOWRITE | 118 | /home/thsxw/mtr_eval_118_20261212 # REQ_D01.sh:110-114,131-156,220-282 [C3221] REQ_G01.sh:110-114,131-156,220-282 [C3222] 根自身不写，写入目录单列
NOWRITE | 118 | /home/thsxw/labdrive_home/mtr_formal/nuplan # REQ_D01.sh:110-114,131-156,220-282 [C3221] REQ_G01.sh:110-114,131-156,220-282 [C3222] 根自身不写，写入目录单列
NOWRITE | 118 | /home/thsxw/cl820/cl823/venv/bin/python # REQ_D01.sh:110-114,131-156,220-282 [C3221] REQ_G01.sh:110-114,131-156,220-282 [C3222] 根自身不写，写入目录单列
WRITE | 118 | /home/thsxw/mtr_eval_118_20261212/cache
WRITE | 118 | /home/thsxw/mtr_eval_118_20261212/tmp
WRITE | 118 | /home/thsxw/mtr_eval_118_20261212/home
WRITE | 118 | /home/thsxw/mtr_eval_118_20261212/prod_r1/DEV08_CAUSE28_R2_D01
WRITE | 118 | /home/thsxw/mtr_eval_118_20261212/prod_r1/DEV08_CAUSE28_R2_G01
```

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C2042 | exec | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py | 93539e52c6ca30c27ad929c420a6a795622567e7ae5ccc0c633a513a4d710bf6
C2043 | exec | T5\cl820_labdrive_loader\exec\transport.py | 4edd621460af459f5a0dbcfcf5eb1165a157e349ba0de125947b57847c1ebab3
C2048 | sha | T5\cl776_server118_survey\exec\records\known_hosts_118_ed25519 | af585a1cdaf3b98cfc8cd2eba35fdcb27fd9161725763d5a09834f2ec3426ddb
C2191 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_vram27.json | 347c01cb5b278549abc4bcb532bde2b871c06510007b59b7269a71d7e97d10bd
C2192 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESOURCE_RULE_VRAM_20261227.md | e87c9f384685e6c5726134c8d26045d51f2b19fb915a09e065db61658762c620
C2457 | exec | T5\cl1332_mtr_nuplan_118\exec\score_gates\gate_evidence_mtr.py | 15bb4751249b4d96fe25b3f5af456c051d34a7426dca7f69095738617c6a76c5
C2461 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\ACCEPTANCE_PLAN_B10_CAUSE.md | 8b57812aff49ed1850e4bbde1c179a37f431f22d36a11d164a18a002f2b0f693
C2462 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\ACCEPTANCE_PLAN_NEIGHBOURS.md | 9158ee71e1fb35dd4e1e4d05b5105a2990115c1f04ccca5aa94cf259fa4ce8f5
C2463 | exec | T5\cl1332_mtr_nuplan_118\exec\s08_seed\tools\ledger_4090_s08_pc.py | 468216c043774647131e5649a8ef7d4acb0589f70ba28b9c4a151ab43b3d0262
C2489 | exec | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\formal_model_118.py | 643911881d12fe6d7840a05fc8044d4d9af6f3f42edd86802ddf1d3910093192
C2590 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_parallel_28.json | 2e208ffcf8f65196a45d7a7832e3b26381d80f1d3c177211d206af46c14817de
C2591 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESOURCE_RULE_PARALLEL_20261228.md | ba82b6c0aad7df623d8841e12e8d67a73e10cbb216be64f46c9d9b9d3a294d9d
C2592 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESOURCE_RULE_PARALLEL_20261228.txt | 643c8334b5d154ee0d7119ef7486e0d4906e22a29717fb9c5217ffd4c573a7a3
C2620 | sha | T5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\b01_defer_receipt.py | 61c86732aa1d207d813c3bd7ae0447b6e31f0a7341dd7438d6c65c68c26e80e4
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C2905 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\REPORT_DEV08_T01_P01_B01.md | 0d472cadb16c6b195a08279cee89c69f36c10639fac89d081a0edef4596ca1c7
C2906 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\CLAIMS_REPORT_DEV08_T01_P01_B01.txt | 69e071492be7fd4d20d947fa40308e88e98ef84ea58d4c9a5b381ceb935a3b3d
C2920 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\b10_float64.py | c32d74dd9bb8e8345aa6e72924cf57e20fc538abe17a56cba67d343a4df410f7
C2922 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\neighbours.py | da9295aa6adfae1676617d8155f4729b77f392a1c32783240d7dd092d4ebd1a4
C3076 | sha | T5\cl1332_mtr_nuplan_118\pc_b01_scope_1228\scope02\REPORT_B01_SCOPE_02.md | 936b5a0db9244843970ca23f538025a00708f5cddefe53200373fa370faaf08e
C3077 | sha | T5\cl1332_mtr_nuplan_118\pc_b01_scope_1228\scope02\CLAIMS_REPORT_B01_SCOPE_02.txt | c234e11355160449af81f20caaca0cfe9390956ee4995eac9a42667fdee65ea3
C3083 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_08_B01_P01_28.json | 50b8d2bf94bd5314688fbff9758a6117454bb7475ee8b726add5dd2504846412
C3086 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PREP_APPROVED_08_DIAGNOSTIC_20261228.md | 74a1992d392d89beb27233d2e367ab4c5f4d812b6fb9669e0a36dabd0137b97b
C3087 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PREP_APPROVED_08_DIAGNOSTIC_20261228.txt | 50a338989fdc187cf0a2fd47a7ba816bafa916c550205a096cef31abdcb1836f
C3163 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_diag_118_env28.txt | a5bdf115bce50f35556d882a0d84f83011690467e108b66b8b4df6ab9f0eca52
C3166 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\b01_diagnostic_1228\PLAN_CHECK28.txt | 40db528a4ce8f0b6b2f66707580d5158b7f630ccfeada3f08a4a7297307260cf
C3167 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\b01_diagnostic_1228\check28.py | 24bf8444ec2a55a8d0a797d0726ea089df349fcfc69e4d8ed5acd10609cca4d1
C3168 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\b01_diagnostic_1228\records\check28.txt | 6f69bf28d7dcc664a361e07e7218e700b0b9cebdb84b9b09e683d06dd7f3535e
C3180 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_118_D01_G01_PARALLEL_20261228_r3.md | bcb66fdc917bcb298362ba9b10553614c3dd6a77d6d6d5602ceb56271856d4af
C3181 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_118_D01_G01_PARALLEL_20261228_r3.txt | 3fe6dc14d91c89ca2da05dea3039a0bb8caf2edd3eea2ad95c40a4d38ce40730
C3196 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_cause28_D01.txt | fa1335e06d9412205a04beabea3a03bcf94a31ae4c253700144f31931913f484
C3197 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_cause28_G01.txt | 8b6d5e1d429ab468fb2c8fd718a8112548c5ef79c4d8652d67453ae4ca37394d
C3198 | sha | T5\cl_mainline_coord_resume_20261226\takeover\NEW_ENV_BINDING_AND_SCAN_28_20261228.md | d1bd51e75ce30de224eee445ecf25a967c430f6616ecfb8d9d04ad5097be0667
C3199 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_NEW_ENV_BINDING_AND_SCAN_28_20261228.txt | aa98289aed5cbe03825ed79a3d0dd0f4965081cabead42b0f4d20c5eb1b07fc4
C3221 | exec | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\b01_diagnostic_1228_r2\REQ_D01.sh | 54f2deb796a0789bec0ffad36bf2fe24a2451f44c1f065b9dc409b87673144ec
C3222 | exec | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\b01_diagnostic_1228_r2\REQ_G01.sh | dab681f129007fd4b4e343245e88f9bf5e70e5eaee4987f299edee76acd9c086
C3223 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\b01_diagnostic_1228_r2\bindings_r2.diff | 088d120403e711baaabb3842553a54b89f99b0e1fb560de304862d67a69a6113
C3224 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\b01_diagnostic_1228_r2\PLAN_REBIND28_v2.txt | 3c728ec7ac93f0cc93da2df83feb145a44c3c16cbf9d9802c13e2bb8d060c0ab
C3225 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\b01_diagnostic_1228_r2\full_entry_r2.py | 97c00dae0e845d6124dc0e22aacabee31defa7e97384aaf357702e5e095ff793
C3226 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\b01_diagnostic_1228_r2\records\full_entry_r2.txt | 10e8575d2a470a679542a0e412d8dd8ccd60f7f4681b717a516a895854763d8b
C3227 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_proc08_r2_launch28_27.py | f68f7e63a061c30359470f036cf8bccc4da72f127901961b23cf4bdd56e141f8
C3228 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_proc08_r2_launch28_27.txt | 93c53d3f2d8b023f6628c6c1b2720735266435d08fe26ca6b803647a5866c3af
C3170 | line | T5\cl_mainline_coord_resume_20261226\takeover\PREP_APPROVED_08_DIAGNOSTIC_20261228.md | 8 | contains "精度和几何没有输入依赖"
C3171 | plan | S08.KEY
C3172 | plan | S08.FREE
C3173 | plan | S08.EXIT
```
