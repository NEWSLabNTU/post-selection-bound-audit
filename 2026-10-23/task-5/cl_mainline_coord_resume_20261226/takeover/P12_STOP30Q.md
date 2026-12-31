# P12 两格旧版演练终止令 [C9901]
Tier 1 - 仅原岗与原当班统筹，限原两笔工作子。[C9900][C13][C9901]
Action: run
台北 2026-12-30 23:37。按本人第零项，原岗核定请求和可复用范围，统筹在原启动口办。留原行政记录，已核的来源、抽号规则与验收可复用，旧进程没有可用于换版的中间断点。受理至台北 12 月 31 日 02 时。第七版与 v4，先核原令、回执、版本、身份、未撤回和未重复。逐笔独立，有终态直接转原收件。仅原两格，不触其他任务、账本、标签或新计算。[C13][C27][C1800][C4038][C9901][C4756][C9902][C9903][C9904][C9905][C9906][C9900]
旧令停于两项 HOLD，原口随后两件均为 RUNNING，原令不再用。新令 P12_STOP30Q 只处理同一未完成的停旧任务，修订同代核验与 pidfd 接口兼容并分列受阻处，不改停止对象，不推定首错原因。[C9900][C9901][C9910][C9911][C9912][C9913][C9905][C9906]
1. 原 241 口由统筹用 C3895 的 --script 和 --timeout 90 依次单发 C9906、C9905。只核各自原管理件、原命令、身份及工作子的同代父子关系，仅对仍在的 AB29K01 和 WF29K01 两笔各自唯一工作子用已绑定 pidfd 各发一次 SIGTERM [C9900]。禁止对外层、进程组或其他进程发信号，不动原记录。[C9900][C9901][C3895][C9905][C9906]
2. 按原值守令核元记录、双流和对应终态实退，超时或信号送达均不算终收。歧义即停报，不补发，不使用强杀。新版本须另核原判据、小块及代表成本，本令不含启动。[C9900][C9901][C4756][C9902][C9903][C9904][C4738][C4836]
SUPERSEDED-OK ssh_log.py 仅限原账户原站原行政记录口，设备帮助丢弃。[C9900][C3895][C4201][C4756]

```access
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
RUN | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
READ | pc | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\29k\fast30p\stop_AB29K01_r3.sh
RUN | 241 | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\29k\fast30p\stop_AB29K01_r3.sh
READ | pc | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29k\fast30p\stop_WF29K01_r2.sh
RUN | 241 | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29k\fast30p\stop_WF29K01_r2.sh
READ | 241 | /home/thsxw/cl436_womd_reader/p12_29j
READ | 241 | /home/thsxw/P12_WF_29K01
READ | 241 | /proc
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
READ | 241 | /dev/null
WRITE | 241 | /dev/null # 设备帮助丢弃 [C9900]
NOWRITE | 241 | /proc # 仅绑定工作子各一次信号 [C9900]
NOWRITE | 241 | /home/thsxw/cl436_womd_reader/p12_29j
NOWRITE | 241 | /home/thsxw/P12_WF_29K01
```

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3895 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C4201 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12765_10.4.42.241\meta.json | cbebeea7bdfc069fbb0e933c7e287ae674ad63282a6d0ef9ee059bf00c38c474
C4756 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_AB_WATCH_29K_r2.md | eafa14dd60fc3088e6b47ad51c51799fc346d4b1a31b2693ab31f1ab602e9801
C9910 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12919_10.4.42.241\stdout.txt | 7048a96b9367b5d87b112c45e92a4dbcc5a6fe61c3fa036e5c2c7ecd54e55870
C9911 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12920_10.4.42.241\stdout.txt | 522d1388e528666183f34f1957bcf4af4f9277a66cddfbec5143fad3e4d3e032
C9912 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12921_10.4.42.241\stdout.txt | 3842aa96e4472dc31358e90f626c311ff59fbc8d643ebc2efcad64b194315568
C9913 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12922_10.4.42.241\stdout.txt | 861ad1c28bf2e172b237a3b40156a95408fdad28d4db0a357ee62929ce3111c3
C9900 | plan | STOP.P1-P2
C9901 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_stop30p.json | 9dadb61db9c2f4927fec144be0e2c25aa43bb43aa1d032640db698e2f874c8bc
C9902 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_AB_WATCH_29K_r2.txt | aeb03be265559d249ace7af02b23c7aea754d33bdaac6d7386ce22c56a14eb4a
C9903 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_WF_WATCH_29K.md | 856478ba932acd861f17228f05f14fadeb7cda6e4e7ec02e292bcc2b515fef68
C9904 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_WF_WATCH_29K.txt | e8a01830dc4270b8eab3040359e42f36d2d376629b344443dc441ef834a450ba
C9905 | exec | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\29k\fast30p\stop_AB29K01_r3.sh | 9284cdf65445e60fc9c3434fd609560d179fd33aed760bc2345aa52b7539581a
C9906 | exec | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29k\fast30p\stop_WF29K01_r2.sh | 0da9464ed5b5604f5ca4caddf7a7d613358df2e64960d11a565494275b4983e4
C4738 | sha | T5\cl_mainline_coord_resume_20261226\takeover\abmeter29k\r4\AB29K01\status.sh | 25076eb91dd744d84c7f5a97fc17614669819919edbd562a379b32f51230287e
C4836 | sha | T5\cl_mainline_coord_resume_20261226\takeover\wfmeter29k\status.sh | 9283836a05c410c69f7634d3b05176feb2bfaba445c90651e53664130445325a
```
