# P12　首批两格接模拟拟合 [C4047][C4144][C4121]
Tier 1 - 仅本机普通代码与纯合成，无实物或站点。原审批范围、首批顺序及四处更正不变 [C4038][C1800]。
Action: none
台北 2026-12-29 01:49。241 第 12764 号连接超时。两格新读取器已接入共用程序的投影段，合成正反例通过。仅证明交接，不覆盖原域、正式拟合、现场认证或读取。原生产和合成要分开。共同目标只由共用侧给，格内同窗三颗用同一份，不许在接头内另造每颗目标。以下两项各自执行，不等对方 [C4031][C4034][C4057][C4130][C4131][C4132][C3875]。
1. Wayformer WOMD 原岗。在原岗本机 p12_29h 下另建 fit_h。接原 C4144 第三节已核的真实拟合计算部分和 C4081 投影、共用模拟目标接口。先交原生误差与折外校准、原折与速度层、训练与全窗效用支持集的实际适配，再接原有选参和物理动作返回。只取 P12 已定拟合所需运算，不调用旧整入口、N4、可用性门或原评分，不为此加取其他轨迹。原程序依赖未分开的仅接纯函数，缺项列明。用小规模二维人工例核不同支持、折排除和全窗分母，独立预期，不将缩量当生产。与共用岗的分界是本岗还原本格原拟合输入和模拟拟合量，共用岗承接下游机制、重抽及计量 [C4144][C4145][C4110][C4057][C4081][C3875]。
2. AutoBot CL436 原岗。先收完已接的两组支持交接，不重复，按本格原消费定义接同一投影与同一模拟目标的校准和拟合。保留全窗和稀疏特征各自的支持，若某个拟合程序确需该列且无历史定义，报该处未接，不能删窗、用别的列顶替或擅填。先交独立能接部分。限原 p12_29h 下另建 fit_h。旧件保留。第三颗须核首读内容绑定，签收手续仍不挡 [C4121][C4122][C4108][C4081][C4057][C4038]。
两岗只用各自交接文件中已点名的本机普通源码、原合同、程序及人工验收用例。各自按核对纪律 v4 全文及两技能第 07 版、第零步。增量先定独立预期和反例，首证、差异、验收、前提和命令扫描按原单。工程问题同范围继续修、保留首次记录和原科学判据，碰标签或名单外停报。不开真实账本、历史数据、日志正文、混存件、限制件或封存，禁止接站、真实拟合、评分和推送。只交程序、行政依据和未接处 [C1800][C27][C4038][C4047]。

```claims
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3875 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_WOMD_29A_EVIDENCE.md | 7934849f84ef09d9559d1dd019a184446aac8ed7f40762765597c0f86d8ccf2e
C4031 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12764_10.4.42.241\meta.json | 75b46f9ff5d52becc2378b9f39392f76a42323cb0428b70f45a4cc9599e4beef
C4034 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12764_10.4.42.241\stderr.txt | bb0345f43f523ffc668f9895a4a7b01889896089719131337b4828be10c7a9f8
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C4047 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_FIRST_PAIR_29H.md | fa2f07285bed93a8f79b7abe57d12fbae792fe13637dd714ca44af7493f14067
C4057 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\CONTRACT_P12_29H.md | 9c3cc4afb200d7ad3a3cbc116c3542cc02dc19796b7bc67e122e2c0f8aa24b4c
C4081 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\intake_h.py | 6fc0c1417b226d50b2d924c97a7ab8020e61695eae4dc2c803992d355b5a34bf
C4108 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\autobot_p12.py | 491c2e24c3e9db752ea0a43b7bd7742f17b64ae05486bab8bc7c12d9f9d5d365
C4110 | sha | T5\cl1328_wf_origin\p12_29h\wf29h.py | 9248866451221e91371a317767aad9471fd6f260e9839745b52af7147d6fb85f
C4121 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\HANDOFF_AB_P12_29H.md | 2cfd093645709ea712a01cc58f413a453304985e6adfff5649adf2cbb6d1c98b
C4122 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\CLAIMS_HANDOFF_AB_P12_29H.txt | 3fd1b7a690d4869aaa653111c50e2deae0f973daa48e01d666f72fa91f2de55b
C4130 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_two_ports_29h.py | cffd7a9e92316383dfb7456519e35ec0f94596c007874f6e4842f701b45ce085
C4131 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\p12_two_ports_29h.txt | b7e76c6b83411bb5bb900ccfde3c80ef3853aa1a961e57d035e266fd175b5dab
C4132 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\p12_two_ports_plan_29h.txt | 3406bc95052f35ad7201735efd90d3f1724aebf456161623bc2673547b43e637
C4144 | sha | T5\cl1328_wf_origin\p12_29h\HANDOFF_WF_P12_29H.md | 4e9a3b2e10aba70da6918902a49cb1da5b92f86ca157db34df548ead2fff73e9
C4145 | sha | T5\cl1328_wf_origin\p12_29h\CLAIMS_HANDOFF_WF_P12_29H.txt | 343d08c791681dd2617913f8dcdf6110200047c2d60bdba9f863ecbd4ff3f3c5
```
