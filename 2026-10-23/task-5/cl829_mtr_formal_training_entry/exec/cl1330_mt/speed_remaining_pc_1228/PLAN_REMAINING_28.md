# MTR WOMD 余项接入独立本机验收计划 [C2750][C2751]

Tier 1 - 误认拒绝原因会使错批漏检。重复直接差会占用已耗用途。只验新本机候选，失败保留首证并停下 [C2750][C2709][C2703]。
Action: none
研究规范第 07 版。本机新目录，不使用原造数、真实票号、主表、标签或站端。旧目录、失败定稿及原证不动。正文及相邻回执通过后方可首跑本计划。文证工具沿原入口，运行记录在 records [C27][C2750][C2758]。

## 第零步与差异 [C2759][C2752][C2753]
新令与旁证、原单及其凭据和本单所列原件逐一核回。旧例的错误位置在管理端路径核验，尚未触发缺位置校验。本轮保留旧案失败。直接差在原趟已收，单颗两批只取速度所需列，正式补位仍用真供体门和选择列。未见与派发理由相抵的原证 [C2701][C2702][C2703][C2704][C2709][C2710][C2741][C2743][C2744][C2752][C2753]。
先记原因，再由 compose28.py 从旧件另名生成，原行政请求和路径守卫逐字复用。完整差异在 changes28.diff。只核合成受托接口，既有算法的无变化项不复跑 [C2754][C2755][C2756][C2757][C2722][C2723][C2724][C2725][C2726][C2727][C2728][C2729][C2730][C706][C808]。

## 三项性质及单改反例 [C2738][C2739][C2750]
1. 受理身份、位置与原序，records/verify_remaining28.py SHA-256 5ae8a7167d2df9b7beba70fe8b8a76af87be30a345b1487372fe28c519cc1ae3。沿原单第十五行和原计划第一项。新造五颗五十窗按三个批次接入，两个交接目录独立核到每个末版。只删植入批产品位置应拒 missing-position，只把该位置改为另一已交目录应拒 ownership，各只取九件管理件，不取记录和来源。先核请求首命令、内嵌、换行、语法与摘要，不发出。独立接口例只改共用阶段名中的分隔符，规范单斜线应为 single-scope，双斜线应拒 stage，不抵前两项 [C2701][C2750][C2738][C2760][C2761][C2764][C2765][C2768][C2769][C2770]。
2. 原批计算、去重与独立确认，records/verify_remaining28.py SHA-256 5ae8a7167d2df9b7beba70fe8b8a76af87be30a345b1487372fe28c519cc1ae3。沿原单第九至十六行、原计划第二项与新单第八行。父进程仍用原手算核两分组、两段及正式四差、同窗与逐折四项，旧直接差两支持以孤立手算另对。子进程观察直接差函数无调用、汇总无该行、单颗不选供体、正式按补位核原列。正例核主表原位，三次确认，取一清单、五十成员和十五末版，管理件三十三。仅换空白确认摘要应在 blank 的 confirmation 停，管理件十八，来源与记录五十七，正式身份和记录均未请求。逐件顺序、唯一性及绑定照旧 [C2750][C2701][C2738][C216][C505][C630][C640][C706][C2763][C2764][C2765][C2766][C2767][C2768][C2769][C2770]。
3. 独占、撤回、资源与真实退出，records/verify_remaining28.py SHA-256 5ae8a7167d2df9b7beba70fe8b8a76af87be30a345b1487372fe28c519cc1ae3。沿原单第十七行和原计划第三项。新号只占一次，逐次核当前许可和扣承诺后的资源，正例须三次确认、真实退出为零且两流及元信息一致才收。重复占用应拒 already-claimed。只撤回许可应拒 revoked 且取件前停止。各预设业务拒例工作进程真退九。相同汇总与错误流只改真实返回为十一须拒 exit，原流与元信息保留且无采纳件。先缺位置、再错目录、空白错认、完整链与独占及非零、撤回，另核接口及手例。首次外层核验脚本应正常退出，失败即停报 [C2701][C2738][C2750][C2762][C2765][C2766][C2767][C2769][C2770]。

