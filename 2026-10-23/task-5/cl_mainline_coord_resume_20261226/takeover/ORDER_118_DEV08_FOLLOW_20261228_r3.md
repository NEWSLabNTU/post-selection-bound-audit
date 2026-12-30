# 118 开发集 08 无标签后续顺序执行单 [C13][C2400][C2402]

Tier 2 - 跨账或跨颗错配会使结论失效。各笔原岗单发，保全未过项及原账。统筹代批工程、验收与排期 [C13][C1800]。
Action: release run118.py
台北 2026-12-28 00:03。按研究规范第 07 版、核对纪律 v4。CL829 原岗接本单。沿本次本人同意的两项中开发集 08 剩余无标签范围。I01 仍按首单，不重发、不中断。以下是独立三笔的条件交班，尚未核到首单终态时不得据此发站。不含正式生产、开发集评分、留出、标签、任何科学例外、补实验、拷账到 241、封存、删除、签署或推送 [C13][C27][C1800][C2400][C2401][C2402][C2403][C2408][C2420][C2421][C2566][C2567]。

## 受理和时段 [C2042][C2043][C2048][C2566]

首稿文证第 9、21 行两句引用不清而退回。第二稿把已退旧稿列为执行依据也被拒，留存旧稿与两次退件，改引退件记录。本版附上首组及停报的具体判据，不改程序、顺序、限额或验收要求 [C2569][C2572][C1800][C2429][C2566]。

原岗按第 0 步独核本件及旁证、原答、请求和来源。首单须核原请求、共用输入凭据、两份索引及支持、动作重建与拒例、完全并列清点、同号完成摘要、原口与包装器真退均合原首单第 3 项及验收表第 7、8 行，先报统筹并留原证 [C2429][C2539][C2566]。受理条件齐全且无冲突后自当前原岗时段顺序接 T01、P01、B01，每笔核毕即报，按本件接续，无需另等重复派令。每笔前核未占、无撤回、无同项或冲突在途和原资源权限，上一笔须已真退、原岗已逐项验回。保留本机原合流和各笔实发、退出、前提及扫描记录。遇异常按末段停报 [C13][C1800][C2429][C2430][C2538][C2539][C2541][C2542][C2543][C2544][C2559][C2560][C2566][C2567]。

从 T5 用 python -IB -X utf8 加 [C2042] 绝对路径。下列各行依次给请求原绝对路径所指、原口记录名、超时参数，按原程序 [C2043][C2048] 和既定主机身份执行一次。逐笔前台值守到真实退出，禁止并发、合发、补发及另起探测。原岗受托读取这三份治理日志及本号 I01 原口记录以核对，不接别的作业 [C2042][C2538][C2566]。

- T01 用 [C2546]、dev08_118_T01.txt、--timeout 14400 [C2530][C2459]。
- P01 用 [C2548]、dev08_118_P01.txt、--timeout 28800 [C2531][C2449]。
- B01 用 [C2547]、dev08_118_B01.txt、--timeout 28800 [C2432][C2457][C2458]。

每笔依原脚本先核两卷可用 40000000000 及 500000000000 字节。同一时点 GPU1 实余够用即可共享，T01 两工需 4608 MiB，B01 八工需 9216 MiB，各按本笔核。禁止加空卡、零利用率或另一卡空余条件。P01 九工只用 CPU。沿本号原程序的检查读取已批准的无标签账本、输入、同颗末轮权重、配置、名单、程序和依赖，按各分支实需，不扩大至其他文件。原账不写，新增限各自新目录、原脚本本任务缓存及临时目录。只回原脚本行政字段与核对计数，逐行明细不离站 [C2191][C2192][C2193][C2432][C2439][C2449][C2463][C2464][C2465][C2489][C2530][C2532][C2533][C2538][C2550][C2552][C2553][C2554][C2555][C2556][C2557]。

## 逐笔验收与停点 [C1800][C2429][C2431][C2538]

每笔核原脚本、设备身份和用量条件、种子及检查点、父件与两索引。第 255 至 294 行在站端先核 I01 字段，回报后须再把所报父摘要、两索引逐一比对首单 PC 原证，不以字段正确替代。正常须核阶段各步、COMPLETE、END_08、SSH_EXIT 和包装退出，逐层保留时刻与摘要。未知、超时、错配、缺件、其他未列异常、权限或身份有疑立即停报，保全原号及已写件，不得重发、换号、重开或挪用其他许可 [C1800][C2429][C2042][C2538][C2546][C2547][C2548][C2566]。

