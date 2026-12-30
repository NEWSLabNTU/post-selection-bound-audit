# MTR WOMD 余项受托接入　独立本机交班 [C2750][C2790]

Tier 1 - 错位会把不同批记录混在一起，重复办理直接差会超出用途。只供本机工程核收，保留原故障和批准边界 [C2750][C2709][C2786]。
Action: none
研究规范第 07 版。台北 2026-12-28。此次仅在 speed_remaining_pc_1228 中完成另名候选和一次自造验收，未接站、申请实号、取原造数或真实研究件，未重开原表、取得速度实值或动标签。此前清点和行政接口单独交。以下事实限本机 [C27][C2750][C2790][C2786][C2808][C2809]。

## 一　第零步、首证与接续依据 [C2751][C2791]
1. 原余项单和接续单均先核旁证存在、末行通过、填时绑定和收件两项摘要。原单三十二项、接续单十七项逐件核回。首单的双斜线使 stage 早于 missing-position，原始输出仍为失败。原趟已交两支持直接差，余项不再办理。接续前独立核到旧编辑器前缀两处非 ASCII、第二次失败及尚未写出计划、确认件或合成结果。未见与这些理由相反的原证 [C2750][C2759][C2752][C2701][C2702][C2703][C2704][C2709][C2710][C2741][C2743][C2790][C2792][C2793][C2794][C2795]。
旧工程停报 STOP_REMAINING_EDITOR_28.md 与回执保留。本文仅更新该停报第二、三节中“还没有计划、没有合成结果”的状态，第四节行政缺口继续有效。旧稿中的未获再办以该稿落笔为界，后由本次接续令另裁。原速度首例不转为通过、不改跑旧件 [C2786][C2787][C2790][C2709]。
第一份计划编辑器 plan28.py 源码解码失败，工具退出一，派生两项日志读取因未建文件报缺。首回显存 first_editor_output28.json，原值见 diag_editor28.txt 与 raw_chunks28.txt。第二次编辑器保留前缀，只转义末行，全文 ASCII 实为假，editor_evidence28.txt 第六行退出二。原值和两处过滤串见 editor_raw28.txt。首次在本会话 34760 行，第二次在 34815 行，两个返回及 34965 行首次本机验收回显原样摘录于 response_origin28.jsonl。两次均未进入候选验收 [C2771][C2772][C2773][C2774][C2775][C2776][C2777][C2778][C2779][C2780][C2781][C2811][C2812][C2813]。
按接续令另存原因、两个常量的实际值和末行分段转义，原始正则按原值保留斜线和标点。新旧检查工具差异 checker28.diff，编辑器差异 source28.diff。全文 ASCII、两串、原计划文字、调用参数、整棵语法树、源和输出身份一致后才用 write_exact28.py 一次，旧错入口未用。计划实际正文在验收后与第一稿文字逐字核同 [C2796][C2797][C2798][C2799][C2800][C2801][C2802][C2804][C2805]。

