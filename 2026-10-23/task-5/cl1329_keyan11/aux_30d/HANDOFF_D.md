# 科研十一 · A04 与 A24 原域调用交接 30D [C5390]
Tier 1 - 仅作同域调用交接，错用跨批凭据会改变支持范围或越过保管权限 [C5390][C7012]。
Action: none

## R1 首交与前序 [C5390][C5391]
**首交 A04 已有汇总，A24 先交 AutoBot 的原保管调用** [C8277][C8275][C8285]。 本岗已交 P12 同代审核授权，本次对照其原稿与回执绑定，主线继续优先 [C8279][C8280][C5395][C5390]。
派单第四项及相邻回执的填时摘要和末行核符，第七版 research-core 与 research-analysis 已逐件核对发布记录，沿 v4 保留原授权、追查限次、期限和首拒 [C5390][C5391][C5392][C5393][C7012][C7013]。
本次把同批原返回的字段与原调用逐项对照，未发现需改统计程序或重跑前序的冲突，第三项的读取实现由 CL436 独办 [C5390][C8281][C8282][C5394][C5395][C5404][C5406]。
按原队列第 46、66 至 69 行及 A24 原单第 4 至 6 行，NDPNet、AutoBot、Wayformer 分别有 #12808、#12814、#12815 的前序真退保存凭据，原 A25 至 A27 不重开，NDPNet 缺 H 及 AutoBot 原两组同集未证各自留缺 [C8285][C8283][C8284][C5395]。
前序不证明本次输入内容，独立来源与原权限可在同一受托调用内核实的，在首次使用相应对象前核实，结束后才形成的回执留到核收，不等别格 [C5390][C8281][C8285]。

## R2 A04 八格先用原返回 [C8277][C8278]
原保管进程保留 Q7 原目录层级和原模块实例，把 C8548 所在目录置于可导入位置，照第 30 至 57 行核原软件清单，使用下列最短入口 [C8548][C8549][C8277]。

```python
from bind_q7 import bind
p = bind(target, source, proof, offers=offers, reused=prior_values, status=status)
out = p.prior(base=base, increment=increment)
```

target 与 source 取同格、同批、同主视图的原 route_h.Scope，proof 取独立原证，已有声明才传 offers，prior_values 限对应已选字段，status 为独立资格交叉表，无这些参数时直接用 `bind(target, source, proof)` [C8548][C8524][C8530][C8277]。
base 是 28D01 完整原基表，increment 是 28E 原计数件，已有哪项传哪项，无两件用 `p.prior()` 核声明与缺项，全程不调读窗或重算 [C8530][C8548][C8277]。
按 check_cell 第 470 至 515 行保留 new、reuse、pending、missing、unchecked_reuse、gaps 和原 observed_status，不能把缺值的复用声明计为核完 [C8530][C5406]。
仅在仍缺且已有合规原返回时走下表对应一条，original 取独立的 history_d1.Contract，三元组按原约定依次为该契约、全窗历史、物理菜单，严禁从入包反填独立依据 [C8277][C8548][C8511][C8549]。
只补计数时在接受该参数的原入口随传 `base=base`，MTR 保留专口，不能用边际计数拼基表 [C8277][C7824][C7825][C8510][C8511][C8531]。