1. T01 沿原 T3 和原输入重跑检查。核未满槽原输入 959、单槽删除 3100、重跑覆盖和零变化、阳性对照有变化及两工实退。三种填充逐组按原规则列输入、实比、跳过、非有限和变化。非有限、重跑不一致、对照失效、支持不符或非零退出停。invariant 与 sensitive_to_padding 依原表如实分报，敏感保留，不改写为不变 [C2431][C2459][C2538][C2539][C2546]。
2. P01 按两个独立索引及既有无标签分片，按原入口格式补齐差异文件和回执，逐窗核身份和动作顺序。只补缺失格式，不重开旧全量查因流程。核 2563170 动作、首选变化 6 项与原报告相符，按全模式坐标差核原状态，不能拿首选轨迹的最大差代替。两线按原判法，原证所示超线必须保留 hold。此处是把已知超线写入回执，格式核对无误、正常退出且与原证相符时，独立的 B01 仍按本单办，不解除装批停点 [C2403][C2408][C2429][C2447][C2449][C2453][C2454][C2538][C2548][C2556]。
3. B01 原四次序、100 窗、3200 动作、12800 组，核原证书账基线差异为零、八工均正常、支持齐、有效比较、阳性对照有效。分别核阈值与首选变化。原第 269 至 284 行的返回码 3 不独证超线原因。按原字段分列 over_line、fail 与其他异常，保留首次原证、先停报，不另开查因或改判。只有原 RANK 和 B10 的全部判据满足，才随本笔由原脚本生成及核对两份绑定的无标签回执。此处回执不改变 P01 或任何既有停点，不能用作评分放行 [C2429][C2457][C2458][C2538][C2547][C2557]。

SUPERSEDED-OK run118.py 原口和原参数 [C2042]。
SUPERSEDED-OK transport.py 限包装器第 42 行所调函数 [C2042][C2043]。

