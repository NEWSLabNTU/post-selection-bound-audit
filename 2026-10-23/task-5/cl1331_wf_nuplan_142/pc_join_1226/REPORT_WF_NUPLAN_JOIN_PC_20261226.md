# Wayformer nuPlan 末两项增补的本机同进程交接

Tier 2 - 抽号错位或重选赢家会改变补充结果，实读前可撤回本机候选并保留原计算件 [C16][C80][C85]。
Action: none
台北 2026-12-26 20:45。**补充分析，非登记终点。** 指定三项在自造数据上通过。旧校准内部异常另有一条静态风险，见第 3 节。当前版本限复核，不能直接用于正式评分 [C16][C80][C90][C91][C92][C93][N01]。

## 0　第 0 步与验收计划

派发和相邻回执核符，填时后摘要相同，末行通过。16 个原件的摘要与三组前件回执均核符。原接头传入抽号，校准函数返回时只剩真实与允许不动的均值，原照搬返回的逐行元组也未带赢家。和派发指出的两处缺口一致，未见相反原证 [C04][C05][C35][C36][C61][C62][C71][C72][C73][C74][C80][C81][C82][C83][C84]。

运行前固定 ACCEPTANCE.md 三行、脚本和候选摘要。原流程和两项新增归约在一个本机进程里，用五城、60 日、62 窗的三颗自造数组。主件结束、私存、身份、预判及留存服务为内存替身。原确认后的出手、六臂、供体、照搬、校准、分档和日级归约沿程序调用。主要入口为 join_pc.py 的 Batch.run，传已核模块、独立有序名册和外部认证函数，返回原结果和增补结果两个对象。差异、依赖、合成原输出分别见 changes.diff、pins.tsv、records/synthetic.txt。合成入口首跑退出 0，96 行原记录保留 [C35][C80][C84][C85][C86][C87][C88][C89][C90][C91][C92][C93]。

## 1　同一抽号与开门强制替换

three_join.py 在原抽号产生点记下本窗数组身份和顺序，在校准逐抽损失尚在内存时只传附加目标之后的 20 行。原不动选项仍参加原有计算。新增支直接按每抽合法单换计算，窗口内归约后只暂留标量。门取实际 S 出手，分母取六臂同窗误差，并在 Cal2 清空前逐项核对原 AM 和实选行 [C16][C17][C35][C36][C61][C85][C86][C89][C90]。

合成输出第 24–40、62–73 行。186 个窗次，180 组各 20 抽，伪目标方向与手造原生误差相符，抽号顺序及原始字节摘要相同。含不动的两个均值均为 0，强制量分别为 −125、−625 毫米，后者校准误差为 0。开门无池记缺，关门无池为 0。分母、强制量、供体量的各颗与共同支持依次为 62、61、60 窗。两侧供体贡献加回原均值，比值乘回原分母得到相应金额。改一个抽号或把真目标行算入时按计划拒绝 [C16][C17][C91][C92][C93]。

## 2　原物理赢家与双向照搬损失

transfer_join.py 在原并列判定后取原键、窗号、赢家行和 H，保留弃权。按原排序映射为换出槽、换出对象、换入对象，跨对共用同颗同窗的选择。原两向收益来自同次照搬。cosine_join.py 交出原两套分档。用同目标、原生首选和实际物理菜单作拆分，不重选混合赢家。配对索引来自原分配点，核日签名、各城索引内容及对象身份 [C16][C17][C18][C84][C85][C87][C88][C89][C90]。

合成输出第 27–31、41–50、55、74–96 行。正峰并列保留槽 1，另窗三颗为槽 1、2、3。资格位、名单顺序、物理身份、等长错位赢家、同形状单个日索引变动均被识别。逐窗核两项之和，三对均核回原两个方向的照搬损失。两版各档按原全体权重加回各项，三对先在同日等权。两项在三对和合并上均复用原索引，两种描述带均可用。绝对核对限差为 1e-9 毫米。未独算带端点或覆盖每种非空分档情形 [C16][C17][C18][C89][C90][C91][C92][C93]。

## 3　先后、失效边界与下一接点

合成输出第 24–26、32–37、51–61 行。主件完成、私存及核符后才进入后项。主件未确认不进预判，授权为假或权限异常停下，重复入口拒绝。两支分别注入算术失败，受影响支记缺，另一支在同批数据上保留原值，未重进旧生产者。主件、保留输入、抽号与旧输出的内存摘要前后相同。旧输出比较基准为同次原流程返回、进入末两项总计之前的对象，未另跑未接线版作逐字对照。未测试外部凭据真实性、跨进程恢复、全规模内存或真实持久化 [C35][C61][C71][C73][C90][C91][C92][C93]。

