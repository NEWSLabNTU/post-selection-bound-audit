# P12 两格实际启动、监督端及正式读取前件 [C4642][C5009]
Tier 1 - 本轮仅原域无标签造数的工程交接。下列实测截止各自行所列时刻，不能用来证明整格完成 [C4038][C4642][C5008][C5009]。
Action: none
台北 2026-12-29 11:33。两格均有独立受理号、工作进程和递增的 CPU 计时。监督端已定，供正式读取走查与易逝证据清单提前作业。未新增真实读取、评分、留存、推送、标签或机制结论 [C13][C3875][C4038][C4550][C4557][C4576][C4660][C4777][C4856][C5009]。

| 原号 | 实际启动和实测，台北 2026 年 12 月 29 日 | 未完项 |
|---|---|---|
| AutoBot，AB29K01 | 第 12781 号，11:09:09 起。第 12797 号于 11:31:27 已过 1338.09 秒，工作进程高水位 12278210560 字节，约 11.44 GiB [C4774][C4777][C4888][C5000][C5001][C5009] | 运行时只取本次身份、时钟、状态和内存。未见阶段终报。原域取件角色只在退出后用另准行政口核 [C4738][C4756][C4892][C4895][C5009] |
| Wayformer，WF29K01 | 第 12787 号，11:15:38 起。11:23:14 已见读入闭合，5858 份历史、17574 份预测。第 12798 号于 11:31:33 已过 955.27 秒，工作进程高水位 11664408576 字节，约 10.86 GiB [C4835][C4856][C4889][C4913][C4914][C4918][C5004][C5005][C5009] | 读入事件已齐。尚在计算，未确认四个世界完成 [C4783][C4836][C4858][C5009] |

## 一　必须在演练前具备的条件和实际版本 [C4038][C4660][C4777][C4856]
- 只在原根，只用首读绑定且有独立无标签证明的成员。旧签收缺失不单独阻断。受托程序按原同版配置、写端、名单和索引逐件先核摘要再解析，实际打开和身份核对随运行记录。三颗在同一窗使用同一模拟目标。越出名单或遇标签即停报，不补用混存件。计量不得混入任何真实评分 [C3875][C4038][C4660][C4793][C4833][C4777][C4856]。
- AutoBot 的启动请求为 C4774，原壳 C4710。实际调用 /bin/sh 加 launch_ab_29k.sh 和 C4719 摘要，隔离解释器执行 worker_ab_29k.py --supervise。只取核准的窗索引、折、历史、前两颗特征和三颗账内独立无标签成员，第三颗旧特征不打开，内存重建核全件。域内仅行政标记 START、OWNER_RETURN、CL436_INPUT_ADMIN 与本次监督记录。原第 12778 号仅提交，第 12780 号证明未到预约且尝试目录未建，未将其计作运行。原提交退出原因未证，前台仍排他使用同一预约 [C4707][C4710][C4719][C4751][C4769][C4770][C4774][C4777][C4793][C5009]。
- Wayformer 的启动请求为 C4835，隔离解释器执行 worker_wf_k.py --meter-approved 加 C4786 摘要。不开未证完整配置。核原名单与锚、折、历史、三份无标签账本及首读锁定程序。受托管理目录记录本次 WF_29K_OPEN.tsv 的角色事件与监督记录，域内确认后释放模拟对象。监督记录仅保留本次预约、起止和行政状态，失败时保留原证 [C4783][C4786][C4787][C4833][C4835][C4855][C4856]。
- 两次均由原 241 日志程序按 --script 和 --timeout 172800 运行。当前高水位为单工作进程的 VmHWM，不能拿来代替最终测量。全程要核监督、工作进程和 SSH 真退，读入到归约连总项共十九项、无漏采和失败。另列完整启动墙钟、子进程系统高水位、按约二十毫秒采样的工作进程树 RSS 峰值。共享页可能重复计，采样间隙可能漏掉短峰 [C3895][C4667][C4668][C4774][C4777][C4835][C4856][C4982]。

## 二　正式读取前再逐格核 [C4550][C4576]
首个通过的格单独提请本人批准。届时要有本格整次演练、补充 02 和 03 的程序验收、科学走查、易逝证据清单及放行句。共用规则在首格真读前定齐，不必等其他格通过。届时若补充 04 尚未验完，是否等它由本人定。上述不阻挡本次演练，MTR 另案 [C3875][C4038][C4550][C4557][C4576][C4642][C4660]。
本机另用人工块核算重复精确运算的成本和等值优化，不替换在跑的软件。人工块用时不能推成完工时间 [C4919][C4920][C4936][C4937]。

