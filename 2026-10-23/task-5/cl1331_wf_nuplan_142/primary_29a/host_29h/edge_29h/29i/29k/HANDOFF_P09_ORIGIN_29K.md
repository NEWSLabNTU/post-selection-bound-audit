# P09 写端与主机　29K 第 2 项　同窗游标交接 [C1502][C1518]
Tier 1 - 首窗错代会把来源与工单错配。本次只交独立本机新增件，原生产软件和读写分工不变 [C1502][C1503][C1504][C1519]。
Action: none
台北 2026-12-29 11:53。**补充分析，非登记终点。** 原写端可以在 acquire 参数接入 cursor29k.bind 的返回值。只验证了人工租约和人工迭代器。真实接入仍需持有人在原进程交付独占租约和当前窗的原回调，本岗没有建立该身份 [C1502][C1514][C1518][C1521][C1525][N01]。

## 0　第零步 [C1501][C1502][C1520]

原单及相邻旁证、原任命记录、29J 有效交接及旁证、29J 原单及旁证共七件均与来件摘要相符。三份旁证记录的填时后摘要分别匹配各自正文，末行均为 RESULT: PASS。依据第 07 版 research-core、research-analysis 和核对纪律 v4 执行 [C1501][C1502][C1503][C1504][C1505][C1506][C1507][C1508][C1515][C1520][C1528][C1590][C1591]。

逐项反查派单理由。29J 已定位首投前的接收位置，原转换只校验已传入的行与结果引用，先前人工回执没有提供生产租约或同窗取数实现。原 29I 确实把 acquire 交给外部调用者。未见与本项分工、原接点或所缺来源相矛盾的证据。本轮未重做前批静查或独立读端验收 [C1502][C1503][C1504][C1514][C1516][C1517][C1526]。

## 1　给原持有人的最小接口 [C1514][C1516][C1518]

只新增 cursor29k.py，配套 cursor29k.diff 为逐行相同的新增差异。原受托进程核准并装载新增件后，把下式返回值传给原 producer29i.Run(session).run_once 的 acquire 参数。原 order、scope、session、current、读者、已核软件及原传参保持原对象。下式只描述接口，本机未在真实入口装载 [C1504][C1509][C1511][C1514][C1516][C1518][C1519][C1528][N01]。

```python
acquire = cursor29k.bind(order, scope, reserve=reserve, head=head,
                         from_live=live29j.from_live)
```

|原持有人须交|调用时点与约束|
|---|---|
|reserve(order) → lease|bind 不取窗。原 current 在 before_attempt 放行后，原 _Feed 才能使用同一订单对象占用一次。lease.binding 沿原类型与代次，start 为占用当时不可变的整数零。valid(order) 必须按实时有效期和撤回状态返回 True。原物理租约和主机安装次序不变 [C1509][C1511][C1513][C1514][C1518]。|
|head(lease, order) → (generation, slot, key, window_id, read)|同一线程按原顺序给出当前代次、零基位置、独立原键、窗号及未调用的 read。头部只取元信息，不预取正文或推进。第 28–38 行 check_before 核代次、位置、名单键与窗号，并在调用 read 前复核租约。头部不得由预期名单反填 [C1502][C1514][C1518]。|
|read() → dict|原持有人在同一锁内只取当前窗并原子推进一次。字典按原 from_live 参数交 key、window_id、slot、target_xy、mask_accepted、mask30、reason、predictions_by_seed、sources。sources 是原序三组 (seed, ledger, row, result) 的元组，结果与字典逐颗共用引用，原缺失仍为 None。第 111–129 行核前后同窗与有效性后推进本地位置，原 _deliver 再核原包行引用，唯一投递仍走原 push [C1504][C1514][C1516][C1518]。|
|lease.release() → True|已借两端时沿原顺序先还物理租约，后由 Run 的 finally 交还生产锁。第 131–139 行先断开本地引用，交还不明保留 RELEASE_UNKNOWN。取窗或投递失败不再取，原窗口数耗尽后不额外试读 [C1504][C1512][C1514][C1518][C1525]。|

**现场仍缺**获准持有人对原进程、软件版本、同代绑定和独占源的认证，以及对上述回调、撤回和归还结果的真实证明。当前保护限一次 bind 返回的对象和同步调用线程。跨进程、重复构造及失联后的排他，头部与正文同源、借用期内引用不变及撤回与读取间的原子性，均由持有人负责。仅有应用切片、事后副本或独立分片时不得回填。原 CL812 独立读端权限未移交 [C1502][C1503][C1504][C1518][N01]。

## 2　验收计划和首轮原证 [C1521][C1522][C1523][C1524][C1525]

