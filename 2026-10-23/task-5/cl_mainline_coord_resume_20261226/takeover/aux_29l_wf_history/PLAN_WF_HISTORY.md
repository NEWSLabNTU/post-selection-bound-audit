# 29L　Wayformer WOMD 纯历史内存投影事前计划 [C1][C2]
Tier 1 - 漏掉槽外候选会改变最小距离，把缺证当不可换会改变支持。本件只验新增对接 [C3][C8][C25]。
Action: none

## 1　第零步与可接界面 [C1][C2][C12][C14][C15][C16][C17]

按第 07 版两技能与核对纪律 v4 全文。原 29L 派单及本岗上件计划和交接均已核相邻回执、末行与填后摘要。本次统筹只增点普通程序说明，未见与本机人工验收相抵的原证。仅用同版字段格式，P12 的运行入口、任务身份、名单、权限、预测和证据不参与本次执行 [C1][C2][C12][C14][C15][C16][C17][C20][C21][C22][C23][C24]。

原历史成员内有 S0 槽与 cand 槽外候选的历史和掩码。原历史函数最后只返回 S0，不能用该返回值代交。坐标取前两列，自车航向取索引 33 与 34 的正余弦，锚速在另有来源确认时取自车第 20 帧索引 35 与 36 的模长。速度缺证不从弦长补。原成员自身不能独立证明时戳与全体顺序。原岗须另供 A04 的全窗原序、逐窗 21 帧真实相对秒、原槽及截断前名单和锚速有无，保证同批成员与投影相符。没有菜单来源，资格一律未知 [C3][C6][C8][C9][C10][C11][C18][C19][C25]。

## 2　增量验收 [C25][C26]

下列每项均由 verify_history.py 执行，路径和 SHA-256 见 C26。共同依赖只用 C3 至 C9 的同一套程序。程序和脚本首尾核同，首次原件在本目录 records。原手例不重跑 [C3][C4][C5][C6][C7][C8][C9][C12][C25][C26]。

| 性质与脚本 | 必过新例和独立手算来源 | 必拒例 |
|---|---|---|
| 全池、原序与绑定 verify_history.py [C8][C19][C25][C26] | 两个原序场景，窗号逆序，非自车 31 加槽外 2 及 1 加槽外 0，独立名单反向，按物理顺序各接一次 [C8][C19][C26] | 换批内两窗、只改一个锚点、换候选顺序、漏一个对象、漏一个成员或补一个成员均拒。缺全池证或纯历史前提不消费成员 [C25][C26] |
| 时序、有效掩码与距离 verify_history.py [C3][C8][C18][C19][C25][C26] | 自车末三帧横坐标 4、2、0。首窗槽外物在自车为 4 时横坐标 5，提前消失，另物锚距 8，槽内均为 16，自车无效帧重合不计。第二窗仅锚前共同有效，距离 4。故历史最近中位数 2.5 米，末距中位数 8 米，末距缺一。首段航向转过直角，峰值每秒 5π 弧度 [C3][C4][C18][C26] | 单点时轴偏移、槽外缺轨、空候选掩码、非布尔掩码、自车末帧无效、填充位有效、自车非原点或错中心索引均拒 [C25][C26] |
| 锚速、资格和输出 verify_history.py [C6][C8][C9][C18][C25][C26] | 首窗锚速分量 3 和 4，故 5 米每秒，入最高档。第二窗无证，纵有有限占位也记缺。两窗菜单均未知，不报可换分母。只交汇总，无键值 [C4][C5][C6][C9][C26] | 多给一列、无锚速依据却宣告可用、有证速度分量不有限或误声称有合法菜单证均拒 [C25][C26] |

## 3　前提与扫描 [C12][C13][C25][C26]

只在本机自造两窗。前提和本次命令扫描随交接另附，文证工具按原设计核所列条目。现场完整身份、实物和实测时轴均未核 [C1][C12][C13][C25][C26]。

