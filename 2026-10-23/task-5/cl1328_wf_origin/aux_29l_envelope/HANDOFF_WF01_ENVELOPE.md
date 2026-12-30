# 29L　Wayformer WOMD 单格原域包与行政收件 [C5200][C5201]
Tier 1 - 本机新增组合供科研（11）审查，候选号 AUX29L-WF01。原保管岗凭统筹另令办理。主线未操作，速度及原停点不动 [C3800][C5100][C5114][C5200][C5440]。
Action: none

**本机结论。** 装配和虚构组合验收已通过，原请求没有发送，未占用实际编号、未查站点、未打开实件或真实日志。站端同批绑定、当前真实权限及主机条件仍需原岗在实发前证实。没有新的科学结果 [C5440][C5444][C5449][C5452][C5453][C5460][C5463]。

## 0　原据和第零步 [C27][C1800][C5200][C5201]

本次限第 2 项 Wayformer WOMD 及共用单格条款。先核原派单相邻回执的填后摘要、系统记录与末行。正文及回执皆与派发相符。原壳 v2、上一份最小投影也各核正文和相邻回执。按第 07 版两技能与 v4 处理。未见与本岗派发理由矛盾的原证。主线优先，原实发次数和原统计岗权限不能移用 [C27][C1800][C3800][C5114][C5200][C5201][C5402][C5403][C5411][C5412][C5444][C5463]。

**本格沿用与变化。** 原壳的字段定位、低资源限制、前台执行、域内保留与原行政收件协议沿用。原 NDPNet 工作程序只作构造依据，本包不调用其数据入口。按 job_g_wf.py 第 12、19、29–41、77–98、173–175、209 行取 Wayformer 固定命名、已核版本的输入记录、门与原抽位置，完全不调旧多格入口。仅加本格装载和收件，前件及其首次记录保持 [C5402][C5404][C5407][C5408][C5409][C5410][C5411][C5412][C5441][C5442][C5447]。

## 1　唯一候选及当次准入 [C5441][C5445][C5446]

[前台请求](request_wf01.sh) 与 [本机收件器](receive_wf01.py) 的完整 SHA-256 见末表 C5445、C5446。[嵌入清单](records/worker_sources.tsv) 按次序列 14 件。工作体字节摘要见[组包记录](records/assemble_wf01.txt)第 74 行，收件差异见[对照](records/receiver.diff)。原收件器绑定的包装器摘要未改，本次未调用或实查包装器 [C5408][C5409][C5442][C5444][C5445][C5446][C5447][C5448]。

**仅供原统计保管岗另令后使用。** 从 T5 启动、发站与验收共用以下一条候选命令。先按交接摘要核请求、收件器和原壳。禁止另发壳、探连、二次收件或重试 [C5200][C5402][C5445][C5446]。

`python -IB -X utf8 cl1328_wf_origin/aux_29l_envelope/receive_wf01.py AUX29L-WF01 0954f63a71109606cac19098c8b3f9c20b3fc0281039da54946d1c5c737f6542` [C5445][C5446]

原岗须已能独立确认两份原域行政件已受理、受保护且未被替换，旧 28G 这三项正是本格同批已准缓冲，ND01 交接的 axis 是同一批完整原轴。须有本次两份控制件限定字段及三颗既存归约件最小投影的合法处理权，含现有 H。代码里的比对只能验证所给记录与实取相符，不能证明记录本身来源或替代当次授权。若无上述依据，保留对应缺口，不从实件探证，不为比值另取流 [C5100][C5200][C5402][C5410][C5411][C5440][C5441]。

统筹须另核准当次确切字节、未用号、现场窗口与资源，原岗核原用户、原域、解释器与库、包装器准入和本机及站端新落点空位。本包只在同域 241 前台工作。首个外部设备命令为 nvidia-smi --help，计算禁用 GPU，关闭 core，工作目录 0700，umask 077。可用内存和磁盘下限依次为 16777216、10485760 KiB。亲和核 8、11、15、16、17、18、21、22，数值库单线程，低调度和磁盘优先级。工作体限 3600 秒，包装器限 3900 秒。超时、非零或状态不明均保留当次证据并停，不推定已退出 [C5402][C5408][C5409][C5442][C5445][C5446]。

