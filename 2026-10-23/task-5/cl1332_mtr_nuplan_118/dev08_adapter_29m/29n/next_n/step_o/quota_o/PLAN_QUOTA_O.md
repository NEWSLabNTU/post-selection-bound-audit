# P12　有效空间增量验收计划 [C7600][C8600][C8601]
Tier 1 - 未核有效额度可能把盘面空闲误当成本账户可写量。限本机增量，不接站、不调用真实配额或取用实物 [C8620][C8621]。
Action: none
台北 2026-12-29 14:32。原 118 环境岗，按第 07 版两技能和纪律 v4，原机器许可不沿用 [C13][C27][C1800][C4038][C5800]。

## 0　第零步 [C8602][C8603][C8604][C8605][C8647]
本单相邻末行、记录摘要、填时后正文、24 项直接原件及其中三对相邻均已核符。派发理由与原件相符。旧包给取样方法，配额和承诺留空。NDPNet 工作者零暂存仍要加监督，DenseTNT 有独立盘底线，原联合准入分别计净字节和节点。未见与该补件抵触的原据。原 44 项已交不复验，首拒与修订原位保留 [C6330][C6331][C6383][C6384][C6438][C6439][C6440][C6446][C6447][C8626][C8632][C8635][C8630][C8631]。

## 1　原据与范围
实件输入为空。预查 scope_q.py 与 records/scope_q.txt 仅用既有行政源、静态调用和计数，不导入业务 [C8607][C8608][C8640][C8641][C8642][C8643][C8644][C8645][C8646]。不调用旧采集器或旧验收。只验 fd_effective.py e5567608c119ead13c3cf6eee6cd12f108ab92d9271264b3f92e2493299845d7 [C8606] 的新增接口，末组向原计算函数传虚构参数。不设置额外审批门 [C6443][C6294][C8609]。
## 2　事前计划
原始输出 records/accept_quota.txt。A 七项，B 二十四项，C 九项，D 七项，合计四十七项。所有数值例只取手造输入，手算预期，只读入口用虚构系统接口。原角色负责核真同代范围与额度，测试不执行实测 [C6196][C8606][C8609]。
1. T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/accept_quota.py 7dea6b16536e35855677488cd8cd2692faec3d0e52cafdf7f1f6b6a8bf9f953f [C8609]。同代同一持柄 [C8621][C8625][C8606]。仅虚构目录两端各读一次，同一柄核引用后关闭。单换目录身份拒 identity，单改账户拒 principal。
2. T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/accept_quota.py 7dea6b16536e35855677488cd8cd2692faec3d0e52cafdf7f1f6b6a8bf9f953f [C8609]。独立依据与既有采样分离 [C8621][C8626][C8627]。同根同代同输出可接。单改代次拒 generation，缺来源保留未知。
3. T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/accept_quota.py 7dea6b16536e35855677488cd8cd2692faec3d0e52cafdf7f1f6b6a8bf9f953f [C8609]。四种限制逐维取低值 [C8600][C8627]。用户、组、项目、政策均核才可汇总。各自单把字节改为未知均拒绝。
4. T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/accept_quota.py 7dea6b16536e35855677488cd8cd2692faec3d0e52cafdf7f1f6b6a8bf9f953f [C8609]。合并有效保底 [C8622][C8627]。经过核真的同代字节与节点下界可代替逐项披露，不能超过盘面。只缺节点拒 floor，单改为已扣承诺口径拒 coverage。
5. T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/accept_quota.py 7dea6b16536e35855677488cd8cd2692faec3d0e52cafdf7f1f6b6a8bf9f953f [C8609]。既占与新增分开 [C8623][C8624][C8632][C8633][C8634][C8635][C8638]。全额反映的部署增量为零，监督与回收临时开销计入。单使监督待增字节为零拒 supervision，单漏临时项拒 parts。
6. T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/accept_quota.py 7dea6b16536e35855677488cd8cd2692faec3d0e52cafdf7f1f6b6a8bf9f953f [C8609]。只扣一次并衔接原准入 [C8628][C8629][C8630][C8631][C8648][C8649]。合成同代保底扣既有承诺后恰够两格。单减一字节或一个节点须阻双格且保留两种单格选择。