PLAN_29K.tsv 每行列脚本、摘要、预期来源、基准正例与单一扰动。首跑前固定计划和脚本，首轮退出 0，前后六件摘要相同。check_29k.py 使用原 Run、_Feed、_deliver 和 from_live，外层会话、租约、两窗迭代器与投递观察函数均为本机人工对象。借用和归还次序只在这一边界观察。首证原文为 records/first_29k.txt 第 1–189 行，共一个基准和十三个扰动 [C1514][C1516][C1521][C1522][C1523][C1524][C1525][C1528]。

|首证行|观察|
|---|---|
|14–28|基准两窗各取、投一次。错代租约与非零起点均在取窗前被拒 [C1525]。|
|41–80|头部错代、头部返回时过期、乱序和错键均未调用正文回调 [C1521][C1525]。|
|93–135|递归取窗、回调换位和取后撤回均未投出。第 135 行首投失败只见 read0、push0，随后按序交还，无重取或第二窗 [C1525]。|
|149–189|归还未确认时保留 HOLD 与 RELEASE_UNKNOWN。第 168 行归还后再取被拒，第 178 行竞争线程被拒，合法原线程按序完成。后两例通过的对象是原调用，非法访问均单列拒绝。每例另核旧回调、重复占用、重复交还及无新增调用 [C1521][C1525][C1528]。|

## 3　前提底单和破坏性命令扫描 [C1515][C1526][C1527][C1528]

records/commands_29k.json 源于本会话受理本项至首轮验收读回的 Codex 调用记录，按前缀与命令正文重建。共十次本机命令、三次补丁新增五件，文件底单二十七行，逐件标注前提及支撑节、背景或工具。本次应有本机件无缺，不需列目录。无站点命令、观测时刻或 SSH 记录。audit_29k.py 的原样输出见 records/audit_29k.txt，脚本运行前后摘要相同。所列命令头和两份新增 Python 的语法树未命中所查破坏性或远程操作 [C1520][C1526][C1527][C1528][N01]。

手工补齐动态调用。check_29k.py 第 22–25 行只在内存装载三份核符源码，第 93–95 行创建并等待一个本机竞争线程，第 141、155 行接人工观察函数与原生产接头，第 205 行独占写首证。游标的 reserve、头部、取窗、转换和归还见第 58、118、120、125、137 行，本次仅接上述人工提供方与原转换。扫描不展开解释器、原依赖及门内实现。快照后只有底单和扫描工具新增、首证与差异边界读回、本机审计、本文、原 v6 按其设计核绑定与相邻版本、回执和摘要读回。未调用实际服务、研究输入或评分 [C1510][C1514][C1516][C1518][C1521][C1526][C1527][C1528][N01]。

SUPERSEDED-OK P06_P09_ORIGIN_29K.md 仅以本轮派单第 2 项和共用条款限定权限 [C1502]。
SUPERSEDED-OK CLAIMS_P06_P09_ORIGIN_29K.txt 与本次填时后原令配套 [C1501]。
SUPERSEDED-OK owner_primary29h.json 只核沿用的主机与写端任命身份 [C1503]。
SUPERSEDED-OK HANDOFF_P09_ENDPOINTS_29J_r2.md 采用原岗已经核收的引注修订版 [C1504]。
SUPERSEDED-OK CLAIMS_HANDOFF_P09_ENDPOINTS_29J_r2.txt 与该修订版同次核回 [C1505]。
SUPERSEDED-OK P09_ENDPOINTS_29J.md 只作既有接点的原派单背景 [C1506]。
SUPERSEDED-OK CLAIMS_P09_ENDPOINTS_29J.txt 只核上述原派单的对应回执 [C1507]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 按派发指定第 07 版核技能 [C1508]。
SUPERSEDED-OK writer29i.py 取前件指定的原装载侧排程 [C1509]。
SUPERSEDED-OK gate_all.py 沿用原 v6 文稿核验入口 [C1510]。
SUPERSEDED-OK host29h.py 原 edge_29h 版保留主机前置身份检查 [C1511]。
SUPERSEDED-OK connect29.py 原物理租约交还顺序保持 [C1512]。
SUPERSEDED-OK service_link.py 沿用前件绑定类型和消费端分工 [C1513]。
SUPERSEDED-OK producer29i.py 保留已交生产接头和原调用顺序 [C1514]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 按派发沿用 v4 全文 [C1515]。
SUPERSEDED-OK live29j.py 取指定转换函数的原字节 [C1516]。
SUPERSEDED-OK first_live.txt 只标前批已核人工边界 [C1517]。
SUPERSEDED-OK before_29k.txt 记录本次首跑前固定的六件 [C1523]。
SUPERSEDED-OK after_29k.txt 同次退出及运行后六件与前证互补 [C1524]。
SUPERSEDED-OK first_29k.txt 本次人工验收原始输出，与审计分别存证 [C1525]。
SUPERSEDED-OK audit_29k.txt 本轮扫描结果，保留首轮验收原证 [C1528]。

