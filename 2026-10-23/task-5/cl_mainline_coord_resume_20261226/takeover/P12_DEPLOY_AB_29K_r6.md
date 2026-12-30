# AutoBot P12 首格普通软件部署与资源观测 [C4642][C4038]
Tier 1 - 限新建独占软件根和回读，实跑令另核 [C13][C4660]。
Action: run
台北 2026-12-29 11:01。我批准并由统筹独占原 241 行政口，前号已退。依本人的工程委托和最新指示，在台北 11:45 前经 C3895 向 10.4.42.241 前台发 C4674 的原 --script 一次，--timeout 180。真退、双流及编号必须核回，确认未建连未启动不消耗。仅部署普通软件，不开账本、凭据、标签、受保护数据或研究服务，不用卡 [C4801]。原程序只取本号回执 [C13][C27][C1800][C3895][C4038][C4540][C4642][C4660][C4661][C4674][C4676] [C4801]。
1. 固定原用户与解释器、静默设备帮助、禁卡和转储。仅在既有项目父目录排他新建 p12_29j，权限 0700，文件 0600 [C4801]。既存即停。严格逐个解出点名的 51 件运行输入、原清单和启动壳，合计 53 件 394845 字节，39 目录含空的 attempts，均核原字节并回读。返回软件清单摘要、权限及本根身份、时点、可用内存、CPU 数、卷余及状态。工作入口另案，不以部署当启动 [C4640][C4641][C4643][C4644][C4645][C4670][C4671][C4672][C4673][C4674][C4675][C4676][C4681] [C4801]。
2. 本机程序复核正件及反例。Bash 初次在沙箱内未初始化，获准后原语法检查通过。写流替身二次关闭造成重复提交，原值诊断后仅修替身关闭，新旧证据都留，交付脚本未动，原判据不变 [C4801]。未核的现场隔离与正式件均不从合成推断 [C4680][C4681][C4682][C4683][C4684][C4685][C4686][C4687] [C4801]。
SUPERSEDED-OK test_host.txt 仅记录首次替身失败 [C4686][C4681] [C4801]。
SUPERSEDED-OK test.txt 仅记录初始化失败 [C4687][C4681] [C4801]。
只办本号部署及本机原证，前两份版本声明及动作行错误留存，尚未发站。按安装计划第 1 至 3 项及现场回执核验 [C4801][C4680][C4681][C3895]。
补上原父与解释器逐项追踪。原父只定位和同步目录，除指定新子目录项外不改原父、任何兄弟或旧文件，写入只在新根树内。解释器只作运行用，禁写缓存。前五稿均留存未发 [C4672][C4674][C4802]。