```access
READ | pc | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py
READ | pc | T5\cl820_labdrive_loader\exec\transport.py
READ | pc | T5\cl776_server118_survey\exec\records\known_hosts_118_ed25519
READ | pc | T5\cl_mainline_coord_resume_20261226\takeover\
READ | pc | T5\cl1332_mtr_nuplan_118
READ | pc | T5\cl829_mtr_formal_training_entry\exec
WRITE | pc | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\
WRITE | pc | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_118_T01.txt
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_118_P01.txt
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_118_B01.txt
RUN | pc | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py
RUN | 118 | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\requests\DEV08_T01.sh
RUN | 118 | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\requests\DEV08_P01.sh
RUN | 118 | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\requests\DEV08_B01.sh
RUN | 118 | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\gate08.py
RUN | 118 | T5\cl1332_mtr_nuplan_118\exec\score_gates\t3_mtr.py
RUN | 118 | T5\cl1332_mtr_nuplan_118\exec\score_gates\gate_evidence_mtr.py
RUN | 118 | T5\cl1332_mtr_nuplan_118\exec\score_gates\make_receipts_mtr.py
RUN | 118 | T5\cl1332_mtr_nuplan_118\exec\score_gates\packing_parallel.py
RUN | 118 | T5\cl1332_mtr_nuplan_118\exec\s08_seed\tools\ledger_4090_s08_pc.py
RUN | 118 | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\formal_model_118.py
READ | 118 | /home/thsxw/mtr_eval_118_20261212
READ | 118 | /home/thsxw/labdrive_home/mtr_formal/nuplan
READ | 118 | /home/thsxw/cl820/cl823/venv
READ | 118 | /home/thsxw/mtr_formal_118/smoke_v1/entry
READ | 118 | /home/thsxw/cl820/cl823/src
READ | 118 | /home/thsxw/labdrive_home/mtr_formal/nuplan/20261008
NOWRITE | 118 | /home/thsxw/mtr_eval_118_20261212 # gate08.py:126-156,162-201,255-280 [C2538] 目录本身不写，新增件另列
NOWRITE | 118 | /home/thsxw/labdrive_home/mtr_formal/nuplan # gate08.py:126-156,162-201,255-280 [C2538] 目录本身不写，新增件另列
NOWRITE | 118 | /home/thsxw/cl820/cl823/venv/bin/python # gate08.py:126-156,162-201,255-280 [C2538] 目录本身不写，新增件另列
WRITE | 118 | /home/thsxw/mtr_eval_118_20261212/cache
WRITE | 118 | /home/thsxw/mtr_eval_118_20261212/tmp
WRITE | 118 | /home/thsxw/mtr_eval_118_20261212/home
WRITE | 118 | /home/thsxw/mtr_eval_118_20261212/prod_r1/DEV08_CHECK27_A01/T01
WRITE | 118 | /home/thsxw/mtr_eval_118_20261212/prod_r1/DEV08_CHECK27_A01/P01
WRITE | 118 | /home/thsxw/mtr_eval_118_20261212/prod_r1/DEV08_CHECK27_A01/B01
```

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C2042 | exec | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py | 93539e52c6ca30c27ad929c420a6a795622567e7ae5ccc0c633a513a4d710bf6
C2043 | exec | T5\cl820_labdrive_loader\exec\transport.py | 4edd621460af459f5a0dbcfcf5eb1165a157e349ba0de125947b57847c1ebab3
C2048 | sha | T5\cl776_server118_survey\exec\records\known_hosts_118_ed25519 | af585a1cdaf3b98cfc8cd2eba35fdcb27fd9161725763d5a09834f2ec3426ddb
C2191 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_vram27.json | 347c01cb5b278549abc4bcb532bde2b871c06510007b59b7269a71d7e97d10bd
C2192 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESOURCE_RULE_VRAM_20261227.md | e87c9f384685e6c5726134c8d26045d51f2b19fb915a09e065db61658762c620
C2193 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESOURCE_RULE_VRAM_20261227.txt | 7b14c36ca3dd3a808afb270eceb017f18a38d692d038d0c731b75096c66f512e
C2400 | sha | T5\cl_mainline_second_use_20261226\NOTE_TO_COORDINATOR_MTR_NUPLAN_TWO_CHECKS_20261227.md | 329dceab3340a7a3b285ff2b3b125e73f320325ab9f5b7e4308f23b8b7b47595
C2401 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_NOTE_TO_COORDINATOR_MTR_NUPLAN_TWO_CHECKS_20261227.txt | 89bc7d5c3f6f40458413b6b58d0ba1ebb0957a3f22bb7b50dbe715bbe92e3d96
C2402 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_two118_27.json | eb5e4193b3e2fcdad1c4c26efe71e26eb3e5f79c293198e47906a192386b2bc1
C2403 | sha | T5\cl1332_mtr_nuplan_118\exec\REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.md | 2c0e4bda4698c4ddd7edc39032ace166f3711eb41dfd667d0bd4668489a7a0e7
C2408 | sha | T5\cl1332_mtr_nuplan_118\exec\CLAIMS_REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.txt | b81863d2a71a084084035e2b2abe292c39f9a06c11a76607d68ef7c33a1bb9b8
C2420 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PREP_NUPLAN_118_K407_CHECK08_20261227.md | de77e515a93a8f560cc603f5ff7dfccb8b9eff71b558d0a28cb3ea4c8151f900
C2421 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PREP_NUPLAN_118_K407_CHECK08_20261227.txt | b7c87f8fc77e382976f8a15e0d9efb3ff7930205ae6342a56809f02b7edb9446
C2429 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\ACCEPTANCE_PLAN_SCORE_GATES.md | 060ff15031aaecedad16dec329d2e316320ef260240080a540e4710996718a2a
C2430 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\ACCEPTANCE_PLAN_T124.md | b8d20cb6b9fe0e7a8ad3b8723737bcd7a8cf6f666809d8945e8ded458ccf11de
C2431 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\ACCEPTANCE_PLAN_T3.md | 903a7fa5aa08a27a1e7d5077ddbe4121db4765b0360b855368a8025a3bf53da1
C2432 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\chain_gates.sh | ff3af519746228314bb7c1780d915cdb9ea0b868fc965c4d530b5555799f3657
C2439 | sha | T5\cl1332_mtr_nuplan_118\exec\report_s08\DIGESTS_S08.txt | b48e6f416a28ebfc3989983d981bb6bcb8484f51b26d95c7045420dd5e477cca
C2447 | sha | T5\cl1332_mtr_nuplan_118\exec\kit08\full_compare_r2.py | 0e9b8e4b93d6f7694f2b54e40f37d25f9a540b6db6815934117244c128c6913b
C2449 | exec | T5\cl1332_mtr_nuplan_118\exec\score_gates\packing_parallel.py | 88332c005719cd3e54798a69672ac685aa896d0e9d2fa445644b29e56d21dc86
C2453 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESOLVE_NUPLAN_118_PC_PATH_20261227.md | 5861250ef4ffcbd2e2adfbb701f207df840608c7ca1e820f05d16290cf71d263
C2454 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESOLVE_NUPLAN_118_PC_PATH_20261227.txt | cfff7be40ced72c933a02464cf10dc78ff0a195e69b610c4747bd8eddb9b70e0
C2457 | exec | T5\cl1332_mtr_nuplan_118\exec\score_gates\gate_evidence_mtr.py | 15bb4751249b4d96fe25b3f5af456c051d34a7426dca7f69095738617c6a76c5
C2458 | exec | T5\cl1332_mtr_nuplan_118\exec\score_gates\make_receipts_mtr.py | b93381245d738bee8d2febb0859f1e7e6dc6c3503979c7d6abc3ce0da7992309
C2459 | exec | T5\cl1332_mtr_nuplan_118\exec\score_gates\t3_mtr.py | bb70200cf431613b3de54539b6ef515c2afdf57c9a9995feb06fe603489ab46f
C2463 | exec | T5\cl1332_mtr_nuplan_118\exec\s08_seed\tools\ledger_4090_s08_pc.py | 468216c043774647131e5649a8ef7d4acb0589f70ba28b9c4a151ab43b3d0262
C2464 | sha | T5\cl1332_mtr_nuplan_118\exec\s08_seed\jobs\prod_certificate_s08.json | 511899aa3164664e77698a056febb56126230a7692dc47e0e2c4779e346dfa7c
C2465 | sha | T5\cl1332_mtr_nuplan_118\exec\s08_seed\jobs\prod_formal_s08.json | 2bb62b00d0cd53021110247e7554a3783c9fe3473757f1905b50265e4eef7a8f
C2489 | exec | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\formal_model_118.py | 643911881d12fe6d7840a05fc8044d4d9af6f3f42edd86802ddf1d3910093192
C2530 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\remote\START_T3_r1.sh | 4d05c840c36ab4daceedb26f8ca2fec32ab8624d85628f2884f8335ef4bdcc30
C2531 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\remote\START_PACKING_r2.sh | 2f2fb38648c45c58d915ea5c16445ce5c1dbd2602e0589a132cfc6968761ea8a
C2532 | sha | T5\cl1332_mtr_nuplan_118\exec\s08_seed\config_s08.json | c19d584fe94cc60ddea016e265b7543103ed012d845f0d0d891919a57c224025
C2533 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\SUMS_r2.txt | 3a11643f6215317023321f14e1e6d7027f2cb86be0dc8ee44ddd67e0043ec87f
C2538 | exec | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\gate08.py | 100d5bbf330a4f12f8ca0d9edba2267556cf0572561b7111993517dec4607fd0
C2539 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\PLAN_DEV08.txt | cc534e1caf7f51f9ab2af5687b9ce0fe77a2d14d3990dbcc56548e6c91ed96de
C2541 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\tests_posix08.py | 5d30066374f3662e1a9af090521d0c4c5360d918e50880ea7826bf3f5eda0f9e
C2542 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\records\test08.txt | ac3ff88802ca4e36cd4d93df228a047048e919ff4f6db662add3e2d683b184f3
C2543 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\pack08.py | 78e11c91f78db2afc7c614bc824f5aaf055b21990cd2c0dc3670e556eb1234fd
C2544 | sha | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\records\pack08.txt | c3c6db0ace05a687604d1bc45ca58964246b5a155de41abd93fb6ac005c10eea
C2546 | exec | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\requests\DEV08_T01.sh | 9dda320ca2f04ff1d3f96b76ca0bd4942108463de78caed6a6cc216e52626a83
C2547 | exec | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\requests\DEV08_B01.sh | 416f95fafb14413e494add24b0c2c035f56b27bdbd8f8e1ae8b2423ee8b50c38
C2548 | exec | T5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\requests\DEV08_P01.sh | a8022e615785c02daff3efe60409300196f7892c89feb1d41210122a081cb6f9
C2550 | sha | T5\cl1332_mtr_nuplan_118\exec\s08_seed\jobs\gpu1_cert_off_s08.json | e9bc3a149eda6c384e4ab3c10c7f8c70fdc3e69a0127b6759e899a7fc05eb017
C2552 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\wfledger\history.py | 14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f
C2553 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\wfledger\ledger.py | feea10688b83e40c69594fbe72fe0cd0e971ec6a7f9b7fbd365be47f0a265567
C2554 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\wfledger\storage.py | 3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65
C2555 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\wfledger\__init__.py | 1f9523a29713d72c57c91355d1159d03ef577a22f7d5c60e8f1768f27ad50782
C2556 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\wfledger\packing.py | 6be592d34b77bff88a830bab083bd6aec306feef8326541aceba4dbe92c58457
C2557 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\cl807_forward.py | 2bcc7ed73f4bfa4d6159f85c401b1c73db6e2b42607bf84df89f4ede2ca51d5d
C2559 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_dev08_desk_27.py | 0b88f36bf31a8de5ecd68bd8ddbf12d68e734c117615e234b45e53f74a57344e
C2560 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_dev08_desk_27.txt | e8ee2abc2c83b17b5337e1916fdfd744858370b2baa35336cfe2fa47de2fbeea
C2566 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_118_DEV08_I01_20261228.md | 05556d6079812e0f2afea8548bb424f14975dd9804214d4ee583dfee75d8b513
C2567 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_118_DEV08_I01_20261228.txt | acd0fef8bafdbacb8ea86845d0fe96cbe9660b2b7d2dc9261d5deeef7648b024
C2569 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_118_DEV08_FOLLOW_20261228.txt | 16c638cb9242a0983b2c0c3c9527d657f6292e67e89b594cc818f18aad28c506
C2572 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\follow08_r2_gate_28.txt | 63e611932ba07d546990eead0d08aee5ecebe5a34f7fbdcfea3d55c69a200b0b
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
```
