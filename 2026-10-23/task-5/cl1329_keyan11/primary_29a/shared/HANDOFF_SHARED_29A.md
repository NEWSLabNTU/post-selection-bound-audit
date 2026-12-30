# P12　29A 三颗共用模拟目标交接 [C2950][C2951]

Tier 1 - 单颗残差即使正确，三颗也可能使用不同目标。联合入口把同窗三颗绑定到同一只读目标，单颗验收只保留其原有用途 [C2943][C2950][C2952][C2955]。
Action: none

## 1　第零步与首件界限 [C2900][C2901][C2950][C2951][C2953][C2954]

续单、原令及首件交接的相邻旁证存在、末行通过，摘要及填后绑定相符。第零步原输出在上级 records/zero_shared.txt。首件 p12_bridge.py 第 153–154 行按颗改变位置，第 189 行用该颗校准位置起算目标，故原 96 例只证明单颗投影。与补单及 28E 第 21 行理由相符，查见范围内无相反证据。首件与其文证已先交，未改原件或重跑首件 [C2902][C2924][C2943][C2944][C2945][C2950][C2952][C2954][C2965]。

## 2　共用入口和真实缺项 [C16][C185][C2916][C2919][C2924][C2952][C2955]

在首件投影和共用模块同一导入环境中调用 shared_target.py 第 99 行 `run('Wayformer', 'plane', 'both')`。第 46 行先按格、主视图、几何、世界、窗键与人工原锚构造目标。AutoBot、Wayformer 用 F0，NDPNet、DenseTNT 用 F0-29。视图名与锚表只在合成轴上绑定。第 64 行复用原 _toy 和 _project，止于旧单颗目标构造之前。返回原颗序的三块，每窗保留键、折、锚、校准、残差、动作与位移，同窗三颗引用同一只读目标。第 81 行核次序和身份，逐颗逐帧核目标减本颗校准等于残差，并由校准加残差还原目标。三颗校准互异。空菜单窗也保留 [C2924][C2952][C2955][C2956][C2961][C2965]。

**下一步所缺。** 各格仍须分别绑定真实主视图、原锚、三颗同序支持和折、无标签成员、首选轨迹及特征。真实校准场及生成、原配权与过门、一般二维多臂拟合和求解、原域演练、首读逐窗重现均未证。只固定人工小例，未把信号或精确等式设为真实生成规则或容差。未算 28E 四数，原合并顺序及其条件保留。本次无外部目标、示范或文件入口，不增原域或实读权限 [C185][C2900][C2919][C2943][C2950][C2952][C2955][C2958]。

## 3　验收计划和原输出 [C2956][C2958][C2959][C2960][C2961]

PLAN_SHARED_29A.md 按性质逐行预定脚本、预期来源和单改反例，文证通过后 verify_shared.py 首次运行一次。records/verify_shared.txt 第 15–47 行为四格、同轴及平面、四种世界的 32 个联合例，每组三颗三窗均过。第 48–53 行分别只改单颗目标、窗序、锚、视图、世界或残差，六例均按预定原因拒绝。第 54 行调用期间开件、列目录、连接、子进程与系统命令的监测事件为空。四个模块路径与摘要、脚本前后摘要、退出码和通过标识见同一记录。监测不含模块装载、解释器启动和原生系统调用。手例范围限共同目标接线 [C2955][C2956][C2958][C2959][C2960][C2961][C2965]。

## 4　前提底单和破坏性命令扫描 [C2902][C2940][C2941][C2942][C2962][C2963][C2964][C2965]

原样附 records/session_shared.json、records/audit_shared.txt。Codex 本会话从首件起至续件取页点，两页含 76 条命令、27 个新增文件事件。逐项前提与对应节、工具和首件背景见扫描底单。未命中破坏性命令、越界变更、直连或系统命令失败。无服务器命令、SSH 行段或本轮指定而缺失的文件。未核实物不推定不存在。V8 内部编辑未纳入命令事件，首件自用写稿缺右括号的首错、诊断、原因、差异及唯一另版修正沿首件第 4 节，续件无新增修正 [C2942][C2943][C2962][C2963][C2964][C2965]。

取页后工具手补为 pages_shared.js 后摘要及回读、底单保存与摘要、audit_shared.py 与原输出、本文及摘要、gate_k.py 和绑定文证工具、相邻 CLAIMS_HANDOFF_SHARED_29A.txt 与 records/gate_end_shared.txt。终稿文证据实际回读另交 [C2920][C2957][C2962][C2963][C2964][C2965]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 第五版主文与补充 01、补充 02 第九版、补充 03 第十六版及签字附页并用，相冲依附页 [C2900][C2903]。

