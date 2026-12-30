# P06　建目录与双卷实测交接 [C5500][C5501][C5510][C5517]
Tier 1 - 本件区分目录创建、采集完整性和临发可用额度。严禁以过期快照推进业务 [C5530][C5531][C5532][C5533]。
Action: none
台北 2026-12-29 10:30。MTR nuPlan 开发 118 原岗。T5/cl1332_mtr_nuplan_118/primary_29a/env_29h/29i。沿第 07 版 research-core、research-analysis 和核对纪律 v4 全文。两笔独立新号各一次，均已报退交还。站端仅写本令指定的目录。没有读业务、日志正文、研究件、真值或封存，没有预约、部署、驻留、评分、外部付费服务或第三次操作 [C13][C27][C1800][C4038][C4200][C5530][C5531][C5532][C5533][C5601][C5602][C5603]。
**两次真实退出均为零。** 第 12773 号五级创建与逐级核回相符。第 12774 号双卷两轮原帧完整。统筹另核该快照的 home 余量低于原线，仍不可作临发凭据。原第 12766 号缺项保留，未补写旧帧 [C5559][C5561][C5563][C5572][C5575][C5576][C5596][C5618][C5619][C5532]。

## 0　第零步和时段 [C4402][C4403][C5500][C5501]
准备单先核相邻文件、填时后摘要及末行，16 项见 step0_dirs.py fd74f2cd10839dfcd7ead1d0d17449d2385cabafb7272778f57fe40a50a9f1b6 [C5523]、records/step0_dirs.txt 1a57a9ac18d2ffc3de6975f05c0e6ce9adc7313eb6a0d105cf6a16c2f33c14f6 [C5524]。前件第 12771 号三处祖先、首缺及清单符合交令。HANDOFF_P06_COMPONENTS_29I.md a0027dae60e89beec915b34fc56154e6f505df6ce7c181379ecf8a2c5611a135 [C5518]、回执 591937afcb76817e0c7f0c6b0ce799fd132aec7c0ae6a259c80680844f9495e6 [C5519]。旧软件和双卷历史另存，目录本身不证明容量 [C5534][C5535][C4360][C4362][C5313][C5599][C4431][C4432][C5059]。
收到统筹指明本版及时段归还，核了 r3 正文、旁件、填时后摘要和末行。step0_make.py 8f27f32d8d310e70078496bb32bdccef1cedc63d99f8cd40c995ec89f6a9d0a8 [C5502]、records/step0_make.txt b79d34010a4ea0be77f367945a1d9a14fb14b3f84c94ea942b155c1564bd9ae9 [C5503]。40 条含 33 个普通摘要、3 个执行件和 4 个验收计划引用。前两稿退件仅核摘要。未见与派发事实相抵的原证，两笔发前分别核原入口、请求字节、身份、时窗和无占用，不见撤回、冲突或未明前件。第 12772 号仅按原令绑定核摘要与统筹原依据 [C5613][C5536][C5537][C5538][C5539][C5540][C5541][C5542][C5543][C5544][C5545][C5546][C5567][C5568][C4411][C4438][C5614][C3895]。

## 1　事前验收及首错 [C4441][C4442][C4443][C4444]
原 PLAN_DIRS_29I.md 填时后 d61bb97eed275559b4a1887869048126388fac1ce2c9bb795b6b1be2dddca296 [C4441]、相邻回执 50d42c94b576838b486ed2c0655a1cc0a21f6c699450e562109042b192e57400 [C4442]、accept_dirs.py 9acaed8fd3fa0714d452d93ece6faf84e1af4a1225964c726bc0c4965a7362d4 [C4443]，首次执行输出 records/accept_dirs.txt 29e718d1fefb22871d39a3a5dfbb09da311603bfc40690cc4741c8d30173fdc3 [C4444]。第 16 至 24 行静核入口、路径、禁列目录和权限。第 25 至 101 行执行原请求正文的内存替身，P1 至 P6 覆盖 18 例，一正十七反符合预期。第三处已有时零创建，争用和空间故障保留两级和四级，最终换件也拒。仅据原证，不再跑 [C5540][C5550][C5551][C5552][C5553][C5554][C5555][C5556][C5610]。
单列 v4 E。原调用器显示语句尾端多一右括号，解析阶段未启动核对脚本。首次输入和原错 records/first_caller_dirs.txt d54489d5b79f1d76192f48070439cb2aed88364bcf7c5c235f595013d68f67e3 [C4445]，原值诊断 diagnose_caller_dirs.py c186788b498fea677a1dd2ff1d7d921e9878339182f935b9dd8e1321e72e37a7 [C5520] 和 records/diagnose_caller_dirs.txt f64f7e821a592998fc1842195f4c3162154c5b5fff47e4416cc7de532690a7c7 [C4446]，原因与逐行差异 CALLER_DIRS_DIFF.txt 27f3eef545433886902f6ce3d5736f11cc1bcd3cd084f20c83fd433fe5f4be03 [C5521]，更正调用器 caller_dirs_r2.mjs 4bdd0145a6adb3a814e46a30c37cdf53ed70e97da69b09c2c6c34003458c3f64 [C5522]。只改该括号，计划、比较脚本、请求字节和预期不动。更正后本机验收仅执行一次，统筹已明核 [C5547][C5548][C4444][C5500][C1800]。

