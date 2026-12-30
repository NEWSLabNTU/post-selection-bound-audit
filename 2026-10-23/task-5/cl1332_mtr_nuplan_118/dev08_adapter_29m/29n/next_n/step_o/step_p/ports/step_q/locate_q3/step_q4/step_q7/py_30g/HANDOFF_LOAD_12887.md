# P06　第 12887 号原环境软件装载交接 [C4600][C4601][C4612][C4614]
Tier 1 - 仅软件，本单已用，实退后归还共用短口 [C4650][C4652][C4676][C4572]。
Action: none
台北 2026-12-30 12:07。原程序核得指定库入口及二十五个实际加载的扩展与原范围相符。业务和签发未办 [C4691][C4685][C4688][C4717][C4613]。

## 第 0 步　原令、交口及唯一性 [C4600][C4601][C4602][C4603]
沿第七版 research-core、research-analysis 和核对纪律 v4。相邻回执存在，末行 PASS、填时正文及收件两摘要相符。核二十五件，其中六对正式件和相邻回执。计划标识按原第三十三行识别。原候选、接收器、入口索引、发行物路径和摘要采纳范围及预定演练相符，解释器与前单已定文件相同。原交接仅说明身份和本机手例，本单授权独立软件检查。未见与原批用途、先后和权限矛盾的证据 [C7012][C7013][C7014][C7015][C7234][C7235][C7300][C7646][C4655][C4656][C4604][C4605][C4657][C4658][C4659][C4654][C4606][C4607][C4660][C4661][C4666][C4667][C8480][C8481][C8310][C8311][C8300][C8301][C8383][C8384][C8391][C8497][C8498][C4422][C4716]。
台北 2026-12-30 12:00:58 原统筹确认 CL812 第 12886 号退还并实名交口，一小时时窗内受理。发前只列共用日志目录的编号名称，下一号 12887 未占，本会话本轮未见相同命令已用、在途或撤回。原 T5 命令、索引、包装器及接收器一致，按原令第七行前台一次。按原设计，包装器在本机新建编号目录并追加索引，站上请求首句设备帮助弃流，屏蔽显卡计算。未发其他站端命令 [C4650][C4651][C4668][C4669][C4670][C4671][C4672][C4673][C4674][C4675][C4608][C4609][C7189][C8491][C8492][C8493][C4694][C4739][C4703][C4704][C4705][C4750][C4751][C4752][C4571]。