| 格与保管人 | 已有返回可直接供给的部分 | 只在确有缺项且原权限覆盖时由该岗同次核 |
|---|---|---|
| WOMD AutoBot · CL436 与科研十一 | `p.returned(original, intake)` 取 Intake.inputs 内的全窗历史、菜单和原契约 | F0 各颗评测序与场景到窗的独立映射、截断前全池、同帧中心和掩码、原锚速、L_w 及有向合法对。评分与预测均不能填该缺口 [C8275][C8276][C8628][C8543][C8549] |
| WOMD NDPNet · T1 写端与科研十一 | `p.returned(original, intake)` 取已有三元组和资格缺项 | F0-29 版本、折、各颗原签收、全窗序、实占与外池、实际 R 见证，AN 与 A20 不重开 [C8510][C8531][C8543][C8549] |
| WOMD Wayformer · 241 原岗 | `p.returned(original, triple)` 取原场景投影 | P5X 全序、原时钟和有效位、锚速、槽外及仅锚前出现的对象、实际动作序，原停的速度支不动 [C8533][C8549][C8510][C8283] |
| WOMD MTR · 241 原岗 | `p.mtr_result(native_result)` 保留原 Result、缺项说明与相同 offers，无需另交 batch | 确需新批才用 `p.mtr_batch(batch)`，核 batch.scope、独立 Receipt、槽外同帧坐标与掩码、原排序和物理对，保留 native，有数值增量才用 checked，不追 A16 [C8539][C8277][C8548][C8510] |
| WOMD DenseTNT · 正式 B 保管人 | 已独立核准的 B 转换直接 `p.returned(original, converted_triple)` | 未转换才用 `p.formal_b(original, index, rows)`，核 BOrder、隔离的 Slice 元组、三支同集、生产序与评价序、字典序位、别名、K31 时钟与独立锚速、完整 R 实序，禁用样例授权或追 W09 [C8541][C8511][C8548][C8510] |
| nuPlan 开发 AutoBot · CL286 开发保管人与科研十一 | `p.returned(original, intake)` 取原开发全窗与菜单 | 含不可换及未满槽窗，核记录与车日、掩码、原锚和真实动作，距离按对象有效位置到固定锚原点计算 [C8531][C8510][C8549][C8543] |
| nuPlan 开发 Wayformer · 142 原岗 | `p.returned(original, batch)` 从 Batch.inputs() 取三元组及已知、未知资格序 | 全窗与可换序、车日、独立 ego_speed_t0_mps、完整合法对，缺速不由位移补 [C8535][C8548][C8549][C8510] |
| nuPlan 开发 MTR · 118 原岗 | `p.returned(original, triple)` 接 adapt_nm 的原返回 | 核构建序、分片、双掩码、车日、原锚、实际替换及压紧见证，不按运行调度排窗 [C8537][C8510][C8549] |

Intake.inputs 缺失即交原缺项，菜单部分未知仍用适配前原证，未知、已证空菜单与缺速分别保留，已取出的同一三元组可直接传入 [C8543][C8548][C8277]。
AutoBot 与 NDPNet 的 WOMD 旧表一仅有条件复用部分向量的接法，不能据此认定获准原序、完整基表或八格实际齐件，机器归属也只沿原记录 [C8531][C8510][C7824][C8285]。

## R3 A24 按输入分格，先交 AutoBot [C5390][C8283][C8651][C8652]
**已有完整选择列时**，原受托进程直接调用 C8701 第 183 至 192 行的相应函数，按格取 `a24_m.autobot(expected, source, scope, packets)`、`a24_m.ndpnet(expected, source, scope, packets)` 或 `a24_m.wayformer(expected, source, scope, packets)`，scope.route 预定为 `columns`，不取预测 [C8651][C8701][C8283]。
expected 由独立原头给出，source 在同次原域核同批版本、全窗原序、三颗、原门、场景原抽及两万行只读小端八字节整数矩阵，scope 保留原折、资格、分母、占用与外部长度、整块长度及实际物理菜单顺序凭证，packets 逐颗交原门和全窗行 [C8651][C8701]。
不可换窗仅保留结构，可换窗仅用原生零行和从 1+n 起的 nL 个合法替换行，原位毫米误差配首步压缩号、对应物理行与包含原生的完整贪心序，单独的首步或上次全随机汇总不足 [C8651][C8701]。
仅缺选择列且本格原许可覆盖时才走 `top1`，限同颗、同窗、同物理段的名单内无标签首选预测，三十帧二维双精度米制，沿原函数锁首步并对余席无放回取期望，三格不相互借权 [C8651][C8701][C5390][C8283]。

### AutoBot WOMD · 原三包与缺列支 [C8275][C8621]
写端六数组定义与 A19 三颗清单已有行政依据，精确成员的保管结论尚不能由该摘要推出 [C8275]。30D 单第三项已覆盖本格缺列时同窗 Top1 用途 [C8275][C5390]。
C8618 第 237 行的原入口固定选 top1，故只在缺选择列时用下列一次调用，C8621 第 52 至 55 行接 C8619 第 84 至 87 行，再到 C8618 的 run_original，由原岗维持唯一读入 [C8618][C8619][C8621][C5406]。

```python
from a24_custody_q7 import run_a24_from_custody
aggregate = run_a24_from_custody(
    issued_config_bytes, control_and_score_grant, score_custody, forecast_grant
)
```