## 2　第一笔，目录创建 [C5500][C5601]
台北 2026-12-29 10:23:12 至 10:23:13，第 12773 号。P06_DIRS_29I.sh 3866 字节 fe96a568145f42de62d375cc8821bb076d4662aaf401d63110372b98457e71f7 [C4430]，终端末行和本机退出 records/return_make.txt 0f39beaf44ccf1c8087c2660016b84ae803daff36e611fe0b59cf06f9d03a3bd [C5508]。原始 request.txt d6e0fe6b31ce97ec6914441d21b919531f4230cfc857709178db729912405b6b [C5504]、stdout.txt f6b01f34de73cad9e8a8b2da30578779eab1a6675a738b147c0b9c3b8a576049 [C5505]、stderr.txt e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 [C5506]、meta.json 895773b0dc3f9ba2da0fce71f83ce6fbf433b7ab1b8790a24587037129b531da [C5507]。本机文本 CRLF 映射与实际发送 LF 字节分别核，真实退零，错误流空 [C5549][C5557][C5558][C5559][C5560][C5601]。
独核 check_make.py df461f20bea01881848d458dd31865d5acf83fcf13ff8110e31a0c3a91d3567a [C5509]，records/check_make.txt 207d3a86c16f9ec96f96a9c9c5662bb26c5c17662d1d03c4ba0033333f7f85fd [C5510]。原帧 CREATED、final，home 一层、evo 两层、控制两层。五级用句柄按 0700 排他建，属主、权限、所属卷、新身份唯一及末核相符。未列目录，不据此担保之后持续为空。两处步骤输出和控制根内 attempt 保留给原业务，不占号 [C5561][C5562][C5563][C5564][C5569][C5607][C5608][C5609][C5610][C5611][C5616][C5321]。

## 3　第二笔，采集与接收 [C5500][C4245][C4246]
只在上笔全部合格后按 r3 新号单发。沿原双卷请求及四个缓冲，复核了一秒间隔与窗口。台北 2026-12-29 10:24:32 至 10:24:33，第 12774 号。P06_DISKS_29I.sh 0c02438c2894dbba19d0899b9324e3fef245dbbfffff92f134457a01669d7d55 [C4230]，终端记录 records/return_measure.txt fef84286adc5877372c2912597e35a5caddaa989789428dec0b5c2770a12660d [C5515]。原始 request.txt 9e62ded4cd1c5ff6a35c6a90518d64d1d351ef4c1eac8a4f88783e802348a441 [C5511]、stdout.txt 3103ec2c80254754bd377cfcb3edb41c848de36061537d92736a14254b064c5b [C5512]、stderr.txt e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 [C5513]、meta.json c508fd2bf2439bdad2067c07dcb8b168d60f341b2b6c3cfe143b8948a5754a3c [C5514]。换行映射、原发送摘要、两流、元记录、真退零和错误流空均已核 [C5565][C5566][C5567][C5568][C5569][C5570][C5571][C5572][C5573][C5574][C5602]。
原始回执核对 check_measure.py 98a9ed2c5f1eee996515b501b042e377d393d242badf5fe09a892d918be761a9 [C5516]、records/check_measure.txt e509b65e70b5e27bdc83a2410ac8a4c8ab75b1f3ad9c01ede011ec26972e2150 [C5517]。实际 OBSERVED，按原模板及原 receive06 的双卷结构函数核两轮，控制卷与 home 同属，evo 独立，两轮身份和两处父目录的卷归属符合，余量字段完整，写扇区均不回退，采样时刻相隔 1002247295 纳秒。只出行政完整性，不出硬件原值，不据此作额度决策 [C5575][C5576][C5577][C5578][C5579][C5580][C5581][C5583][C5612][C5517][C4231][C4606][C4807][C4810][C5046]。
原正式接法仍为 parse_h.py 的 parse_one，给 disks、原标准输出字节、独立认证 proof、原模板、请求和接收源码、原路由和管理模块，合成标记为假。原回执摘要、整帧摘要和包投影摘要三者分开。原持有人提供 receipt、origin、group 和 projection 后才走独立引用比对，最多单路 STRUCTURE_ONLY。本岗未从被验帧生成独立凭据，未声称该接口终收。统筹已另核实际双卷原件 [C4811][C4816][C5582][C5584][C5585][C5586][C5587][C5588][C5615][C5618]。
交件补记按统筹本机独核原件。两轮 home 均 194055577600 字节，距原 200000000000 字节线差 5944422400 字节。evo 两轮均 166962868224 字节。临发须另获即时测量，未清盘、换卷、改线或自行重测。原判定及评分四笔仍须各自批准 [C5700][C5701][C5527][C5622][C5618][C5619][C5620][C5621][C5623][C5624][C5625][C4477][C4494][C5532][C5533]。