## 1　实退及可用证据 [C4610][C4611][C4612][C4613]
- 原元记录为台北十二月三十日 12:01:47 至 12:01:48，现场和包装器均退出 0，错误流空。12:01:56 在本会话报号交还。第 12887 号记录只用一次，未重新装载或取样 [C4614][C4617][C4676][C4678][C4679][C4680][C4682][C4683][C4571][C4572]。
- 发出的是 P06_LOAD_F.sh，SHA-256 为 8fdf03e63646fb3463a337341b5b12de4fa88a2a482d19c0493e1f3aa6ebb04c。本机保存请求按原包装器换行核，未把本机副本的摘要当成发送摘要。原号目录为 T5/cl131_post_seed2_tools/phase_b/ssh_log/12887_10.4.42.241。meta.json 第 1 至 10 行，request.txt 第 1 至 156 行，stdout.txt 第 1 行，stderr.txt 零字节。原前台命令、回显及退出见 records/terminal_load_g.json [C7189][C8491][C4614][C4615][C4616][C4617][C4610][C4677][C4681][C4682][C4683][C4729][C4730][C4731][C4732][C4733]。
- 原 stdout.txt 的 SHA-256 为 3d8f4fd8bd0fbf9c00717d9dee924785c8eb1a8ceaddf1a45c30035b1724a287。原接收器核过唯一规范行、完整契约和实际装载集合摘要。内层 observed 字段见 records/receive_load_g.txt 第 55 行。交下游的收件记录为 records/RECEIVED_12887.json，SHA-256 为 0088c79cb6fa2eea29cb1544a645fd44b8b8dc2b4e9585a8b5508a8752575385。原输出与收件记录的用途分别是实证和索引 [C4616][C4613][C4612][C4692][C4693][C4685][C4686][C4687][C4690][C4713][C4714]。
- 原锁主机、解释器实址与文件摘要、CPython 3.10 正式版条件、h5py 3.16.0 入口、扩展的路径、装载器与字节，以及 File、Dataset、HardLink 的接口身份相符。补丁名由原解释器交接单列，装载帧没有新增补丁号。只核软件接口身份，未构造数据文件对象 [C8491][C8492][C4607][C4662][C4666][C4706][C4707][C4708][C4709][C4710][C4718][C4719][C4720][C4746][C4747][C4748][C4749][C4737][C4685][C4424][C4425]。
- 实载二十五项。必需二十项全部载入，按条件的 h5py._npystrings、h5py._proxy、h5py.defs、h5py.h5ac、h5py.utils 五项也全部实载并核对，无名单外项。按实载从既定清单选期望，未将最低样例替换为实测预期 [C4663][C4664][C4665][C4684][C4685][C4689][C4691][C4696][C4698][C4721][C4722][C4723][C4713]。
- 版本岗可把本号作为开发 06 和 07 共用软件的独立装载凭据。各自业务进程的真实装载、原有前后关系、部署、权限和独立投影核准仍各依原令。此号无数据访问、判定、评分或变更权限，未核整个环境或传递依赖 [C4652][C4653][C4697][C4698][C4715][C4717][C4738][C4688][C4734][C8493]。

## 2　验收计划与原始结果 [C4654][C8497][C8498]
原候选第 20 至 23 行所述计划、手例、首错和后续有效结果一并复用。原装载请求和 receive_f.py 已绑定，后者 SHA-256 为 be0ede484c68f1cd51438e336a65a56fa41e1ea947b882af02b90409a109e63f。原演练未重跑。发后由本机 receive_load_g.py 传原字节及一小时起止给原接收器。原始观察与预期见 records/receive_load_g.txt。四件绑定文件发后摘要未变 [C8491][C8492][C4701][C4702][C4700][C4699][C4695][C4711][C4611][C4612][C4740][C4741][C4742][C4743][C4744][C4693]。

|沿用性质及原程序 [C4654][C8492]|预期和来源 [C4652][C4653]|原须过例 [C4699]|原单改拒例 [C4699]|
|---|---|---|---|
|装载范围 receive_f.py [C8492][C4721][C4722]|实载覆盖必需且不越原清单 [C4696][C4698]|恰好最低集合或另加已准成员 [C4699]|去一必需成员 [C4699]|
|装载身份 P06_LOAD_F.sh 及 receive_f.py [C8491][C8492][C4706][C4707]|入口、扩展、解释器及接口与原发行及实址相同 [C4716][C4723][C4724][C4725][C4735][C4736]|原规范行 [C4699]|换一个扩展摘要 [C4699]|
|收件 receive_f.py [C8492][C4711]|同号同请求、规范单行、双退零、错误空、回显相符 [C4695][C4712][C4713][C4726][C4727][C4728]|原模拟外壳 [C4699]|只改外退 [C4699]|