## 前提与记录 [C2752][C2753][C2757]
各行绑定所指管辖原文和本机程序。正式首份输出写入 records/verify_remaining28.txt。前后摘要、首次工作进程的证据、按本会话生成的命令及前提清单随交班。脚本内加载限定在原程序与本机造例。没有站端命令 [C2750][C2770][C2769][C2768][C2758]。

```claims
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C216 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_folds_1226\fallback.py | 409c80c2bed8eb4f3b515158e57a6a420f689c0f1e2babeda045c7b583dbc046
C505 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\postjoint_pc_1227\post27.py | 527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af
C630 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\speed27.py | 40d4044f6ed4c6001d7718afef8bfa6860f496820e91ad359cbb3c7c5e4eafb0
C640 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\segments01\segments.py | 2a99058cf594401b0f79d17d203096f3fd54cb0509b9130aa2af84d926253e09
C706 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_join_pc_1227\reduce_join.py | 1deacf02b8945df96654d2b7e52a79e94a626953beb49937bdaa8d1780b8a29f
C808 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_route_pc_1227\join_route27.py | 530648fe458c794d691cef6cb0e0bcb5f40fb20bf21abfe22b9337e785fb2841
C2701 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_SPEED_CUSTODIAN_20261227.md | 45476a605ba6ea40b04c933d66c50d63fca56c656768f16cc55a780c6a03d20d
C2702 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_MTR_SPEED_CUSTODIAN_20261227.txt | 2a846b383e13b65916ed417eaeb3f74d8a68f5e6babafb44682c49aa1276e9d0
C2703 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIVED_MTR_SCG_12749_20261227.md | 63005c08ea731c19e284e5b3704668ef6d976a29ec78dc33d38baa91011591e0
C2704 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIVED_MTR_SCG_12749_20261227.txt | dbf8844b74d58ecd67f0886c70f2590825b9c0c2f6473327a7125c28183c305c
C2709 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_custody_pc_1227\STOP_CUSTODY_FIRST.md | 50e29a430c02f0b46dd61364aca64fbd4f5b3e7655964db7d69391005845de3d
C2710 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_custody_pc_1227\CLAIMS_STOP_CUSTODY_FIRST.txt | 370dd922d62fa07f0262530d3183ba8eaef87687843aa9fd1a7886a5ed7a8a8a
C2722 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_custody_pc_1227\admin27.py | 1ea1cfed1553013186a514fb47da45eed843fb59852907a2f2f57578fa3afc92
C2723 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_custody_pc_1227\planted_admin.request | 5d4b7a8cc646222332bb84d362f989e0083fb22baf360a74bd13ae00295f0118
C2724 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_custody_pc_1227\custody27.py | d82469b3dd605d032a9bf82b481ed97a56fdaf3117f40509cf3f7e468668edf3
C2725 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_custody_pc_1227\peer27.py | 6c4087b18b35ac079c0163a34a5cffb81057f2d1770952f0cfcd6867213c3864
C2726 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_custody_pc_1227\office27.py | bfc9af9bb39080f7e7039b61be924ba72114450268ac38bc2947400e45166919
C2727 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_custody_pc_1227\records\lab27.py | 5bc75279ddaeee2151ce97bd274331f66e255ce7ec29bb45d42f494c33113b83
C2728 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_custody_pc_1227\records\worker27.py | ec76b3562d57bee2365077b2ad12aadd3659cb5e6c4d7bc4a3d81f8f700f0537
C2729 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_custody_pc_1227\records\exit27.py | 8f3a8627f6d4d849c2b76e82e579f9dbad083aa2aab47ac66963bea2be9ec47b
C2730 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_custody_pc_1227\records\check_custody.py | 71a8a6700ad76a7d7df8a505aa84ff4bcf984932ae4bfd20ade0cb51fa45ab68
C2738 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_custody_pc_1227\PLAN_CUSTODY.md | 4cf0e3e2a78a812b0f8c3f0f316499c26c68b7b8d4f255c73b9602882454ce02
C2739 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_custody_pc_1227\CLAIMS_PLAN_CUSTODY.txt | 7d099dff7e3eb68fd299aa551a4b3c6397e8acfa8a8d9b6fd8ec58e013fb467f
C2741 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_custody_pc_1227\records\check_custody.txt | 67afdd6a7320ba1bb8a47c982a1a08956c76915ffcda0b105ff9909866f1fc64
C2743 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_custody_pc_1227\records\first_raw.txt | 726f01ee84c75e903d767421ba3c22e80f46124ff30a4040508f221894b48672
C2744 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_custody_pc_1227\records\missing_worker.json | 1bf8999d411386c5d872870bcb0243d253cd22d57a9c27609ab09d190391c516
C2750 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_SPEED_REMAINING_CUSTODY_PC_20261228.md | 1f1f215757416fd93fe4fd218ad98f032422c539a7b30c359fd311af0ba702b3
C2751 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_SPEED_REMAINING_CUSTODY_PC_20261228.txt | 41db74348612c11857a41fa1321281c76a0a0213e231360b01ddc71b8d5cf2eb
C2752 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\initial28.txt | ea2e09ae0c6caf5da4c63fc09b084e8f7f0f54acbd6e2da2f335a6cfd55f036d
C2753 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\coverage28.txt | 5ad0a032201eb85da518cdc183f6b212ac3b78004eaef8d5f980551455a1170b
C2754 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\WHY_REMAINING_28.txt | 1ca2e9f5d1d232f8b6c2a4c6114743f3224780f1ca827acd0dea2bb574f18ce7
C2755 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\compose28.py | 46273e40f4bf725855f18d4f187b228a07d68394460a1be0618548019b7b7b46
C2756 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\compose28.txt | 0c7093a5569e5bbd2f9253ebeda741262cad3b3e0dfd071a77d402db523cf0e6
C2757 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\changes28.diff | 4f6fb9986fab936bd9292b53837a8a5ad1e4b6547123e3912e98979f7bd5d9ca
C2758 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\document28.py | 42be6fd97cae783dac21841f0528b6b9afcced8f1e3f6c86bd257be0b1affa42
C2759 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\pc_status_1228\records\receive_add28.txt | 7a4fc1b462a5fb1a9f2030443c16dba8cb69d7f127e41ef020e2057be21ff405
C2760 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\admin27.py | 1ea1cfed1553013186a514fb47da45eed843fb59852907a2f2f57578fa3afc92
C2761 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\planted_admin.request | 5d4b7a8cc646222332bb84d362f989e0083fb22baf360a74bd13ae00295f0118
C2762 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\exit27.py | 8f3a8627f6d4d849c2b76e82e579f9dbad083aa2aab47ac66963bea2be9ec47b
C2763 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\reduce_remaining28.py | c7b5cc5f4b7a903a50a5fe1253dfb35de147ffa85f0494c533e436b0166c06f5
C2764 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\route28.py | 7648664b1b2b6ccf3c96968beadd0d89e031e2f9f7c6491d5aaebe23226f33ed
C2765 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\custody28.py | 7deb979f16d0dc71e79026e59c5919255facd6f3d7a122bf3aef9e33609e1f4f
C2766 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\peer28.py | 64a23dca0689fd55fc846e026f7b925a698304ed2e13acfaec9cfc1337cc768d
C2767 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\office28.py | c60acf4c748a4835b95e4b062e8ce27beb94ba481d2987c9545b5df1c654c1f7
C2768 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\lab28.py | 07ef8ab71d9b33a1f7fcad708352f37282bb85a4d578800be816b3be2a60d2da
C2769 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\worker28.py | 22f390dd3d58291abaae0e53bc5314865d3906802421b5d73d779155cf834306
C2770 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\verify_remaining28.py | 5ae8a7167d2df9b7beba70fe8b8a76af87be30a345b1487372fe28c519cc1ae3
```
