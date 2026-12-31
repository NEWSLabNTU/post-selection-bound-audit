# P12 DenseTNT 本号退后行政核收 [C7600][C7873]
Tier 1 - 原岗原账户原域，单次 [C7600][C7012]。
Action: run
台北 2026-12-31 05:14 至 08:30 前，仅接 P12_DT_31B01 监督退出之后该号原有记录 [C7600][C7873]。第七版两技能与纪律 v4、原核发及独享要求照旧，先核填时正文、回执及本号业务已退，本笔未占、未撤回、无冲突或在途 [C7600][C7014][C7015][C7012][C7013][C7873][C7874][C9710][C9711][C9712]。
DenseTNT exit-admin P12_DT_31B01_EXIT P12_DT_31B_EXIT_AUDIT01 1 180 [C7600]
1. 原岗按原账户独享建立本笔专审实例与必要私页，原命令字节、对应原解释器、同代核准及审计范围原域绑定。用原有登记和本代已核回执定位，不打开控制、业务文件或进程 [C7600][C7296][C7297][C7286][C7287][C7873][C7874][C9711][C9712]。
2. 原岗按 instance_exit31b 的 stage_local、review 和 on_shift 经 reader_exit31b 原专口单发，--script 超时 180 秒。仅本号 wait 的退出码和 elapsed，opened、returned、failed、incomplete、administrative 的存在性，若有 failed 则同号核类别并只回合规失败类别 [C7600]。不读阶段或研究内容，不读标签、不写站、不举目录、不启动业务、不增观察 [C7600][C9710][C9713][C7897][C7898][C7870][C7856][C7846][C7844][C7845][C7847][C7849][C7853][C7854][C7855][C7857][C7858][C7859][C7862][C7863][C7864][C7865][C7866][C7867]。
3. 核命令、原索引、内外双退与双流后只交上述行政结论。原域保留本次审计，异常或歧义立即停报，不重发 [C7600][C9713][C7897][C7898][C7839][C7840]。
SUPERSEDED-OK port_31b.py 本次退出口只用 C7844 显式绑定的控制核实、原隔离工具和原清单，专用 r2 的业务发站入口和私页修正不用于退出核收，禁重发业务 [C7844][C7845][C7897][C9713][C7600]。
SUPERSEDED-OK ssh_log.py 仅原字节专用副本，禁用共享日志和共享索引，设备帮助丢弃。[C7601][C7189][C7296][C7297]

```access
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\active_31b\instance_exit31b.py
RUN | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\active_31b\instance_exit31b.py
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\active_31b\reader_exit31b.py
RUN | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\active_31b\reader_exit31b.py
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\active_31b\status_exit31b.py.in
RUN | 241 | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\active_31b\status_exit31b.py.in
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\junction_o\fit_junction.py
RUN | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\junction_o\fit_junction.py
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\landing_o\step_p\step_q\binding_31b.py
RUN | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\landing_o\step_p\step_q\binding_31b.py
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\landing_o\step_p\port_31b.py
RUN | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\landing_o\step_p\port_31b.py
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\ready2\dense_ready.py
RUN | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\ready2\dense_ready.py
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\ready2\startup_room.py
RUN | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\ready2\startup_room.py
READ | pc | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\run_approved.py
RUN | pc | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\run_approved.py
READ | pc | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\foreground_29n.py
RUN | pc | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\foreground_29n.py
READ | pc | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\runtime\joint_budget.py
RUN | pc | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\runtime\joint_budget.py
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\variant\render_n.py
RUN | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\variant\render_n.py
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\journal_o.py
RUN | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\journal_o.py
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\install_ready\build_clean.py
RUN | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\install_ready\build_clean.py
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\pack_o.py
RUN | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\pack_o.py
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\install_ready\handoff_control_o.py
RUN | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\install_ready\handoff_control_o.py
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\custody_o.py
RUN | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\custody_o.py
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\private_o.py
RUN | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\private_o.py
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\install_ready\contact_o.py
RUN | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\install_ready\contact_o.py
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\seal_o.py
RUN | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\seal_o.py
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
READ | 241 | /home/thsxw/P12_DT_31B01/t5/cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/once/wait
READ | 241 | /home/thsxw/P12_DT_31B01/t5/cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/once/opened
READ | 241 | /home/thsxw/P12_DT_31B01/t5/cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/once/returned
READ | 241 | /home/thsxw/P12_DT_31B01/t5/cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/once/failed
READ | 241 | /home/thsxw/P12_DT_31B01/t5/cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/once/incomplete
READ | 241 | /home/thsxw/P12_DT_31B01/t5/cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/once/administrative
NOWRITE | 241 | /home/thsxw/P12_DT_31B01/t5/cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/once/wait # 原号退出行政记录 [C7600]
NOWRITE | 241 | /home/thsxw/P12_DT_31B01/t5/cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/once/opened # 原号退出行政记录 [C7600]
NOWRITE | 241 | /home/thsxw/P12_DT_31B01/t5/cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/once/returned # 原号退出行政记录 [C7600]
NOWRITE | 241 | /home/thsxw/P12_DT_31B01/t5/cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/once/failed # 原号退出行政记录 [C7600]
NOWRITE | 241 | /home/thsxw/P12_DT_31B01/t5/cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/once/incomplete # 原号退出行政记录 [C7600]
NOWRITE | 241 | /home/thsxw/P12_DT_31B01/t5/cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/once/administrative # 原号退出行政记录 [C7600]
READ | pc | T5\cl_mainline_coord_resume_20261226\takeover\records
WRITE | pc | T5\cl_mainline_coord_resume_20261226\takeover\records
```

