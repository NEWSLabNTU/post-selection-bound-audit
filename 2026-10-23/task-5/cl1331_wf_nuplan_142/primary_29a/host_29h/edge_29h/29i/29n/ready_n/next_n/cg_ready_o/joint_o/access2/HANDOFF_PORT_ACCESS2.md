# Wayformer nuPlan 开发单臂　原保管端取账补正 [C6749][C6750]
Tier 1 - 只交本机原程序岗增量。未接现场，未触研究输入 [C6749][C6761]。
Action: none
台北 2026-12-29 14:51。**补充分析，非登记终点。** [新版保管端](holder_o.py) 在原关闭见证后返回十一项。监督最终行政字段仍为八项 [C6750][C6554][C6755]。

## 0　第零步与逆核 [C6748][C6751]
派单与相邻回执两摘要、填时行、21 项零标记及末行 RESULT: PASS 相符。依原分工和第七版两技能、纪律全文办理 [C13][C27][C1800][C6978][C6979][C6748][C6749][C6751]。原保管端第 200 至 217 行交八项，监督第 53 至 60 行在记八项前核十一项，两者接合会拒绝。差异与派单一致，无相反原证。新增程序只改 audit_source，前序及 bind 保留，原版与原说明保留供溯源 [C6629][C6630][C6554][C6758][N01]。

## 1　接入 [C6750][C6755]
传同一 Port 对象与该实例的绑定方法 audit_source。关闭后只向独立见证取一次原账，调用参数只有原 scope。按已核的原序尝试、完成两份字符串序列分别给 attempts 和 lookups。完成序列另供 fetches、去重及键序摘要。顶层 generation 必须从本次见证取得五个整数，逐项比对已核描述符的设备号、inode、长度和两项纳秒时点。scope 内 generation 仍为快照摘要，禁止混用或由监督预算填数 [C6750][C6755][C6475][C6529][C6554]。
原审计状态只在全部核验及编码后置真，取账失败也不允许二取。原保管端仍须落实独立只追加见证与描述符来源。原说明中两处取账约定由[新约定](PORT_ACCESS2.md)取代，其余不动。两岗联合、真实持有及独立监督核销由对应方另交，本稿不代验 [C6630][C6755][C6750][C6749][N01]。

## 2　验收计划与结果 [C6752][C6754]
[脚本](check_access2.py) SHA-256 dd0d798d9b505d8b032beb8b6a9734d30e2b32bfa8fc7aa399be6e4e4b52092f，[计划](PLAN_ACCESS2.tsv) e5542fba49e20230209d5a172c395fe9d99512985af6bb3c183a481c3df3461e，列预期、依据、正反例，运行前后相同 [C6753][C6754][C6756][C6757]。仅构造关闭以前的端口状态和见证。实版 close_receipt 与 audit_source 一次成功，核两侧原编码函数。包含非 ASCII 字符的紧凑 JSON 键序用 UTF-8 及单个末尾 LF，列表、元组同字节，漏 LF、多 LF、CRLF 三者摘要均不同 [C6422][C6470][C6750][C6753][C6756]。
17 种独立变异各拒一次且拒绝补取，加成功后二取、未证明取账和读端未关，共 37 次预期拒绝。原始输出与真退 0 见 [观察](records/check_access2.txt) 及相邻回执。没有重跑旧例、执行完整监督或真实取源 [C6756][C6757][C6761]。

## 3　前提与命令扫描 [C6759][C6763]
[底单](records/premises.tsv)列输入、背景和工具。以本会话本项 10 条命令及 6 个增建文件为界，附 [Codex 记录](records/commands.json) 和[扫描原文](records/scan_access2.txt)。未见破坏性动作或站点命令。人工补核动态装载仅限所钉普通程序，变更记录另存差异，旧测试只看装载方式。扫描器本身、整理、原 v6 与摘要读回不递归自扫，无服务器读数或目录缺件主张 [C6425][C6531][C6753][C6758][C6759][C6760][C6761][C6762][C6763][C6405][N01]。

SUPERSEDED-OK CLAIMS_CG_DEV_JOURNAL_JOIN_29O.txt 本专项核发回执 [C6748]。
SUPERSEDED-OK CG_DEV_JOURNAL_JOIN_29O.md 本专项第 1 项 [C6749]。
SUPERSEDED-OK holder_o.py 本目录十一项新版，原八项仅作对比 [C6629] [C6750]。
SUPERSEDED-OK step0.txt 派单及程序首检 [C6751]。
SUPERSEDED-OK SCOPE.tsv 增量边界及拒例 [C6752]。
SUPERSEDED-OK check_access2.py 专验取账和编码 [C6753]。
SUPERSEDED-OK PLAN_ACCESS2.tsv 本次冻结验收计划 [C6754]。
SUPERSEDED-OK PORT_ACCESS2.md 本次取账方法与角色 [C6755]。
SUPERSEDED-OK check_access2.txt 实版方法合成原输出 [C6756]。
SUPERSEDED-OK check_access2_rc.txt 同次程序退码与摘要 [C6757]。
SUPERSEDED-OK audit_source.diff 原版至本版的逐行变化 [C6758]。
SUPERSEDED-OK OWNER_1308_20261226.txt 原统筹职责 [C13]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 两技能版次 [C27]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 核对纪律全文 [C1800]。
SUPERSEDED-OK gate_all.py 原委托回执程序 [C6405]。
SUPERSEDED-OK origin_ready.py 本次受限语法解析 [C6422]。
SUPERSEDED-OK projection_ready.py 本岗投影 [C6425]。
SUPERSEDED-OK native_s0.py 原域快照身份 [C6529]。
SUPERSEDED-OK exercise_holder.py 仅参考早期合成装载，不执行 [C6531]。
SUPERSEDED-OK cg_supervisor_o.py 独立监督采用的编码 [C6470]。
SUPERSEDED-OK reader_ready.py 原描述符五字段 [C6475]。
SUPERSEDED-OK joint_o.py 监督核十一项的接口依据 [C6554]。
SUPERSEDED-OK PORT_JOINT_O.md 历史八项约定，保留核源 [C6630]。
SUPERSEDED-OK scan_access2.py 本项指令扫描程序 [C6759]。
SUPERSEDED-OK commands.json 本次执行记录 [C6760]。
SUPERSEDED-OK scan_access2.txt 扫描实际输出 [C6761]。
SUPERSEDED-OK scan_access2_rc.txt 扫描退码及摘要 [C6762]。
SUPERSEDED-OK premises.tsv 本项逐件用途 [C6763]。

