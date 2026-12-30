# P12　同一模拟目标接入计划 [C2950][C2951]

Tier 1 - 同残差不能证明同目标。只验三颗之间的新增约束，旧件原判不变 [C2943][C2950][C2952]。
Action: none

## 1　第零步和范围 [C2900][C2901][C2950][C2951][C2954]

补单、原令及首件交接相邻回执末行与摘要相符。28E 第 16–21 行指定主视图和同锚目标。首件第 153–154、189 行用各颗位置构造单颗手例，与补单理由相符。此次不调用原 run 或原单颗验收，只复用无目标投影，三颗目标在合成轴上另接 [C2924][C2943][C2944][C2950][C2952][C2954]。

## 2　正反例先定 [C2950][C2955][C2956]

共同脚本 cl1329_keyan11/primary_29a/shared/verify_shared.py，路径与 SHA-256 见每行 C2956。仅用小例。四格各过四个世界和两种几何，逐组一次三颗，共 32 个联合例。窗序是 toy-left、toy-right、toy-empty。人工原锚横坐标为 5125/2 加窗位乘 1000，纵坐标同轴取零、平面取 1375。校准横坐标为 2500 加窗位乘 1000 再加颗位乘 125，平面纵坐标为 1000 加颗位乘 250。空白无信号，修正世界首窗负 250，位移世界第二窗正 125，两者都有时按窗同时保留。平面从第十六帧改为纵向，同轴均为横向。所有量均为人工毫米值，只为检查共用关系，不指定真实生成法 [C185][C2924][C2950][C2952][C2955][C2956]。

|性质与脚本 [C2956]|正例及来源 [C2956]|单改反例和必拒原因 [C2956]|
|---|---|---|
|共同目标 verify_shared.py [C2956]|同窗同世界三颗共用相同只读目标，逐帧与锚和信号相等 [C2950][C2952]|中颗第二窗目标末帧横向加一，shared-target [C2955][C2956]|
|原窗序 verify_shared.py [C2956]|三颗原窗键序及折一致，不裁交集 [C2950][C2952]|只反转中颗窗序，window-order [C2955][C2956]|
|原锚 verify_shared.py [C2956]|原锚标识与坐标按窗固定 [C2950][C2952]|只改一颗一窗锚标，anchor [C2955][C2956]|
|主视图 verify_shared.py [C2956]|AutoBot 和 Wayformer 用 F0，另两格 F0-29 [C2952]|只改末颗视图标识，view [C2955][C2956]|
|世界绑定 verify_shared.py [C2956]|每世界分别绑定，不借其他世界目标 [C2950][C2952]|只改中颗世界名，world [C2955][C2956]|
|残差闭合 verify_shared.py [C2956]|三颗校准位置不同，逐帧各自加残差都回到同一坐标 [C185][C2950]|单颗单窗残差一坐标加一，closure [C2955][C2956]|

## 3　前提与证据 [C2902][C2950][C2956]

脚本内按固定常量独立逐帧算，不借被查函数中间量。精确相等只用于二进制可精确表示的人工例，不设真实容差。先验本文，后首次单次运行，记录 records/verify_shared.txt，前后核四个模块与脚本。前提扫描随交接。无外部目标、示范、文件入口，不做原域生成、拟合、计量或判读 [C2902][C2950][C2952][C2955][C2956]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 第五版主文与补充 01、补充 02 第九版、补充 03 第十六版及签字附页并用，相冲依附页 [C2900][C2903]。

```claims
C185 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C2900 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29A_r2.md | d5788d007b0b955e3d9a17f0a227756a953775b36fa56bc6d57e5adcd61e3046
C2901 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_PRIMARY_29A_r2.txt | 1e8196367396bbd05c68aea7dbcb173582408106352bd265b34d5e9faf046a5c
C2902 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C2903 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_COMMON_FOUR_R16_SYNTH_20261228.md | a679403f5a95b31c87cacac6df2f817b55d58bb0f93e7ecf4e0e1a072406e17b
C2924 | sha | T5\cl1329_keyan11\primary_29a\p12_bridge.py | d812df3698605c5ef7c4c7a5608c20fa17bd18d719e9d3b45cb536872ad6479d
C2943 | sha | T5\cl1329_keyan11\primary_29a\HANDOFF_P12_29A.md | 8e20bffcaa61e99cefb92b6e4ea62f1dd64d2c3576cfd9cd702776eb0c59f5af
C2944 | sha | T5\cl1329_keyan11\primary_29a\CLAIMS_HANDOFF_P12_29A.txt | c632382aec51019dfe6d7d575ab74cfc36e0d6bf709d2c6ac8b638aea91e07c5
C2950 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_SHARED_TARGET_29A_ADD.md | 3cbe25b90ed4c2f9196e97bbc503023f1a16eddfd3e1d1472a70fa419a7abf98
C2951 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_SHARED_TARGET_29A_ADD.txt | 6fc8e21cad146d587a46283a34410b849eebee712800f635efb37061f3aa31db
C2952 | sha | T5\cl1329_keyan11\range_a04_28e\CONDITIONAL_REGISTER_28E.md | 2914da6d920d6e769f4d2513ca764968dc332cc3228e2a442a638b92a9d70328
C2954 | sha | T5\cl1329_keyan11\primary_29a\records\zero_shared.txt | e4b44522936f381d06611b816c20ddc9440240b75600cc7db4b8a857606d149d
C2955 | sha | T5\cl1329_keyan11\primary_29a\shared\shared_target.py | 1d8c5994041b056cddb6510615a5f78bb9982a71b65b0aa1cf21b98f3edd7361
C2956 | sha | T5\cl1329_keyan11\primary_29a\shared\verify_shared.py | a5bb5bc1ca519beb45bfd36c2c4c00ed97add9508a07aa6785f623fbec9751f3
```
