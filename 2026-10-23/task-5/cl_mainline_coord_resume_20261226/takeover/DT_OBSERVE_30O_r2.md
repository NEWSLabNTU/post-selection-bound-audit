# P12 DenseTNT 本次父子两帧只读诊断令 [C7014][C9710]
Tier 1 - 仅原岗核现有作业是否仍在计算，限单次。[C7600][C7012]
Action: run
台北 2026-12-30 23:00 起，至 12/31 00:30 前受理。沿原两技能、第七版与纪律 v4，核本令填时字节、回执及本笔未用，撤回、冲突或业务已退则取消，已退转原终收。仅此次，前次观察已用，不复用其授权。[C7600][C7014][C7015][C7012][C7013][C7873][C7874][C9710][C9711][C9712]
DenseTNT live-PID P12_DT_30A01_LIVE P12_DT_30A_PID_AUDIT02 1 180 [C7600]
1. 准原岗就地办隔离实例与必要私页，按原独享受限附页将命令原字节、窄读写、原解释器和审计绑定，仅用原 PID 观察已核同号受限回执中的两组 PID 与启动 tick，核同次控制、代次与父子关系 [C7600]。原业务 P12_DT_30A01 仍在途才办，不占业务锁或复用旧实例。[C7600][C7296][C7297][C7286][C7287][C7873][C7874][C9711][C9712]
2. 由原保管人按原隔离方式用 instance_live30c 的 stage_local、review 和 on_shift，经 reader_live30c 核回实参请求，原专用包装器按 --script 单发一次，超时 180 秒。仅本令模板，间隔 60 秒两帧，只读本对父子 stat、io、wchan，核状态、时钟计数及等待类别 [C7600]。禁止读取 start、业务内容、标签或其他进程，禁止遍历、发信号、写站、改作业或重启。[C7600][C9710][C9713][C7897][C7898][C7870][C7856][C7846][C7844][C7845][C7847][C7849][C7853][C7854][C7855][C7857][C7858][C7859][C7862][C7863][C7864][C7865][C7866][C7867]
3. 原岗私存两组身份与完整原审计，核原命令、索引、内外实际退出及双流后按本令读端接收。只回时点、行政判断和必要差值，异常或歧义即停报，不重发。单个间隔无增量不能判死锁。[C7600][C9713][C7897][C7898][C7839][C7840]
SUPERSEDED-OK ssh_log.py 仅原字节专用副本，禁用共享日志和共享索引，设备帮助丢弃。[C7601][C7189][C7296][C7297]

```access
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\active_30c\instance_live30c.py
RUN | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\active_30c\instance_live30c.py
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\active_30c\reader_live30c.py
RUN | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\active_30c\reader_live30c.py
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\active_30c\pair_live30c.py.in
RUN | 241 | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\active_30c\pair_live30c.py.in
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\work\junction_o\fit_junction.py
RUN | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\work\junction_o\fit_junction.py
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\work\landing_o\step_p\step_q\binding_30a.py
RUN | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\work\landing_o\step_p\step_q\binding_30a.py
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\work\landing_o\step_p\port_30a.py
RUN | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\work\landing_o\step_p\port_30a.py
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\work\ready2\dense_ready.py
RUN | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\work\ready2\dense_ready.py
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\work\ready2\startup_room.py
RUN | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\work\ready2\startup_room.py
READ | pc | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\run_approved.py
RUN | pc | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\run_approved.py
READ | pc | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\foreground_29n.py
RUN | pc | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\foreground_29n.py
READ | pc | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\runtime\joint_budget.py
RUN | pc | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\runtime\joint_budget.py
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\work\variant\render_n.py
RUN | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\work\variant\render_n.py
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\work\journal_o.py
RUN | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\work\journal_o.py
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\work\install_ready\build_clean.py
RUN | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\work\install_ready\build_clean.py
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\work\pack_o.py
RUN | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\work\pack_o.py
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\work\install_ready\handoff_control_o.py
RUN | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\work\install_ready\handoff_control_o.py
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\work\custody_o.py
RUN | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\work\custody_o.py
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\work\private_o.py
RUN | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\work\private_o.py
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\work\install_ready\contact_o.py
RUN | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\work\install_ready\contact_o.py
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\work\seal_o.py
RUN | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\work\seal_o.py
READ | pc | /home/thsxw/cl131/
NOWRITE | pc | /home/thsxw/cl131/ # 原工具常量 [C7601]
READ | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
NOWRITE | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/ # 原工具常量 [C7601]
READ | 241 | /home
NOWRITE | 241 | /home # 原账户和原解释器及帮助丢弃 [C7600]
READ | 241 | /home/thsxw
NOWRITE | 241 | /home/thsxw # 原账户和原解释器及帮助丢弃 [C7600]
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
NOWRITE | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python # 原账户和原解释器及帮助丢弃 [C7600]
READ | 241 | /dev/null
WRITE | 241 | /dev/null # 设备帮助丢弃 [C7600]
READ | 241 | /proc
NOWRITE | 241 | /proc # 仅上述父与唯一子 [C7600]
READ | pc | T5\cl_mainline_coord_resume_20261226\takeover\records
WRITE | pc | T5\cl_mainline_coord_resume_20261226\takeover\records
```