## 3　前提文件与破坏性命令扫描 [C4620][C4621]
本轮原样附 records/scan_g.txt，来自 scan_g.py 仅读本会话 Codex JSONL 第 35035 至 35443 行。命令 60 条、工具调用 53 条、编辑 17 项，各类事件有重叠，无未解析行。第 143 行词项命中，早一单交接尾部和扫描文本仅为文字。实际共用口命令只有会话第 35397 行，归属另行绑定的装载单。未见删除、停进程或追加站端命令 [C4620][C4621][C4570][C4571][C4572][C4573][C4574][C4575][C4576][C4578][C4579][C4600][C4601]。
前提逐行标在原扫描第 148 至 254 行，按交接和节号分列，动态文件按脚本补列。提及文件名不等于实际打开。截点后手补扫描脚本自身执行、存原输出和查摘要，编制解释器及装载两份交接、取摘要、原门按设计读取引证、填时并写各自回执和原输出。扫描不覆盖系统库内部、内存编辑及其他会话，不据此判断主机上其他工作 [C4620][C4621][C4573][C4575][C4578][C7012]。
前提补列为本号原目录四件和原前台记录、独占时段原消息、同一会话归还消息。原命令与时点逐项见第一节及扫描第 121、122、145 行。既有第 12875 号仅用原本机资料。未有本单应交而未得的原流。批准范围外的同进程见证和授权不在本单内 [C4610][C4614][C4615][C4616][C4617][C4668][C4671][C4571][C4572][C4576][C8223][C8224][C4697][C4738]。

SUPERSEDED-OK P06_LOAD_30G.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C4600]。
SUPERSEDED-OK CLAIMS_P06_LOAD_30G.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4601]。
SUPERSEDED-OK receive_load_g.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4612]。
SUPERSEDED-OK meta.json 不同号的时点及退出分别引用 [C8224][C4614]。
SUPERSEDED-OK RECEIVED_12887.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C4613]。
SUPERSEDED-OK zero_load_g.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4602]。
SUPERSEDED-OK zero_load_g.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4603]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 只引用本单指定原版及其对应角色，旧许可不沿用 [C7013]。
SUPERSEDED-OK OWNER_1308_20261226.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7014]。
SUPERSEDED-OK owner_primary29h.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C7015]。
SUPERSEDED-OK ASK_P09_CG_DEV_ONLY_29O_r3.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7234]。
SUPERSEDED-OK CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r3.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7235]。
SUPERSEDED-OK owner_primary_29n.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C7300]。
SUPERSEDED-OK ACCESS_A.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7646]。
SUPERSEDED-OK prep_load_g.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4604]。
SUPERSEDED-OK prep_load_g.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4605]。
SUPERSEDED-OK preflight_load_g.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4606]。
SUPERSEDED-OK preflight_load_g.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4607]。
SUPERSEDED-OK P06_P09_SOFTWARE_30G.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C8480]。
SUPERSEDED-OK CLAIMS_P06_P09_SOFTWARE_30G.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C8481]。
SUPERSEDED-OK P06_CLOSURE_29Q7.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C8310]。
SUPERSEDED-OK CLAIMS_P06_CLOSURE_29Q7.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C8311]。
SUPERSEDED-OK HANDOFF_ID7.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C8300]。
SUPERSEDED-OK CLAIMS_HANDOFF_ID7.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C8301]。
SUPERSEDED-OK HANDOFF_H5PY_30E.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C8383]。
SUPERSEDED-OK CLAIMS_HANDOFF_H5PY_30E.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C8384]。
SUPERSEDED-OK h5py_release_adoption30e.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C8391]。
SUPERSEDED-OK HANDOFF_P06_LOAD_30F.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C8497]。
SUPERSEDED-OK CLAIMS_HANDOFF_P06_LOAD_30F.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C8498]。
SUPERSEDED-OK PYTHON_30G.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C4422]。
SUPERSEDED-OK slot_g.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4608]。
SUPERSEDED-OK slot_g.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4609]。
SUPERSEDED-OK ssh_log.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C7189]。
SUPERSEDED-OK P06_LOAD_F.sh 只引用本单指定原版及其对应角色，旧许可不沿用 [C8491]。
SUPERSEDED-OK receive_f.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C8492]。
SUPERSEDED-OK CONTACT_F.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C8493]。
SUPERSEDED-OK terminal_load_g.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C4610]。
SUPERSEDED-OK receive_load_g.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4611]。
SUPERSEDED-OK stderr.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4617]。
SUPERSEDED-OK request.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4615]。
SUPERSEDED-OK stdout.txt 既有身份与本次装载各自保留 [C8223][C4616]。
SUPERSEDED-OK HANDOFF_PYTHON_30G.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C4424]。
SUPERSEDED-OK CLAIMS_HANDOFF_PYTHON_30G.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4425]。
SUPERSEDED-OK scan_g.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4620]。
SUPERSEDED-OK scan_g.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4621]。