```claims
C1501 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_P09_ORIGIN_29K.txt | e5e12d6a1463b42bc95a655ee35fb5fa426c2d38b76dc8d2e177b03efeb1379b
C1502 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_ORIGIN_29K.md | 1c499e9671f60f26cbda58f5e810cf26cc6a15fb1a7e8a86b7d69baaf863976d
C1503 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C1504 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29j\HANDOFF_P09_ENDPOINTS_29J_r2.md | ced4c8cd0078515e262382783ec797a77ce4c696a100ccd191f0f77d04c56ccc
C1505 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29j\CLAIMS_HANDOFF_P09_ENDPOINTS_29J_r2.txt | 3db5068592949cf2dffed4078424b011ec85320011f454efeed0e869259cc4b2
C1506 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P09_ENDPOINTS_29J.md | 7bd627ae2da17daa26db511337fbb61b826ecf4fcffaf33a59906204adcaf936
C1507 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P09_ENDPOINTS_29J.txt | 8c9b7983911cf169a6bb74345d6bda5525eb14ab0ece56b9e07807f8de58f276
C1508 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1509 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\next\writer29i.py | a18b0efb3ffcf22493dca0eed2c0d2dbb961a19d583d269d28a90c63ec09fd7e
C1510 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C1511 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\host29h.py | 6478df60a0acfb63f4cdda2688b15fa3dc74280b6646a1ad959599873016dc65
C1512 | sha | T5\cl1331_wf_nuplan_142\primary_29a\connect29.py | 60170290a8ee6080e64b887a62488619043ba5ff7a8e16e3628c8cb1d96ab623
C1513 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\service_link.py | 054f5e2ba3c6be05e7b665c7a19164ac4962dbcaf46da98ab6f2918f6069fc5b
C1514 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\runtime\producer29i.py | ae6ea17f37f6341559a1850064d3c526bec769790de6d64ed71351eab9c77bd4
C1515 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C1516 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29j\live29j.py | 3a7a76306ecbb4e457ffbc5cec4da46541dfbf47bf479d7b47279a90186859b8
C1517 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29j\records\first_live.txt | 7d3d5dd86ca403df8f3d515bea18d089ecd72b08cbdccab013630597310fd779
C1518 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29k\cursor29k.py | d9440c4dcf77c086121fa5bcbff373bc5e1397ac1194e90c962ff4883136ce29
C1519 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29k\cursor29k.diff | 5bfb52fb3ef3512dc224742f0f4cd1a2879cad5f807786ea45fba2889ca50862
C1520 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29k\records\step0_29k.txt | 2ce9c01d89862b4ff6bb32e13cbf6cb4c519c695c23c4cc65eb5abb3ae987cb6
C1521 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29k\check_29k.py | 1f632a363ff39c559c32af91ba5416eaadab28de26c022aeab1b8575dba4a202
C1522 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29k\PLAN_29K.tsv | 871b65ea66d716e4a39f5477e633b2cdd21fd0aec1e9b1b2941c64fc8bc228a8
C1523 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29k\records\before_29k.txt | 3d734e2bea6754837a4755c8f7b4f9c28bab530fca0be37cf8bfc286a8a42fa6
C1524 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29k\records\after_29k.txt | 721bc9c5a7a13956a1b6c36253d3f914765bd76a151f34feb6419233e36c545e
C1525 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29k\records\first_29k.txt | ca91afa39de8c0449eaa4c1798ff6c7c7c2a342add328411375f2ab87afbe7d2
C1526 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29k\records\commands_29k.json | ec2001df174f788b083e5f5e85b728b434757fe72202149556af30d8c5d38d14
C1527 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29k\audit_29k.py | 4c5150ca56beb904f25a59b2a66b1052ce9b2dc305e61cdb91d61cb95a61f113
C1528 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29k\records\audit_29k.txt | eb8668e3df3fb222f3bf74688b39b2b6dbb6708d93680a4975c946758f52be6b
C1590 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 1 | contains "research-core 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
C1591 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 2 | contains "research-analysis c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
N01 | nocode | 本轮限本机人工验收。本岗未接站、签发、部署、读取真实输入或评分。现场身份、来源及实际跨进程锁仍由获准持有人证明。
```
