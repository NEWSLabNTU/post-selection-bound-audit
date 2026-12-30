# 28K 续单第 1 项　同一格只投影一次 [C2500][C2501]

Tier 1 - 一批共用同一窗序、颗门和抽号，分组依据必须在取流前选定 [C2500][C2502]。
Action: none

## 1　第零步 [C2500][C2501][C2502][C2503][C2504][C2505]

新单、上一版交接两对均核旁证存在、末行通过、所记填后摘要与来文及本机字节一致。原程序第 151、156、172、180 行的各入口都单独装配，直接依次调用会要求输入可复用。原交接第 41 行建议同批合取，未给出合取归约入口。与本单第 6 行理由一致。旧验证只核已有输出身份和退出记录，未复跑 [C2441][C2447][C2500][C2502][C2504][C2505]。

## 2　实际接法和外层条件 [C1641][C1714][C1937][C1939][C2441][C2502][C2506]

**入口为 one_pass_k.py 第 77 行 reduce_once。** 与原 cell_k.py 及其依赖同路径装载，参见 verify_pass.py。每次限同一格同一批，先核来源与授权所指的版本批号、模型、全窗键序、颗号顺序、过关向量、抽号与保留重复的各抽位置。按申请项、原岗确认已持的列和允许范围取并集。缺列的项返回 missing，若没有可做项便不取流。越权、批轴不符或实际数据矛盾直接抛错，不重开流、不切换组别 [C2441][C2500][C2502][C2506][C2507][C2512][C2516]。

最小调用示例，以下符号均须由原岗从同批已有凭据或已准解码端提供。先用 `Scope(Bound(batch, axis), allowed_items, allowed_fields)` 构造 scope，用 `Source(Bound(source_batch, source_axis), held, take)` 构造 src，分别提供独立核定的两侧信息。只做分解可调用 `reduce_once(scope, src, ('A25',))`。三支合做调用 `reduce_once(scope, src, ('A25','A26','A27'), support=h)`。此处 h 取原有序四格组 `Masks(group_bound, common4, other)` 或 `SameSet(group_bound, reference)`，两者只取其一。原组与同集依据均缺就留空，不能用三格交集、基数或可换计数代证 [C1937][C1939][C2441][C2500][C2502][C2506][C2507]。

- **解码边界。** take 收到字段集合，只返回原三颗的稳定描述，各为颗号、原过关布尔、独立的一次性行流或原索引视图、可选按窗键计数。原 assemble 先收齐描述再按颗消费，逐颗行流不能共用会失效的游标。不得在回调内重复解码或另存逐窗。合取只调一次 assemble，必要时共用一次 layers，向原 from_g、from_h_split 或 from_old_projection、from_h_layers 传相同轴和同一内存投影。只返回按项分开的原汇总或缺项原因 [C1937][C1939][C2441][C2506][C2507][C2512]。
- **AutoBot。** 共同列为窗键、折、校准及 S 与 N6 的原增量和总量。A25 对 N6 再需 S 动作行，N6 保持代理。A26 原组仅另需 CG 总量和资格，同集路径还需合法替换数并绑定原同集证据。A27 需要 CG、资格和合法替换数，动作位仅按可用范围给率。缺 S 行时可做两组和层内增量，缺 nR 时有原组仍可做分组。缺同集或掩码时不影响按原层给出增量。CG 合计不拆率 [C1641][C1714][C1937][C1939][C2441][C2502][C2506][C2512]。
- **另两格分开调用。** NDPNet 和 Wayformer 各自只接 A25 对 N6 与 A27。前者保留两真位及各窗合法替换数、outside 长度。后者在既有臂矩阵原索引视图中只用指定列，保留两代理及原校准次序。各格沿前件投影合同，Wayformer 的原停点不解，不触速度或其他用途 [C2441][C2502][C2506][C2507][C2512]。