SUPERSEDED-OK owner_primary29h.json 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C4038][C7600]。
SUPERSEDED-OK owner_primary_29n.json 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5800][C7600]。
SUPERSEDED-OK P12_BUDGET_29N.md 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6196][C7600]。
SUPERSEDED-OK joint_budget.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6294][C7600]。
SUPERSEDED-OK CALLS_29O.txt 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6304][C7600]。
SUPERSEDED-OK launch_dense.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6305][C7600]。
SUPERSEDED-OK P06_CURRENT_BASE_AND_P12_MEASURE_29O.md 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6330][C7600]。
SUPERSEDED-OK CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6331][C7600]。
SUPERSEDED-OK capacity_29o.sh 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6366][C7600]。
SUPERSEDED-OK REQUEST_NDP_BATCH_29N.json 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6250][C7600]。
SUPERSEDED-OK P12_PREP_ENGINEERING_REPAIR_29O.md 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6383][C7600]。
SUPERSEDED-OK CLAIMS_P12_PREP_ENGINEERING_REPAIR_29O.txt 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6384][C7600]。
SUPERSEDED-OK HANDOFF_NDP_PREFLIGHT_29O.md 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6425][C7600]。
SUPERSEDED-OK HANDOFF_P12_O.md 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6438][C7600]。
SUPERSEDED-OK CLAIMS_HANDOFF_P12_O.txt 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6439][C7600]。
SUPERSEDED-OK accept_capacity_o.txt 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6440][C7600]。
SUPERSEDED-OK resource_o.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6443][C7600]。
SUPERSEDED-OK check_stage_o_next.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6446][C7600]。
SUPERSEDED-OK check_stage_o_next.txt 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6447][C7600]。

