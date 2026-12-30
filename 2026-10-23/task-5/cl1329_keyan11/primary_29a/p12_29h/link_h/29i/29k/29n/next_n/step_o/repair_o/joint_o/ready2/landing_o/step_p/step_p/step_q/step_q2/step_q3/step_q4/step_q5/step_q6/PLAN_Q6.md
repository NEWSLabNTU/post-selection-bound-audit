# NDPNet 批次 P12_ND_29Q06 独核计划 [C5218][C5219]
Tier 1 - 版本或责任错配将影响业务核发。只验本机普通软件，原件保留，可退回原交接 [C5218][C7012][C7013]。
Action: none
## 第零步 [C5220][C5221][C5222][C5223]
派单、相邻回执、前件与环境交接的填时摘要和回执末行核符。原岗已有三件软件回单，原五位须单独核收。首笔资源身份差异有原记录，统筹另办，不以旧额度放行。与第一、三项理由未见实证冲突 [C7788][C7789][C7749][C7750][C7761][C7762][C7792][C5218]。
## 验收计划 [C5232][C5224][C5225][C5226][C5227][C5228][C5229]
以下均用本目录 verify_q6.py，路径和 SHA-256 随每行 C5232。原独立重建涉及受托绑定，验收到普通软件和调用契约为止。不得使用候选表冒充现场回读，不调用实际核发、受托安装、业务或资源程序 [C5232][C7787][C1606][C5218]。
- R61　原三件旁件均须匹配本岗版本、原岗预期、原包长度和原岗交接所记总量。原字节给 side4.exact 须通过，每次只在一件尾部加一个空格须拒绝 [C5232][C7715][C8005][C7752][C5153][C7788][C7619][C7620][C5114]。
- R62　原父三件与原表完全相符，原五槽依 kit_o、join2 与原软件拆分结果一致并与父表分开。只改父表一个字节须拒，只改原表一个入口名也须拒 [C5232][C5110][C1211][C1214][C6714][C1575][C1606][C6281][C6282][C5230]。
- R63　原加载程序只作语法材料，以 kit_o.originals 取两项原锁，在内存与对应语法项比回须符。只改加载程序一个字节须拒，原源和指纹不输出 [C5232][C710][C1575][C1606][C5229]。
- R64　原派生程序与原联合绑定逐件对齐，原岗 PORT5 的调用须与实函数签名相合。只改客户端一个字节须拒。预签参数只漏原源独立长度也须拒。比对语法及普通软件，不向接口传入受限实参 [C5232][C7786][C7787][C7716][C7717][C7310][C7406][C7308][C7307][C7405][C7268][C7269][C6283][C6284][C7411][C1555][C709]。
## 前提及命令扫描 [C7012][C5231]
验收输出和普通版本清单留本目录 records。命令和前提底单随交接附上，实物、签字和当前站端状态均不在本机结论内 [C5218][C5232]。