**实装前先处理旧校准异常。** three_join.py 第 57、223、237、240–241 行显示，旧校准若先自行报错，本窗可能不再回调。join_pc.py 第 63–75、233 行在整批返回后才发现旧错误，下一有池窗可能先因遗留抽号触发身份停止。此项来自静态追查，未注入旧校准故障，不计为通过或已观察的运行失败。下一接点是在原校准失败分支结束当前抽号且禁用其依赖，保留旧错误记录，独立核对另一支仍可用，身份与权限守卫保持。原稿与验收不改 [C36][C85][C86][C90][C91][C92][N01]。

后续还需原受托端在同一主件私存确认后交入独立真实有序名册、三颗身份、资格与掩码、同批原缓冲及旧留存服务，核真实权限及出错传播。此次无新增逐窗留存、重开输入、现场动作、N6 起点补量或开发核源，未读研究数据、私表、封存或标签。真实运行另需原权限 [C16][C41][C49][C73][C80][C90][C92][N01]。

## 4　前提与命令扫描

前提底单、源件与动态加载清单见 records/scan02.txt、records/source.txt 和 pins.tsv。派发与旁证支撑第 0 节，三份原规范与盘点支撑第 1–3 节，差异及计算件按表内角色对应，旧夹具只查来源。research-core、research-analysis 按 REVIEW_RELEASE_07.tsv 和 v4 执行。未发现本单应交而缺的本机合成原件 [C04][C16][C17][C18][C27][C80][C81][C82][C83][C84][C85][C91][C92][C93][C101]。

SUPERSEDED-OK scan_pc.py 首次扫描的工具原件，另存第二版保留对照 [C94][C99][C100]。
SUPERSEDED-OK scan.txt 首次词命中原件，另存诊断和第二版输出 [C95][C97][C101]。

按 E 单列。首轮工具正常退出，命令头观察 27 处、预期 0。原值显示本会话第 17073 行为草稿中释放局部变量，第 17197 行为扫描器本身的两个词表。原因、诊断、脚本差异和两次原输出均保留。修订版只区分写稿字符串与实际命令，复核第 16832–17216 行同一批 52 个工具调用，保留 27 个原词命中，危险命令头为 0。十个本地脚本语法树未见所列危险调用 [C94][C95][C96][C97][C98][C99][C100][C101]。

手工补覆盖。两条生成程序只在本目录独占新建或读回，动态载入限清单中的纯计算模块，草稿曾在定稿前修订。扫描以本会话工具输入与本目录程序为限，不递归审计解释器和依赖包。截点后为扫描诊断及复核、回报、只读查阅、交付组稿和本机 v6 回执工具。无服务器命令或 SSH 记录。本轮不代受托签核 [C80][C82][C83][C84][C92][C94][C96][C99][C101][N01]。