```claims
C7600 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29N.md | c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C5800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary_29n.json | 4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b
C6196 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_BUDGET_29N.md | 60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945
C6294 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\runtime\joint_budget.py | 7f87b933d6c139f914f0629bb45fc169b5e85a3bb798af59acafbfcb563838a6
C6304 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\CALLS_29O.txt | 36431f8aba244718a8ada56c9699f48663f2a6617ff7088f9a8defecea793959
C6305 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\launch_dense.py | a287e5c5b417d07b9e758d0fc94e8e1e447aa9bd1d90e88de1aeedea50a4d440
C6330 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_CURRENT_BASE_AND_P12_MEASURE_29O.md | 6f4bc209a86de3e845eef8e2eb2f06f8302ed0f7c4dd4803718fb0e86b0eb3ec
C6331 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt | 0ccc85c664d1dc2d7e015de6fd09761acc96002d77b2e475bb6f784cb190b318
C6366 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\capacity_29o.sh | fca4b4cbc9bbb9cfe54214fb7a9622b45c7c819ae0666e5a83c18c38220782a8
C8600 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_EFFECTIVE_SPACE_29O.md | 2fdfe9997728743e55a8d17cfa358adf5c252551effb40b9ddb9331c22216ee8
C8601 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_EFFECTIVE_SPACE_29O.txt | 1e2ef38c1f808f47d06130a18de23dc527672c1d4a5c9616b36ab98b884047f2
C8602 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step0_effective_o.py | ae57aade02601df349c52fb516cb2943d2dcc35d482b850ab9411047d206c34d
C8603 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\records\step0_effective_o.txt | 96124b0605b03483c78e6a51f32885b2d39b45f53ba606a7722f42d31f0b2217
C6250 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\REQUEST_NDP_BATCH_29N.json | 3db4d3e369672f315718adff067c7be4e26fe4baeef24a0e9a051656d395b494
C6383 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_PREP_ENGINEERING_REPAIR_29O.md | 59cbb7ea4c65c32dbeb72277a67927c1eab0f8d1196f8322c00c008ff3438665
C6384 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_PREP_ENGINEERING_REPAIR_29O.txt | 35985075954287258c30e75e9d3aafb0d2feb3d8dd510ab2ec0f79d59130a6e0
C6425 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\preflight\HANDOFF_NDP_PREFLIGHT_29O.md | 7843a6dcd5cacbada595492b8ea180206c62ca3226816b88009df8c80e00cd71
C6438 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\repair_o\HANDOFF_P12_O.md | aca54cdfcd05a8f5597c3fb4eac49e8707ec4835ad114ad6de20b4f419aaa679
C6439 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\repair_o\CLAIMS_HANDOFF_P12_O.txt | 5e90348fdfdb8132907a37187dddfc2aa5bb36a550cca8f6025d181f878bd5a0
C6440 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\repair_o\records\accept_capacity_o.txt | cfc6a1d375505d78e5496b93e1c8a5962e9be7aa15ce07140ae4f6323b024d6a
C6443 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\resource_o.py | 14e0de458f360777209b7bf3ce658a53340f03d34896bc9d131cbbce6c340b40
C6446 | sha | T5\cl_mainline_coord_resume_20261226\takeover\check_stage_o_next.py | ef4f03d3122f517bb35e7655c013c6a1cb84025f2be131f4422da65f85112309
C6447 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\check_stage_o_next.txt | 4e0ef368655657a9ff16b9e5129464042d6b679589ae70b55f593817f2bcb6b2
C8604 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\premises_q.py | 39af7f6926fd3ad5a979fe54d3ab4dbe3f08b0d87f5c93b8cb3d14f007d54e89
C8605 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\records\premises_q.txt | 1b05f798e2ba432b40280801b43dfaa89a7aa76c40a4904d4c2f79aa17797b5e
C8606 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\fd_effective.py | e5567608c119ead13c3cf6eee6cd12f108ab92d9271264b3f92e2493299845d7
C8607 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\scope_q.py | be0386b044962386a34bc46ebc84801d4c594f28372006a094c2e0e3e85259d5
C8608 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\records\scope_q.txt | 9be923f5cd5c582d7522f8cb808720a78cc52e1a59222bddab6d6c7c24e937f3
C8609 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\accept_quota.py | 7dea6b16536e35855677488cd8cd2692faec3d0e52cafdf7f1f6b6a8bf9f953f
C8620 | line | T5\cl_mainline_coord_resume_20261226\takeover\P12_EFFECTIVE_SPACE_29O.md | 4 | contains "本次在原 step_o 新建 quota_o"
C8621 | line | T5\cl_mainline_coord_resume_20261226\takeover\P12_EFFECTIVE_SPACE_29O.md | 5 | contains "同一代同一目录描述符"
C8622 | line | T5\cl_mainline_coord_resume_20261226\takeover\P12_EFFECTIVE_SPACE_29O.md | 5 | contains "经证实有把握的额度直接覆盖"
C8623 | line | T5\cl_mainline_coord_resume_20261226\takeover\P12_EFFECTIVE_SPACE_29O.md | 6 | contains "不再扣第二次"
C8624 | line | T5\cl_mainline_coord_resume_20261226\takeover\P12_EFFECTIVE_SPACE_29O.md | 6 | contains "也要算监督开支"
C8625 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\capacity_29o.sh | 126 | contains "disk=os.fstatvfs(fd)"
C8626 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\capacity_29o.sh | 159 | contains "effective_quota=None,commitments=None"
C8627 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\resource_o.py | 87 | contains "all-applicable"
C8628 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\resource_o.py | 109 | contains "scratch-=disk_delta"
C8629 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\resource_o.py | 110 | contains "nodes-=inode_delta"
C8630 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\runtime\joint_budget.py | 87 | contains "env.scratch-sum"
C8631 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\runtime\joint_budget.py | 88 | contains "env.inodes-sum"
C8632 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\REQUEST_NDP_BATCH_29N.json | 57 | contains "add actual supervisor log and private retention footprint"
C8633 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\CALLS_29O.txt | 84 | contains "fresh absolute administrative directory"
C8634 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\CALLS_29O.txt | 89 | contains "end.json alone is insufficient"
C8635 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\launch_dense.py | 84 | contains ">=1048576"
C8638 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\preflight\HANDOFF_NDP_PREFLIGHT_29O.md | 16 | contains "原子更新文件"
C8640 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\records\scope_q.txt | 86 | contains "marker sites observed"
C8641 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\records\scope_q.txt | 87 | contains "planning only observed 9 expected 9"
C8642 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\records\scope_q.txt | 88 | contains "observed 8388600 expected 8388600"
C8643 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\records\scope_q.txt | 90 | contains "NDP worker only observed"
C8644 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\records\scope_q.txt | 93 | contains "sample leaves quota unknown observed True"
C8645 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\records\scope_q.txt | 96 | contains "Dense floor unchanged observed True"
C8646 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\records\scope_q.txt | 98 | contains "RESULT: PASS"
C8647 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\records\premises_q.txt | 43 | contains "RESULT: PASS"
C8648 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\CALLS_29O.txt | 38 | contains "Pick a feasible group"
C8649 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\CALLS_29O.txt | 39 | contains "alternative single grants"
```
