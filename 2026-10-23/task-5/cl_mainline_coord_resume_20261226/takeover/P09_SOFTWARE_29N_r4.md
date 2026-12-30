# P09 写端主机独立软件安装令 [C4038][C5800][C6019]
Tier 1 - 只建本人原域内的新软件目录，未启用，不动旧件和研究输入 [C4038][C6101] [C6399]。
Action: run
台北 2026-12-29 13:33 [C6399]。原 142 岗负责 10.4.42.241 的 p09_host_29n_a01，仅 SOFTWARE_ONLY [C6399]。依第 07 版两技能、纪律 v4、第零步、原权和同号未用，至本日台北 14 时 20 分前由我点名交口后受理一次 [C6399]。核无撤回、无同号占用和行政冲突 [C6399]。原观察 12824、实测 12829 和两次观测 12830、12831 已退，保留原在途长作业 [C13][C27][C1800][C4038][C5800][C5806][C5878][C5944][C5987][C5988][C5996][C6073][C6081][C6090][C6094][C6099] [C6399]。
1. 现场程序和本机准备只用所列原件 [C6399]。核软件清单、原脚本、准备及收件手例、审计范围和解释器，再从 T5 用 python -IBS -X utf8 运行所列桌面程序 before，依次给本令文件名、填时后本令摘要、相邻回执摘要 [C6399]。只认唯一预记编号 [C6399]。已绑定的程序按设计核本单软件与原行政回执，受理前后均核未换版 [C5933][C5937][C6010][C6019][C6020][C6049][C6050][C6100][C6101][C6102][C6103][C6104][C6105][C6106][C6107][C6108][C6109][C6110][C6111][C6112][C6113][C6114][C6115][C6116][C6117] [C6399]。
2. 唯一原口命令 python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/request_software.sh --timeout 180  [C6399]。明确准将这一份完整普通软件请求及其行政回执按原口审计 [C6399]。只发核定的 512670 字节请求，首句仅设备帮助，原账户核同一主机、上级及解释器后，在本人主目录排他新建本号根，按原程序安装 56 件并逐件核回，留私域布局与读回记录、空源和对象目录、空闲互斥文件 [C6399]。原位存在即止 [C6399]。不得载入运行所装业务、启用服务、发真实授权、取预测或真值、占卡、评分或改动其他目录 [C3895][C5937][C6010][C6100][C6101][C6103][C6111][C6112][C6113] [C6399]。
3. 原退后用同一程序 receive，前三参数同前，另给预记摘要、唯一编号及外层实退码 [C6399]。先核编号再验请求、原元记录及双流，内外均须零退、空错，状态和数量及包摘要逐字与原预期同 [C6399]。先交编号、时刻、实退、普通回执及本机受理出处，归还短口 [C6399]。不交域内身份或私件 [C6399]。异常保留占用和原证停报，不删、不重发、不启下一段 [C1800][C6101][C6112][C6113][C6116] [C6399]。
SUPERSEDED-OK ssh_log.py 仅原 241 记录封装，权限和落点不变 [C3895][C4201][C4756] [C6399]。
SUPERSEDED-OK scope.txt 与 scope_rc.txt、scope_output.txt 分为命令、退码与输出 [C6108][C6109][C6110] [C6399]。
SUPERSEDED-OK check_packet.txt 和 check_packet_rc.txt 同次输出与退码，check_admin.txt 和 check_admin_rc.txt 同理 [C6106][C6107][C6116][C6117] [C6399]。

首版漏附访问块，原拒保留 [C6399]。此版仅补全范围和本机访问说明，执行内容不变 [C6122][C6101][C6113] [C6399]。
SUPERSEDED-OK check_admin.txt 为原输出，check_admin_rc.txt 只记同次退码和身份，第二版同源文件说明分行补明 [C6116][C6117][C6124] [C6399]。
第三版原核仅缺逐句计划标识，本次按首版范围明确预期逐句归属 [C6126] [C6399]。
```access
READ | pc | /home/thsxw/cl131/
NOWRITE | pc | /home/thsxw/cl131/  # [C3895] ssh_log.py:12,36-58 literals only [C3895] [C6399]
READ | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
NOWRITE | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/  # [C3895] ssh_log.py:12,36-58 literals only [C3895] [C6399]
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
NOWRITE | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python  # [C6010] init29n2.py:1-100 reads interpreter for identity only [C6399]
READ | 241 | /home/thsxw
NOWRITE | 241 | /home/thsxw  # [C6101] put_software.py:1-90 no changes to parent metadata except creating named child [C6399]
READ | 241 | /home/thsxw/p09_host_29n_a01
WRITE | 241 | /home/thsxw/p09_host_29n_a01
RUN | 241 | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\request_software.sh
RUN | 241 | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n2\init29n2.py
RUN | 241 | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\put_software.py
RUN | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
WRITE | pc | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\records
RUN | pc | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\desk_software.py
```



