# CL812 独立岗对 06 组表生成与解析的行政追溯 [C2401][C2407][C2418]
Tier 1 - 已找到历史生成程序和原读取语义。同流可按原接口实现，未核本次实物、保管人签收或实装 [C2409][C2412][C2420][N01]。
Action: none

## 0 第零步与范围 [C2401][C2402][C2403][C2406]
原单第二项与相邻回执摘要相符，末行 PASS。沿第七版两技能和纪律 v4。未发现与本岗独立监督分工矛盾的证据。此次只补行政出处和普通程序行号。未执行生成、解析、评分或连接用例，原管道停止不变 [C2435][C2436][C2437]。

## 1 历史生成方与逐键规则 [C2407][C2408][C2409]
- CL812 生产准备报告第 18–26、41 行及 C11 指向本岗原程序 exec/s08_prepare_241.py。第 203 行传入正式账本，生成器为 groups 第 87–128 行和 mapping 第 73–84 行。第 125 行把映射交 new 写成 JSON 对象。原报告记录准备号 4922、独立回读号 4923。CL447 是上游构建来历方，不能据此指定本轮组表持有人 [C2407][C2409][C2434][N01]。
- 第 88–101 行核上游绑定及场景清单。每个正式窗先以 (recording_id, anchor_us) 查场景，建立 (str(scenario_id), str(center_id)) 到 window_id 的索引。来历行以 (str(scenario_id), str(center_objects_id)) 匹配所需身份，只取命中行的 group_name。重复正式身份、所需身份缺失或多义、组名重复均拒。组名须为非空字符串、不含斜杠且不以点开头。第 84 行输出键是正式 window_id，值是原生组名。第 110、114 行分别核唯一窗与映射数。原报告第 24 行给出历史回读及缺行拒绝，未据数量推定本次键集 [C2407][C2409][C2437]。
- 原 06 入口 scoring_entries.py 第 84–91 行要求键集恰等于正式窗集合且值唯一。registered_scores.py 第 54–58 行把 wid 交给 reader.get。access_io.py 第 93–100 行明确用 self.group[wid] 查名并核硬链接后才在原句柄索引。窗号只作查表键，绝不能充当组名，也不能按位置配对 [C2410][C2411][C2412][C2413][C2414][C2425][C2426]。
- 29O 的 C6411 原程序第 1 行只静取 EXPECTED 中 20261006 的 labels 声明。groups_path 与生产准备报告第 26 行相符，groups_sha256 与原预读交接第 113 行 C47 全长登记相符。此核对只关联历史出处。映射语义依据生成与消费两端源码，未从摘要反推。未追开 C47 指向的原材料 [C2407][C2410][C2415][C2416][C2417][C2437]。

## 2 一次同流内的直接接法 [C2418][C2419][C2420]
- native_s0.py 第 108–115、162–165、204 行从已承诺的 eval_windows.csv 取 window_id，保持其顺序并核索引覆盖。原组表的对象迭代顺序不作键序。origin_ready.py 第 54–55 行区分开发源与组表两项摘要 [C2421][C2424]。
- reader_ready.py 第 41–48 行整件核毕回零。holder_o.py 第 135–137、164–178 行核组表字节，约束同一缓冲、同一组顺序键和一次解析。原持有人可在 original.resolve_groups(raw, keys) 内只解该份已核 JSON 对象。拒绝重复成员、漏键、多键、重复或非法组名，保留原字符串。按 keys 逐项返回 (key, table[key])。不得从编号补名，不可在缺项时重建或换表。此接法不需另开源、读载荷或回查来历 [C2409][C2412][C2413][C2422][C2423]。
- 保留原 proof.mapping 独核、OPEN_ONCE 和同一已回零流的原生读端检查。调用约定第 28–29 行与该规则相容。此处只交接已有源码能支持的接法，未声明受托方法已安装、当前表已匹配或当次打开者已核 [C2418][C2420][C2422][C2423][N01]。

## 3 保管归口及第一处未证 [C2401][C2415][C2418][C2420]
历史生成出处归 CL812，29P 第 2 项明确由 142 原岗负责持有人侧接口，CL812 保留独立监督与私存职责。现持 ADMIN 文证未能指认本次实际持有个人或进程。第一处未证为当次原域由谁获准持有并交付该代开发源和对应的原组表。应由 142 持有人侧向原域保管方取得当次签收、同代绑定与受托装载依据，再由独立方核验。群组规则已有出处，无需凭旧摘要补造。未把历史生成者或接口岗直接登记为当前实际持有人 [C2407][C2415][C2418][C2420][N01]。

## 4 底单和工具范围 [C2435][C2436][C2437]
本次为普通源码静核，无运行验收或新增业务程序。底单逐件标明前提、背景与工具及本段 Codex 归一命令。扫描按底单核文件、回执、源码行与直接命令，未覆盖解释器内部和历史程序运行。文档门按设计读取绑定。未打开组表、输入、封存、开发源、原日志或权限未明件，无站点、授权变更或外发 [C2403][C2435][C2436][C2437]。