## 2　同次输入、交付和收件边界 [C5410][C5413][C5441]

- [原域工作程序](site_wf01.py) 第 63–175 行只取旧 item28g01 回执中 inputs 下的三个颗号加 wf 条目，及 AUX29L-ND01 回执的 axis 内 scheme、ordered_sha、rank。只读字节并走分隔符跳过无关值，不反序列化其他键值，不从回执接收路径。其余三件每颗只取固定位置的 REDUCED.bin 一次。五件均限当前所有者的 0600 单链接普通文件，打开前核规范路径，读取前后核文件句柄和读末路径指向同一稳定对象。按旧记录逐件比对物理标记、长度及同次缓冲摘要 [C5404][C5406][C5410][C5441][C5452]。
- 原颗号为 20261006、20261007、20261008。第 193–240 行同一遍仅加核原抽的整表与前缀两项。继续使用已交 Cursor 的门与列指针，三颗均需过原门。取 dual 原基线第 0 列，arms 物理第 1、2、12 列，b7 行的键、资格长度和第 3 位现存原生上界，单位毫米。替换数以原动作实长扣除原位和删除长度得到，31 乘 L 仅作复核。保留两代理及原基线还原。支持外按原格式处理，有资格缺 H 不能补零，整颗缺负载不能造行。未接速度、身份、轨迹、标签或逐动作误差解码 [C5410][C5411][C5413][C5422][C5424][C5427][C5441]。
- 第 241–307 行用首颗已核的 5858 个互异键调用 axis_nd.restore，核原整数置换和整轴摘要，再核其余两颗键与资格相同。原抽按同一 PCG64 种子 20261115 先 2000 再 18000，三颗分别核整表及前缀。请求前后核整轴与两项原抽摘要。只有同批同轴同抽和原门都符才可作为同一次结果接收。既不以物理遍历顺序代原轴，也不向管理员回传轴、键或其摘要 [C5405][C5406][C5410][C5441][C5452]。
- 取同一份内存投影交 request_wf29l.dispatch 一次。共用六件接原分层及汇总，另接 entry29l、原比值与适配，调用方核九件对应关系。仅留 A25 对 N6、A27 及可换窗 S 减 CG 相对同窗原生上界的均值之比和配对带。此版按齐备的三项组包，门、计数或 H 有缺时不出虚构结果，缺项不改变其他单件原结论 [C5420][C5421][C5422][C5423][C5424][C5425][C5426][C5427][C5428][C5429][C5441][C5448]。
- 域内先建 summary.json 再建 receipt.json，各用 O_EXCL 单独原子新建、0600、同步、同对象逐字节读回，最后同步目录。控制回执仅留单号、件数、门与轴及原抽核对状态、投影次数、输出承诺及程序绑定。两件不构成一次跨文件原子提交。中断保留已有件，不能凭单件认收。原壳另在受托域保留工作程序、双流及真退记录 [C5441][C5445][C5452]。
- 站端成功只回 `AUX29L-WF01 STORED`。本机接收器先独占新建 records/claimed_wf01.json，一次调用原包装器。只按当次真实编号查 request.txt、stdout.txt、stderr.txt、meta.json 四件。核包装器真退、准确请求、主机与号、时间先后、摘要、内外双流及固定成功行。成功才新建并回读 records/admin_wf01.json，本机终端只添编号及结束时刻。没有站端汇总回流、旁路取数、扫号或重发入口 [C5409][C5445][C5446][C5447][C5452]。

## 3　计划、原输出与适用边界 [C5440][C5443][C5451]

先存[限定范围](SCOPE_WF01.txt)、[装配计划](PLAN_BUILD_WF01.txt) 和[装配程序](assemble_wf01.py)。原壳、同版定位、原投影、清单与回读见[装配原证](records/assemble_wf01.txt)第 1–102 行及[外退](records/outer_assemble_wf01.txt)，本机退出 0。组包不执行候选请求 [C5440][C5442][C5443][C5444][C5449]。