**实用前仍由原岗核。** 本件只比较传入信息，不能认证授权、身份和来源。使用时须先核新增用途及次数、原执行版本和实装成员、窗序和抽的独立依据、颗门、动作行与偏移及资格计数定义。走同集须确有同版整列比较并对上此批原轴、资格和层，引用文本本身没有证明力。上游应确保各颗同源、持列准确并依原守卫传入，未过颗仍在原批。不得从本格遍历重造原序或跨格取列。A19 全件及 A24 轨迹均非此入口的齐批条件。本轮未核实物或签发、未调用 28G、没有消耗现场次数 [C2500][C2502][C2505][C2506][C2516]。

## 3　计划与首次验收 [C2507][C2508][C2509][C2510][C2511][C2512]

计划 PLAN_PASS.md 和相邻文证先通过，verify_pass.py 单次退出 0。八个正例和八个单改反例均命中。AutoBot 覆盖三支同取、无计数原组、无动作行、单取分解、单取原组、无组证保留层差。另两格各核一例双支同取。各正例为一次回调、一次外流和每颗四行各一遍，核请求列、输出项、缺项以及所选点和抽的结果。七个反例开流前拒绝，错键在流内拒绝且无回读。六模块路径、前后摘要和检查脚本前后摘要相符。原始输出 records/verify_pass.txt。没有重新验证旧八对、真实解码器、现场装载或正式签收 [C2447][C2507][C2509][C2510][C2511][C2512][C2516]。

## 4　前提文件与破坏性命令扫描 [C1902][C1903][C2513][C2514][C2515][C2516]

原样附 records/session_pass.json 与 records/audit_pass.txt。自用 pages_pass.js 取本会话本轮至取页点，含独立行政询证，未取消息正文和工具输出。共一页、21 条系统命令、7 项新增。逐文件前提、支撑节号、工具及背景见底单。未命中破坏性命令、越界变更、直连或非零系统命令退出。核对纪律和第 07 版两技能见第零步及扫描。没有本次服务器命令、SSH 行段或应有而缺的点名文件。未核对象不推断存在性 [C1902][C1903][C2505][C2513][C2514][C2515][C2516]。

取页后手补工具包括取页器后摘要回读、底单保存、audit_pass.py 和扫描原文、本文及摘要、gate_k.py 与绑定文证软件、相邻 CLAIMS_HANDOFF_ONE_PASS_K.txt 和 records/gate_end_pass.txt，终稿文证以实际回读为准。工具未覆盖系统隐式库和会话内存编辑，沿用此前已持的普通脚本布局。独立 A21 仅按已有行政件文字答复，不作为合取凭据 [C2508][C2513][C2514][C2515][C2516][C2532][C2533]。

