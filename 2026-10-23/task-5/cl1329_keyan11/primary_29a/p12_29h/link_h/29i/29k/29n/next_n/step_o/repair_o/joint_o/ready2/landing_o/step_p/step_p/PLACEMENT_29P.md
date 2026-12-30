# NDPNet 受托开闭的最短接法　29P 第三项补页 [C4724][C4725]
Tier 1 - 误把自报当权源会误放行。仅本机静核，前件及停点不变 [C7014][C7012][C7013][C4749][C4750]。
Action: none
## R1　第零步及范围 [C4752][C4753]
原令与前件回执存在、末行和填时绑定相符，未见与第三项理由相反的实证。现有普通程序能核开闭调用位置和消费条件，未证有独立同步生产者。此项暂不能放行。仅沿原件追成功路径及失败界面，不另做演练 [C7057][C7104][C7001][C4755]。
## R2　谁开、谁关、谁取证 [C4754][C4755][C4756][C4757][C4758][C4759][C4760][C4761]
- 原工作者在计量的 read 内请求九件。每件经 Opens.open、Intake.open_member、Custody.open_member 到 Issued.open_readonly。真正打开在 issuer_candidate.py L101 调 L25–29 的 os.open，同一上下文退出关柄，L102、104 比身份。keeper_n.py L115 是本地先记，L129–131 是关后核对。九件均走保管层，但物理开闭均没接 Recorder，异常也未送独立端 [C4857][C4827][C4843][C4852][C6283][C6363][C1227][C4708]。
- native、cache 依次由 engine.py L56–68 取，第二遍仅内存。features 由 reader_n.py L19–21、34–35 经同口取。三颗各自的 manifest 在 owner_n2.py L90–96 依原颗序读完关闭。各自的 stream 在该处只建生成器，ndp_m.py L124–140 逐颗首次取块才触发 reader_n.py L86–94，耗尽或退出清理关柄。整流核回和回绕用同柄。成功顺序为两基础件、特征、三清单、三流，不依名单交错顺序造事件 [C4843][C4846][C4847][C4852][C4853][C4855][C6283][C6363]。
- 其余直开分开登记。签发控制、参考和落地行政件走 L117、76–77 的 admin，观察件在 L82–86 直接取，均绕过九件入口。另有软件装载及复核、行政管道和空设备，不计作业务开柄，不能因此豁免未知打开。父端 parent_inproc.enter L110–116 最终经 runtime_n、single_r3 到 link_n.py L104–117，单次子调用返回后才核行政流，不能在父返回时补事件 [C1227][C6363][C6283][C6284][C710][C6676][C6282][C6281][C810][C4854][C4827][C4831]。
- 快照均落在 Issued.snapshot L78–94，允许同序，单凭新鲜度不能证明已换版。成功路径有两次初始化、九次开前及九次关后、投影收尾、运行返回、交存前、交存后、退出保管上下文前，静推共二十五次。末次是 keeper_n.py L170 经 L136–138、100，晚于 L145。只在这里标 last，不能按次数、九件齐关或交存完成猜末次 [C1227][C6363][C4852][C4843][C6283][C7104][C4730]。
## R3　最小变更和签发责任 [C7057][C6429][C7001]
- 原保管岗只改工作者里的签发模板和末次标志。保留同一原柄、原上下文与判据，在 L101 的真实开启完成至交柄前、真实关闭完成至 L129 前设同步确认，开关失败同样留证并闭锁。把 L170 的末次语义显式传至 snapshot。每次 L82 前阻断，由原独立端 before_snapshot 在同一保护区发布并让这一次原读取取得同版，保留原文件检查。禁止借旧快照续行 [C1227][C6363][C4730][C4744][C1321]。
- 科研十一在受托父端进入原 enter 之前绑定本代独立服务。只覆盖本工作者及后代，首读前据真实出生发空基线，按进程实例、实际句柄及独立身份核开闭和失败，实退后沿唯一等待证据做一次 finish 并把失败并入拒收。不得由父代开，events_p.py L85 限根工作者。若原受托边界能在工作者原位强制见证并阻断，则保留共同父三件和原监督。否则仅改 Python 回调或传消息仍不独立，须先取得本任务专属强制见证能力，现权内无纯程序放行路径 [C4708][C4730][C6676][C4827][C7104][C7019]。
- 四项均须独立逐次出证。unlisted 由受托开闭端对全树实际访问按批准角色及行政边界分账，label_calls 由原标签调用控制端核实际调用，reservations 由对应受限预留账核事件，usage_delta 由原用量账核同代基线及变化。后面三项的实际提供者在所核程序未定位。普通资源分配、运行目录占用、内存采样和工作者集合都不能代证。缺任一覆盖、失败或丢失一律拒收 [C1249][C7104][C4708][C1321][C4852][C6281][C4835][C7001]。
- 统筹独核控制、时限及分配，原保管岗持两原件并装配，独立复核方先核签发字节，再独签五件名、摘要、长度及上限。模板变更须更新 control 的 BASE，保管模板变更须更新 assemble 的 BASE 并联动 control 的 ASM。依次重生 issuer_n、keeper_n、entry_n。两源锁不变，仍随五件同代排他安装读回，不覆写，不重装未变普通树。独立服务及受托端改版另核，不进工作者。若需修改 link_n 的启动路径，原清单和锁也须另审，不能按只换三件签发 [C1228][C1247][C6283][C1575][C6714][C1211][C1214][C4854][C7001]。
## R4　验收及前提 [C4762][C4763][C4764][C4765]
仅静态定位，未增业务程序或正反验收，未核现场服务、部署、权限和实退。自有 Codex 快照十六条命令、五次新增，未见非零、破坏性或外联命中，前提底单七十一行，尾段另列。未接站、未打开实件，正式件未改 [C3479][C4731][C3295][C3296]。

