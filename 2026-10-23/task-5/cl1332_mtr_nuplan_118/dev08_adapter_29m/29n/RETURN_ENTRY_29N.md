# 29N　原岗本机正例停报与计数恢复证据 [C7650][C7651]
Tier 1 - 未通过完整入口验收，未用现场请求。只交原统筹核阅 [C7630][C7738][C7744]。
Action: none
台北 {{NOW}}。按 research-core、research-analysis 第 07 版和 v4。第二次交口后按原令停报，已在原会话归还 241 短口。无编号、站端退出或实测数。首拒及第二份输出独立保留 [C13][C27][C1800][C7702][C7704][C7744]。

## 0　第零步 [C7600][C7601][C7630][C7631][C7650][C7651]
前单、容量令、恢复令均核填时后摘要和回执末行。复交仍为原容量令 f21a542559dc9e9506c46286b1f9e3cf9752f68d4c8033c61c5e17ec9ef713f2 [C7630]，回执 980ff96afbdf9a9a744d16d88f6a341f37219a4a902d8654431830167cd29df7 [C7631]。恢复第 1 条 a1e442faeb173709c03271498c959402cef184be2061e57e0845ea0d8f841709 [C7650]，回执 01124a9729cec8600023bcb78bfa121727f6a9e81e735121eda0c2d60850c288 [C7651]。统筹所述计数与原源件相符。原权与分项未扩大，未见证据与所给理由矛盾 [C7602][C7603][C7604][C7605][C7632][C7633][C7652][C7653][C7705][C7706][C7707][C7745]。
早期起草缓存键问题保留首证、原值、原因和差异。首份文证草稿 HOLD_CAPACITY_29N.md 因验收输出与同名退出件未明示并存而被拒，原拒件 59a44c9ebdb58a525f0818028887c0696b4089712a09daa6c390f0c49616d1ff [C7646]。本次按恢复令第 10 行分别保留两项，本报告续报新停点，不替换旧输出 [C7608][C7609][C7610][C7611][C7612][C7613][C7614][C7615][C7645][C7734][C7746]。

## 1　原验收计划与实际范围 [C7635][C7636][C7650]
原计划 df83827c90963c2a5f64f440175b35663a550875b05ac7d72acc8af563614c9c [C7635] 及回执 5f8de276ac9939d0b23a81e6449c9775711a4e2158ef5189c8fdc92b3f268336 [C7636]，原请求 35daa79d3e2c82f64a0ca081423e09e2d796bc02ef62b87aee3800a3850a3d45 [C7616] 不变。原检查 4ed53e30182ca27411c9033b9917e619e35464b0c538fbb53006efceda63f261 [C7634] 漏计数，原始输出 31636c522191333fd4960cb1a56dbb0fa2dbf0177c4ee8aa50709982c2636fb5 [C7637]，退出 1 同次件 4afdd809c77310c598d374137307962953d0aa51b9e574e6dc6f2b6a6892f2bd [C7638]。原检查器第 87 行、原输出第 33 行及诊断原值相符 [C7639][C7640][C7717][C7718][C7719][C7720]。
按恢复令仅改输出新名、静审计数与完整行比较。原因、程序差异、独立核对与结果分别见 COUNT_REASON_29N.txt、records/count_29n.diff、verify_count_diff.py 及 records/verify_count_diff.txt。原手例和预期逐字保留 [C7654][C7658][C7656][C7657][C7733][C7735]。
judge_count_29n.py 8c2e7bb7e6d3c1a5d9a08a167962cb1d1eed5375ce0c7f2283891bfa5e0fdd81 [C7655]，records/judge_count_29n.txt a3c965be2b428bd65a6e0537ad8a4bc77988b77d9660d2b447725a1b76a8e87c [C7659]，records/exit_second_29n.txt fa24aaa6530b389e054f451ad4cf773be635b11542e28a39afff41df8a9d8e0d [C7660]。输入数为 10，完整行相同。外壳和挂载过滤前置例已走。第 36 行完整正例实见退出 5 和 HOLD，预期退出 0 和容量帧。本机验收退出 1。此后整帧和分支断言均未执行，未报告通过例数 [C7736][C7737][C7738][C7742]。