```claims
C1211 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\preflight\SOFTWARE.tsv | 8fd6955efcbfcf06b48fab843cfd7e573ed0fe2263f9e378ed80937e6eec2790
C1214 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\preflight\software.py | cf3cf1619907ab587661d555ebf78f4cf19caec0dd6967811415e30b8ae7bc82
C1555 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\landing_o\first_use.py | f48a49d26ff641c05a88c7fa40639ce6952bb8d57ac0283e82d6ecbaf848df93
C1575 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\kit_o.py | d65a97df04196056bb3844cec3ce5f270d177ed36d3daed07adc717d1ded746b
C1606 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\owner_p.py | 09170a423a17b16e11e3c6c8c8cc8c81d3c489299069e99b96e8f6d32564c00a
C5110 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\PARENT_ONLY.tsv | 48d9d928ee00a8eb78f76ee7865bc8336fe7b6149a370ad0000cb0a9f5e9bea9
C5114 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\deploy_q2.py | f9a7216a09117e83c674f706e80a7a23afb2ecabbec402051b0e1d27cde3298b
C5153 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\records\package_q3.txt | 348c8afa523d3a303eb6608bd2fd900ecb88ca36ef79ac050415a9c49a22a9b4
C5218 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_REAL_ADMISSION_29Q6.md | 679d4c2eff3d9b8758260ade3ddd281efc297514fe62a1ff7ef93f948017282b
C5219 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_REAL_ADMISSION_29Q6.txt | d35677d98b5b404fc92fb9844c6811cbb16ed34843f1d6250897d21bdead84b1
C5220 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\zero_q6.py | 55a57297c52a42addc731ee01cd43c58c47e6ca2aca6f85772caf7f82e696178
C5221 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\records\zero_q6.txt | 61dede06f16e73a0e5950b143b29e999739b9ff491d27d7257f2569957a62e34
C5222 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\basis_q6.py | ebc18a3877323946c477c286cb54aff7a8b9231102e59315cf4345e4c3ba9f98
C5223 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\records\basis_q6.txt | ed60b6040ce51fab23e5c9c8001838d1319d0da3e75a401a04cc4450c605d9e9
C5224 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\contracts_q6.py | 713f7cf1ef448e3f9f8d3d7c8a0bb847664445e050f47e7c286486d66940503e
C5225 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\records\contracts_q6.txt | e26a6ad94489153f6ac64e99147055217c287936cb2c0db011c38e4a20b1fe5f
C5226 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\inputs_q6.py | b97acc09d0f72e74bfe5507e61efbd0b9aec933d2602e8eb630a327c474f4c3e
C5227 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\records\inputs_q6.txt | 5c6ac5465db98ca57a9afe76af6e21bcce6ce44f46d479e3c8239d46f5f6f5ec
C5228 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\schema_q6.py | ddcff22faf82e746a7535b34970726d8388632f6e9abeba7d59932d443932037
C5229 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\records\schema_q6.txt | 162e8cb7d130482976f8aebc7f6649eae36d781af446467478f8485c9abf3480
C5230 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\runtime\joint_budget.py | 7f87b933d6c139f914f0629bb45fc169b5e85a3bb798af59acafbfcb563838a6
C5231 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\gate_q6.py | 29b31570ebfc47cb860e8368bf6553a2470bc85be059b6b0db181037f64bb022
C5232 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\verify_q6.py | edf8d34de81824a7017703a6b74dd281963bb921a45494b5602ab5a0c8c89b76
C6281 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\foreground_29n.py | ac586a02ae007b992277673645a4faa110a360d4b79fffe7f7b2c09ac5fd3164
C6282 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\run_approved.py | 4a561096b09eb1c331e96dd81d6f9fb022101423d68febe9a510787064fa8b66
C6283 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\owner_bridge.py | 737f3125ec8f109309ae7c8f16d1983f993b027c8af0d056ddaa6d50bfd93c9a
C6284 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\start_n.py | f7dcd0694141700249d70029053f55b3f36d33ebdd396b84c6a71da4b7c325a0
C6714 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\join2.py | 4ae07b274eb1a494d1c9c63a1f58a02af0ccbad4f95d980d9fb23e3ebeae4a6b
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C709 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n2\pair_n2.py | 5ff22d480f47b4e401c5824cfb3da12a5e246adba3f615f4d7970f76bf1771c0
C710 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n2\load_n2.py | fdd117e91071bbfc735b24e1cab6ecb16c506d70cc242fd9abc74d655bf4edd7
C7268 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\client_q.py | 288dac210246e2b732e786e56125450aefe7d8423339b9d03e9585b0c11e6319
C7269 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\parent_q.py | 09cd6f4d1bc0804125740bf679606768929c5b8cd10cabf54c45eed061d85a30
C7307 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\keeper_n.py | 8bd766168178f5148efdc76f057d22480bb7311378e8b0251b480cf5c6f62e5a
C7308 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\assemble.py | 2e4282cff7add8cebe8dde02bbe8e0ffe4bd31c099d0c928a985e942773ad5f1
C7310 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\owner_q2.py | ea9f60f072babc3b45e5dd961d42da99254e52adae4dcf90bed950833fab83b3
C7405 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\issuer_joint.py | 8069264860287563a34355ce77b5b9c7afd091ea74d4e4522416705e27ee5be6
C7406 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\control_joint.py | c184e9dcff045a6000564af3f680a1ff106ac155ab1f28de978d308b0b01811e
C7411 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\outer.py | 1728793e5e766df2b39c1456cfca0354e596de6cfac8ac884e2735696f932f69
C7619 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\service_q3.py | 01bedb289774f01412c04cf359d55c6e33e0ca0f85320ceb17acef7bf594405d
C7620 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\worker_q3.py | dfcfdeefa75a2b8857c946cc8e95b09bfb4b12cfe7c4d18b20251034eeba0562
C7715 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\side_expected.json | 5040b42390b47d08f9a3c2918ca1d9a41c7f92acc9fa48be38a3077092b2cb7c
C7716 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\CALL4.txt | 55e9a374ff07549a43e6fa533566e462166bc8d072d433767ad3221297fef04e
C7717 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\owner4.py | 40b612bbbf2a9db0f8173d40d8b01abd9c72288f7780a64703d148f86cc3aaf7
C7749 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\HANDOFF_Q5.md | bd02d3ceae7aa8eb85ca6a7af44c27f6b5ce4c3175b9efbb44d7338df4d81e37
C7750 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\CLAIMS_HANDOFF_Q5.txt | f8a7d2167da300d8779d91787a05aefa4320f17e0fef5a44ef6a15bcf6176d6d
C7752 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\issue_q5.py | 36c249d946c1d5710e572c4040bfadf715681f2fd7836f434b11337853906c67
C7761 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q5\HANDOFF_P12_29Q5_r2.md | 58d01c3386593274cf0e7520c1daf9f08d413215b4aceef161e13abeec00cdc4
C7762 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q5\CLAIMS_HANDOFF_P12_29Q5_r2.txt | 1303182744ac3755f488395bcc750d31f720cb064051137151663f6003f813cd
C7786 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\port5.py | 66f57fd63db29b51bb6a69ab07a2469a66cced54eba1a1f4f712488f7a029252
C7787 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\PORT5.txt | d86252cbd7c43123447b287eed9fd2fe4bf850a2d3b7a367fbc8f712f1412629
C7788 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\RECEIPT_ND_SIDE3_Q5.md | f765720a5b572ff3997443d91a6871c174ce73f6d829624949291476c9608170
C7789 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\CLAIMS_RECEIPT_ND_SIDE3_Q5.txt | 30dcd05dc0f5bc0e01d44b5056bf013f64b48cdadbccaf63c5fee548de44a7a2
C7792 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\nd_check_12866_first.txt | 3ab5d0ec370ba8c447d429c39c29fd95fcce1e8d84133eeb642a19f7bb1d1f47
C8005 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\side4.py | dc8a082a9c0922644c4edc8015a4a992529720dff50248c3eb20aa4435e923c0
```