```access
READ | pc | /home/thsxw/cl131/
NOWRITE | pc | /home/thsxw/cl131/  # [C3895] ssh_log.py:12,36-58 literals only [C4954]
READ | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
NOWRITE | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/  # [C3895] ssh_log.py:12,36-58 literals only [C4954]
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
READ | 241 | /home/thsxw/cl436_womd_reader
READ | 241 | /home/thsxw/cl436_womd_reader/p12_29j
READ | 241 | /proc/meminfo
RUN | 241 | T5\cl_mainline_coord_resume_20261226\takeover\abdeploy29k\request.sh
RUN | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
WRITE | pc | T5\cl_mainline_coord_resume_20261226\takeover\records
WRITE | 241 | /home/thsxw/cl436_womd_reader/p12_29j
NOWRITE | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python  # [C4674] python read-only exec -IBS lines 6,64 [C4802]
NOWRITE | 241 | /home/thsxw/cl436_womd_reader  # [C4674] existing parent only, no direct files, only new child in specified WRITE at lines 117,125 [C4802]
```
SUPERSEDED-OK ssh_log.py 原站既定渠道，第 12 行两处路径是命令检查字串，只可读本机原程序中的两个常量。两处实目录禁止访问。第 36–58 行写出仅在本机审计目录 [C4954]。其他专项版本不适用 [C3895][C4201]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3895 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C4201 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12765_10.4.42.241\meta.json | cbebeea7bdfc069fbb0e933c7e287ae674ad63282a6d0ef9ee059bf00c38c474
C4540 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12775_10.4.42.241\meta.json | f35b67116e7854560f117bdb63182af027e19a8fe9628b4de0d7cee911c1a8fb
C4640 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\29j\HANDOFF_AB_FIXED_29J.md | 36ed61218e2ae4b8881c80e39a3a42c8aa2c65b9afea10ad2230e21ea6409c64
C4641 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\29j\CLAIMS_HANDOFF_AB_FIXED_29J.txt | df719796e89190da97483ed3803f73202a74b21868420fc142b5928db4701d66
C4642 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_29k.json | d71214c20a86139a0b73eda26b78e827433fad3a6558225b796c2f2967587d9f
C4643 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\29j\worker_ab_29j.py | 92250e76597923fbf8649d81b53c5066b4c2315b2d21dae6d1fef65bf0a84ff3
C4644 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\29j\AB_29J_STAGE.tsv | 3b2d530a3a4b5de812673d130f4851c4314c541a7681bf33423e7c2ccc84d776
C4645 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\29j\launch_ab_29j.sh | e0cb910991d95236b34176cf4bea33e6532f1373263e0d20eae58af7ebb0b7bf
C4660 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_METER_FIRST_29K.md | 2a35fca11abba2173159cfda3db9c0596c7967e6ad01dd91f3c72a798bd3785f
C4661 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_METER_FIRST_29K.txt | 6f541b36c76c5953641397975a030a6af2b72811266b241cbe7fa126c7277362
C4670 | sha | T5\cl_mainline_coord_resume_20261226\takeover\abdeploy29k\FILES.tsv | dd2c4e0a56e37054656fe2dacbf5e1bb15a37f9c97101c9fbfe3a98b23e957aa
C4671 | sha | T5\cl_mainline_coord_resume_20261226\takeover\abdeploy29k\build.py | 0df041776a4d9d5277c4802d703e9d014028cea0b66bc9d86904d202bdbf499b
C4672 | sha | T5\cl_mainline_coord_resume_20261226\takeover\abdeploy29k\install.py.in | bf0a0d728fa5652665802d406c75fee6baf8d44d4027c994ec9be875fd9d6adb
C4673 | sha | T5\cl_mainline_coord_resume_20261226\takeover\abdeploy29k\records\build.txt | 29475de3a1ac73c128e5f02b3b10c721f055eff360c5b5b8c79bf159c1f76cb9
C4674 | exec | T5\cl_mainline_coord_resume_20261226\takeover\abdeploy29k\request.sh | 1f246cfee988e751c35014d33ad3793d0723395419ec040f125f814a8fc1403f
C4675 | sha | T5\cl_mainline_coord_resume_20261226\takeover\verify_stage_29k.py | ca951a75abc62157221f4ad9e647b5e8a6a52cc9cf56b903548bcb996677ff96
C4676 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\verify_stage_29k.txt | c2bd482c071d6996b693b2d679fe78cddd1e89af6cc057eaff899e77bce07e29
C4680 | sha | T5\cl_mainline_coord_resume_20261226\takeover\abdeploy29k\PLAN.txt | 53227d0cd3ca9e250255501c617981f43ea783e6dd0837ab1741fd3e0b93af49
C4681 | sha | T5\cl_mainline_coord_resume_20261226\takeover\abdeploy29k\records\test_host_r2.txt | 889fef55cd4b685ee3135e074310f4a91b6c6fdad6809b93f9c16cfe7a591af9
C4682 | sha | T5\cl_mainline_coord_resume_20261226\takeover\abdeploy29k\records\raw.txt | 55ecfa0cf0d5d96b96795bedc89461062e6a499418fbe332f586f4608597c067
C4683 | sha | T5\cl_mainline_coord_resume_20261226\takeover\abdeploy29k\records\test.diff | 4737dba15b53d3164c26f5f2091020e0eff7cbdc16416d28d52816b324f931f1
C4684 | sha | T5\cl_mainline_coord_resume_20261226\takeover\abdeploy29k\records\cause.txt | 94713d0d30662b957fcfb4e97c809700af399a2266e4d1f53597ba3cfa52c804
C4685 | sha | T5\cl_mainline_coord_resume_20261226\takeover\abdeploy29k\test_deploy_r2.py | 1dc4244c5abdc6effee0ef16f8ef806e57702e3e434dabf6e290f8fa4cc80089
C4686 | sha | T5\cl_mainline_coord_resume_20261226\takeover\abdeploy29k\records\test_host.txt | 57f475bdc0e1c18bfc5428ec864f0477687844cbf719cad16263c3b5d224b50d
C4687 | sha | T5\cl_mainline_coord_resume_20261226\takeover\abdeploy29k\records\test.txt | e0d1e841be0018c21e53406add3dc88ec2ecc80df227ea32e434d01bd4c285f5
C4954 | plan | LOG.P1-local-only
C4801 | plan | AB_DEPLOY.P1-P3
C4802 | plan | AB_DEPLOY.P2-exact-new-child
```
