# 29N　07 独立软件部署取证候选验收计划 [C7600][C7601]
Tier 1 - 误用另一颗的静态观察将掩盖版本或路径差异。本件仅供审阅，未发站 [C7750][C7753][C7727]。
Action: none
台北 2026-12-29 13:18。按第 07 版两技能、纪律 v4，限 T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n 的本机新件 [C13][C27][C1800][C7763]。

## 0　第零步 [C7600][C7601]
原令 c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37 [C7600] 及回执 e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64 [C7601] 均核填时与末行。软件分支沿原令，测量短口限容量。已交 06 只核旧证。未发现统筹所提版本缺项与原证相抵触。只在本机核原模板中软件引用与部署程序文本，不取被引用的实物。两颗软件路径与版本依据来自原稿四步各自的 worker 和绑定模板 [C7602][C7603][C7604][C7605][C7706][C7703][C7624][C7625][C7694][C7695][C7751][C7752][C7727]。

## 1　增量验收 [C7696][C7852]
候选 P07_VERSION_29N.sh 725b1c646f38800bbfe41d199abdfd16242dada4f46d911b0b5574c2fea43800 [C7696]。程序 本目录 accept_n07.py eb5a80433d5a1bf74959cf66d5812806b12597c32061a4549f179d1616df8a73 [C7852]。只在内存抽出 Python 段，先核全部实路径文字及期望字节摘要，再以虚构文件和同构散列替代。仅写 records/accept_n07.txt [C3895][C5460][C7692][C7693][C5040][C7759]。
R1　本目录 accept_n07.py eb5a80433d5a1bf74959cf66d5812806b12597c32061a4549f179d1616df8a73 [C7852]。07 两步的 15 个名字、位置与版本按部署稿逐一相符，原入口只取设备帮助。手例原用户与正确根通过。单改宿主、用户或根节点任一即退 5 [C7752][C7755][C7756][C7692][C7693][C5460]。
R2　本目录 accept_n07.py eb5a80433d5a1bf74959cf66d5812806b12597c32061a4549f179d1616df8a73 [C7852]。正例 15 件各读一次，回全部预期版本。对每个文件各自仅改一字节须拒。以 mtr_binding.py 为例另核别名、符号链接、短读、路径漂移各单错拒绝。均回收全部句柄 [C7753][C7756][C7757][C7758][C5460]。

## 2　前提、边界和后续扫描 [C1800][C7600]
上列前提仅支持未发版本，正例不证明签发、实际部署或加载。07 历史测试记录不可顶替当前来源。本分支无站点号。原错误、完整扫描底单和实测行政证据随正式交接附上 [C7762][C7728][C7758]。

SUPERSEDED-OK HANDOFF_P06_DEPLOY_29L.md 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5597][C7600]。
SUPERSEDED-OK ssh_log.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C3895][C7600]。
SUPERSEDED-OK d03_scoring_r3.sh 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5040][C7600]。
SUPERSEDED-OK runtime06.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C4607][C7600]。
SUPERSEDED-OK WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5045][C7600]。
SUPERSEDED-OK P06_DEPLOY_DELTA_29L_r2.sh 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5460][C7600]。

```claims
C7600 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29N.md | c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37
C7601 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_PRIMARY_29N.txt | e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64
C7602 | sha | T5\cl1332_mtr_nuplan_118\primary_29n\step0_29n.py | 29576a5220084690d9c123cc37aaba6fc64f35c3d85e25b8276f202837b5f489
C7603 | sha | T5\cl1332_mtr_nuplan_118\primary_29n\records\step0_29n.txt | 90681990b6686e00516dc8bc617bd32b2d81ff9f1ff12e4e70a187d1ea22a926
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C5597 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\HANDOFF_P06_DEPLOY_29L.md | ab8b4210379643924121ef1a2f80d3d091f3c1d3d9030a8fdb6f4fc96d68877c
C3895 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C7604 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\basis29n.py | c7dda6e1c6fa1986282471feb0fc083c753aa5c5c2f388319d6c90937e1fcf36
C7605 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\basis29n.txt | e7c0932bc1ad0c8d22dc8a5016a6837aa0b90f450399e0662b2d9889838d233f
C5040 | sha | T5\cl1332_mtr_nuplan_118\exec\site241\remote\d03_scoring_r3.sh | 3c09888670a906ee223316bf89ea3d62179566dfd33e2c5881a732ebc5690230
C4607 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996
C5045 | sha | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md | bdfd614325522acca5300bdc8be1ea93abcac7d07d0c540bebce20d20dbf740e
C5460 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\P06_DEPLOY_DELTA_29L_r2.sh | e0bad52faca36a30b4c92c1b71a5508461badb1e32e58743692fccf646d60b1a
C7624 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\sources_29n.py | edcd38e438144d83458f475f7231c2fb7b442935125812f9f809c4fbcc4ae4bf
C7625 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\sources_29n.txt | e9a372efe95df90bb3e71e2a10c01ba3a4ff7c8fb3ca843c50e60a1135b68d7e
C7630 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CAPACITY_ORDER_29N.md | f21a542559dc9e9506c46286b1f9e3cf9752f68d4c8033c61c5e17ec9ef713f2
C7692 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\review\03_s07_f3.bindings.in | 37c8cf9c9659ef0cc67c5363af69e0f137b25fcf8b63c68b171218b55152c61a
C7693 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\review\04_s07_score.bindings.in | f7bbdec0053016f6132eda3126f45431288f721fd5dc3b53cc6cf38c3b2f61ee
C7694 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\origins_n.py | 7e0dcf8ba500523c81f038571b0ad1aefbdd95f77d7d1fc5c265bb382b358bdc
C7695 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\origins_n.txt | 8bcb45dca852f4cc8b694b386caddbc88b16280d1cf06dcd691dbfe5c55c8f19
C7696 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\P07_VERSION_29N.sh | 725b1c646f38800bbfe41d199abdfd16242dada4f46d911b0b5574c2fea43800
C7852 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\accept_n07.py | eb5a80433d5a1bf74959cf66d5812806b12597c32061a4549f179d1616df8a73
C7703 | line | T5\cl_mainline_coord_resume_20261226\takeover\CAPACITY_ORDER_29N.md | 5 | contains "本用户配额只读"
C7706 | line | T5\cl1332_mtr_nuplan_118\primary_29n\records\step0_29n.txt | 3 | contains "C7601 last observed RESULT: PASS"
C7727 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\HANDOFF_P06_DEPLOY_29L.md | 4 | contains "包内 15 件逐件匹配"
C7728 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\HANDOFF_P06_DEPLOY_29L.md | 19 | contains "真实 REVIEWED_ENV_29K.json"
C7750 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29N.md | 5 | contains "列 06 和 07 不共用项及实际可发请求"
C7751 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\origins_n.txt | 113 | contains "06 two purposes same software observed True"
C7752 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\origins_n.txt | 114 | contains "07 two purposes same software observed True"
C7753 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\origins_n.txt | 119 | contains "member mtr_binding versions different"
C7755 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\P07_VERSION_29N.sh | 115 | contains "directory(ROOT)"
C7756 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\P07_VERSION_29N.sh | 128 | contains "len(sources) == 15"
C7757 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\P07_VERSION_29N.sh | 145 | contains "P07_STATIC_ONLY"
C7758 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\P07_VERSION_29N.sh | 146 | contains "installation_verified=False"
C7759 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 18 | contains "scoring_entries"
C7762 | line | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md | 23 | contains "单测两颗各"
C7763 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29N.md | 4 | contains "原权、原控制和一次性界线不变"
```