## 2　原值诊断与处置 [C7661][C7662]
source_entry_diag.py 7693f9c847a921c97586f4b6efa7a058d99bd78857db0a7a40a5ea6d00a2a02a [C7661] 和 records/source_entry_diag.txt 065b3a8b7042ed642dff07e50f84581458710e20c5623d6626924948b9ce7781 [C7662]。原脚本第 183 行向 access 传入路径、权限模式和关键字 dir_fd。替身第 125 行将第二个位置形参误写成 dir_fd，因此同一形参收到两次传值。入口统一捕获异常并退 5。上述是静态定位，原帧没有内部异常栈。建议只给本机替身补 mode 位置形参，保留原权限值和关键字，另版另验。未改或重试 [C7739][C7740][C7741][C7747][C1800]。
最初原表已定位 06 和 07 的清单、mtr_binding.py 摘要各异。06 的 15 件实装观察不能替代 07。本次无新的实装证据。六套缓存单正文估算与旧两卷的缺口为 105373567106 B，未得到新测量或第三卷许可 [C7624][C7625][C7723][C7724][C7725][C7726][C7727][C7728][C7729][C7730]。

## 3　前提与扫描 [C1800][C7663][C7664]
本会话 scan_entry29n.py 63a15e5792ce35b1ae41e1e67f2d4e58a04e3a138360e2feb4e6ebdb1f31a98d [C7663] 的原样附件 records/scan_entry29n.txt 531d71a8942916a72c67d392148fa979a110f8fb7e934b14c5778a73e4e221d9 [C7664] 含 60 次工具输入与逐行前提、背景、工具。词命中为原包装器限制名及三处否定操作的说明。上轮扫描另存。未涉及服务器调用或任何须列目录证明缺失的文件。快照后只补行政交接、文证与摘要 [C7641][C7642][C7743][C7744]。
SUPERSEDED-OK accept_capacity.txt 同次验收的首拒输出，与独立退出件同时保留，退出件不取代原记录。沿用恢复令第 10 行 [C7637][C7638][C7734]。

SUPERSEDED-OK owner_primary29h.json 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C4038][C7600]。
SUPERSEDED-OK P06_VOLUME_ORDER_29J.md 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C4622][C7600]。
SUPERSEDED-OK REPORT_CACHE_29M.md 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5578][C7600]。
SUPERSEDED-OK HANDOFF_P06_DEPLOY_29L.md 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5597][C7600]。
SUPERSEDED-OK capacity_offline_29n.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5838][C7600]。
SUPERSEDED-OK capacity_offline_29n.txt 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5839][C7600]。