随后固定[正反计划](PLAN_VALIDATE_WF01.txt)与[脚本](validate_wf01.py)，只验新增组合。沿前件人工构造函数，未重跑旧验收。原壳只做语法检查，工作体从请求实字节装载。文件与审计钩注册使用内存替身，实际守卫函数和投影、聚合、整抽、轴还原均在本机虚构流上运行。收件器只测 accept 的虚构进程与四件日志，未调 one，未生成真实占号文件 [C5414][C5445][C5446][C5450][C5451][C5452][C5463]。

[首次输出](records/validate_wf01.txt)第 1–59 行共 58 项均匹配，[控制台及前后摘要](records/outer_validate_wf01.txt) 记退出 0。第 7–12 行核封装、加载和反例，第 13–25 行核收件与误收拒绝，第 26–38 行核人工三颗、六个行政叶值、五件各读一次、两件写后读回、同步及手算汇总，第 39–52 行核额外路径、枚举、复开、越项写入、缺输入、轴、抽、门、物理标记和回读错误，第 53–58 行核六件装配与验收依据的摘要。未验证现场 Linux 权限、实际钩子注册、原物可用性、包装器通信和现场资源。未将虚构例作为实收 [C5450][C5451][C5452][C5453]。

## 4　前提与命令审计 [C1800][C5460][C5461][C5462][C5463][C5464]

[逐件前提](records/refs_wf01.json)按用途和章节列出 44 项。两技能按发布表首两项核实。按已绑定程序设计只读取点名普通软件及造例所需程序。无实物缺失断言或站端观察。[Codex 命令底单](records/calls_wf01.json)覆盖本次组合 369–390，独占写入的正文由同名新件还原。[扫描程序](audit_wf01.py) 和[原输出](records/audit_wf01.txt)第 195、240–251、288–289 行列明实际两次直接脚本、收件器未启用的调用与本机 Git Bash 语法检查，[外退](records/outer_audit_wf01.txt) 记退出 0。原生库、系统内部及报告尾部不在自动扫描范围。391–396 仅独占写底单、前提与扫描程序，执行扫描、保存外退与定点读回。其后仅交接新件和本机文证门核，无实发 [C27][C1800][C5460][C5461][C5462][C5463][C5464]。

