# NDPNet 受托父端增量验收　29Q 第二项 [C4769][C4770]
Tier 1 - 误把同进程机械核对当作现场隔离会误放行。本计划仅核新增边界，旧验收与旧停点不变 [C7012][C7013][C7186]。
Action: none
## 第零步 [C4771][C4772][C4773][C4774]
派单、相邻回执及前次定位经核相符。前两格的实际开件与保护办法只作为参考，未见与本项理由冲突的证据。依本单第二项将九件物理开闭移入专属受托父端 [C4766][C4767][C4776][C4778][C4780][C4769]。
## 先定用例 [C4781][C4782][C4784][C4787]
- Q1　同次握手。实管道按本进程号绑定，首序应为一，仅改进程号须拒绝。另验首个快照前不得开件，防绕过基线 [C4787][C4769][C7104]。
- Q2　实柄与只读对象。父端独占九个人工文件，每件一次开闭，应能分块回绕且逐字节摘要相符，无可写或取柄接口。仅改首件摘要须在开前拒绝并留记录 [C4787][C4769][C6363][C4708]。
- Q3　父端核工作者账。完整两表应与实柄开闭逐角色一致，仅去一笔关闭须拒绝 [C4787][C4769][C7104]。
- Q4　读界和失败。末字节应可读，仅把偏移增加一须拒绝，留拒绝记录，清理关闭不能作成功关闭 [C4787][C4769][C4708]。
- Q5　唯一等待。静态调用表应只有各一处派生、等待和原收尾，无再次监督或运行调用，仅给调用表追加一次等待须拒绝。另验缺核账记录不得当零，防错误放行 [C4787][C4769][C4827][C4831]。
## 覆盖与前提 [C4785][C4786][C4787]
一次运行 verify_q.py，脚本路径及摘要按所引清单，原输出为 records/verify_q.txt。仅在本机两线程实管道验证握手和传输原语，业务字节由脚本自造，未建正路权源，不运行原业务入口、现场监督或旧例。核查底单和本轮命令扫描并入交接 [C4787][C7012][C4769][C4783]。

```claims
C4708 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\events_p.py | bed6d2311e55574d3f479ee60d3db606ed2e9c782f031791e8dbbed1701b4a46
C4766 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\PLACEMENT_29P.md | 48049b3b5b3060841a88f98fc88a474b31da77df03a309617cbeb5f99eb1ec89
C4767 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\CLAIMS_PLACEMENT_29P.txt | 9eff910fa975c442da178549155ea569f60742e1dfce277d836b3943683aff8a
C4769 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_RUNWAY_29Q.md | 7e0f470dab5cf8f650baf1829bf4bd6364895674c373cc97d9c4704a24ce6d9e
C4770 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_RUNWAY_29Q.txt | 96e711b694768cd025d1895420c877f20d60fa5aec6fdb26a7c39988247b0f84
C4771 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\zero_runway.py | 8be0c96c0e4495fc679bec667a9e0333d63edd8700df180e16f76f53baccfbdf
C4772 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\records\zero_runway.txt | 00d023159336f69afd4b70f038bf1596cfdc021e3878ed0b3147c36bc6e2cf8c
C4773 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\basis_q.py | 30b0ea3b71d970681b9545feb6bf6aa133b83e79bd216b3083dd58927d66b48c
C4774 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\records\basis_q.txt | ce37d055a5df2170112e4aa352a2be3e6e2a429d6f6879bc902e51a72720efff
C4776 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\records\seams_q.txt | 02d171384e81bc962f6c92396aeac33613f82d2c5a3008b96a95df58859f245c
C4778 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\records\prior_q.txt | 78a5cc3e5f8a69e7e4f7ddc70e5032b65277220ac05f73362ba65cb5a095ebed
C4780 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\records\ab_q.txt | f26749c180ced026ac66a0d60be806ef0a5fa769d924d9331e5359b85cc453d4
C4781 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\client_q.py | 288dac210246e2b732e786e56125450aefe7d8423339b9d03e9585b0c11e6319
C4782 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\PORT_Q.txt | ef2dbfc1630343da059b64b6bf01731b2a7856d6088e4d9f1bfc3310ab42eb38
C4783 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\gate_q.py | e25d8ec47557512863a9a2d8d50fce2ae59b103f8e7af255835cb3ed4affb23a
C4784 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\parent_q.py | 09cd6f4d1bc0804125740bf679606768929c5b8cd10cabf54c45eed061d85a30
C4785 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\signatures_q.py | e6e4ee7be5ffac7ed09e7017b2a371e4e527c63333a3dcf43b970d33fff588f9
C4786 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\records\signatures_q.txt | 399e79f3c777d813fe85b8b749136d9a4e27a3d103ded7c213c20ab4c67db23e
C4787 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\verify_q.py | 4b838033d3b825ae5bae5f69417d300c453cabf3a7bb001896e4e67af0a1d7e8
C4827 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\link_n.py | ef0749866de3ff83cbaedb4bce24f5d8e10c87f226d7a5d2fa2b9afd495c13cf
C4831 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\supervise_p12_open.py | ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e
C6363 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\keeper_n.py | a6db6c096278135490d5f0cc44ba473e92680b0c5163aa355442c65d0d79b626
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7104 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\OBSERVER_PORT_P.txt | 6863a6f68fcd58e937277eee7f51d65d626a14c99d216d2f729a0e77fa573c89
C7186 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_WOMD_29A_EVIDENCE.md | 7934849f84ef09d9559d1dd019a184446aac8ed7f40762765597c0f86d8ccf2e
```