```claims
C7600 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29N.md | c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37
C7601 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_PRIMARY_29N.txt | e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64
C7602 | sha | T5\cl1332_mtr_nuplan_118\primary_29n\step0_29n.py | 29576a5220084690d9c123cc37aaba6fc64f35c3d85e25b8276f202837b5f489
C7603 | sha | T5\cl1332_mtr_nuplan_118\primary_29n\records\step0_29n.txt | 90681990b6686e00516dc8bc617bd32b2d81ff9f1ff12e4e70a187d1ea22a926
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C4622 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_VOLUME_ORDER_29J.md | ecc33b9e0214ff8bfc3cc19f3b5bd350267b65d4cc95a44342753f1f56dc0beb
C5578 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_cache_29m\REPORT_CACHE_29M.md | dcb0e2fa27ddc5f792d5cccb539bdf0d4f5476b8ee1891c1f5776827be47a0b7
C5597 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\HANDOFF_P06_DEPLOY_29L.md | ab8b4210379643924121ef1a2f80d3d091f3c1d3d9030a8fdb6f4fc96d68877c
C7604 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\basis29n.py | c7dda6e1c6fa1986282471feb0fc083c753aa5c5c2f388319d6c90937e1fcf36
C7605 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\basis29n.txt | e7c0932bc1ad0c8d22dc8a5016a6837aa0b90f450399e0662b2d9889838d233f
C7608 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\author_first.txt | dd79ae80429d91a7efb9f03332452b9f136a55eadddb829b3c7a139f80bb9e97
C7609 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\diag_author.py | 78051883522caac7a06f7dab0279c8eb4509df1f229c4fd40529ddd5980ddad2
C7610 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\diag_author.txt | 49f17a29393d6bacde837c455273b29cb8d3f9c3a847b4c26250334519f42356
C7611 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\author_fix.diff | 8b2920794c38bed8c57599b4f130a451917d48547af3058d9cbc8523043dbf43
C7612 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\input_loc.py | ac9fa2e46b547c93195d6600f77d3ce6cd5f1930c8f9477d459097c2c89f8798
C7613 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\input_loc.txt | bd5c6384e7af2dbec2f1aa10112b7fdf86977fd087c845cb3e3df38a4b6ba4dd
C7614 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\author_original_js.txt | d6ec29927c0cfe56e74e5b7e5ffd8752c000a2508852367c532d7cabacb80dd1
C7615 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\author_local_js_r2.txt | a97f2fd09691f88066fdef22d5a5c711f7ab4c28e2399d715580048577fcc3f4
C7616 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\P06_CAPACITY_29N.sh | 35daa79d3e2c82f64a0ca081423e09e2d796bc02ef62b87aee3800a3850a3d45
C7624 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\sources_29n.py | edcd38e438144d83458f475f7231c2fb7b442935125812f9f809c4fbcc4ae4bf
C7625 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\sources_29n.txt | e9a372efe95df90bb3e71e2a10c01ba3a4ff7c8fb3ca843c50e60a1135b68d7e
C7630 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CAPACITY_ORDER_29N.md | f21a542559dc9e9506c46286b1f9e3cf9752f68d4c8033c61c5e17ec9ef713f2
C7631 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_CAPACITY_ORDER_29N.txt | 980ff96afbdf9a9a744d16d88f6a341f37219a4a902d8654431830167cd29df7
C7632 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\step0_capacity.py | bbf1389ea89503b70640615a45da6370883ed2ed7414daeee6d5a0a11bb38cb5
C7633 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\step0_capacity.txt | cea6ad23fcc8cd50852f22b4cc536eac6db07eb018bc1bcc9c3ea8cd03132c08
C5838 | sha | T5\cl_mainline_coord_resume_20261226\takeover\capacity_offline_29n.py | dcd1cccfbff05620f94e3a7c91943129ef93cde1245744ee74ea812f4e7c2fab
C5839 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\capacity_offline_29n.txt | 49ac6adacd35f3e110233d5b00fd2155e539d1477c760d93b278b95296fb2647
C7634 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\accept_capacity.py | 4ed53e30182ca27411c9033b9917e619e35464b0c538fbb53006efceda63f261
C7635 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\PLAN_CAPACITY_29N.md | df83827c90963c2a5f64f440175b35663a550875b05ac7d72acc8af563614c9c
C7636 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\CLAIMS_PLAN_CAPACITY_29N.txt | 5f8de276ac9939d0b23a81e6449c9775711a4e2158ef5189c8fdc92b3f268336
C7637 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\accept_capacity.txt | 31636c522191333fd4960cb1a56dbb0fa2dbf0177c4ee8aa50709982c2636fb5
C7638 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\accept_capacity_exit.txt | 4afdd809c77310c598d374137307962953d0aa51b9e574e6dc6f2b6a6892f2bd
C7639 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\diag_capacity.py | 194cca236875e7937310bf71722b7530b64a2c40bca4ecebaea62837bb677b36
C7640 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\diag_capacity.txt | da4e2de4593f600230e8209926b8fbe43dcf7381b54ae4ef1fb063730c052673
C7641 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\scan_hold29n.py | 34373ea86c2fd4db7fb9a4ca3f420a8a7046f355f83d9e55d1ed682058899ad0
C7642 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\scan_hold29n.txt | 61b9afcf5ce174f7fe40f2a85dbc070666f58ac80ce843dc3a5a1598e300cea1
C7645 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\HOLD_CAPACITY_29N.md | b88ac2f0790822b61a9d41fe102b19bac7580501cf9c6662d887df3d188aca18
C7646 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\hold_gate_first.txt | 59a44c9ebdb58a525f0818028887c0696b4089712a09daa6c390f0c49616d1ff
C7650 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECOVERY_PC_PRIMARY_29N_r2.md | a1e442faeb173709c03271498c959402cef184be2061e57e0845ea0d8f841709
C7651 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECOVERY_PC_PRIMARY_29N_r2.txt | 01124a9729cec8600023bcb78bfa121727f6a9e81e735121eda0c2d60850c288
C7652 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\step0_recovery.py | 6be26d63375eee5af14a3fff5efc8b7cb0848554c9762c4f94a9d6cad6eff34e
C7653 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\step0_recovery.txt | dd84e7d4d17f99f4b1879057018e82ac19f2198b879f7806a59fe2b234a47ebb
C7654 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\COUNT_REASON_29N.txt | 39034308f32ed63b2f4863b872608973a9155873ff1b707d5a71040e7b26e194
C7655 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\judge_count_29n.py | 8c2e7bb7e6d3c1a5d9a08a167962cb1d1eed5375ce0c7f2283891bfa5e0fdd81
C7656 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\verify_count_diff.py | 9e3317ca87c35df99e1f6320fd5a1601191757e20ca610bcf6a4aacae5ff09c2
C7657 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\verify_count_diff.txt | 3142ac18e48642b0b2cfda854eb7fd8b289eb045c416e7e023f8cb3a2e30836b
C7658 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\count_29n.diff | b1f6bdd3e1694d9014dd2c4a478e5418a77f4a9f270f8913f590eb0dc9a38d60
C7659 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\judge_count_29n.txt | a3c965be2b428bd65a6e0537ad8a4bc77988b77d9660d2b447725a1b76a8e87c
C7660 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\exit_second_29n.txt | fa24aaa6530b389e054f451ad4cf773be635b11542e28a39afff41df8a9d8e0d
C7661 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\source_entry_diag.py | 7693f9c847a921c97586f4b6efa7a058d99bd78857db0a7a40a5ea6d00a2a02a
C7662 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\source_entry_diag.txt | 065b3a8b7042ed642dff07e50f84581458710e20c5623d6626924948b9ce7781
C7663 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\scan_entry29n.py | 63a15e5792ce35b1ae41e1e67f2d4e58a04e3a138360e2feb4e6ebdb1f31a98d
C7664 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\scan_entry29n.txt | 531d71a8942916a72c67d392148fa979a110f8fb7e934b14c5778a73e4e221d9
C7702 | line | T5\cl_mainline_coord_resume_20261226\takeover\CAPACITY_ORDER_29N.md | 4 | contains "当日 14 时前按原通道受理"
C7704 | line | T5\cl_mainline_coord_resume_20261226\takeover\CAPACITY_ORDER_29N.md | 6 | contains "未知配额保持未知"
C7705 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\step0_capacity.txt | 4 | contains "C7631 filled observed"
C7706 | line | T5\cl1332_mtr_nuplan_118\primary_29n\records\step0_29n.txt | 3 | contains "C7601 last observed RESULT: PASS"
C7707 | line | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | 10 | contains "241 环境由 118 原岗量、统筹核"
C7717 | line | T5\cl_mainline_coord_resume_20261226\takeover\capacity_offline_29n.py | 87 | contains "len(pins)"
C7718 | line | T5\cl_mainline_coord_resume_20261226\takeover\records\capacity_offline_29n.txt | 33 | contains "ACCEPTED_CHECK 10"
C7719 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\accept_capacity.py | 67 | contains "original static review"
C7720 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\accept_capacity.txt | 11 | contains "observed ACCEPTED_CHECK 10 expected ACCEPTED_CHECK"
C7723 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\sources_29n.txt | 34 | contains "bundle_s06/candidate_01/mtr_binding.py"
C7724 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\sources_29n.txt | 60 | contains "bundle_s07/candidate_01/mtr_binding.py"
C7725 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\sources_29n.txt | 28 | contains "bundle_s06/candidate_01/candidate_manifest.json"
C7726 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\sources_29n.txt | 54 | contains "bundle_s07/candidate_01/candidate_manifest.json"
C7727 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\HANDOFF_P06_DEPLOY_29L.md | 4 | contains "包内 15 件逐件匹配"
C7728 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\HANDOFF_P06_DEPLOY_29L.md | 19 | contains "真实 REVIEWED_ENV_29K.json"
C7729 | line | T5\cl_mainline_coord_resume_20261226\takeover\mtr_cache_29m\REPORT_CACHE_29M.md | 6 | contains "105373567106 B"
C7730 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_VOLUME_ORDER_29J.md | 7 | contains "旧样本不得作现准入"
C7733 | line | T5\cl_mainline_coord_resume_20261226\takeover\RECOVERY_PC_PRIMARY_29N_r2.md | 5 | contains "必须另从 C5838 的 pins 字典核得确切计数"
C7734 | line | T5\cl_mainline_coord_resume_20261226\takeover\RECOVERY_PC_PRIMARY_29N_r2.md | 10 | contains "后者无替代作用"
C7735 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\verify_count_diff.txt | 76 | contains "test vector body and expectations byte identical observed True"
C7736 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\judge_count_29n.txt | 11 | contains "static input dictionary count observed 10 expected 10"
C7737 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\judge_count_29n.txt | 13 | contains "original static review observed ACCEPTED_CHECK 10 expected ACCEPTED_CHECK 10"
C7738 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\judge_count_29n.txt | 36 | contains "complete entry observed"
C7739 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\source_entry_diag.txt | 13 | contains "os.W_OK"
C7740 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\source_entry_diag.txt | 22 | contains "def access(name,dir_fd,**kw)"
C7741 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\source_entry_diag.txt | 24 | contains "access=access"
C7742 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\source_entry_diag.txt | 34 | contains "exit_code"
C7743 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\scan_entry29n.txt | 69 | contains "call count 60"
C7744 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\scan_entry29n.txt | 158 | contains "No live backend"
C7745 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\source_entry_diag.txt | 8 | contains "C7651 filled observed"
C7746 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\hold_gate_first.txt | 1 | contains "REFUSE C7637"
C7747 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\source_entry_diag.txt | 19 | contains "raise SystemExit(5)"
```