## 三　核对范围和首次异常 [C1800][C4993]
本轮原答、权限、两技能 07、v4 与相邻文证已核，未见相反依据。C5008、C5009 核 103 件，含现场请求、双流、绑定、同号起始时刻及多帧工作进程 CPU。未核实际真值，未查其他作业。第 12776、12777 号为首格部署，第 12785 号为次格部署。第 12778 至 12780 号为首格初投及定位。前台第 12781、12787 号另以请求原件登记。其他相应状态号为第 12782 至 12784、12786、12788 至 12798 号。部署及状态记录覆盖原请求全行、元记录全件、输出原件和空错误流，长作业终态另记 [C27][C1800][C4642][C4707][C4751][C4855][C4888][C4889][C4993][C5008][C5009]。
前提与命令底单 C4986 截至第 12796 号后，198 条命令、38 条文件变动。[C4986][C4993] 第 116 项 SSH 是在本机环境说明中找词。未检出破坏性命令。初次扫描误取首个绑定壳为 JSON，原值定位后另版直接指向同一底单，不改检查范围及预期。九次非零包括八次文证和一次本机比较脚本的旧版语法错误，原件保留。长作业的两条在途命令由原请求另补，截点后补本次扫描、两条状态核查、原岗工程订正、文证与台账。底单不展开解释器内部。两次本机临时展示曾对未载入的缓存文稿和未匹配的行取字符串，另一次未载入大壳文本，均限本机展示。按原声明及固定脚本另核，不作现场依据 [C4777][C4828][C4829][C4830][C4831][C4832][C4848][C4856][C4986][C4987][C4988][C4989][C4990][C4991][C4992][C4993][C5009]。
SUPERSEDED-OK ssh_log.py 原站既定渠道，仅用本案正式程序。程序内两处历史目录常量不作访问授权，旧版不适用 [C3895][C4201][C4756]。
SUPERSEDED-OK verify_WF_bundle_k.py 只用作本机首错留证，实际核验取另版 [C4828][C4831]。
SUPERSEDED-OK verify_WF_bundle_k.txt 只用作首错文字依据，实际核验取另版 [C4829][C4832]。
SUPERSEDED-OK scan_coord29k.py 只作原扫描首错证据，另有原始诊断与修订稿，以第二版为准 [C4987][C4989][C4992]。
SUPERSEDED-OK scan_coord29k.txt 只作原扫描首错证据，另有原始诊断与修订稿，以第二版为准 [C4988][C4990][C4993]。
初稿因两份旧扫描件漏注取代关系退回，保留初稿，本文补齐说明 [C4988][C4991][C4993]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3875 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_WOMD_29A_EVIDENCE.md | 7934849f84ef09d9559d1dd019a184446aac8ed7f40762765597c0f86d8ccf2e
C3895 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C4201 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12765_10.4.42.241\meta.json | cbebeea7bdfc069fbb0e933c7e287ae674ad63282a6d0ef9ee059bf00c38c474
C4550 | sha | T5\cl_mainline_second_use_20261226\NOTE_TO_COORDINATOR_SUPP04_AND_SPEED_20261229.md | 3f21254d7968936abd2bb0611b8641bc3346ac274bf3483f3e1fa179ba43f43d
C4557 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_29j.json | b8102c2b05939e8f2653d6db2542d852df6c44804cb83ab60ed0a309c6e142f8
C4576 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_PER_CELL_29J_r3.md | 4304ce4fb78103de7761f95b12bdb7ac6ffa235e7bf4ca9e02f3777006562bfd
C4642 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_29k.json | d71214c20a86139a0b73eda26b78e827433fad3a6558225b796c2f2967587d9f
C4660 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_METER_FIRST_29K.md | 2a35fca11abba2173159cfda3db9c0596c7967e6ad01dd91f3c72a798bd3785f
C4667 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\meter_h.py | d295d70d54061af7c4efbbf2381fb4b89255e173de61ad8403498603508f67ce
C4668 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\measured_next.py | 6417f833ecd36c2951d18c90de47c266aaa4ac932d7d4426549e2c8b9535629b
C4707 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\receive_deploy29k.txt | 51411bfd84c947ac9c8e19eec9bb43240e2de9a0bda7f3610a223437dd311d6c
C4710 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\29k\launch_ab_29k.sh | b71639f37ea9a65fe81e020a7c1f6f1616a041bb63259198ea6bfe8ba1fdd89b
C4719 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\AB_29K_RELEASE.json | 33abf84bdad64c32b8fa2162f59ffbe69ad93556e78ecd529dfa01b9cfbd9884
C4738 | sha | T5\cl_mainline_coord_resume_20261226\takeover\abmeter29k\r4\AB29K01\status.sh | 25076eb91dd744d84c7f5a97fc17614669819919edbd562a379b32f51230287e
C4751 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\verify_DELTA_29K.txt | 827e0bd26e1dcbc860b215c350b64a02fe340822c6cd5772065759129f10b354
C4756 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_AB_WATCH_29K_r2.md | eafa14dd60fc3088e6b47ad51c51799fc346d4b1a31b2693ab31f1ab602e9801
C4769 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12780_10.4.42.241\meta.json | 15a8da59de22ec99bc62d6342191229e17913c7c474842359add7f925812314b
C4770 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12780_10.4.42.241\stdout.txt | 7d44e181628b7535764bac31e5645c4e669d9190326444f8cee1003af08dfd7c
C4774 | sha | T5\cl_mainline_coord_resume_20261226\takeover\abmeter29k\r5\foreground.sh | c46ca527c2f4e19fafdaa1f68d92e289cdb75cf6cf4866e86f0b35aba9aab17b
C4777 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_AB_FOREGROUND_29K_r2.md | 5fa2be8cbdb7d1be5ceb06d35461991fbd645aea168e5a3c1c20b87e476ee6bf
C4783 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29k\worker_wf_k.py | 74247c4156e925360edb918fb63d37317b9647e2861e0a02447ad8def6a44577
C4786 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29k\WF_29K_RUNTIME.tsv | e7c04c383dfe1503ca6dfeb24529d1290af8b709107ea5b17d00416343579a3e
C4787 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29k\measured_wf_k.py | 42e76f7e2d332a869fcd42dccc12dea66d9589c89b4bcdd91c8185ddca308f78
C4793 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\29k\HANDOFF_AB_DOMAIN_29K.md | 743aaf77a47fe24e0393b1ee5e5a341b906817520b452dc3e8a4a15c92403973
C4828 | sha | T5\cl_mainline_coord_resume_20261226\takeover\verify_WF_bundle_k.py | a80ba095ce7060c22c35679c96aab8c02a556fbe84c0deaa0ae9bdc8e2719585
C4829 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\verify_WF_bundle_k.txt | 46b142fbee81c1fb7907b3ce828d5cacaaf3628885daa131a7e62c25da1102f6
C4830 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\WF_verify_compat.diff | af5027143864e8e0dd90b06252e7cd4a30cb7226d2d907017ec30fce370d7a44
C4831 | sha | T5\cl_mainline_coord_resume_20261226\takeover\verify_WF_bundle_k_r2.py | 8628d79d2030005a709eb697d376dedae7fd201014b636e1e3f3ac07401ff250
C4832 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\verify_WF_bundle_k_r2.txt | 835e1b0df88636368afd00f37ce08a826203558c1f5c21bf897688397ad12eb7
C4833 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29k\HANDOFF_WF_29K_r2.md | 83a039cfb483a8ff2039c2308360a48daf49b79734f2e35058a7cb6dc69c2329
C4835 | sha | T5\cl_mainline_coord_resume_20261226\takeover\wfmeter29k\start.sh | d76ad68ffa4339b36f46a7322e21da40f9a6716e5fe5a2ee7ba3174892b225ba
C4836 | sha | T5\cl_mainline_coord_resume_20261226\takeover\wfmeter29k\status.sh | 9283836a05c410c69f7634d3b05176feb2bfaba445c90651e53664130445325a
C4848 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_WF_INSTALL_29K_r2.md | f8fc9f1adfbe9a389d380d279257ba8f74eb2969ef129cd67307c046894a0e63
C4855 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\verify_WF_install_k.txt | a4449560769053b7d357b2f1d8b321dafabc4779e82bfa37bb40f4b8e70c52bf
C4856 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_WF_FRONT_29K.md | 935da7a47a94a11cd19c473d7aa769a662a84acefe8d0183302622c10bbefa19
C4858 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_WF_WATCH_29K.md | 856478ba932acd861f17228f05f14fadeb7cda6e4e7ec02e292bcc2b515fef68
C4888 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12781_10.4.42.241\request.txt | a329c516b92c5d6df0b71dc0d8df7aadc8b9985edf0a1b53028319fe0a5b717b
C4889 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12787_10.4.42.241\request.txt | 548e186785a7f6a86a74dd5780241889c4e2bd324419ea54b6ad0e7e3f28c4c2
C4892 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\ab29k_scope_terminal.sh | 3bf61b322dbd0a937569e4ad3b4c4ca7fd993476d742d99b90faac8dbdd0727f
C4895 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_AB_SCOPE_TERMINAL_29K.md | ea08126992f1640d7b54eba5d901bda8962222d832b7768bd4ba88872790468e
C4913 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12794_10.4.42.241\meta.json | f6886400caae63d5345eee09946f4f719aeee94d46715d3f5be63921bb69751c
C4914 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12794_10.4.42.241\stdout.txt | 44170beed9575de82ee0444b49a1c8747e4c2d4aabad319fdb80b4d5dcc17ecd
C4918 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\P12_scope_29K_02.txt | a74c7aa4e7f679fe5b859bbd11df8de1cd4246ef62465708c44f8a634c0e155c
C4919 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency\HANDOFF_COST_29K.md | eea8174b9a155a9f5753aa18a5344b0339b35cd4f9ed2f662199fcc8af333045
C4920 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency\CLAIMS_HANDOFF_COST_29K.txt | 39364c474b32933a4ffb87c829b02a98986fcfd58587143858ef0c69b60454b2
C4936 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_PC_INNER_BAND_29K.md | 2d912b598e68321797555535956938e4fd3d0c2a7dfbf943b87f6abed91082a1
C4937 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_PC_INNER_BAND_29K.txt | 47d887a77f38d7aa14242d302ea27fed1c30ad01f4189c3320d5f9d8e69a0f28
C4982 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_29K_terminal_pc.py | c2b2f4a05c5d4a84e3672ae11cfed3034ca10e15641b4d589d9ec89d295b0cbd
C4986 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\coord_29k_ops.jsonl | f28f4c6588f185f5e510ca19d259378b9bceac1e8ae484168aba7221bc0f4b7e
C4987 | sha | T5\cl_mainline_coord_resume_20261226\takeover\scan_coord29k.py | 2a394adf6118559756775de3474185371d629110a317f2c06532cffae5da1d0b
C4988 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\scan_coord29k.txt | 0d078d01ec1dbc943558408176763f6ad54fc4be1a96a556087cca2ef4f451eb
C4989 | sha | T5\cl_mainline_coord_resume_20261226\takeover\scan_coord29k_raw.py | 2810593b76d2250d91d95debc879a506fca143c57b9b9c0c1a716923661de446
C4990 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\scan_coord29k_raw.txt | dab4b6580d2f066e225d773d79c5bebf66b52514d156c243318135dfb3311e6f
C4991 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\scan_coord29k_reason.diff | 92e5cd73c8bb39c122fd3fc0e6813e8d77d5e3e2a2637763197ec06260b9c125
C4992 | sha | T5\cl_mainline_coord_resume_20261226\takeover\scan_coord29k_r2.py | 35da80c28f77f641cc09dfd245263772e345cf8ee6f31d5a8479c477aa6afdf4
C4993 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\scan_coord29k_r2.txt | 2a7758ce4e9d7a3a8d1c9f6bd3a74e282b01b321142f53093078a9673ee1c223
C5000 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12797_10.4.42.241\meta.json | 4db67e67a10fb9bce3e268ab4884db7cbf541c21112b00b35db496e19e745f86
C5001 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12797_10.4.42.241\stdout.txt | 3c660654acaffae397ab755861a84fb3ff7b76efca82bdf177794e4dbdbb4cd3
C5004 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12798_10.4.42.241\meta.json | 36884deaea6228f942d81469a622d153c69be6aaa5cca884b1328a0d100c484d
C5005 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12798_10.4.42.241\stdout.txt | 8c22827b2752a42e2252c481c028300a666540f16d36d399d3e19ce87614456b
C5008 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_scope_29K_03.py | 13e5fac867aa7fa2dcd0fbc40522f5ea28cd1a53ed999519885356cf1c500e98
C5009 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\P12_scope_29K_03.txt | 8b46eac05ff4f09425bdc4bbe4ed4b2eccc61d5d4da0f9ba8c7aafc8a71cb009
```