```claims
C1641 | sha | T5\cl1329_keyan11\aux_28i\aux_i.py | b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d
C1714 | sha | T5\cl1329_keyan11\aux_28i_key\aux_i_key.py | 125b82840ba47b5e19b8c41662f1c2d5951db21c70798c82970428a7d61e6dfd
C1902 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1903 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C1937 | sha | T5\cl1329_keyan11\aux_nd_28j\cells_j.py | 8a01bf3f1f27059ad9cd60c35b520d67763ab5daf7e9cd01727ed2ce356b4825
C1939 | sha | T5\cl1329_keyan11\aux_nd_28j\reuse_j.py | 1c9395538b0e3777ae27cdc7b37aeaa62680154b0364e581a4d453aa150853a0
C2441 | sha | T5\cl1329_keyan11\aux_nd_28k\cell_k.py | 3f559c49fd04d6a78706f9e90e926a779ba7b8c3fef506373038601ca86c0cea
C2447 | sha | T5\cl1329_keyan11\aux_nd_28k\records\verify_k.txt | 5a704536c42ece793108e07ce9192c9bd05c581c0f819def34decb620a5dad02
C2500 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_ONE_PASS_AND_SEPARATE_RECEIPTS_28K.md | 48bf9338a01895eaa76919d51a688041c62e47113d912d174bc5ee71090e13ed
C2501 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_ONE_PASS_AND_SEPARATE_RECEIPTS_28K.txt | ea3e3c3fe5ab5655b29f939c20b1d88bd60d96900e46bd08a0167f55235f800c
C2502 | sha | T5\cl1329_keyan11\aux_nd_28k\HANDOFF_AUX_K.md | bdee24b47dde9b3a257b2e7ed512529ae139b55e8fdceaacc21a0db0fb3744ec
C2503 | sha | T5\cl1329_keyan11\aux_nd_28k\CLAIMS_HANDOFF_AUX_K.txt | 62580952442ee52e3f7b46452de4bfe8f87e125db12955c8d96b16c54bbbc623
C2504 | sha | T5\cl1329_keyan11\aux_nd_28k_pass\zero_pass.py | 00771a5e93a2fdc1502b92d43cd1b24019ae6c35bead9553b6fcd24322f31810
C2505 | sha | T5\cl1329_keyan11\aux_nd_28k_pass\records\zero_pass.txt | 097043216796b7fe9e9f8d09ba3415689d49284c36358c14b296b7cbf768ee31
C2506 | sha | T5\cl1329_keyan11\aux_nd_28k_pass\one_pass_k.py | fe0e0479c1818d461e14b99e179bdf5ab442fc9530a947c8247959ef40364b0c
C2507 | sha | T5\cl1329_keyan11\aux_nd_28k_pass\verify_pass.py | 5517802468d49b60e9a99adfafb94585bda547e19cad1c545b0e7aa877c45a75
C2508 | sha | T5\cl1329_keyan11\aux_nd_28k_pass\gate_k.py | 43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569
C2509 | sha | T5\cl1329_keyan11\aux_nd_28k_pass\PLAN_PASS.md | 020ba56e29c3206dffc30a36c870d849516ed043f67e3503a85942209e87ec9a
C2510 | sha | T5\cl1329_keyan11\aux_nd_28k_pass\CLAIMS_PLAN_PASS.txt | d32b6ea3b1e0223eb1cfa6a53714922afb6adab4304f79f62298127a87ae0387
C2511 | sha | T5\cl1329_keyan11\aux_nd_28k_pass\records\gate_plan_pass.txt | d0b71faf76dc3191ebf4400108cc0a86fc982108210def1cbb0ea8d1c4816fdd
C2512 | sha | T5\cl1329_keyan11\aux_nd_28k_pass\records\verify_pass.txt | 1efbd734a9eee838967156de968699bc0461af06f6fe2a4566950371fcdca2d1
C2513 | sha | T5\cl1329_keyan11\aux_nd_28k_pass\pages_pass.js | f703d714f1106573714eb5383bdf989268c6b101ebbb70aa506def96d2218caf
C2514 | sha | T5\cl1329_keyan11\aux_nd_28k_pass\records\session_pass.json | 08dbddf1587e38f85b6f6ece51aaf252b93ce76a1a6932decc6e807c99385929
C2515 | sha | T5\cl1329_keyan11\aux_nd_28k_pass\audit_pass.py | ef0170f1dea13f6f26d8625925dd66ec43ce80c00d0551a2e53fc16f9a251ac6
C2516 | sha | T5\cl1329_keyan11\aux_nd_28k_pass\records\audit_pass.txt | 309dbae5d7fb8dd1acbb99d70924f6fe5cbdfa502e889081bf8b6d9c62b8a75c
C2532 | sha | T5\cl1329_keyan11\aux_nd_28k_pass\zero_role.py | 1becbf606281062f7b04d911b9f3ad3127937177f72c2b4da6d921381d52a75c
C2533 | sha | T5\cl1329_keyan11\aux_nd_28k_pass\records\zero_role.txt | 20b52f5fe4bd1cd8f594d83e0fefb292334de37a64d0ad6717ad118a16476c4a
```