```claims
C4600 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_LOAD_30G.md | 21f52463aa31090648cdbca35117aef094c2037437c631aa9472d7d623c85126
C4601 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_LOAD_30G.txt | a7c6bca541e2d315f7a237dc0a3fc675b8d07d2e63dbb8a481b3daac67f085a9
C4612 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_load_g.txt | 0be8ef06359dd740ecb24a1b9aab45ef165d35a34de1ac73b54f768b19764ad9
C4614 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12887_10.4.42.241\meta.json | 9a032260d61408d8a1d8e8ff53c0b88d19b2a469b9d80d9b3a9c744ba958f7ed
C4650 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_LOAD_30G.md | 4 | contains "本人实名交出共用短口起一小时内"
C4652 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_LOAD_30G.md | 9 | contains "二十项必需"
C4676 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_load_g.txt | 25 | contains "CLOCK"
C4572 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_g.txt | 122 | contains "RETURNED 35401"
C4691 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_load_g.txt | 54 | contains "loaded 25 required present 20 of 20"
C4685 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_load_g.txt | 47 | contains "canonical observed= True"
C4688 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_load_g.txt | 50 | contains "no permission observed= [False, False]"
C4717 | line | T5\cl_mainline_coord_resume_20261226\takeover\records\h5py_release_adoption30e.txt | 6 | contains "Only loaded subset"
C4613 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\RECEIVED_12887.json | 0088c79cb6fa2eea29cb1544a645fd44b8b8dc2b4e9585a8b5508a8752575385
C4602 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\zero_load_g.py | f83858e24f77839a1600dcbdcb406bc915e4eef10c4073ef6386b86293b8e4a5
C4603 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\zero_load_g.txt | 34805cdd508d8329821a36af2e3c79d2cb5e2a816cd20f0175281e6195131d17
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7015 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C7234 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ASK_P09_CG_DEV_ONLY_29O_r3.md | b6b497b739a36c5590b3367bf5b02e11d7f61c362e175054b46e03121ef3d370
C7235 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r3.txt | ba334d55518e17a73c747e7acfc270852c80a5f33fb8d5ba9688a1f71af96d92
C7300 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary_29n.json | 4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b
C7646 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\ACCESS_A.txt | 5b003895816db153180282b618afc78674f3335c393c6496a5adbbc3044af992
C4655 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\zero_load_g.txt | 4 | contains "RESULT: PASS"
C4656 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\zero_load_g.txt | 6 | contains "recorded SHA"
C4604 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\prep_load_g.py | 01526f9c95b24ec016ca28af44c491e3a455259cfaeee5e3c41e59664ae3bb6e
C4605 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\prep_load_g.txt | 4807ced393b09899279f66853e6354faf1ff65ebd6ff627fa9b0d50f60704ab0
C4657 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\prep_load_g.txt | 9 | contains "file count observed= 25"
C4658 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\prep_load_g.txt | 10 | contains "non-file plan observed= True"
C4659 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\prep_load_g.txt | 637 | contains "RESULT: PASS"
C4654 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_LOAD_30G.md | 33 | contains "P06_H5PY_LOAD_30F.P1-P3"
C4606 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\preflight_load_g.py | b2f965ce846fe42ae0e8f90bfed5d1a3930f1919aeff71f619d7efc18743fcb8
C4607 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\preflight_load_g.txt | 19962487aa7abec5f383a99b4b256e0caef20ce0fdfe1fe3a70c068596109d36
C4660 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\preflight_load_g.txt | 57 | contains "embedded same as receiver observed= True"
C4661 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\preflight_load_g.txt | 61 | contains "wheel published"
C4666 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\preflight_load_g.txt | 68 | contains "interpreter file and host"
C4667 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\preflight_load_g.txt | 78 | contains "RESULT: PASS"
C8480 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_SOFTWARE_30G.md | d6cd1cd4cd10039b32c92e86746c0728280ef9183c5a45af555eb582f398ca16
C8481 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_P09_SOFTWARE_30G.txt | dba921a302bcca24c3f8da2cbb1d982d3ea7f5a3b8e970664085bc59acc5bb5e
C8310 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_CLOSURE_29Q7.md | 889e2c960834cd95bb0f383e08ab9b23cc0d1e27f14bc1367b07a571e8fa8abf
C8311 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_CLOSURE_29Q7.txt | 3051fcae3fe53e1f4c8bb995310487a88debe97505f87c093aef0f2be7b3df9d
C8300 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\HANDOFF_ID7.md | ddb43e1388aec08082a1bf4af3e59b2a6ea5b9ed4e22d030ec8475219cb42c65
C8301 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\CLAIMS_HANDOFF_ID7.txt | 989a87b4623fccab58cda961b991425864336170a7cb5295c9f44f7b084f2d8d
C8383 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\HANDOFF_H5PY_30E.md | 90a413a0fe20690eaec6cd12d5de49a90878f3ed30bf44570a430ff19685f52b
C8384 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\CLAIMS_HANDOFF_H5PY_30E.txt | 9fabe0c44b8b5dcffe28d2c48ce1177f3029be209d7675b3006bc027eec3d053
C8391 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\h5py_release_adoption30e.txt | e12e867a6cb75814b97a0e1a6542f996a479bf76223ba9a2fa0704132508e3e6
C8497 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\HANDOFF_P06_LOAD_30F.md | ff286ff87018df6005e4b1da6bab40e7151bd555533aefb75a296f78f85f7080
C8498 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\CLAIMS_HANDOFF_P06_LOAD_30F.txt | f0c56e65c69710f0d811607f244406c55b36d64c2b3b6ddd66f7ba2b103de853
C4422 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\PYTHON_30G.json | 8d1183d28bce486c1398ca959016365772be522c8c1fb213c641f0696c0bda1c
C4716 | line | T5\cl_mainline_coord_resume_20261226\takeover\records\h5py_release_adoption30e.txt | 3 | contains "path and digest allowlist only"
C4651 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_LOAD_30G.md | 7 | contains "P06_LOAD_F.sh --timeout 90"
C4668 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\slot_g.txt | 24 | contains "HANDOFF 35377"
C4669 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\slot_g.txt | 27 | contains "same prior command events observed= []"
C4670 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\slot_g.txt | 29 | contains "#12886"
C4671 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\slot_g.txt | 31 | contains "WINDOW"
C4672 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\slot_g.txt | 33 | contains "12887"
C4673 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\slot_g.txt | 34 | contains "number unoccupied observed= False"
C4674 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\slot_g.txt | 41 | contains "READY 12887"
C4675 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\slot_g.txt | 43 | contains "RESULT: PASS"
C4608 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\slot_g.py | 1e7634dd776740f838ff6b3077fba2b5ad2f9dcd1136ac910a037e8c12096fc0
C4609 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\slot_g.txt | a034cf3823a5ae5aef6948ed4f8f3e5023ca6560b0426754145565db1aed0686
C7189 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C8491 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\P06_LOAD_F.sh | 8fdf03e63646fb3463a337341b5b12de4fa88a2a482d19c0493e1f3aa6ebb04c
C8492 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\receive_f.py | be0ede484c68f1cd51438e336a65a56fa41e1ea947b882af02b90409a109e63f
C8493 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\CONTACT_F.json | f06c912901859799eb5e051b5db0dd93e1d3ca8ab4bdac5b4605d06d65ab0b74
C4694 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\HANDOFF_P06_LOAD_30F.md | 12 | contains "P06_LOAD_F.sh"
C4739 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\receive_f.py | 50 | contains "P06_LOAD_F.sh"
C4703 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\P06_LOAD_F.sh | 1 | contains "nvidia-smi --help"
C4704 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\P06_LOAD_F.sh | 2 | contains "CUDA_VISIBLE_DEVICES="
C4705 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\P06_LOAD_F.sh | 4 | contains "bin/python3.10 -IBS"
C4750 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\slot_g.txt | 37 | contains "request observed="
C4751 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\slot_g.txt | 38 | contains "receiver observed="
C4752 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\slot_g.txt | 36 | contains "wrapper observed="
C4571 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_g.txt | 121 | contains "P06_LOAD_F.sh"
C4610 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\terminal_load_g.json | 11db6633c64a5cdd97caa486e39220c915dfab4c5f469a1779332ab2c604b3a1
C4611 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\receive_load_g.py | 45d5352bc65271ea64baa402b59abf2873c39da77ce996d9d6c663b39f48e375
C4617 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12887_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C4678 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_load_g.txt | 35 | contains "window observed= True"
C4679 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_load_g.txt | 37 | contains "wrapper exit observed= 0"
C4680 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_load_g.txt | 38 | contains "real exit observed= 0"
C4682 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_load_g.txt | 43 | contains "error size observed= 0"
C4683 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_load_g.txt | 44 | contains "terminal observed="
C4615 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12887_10.4.42.241\request.txt | 9b54917dd206f740b2af812db987ecf38389134dafc98f06985163b91cb07c81
C4616 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12887_10.4.42.241\stdout.txt | 3d8f4fd8bd0fbf9c00717d9dee924785c8eb1a8ceaddf1a45c30035b1724a287
C4677 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_load_g.txt | 26 | contains "archive same original request observed= True"
C4681 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_load_g.txt | 39 | contains "sent observed="
C4729 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\receive_f.py | 91 | contains "saved copy"
C4730 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_load_g.txt | 20 | contains "lines 156"
C4731 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_load_g.txt | 22 | contains "lines 1 bytes 527"
C4732 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_load_g.txt | 24 | contains "lines 0 bytes 0"
C4733 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_load_g.txt | 18 | contains "lines 10"
C4692 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_load_g.txt | 55 | contains "ADMIN observed"
C4693 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_load_g.txt | 65 | contains "RESULT: PASS"
C4686 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_load_g.txt | 48 | contains "contract observed="
C4687 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_load_g.txt | 49 | contains "projection basis observed="
C4690 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_load_g.txt | 53 | contains "one row observed= 1"
C4713 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\receive_f.py | 106 | contains "raw == expected"
C4714 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\receive_f.py | 114 | contains "authorization=False"
C4662 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\preflight_load_g.txt | 62 | contains "3.16.0"
C4706 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\P06_LOAD_F.sh | 73 | contains "row == expected_row"
C4707 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\P06_LOAD_F.sh | 84 | contains "__file__"
C4708 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\P06_LOAD_F.sh | 124 | contains "guard.seen == set(rows)"
C4709 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\P06_LOAD_F.sh | 136 | contains "/proc/self/exe"
C4710 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\P06_LOAD_F.sh | 144 | contains "importlib.import_module"
C4718 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\preflight_load_g.txt | 53 | contains "HardLink"
C4719 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\P06_LOAD_F.sh | 125 | contains "__module__"
C4720 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\P06_LOAD_F.sh | 133 | contains "releaselevel"
C4746 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\P06_LOAD_F.sh | 37 | contains "native"
C4747 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\P06_LOAD_F.sh | 38 | contains "version"
C4748 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\P06_LOAD_F.sh | 39 | contains "api"
C4749 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\P06_LOAD_F.sh | 40 | contains "host/exe"
C4737 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\receive_f.py | 40 | contains "P06_H5PY_LOAD_30F"
C4424 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\HANDOFF_PYTHON_30G.md | 1932ca1211a7ef28e90c9faeea0dfc7e75fa33b797288842c8c6fd363b93e4b5
C4425 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\CLAIMS_HANDOFF_PYTHON_30G.txt | 22ec4aeb2653b75e21b97c2e83f348bf70eb7ccc3fc130845e481b7453fa7f15
C4663 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\preflight_load_g.txt | 63 | contains "required count observed= 20"
C4664 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\preflight_load_g.txt | 64 | contains "available count observed= 25"
C4665 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\preflight_load_g.txt | 65 | contains "h5py._npystrings"
C4684 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_load_g.txt | 45 | contains "h5py.h5ac"
C4689 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_load_g.txt | 52 | contains "unlisted observed= []"
C4696 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\HANDOFF_P06_LOAD_30F.md | 14 | contains "minimum_frame"
C4698 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\HANDOFF_P06_LOAD_30F.md | 17 | contains "必需下限"
C4721 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\receive_f.py | 26 | contains "required"
C4722 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\receive_f.py | 27 | contains "unlisted"
C4723 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\receive_f.py | 35 | contains "native"
C4653 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_LOAD_30G.md | 10 | contains "错误"
C4697 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\HANDOFF_P06_LOAD_30F.md | 16 | contains "前序约束"
C4715 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\receive_f.py | 118 | contains "external_pin"
C4738 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\HANDOFF_P06_LOAD_30F.md | 15 | contains "独立针"
C4734 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\P06_LOAD_F.sh | 43 | contains "authorization=False"
C4701 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\HANDOFF_P06_LOAD_30F.md | 20 | contains "Windows"
C4702 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\HANDOFF_P06_LOAD_30F.md | 21 | contains "原拒原件保留"
C4700 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\HANDOFF_P06_LOAD_30F.md | 22 | contains "有效结果"
C4699 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\HANDOFF_P06_LOAD_30F.md | 23 | contains "十四个单改拒例"
C4695 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\HANDOFF_P06_LOAD_30F.md | 13 | contains "原前台"
C4711 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\receive_f.py | 69 | contains "def receive"
C4740 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_load_g.txt | 59 | contains "after C8491"
C4741 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_load_g.txt | 60 | contains "after C8492"
C4742 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_load_g.txt | 61 | contains "after C8493"
C4743 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_load_g.txt | 62 | contains "after C7189"
C4744 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_load_g.txt | 64 | contains "script after"
C4724 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\receive_f.py | 37 | contains "api"
C4725 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\receive_f.py | 38 | contains "host/exe"
C4735 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\receive_f.py | 34 | contains "entry"
C4736 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\receive_f.py | 36 | contains "version"
C4712 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\receive_f.py | 97 | contains "terminal"
C4726 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\receive_f.py | 88 | contains "wrapper exit"
C4727 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\receive_f.py | 89 | contains "real exit"
C4728 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\receive_f.py | 95 | contains "error size"
C4620 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\scan_g.py | 58f81a10f6e2468f539cc22eb1ef0949a0e8d0f89cf9ce736b9e50136fb5fe4c
C4621 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_g.txt | fcd82434de34a1473d410a445ecab79d894dc6395a051c34b67ab6b31aec85d9
C4570 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_g.txt | 2 | contains "SCOPE own Codex JSONL"
C4573 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_g.txt | 142 | contains "SUMMARY 35035 35443"
C4574 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_g.txt | 143 | contains "FLAG lexical occurrences"
C4575 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_g.txt | 144 | contains "HEADER manual"
C4576 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_g.txt | 145 | contains "#12887"
C4578 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_g.txt | 255 | contains "SCOPE end"
C4579 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_g.txt | 257 | contains "RESULT: PASS"
C8223 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12875_10.4.42.241\stdout.txt | f31eed2f374de2b444ee1cb38eebba91124f2827a05862fbfc83031d412fd65e
C8224 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12875_10.4.42.241\meta.json | 0d110cf698b69dade61cc1084e63124988b8a01ac09c333aabf4a12467fb3fe0
```