```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3895 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C4201 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12765_10.4.42.241\meta.json | cbebeea7bdfc069fbb0e933c7e287ae674ad63282a6d0ef9ee059bf00c38c474
C4756 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_AB_WATCH_29K_r2.md | eafa14dd60fc3088e6b47ad51c51799fc346d4b1a31b2693ab31f1ab602e9801
C5800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary_29n.json | 4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b
C5806 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29N.md | c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37
C5878 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_BIND_AND_PREP_29N.md | 74f6c68806aef20d0b156072a22fe2eb3b953e4fc5bde1fd975dc8b6c3727287
C5933 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n2\parent29n2.sh | 788c8769e2281fa0174f27e02ec0e0e87c3b3d8e77d0e37978cca02d2ebaac75
C5937 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n2\SOFTWARE56.json | c66878293d1ef7678c6c39214decedcd4d8e33311f48401cab492d22113102c2
C5944 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P09_HOST_OBSERVE_29N.md | 899c2b1434f30fc03da39f7b671d0ce19fb14fad83d038ae77e3d004892d8126
C5987 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12824_10.4.42.241\meta.json | 39aee6954d10b55527c738c0d959652c8fcc73f0508339d85a6211688774ea57
C5988 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12824_10.4.42.241\stdout.txt | 5c0b5059eebc3cde9448552bd5b493702048acfcf12f25f79123e98270f2aeaf
C5996 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\receipts_29n_hosts.txt | a875c02851e2e23cc50f1fe6345f76c9a284f709cf424fb843089e8f0b31be7a
C6010 | exec | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n2\init29n2.py | acd67501ada8e1a1989ae92b2a36033256935a8862ae44c568178ec7cbc6c926
C6019 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_ORIGIN_AND_SETUP_29N.md | 30b139d4419c2861a5fd13bf643df97b6cfa9d068f26e6f551ea1aa8abd222be
C6020 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_ORIGIN_AND_SETUP_29N.txt | f0aa76257eb8bf753407d312086dabe4c581456c5014986f7032cf4d635e91df
C6049 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n2\HANDOFF_P09_WRITER_HOST_29N2.md | a94981628f0e3afe5c4e70ac0234fb50ea5ef0cc9b7bbea2a5c600237973005e
C6050 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n2\CLAIMS_HANDOFF_P09_WRITER_HOST_29N2.txt | b701a8218a00714276e872387701bab6d67f5226effa10c576688b49bd9726fb
C6073 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12829_10.4.42.241\meta.json | 224b2618e377273a7dd451f1ef110d5327e5052b651e3f59953463a0bf77f86d
C6081 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\env_and_disk_29n.txt | 4f956d705aa1821143e5b8b49eecc0c8e5b73445b038d8951a7a3cf9dbc5d596
C6090 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12830_10.4.42.241\meta.json | ac800471800e1ebbac56babaa370d713c1c8de22c563e3d7262d80575c582a3d
C6094 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12831_10.4.42.241\meta.json | ffe05f6609dbc88fca13a07670701f1e4a5aeb0499173a820167ba8dab3c02c7
C6099 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\P12_scope_29K_14.txt | f8402c13feb406025c247fdbdd55ae276df6c5dbd76ba3db7bb2e63d5159c088
C6100 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\make_request.py | df4000c7381f6b83ba97b221429eaf6c76c6630230eb4cdd7fa8ec6ba8584f52
C6101 | exec | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\put_software.py | 7d370ccabe4f1929f351608848cecc53a0c6d559b17b5f02d4498a756b0aa1f4
C6102 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\scope.py | 9df43de04ae8ba96e82afb2c843d544f9973c468ead5c330d66c4fd6bbf3d6a6
C6103 | exec | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\request_software.sh | 7490c6ba1b38106dd31fba80d3ae34ff82392f6ad348abcbcbd045db813fddbd
C6104 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\PLAN_PACKET.tsv | 5d851e7bbb11484856273245608dfa666c70ce758bc5cc7e4b539cf4d11cee1c
C6105 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\check_packet.py | 11561ba9debe656a2960ac2988be523a25081963f1d11aa47a86acf7d303d8aa
C6106 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\records\check_packet.txt | 12d41b6a25097d8290fa3b309b328499bb0247e40e04d35bc49c5c16cb0f264d
C6107 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\records\check_packet_rc.txt | 1280a551c2fbb78ea61921caf29f8ccd185eeeba96ac05a50f69e850eaa34e1d
C6108 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\records\scope.txt | 18559ae6045ea932bc3a047a556ad334ee23d8128c72e28f79d7cedae8edc819
C6109 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\records\scope_rc.txt | b658b339a04d71fc151fb9d4723da21b882b09a0f6d5e35e5d525f2933b01933
C6110 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\records\scope_output.txt | 48407c98672868b54b0d76fb83fdf71b367ab9d2add6c25bb75d1b06b74ca61f
C6111 | sha | T5\cl_mainline_coord_resume_20261226\takeover\pre_init_p09_n.py | e6d532d4f5f51a6e9f0855667e8e9a40ab4a74424ed9447ee51a001f02c6686a
C6112 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\pre_init_p09_n.txt | ee0c790f93c38739a9195bd0eadf59178e5d5f48e5a8545e4451dd50b2e87fff
C6113 | exec | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\desk_software.py | 001ea28bd7926d7d71919b1c10c8a92f6762df099f3e70735aa6f612f7d6a0df
C6114 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\PLAN_ADMIN.tsv | 3716ce5a37b128656c56b4f7cf508314c3c2f5000d8f278e7b5fdd998ba6b736
C6115 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\check_admin.py | eae8940f0cd837a3572ecdaf34cb10d2f7a9da623203c504424e7cef611da11d
C6116 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\records\check_admin.txt | aaec0d91a53db7b5aff0fab9c796ec738738b479c6e877d64ab03b14503a8403
C6117 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\records\check_admin_rc.txt | e8d5f0fa632380cb5fb30e57b2f4df636ee865bd80152893f992362d70d6848b
C6122 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\first_p09_sw29n.txt | ec2172426a0e4f08a777f4287e14b9dbe5925000eed205bc0c2dbf318d237f02
C6124 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\second_p09_sw29n.txt | d6086916090168c80c456ea7b9c9856301313c577200eb84f9c7205dd3d15d72
C6126 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P09_SOFTWARE_29N_r3.txt | f461dfc7bc914453ee3a0f46869233625249d827143e401c06c8c3dad8aec5e9
C6399 | plan | P09.29N.SoftwareOnly.1-3
```