```claims
C2401 | sha | cl_mainline_coord_resume_20261226/takeover/PRIMARY_CONTACT_29P.md | dda09333b57c1af86d934317f0d4e930d5737d432f5acce12ef778d0e31c4cd7
C2402 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_CONTACT_29P.txt | 1820c8d0fe00e5294b06ea175ffa328175cd789737fb441bf3e768315898789a
C2403 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C2406 | sha | cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C2407 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/DELIVERY_CL812_S08_PRODUCTION_PREPARATION.md | dab447e1a71ab1e12f693bfdd1830fa3a7739486b4a3f5f9375910f91cd05e33
C2408 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/CLAIMS_DELIVERY_CL812_S08_PRODUCTION_PREPARATION.txt | 1f2f07fb6a883b8a0dad75335530706924bb9aee6d342436571b501e96b739dd
C2409 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/exec/s08_prepare_241.py | f2c12a84940a23ac7b972d4155e5f9f399948c2a120ac1341fab10b1fa1b9983
C2410 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/HANDOFF_CL812_S06_PRE_READ_CLOSURE_r2.md | 46e847c63817555d1de88b3948c1d5b191ad84789388a74b7e020ef15e463974
C2411 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/CLAIMS_HANDOFF_CL812_S06_PRE_READ_CLOSURE_r2.txt | 4c02def4d074a04265340346b7e7f16dca2d147ae34bc0a3fb068a06adfe0235
C2412 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/exec/access_io.py | b45668f89b03f05247ace38ce629f76d5f9a8e81f8a9a95f6195eba82d814df0
C2413 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/score_mask_01/scoring_entries.py | 595839d1b46373b0f402af439befdbb0f1d8bb227ab4276b57304784fd8fbe5d
C2414 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/score_mask_01/registered_scores.py | bec7fac511609dba68e08cc67ff7325388a13a729559b2128be338aee84ef6ec
C2415 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/HANDOFF_ORIGIN2.md | 10058159ec3e6d35c0b8f2537734b23073d0e0df31600bd29d7fe0a46f05bb4c
C2416 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/CLAIMS_HANDOFF_ORIGIN2.txt | 91f592d9f355c0314575db5bc31ea2791dd7d430b47716b69532d1d73965b247
C2417 | sha | wayformer_posttraining_ports/policy31/cl1206_7b/pdiff_cuda_20261219/setB/cl449/realbind.py | 4975fe41ac15c66761e4be6cf64dc85aceb9126fc5f4287f334b7968eb79bc48
C2418 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/HANDOFF_HOLDER_29P.md | 614a24afbd8a5d1f8bd57045df17dbc594dec295870cd8f4bb6ffb7753edcbd6
C2419 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/CLAIMS_HANDOFF_HOLDER_29P.txt | 725affd17e242a1eaaf95d947bf423efebd3ab02c40c0c4dcc87f35d8ba3684e
C2420 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/PORT_P.md | 38c960c6216ae7f173a154d8c939a2c3acd2ba624296082e55fcefa52228f013
C2421 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/native_s0.py | a4e321441d83eb3bdaa1ad45d05885dd3095f6d8f005fe43a6b32df86e2b0094
C2422 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/access2/holder_o.py | a1a9b22ed961b8f53a3f356f794eff4b97eacd50ed66381e6283bb07aee56f6a
C2423 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/reader_ready.py | 504e2e98fbfd74314ac8bdc21422c184a58857ff966c95b240da140c9abf8571
C2424 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/origin_ready.py | a5dc293c802ae266552aa62bbf9c5bdc384b84c07b833b522a3b98091a73717c
C2425 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/score_mask_01/REPORT_CL812_SCORE_MASK_r2.md | b9733bff56dc219c80e8c16898249128002111eced00dbdb7608871bea29383b
C2426 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/score_mask_01/CLAIMS_REPORT_CL812_SCORE_MASK_r2.txt | 5c4b3fb37ff4c1070f038ecdb26c29d9e6773ae10d413d2b8aa1935a16f06596
C2434 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/exec/rehearse.py | e5aa2b4e20a682ca89de9aaacb575baef13bb35c217aff9cb5e1cf09025e7359
C2435 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/records/ledger_source.txt | 2bc15ed334f8de96d0697ea910b5f0034d03af4b17166cb0443cb6613da0490d
C2436 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/source_check.py | dfdf7230d8b4a6d38f445cec3317ed1fce06edc861b038e2e8dc405713e6486e
C2437 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/records/source_check.txt | 6ee5175a5b2da8f2c67f29495482488132bcabc17d62548cd589c2328d3fbf4a
N01 | nocode | 历史生成归口和本轮接口分工不证明当前实际持有权或本次同代性。
```