## 二　候选入口与差异 [C2750][C2754][C2755][C2756][C2757]
2. 本机入口 custody28.run 接受 Holder，调用 route28.once。身份与独占端为 office28.Office，独立确认与事实退出接收端为 peer28.Peer 和 collect。无发站入口。软件摘要和生成记录见 records/build28.json、compose28.txt，逐行差异见 changes28.diff。原候选到本候选各处如下 [C2724][C2725][C2726][C2764][C2765][C2766][C2767][C2756][C2757][C2806]。
- 原 admin27.py 和 planted_admin.request 按字节复用。仅 lab28.py 的新造批把种子目录与阶段名拼成单斜线。受验投影未折叠斜线，原末版名称、目录、唯一性和逐件位置证明要求仍在 [C2722][C2723][C2727][C2760][C2761][C2768][C808][C2764]。
- 原 reduce_join 的 donor 计算和两支持直接输出退出此次路径，路由与独立端仅接受余项字段。植入和空白两批以原解包与逐行校验逻辑投影其余臂，不解码供体总量、选择或门位。正式批调用原三颗核，补位第二差需要 Sdonor|F0、Sdonor_choice 和真门，三列仍在共同核内使用。保留整件验摘要，所述取列差异指解码投影。未改变真实位、原分母、抽号、原序、门、单位或缺项规则 [C2707][C216][C505][C706][C2763][C2764][C2766]。
- 原两种低速定义各核低层和其余窗，保留贡献、组间配对与低速回退。中高段沿 v3 至 v6、v7 至 v9 原层与各折第七切点。共用原同窗向量和同抽。正式批两支持各保留减 CG、减供体补位、减 N6 补位、减 S 单用与同窗差。逐颗逐折只加 O、U 窗数及两组不带门 C 相对校准的带符号和。第一差全窗带下端严格为正才解读同窗差，任何方向均不推论挑窗 [C2701][C2707][C630][C640][C216][C505][C2763]。
- 工作进程在本机被动记录原解码请求列和直接差函数调用，父进程保留原数值手例和独立确认，比原合成直接差两臂与精确差只用孤立常量。未向受托生产路径注入对照、抽号或结果。普通日志不得接收研究数据 [C2768][C2769][C2770][C2766][C2701]。

## 三　验收计划与首次输出 [C2788][C2789][C2770][C2803]
3. 原单三条性质的逐项正例、单改反例、脚本、预期和管辖出处见 PLAN_REMAINING_28.md 第十一至十五行，原计划和旧检验保留。首跑前计划 SHA-256 db40ef3b31a406a7cfa5795a9e76001450152b8d6fdaeebaffdb7189983a3155，程序 records/verify_remaining28.py SHA-256 5ae8a7167d2df9b7beba70fe8b8a76af87be30a345b1487372fe28c519cc1ae3。首次退出正常，输出 records/verify_remaining28.txt SHA-256 3be1b016060de4265ba9be841795a202fe8c278256aba10cdba14af8eae15177。全件一百六十二行，一百四十一行含观察与预期，含前后身份比较，非独立样本数。程序及所绑定文件前后一致，计划四十八项复核一致 [C2730][C2738][C2739][C2770][C2788][C2789][C2803][C2804][C2805][C2813]。
- 位置。原始输出第一至四十五行。原请求只核文本与编译，未执行。缺一处产品位置得到 missing-position，只移该位置至另一交接目录得到 ownership。两例各九件自造管理件，记录与来源均未取。独立的第一百三十一至一百三十二行，单斜线 single-scope，双斜线 stage。未以提前拒绝代位置拒绝 [C2760][C2761][C2770][C2803]。
- 确认。第四十七至一百零八行。只换空白确认摘要，停在该批 confirmation，取十八件自造管理件、五十七件来源与记录，只认一批，未请求正式身份。完整正例按植入、空白、正式、主点顺序，管理件三十三，清单一次、五十成员、十五末版各一次，三次外部进程独立确认，三颗十五组折合计与合成主点核回。实际选列、未调用原直接差函数、无直接行和旧手例见第六十至七十三、第九十八至一百零五、第一百三十三至一百五十行。每批同域复用材料 [C2763][C2765][C2766][C2768][C2769][C2770][C2803][C2805]。
- 独占与收件。第八十四至一百三十行。正例真退零并采纳，重复占用报 already-claimed。只改真实返回为十一，汇总与原双流一致，保留流和元信息且不采纳。撤回报 revoked，管理件和来源均未取。四个预设失败工作进程各真退九，未获采纳。合成目录与原始输入输出逐件索引见 evidence28.tsv，数据目录只含本轮造例 [C2762][C2767][C2770][C2803][C2805][C2806]。