```claims
C04 | sha | T5\cl1332_mtr_nuplan_118\return26_codex02\REPORT_NUPLAN_RETURN_20261226_r2.md | d11804cdf6e8acf37b8c8c1e9d212e35a0d7181a50dfe59e4dd96788f3a50902
C05 | sha | T5\cl1332_mtr_nuplan_118\return26_codex02\CLAIMS_REPORT_NUPLAN_RETURN_20261226_r2.txt | c9fed611a552e6ce11f1d11562b1181bc3330269eae3174d5f51eae2a523ee8b
C16 | sha | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_FINAL_ADDENDUM_v1.md | 873548c3064853986f7ad090ef6ecaa755053e2717e31693e1f36aff376e002a
C17 | sha | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_CALIBRATION_COSINE_v1.md | e4a3204dc89338b5938cb5f4253dca81e7bcecba11626a1486dcdaeec301cf10
C18 | sha | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_SUPPLEMENT_v2.md | d00fde9356f3867d63a84490b8bb8352277271672cd9abcc9edc033782864438
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C35 | sha | T5\cl1330_keyan10\wf\approval22\calibration_pc01\flow.py | d7365fccccea4d741cf5b2819d4c31854a0ab9ca359eae989fc3ec3028e00cee
C36 | sha | T5\cl1328_wf_origin\nuplan_donor_pc22\calibration_v1\three.py | 5ad9d9af9ff384f097a257e21afab06aa9a6d317e5a19a1aef0fa5d749316dc2
C41 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C49 | sha | T5\cl1347_coordinator_20261226\HANDOVER_TO_CODEX_COORDINATOR_20261226.md | 07a108e8a30ffd4f92bd0712907a2e15696e4ec3fa5498996655a41254edeaa1
C61 | sha | T5\cl1332_mtr_nuplan_118\wf_final_synth26\pc01\final_two.py | 2d0d751999ff776866046553520fc199b06d1c29fe38d632622953006ab2fc21
C62 | sha | T5\cl1332_mtr_nuplan_118\wf_final_synth26\pc01\synthetic.py | cff8f697cb8bee2187b4c2adcdee05d6ee4b3cf12ff1218b54764dc70305ff99
C71 | sha | T5\cl1332_mtr_nuplan_118\wf_final_synth26\pc01\REPORT_WF_FINAL_TWO_PC_20261226.md | 9e2759c402a39261f84eff83fadbf3d59cfd186b883e9f4022669b5a3f8476b8
C72 | sha | T5\cl1332_mtr_nuplan_118\wf_final_synth26\pc01\CLAIMS_REPORT_WF_FINAL_TWO_PC_20261226.txt | 10cbff6822417368c5e218b08bee8daed842515bd98f9cb6f235e88ec3a6883e
C73 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_WF26_FINAL_TWO_PC_20261226.md | bda2becc483e628cd3bbd376c16896b5ebab1f79fc3c0b28cfc247f049c34c7f
C74 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_WF26_FINAL_TWO_PC_20261226.txt | deb8b01ac00f16bc39ccc484d9eefffabd169e1a33e6b1788974cf90a8989b71
C80 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_WF_NUPLAN_JOIN_PC_20261226.md | 583690c9b2fdc02d4b3b46cabec27392f5b57c155ae33a593d2c243cc6364b89
C81 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_WF_NUPLAN_JOIN_PC_20261226.txt | 703aaf10f514bd0d3409e56a2b6d10023b4fe25d09f5f5265019422915c09ae9
C82 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\prepare_sources.py | 14bffc0c2a5a2af23b48fa5704670a8a1d9bbf709590a4e574c1a26d30e1cea4
C83 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\records\source.txt | 21959b1f42e27b5fc8178ed25d5d9a3b58f645ed4530633951b093800c1114e8
C84 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\pins.tsv | 17790a126b6b19c1130f5c9a1063cf40268b504858b10f87f9b1d06829355019
C85 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\changes.diff | 3eec38e4f3a185e34a7bb28229f89a4c24b924a376fbfbe3d5604b05ba6ec390
C86 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\three_join.py | 4b69b0cfbbcc6bb1247853e83fbe1ff589d9f7ecc30571c47cb06bc8817741f0
C87 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\transfer_join.py | de9f4c3278981875c0f1bbf4c9e9a6c180014198badce0d060a35732dd91860d
C88 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\cosine_join.py | bd8a1b67344e7ac1233dec681a98d821d783ffc0b36d46ad42ca5a8f7d0ff707
C89 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\final_join.py | e2f2310e9eda70d1fed791adba352b3d8a554ad7d7b7ff2ad62ea2454f6cc18f
C90 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\join_pc.py | a44187c54d678792514b9aa8e7c8dc1feba4e94e70b849764474b0e0c04d8554
C91 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\ACCEPTANCE.md | a814f9cb0d3b9070b36061eac867184e45aa11e545aa5b61edfb12e40aa9c057
C92 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\synthetic_join.py | 64ab709c68b3cb16c8658136149299813bfbe2008c8a006c9b6771f01bd1bd21
C93 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\records\synthetic.txt | ae9c672decbe376753c8dee54b6f743001add2a1378766493efc5ef0f95ee219
C94 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\scan_pc.py | 6a55e6fa2dadb731088014371eee22a12a5c94b00bb06915fb11200ed9c27ccd
C95 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\records\scan.txt | a743258f9c8c0df3e231589943de0427a73cb3fc21b4c6ce1a1e8f3bba5b1f5b
C96 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\scan_values.py | 1c07cf0b24a5910d6a2cf3a6be6054c0f55a3fdc9333ad1c339b9bcc7bf67c96
C97 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\records\scan_values.txt | f3f5dbf845cf10ece7121d07396a4e94366812d9fc7ae6c9d0a65857c31bda62
C98 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\SCAN_CORRECTION.md | 55383958ea67710dddc0adebc6cb16843f50a6628307618ab450b68f6f8fd6a4
C99 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\scan_pc02.py | 61b4c9f948f0851f76eb466ae852e44a0d975a94450b7b6b9207ccba8144e555
C100 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\scan_pc02.diff | 92a15b30125146de30d4e99ae60096fd5eaaf49c1b9152a4e77910e7974983fe
C101 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\records\scan02.txt | c9ca9d9341aaa92e47f6f4745d53d38054d85b634cc3a7f805b3c2efeee90a3b
N01 | nocode | 本岗本轮操作边界、未做事项及实装前建议
```