```claims
C1 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_AUX_PARALLEL_29L.md | 4c9fe8cf9fa5fb2584e53668eb9e236887da3719c91a0ebcc02d11ffb9237f41
C2 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_AUX_PARALLEL_29L.txt | e40b14edeea9eac7f7de41138c58d6ef7e41a8c819a476aaa501ce653371bf76
C3 | sha | T5\cl1329_keyan11\range_a04_28d_distance\history_d1.py | 7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281
C4 | sha | T5\cl1329_keyan11\range_a04_28d_distance\summary_d1.py | 98e9885902d7df6bbf7d0fec255f0868638681ce3fc579445c189e7c22edbe36
C5 | sha | T5\cl1329_keyan11\range_a04_28e\counts_e.py | b6584bf999b740a9bc4f8974433717b5b0ac22f97b1dffdd89400605c69adabb
C6 | sha | T5\cl1329_keyan11\range_a04_28h\route_h.py | 88d6c73a3fab49c8340af564be1e80764899bea2de9736d58f336bc3659d9e44
C7 | sha | T5\cl1329_keyan11\range_a04_28h\adapt_h.py | 1694b8566fda7dbf14e332a495cb9397dcc681945098aa8abecc73971bb3a206
C8 | sha | T5\cl1328_wf_origin\range_a04_28h\wf_a04_28h.py | 4cdf17be269ff2457666b994b8e5a7ca7834b8198acef014954156e3931b6526
C9 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_womd\womd29.py | 658adb7e54536136c60b34085f613a45f94b1faf3b3b9ca8cd39276791f2776e
C10 | sha | T5\cl1328_wf_origin\range_a04_28h\HANDOFF_A04_WF_WOMD_28H.md | bcf4dc21e69972436c452e7f8f5ade136849515c4213d800c3f41252e9f0bd0b
C11 | sha | T5\cl1328_wf_origin\range_a04_28h\CLAIMS_HANDOFF_A04_WF_WOMD_28H.txt | b087b805256f6a842501a7e54a4f72ca1602091e99f11da47c639884e68d5f12
C12 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C13 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C14 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_womd\PLAN_WOMD29.md | 5f2f0149ea3f9ebf402565625b4ae128b509ec5bb2a3e0197a1c7ab3a5a1f0c7
C15 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_womd\CLAIMS_PLAN_WOMD29.txt | 596650cb75023db905bbf27b73fe658de2d2ed5ddcc53d78a3b2661a6cc04e02
C16 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_womd\HANDOFF_WOMD29.md | 6212cd08fa49dac1e24b06c14cdd08e8edd84fa8fa50ed8dc6bab83cbe93f153
C17 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_womd\CLAIMS_HANDOFF_WOMD29.txt | 3ea3f37bf20b78132470550290e7822ba35730922798ecd9b5b18469ee190c19
C18 | sha | T5\cl1328_wf_origin\p12_29h\wf29h.py | 9248866451221e91371a317767aad9471fd6f260e9839745b52af7147d6fb85f
C19 | sha | T5\cl1328_wf_origin\p12_29h\wire29h.py | b382422f40fe5c7412f467861f8bad19a5566bc87201fc6acc067c0a6fa8853d
C20 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\origins_i.py | 1951cdbeeba26ba9347da99e8bcabc2f51073086c63523c609c4e9db2fadf392
C21 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29k\anchors_k.py | 59cefa177de1dfb72a67122daae852610fe166c4517da9db86f354c47c743d2a
C22 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29k\worker_wf_k.py | 74247c4156e925360edb918fb63d37317b9647e2861e0a02447ad8def6a44577
C23 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29k\measured_wf_k.py | 42e76f7e2d332a869fcd42dccc12dea66d9589c89b4bcdd91c8185ddca308f78
C24 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29k\HANDOFF_WF_29K_r2.md | 83a039cfb483a8ff2039c2308360a48daf49b79734f2e35058a7cb6dc69c2329
C25 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_wf_history\wf_history.py | 20ddf78de5533e2fa315c7f9a09e03766f64b30eeef081b47fc9703bf39dabe8
C26 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_wf_history\verify_history.py | 48d9858af8aa5891740cc083a78df7020b864c4aa6ef50d663374ba6f4276f10
```