```claims
C1211 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\preflight\SOFTWARE.tsv | 8fd6955efcbfcf06b48fab843cfd7e573ed0fe2263f9e378ed80937e6eec2790
C1214 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\preflight\software.py | cf3cf1619907ab587661d555ebf78f4cf19caec0dd6967811415e30b8ae7bc82
C1227 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\preflight\issuer_candidate.py | 4b219499e111cf62e043918208f0f68441683cef0d4bf4a33d503b6a8e2f1d23
C1228 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\preflight\control.py | ba79cda570e753407b66a2b352103355eb7e8ca3a9953aa4a2bb3a39125c25f2
C1247 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\assemble.py | 3de7dee16c38a32422068051385da8714239ddebf6a670e097f3ade31feeb346
C1249 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ISSUER_INTERFACE.json | 00f638888cf9d24f8876aa2fb6dcd7acf8b4a4170276ba65651eeaf82e3f5121
C1321 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\install_ready\observer.py | 68a366336a44d47c74c0bed6ad95b591e508f6bee6ff93488256895945655d7b
C1575 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\kit_o.py | d65a97df04196056bb3844cec3ce5f270d177ed36d3daed07adc717d1ded746b
C3295 | sha | T5\cl958_reviewer_tools_v6\r3\commit_gate.py | 784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb
C3296 | sha | T5\cl958_reviewer_tools_v6\r3\review_rules.py | 1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505
C3479 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\pages_j.js | ce062d64553d196601fd1d8e482a0edc04ab4e174a18e28f71d366787d8c791d
C4708 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\events_p.py | bed6d2311e55574d3f479ee60d3db606ed2e9c782f031791e8dbbed1701b4a46
C4724 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_OWNER_BRIDGES_29P.md | 15d6a2cce79f856bc4a62ce01a7e1d46edc5a45141c2f851db9a09cce0cd4fa6
C4725 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_OWNER_BRIDGES_29P.txt | b6692fb2bcdb4d82bfa92328d0d2fe6741cac17a51800018a7cb9af2f9d18d38
C4730 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\bridge_p.py | 97c952ffd1d303495207507ab034809926de0112a5cd6a5f0f73bdf21ff91052
C4731 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\gate_bridge.py | dbb70863c77a5971c9fb2b330b26f344bed1640a05f45a1878202d6040842d69
C4744 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\BRIDGE_PORT.txt | 1034254870b6c812c19a88f536ea0bb9e39b5663002d2cef41d80c9978f09841
C4749 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\HANDOFF_BRIDGE.md | 0aba821d9a8953908481b23d847c1069371d4779d824aec721b67cb34c7ef8d2
C4750 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\CLAIMS_HANDOFF_BRIDGE.txt | c6a64cd6069a6ed24bc854dcf9be41105a8878b3c2c5900769272d5808e07edd
C4752 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\zero_placement.py | 231de62c36fb1ef6351c43ae94a4919535bd49a02fc3554ab57b9cd04baf7742
C4753 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\records\zero_placement.txt | 241864fd641c7bd03baf601e56e17e56914a92ecd9b591b27a8ce301087d7eb5
C4754 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\trace_placement.py | 9329efaa07e057adcc4d872a9b9d7e5ac4b223a6ea863ccdb4fc36f26236fb04
C4755 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\records\trace_placement.txt | 511c657e54dfac5569e8384a93921e21a6ca9758fbfebb41804cd136141cb35f
C4756 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\trace_worker.py | d976c1fb94bee1561564dbb30d19e13615d018c03c1da4d7940b37bb2f97097c
C4757 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\records\trace_worker.txt | de4df14076e188f480a806f13ebb4bbaf1efb43de732525c45b6570d4f62498e
C4758 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\trace_consumers.py | fb129c210f5fecad73dd57d253f6e2f6d103235b2221476e261a68599d094c67
C4759 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\records\trace_consumers.txt | 2627a79faa551c239e4fbc6da264fc27e793f1678acd8552b8b495b33fb1f7a8
C4760 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\trace_supervision.py | 149d300f4dc6419ec9738b2b4e46d7e18c379a5dcf12e1ae417926c0bad32673
C4761 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\records\trace_supervision.txt | 0f86c0623f1488f5b9a0d546ae56e16a75600da0756fda8c478a4bbeed2db188
C4762 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\records\session_placement.json | 22576d091e5d60854a2c4136ab3835a05d18843948b57d54dbabeb9b4676125f
C4763 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\audit_placement.py | e16586d0239560307123ef5cfaaa2ae898a16187df8691d51a4c0c099037e60d
C4764 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\records\audit_placement.txt | 77bffae377a6c9515aca89aa60f3a328476e258d49397cf2c18867e793ecfec9
C4765 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\records\premises_placement.tsv | 16a54012b51a511a38633c4fb383fafa9a705fac475faeb35074bab88657efde
C4827 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\link_n.py | ef0749866de3ff83cbaedb4bce24f5d8e10c87f226d7a5d2fa2b9afd495c13cf
C4831 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\supervise_p12_open.py | ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e
C4835 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\meter_h.py | d295d70d54061af7c4efbbf2381fb4b89255e173de61ad8403498603508f67ce
C4843 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\engine.py | dc3759e46cf301b7911aee379f04781e815710eaf932ea0ab01b337fd17a6810
C4846 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\preflight_n.py | 7f3c7cf34e13693d77ea02b1e5a8dbbf8a4890d40d754df883221fa505fe514b
C4847 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\reader_n.py | 79a546750d92ca081096cdb171e6a7f03903b8b6bc911ce9a7b7347ef6799cdc
C4852 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n2\owner_n2.py | 6ac8c9676f912fcf08d5fc32078f57c3082d7e8d2271612f61a2edacd1ffab55
C4853 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n2\pair_n2.py | 5ff22d480f47b4e401c5824cfb3da12a5e246adba3f615f4d7970f76bf1771c0
C4854 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\joint_n\teacher_r3\single_r3.py | cbeded58a8fdc023edbd29bb668af3f5d492fd665d5f2763a743091753b9ead9
C4855 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\ndp_m.py | 16480e6dcec13cbf5f716c399af717bc849b70c280cc03f18335716bf67ee6d3
C4857 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_f029_29m\r2\job29r2.py | a89ac8a4119869e1bea592762c6433ada5a44c35d1f0972c490b504889e0d5e6
C6281 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\foreground_29n.py | ac586a02ae007b992277673645a4faa110a360d4b79fffe7f7b2c09ac5fd3164
C6282 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\run_approved.py | 4a561096b09eb1c331e96dd81d6f9fb022101423d68febe9a510787064fa8b66
C6283 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\owner_bridge.py | 737f3125ec8f109309ae7c8f16d1983f993b027c8af0d056ddaa6d50bfd93c9a
C6284 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\start_n.py | f7dcd0694141700249d70029053f55b3f36d33ebdd396b84c6a71da4b7c325a0
C6363 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\keeper_n.py | a6db6c096278135490d5f0cc44ba473e92680b0c5163aa355442c65d0d79b626
C6429 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\preflight\WIRE.txt | c91c6b46e02d1958c8a5b73a25426dddbcf7e2c4f54b34bde9c54d886aaaf380
C6676 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\parent_inproc.py | f40ee86a8363daf6f8d7d79afeba238dc5effb6869d71f5d520026fe7b41381d
C6714 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\join2.py | 4ae07b274eb1a494d1c9c63a1f58a02af0ccbad4f95d980d9fb23e3ebeae4a6b
C7001 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\HANDOFF_ND_KIT_r2.md | 239aa6203827aa6709b194d3b9e0302fd83bec8257089781b9fe3994b63f4663
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7019 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_ND_ORIGINAL_KIT_29O.md | f58e97f7b918c26d284e2c517f5d90d2197a2ae2678b2760c67f6f6ced2380b3
C7057 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_CONTACT_29P.md | dda09333b57c1af86d934317f0d4e930d5737d432f5acce12ef778d0e31c4cd7
C710 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n2\load_n2.py | fdd117e91071bbfc735b24e1cab6ecb16c506d70cc242fd9abc74d655bf4edd7
C7104 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\OBSERVER_PORT_P.txt | 6863a6f68fcd58e937277eee7f51d65d626a14c99d216d2f729a0e77fa573c89
C810 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\runtime_n\runtime_n.py | b4fa356a10fa485c45f35e4a19b8a52cdb99016fcb97e746e981a0ce6151d664
```