```claims
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_main_29.json | 6385031bacec1b8a57184a80a35c35d97a4648e54133567a4d48833d3f4e6c20
C5100 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_SEPARATE_CELLS_29C.md | 017b2aa7378f5f0517b34a5918799eba59b5c274cbab0d2a78544041557340f0
C5114 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_aux_29l.json | 6e26bd29e13ba275e853521550eb6cdafb2dfff7461a13347aebe4d4432e14df
C5200 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_AUX_PARALLEL_29L.md | 4c9fe8cf9fa5fb2584e53668eb9e236887da3719c91a0ebcc02d11ffb9237f41
C5201 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_AUX_PARALLEL_29L.txt | e40b14edeea9eac7f7de41138c58d6ef7e41a8c819a476aaa501ce653371bf76
C5402 | sha | T5\cl1329_keyan11\aux_29l_site\HANDOFF_ND_SITE_V2.md | 5a61fa48b463b0b36b7fdd9b2759171f98c031559ebde120681dd8c0c12576c8
C5403 | sha | T5\cl1329_keyan11\aux_29l_site\CLAIMS_HANDOFF_ND_SITE_V2.txt | 39c1910da1ffec76a143478a98e6496569b4d8fb7d6129a4b05a4637b2f670f7
C5404 | sha | T5\cl1329_keyan11\aux_29l_site\site_nd_v2.py | 2bd922c8dde0dc2af86d9ff6d24bfb37742456415c5a72a24eb477cfa74b4eb0
C5405 | sha | T5\cl1329_keyan11\aux_29l_site\old_draw.py | 019c2de0b15346aac955d8850ade533d8d8c44fb93b6f2c3577f4485adca927f
C5406 | sha | T5\cl1329_keyan11\aux_29l_site\axis_nd.py | 3508efe3b18b1c30384c01a2570ffc3524cddb5a6d237052afe4a1461dc8cac4
C5407 | sha | T5\cl1329_keyan11\aux_29l_site\assemble_nd_v2.py | 43bea12df03504daa2a61ec5c6be99225590a59e7431a45be352c17517c80351
C5408 | sha | T5\cl1329_keyan11\aux_29l_site\request_nd_v2.sh | 5b86eeabe19f6351034086ee6e213b78485c9d42d2dadefd8bd780d35750bee5
C5409 | sha | T5\cl1329_keyan11\aux_29l_site\receive_nd_v2.py | e8cde34c0a8de18dcbd673e94df9c2d25dc57bb8e2b52e60dc5a3f6576bcab66
C5410 | sha | T5\cl1329_keyan11\four_tables_28g\job_g_wf.py | 7f1d2eb7a4dd5aad70de5739ae3b68f6d1e2d9ef2fcd4dce2b12a07ca7fbc97c
C5411 | sha | T5\cl1328_wf_origin\aux_29l\site_only\HANDOFF_WF_SITE_29L.md | 35311f605011ff803f10e6a94e151e69e98a83d9b1b8113ffb13a9b89abca583
C5412 | sha | T5\cl1328_wf_origin\aux_29l\site_only\CLAIMS_HANDOFF_WF_SITE_29L.txt | 91403f6297db2c73a24db568b84564b339c0c299cab93ec78b2bae313f158bf3
C5413 | sha | T5\cl1328_wf_origin\aux_29l\site_only\wf_site_l.py | 5ba2a6f2fe33ebab2c5c97909bfec1ff220b8709ab43d94fa259f96c66843008
C5414 | sha | T5\cl1328_wf_origin\aux_29l\site_only\e_fmt\verify_pair_l.py | 46d36011dacd079181027faa7e92bd4a6c2464e2c3e933a59608ea99d8e5eef1
C5420 | sha | T5\cl1329_keyan11\aux_28i\aux_i.py | b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d
C5421 | sha | T5\cl1329_keyan11\aux_28i_key\aux_i_key.py | 125b82840ba47b5e19b8c41662f1c2d5951db21c70798c82970428a7d61e6dfd
C5422 | sha | T5\cl1329_keyan11\aux_nd_28j\cells_j.py | 8a01bf3f1f27059ad9cd60c35b520d67763ab5daf7e9cd01727ed2ce356b4825
C5423 | sha | T5\cl1329_keyan11\aux_nd_28j\reuse_j.py | 1c9395538b0e3777ae27cdc7b37aeaa62680154b0364e581a4d453aa150853a0
C5424 | sha | T5\cl1329_keyan11\aux_nd_28k\cell_k.py | 3f559c49fd04d6a78706f9e90e926a779ba7b8c3fef506373038601ca86c0cea
C5425 | sha | T5\cl1329_keyan11\aux_nd_28k_pass\one_pass_k.py | fe0e0479c1818d461e14b99e179bdf5ab442fc9530a947c8247959ef40364b0c
C5426 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_ratio_29b\ratio29.py | 35465665c28881e8ad9c2d6765aa79ae796e5289b485e5e818e582c127e9f03a
C5427 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_ratio\adapter29l.py | 8c68e126edbcc8b00b3f0154b284409c3826c0f751add9de5c60c611ba4eab3a
C5428 | sha | T5\cl1329_keyan11\aux_29l\entry29l.py | fbbb897f5dd741dbe5716b3ae1bfd7f833d9787ec6a1371b3072a0c163bbc55a
C5429 | sha | T5\cl1329_keyan11\aux_29l\request_wf29l.py | 1353dd9e7b2d0c6fdc11f3a201837e35fdb71fcaf16908b348d1085018e332ce
C5440 | sha | T5\cl1328_wf_origin\aux_29l_envelope\SCOPE_WF01.txt | 34b93bcd3017808ab0041ac7a91d912933c4761f39f322e066e01a46afbc70cb
C5441 | sha | T5\cl1328_wf_origin\aux_29l_envelope\site_wf01.py | 1de067d9a45b60fc680cc9f8c3720bbba7daa48ebabab7f7681f1812287f0303
C5442 | sha | T5\cl1328_wf_origin\aux_29l_envelope\assemble_wf01.py | 576361f36c670102072c7e46d4245edcf8bfd694297b98e45b1b0719bf32d96d
C5443 | sha | T5\cl1328_wf_origin\aux_29l_envelope\PLAN_BUILD_WF01.txt | 927e6a41fb4d2380124e1d5ace6b2af16fe05b355bad62b8cf89c8fd023c450e
C5444 | sha | T5\cl1328_wf_origin\aux_29l_envelope\records\assemble_wf01.txt | b971372ccfe790117dca3e3d5ca6d0b13cce8af394a5894aa75669e959655f70
C5445 | sha | T5\cl1328_wf_origin\aux_29l_envelope\request_wf01.sh | 0954f63a71109606cac19098c8b3f9c20b3fc0281039da54946d1c5c737f6542
C5446 | sha | T5\cl1328_wf_origin\aux_29l_envelope\receive_wf01.py | 0b50904791d66ce759b35b7c12ab544ca7e9540582e1168fab328678636e99f8
C5447 | sha | T5\cl1328_wf_origin\aux_29l_envelope\records\receiver.diff | dff09fdd14bc7b647fa275b218b47e7950bdf15ac5f4322f3a65f37888365951
C5448 | sha | T5\cl1328_wf_origin\aux_29l_envelope\records\worker_sources.tsv | 75ce3af3e50ce12c453a7598fb3bc34a176022985a29ed1999404ac986e8333a
C5449 | sha | T5\cl1328_wf_origin\aux_29l_envelope\records\outer_assemble_wf01.txt | 378c8085e9ffb62eef50cbb0f2ea8ba58571eda1ee34566927c7371936cca9c4
C5450 | sha | T5\cl1328_wf_origin\aux_29l_envelope\validate_wf01.py | 1cfcdda2835b14f76c6638f012f30efbe1925104ad0373a3966790798a06eca4
C5451 | sha | T5\cl1328_wf_origin\aux_29l_envelope\PLAN_VALIDATE_WF01.txt | 8a1372eb90775e736e8e5ae62afbc662c9b6cdc8c2d81a5a8a709944a51dbe5c
C5452 | sha | T5\cl1328_wf_origin\aux_29l_envelope\records\validate_wf01.txt | d6deba25f425c2ddef25efdbbbd64d1ac655e24aa15f7681f18645034d834722
C5453 | sha | T5\cl1328_wf_origin\aux_29l_envelope\records\outer_validate_wf01.txt | 85415c150b944836fa58e352202b12998fd4cce0e0c2b4bcfc670931a99bacf1
C5460 | sha | T5\cl1328_wf_origin\aux_29l_envelope\records\calls_wf01.json | 8af755975963e005357cab3be4d936ebff2b0dea2da95b4c785f8b5a7ee6ce5b
C5461 | sha | T5\cl1328_wf_origin\aux_29l_envelope\records\refs_wf01.json | 75291eacddd9b3f6bbc870455f26a64435becb01b5a41199899e4404f5927e85
C5462 | sha | T5\cl1328_wf_origin\aux_29l_envelope\audit_wf01.py | 79a5bba10f90b08a86f92d717dc7ab7e8638ca3d29a5d36dd3ffc34d8e6a10f1
C5463 | sha | T5\cl1328_wf_origin\aux_29l_envelope\records\audit_wf01.txt | 16d889b68d32e78a2324738cec3f185c6d28f839e35fdb50f2707d68a50591ee
C5464 | sha | T5\cl1328_wf_origin\aux_29l_envelope\records\outer_audit_wf01.txt | 7937156d2baa114ac3c2198b7c096b6b8d1fd78e4619f8064aa635410afc3143
```