```claims
C7600 | plan | A01-LIVE.P1-P3
C7601 | plan | LOG.P1-local-only
C9710 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_DT_live_30O.json | 6c4dab51c2f6a793f4c6fff726f59ab637ccc495f99345b2071fc4e05cfc88f0
C9711 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DT_OBSERVE_30C.md | da199c90b53e928959349a0b2b4c846714d310ca4fef1f4aca96b0376b0da5e8
C9712 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DT_OBSERVE_30C.txt | 1106233ec84dd2e332aae667c3fd3edd7d920b8e938c68e071e6ca627d473486
C9713 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\active_30c\instance_live30c.py | 8abd881cdd0fa2a929b2285192b2c4473b4196cb753d9df5e36418711ef7af27
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7015 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C7873 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DT_BUSINESS_30C_r2.md | a69d760d630416e230055f0699da80316cc7971faa175254565421b57af137c0
C7874 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DT_BUSINESS_30C_r2.txt | d64c9e25e40259c2d1bd82ff1ef4e6d36865d01c0c3ef133e0c39ffad6bab3b3
C7296 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_AUDIT_29O.md | a50a4ce6db4d5acfd6ac6085fae9cdbdc2e576f13bd6addf68499d784da97c13
C7297 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_AUDIT_29O.txt | 51ea966ba9ade49caf17ea45ff9b575d5aa2e80dec7b607bcddaf11b9723524a
C7286 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\HANDOFF_DT_PRECHECK_29Q.md | e039f0ba692ea2278c413456e0b58122fd4e303e44eac213100646d646a4ff05
C7287 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\CLAIMS_HANDOFF_DT_PRECHECK_29Q.txt | 836e6376c2d67c7807115f76f4ac295b6aa336013c9c07f880dca86e2cf6747d
C7839 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DT_PREP_30A1.md | 2bb62a6ab31eac50d2011ca8268de51769b27af4a50b8483b90cfb539a933b28
C7840 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DT_PREP_30A1.txt | b6954425853029999aa00e5046bc14030ce103749470555e5f0e5815fc3ae922
C7870 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\work\landing_o\step_p\software_p.json | be5001f1f2fa1f15bddbc16ba01320e473d37de4a2707244d4b54f92ee9602fc
C7856 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\work\variant\launch_dense.py | 99b50a4e8cac364bd5a5e9087069dfdf935e6f4c2d9ec290433f684ba9927ce7
C7189 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C7897 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\active_30c\reader_live30c.py | 1252d38fec1af0a82d81e4943cf1a4d96da29dd0f6ea6a3d7501818d3df01d0a
C7898 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\active_30c\pair_live30c.py.in | 826ddfed616c6a2b1b6f98da9347668db2697128e76e164df40038a2affa4e0e
C7846 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\work\junction_o\fit_junction.py | 4b7346b9a63ca1d097294e17eb7b951d91344782fe9dd78e097bfea96c2f7260
C7844 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\work\landing_o\step_p\step_q\binding_30a.py | 289a6f8469997476c201015d6de7c1cdcf97918c0d1549647eebdf95d044dbcd
C7845 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\work\landing_o\step_p\port_30a.py | 245886f5d6053a67187b14649942d97e12850472e12ff7a053bf90f3b03aa8b1
C7847 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\work\ready2\dense_ready.py | 3229aa00cf2ae29a74f6a465c1e8c83309e50d4019157dcbdccfe7a83c7975cd
C7849 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\work\ready2\startup_room.py | 9910c11d33c8d260e1e59616caa3d04285370a224a427cf430e4286dcbf903ae
C7853 | exec | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\run_approved.py | 4a561096b09eb1c331e96dd81d6f9fb022101423d68febe9a510787064fa8b66
C7854 | exec | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\foreground_29n.py | ac586a02ae007b992277673645a4faa110a360d4b79fffe7f7b2c09ac5fd3164
C7855 | exec | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\runtime\joint_budget.py | 7f87b933d6c139f914f0629bb45fc169b5e85a3bb798af59acafbfcb563838a6
C7857 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\work\variant\render_n.py | 5f0508efab8edc7b0c0667dfa6de79bebf501561fc00072311659b7164342b12
C7858 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\work\journal_o.py | 93639411884a996c982759b963af1931b52080e6dfa723f3b9bad07688ecf0c4
C7859 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\work\install_ready\build_clean.py | 0cf3b06e45ddcaac910df5b7a7a03b44b30e1f5b42154411084054938c46b433
C7862 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\work\pack_o.py | a7b4eba7c2c8589fb92c0cd1a9393642ad3604c8f315db0146b2141a89233bdf
C7863 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\work\install_ready\handoff_control_o.py | a7497c3417df4e46de0a971135dad3670cdf7da7cd2df9b5aeff5e54ae924619
C7864 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\work\custody_o.py | 6a4fd08e13a7baaf5a84f864906be0c4d24ebd75db52bd51b2b492bec9e2412e
C7865 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\work\private_o.py | 9d355a29621cb6b893c4f2cf8fe24ef16c5cb1bbea09aeed26893097a6732a81
C7866 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\work\install_ready\contact_o.py | 47fbcd386b2bae3d5d6128399b23c8a4adeb2fb12c1ba23265b279ed32cb82e8
C7867 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_30a\work\seal_o.py | 47d196d8cdacad58df7effa4abf5e46dd507fe25cf124010e46c8e702fba911b
```