```claims
C16 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\book16.py | 6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83
C185 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C2900 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29A_r2.md | d5788d007b0b955e3d9a17f0a227756a953775b36fa56bc6d57e5adcd61e3046
C2901 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_PRIMARY_29A_r2.txt | 1e8196367396bbd05c68aea7dbcb173582408106352bd265b34d5e9faf046a5c
C2902 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C2903 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_COMMON_FOUR_R16_SYNTH_20261228.md | a679403f5a95b31c87cacac6df2f817b55d58bb0f93e7ecf4e0e1a072406e17b
C2916 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\exact16.py | 377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc
C2919 | sha | T5\cl1329_keyan11\primary_29a\records\contract29.txt | 3e45a7209e3f1bf6c7f46ec6f00f092274d9827e18ebac04145bc142267955ac
C2920 | sha | T5\cl1329_keyan11\primary_29a\gate_k.py | 43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569
C2924 | sha | T5\cl1329_keyan11\primary_29a\p12_bridge.py | d812df3698605c5ef7c4c7a5608c20fa17bd18d719e9d3b45cb536872ad6479d
C2940 | sha | T5\cl1329_keyan11\primary_29a\records\session29.json | 3f92037fa626e68862be6b1d70af97059b36748ce3c0693e7bd6459d89376645
C2941 | sha | T5\cl1329_keyan11\primary_29a\audit29.py | 85a20bfb5ec17336353e47758531a7f060e62ceadcc3be3f576894004ee9a9d3
C2942 | sha | T5\cl1329_keyan11\primary_29a\records\audit29.txt | b741eeed8755b835721c49a891bbee22bffcbeb9875d66ee1869a9821b5ba84a
C2943 | sha | T5\cl1329_keyan11\primary_29a\HANDOFF_P12_29A.md | 8e20bffcaa61e99cefb92b6e4ea62f1dd64d2c3576cfd9cd702776eb0c59f5af
C2944 | sha | T5\cl1329_keyan11\primary_29a\CLAIMS_HANDOFF_P12_29A.txt | c632382aec51019dfe6d7d575ab74cfc36e0d6bf709d2c6ac8b638aea91e07c5
C2945 | sha | T5\cl1329_keyan11\primary_29a\records\gate_end29.txt | b8e217336333b3c9f5881e1a757bb84e384faf4042dad46dc42b806d8e61fadf
C2950 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_SHARED_TARGET_29A_ADD.md | 3cbe25b90ed4c2f9196e97bbc503023f1a16eddfd3e1d1472a70fa419a7abf98
C2951 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_SHARED_TARGET_29A_ADD.txt | 6fc8e21cad146d587a46283a34410b849eebee712800f635efb37061f3aa31db
C2952 | sha | T5\cl1329_keyan11\range_a04_28e\CONDITIONAL_REGISTER_28E.md | 2914da6d920d6e769f4d2513ca764968dc332cc3228e2a442a638b92a9d70328
C2953 | sha | T5\cl1329_keyan11\primary_29a\zero_shared.py | f92e8de52db251aa770535ad57f46a5e9fbae4ff68a31ba30bca469bb2de34ef
C2954 | sha | T5\cl1329_keyan11\primary_29a\records\zero_shared.txt | e4b44522936f381d06611b816c20ddc9440240b75600cc7db4b8a857606d149d
C2955 | sha | T5\cl1329_keyan11\primary_29a\shared\shared_target.py | 1d8c5994041b056cddb6510615a5f78bb9982a71b65b0aa1cf21b98f3edd7361
C2956 | sha | T5\cl1329_keyan11\primary_29a\shared\verify_shared.py | a5bb5bc1ca519beb45bfd36c2c4c00ed97add9508a07aa6785f623fbec9751f3
C2957 | sha | T5\cl1329_keyan11\primary_29a\shared\gate_k.py | fafeede4a0e31752479749c83ef7d4fd0bf4740b9b7624294efdeff2ef8d20d8
C2958 | sha | T5\cl1329_keyan11\primary_29a\shared\PLAN_SHARED_29A.md | 6f46f8b62f52cdd6c86930c8e262465b4f88c08fec3aed25c0a1346900857743
C2959 | sha | T5\cl1329_keyan11\primary_29a\shared\CLAIMS_PLAN_SHARED_29A.txt | fc0a388f7c956119b97921e315b651c5939e62963528f1b17b5a25af7d1c96a0
C2960 | sha | T5\cl1329_keyan11\primary_29a\shared\records\gate_plan_shared.txt | cf3654b7d7a3d696c7a9fa1ed26f53366b8a6d352c6bca0b7a460761e0719521
C2961 | sha | T5\cl1329_keyan11\primary_29a\shared\records\verify_shared.txt | 763541d8fef1f5a1627179cf468628a7122fd389b759a8a0ef14f1f77f0fc9f0
C2962 | sha | T5\cl1329_keyan11\primary_29a\shared\pages_shared.js | 028e2d53015c37a0f88de3350de0d61d12ae09f83c42c7f67c88562b4277b355
C2963 | sha | T5\cl1329_keyan11\primary_29a\shared\records\session_shared.json | d60879d898cf9597fd14f86c914b082788dae37636ed25df1fe77464cae76f79
C2964 | sha | T5\cl1329_keyan11\primary_29a\shared\audit_shared.py | 9b61b932628eb532a02e20737703fef5dd46242775ff35d7e6c69d6750ee7b2d
C2965 | sha | T5\cl1329_keyan11\primary_29a\shared\records\audit_shared.txt | 69c79400fb8a6ef9c70b8cbf1c4805bffb7375cc68a532e4cf3791ba6792d4e1
```