## 4　环境独立来源、前提及扫描 [C5617][C1800][C5526]
原部署清单匹配仍不能签包外来源。四个外部模块依 runtime06 的原两处搜索根和 witness 的定位规则。位置观察没有独立签出完整主机、解释器实址与字节、库版本与入口身份。既有行政程序明确要求独立来源。外部普通源码的待审增量单列，不以观察反填预期，日志保管与独核仍由统筹负责 [C4607][C3201][C4406][C3323][C4063][C4293][C4294][C5302][C4800][C4801][C5588][C5589][C5590][C5591][C5592][C5593][C5594][C5595][C5597][C5598][C5618]。
本岗 Codex 同一会话自空目录准备单至实收快照，用 scan_dirs.py 658739b2ef100214f43a4f472d10dc622059ab7d4841b16119d35722aefef05b [C5525]。原样附 records/scan_dirs.txt 7441f6e43d5318081a73488bc6dea5345655b90849ebbbc00e129841b5838409 [C5526]。第 2 至 54 行记录 50 次工具输入及摘要。第 40、46 行两次词面命中都是筛选输出里的 SSH 字样，实发为第 36、41 行的两次调用。第 55 至 167 行逐项列前提、背景、工具，第 168 至 179 行列确切命令、原日志文件及行范围。人工核对无删除、覆盖、驻留或其他破坏性调用。前序交接扫描独存 [C5600][C5601][C5602][C5603][C5604][C5605][C5606][C5315][C5526]。
动态参数及子程序未自动展开，第 180 至 185 行手工补足。原包装器按设计本机编号、追加记录。快照后除本文及文证外，新增第 3 节补记的统筹原单、回执、独核记录、原地板和外部接续第零步，均仅本机，下一单扫描另附。无其他站点动作或以目录遍历推断的缺件 [C5700][C5701][C4477][C4494][C5527][C5603][C5604][C3895]。
SUPERSEDED-OK disks06.py 仅沿 29I 第 1 项与 29H 交接指定的原版核对增量，原收件和既有测试不重做 [C4606]。
SUPERSEDED-OK P06_ENV_29H.in.json 仅沿 29I 第 1 项与 29H 交接指定的原版核对增量，原收件和既有测试不重做 [C4807]。
SUPERSEDED-OK request_h_r2.py 仅沿 29I 第 1 项与 29H 交接指定的原版核对增量，原收件和既有测试不重做 [C4810]。
SUPERSEDED-OK ADMIN06_29D.in.json 仅沿 29I 第 1 项与 29H 交接指定的原版核对增量，原收件和既有测试不重做 [C4406]。
SUPERSEDED-OK parse_h.py 仅沿 29I 第 1 项与 29H 交接指定的原版核对增量，原收件和既有测试不重做 [C4811]。
SUPERSEDED-OK DELTA_AND_PORTS_P06_29H.txt 仅沿 29I 第 1 项与 29H 交接指定的原版核对增量，原收件和既有测试不重做 [C4816]。
SUPERSEDED-OK runtime06.py 仅沿 29I 第 1 项与 29H 交接指定的原版核对增量，原收件和既有测试不重做 [C4607]。
SUPERSEDED-OK witness.py 仅沿 29I 第 1 项与 29H 交接指定的原版核对增量，原收件和既有测试不重做 [C3201]。
SUPERSEDED-OK PREFLIGHT_241.in.json 仅沿 29I 第 1 项与 29H 交接指定的原版核对增量，原收件和既有测试不重做 [C3323]。
SUPERSEDED-OK P09_P06_APPOINTMENTS_29H.md 仅沿 29I 第 1 项与 29H 交接指定的原版核对增量，原收件和既有测试不重做 [C4800]。
SUPERSEDED-OK CLAIMS_P09_P06_APPOINTMENTS_29H.txt 仅沿 29I 第 1 项与 29H 交接指定的原版核对增量，原收件和既有测试不重做 [C4801]。
SUPERSEDED-OK admin_link.py 仅用本轮指定的原部署稿、原接收工程或原日志包装器核历史时点和接口，其他版本不适用 [C5046]。
SUPERSEDED-OK ssh_log.py 仅用本轮指定的原部署稿、原接收工程或原日志包装器核历史时点和接口，其他版本不适用 [C3895]。
SUPERSEDED-OK desk.py 只用本单所引原门槛，未切换入口 [C4494]。
SUPERSEDED-OK scoring_entries.py 只用原软件包所列本机同版源码指认业务职责 [C5321]。
SUPERSEDED-OK receive06.py 只用原 29H 模板绑定的同版双卷接收函数 [C4231]。
```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3895 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C4200 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_resume_29i.json | 1c4b42cccadab2712de105a5409ee88cdf4b39cef7305fd37670d5a1b1574e02
C4230 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\P06_DISKS_29I.sh | 0c02438c2894dbba19d0899b9324e3fef245dbbfffff92f134457a01669d7d55
C4231 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33
C4245 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_DISKS_ORDER_29I_r6.md | ec92bbcb446291b408dd11f1dd1151cb5b95ba450e2f511f4f44ad0341679887
C4246 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_DISKS_ORDER_29I_r6.txt | a65c301a08e8df7706253ba90bb879826d5902dca980497942cc45e0ca0e33b1
C4360 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12771_10.4.42.241\meta.json | 206e781d753c1dd6d5d5fb1b60650e487cce88e1fd84bf8581e4e291b56badf5
C4362 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12771_10.4.42.241\stdout.txt | c8ad8bb3d3693ca796242f871c3e5095a48b0e8f6ef4e6dd1ef75c2e94ce7dae
C4402 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_DIR_PREP_29I.md | e8a973ce41ce1ba99e0dda205e28a2ca32889b346f477b8784185628959855e7
C4403 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_DIR_PREP_29I.txt | 5009e7336a96532cc17d827e875583c8f102ba1288e7ba5d55310038a094f9d5
C4411 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\verify71_72.txt | 40fcf4b2486c0d2a741adc15c04e0b9b67bb37d3fa905db71eb07590a9c75120
C4430 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\P06_DIRS_29I.sh | fe96a568145f42de62d375cc8821bb076d4662aaf401d63110372b98457e71f7
C4431 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\HANDOFF_P06_29I.md | 9ed1b802e8908984c839be4fedad75623c53d69356e0fede90880f1659bae080
C4432 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\CLAIMS_HANDOFF_P06_29I.txt | b3b065f00691050331bc0266c03cea59f003c678e22b2194fe5bd18d1059e7a1
C4438 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\bind_admin29i.txt | ccfe6a630607f4dc2787e9b465bc03013f94d0485e60e867337276109845085d
C4441 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\PLAN_DIRS_29I.md | d61bb97eed275559b4a1887869048126388fac1ce2c9bb795b6b1be2dddca296
C4442 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\CLAIMS_PLAN_DIRS_29I.txt | 50d42c94b576838b486ed2c0655a1cc0a21f6c699450e562109042b192e57400
C4443 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\accept_dirs.py | 9acaed8fd3fa0714d452d93ece6faf84e1af4a1225964c726bc0c4965a7362d4
C4444 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\accept_dirs.txt | 29e718d1fefb22871d39a3a5dfbb09da311603bfc40690cc4741c8d30173fdc3
C4445 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\first_caller_dirs.txt | d54489d5b79f1d76192f48070439cb2aed88364bcf7c5c235f595013d68f67e3
C4446 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\diagnose_caller_dirs.txt | f64f7e821a592998fc1842195f4c3162154c5b5fff47e4416cc7de532690a7c7
C4606 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\disks06.py | 69dc4635ea075d9783c481b89058aa325aa08be87ef5c50d00ea33d4a4bd09b6
C4807 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\P06_ENV_29H.in.json | 0f3327aceb50aac03938b5b317dfecabb396f563c34b39c0a0e66a1fbbacc0fd
C4810 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\request_h_r2.py | 453800cfe5c692501a4ffe39ab4919d5d8cade1f6ba37f4d87bcc12cb6d019f1
C5500 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_CREATE_AND_MEASURE_29I_r3.md | 542f65046bda4f0668b97e1977f55b5846b4a249c82714934cc01346f1c7735a
C5501 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_CREATE_AND_MEASURE_29I_r3.txt | 9195ab7c464caa1c6f839e25f29552df5f908f5699813d4f82aa97e1a070ea7f
C5502 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\step0_make.py | 8f27f32d8d310e70078496bb32bdccef1cedc63d99f8cd40c995ec89f6a9d0a8
C5503 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\step0_make.txt | b79d34010a4ea0be77f367945a1d9a14fb14b3f84c94ea942b155c1564bd9ae9
C5504 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12773_10.4.42.241\request.txt | d6e0fe6b31ce97ec6914441d21b919531f4230cfc857709178db729912405b6b
C5505 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12773_10.4.42.241\stdout.txt | f6b01f34de73cad9e8a8b2da30578779eab1a6675a738b147c0b9c3b8a576049
C5506 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12773_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C5507 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12773_10.4.42.241\meta.json | 895773b0dc3f9ba2da0fce71f83ce6fbf433b7ab1b8790a24587037129b531da
C5508 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\return_make.txt | 0f39beaf44ccf1c8087c2660016b84ae803daff36e611fe0b59cf06f9d03a3bd
C5509 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\check_make.py | df461f20bea01881848d458dd31865d5acf83fcf13ff8110e31a0c3a91d3567a
C5510 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\check_make.txt | 207d3a86c16f9ec96f96a9c9c5662bb26c5c17662d1d03c4ba0033333f7f85fd
C5511 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12774_10.4.42.241\request.txt | 9e62ded4cd1c5ff6a35c6a90518d64d1d351ef4c1eac8a4f88783e802348a441
C5512 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12774_10.4.42.241\stdout.txt | 3103ec2c80254754bd377cfcb3edb41c848de36061537d92736a14254b064c5b
C5513 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12774_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C5514 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12774_10.4.42.241\meta.json | c508fd2bf2439bdad2067c07dcb8b168d60f341b2b6c3cfe143b8948a5754a3c
C5515 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\return_measure.txt | fef84286adc5877372c2912597e35a5caddaa989789428dec0b5c2770a12660d
C4406 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\ADMIN06_29D.in.json | 0c41ca60f6986ca5ac20a2c48c64eb17913abc895096ce0a41030d09849f47a6
C5046 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649
C4811 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\parse_h.py | a59483fb93a49cd89baad4aea0825158c3101b0cd84cb755a8030d0f6af59343
C4816 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\DELTA_AND_PORTS_P06_29H.txt | 0d47ca900911457a5d428d132737af6b94510e7996793d6a05ec145f45d9dbf9
C5516 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\check_measure.py | 98a9ed2c5f1eee996515b501b042e377d393d242badf5fe09a892d918be761a9
C5517 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\check_measure.txt | e509b65e70b5e27bdc83a2410ac8a4c8ab75b1f3ad9c01ede011ec26972e2150
C5518 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\HANDOFF_P06_COMPONENTS_29I.md | a0027dae60e89beec915b34fc56154e6f505df6ce7c181379ecf8a2c5611a135
C5519 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\CLAIMS_HANDOFF_P06_COMPONENTS_29I.txt | 591937afcb76817e0c7f0c6b0ce799fd132aec7c0ae6a259c80680844f9495e6
C5520 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\diagnose_caller_dirs.py | c186788b498fea677a1dd2ff1d7d921e9878339182f935b9dd8e1321e72e37a7
C5521 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\CALLER_DIRS_DIFF.txt | 27f3eef545433886902f6ce3d5736f11cc1bcd3cd084f20c83fd433fe5f4be03
C5522 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\caller_dirs_r2.mjs | 4bdd0145a6adb3a814e46a30c37cdf53ed70e97da69b09c2c6c34003458c3f64
C5523 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\step0_dirs.py | fd74f2cd10839dfcd7ead1d0d17449d2385cabafb7272778f57fe40a50a9f1b6
C5524 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\step0_dirs.txt | 1a57a9ac18d2ffc3de6975f05c0e6ce9adc7313eb6a0d105cf6a16c2f33c14f6
C4063 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_REFERENCE_29H.json | a4b4367f82530c0f6ff421caff600a95711eb88edabf0b9b200f9344614d70b0
C4607 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996
C3201 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158
C3323 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f
C5313 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_c.txt | 0e2bdd9f108ca84d9b0c29219d5e30ac122d32b17a098ca0042de203a242cb7a
C5315 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\scan_c.txt | 6f30cb8ac3999725098e386354211b46ca7c0e592c186027298c3a671de2378b
C4294 | sha | T5\cl_mainline_coord_resume_20261226\takeover\dep29i\records\dep.txt | 4ecf1ce002c233b7230a677d0af90e6931d23abbfbd2345dd2e534fea49f52b7
C5302 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\software_primary29i.txt | 0ff93c0bba3eb695c5c58c69bb44de3df0cbbc3dc45db9f7ccec00ae11762b64
C5059 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_i.txt | df34fe1bc41ffd070a7d449d2efd4f8c18e5254b7d4c339948cc70563893d518
C4800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P09_P06_APPOINTMENTS_29H.md | 11e5dfdad26e64e2c534e6a5564b3bbfc14a4b90cdc5d91b1e5876b5dfbebc35
C4801 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P09_P06_APPOINTMENTS_29H.txt | 73ffed96d256d03e637eca93e0843f8da4b71ec3fd56de67e3f7a14508200f57
C5321 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3
C4293 | sha | T5\cl_mainline_coord_resume_20261226\takeover\dep29i\dep.py | c42a3d7cf24db5ce412a0f36354fd1fedb05fc5740ebe28701a4182050528fe8
C5525 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\scan_dirs.py | 658739b2ef100214f43a4f472d10dc622059ab7d4841b16119d35722aefef05b
C5526 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\scan_dirs.txt | 7441f6e43d5318081a73488bc6dea5345655b90849ebbbc00e129841b5838409
C4477 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\accept_late29i.txt | d1277ec3dce6d22c8eb39777b4c8197d5dd552bcce6fa575cc88448ab8df5b21
C4494 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\desk.py | 8f7bce5743064e9bef0837788967ecf44a54e1e5aad9dc599afb0079e9600baf
C5700 | sha | T5\cl_mainline_coord_resume_20261226\takeover\NEXT_RUNTIME_PRIMARY_29I.md | d8b20984fcd6ff5f6c5e1351d893b7e7d03a41460291acb314881ff354557a96
C5701 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_NEXT_RUNTIME_PRIMARY_29I.txt | b6892363d3d72a8c12b93ac5d68296b3fcce51341115511f897504a50ec3f72b
C5527 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\records\step0_outer.txt | 77710b277f298f9cb93453ddb348fd94e3f51b6ef1f17382896ace9e373c95be
C5530 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_CREATE_AND_MEASURE_29I_r3.md | 4 | contains "时段后生效"
C5531 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_CREATE_AND_MEASURE_29I_r3.md | 5 | contains "逐级排他 0700 建并核回"
C5532 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_CREATE_AND_MEASURE_29I_r3.md | 6 | contains "不得用本次快照当临发额度"
C5533 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_CREATE_AND_MEASURE_29I_r3.md | 7 | contains "P06 四笔另报负责人"
C5534 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\step0_dirs.txt | 10 | contains "count observed 16 expected 16"
C5535 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\step0_dirs.txt | 56 | contains "RESULT: PASS"
C5536 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\step0_make.txt | 6 | contains "order references observed 40 expected 40"
C5537 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\step0_make.txt | 8 | contains "plans observed"
C5538 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\step0_make.txt | 9 | contains "exec observed"
C5539 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\step0_make.txt | 10 | contains "sha observed 33 expected 33"
C5540 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\step0_make.txt | 80 | contains "test count observed 18 expected 18"
C5541 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\step0_make.txt | 96 | contains "five levels observed [1, 2, 2]"
C5542 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\step0_make.txt | 100 | contains "exact writes observed"
C5543 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\step0_make.txt | 110 | contains "later 241 entries observed []"
C5544 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\step0_make.txt | 113 | contains "prior occupation observed False"
C5545 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\step0_make.txt | 117 | contains "within order observed True"
C5546 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\step0_make.txt | 120 | contains "RESULT: PASS"
C5547 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\diagnose_caller_dirs.txt | 7 | contains "SyntaxError: Unexpected token"
C5548 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\diagnose_caller_dirs.txt | 10 | contains "accept_dirs.txt exists False"
C5549 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\accept_dirs.txt | 13 | contains "request byte length 3866"
C5550 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\accept_dirs.txt | 25 | contains "P1-P6 ok exit/state/phase/made/verified observed"
C5551 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\accept_dirs.txt | 58 | contains "'EXISTS', 'preflight', 0, 0"
C5552 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\accept_dirs.txt | 74 | contains "'CONFLICT', 'mkdir', 2, 2"
C5553 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\accept_dirs.txt | 78 | contains "'OS_28', 'mkdir', 4, 4"
C5554 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\accept_dirs.txt | 94 | contains "'CHANGED', 'final', 5, 5"
C5555 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\accept_dirs.txt | 98 | contains "executed in memory observed 18 expected 18"
C5556 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\accept_dirs.txt | 101 | contains "RESULT: PASS"
C5557 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\check_make.txt | 24 | contains "12773 PC text log CRLF representation only observed True"
C5558 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\check_make.txt | 28 | contains "12773 stderr empty observed 0 expected 0"
C5559 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\check_make.txt | 30 | contains "12773 SSH real exit observed (True, 0)"
C5560 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\check_make.txt | 37 | contains "12773 observed clock 2026-12-29T10:23:12+08:00 2026-12-29T10:23:13+08:00"
C5561 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\check_make.txt | 40 | contains "'CREATED', 'final', 'control', 2, 5"
C5562 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\check_make.txt | 45 | contains "identities by role observed"
C5563 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\check_make.txt | 56 | contains "unique observed 5 expected 5"
C5564 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\check_make.txt | 57 | contains "topology observed True expected True"
C5565 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\check_make.txt | 68 | contains "original measurement buffer observed"
C5566 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\check_make.txt | 73 | contains "call and interval observed True"
C5567 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\check_make.txt | 77 | contains "later 241 entries observed []"
C5568 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\check_make.txt | 84 | contains "within r3 observed True"
C5569 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\check_make.txt | 87 | contains "RESULT: PASS"
C5570 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\check_measure.txt | 21 | contains "12774 PC text log CRLF representation only observed True"
C5571 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\check_measure.txt | 25 | contains "12774 stderr empty observed 0 expected 0"
C5572 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\check_measure.txt | 27 | contains "12774 SSH real exit observed (True, 0)"
C5573 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\check_measure.txt | 34 | contains "12774 observed clock 2026-12-29T10:24:32+08:00 2026-12-29T10:24:33+08:00"
C5574 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\check_measure.txt | 38 | contains "distinct sequential calls observed True"
C5575 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\check_measure.txt | 51 | contains "'OBSERVED', None"
C5576 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\check_measure.txt | 55 | contains "checked round count observed 2 expected 2"
C5577 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\check_measure.txt | 56 | contains "control volume from first response observed True"
C5578 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\check_measure.txt | 74 | contains "interval ns observed 1002247295"
C5579 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\check_measure.txt | 75 | contains "counter monotonic both observed True"
C5580 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\check_measure.txt | 78 | contains "RESULT: PASS"
C5581 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\check_measure.py | 229 | contains "checked=receive._disks"
C5582 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 76 | contains "different, authenticated holder"
C5583 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 119 | contains "topology"
C5584 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\parse_h.py | 71 | contains "ref['projection']"
C5585 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\parse_h.py | 82 | contains "STRUCTURE_ONLY"
C5586 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\DELTA_AND_PORTS_P06_29H.txt | 9 | contains "独立认证的 proof"
C5587 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\DELTA_AND_PORTS_P06_29H.txt | 10 | contains "三种摘要各有所指"
C5588 | line | T5\cl_mainline_coord_resume_20261226\takeover\P09_P06_APPOINTMENTS_29H.md | 12 | contains "118 原岗量 241 环境，由统筹独立核"
C5589 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\ADMIN06_29D.in.json | 25 | contains "Independent original environment custodian"
C5590 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 28 | contains "原环境岗在当次实测之外独立确认"
C5591 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 21 | contains "OUTER ="
C5592 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 15 | contains "cl131/formal_s20261007/code"
C5593 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 38 | contains "PathFinder.find_spec"
C5594 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_REFERENCE_29H.json | 102 | contains "external_module_path_real_sha256"
C5595 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 40 | contains "independent_source"
C5596 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_i.txt | 68 | contains "home_parent_missing"
C5597 | line | T5\cl_mainline_coord_resume_20261226\takeover\records\software_primary29i.txt | 55 | contains "expected independent source unverified"
C5598 | line | T5\cl_mainline_coord_resume_20261226\takeover\dep29i\records\dep.txt | 26 | contains "independent external declarations in scope observed 0"
C5599 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_c.txt | 51 | contains "ALL_LISTED_MATCH"
C5600 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\scan_dirs.txt | 54 | contains "call count 50 lexical flags by byte offset"
C5601 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\scan_dirs.txt | 168 | contains "T5 PC actual command C4430"
C5602 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\scan_dirs.txt | 174 | contains "T5 PC actual command C4230"
C5603 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\scan_dirs.txt | 180 | contains "only the two foreground calls shown"
C5604 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\scan_dirs.txt | 184 | contains "Snapshot omits subsequent readback"
C5605 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\scan_dirs.txt | 40 | contains "189186273"
C5606 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\scan_dirs.txt | 46 | contains "189323153"
C5607 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\P06_DIRS_29I.sh | 82 | contains "os.mkdir(name, 0o700, dir_fd=fd)"
C5608 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\P06_DIRS_29I.sh | 87 | contains "stat.S_IMODE(value[3]) == 0o700"
C5609 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\P06_DIRS_29I.sh | 92 | contains "stable()"
C5610 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\accept_dirs.txt | 22 | contains "added enumeration observed False"
C5611 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\scoring_entries.py | 89 | contains "primary.mkdir()"
C5612 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\disks06.py | 144 | contains "device_change"
C5613 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\step0_make.txt | 2 | contains "last observed RESULT: PASS"
C5614 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\step0_make.txt | 93 | contains "ALL_LISTED_MATCH"
C5615 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\check_measure.txt | 76 | contains "independent reference remains with coordinator"
C5616 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_CREATE_AND_MEASURE_29I_r3.md | 5 | contains "控制根内 attempt 均禁止预建"
C5617 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_DIR_PREP_29I.md | 6 | contains "并备外部程序既有来源"
C5618 | line | T5\cl_mainline_coord_resume_20261226\takeover\NEXT_RUNTIME_PRIMARY_29I.md | 5 | contains "第 12773 和 12774 号原件已由我独核"
C5619 | line | T5\cl_mainline_coord_resume_20261226\takeover\records\accept_late29i.txt | 132 | contains "home deficit bytes 5944422400"
C5620 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\desk.py | 26 | contains "200_000_000_000"
C5621 | line | T5\cl_mainline_coord_resume_20261226\takeover\records\accept_late29i.txt | 126 | contains "sample home free bytes 194055577600"
C5622 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\records\step0_outer.txt | 73 | contains "RESULT: PASS"
C5623 | line | T5\cl_mainline_coord_resume_20261226\takeover\records\accept_late29i.txt | 121 | contains "sample evo free bytes 166962868224"
C5624 | line | T5\cl_mainline_coord_resume_20261226\takeover\records\accept_late29i.txt | 114 | contains "sample home free bytes 194055577600"
C5625 | line | T5\cl_mainline_coord_resume_20261226\takeover\records\accept_late29i.txt | 109 | contains "sample evo free bytes 166962868224"
```