## 四　外部依赖与下一接点 [C2786][C2753]
4. 原同源批准仅准脚本核准后在原域按首读无标签输入原序取当前帧自车两分量和有效位。第一个可审入口仍为原文 planted_admin.request。植入批检查与交接各至多一次。前件对原交付第 199 行，后件核放行、索引、验收、目录、来源和三件末版。具体字段和按批次数已单列在原停报第四节，原口未发。若先取两件，必须明确可信留存与后续计次，不能拿投影当原字节 [C560][C332][C2723][C2753][C2761][C2786]。
- 单目录依核同的交接唯一性，多目录要逐件独立证明。两批实物及其独立对照、原身份绑定和确认均未获本次实证。空白与正式各自仍缺本次签发的批次绑定、位置、独立参照与受控接收。先两批确认才可触及正式，正式须在原受限域核全窗 S 未舍入点。此前三颗合并及原趟核收可作历史依据，不可充这些条件或重取借菜单行 [C350][C2703][C2709][C2701][C2765][C2766][C2786]。
- 还需前台原口授权、时段、撤回与独占、独立接收及真实退出证明。计算只用 CPU。完整手例工作进程的 tracemalloc 记录为 12614935 字节，非整机峰值。原矩阵单项与估量见前件，须按实有余量扣承诺核内存和盘预算及峰值。本机没有证明现场可用量、原通道或外部签发。未自行推定本机外部命令与站端一致 [C2701][C2786][C2765][C2767][C2769][C2805]。

## 五　前提文件与破坏性命令扫描 [C2807][C2808][C2809][C2810]
5. 本会话 Codex 自写 audit_end28.py，行 34344 至 35010，覆盖八十八条工具输入。原样附 records/audit_end28.txt、session_end28.jsonl、premises_end28.tsv。五处词法命中为 34390 的会话筛选、34610 和 34840 的扫描脚本、34876 的停报文字、35001 的扫描说明。未见本轮实发或破坏性命令。此前底单及同窗独立清点的前提链一并保留。本次扫描只认工具输入的文本，不自动展开存储函数、门内调用、程序的动态文件或截点之后的步骤 [C2782][C2783][C2784][C2785][C2807][C2808][C2809][C2810]。
手工补列。V8 辅助函数新增文件、取脚本摘要，从 T5 调用 python -IB -X utf8 加脚本和原摘要，文证程序再取文名与稿本摘要。子进程与退出反例命令分别在验收脚本，文证入口由 document28.py 调用，门按设计读绑定材料。截点后回读底单、原计划与摘要，再以 origin28.py 从同一区间原样保存五条工具返回，属第一、三节前提。新增本文和文证回执及门输出属工具与交班。此前缺失的编辑器产物和列目录记录见 editor_raw28.txt。本站没有命令、观察时间或新 SSH 记录。未列查任何实际材料，未以未查作不存在 [C2758][C2770][C2781][C2811][C2812][C2813]。