1. 正式结果保管岗在原受托调用内按 STATUS 的逐颗 products_sha256 核 SHA256SUMS，取得精确 Member，核原场景轴与抽号，不为这些当次可核项另发预读 [C8275][C8618][C8285]。
2. 每件在读评分包字节前，由独立原权限及原保管记录分别给出同成员本用途授权与 ScoreCustody，须证为六项、无真值、无混存或未明字段、无整包物理读禁令，未证即停在该件前 [C5390][C7706][C7707][C8275][C8621][C8619]。
3. 获准后仅对本格原三包在原域核完整性，核包目录与成员锁，解 window_ids_json、offsets、top1_ade，核 n_occ、L_w、实际动作序及资格，预测岗按冻结 INDEX、颗号、窗、叶名及摘要查本用途独立许可，不能从请求自批 [C7706][C8275][C8618][C8619][C8621][C8651]。

### Wayformer WOMD · 保留两个原序 [C7822][C7823]
缺选择列时原 Q5 模块第 96 至 105 行为 `wf_cells_q5.wayformer(expected, inventory, lookup)`，沿原 LOCK_Q5，inventory 为 join_wf_q.Held，physical 置 None，errors 为各颗 b7 全序的 (Window, None)，保留同域原抽、原门、轴和原分片借用 [C7822][C8704]。
lookup 按原 F 号 j 取 `('windows', j, 'actions')`，仅对原生及合法替换索引取 kind、slot、candidate，核符再按原 b7 号 i 取 `(9, i, 2)` 的 J 毫米标量，不得以 j 代 i [C7822][C8704]。
尚须原岗独立给出两处同颗同键、同菜单的可用受控列及原成员承诺，纯预测分片不含这两处，不能开混存整件取列，不碰速度支 [C7822][C8281][C8283][C8285]。

### NDPNet WOMD · 直接到既有归约 [C8651][C8701]
原 ND01 的 site_nd_v2 第 18 至 22、198 至 233、269 至 297 行只为 A25 和 A27 投影菜单形状、资格和原指标等，已有轴仅按原授权在域内核序，原返回没有本次完整选择与逐动作误差，不能重开旧流 [C8706][C5406][C8285][C8651]。
原岗如有已准原投影，取槽长扣自车为 n，外池长为 L，整块 1+2n+nL，首颗保留原序，余颗按原键对齐，核实物理菜单与 action_ade 同源后交上述 ndpnet 函数 [C8651][C8701]。
尚缺该同源见证与完整选择，替代路线还须另有本格已准的纯首选预测，AutoBot 本次批准不能代用，缺件不为此补流 [C8285][C8651][C5390]。
三格均只交域内调用方法，真实输入留原岗，原域实发仍由统筹按格核定，本次未核实物或证明任一格实跑，外回仍限已准级别 [C5390][C8283][C8285][C5410]。

## R4 验收沿用与本轮底单 [C7012][C5411]
本轮只对照已有版本和调用，沿 A04 Q7 第 34 行、A24 原交接第 20 至 22 行及两岗原验收，未新增业务程序、读入器、手例或重跑 [C8277][C8651][C8275][C7822][C5403][C5404][C5405][C5406][C5410]。
本机引证检查器首稿把无 T5 前缀的相对路径也截掉三个字符，导致第 13 事件内存对照退出 1，未按错名开件，首稿与原输出保留 [C5396][C5397][C5408][C5410]。
原值诊断确认两套写法的原摘要相同，按 v4 E 在唯一一次重试前保留原因与逐行差分，另版只按实有前缀规范化，三项原路径及摘要比较全部核符 [C5398][C5399][C5400][C5401][C5402][C5410]。
本会话本轮第 1 至 36 事件中有 27 条命令、9 次新增，唯一非零为上述首错，扫描未检出破坏性、外联或未映射命令，98 行前提与工具逐项见 records/premises_d.tsv [C3479][C5408][C5409][C5410][C5411]。
扫描不展开解释器内部，手补会话内排版、分页后核、快照、审计、本稿、原文证门及相邻回执，已绑定工具依自身设计读取普通依赖 [C5407][C3295][C3296][C5411]。本轮所需具名普通件均有依据，实物未核不推为不存在，无接站或他岗实件访问 [C5407][C3295][C3296][C5410][C5411][C5390]。