```claims
C7600 | plan | B01-EXIT.P1-P3
C7601 | plan | LOG.P1-local-only
C9710 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DT_OBSERVE_30O_r2.md | dca8f06db94bfc7f5101dc383b830b19b3a65a5568c3cb889334b4f369ebc107
C9711 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DT_PC_31B_r4.md | 835e3ca0fcdeb6026734a41452058adad203eeb84f348a82ef75df0ca0afa556
C9712 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DT_PC_31B_r4.txt | 7af682f7974f845ca813cc05466ef9c0ac6c6159cef58120bf4ef83324ec02d9
C9713 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\active_31b\instance_exit31b.py | cbf63995ab4a23e6dcf4de63d9cd7fb69f337e5a167daee980638aa6eff10e41
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7015 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C7873 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DT_BUSINESS_31B_r2.md | dd03791fbece2616ef646a6f5995a6d34f46b5405369010c1a79ae108d50aa22
C7874 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DT_BUSINESS_31B_r2.txt | 26d83b4ca8433d28c73f9f485722171ee8a0744ce5cd4317867840260d3d76eb
C7296 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_AUDIT_29O.md | a50a4ce6db4d5acfd6ac6085fae9cdbdc2e576f13bd6addf68499d784da97c13
C7297 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_AUDIT_29O.txt | 51ea966ba9ade49caf17ea45ff9b575d5aa2e80dec7b607bcddaf11b9723524a
C7286 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\HANDOFF_DT_PRECHECK_29Q.md | e039f0ba692ea2278c413456e0b58122fd4e303e44eac213100646d646a4ff05
C7287 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\CLAIMS_HANDOFF_DT_PRECHECK_29Q.txt | 836e6376c2d67c7807115f76f4ac295b6aa336013c9c07f880dca86e2cf6747d
C7839 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DT_TERM_31B_r2.md | e27f6432b51b313063864c614e329d534b1fc77a0d805776c5bb4c2a1665769e
C7840 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DT_TERM_31B_r2.txt | 9f334ff1d17b499b27c0bf9c5dcbcf1cc329902f7801fe9b90fe250a365cba7f
C7870 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\landing_o\step_p\software_p.json | 38b993eb50629a272433bc011d3142b7f32e1d86866b316d8431c6a013198d64
C7856 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\variant\launch_dense.py | baa31c306a43e2386bfb775199eff04149e1d31474bd9a596f7a9c9911452f1a
C7189 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C7897 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\active_31b\reader_exit31b.py | 19faaf11f70238124d2d80473900bbd01f161dd05f9a32475e2037615a07117d
C7898 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\active_31b\status_exit31b.py.in | 362d1fe80a99610def842a72189d4c316bf9c91addc11769f169110c7c430968
C7846 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\junction_o\fit_junction.py | b32bb5a76cad9fb440a4949cb84783adb8c09362a7762a6d3dcf6cd94da516e6
C7844 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\landing_o\step_p\step_q\binding_31b.py | 7117a283fb33926a1aa3b2c3a80d0634e8c5839d628b3e271b978298070a4f91
C7845 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\landing_o\step_p\port_31b.py | 90be643626ad593bafdc05675b28c12d8dc653685675d8a85ceb82268f179b5e
C7847 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\ready2\dense_ready.py | 6b3bc5b3c64e0d3118728083d9209913ef1c9e31b68de6aac0a64a1088493726
C7849 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\ready2\startup_room.py | 9910c11d33c8d260e1e59616caa3d04285370a224a427cf430e4286dcbf903ae
C7853 | exec | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\run_approved.py | 4a561096b09eb1c331e96dd81d6f9fb022101423d68febe9a510787064fa8b66
C7854 | exec | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\foreground_29n.py | ac586a02ae007b992277673645a4faa110a360d4b79fffe7f7b2c09ac5fd3164
C7855 | exec | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\runtime\joint_budget.py | 7f87b933d6c139f914f0629bb45fc169b5e85a3bb798af59acafbfcb563838a6
C7857 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\variant\render_n.py | e44df55f4cb2b433623d0b6a77fe9b5e75c7340a55b18eae89ec32121df21729
C7858 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\journal_o.py | e2c855c132d31e96eb197880065341ab8e0a46dfdac000a69856e7c27e08e068
C7859 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\install_ready\build_clean.py | 3f0ca7c0d0e212cea880d7ce0a7f7937901e2016a6ec3220f6ad6f43410f5ec0
C7862 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\pack_o.py | 7c1c6828a850ae312a92bb40f66443dc246810802ab0b54bff5f614c72d0e38e
C7863 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\install_ready\handoff_control_o.py | 3ce7fa5ad9e4c5f06c8e87b1cc1245d67b173bc33989af1d498b7e5a0443f3d7
C7864 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\custody_o.py | cb8a653ad2021e064ca927bde8e703f4ec7273b46ce5f344f3da9f1f3f6d4978
C7865 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\private_o.py | d8fc4ff65da2cbff56730319242817fa1a161c80b6bd42d905f4da5fb4b758aa
C7866 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\install_ready\contact_o.py | fd5e94730c549ed76b82accf8337ad83b423b20f971672b0a56a1db30b107e35
C7867 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\seal_o.py | fcf6cec345843e65ff4077a93711548255cbe2fd92c1a63950f7c37dc5fb505f
```