```claims
C6748 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_CG_DEV_JOURNAL_JOIN_29O.txt | 0e12149f574b85678019308780302cc3f0a934e3eaaed33b17e6014501af28c0
C6749 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CG_DEV_JOURNAL_JOIN_29O.md | 6ad74ad5ae4f1d1db8cd37c671e12a6b6aa87b0e2901d76f41c0c6fe1cd6506f
C6750 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\access2\holder_o.py | a1a9b22ed961b8f53a3f356f794eff4b97eacd50ed66381e6283bb07aee56f6a
C6751 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\access2\records\step0.txt | 998417baed703719937322b4c34c667d942255c3f19030779a6d365589dc2925
C6752 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\access2\SCOPE.tsv | 18cfa9799aa012a9d93da8830c87198b7ec39f26c37709af3264dc1ff8a992e8
C6753 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\access2\check_access2.py | dd0d798d9b505d8b032beb8b6a9734d30e2b32bfa8fc7aa399be6e4e4b52092f
C6754 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\access2\PLAN_ACCESS2.tsv | e5542fba49e20230209d5a172c395fe9d99512985af6bb3c183a481c3df3461e
C6755 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\access2\PORT_ACCESS2.md | e17e9957a388a41f8467989fee4d9b55051fa95791e1a89ea347256069028b03
C6756 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\access2\records\check_access2.txt | b7e503514e530aa0b9daba783d739b61e7fdbd3494540569630acd4119a6bae2
C6757 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\access2\records\check_access2_rc.txt | e9e1a0ed16408c59db862a01b0478b7f20831d103785948e0720c72fab61179e
C6758 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\access2\records\audit_source.diff | 30267ab1940b8c60fe91515a9fb73ba7b3342d1205470de8986431eaf9be9c20
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C6405 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C6422 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\origin_ready.py | a5dc293c802ae266552aa62bbf9c5bdc384b84c07b833b522a3b98091a73717c
C6425 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\projection_ready.py | fee051490c9ec2d2f5fd190b4f039e9a72f46f77deca170643e7a1b9a4248e49
C6529 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\native_s0.py | a4e321441d83eb3bdaa1ad45d05885dd3095f6d8f005fe43a6b32df86e2b0094
C6531 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\exercise_holder.py | 40c7e8f8523269d47ad5cfba1fec72d913539f8177d19148fe227b97031d6613
C6470 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\cg_supervisor_o.py | dcc37be53d382f88281427b37d72a8e2bce6462d5e7e572251a39f0f4b37c64d
C6475 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\reader_ready.py | 504e2e98fbfd74314ac8bdc21422c184a58857ff966c95b240da140c9abf8571
C6554 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\joint_o.py | 05610f013af74f518b23c064309ba51ab123f14826b5964120e6e9cb240a48d5
C6629 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\holder_o.py | cac6de2e5ac56bf08930ea42da10a857531d33332e2f53b3ced2825de74888b2
C6630 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\PORT_JOINT_O.md | ccd767276a81b19602d633fe224529cbddf1fc76985e9608fcfb5facea746f59
C6759 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\access2\scan_access2.py | 036ea1ffd7165b6334da6b93d439b37cdbc0c51d63b7f1869ed969d72d90fe06
C6760 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\access2\records\commands.json | 312f46fd14751abde2679c5b79353e4e98d0ae82963e4937c96784dad9ae6386
C6761 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\access2\records\scan_access2.txt | 7172ba286a5b1116e374723b71a3bd439f59815637660fddbf965d50c3dd48f3
C6762 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\access2\records\scan_access2_rc.txt | c2a94d230a0a0487a23d0cd34dd1074b335e1d3b4a0f64ae1c08321f42cf2d6f
C6763 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\access2\records\premises.tsv | 4e1517d3546be8297ca2488510cd78c0d1b912a94bd53cba49726e712ddc3dc7
C6978 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 1 | contains "research-core 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
C6979 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 2 | contains "research-analysis c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
N01 | nocode | 本岗职责边界、未验证部分与审查建议。
```