```claims
C2750 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_SPEED_REMAINING_CUSTODY_PC_20261228.md | 1f1f215757416fd93fe4fd218ad98f032422c539a7b30c359fd311af0ba702b3
C2751 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_SPEED_REMAINING_CUSTODY_PC_20261228.txt | 41db74348612c11857a41fa1321281c76a0a0213e231360b01ddc71b8d5cf2eb
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C216 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_folds_1226\fallback.py | 409c80c2bed8eb4f3b515158e57a6a420f689c0f1e2babeda045c7b583dbc046
C560 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_MTR_SPEED_20261227.json | 4b593b62aa08e891fbcc9f23256d1ff482549d2fa9c1c3860dc1056a8a2fd080
C332 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.md | 104ce8a1026d4b2e2bc6ec219f1861d5a8e27580c5439252fb3abc21793e53ec
C350 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_JOINT_AND_POSTJOINT_PC_20261227.md | fe3b7816571baf38fc2182ac7e97d0f029c31c419bb4d96e44c9f07f94466f67
C505 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\postjoint_pc_1227\post27.py | 527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af
C630 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\speed27.py | 40d4044f6ed4c6001d7718afef8bfa6860f496820e91ad359cbb3c7c5e4eafb0
C640 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\segments01\segments.py | 2a99058cf594401b0f79d17d203096f3fd54cb0509b9130aa2af84d926253e09
C706 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_join_pc_1227\reduce_join.py | 1deacf02b8945df96654d2b7e52a79e94a626953beb49937bdaa8d1780b8a29f
C808 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_route_pc_1227\join_route27.py | 530648fe458c794d691cef6cb0e0bcb5f40fb20bf21abfe22b9337e785fb2841
C2701 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_SPEED_CUSTODIAN_20261227.md | 45476a605ba6ea40b04c933d66c50d63fca56c656768f16cc55a780c6a03d20d
C2702 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_MTR_SPEED_CUSTODIAN_20261227.txt | 2a846b383e13b65916ed417eaeb3f74d8a68f5e6babafb44682c49aa1276e9d0
C2703 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIVED_MTR_SCG_12749_20261227.md | 63005c08ea731c19e284e5b3704668ef6d976a29ec78dc33d38baa91011591e0
C2704 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIVED_MTR_SCG_12749_20261227.txt | dbf8844b74d58ecd67f0886c70f2590825b9c0c2f6473327a7125c28183c305c
C2707 | sha | T5\cl_mainline_coord_resume_20261226\takeover\QUEUE_FALLBACK_SUPP02_20261226.md | 97e10e9848e224470c104097d1074736e6dae9c766bf7435ede5942959a9cb72
C2709 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_custody_pc_1227\STOP_CUSTODY_FIRST.md | 50e29a430c02f0b46dd61364aca64fbd4f5b3e7655964db7d69391005845de3d
C2710 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_custody_pc_1227\CLAIMS_STOP_CUSTODY_FIRST.txt | 370dd922d62fa07f0262530d3183ba8eaef87687843aa9fd1a7886a5ed7a8a8a
C2722 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_custody_pc_1227\admin27.py | 1ea1cfed1553013186a514fb47da45eed843fb59852907a2f2f57578fa3afc92
C2723 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_custody_pc_1227\planted_admin.request | 5d4b7a8cc646222332bb84d362f989e0083fb22baf360a74bd13ae00295f0118
C2724 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_custody_pc_1227\custody27.py | d82469b3dd605d032a9bf82b481ed97a56fdaf3117f40509cf3f7e468668edf3
C2725 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_custody_pc_1227\peer27.py | 6c4087b18b35ac079c0163a34a5cffb81057f2d1770952f0cfcd6867213c3864
C2726 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_custody_pc_1227\office27.py | bfc9af9bb39080f7e7039b61be924ba72114450268ac38bc2947400e45166919
C2727 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_custody_pc_1227\records\lab27.py | 5bc75279ddaeee2151ce97bd274331f66e255ce7ec29bb45d42f494c33113b83
C2730 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_custody_pc_1227\records\check_custody.py | 71a8a6700ad76a7d7df8a505aa84ff4bcf984932ae4bfd20ade0cb51fa45ab68
C2738 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_custody_pc_1227\PLAN_CUSTODY.md | 4cf0e3e2a78a812b0f8c3f0f316499c26c68b7b8d4f255c73b9602882454ce02
C2739 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_custody_pc_1227\CLAIMS_PLAN_CUSTODY.txt | 7d099dff7e3eb68fd299aa551a4b3c6397e8acfa8a8d9b6fd8ec58e013fb467f
C2741 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_custody_pc_1227\records\check_custody.txt | 67afdd6a7320ba1bb8a47c982a1a08956c76915ffcda0b105ff9909866f1fc64
C2743 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_custody_pc_1227\records\first_raw.txt | 726f01ee84c75e903d767421ba3c22e80f46124ff30a4040508f221894b48672
C2757 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\changes28.diff | 4f6fb9986fab936bd9292b53837a8a5ad1e4b6547123e3912e98979f7bd5d9ca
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
C2752 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\initial28.txt | ea2e09ae0c6caf5da4c63fc09b084e8f7f0f54acbd6e2da2f335a6cfd55f036d
C2753 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\coverage28.txt | 5ad0a032201eb85da518cdc183f6b212ac3b78004eaef8d5f980551455a1170b
C2754 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\WHY_REMAINING_28.txt | 1ca2e9f5d1d232f8b6c2a4c6114743f3224780f1ca827acd0dea2bb574f18ce7
C2755 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\compose28.py | 46273e40f4bf725855f18d4f187b228a07d68394460a1be0618548019b7b7b46
C2756 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\compose28.txt | 0c7093a5569e5bbd2f9253ebeda741262cad3b3e0dfd071a77d402db523cf0e6
C2758 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\document28.py | 42be6fd97cae783dac21841f0528b6b9afcced8f1e3f6c86bd257be0b1affa42
C2759 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\pc_status_1228\records\receive_add28.txt | 7a4fc1b462a5fb1a9f2030443c16dba8cb69d7f127e41ef020e2057be21ff405
C2770 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\verify_remaining28.py | 5ae8a7167d2df9b7beba70fe8b8a76af87be30a345b1487372fe28c519cc1ae3
C2771 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\first_editor_output28.json | a79bbd33372a1743bc70917a2ed51b3b8c6742e01aeec922d87405f4a5b2082b
C2772 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\plan28.py | a41c0ead89dc03c43aec197fe8227d19ae62a584223e265f65373f0e9bc2e835
C2773 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\diag_editor28.py | ba34ceef6b64db7d7c6f6d67899770b0340458a06159877d88735b82162ce5bd
C2774 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\diag_editor28.txt | cbd17c4145bde613146668f5d063d755412a48a08068cc943055b6917d0cfc76
C2775 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\raw_chunks28.py | 3bdf28dbaf3cc5b121d4a5e97a9819615f3f07de4de6c062db3fd1aa981931a2
C2776 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\raw_chunks28.txt | dad5411fb8872e6904842ddf2793564b7dc1aa19b54c915ee24f8799aa5d36cc
C2777 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\EDITOR_REASON_28.txt | ecf9d12e558428cfe0e21574c999ead1ffce011e33250177d96a13cfc7e68910
C2778 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\editor_evidence28.py | ccb208d850a9084c635758c55d807851b2b21bd303e3e8af1bd6d252328c918a
C2779 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\editor_evidence28.txt | e38358fb4b6c262672dddfd9bc05cef9336849e4bec1025a58a1826dd9174030
C2780 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\editor_raw28.py | 882dc50ed8b66109b9fd65f4b5e5108e902b25c4ff6a1a12f1f89d4dd22c19da
C2781 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\editor_raw28.txt | 2c07fb5aa1ff700097c1636dc708251736c02305247b9120fb9e684f9d8ede9b
C2782 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\scan28.py | f6f6ff107e83089463311d47be0cf056a86b52484b52185cccd04020a01d2c70
C2783 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\scan28.txt | c754410fdb711fc68c304fc5a83f4dcca47402706e354e66d9d8e42e27631041
C2784 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\calls28.jsonl | a28a72a0eea1d301fbe442bc34f9ef4a0163c12f392bd6b4c9538a2b6de83fe6
C2785 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\premises28.tsv | 8d3fa7b2fc00d7add4a2ca9df17eccb5d8f568df21dc12f0ecb30da4261415b9
C2786 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\STOP_REMAINING_EDITOR_28.md | 9a641dc9040faeb2148178dc034f64daa76de6289f67505dda185c5b508dc763
C2787 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\CLAIMS_STOP_REMAINING_EDITOR_28.txt | af3456e0c536983f3cf96684006c5a831649cb825ec622cf3da141b71430c098
C2788 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\PLAN_REMAINING_28.md | db40ef3b31a406a7cfa5795a9e76001450152b8d6fdaeebaffdb7189983a3155
C2789 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\CLAIMS_PLAN_REMAINING_28.txt | a14859ab0b6c2c846f2e575e50a782a412f5aa0f7d47ffea41af2daf3ef2e0bc
C2790 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESOLVE_PLAN_TEXT_MTR_CUSTODY_PC_20261228.md | d38f8c82ba4c552060a4444723d1b3c68cba7cea0b2fca19b30ea346e3f40413
C2791 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESOLVE_PLAN_TEXT_MTR_CUSTODY_PC_20261228.txt | 11d70987ef6944cd4bf226eb75ae42601be6bca9e4c39f16d208bce402b53243
C2792 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\receive_text28.py | 3bc6d7522a8a7f6ee6805075b789504b8ac1b11492e16969cab912069aad6e43
C2793 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\receive_text28.txt | 2feb7638b2c51e6b1c8a64ea7c5954f96ca1db9464a24b55f1d275a87fdc4fe1
C2794 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\confirm_auth28.py | 99dc4468f9e610b9f02225b9d7b7bd52cfccf708fa393d0337144f8601bff730
C2795 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\confirm_auth28.txt | df15496416ee93c0fda42d77733f7ee239a39e5d1c3bbe99feb3acdb609a374f
C2796 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\WHY_EXACT_SOURCE_28.txt | 26d0e78030ffb7a8b358d2e2df71afb301b2786876539858563a307e396ec2dc
C2797 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\confirm_equivalence28.py | 85780a8c4d95909cda4b4631fc62994d33e7bbaadee3f2b7c06b6e86cc1b14a4
C2798 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\confirm_equivalence28.txt | 511102437279bd1615763b3d7fd89dce3a4358c1a82737890af65e7c55c6052f
C2799 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\source28.diff | 77f9d862542a23d5a228dbedf1ef6d37f982a94560904f4effcb92e3e1931e0d
C2800 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\checker28.diff | af8121e2c4c2bd5aacd92c1dc2687a1d1a5933a736c2908b4adeae4daceaa3e5
C2801 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\write_exact28.py | 1a0864d2fa08ae9b4a4610a7606920e13bbb819d5f62a08b1dabfb45279ca24c
C2802 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\write_exact28.txt | 5bd6483eb7dcd54060c7b63ad80fc374d15c5cc5fbbcaf7d8233280c58b4127b
C2803 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\verify_remaining28.txt | 3be1b016060de4265ba9be841795a202fe8c278256aba10cdba14af8eae15177
C2804 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\package28.py | 9ab5e81828872e647a9d15d9f9fa93ba7c9d774a1c125bd98d7320af2eef141d
C2805 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\package28.txt | ba80a58588c94d67bf771f6034847c024d0fd649ef76d803be40eeaa0cc6db0f
C2806 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\evidence28.tsv | fa9ee3a8529a0941708c5341be5ab4d9cc27f54a4a832920ac2adb255e4e6800
C2807 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\audit_end28.py | 1395bee9718225efc1baeaf03884cbc958232f5bcc30f17e3e7bd746c27dd0d4
C2808 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\audit_end28.txt | da6fa5a76bc2704fa04c01a534cf551dc24d47b9f993ddea2a88107e6ea02941
C2809 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\session_end28.jsonl | a168f44044efaef6af5e1c82ad03c271b0759ab801a95452cc8ac578eb2960ac
C2810 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\premises_end28.tsv | b08b75fed291c38c650367adf6fa3fed0870f630be92b2462f16cc4d6cc88710
C2811 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\origin28.py | b35a65c12a6eb75da00916a039502d8dc02cb3c521ad12a1d013715c6f36f9ef
C2812 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\origin28.txt | a23f922a7778c650fc8e1d51277fdfda51ba919588b33c93785e2120c63c4ef6
C2813 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\records\response_origin28.jsonl | 0faab81b242e4257677401c0513706f11584e6cbdfac38b1827008b8a1d90214
```
