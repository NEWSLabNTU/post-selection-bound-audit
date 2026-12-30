# P09 单入口交接与 P12 独立余量例 [C6391][C6718]
Tier 1 - 仅限已准本机工程衔接。不得以工程修订覆盖首次失败或直接签发实权 [C13][C4038][C6391]。
Action: none
台北 2026-12-29 15:00。两项同时办，原在办优先，交后接续。各岗沿第七版两技能、v4 全文及第零步，只核本段和共用普通前件，在上单相同本机范围另开 junction_o。不得重取实物、接站、开研究或受保护输入、填票、解封、实跑或改原件，程序与计划先定再试。新增只验下列交界，既有结果不复做 [C13][C27][C1800][C4038][C5800][C6391][C6670][C6718]。
1. P09。接入由独立岗 CL812 负责，142 原程序岗在本版完成后交清源端调用约定。双方完整方案分别有退出调用，不能串起两个退出入口。监督所需的 bindings 是三份原字节，保管端按顺序交三份元组。先核颗号、issue、授权与占用，核批次接受后只将三份绑定原字节按颗序交给监督。父端不得持有快照。子端只保留 order2.worker 至 custody2.worker 所到的唯一原退出入口，禁并调 child_exit。实装增量先在本机交，原绑定有变化先报 [C6670][C6710][C6726][C6728][C6730][C6741][C6742][C6743][C6744][C6750][C6751]。
   唯一回调收 seed 和 entry，先独核本次进程、当次占用与接收端点，再经 child_o.receive_one 接本颗，校验后经同版 holder_o.bind 返回同一 Port。验一个同批通过、错占用、混入他颗、重复交接拒绝。只用本机虚构记录，至少用两方当前接点证清实际调用关系，不造真实权源。触及未核版本或原方仍在改版，先锁版本再衔接，禁止先试真实材料。新端只读对应原普通代码，原任务上报不等下游 [C6389][C6391][C6654][C6710][C6726][C6728][C6741][C6742][C6743][C6744][C6751]。
2. DenseTNT 原岗。首次余量手例按原结果记失败。独立复算，示例已有预算 9441280 字节、10 个节点，到工作者再次核实时，按示例计费还需控制文件一块、目录一块和 start 的整额，故合计需 10498048 字节、13 个节点。原手例少 4096 字节。此处是二次复查的最小初始实余。实际新增写入仍只记一次。保留原判据、输入、输出、程序和差异，不能就地修订或把原例改记通过 [C6305][C6745][C6746][C6747][C6748][C6749][C6751]。
   准另设首次失败边界的独立工程核验，原例同数应被拒，新增恰足、少一字节、少一节点、整额控制件及同卷额外开支的原公式验证，原审定条件一个不减。核新调度预算与两次核余同时可行，按实际占用核，保留真实超限。此项与上单原域内退出对账的本机实现并行。不以演示计费块代用现场值，不接站 [C6196][C6718][C6745][C6746][C6747][C6748][C6749][C6751]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C5800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary_29n.json | 4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b
C6196 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_BUDGET_29N.md | 60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945
C6305 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\launch_dense.py | a287e5c5b417d07b9e758d0fc94e8e1e447aa9bd1d90e88de1aeedea50a4d440
C6389 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ASK_P09_CG_DEV_ONLY_29O_r3.md | b6b497b739a36c5590b3367bf5b02e11d7f61c362e175054b46e03121ef3d370
C6391 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_CG_real_29o.json | 39c4ba35b2fdbea4eebca9f6c3c01a8ccd07cca00f8f484b446da900884b0760
C6654 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\access2\holder_o.py | a1a9b22ed961b8f53a3f356f794eff4b97eacd50ed66381e6283bb07aee56f6a
C6670 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CG_DEV_SOURCE_ORDER_29O.md | ba8a9efdb53f55c45d7f5d88a6fe45aad05c4d59e4b8a371c1ae79e207090988
C6710 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\ready2\custody2.py | 48f6b488b3ea4fc845427b5bbff7b5d4561c8675e33764b7afee48c786695b93
C6718 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_HANDOFF_BOUNDARIES_29O.md | 5bef7d1a67c87373914260620fb59132351e6210bf59893e08918cf9666f1d23
C6726 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\HANDOFF_CG_ORDER2.md | f9ef3aea457c0b5660bc361ebd2304184e9544c94a536be546159f86827526c6
C6728 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\order2.py | 9fc7a1aead2526bfdfa6747d7f049c5ef8b75c2ea503764fbb73a705ab193b0b
C6730 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\PORT_ORDER2.txt | 61cb3a52fb2c8c482d9e25db7eef3204ed8b1919466351f1048b45425d6cb77b
C6741 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\child_o.py | 3e716f2f3196689fe3bbf69330f983092a1f7746d1dfa6e2a940ecf756c5cd29
C6742 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\source_batch.py | 11d986dafe67467751b269399d5b97c3c1552a8f0fb0b4bede6773514e383a60
C6743 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\transfer_o.py | af1443ea3491bf287e35083db63f5e587ead0abea3b7b667eeff080347ac8019
C6744 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\INTERFACE_ORIGIN.md | 5765f98ac5ab07b1f450e26e6a25a802aace4b495b78282fb8e912690ff9bdf6
C6745 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\ready2\dense_ready.py | 05b0d25469c296946cae5fe9c308bcff2a0499226ef15a056025a76b7ad2e60d
C6746 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\ready2\records\room_pc.post | 9b143d9d740df06f47adea876ea171c0d9ad35115f27d7f64e2488a6ea577ee0
C6747 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\ready2\startup_room.py | 9910c11d33c8d260e1e59616caa3d04285370a224a427cf430e4286dcbf903ae
C6748 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\ready2\verify_room.py | f455d82347c533b778e357b6237fd248bb2165b1dcbc184e0210ff138818e55d
C6749 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\ready2\room.plan | a994394f5ce8ffaa519bc11eae83e7d4b8353e3079f0882f51ebc68d6cd7351e
C6750 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\edge_check29o.py | efcf93d60feffda8eeb3fc56eb6cb265a73c046cb7685552904a09c1f6862489
C6751 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\edge_check29o.txt | e4ef61e36b1e0fc4efb5945570c48f9560f7243decdaaac6a939dd3bdbaae429
```