```claims
C3295 | sha | T5\cl958_reviewer_tools_v6\r3\commit_gate.py | 784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb
C3296 | sha | T5\cl958_reviewer_tools_v6\r3\review_rules.py | 1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505
C3479 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\pages_j.js | ce062d64553d196601fd1d8e482a0edc04ab4e174a18e28f71d366787d8c791d
C5390 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PARALLEL_PORTS_30D.md | 5ac34154d9ed0e189717122d6ef3ccf85102249b9043ca99eb94a915445249c4
C5391 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PARALLEL_PORTS_30D.txt | 3e3ee0cb95342d1a697f16ec08b93f393599748aedeafe167ed17fb991cc99bd
C5392 | sha | T5\cl1329_keyan11\aux_30d\zero_d.py | 99e4230e685593d0412063e20536d1938a0b025a12bfd08b5727385a974a4e8b
C5393 | sha | T5\cl1329_keyan11\aux_30d\records\zero_d.txt | b14e06acf4d62cb38f4346b0fbb53e4ba6564f7d30d0bdd5fad96778ebd3642f
C5394 | sha | T5\cl1329_keyan11\aux_30d\admin_d.py | dc581ae04e3aee5bf857490df51819550652a85928333956a04479ff93ced11b
C5395 | sha | T5\cl1329_keyan11\aux_30d\records\admin_d.txt | 75d3c227667f59d68927febc2776b257babc951f2d60ba5dde7c95f06fef90bc
C5396 | sha | T5\cl1329_keyan11\aux_30d\ports_d.py | 7f91576e4ea43bcd2d9a9ee12e701feb7471c342bc9fb46edb8ce1bb7b3ecd44
C5397 | sha | T5\cl1329_keyan11\aux_30d\records\ports_d.txt | d9e21b93b4be3d5290cbdaf05ca3426baaed8d04cebdef5cc0b9bb9bcb54858e
C5398 | sha | T5\cl1329_keyan11\aux_30d\raw_d.py | e14f71bf8cfc035912e2e50bcf149b6342be6a866483d4f5a4e0eff2066f3242
C5399 | sha | T5\cl1329_keyan11\aux_30d\records\raw_d.txt | 167dac8221530f7e3f1e4442ea82b52d7da5904765f4b0f53d1f44848e96748b
C5400 | sha | T5\cl1329_keyan11\aux_30d\records\reason_d.txt | e3787130140f0da71613d90a0d93bd67d0170dda3ee0f68c84a9875fc9911cd9
C5401 | sha | T5\cl1329_keyan11\aux_30d\ports_d2.py | 206dd8977fe8d8ca42502bb93af98c446e9eefa3c87a4ac415aa5073f22855c4
C5402 | sha | T5\cl1329_keyan11\aux_30d\records\ports_d2.txt | 461c27a304144572a634d8fe9ddb3d1f3c0d2a1c601b41dc3eaf79ef0300d244
C5403 | sha | T5\cl1329_keyan11\aux_30d\forms_d.py | 0013138d06b450b2dd5654e8f4d0764f11655c892bfd2c855fb4f924ce21d788
C5404 | sha | T5\cl1329_keyan11\aux_30d\records\forms_d.txt | bb6c8d0a601ccc6272e6212dee1d7608172569ad5d05c2797cf9a7e37c20b046
C5405 | sha | T5\cl1329_keyan11\aux_30d\map_d.py | 13815da6559c1b5d7f3f414f90e59c3aded3b73100593c67dd053fd20a611ddf
C5406 | sha | T5\cl1329_keyan11\aux_30d\records\map_d.txt | 5cef55c4eebd886c09a74f9c60840438eba8daf22a3e32088c493ba70bd3373a
C5407 | sha | T5\cl1329_keyan11\aux_30d\gate_r.py | 1518e0ca00807c1f7ada975240041ebece076de09ee8f80085eeb05cec7f5a89
C5408 | sha | T5\cl1329_keyan11\aux_30d\records\session_d.json | a0fc9369b0856116f665189fdfcc1e345a3a584c545f06b79c788684d28ac68c
C5409 | sha | T5\cl1329_keyan11\aux_30d\audit_d.py | 76f571a57304907cb5f6c9ee6941e242909fa4b2cc2383625bef9a2d100012e5
C5410 | sha | T5\cl1329_keyan11\aux_30d\records\audit_d.txt | 564bef49a2a0c69915b35f748f5a87e7ee090116f9552e9787f26ed61b947995
C5411 | sha | T5\cl1329_keyan11\aux_30d\records\premises_d.tsv | bcb5a4dd5155ba295c7d129ce9e520d2abdb088a124ac808a4a840ee7dae2f19
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7706 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_REAL_PORTS_29Q5.md | 3ea8123532f5cf9528d2010b80b9eefbd8d20db264bb5f6f20223a270d5370cf
C7707 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_AUX_REAL_PORTS_29Q5.txt | 25e936b5aa810aa01761ae56d266f2a6a748c5645c7022efad8402154c7b75fa
C7822 | sha | T5\cl1328_wf_origin\aux_28i_parent\step_q\step_q4\step_q5\HANDOFF_WF_Q5.md | 54662feae678def5e7a2fdf465eebceae7759a495eb97c227588482d37f1fead
C7823 | sha | T5\cl1328_wf_origin\aux_28i_parent\step_q\step_q4\step_q5\CLAIMS_HANDOFF_WF_Q5.txt | 6025d409997f06a9c678e0c8bfe4b1bcbb971d46f37b82a0c3ee656be23f91e1
C7824 | sha | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\step_q4\step_q5\HANDOFF_A04_29Q5.md | 0bb4bb663395b53d1513dea2fdefd5e53d9cb0bf22bd5b9a3373f6560899e06d
C7825 | sha | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\step_q4\step_q5\CLAIMS_HANDOFF_A04_29Q5.txt | f3354b58def6a37137cd65ce8ee8d99d1356cf739df2a267397ac92c13017497
C8275 | sha | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\step_p\issue\step_q\step_q4\step_q5\step_q7\HANDOFF_AB_Q7_r2.md | bd51a318a296693c18ec722f212ca0d41aaa164be004626c0046837d16ce5936
C8276 | sha | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\step_p\issue\step_q\step_q4\step_q5\step_q7\CLAIMS_HANDOFF_AB_Q7_r2.txt | e24bb25d19976c280aab9b014cb926caf2f9a958b47e4ab1ea40fc7f5d9b6002
C8277 | sha | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\step_q4\step_q5\step_q7\HANDOFF_A04_29Q7.md | 9ea34013d067bc965d869410a2b979319653b461bc471524d47a8b84c97c6dd7
C8278 | sha | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\step_q4\step_q5\step_q7\CLAIMS_HANDOFF_A04_29Q7.txt | 8608eee1d7284f83538d9e1738a4bfe1e4eaf67ca5d306d79d10e0ae8913ebff
C8279 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\resume\REVIEW_C.md | 54d1700ee07a5f0edbd2704fc9e354f0056fd2b614a0895ab1bda006e09fe666
C8280 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\resume\CLAIMS_REVIEW_C.txt | ba3f63c2a9aedeae773cb8cd0f570f96caa02975373b2c6b6825cb0505da2a30
C8281 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_NEXT_29Q7.md | 9db761439fcf47f4a6c25e135e0c031294374426a0d6af38b0020c03a0c6ea41
C8282 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_AUX_NEXT_29Q7.txt | cccb9a09dfe81d22c6432de0bebb1e795ddc8662a443af06ab4a6743c76aa658
C8283 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_A24_29M.md | 2215d352981dd56acc08794e5ec4203ce599861f6a221383a6ed15f87d016d27
C8284 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_A24_29M.txt | 48fbedf4fba0b85f6bf272e79822a31501813c034225a775cea36aa6e22ad7d4
C8285 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\AUX_QUEUE_29Q8.tsv | c25c3b6e7e03df20e8e85a5a2bde90356fa680f32f3c0c34a2f99ed071441d7d
C8510 | sha | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\step_q4\step_q5\entry_gaps.tsv | 833c90b777b79739237d62878d55f1cecdfcdd78c67ec8b76a390239f1c6298d
C8511 | sha | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\step_q4\step_q5\bridge_q5.py | 7cf7d4777c28f25a28c0b111eeea27ac6bf22680d17d43355093043df948fad3
C8524 | sha | T5\cl1329_keyan11\range_a04_28h\route_h.py | 88d6c73a3fab49c8340af564be1e80764899bea2de9736d58f336bc3659d9e44
C8530 | sha | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\check_cell_q.py | 120ae3060f65f40ff349d9ee3589ce802cb2e0f3f8c03ad17ac359956429afc1
C8531 | sha | T5\cl1329_keyan11\range_a04_28h\HANDOFF_ROUTE_H.md | d6bc845d581aa0f1d27cb1f34ea0d67de1df259ffb5e484cad79e1c2a9b86a7e
C8533 | sha | T5\cl1328_wf_origin\range_a04_28h\HANDOFF_A04_WF_WOMD_28H.md | bcf4dc21e69972436c452e7f8f5ade136849515c4213d800c3f41252e9f0bd0b
C8535 | sha | T5\cl1331_wf_nuplan_142\range_a04_28h\HANDOFF_NW_A04_28H.md | 32ca4d46569749e6c93d8904412f723bafc20dc621be7600b4ed0c750e00c837
C8537 | sha | T5\cl1332_mtr_nuplan_118\range_a04_28h\HANDOFF_NM_A04_28H.md | 657ba6e3fe52fb624e9f55669cd15e4f461a09d65eafe79aec1c7a32c795d54f
C8539 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_29l\HANDOFF_MT_29L.md | 27def9dd918df87b97b8833d1a57c0e6293d6af50137342372e234e12096df2d
C8541 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\range_a04_29l\HANDOFF_DENSE_A04_29L.md | bd8b2c63545d038c8fd3bf3451c680c0166e7328a19e0999297bf4074d0f55de
C8543 | sha | T5\cl1329_keyan11\range_a04_28h\adapt_h.py | 1694b8566fda7dbf14e332a495cb9397dcc681945098aa8abecc73971bb3a206
C8548 | sha | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\step_q4\step_q5\step_q7\bind_q7.py | fef8a907d03e51ee61a4299891c77f603e5d85fc422861e83160c2c43dd72298
C8549 | sha | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\step_q4\step_q5\step_q7\calls_q7.tsv | ceb4505a4b541b38c4aae57e28acb47e45518209d9ebefedc9ad18feb2125b43
C8618 | sha | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\step_p\issue\step_q\run_ab_a24_29q.py | acd36196dcbe4d69b2516a12ec582937820da3b0c5a66e76bdfa064591105e73
C8619 | sha | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\step_p\issue\step_q\step_q4\step_q5\run_a24_joint_q5.py | f4ad5ac80c72fbdf623309589c1412ed3d8ea795cb4940b584e59a6fbffb94e6
C8621 | sha | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\step_p\issue\step_q\step_q4\step_q5\step_q7\a24_custody_q7.py | 4bb6c35609f2acf1c7b155c207042e1dca0e78262b6412bfbf6d8187684bc33f
C8628 | sha | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\step_p\issue\step_q\step_q4\step_q5\step_q7\AB_A04_INPUTS_Q7.tsv | 984d728ef17eb1292482c98d0e93a461de6eb32076815077c6e9cc7f03fe7a74
C8651 | sha | T5\cl1329_keyan11\aux_29m_a24\HANDOFF_A24_M.md | e9ed5cfb75d9502a4740c933949877f8c113f281cf3df546bf6155b579ff5cf3
C8652 | sha | T5\cl1329_keyan11\aux_29m_a24\CLAIMS_HANDOFF_A24_M.txt | 01463685cfd687df74d4c5eba85b52d5ce6a5b1c6fa75e6a3b3c279ca4aa6a77
C8701 | sha | T5\cl1329_keyan11\aux_29m_a24\a24_m.py | ad0811a118e97030bc5a90d8bb6abd40abd9934eb6346adf2031dc7cf48e7702
C8704 | sha | T5\cl1328_wf_origin\aux_28i_parent\step_q\step_q4\step_q5\wf_cells_q5.py | 9987e811c5689eacb412a8019cc63685cbf48626b85cabc1909611e78daf6f43
C8706 | sha | T5\cl1329_keyan11\aux_29l_site\site_nd_v2.py | 2bd922c8dde0dc2af86d9ff6d24bfb37742456415c5a72a24eb477cfa74b4eb0
```
