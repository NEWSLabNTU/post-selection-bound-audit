# P06 29Q4　八件先交与第二阶段 A6 停报 [C680][C681]
Tier 1 - 运行时复核缺失会损害版本归属。停止第二阶段，原独立安装先交版保持不动 [C680][C703][C711]。
Action: none

## 0　第零步 [C680][C681]
使用第 07 版两技能，版本依据为 T5/cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv [C7013]。按第四版纪律核两摘要、相邻回执末行通过及填后摘要。原引用与本项理由未见相反证据。旧 12862 的台北观察为 2026-12-29 23:00:11 至 23:00:14，meta 第 1–10 行、stdout 第 1 行、stderr 零行、原请求第 1–76 行。本次只引已用号旧证。首件开前长度不等，保持原退 73，不改 12861 归因。没有新站点操作、实际安装、实权或研究件接触 [C682][C683][C684][C685][C686][C7012][C7014][C7300][C7574][C7575][C7598][C7607][C7608][C7635][C7636][C7654][C7655][C7656][C718]。

## 1　可独立核收的八件 [C703][C704]
安装先交 PACK_READY_4.md 1fef9fa2a2d1796c5fea841215cd4d1208aeb04ea87e4cf172b77ba817132408 [C703]，相邻回执 b032d85af2db12743f248c8e837e5ff893d998e28717a5d90f4015ff2ede6e2e [C704]。文证 58 项通过。原件已从原 A 清单独立装包，三加五逐字读回及行尾一致。仅本机内存替身。INSTALL_CL131_29Q4.sh e71a41d0580a722937fe457a60af5e02c5af38e156e304f9a84dff211eae38a1 [C698]，CL131_A_8.zip 84e84f090e53b91a885dff522db28a31123905d7545a926fdd3af7cb0945f3e7 [C695]，RELEASE_4.json 06e4318b3da830435bcc669a235d67db640130aba1615b5f5fd33811ffa86ee8 [C696]，THREE_4.txt 1f059a9e08e84f88dc06a31a34a4e3e086ea0fd7ee6e48eeb5d76f440ba2faf0 [C697]。原收件口为 readback_4.py 330b18bb6b04c733c98780fdb966636c4bb17cdb7f80a5979690a9df3577065b [C689]。已保留原静态收件契约、预期帧和核对输出。它们没有依赖第二阶段脚本，不因后者失败而改变 [C245][C279][C411][C412][C413][C414][C5820][C5821][C5822][C5823][C7165][C7169][C7170][C688][C690][C691][C699][C700][C701][C702][C705][C718]。

## 2　第二阶段首错，禁止激活 [C680][C706][C707][C711]
首次输出 records/verifyentry4.txt 3f76664e8339407ba841a54788f3e6d642dc2fbeed5ba6daf4d40c8cc0b2419e [C711]，第 80–99 行异常，原命令序号 42，退 1。verify_entry4.py 第 214 行原预期是改变一处导入前字节，拒因 before bytes。实到 software_4.py 第 264、50 行即 TypeError，原始消息为 Object of type bytes is not JSON serializable。第 265 行加载见证尚未建立，不能把本次异常计入预期拒绝 [C706][C707][C708][C711][C716][C718]。
- 原程序第 111 行保留门源码原字节，替身第 167、179 行也给 bytes。新接口把含该字段的 approved 连同 checked 和 issued 在第 263–264 行直接交 JSON 序列化，第 279 行又要作相同快照复核。错误属于新交付接口，不能按 E 项只修工具。保留原方案、首错、差异和未验收的联系表，未改文件或重跑 [C570][C706][C707][C711][C714][C715][C718]。
- 原输出记录两条正例、九条预定拒绝后停。此前只完成原三件新位置、八件身份和虚构审核映射等部分。进入装载的正例、执行覆盖、进程、别名、来源和后读以及双写回均未验完。ENTRY_CONTACT_4.json 仅留失败时产物，不得激活。原环境岗实际写回、解释器与两库、独立外包门及实权未核 [C275][C5046][C570][C5832][C706][C707][C711][C715][C8517][C718]。
- 工程处置建议限两处快照，另版分开持有原始 bytes 并逐字核对，余字段仍按原规范序列化。不得省略源码字段、放松预期或以旧路径和现场数替代原发行。需统筹另裁，未实施。原 29P 首拒和旧位置原证保持 [C570][C680][C706][C7175][C7176][C711]。

## 3　验收计划、前提文件及扫描 [C680][C7012]
第一阶段计划 PLAN_PACK4.md c8e9202bf980a63b6d19f4c4b22b78c656eb08377276c22c243869e2032e607c [C692]，原门 47 项通过。pack_4.py 和 verify_4.py 各一次退零。八件读回、四个安装拒例和九个收件拒例符合原计划 [C690][C691][C693][C694][C701][C702][C718]。第二阶段计划 PLAN_ENTRY4.md f4dbee41dd3e0bbd52c2e0355ce92e77084ff055439c20a2de6fe978baa87a93 [C708]，原门 39 项通过。software_4.py 5461156c59b6ac73c4a34ddd2806826e3b8aa93d991e2002effee73457daa316 [C706]，verify_entry4.py 4550d4a9a432d1a020c47eda3e436d7b921db7001a100732de0be903ec170e79 [C707]。前后摘要未变。第二阶段验收失败，文证通过只证明原文与出处 [C709][C710][C711][C714][C715][C718]。
本会话 29Q4 第 1–43 项调用原样见 records/calls_4.json。scan_4.py 7a610e7dff1420312a4c0f13bcda71be2777e5001a11d9bd51681f69e753d9d6 [C717]，原输出 records/scan_4.txt，70 行底单 records/premises_4.tsv，前提逐行对应上述节号。八处命令命中均为新建记录的 Tee-Object。Python 静态命中包括排他新建、内存替换与归档、原文证门、装入本机核对接口以及模拟安装正文。候选请求只作文本，第二阶段执行事件模拟段尚未到达。未见未交代的本轮站端命令，未发现点名所需原文件缺失 [C05][C657][C687][C716][C717][C718][C719]。
补列第 44–48 项和封稿见 records/tail_4.json。工具只写扫描和底单，另存本停报并由原门给相邻回执和 records/stop_ticket_4.txt。未逐项跟踪内存排版、标准库或原门内部按设计读取。后续独立安装核对单另记。无 E 项自修 [C05][C687][C716][C717][C718][C719][C720]。

SUPERSEDED-OK gate_all.py 核对工具按原安装接点已绑版本 [C05]。
SUPERSEDED-OK INSTALL_08_241.sh 仅沿用原安装程序的排他新建和原字节回读做法，旧入口禁用 [C245]。
SUPERSEDED-OK current_o.py 按原独立当前基准的输入形状 [C275]。
SUPERSEDED-OK r03_full.sh 只取包、解释器、搜索目录约定，不调用演练 [C279]。
SUPERSEDED-OK native_rows.py 原清单对应的普通源码 [C411]。
SUPERSEDED-OK ledger.py 原清单对应的普通源码 [C412]。
SUPERSEDED-OK semantics.py 原清单对应的普通源码 [C413]。
SUPERSEDED-OK model_adapter.py 原清单对应的普通源码 [C414]。
SUPERSEDED-OK software_p.py 已接收的软件原件与装载接口 [C570]。
SUPERSEDED-OK ticket_q3.py 上一版相同文证门启动程序 [C657]。
SUPERSEDED-OK P06_RELEASE_ISOLATED_29Q4.md 仅本次第一项和共用条款 [C680]。
SUPERSEDED-OK CLAIMS_P06_RELEASE_ISOLATED_29Q4.txt 本次派发相邻回执 [C681]。
SUPERSEDED-OK intake_29q4.py 本岗最近交接处的接单脚本 [C682]。
SUPERSEDED-OK intake_29q4.txt 本轮原第零步输出 [C683]。
SUPERSEDED-OK admin_link.py 原既定模块表不改 [C5046]。
SUPERSEDED-OK SHA256SUMS_CL131_A.txt 原 CL131 A 发布表，限定核本次导入关系 [C5820]。
SUPERSEDED-OK __init__.py 同一 A 表的原包入口 [C5821]。
SUPERSEDED-OK common.py 同一 A 表的 common [C5822]。
SUPERSEDED-OK scoring.py 同一 A 表的 scoring [C5823]。
SUPERSEDED-OK bind131_29n.txt 复用独核三个位置及版本 [C5832]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 原第四版核对纪律 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 第七版发行依据 [C7013]。
SUPERSEDED-OK OWNER_1308_20261226.txt 沿本单指定的工程协调分工 [C7014]。
SUPERSEDED-OK cache_build.py 只用原 A 表对应的指定单件，先前异版仍拒 [C7165]。
SUPERSEDED-OK MTR_CL131_A_RELEASE_29P.md 统筹指定 A 版原字节出处 [C7169]。
SUPERSEDED-OK CLAIMS_MTR_CL131_A_RELEASE_29P.txt 指定原版的发行依据回执 [C7170]。
SUPERSEDED-OK HANDOFF_29P.md 沿本岗已验版接 29Q，不替换旧拒或重作验收 [C7175]。
SUPERSEDED-OK CLAIMS_HANDOFF_29P.txt 本岗已验相邻回执 [C7176]。
SUPERSEDED-OK owner_primary_29n.json 仅用本轮共用条款指明的原权限 [C7300]。
SUPERSEDED-OK STOP_CL131_FIVE_29Q.md 保留前次失败及其不可推断范围 [C7574]。
SUPERSEDED-OK CLAIMS_STOP_CL131_FIVE_29Q.txt 原异常交接回执 [C7575]。
SUPERSEDED-OK LOCATE_CL131_29Q3.sh 已耗的五件定位原请求，仅核旧号原因，不重发 [C7598]。
SUPERSEDED-OK HANDOFF_Q3.md 上件定位和独立目录建议，旧目录不再检 [C7607]。
SUPERSEDED-OK CLAIMS_HANDOFF_Q3.txt 上一件行政回执 [C7608]。
SUPERSEDED-OK P06_CL131_LOCATE_29Q3.md 上一号已用原令，只核定位范围，不重发 [C7635]。
SUPERSEDED-OK CLAIMS_P06_CL131_LOCATE_29Q3.txt 已用原令旁证 [C7636]。
SUPERSEDED-OK stdout.txt 本单点名的已用号首件标识，不能充作新安装 [C7654]。
SUPERSEDED-OK stderr.txt 本单点名的已用号空错流 [C7655]。
SUPERSEDED-OK meta.json 本单点名的已用号元记录，保持原失败 [C7656]。
SUPERSEDED-OK entry_current_o.py 只定位同进程观察接点 [C8517]。

```claims
C05 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C245 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\INSTALL_08_241.sh | a104f28a4324fc4a08f1e4bd2a19da0ce196353e4d8178f21d0393be4d6d49eb
C275 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\current_o.py | 99506aad52cc17ac29665fff0325ecb4e918265c0df012918ae3740ef7e514dc
C279 | sha | T5\cl1332_mtr_nuplan_118\exec\site241\remote\r03_full.sh | 454094fcc9cafbf7f07156af6782b6f3b051626fd56d116d173ee546d5a0f109
C411 | sha | T5\cl131_post_seed2_tools\tools\cl131\native_rows.py | a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa
C412 | sha | T5\cl131_post_seed2_tools\tools\cl131\ledger.py | 45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5
C413 | sha | T5\cl131_post_seed2_tools\tools\cl131\semantics.py | ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289
C414 | sha | T5\cl131_post_seed2_tools\tools\cl131\model_adapter.py | 24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb
C570 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\software_p.py | 35a7c3e5337fbddb7ad8e14bc539f8d32fadfea551e8d6fca6ea8caf0272f883
C657 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\ticket_q3.py | a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b
C680 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_RELEASE_ISOLATED_29Q4.md | b32a1c18171232d85de1908313a1e15434505debc62b0e7a8a8d749476bd9b38
C681 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_RELEASE_ISOLATED_29Q4.txt | 2c72a77cc789c52c1d2ca6c175279ba2ec45ad92bb64eb949e24a8b86c93d9d2
C682 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\intake_29q4.py | 2d526bf169c3be5965918fa6d62d995e810fde7ce57d51abb13e3c7ddd33c2d8
C683 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\records\intake_29q4.txt | 121f8a3da7cf37d149105187d3e2eb29f56ebf0466041278b230c2967c33dd42
C684 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\prior_4.py | d2526c842b0244e14a0587382616e1e35cb6abcb8e9fa74b241b5043a6c0b353
C685 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\records\scope.txt | 4174066cf1ebd25e2cf44b4d7a555fde00d21bfcf9b773e356050986a6d65446
C686 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\records\prior_4.txt | 26fb75d04891b7633eccd5b94de9bb313e56097c251f4ca1704e7e47c1961444
C687 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\ticket_4.py | a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b
C688 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\install_4.sh.in | 3625b0338f6b810e70f4289a937cd72ab5f4a7e25dfe61940fdccb3b617e3110
C689 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\readback_4.py | 330b18bb6b04c733c98780fdb966636c4bb17cdb7f80a5979690a9df3577065b
C690 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\pack_4.py | a04844995598aaa25d8f89f67c60c8e2bb65f08e65d03e607529c93e0fc1b949
C691 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\verify_4.py | 191e252838cae795e3c7b9a1611d727278d619f1a947d1f744d1f7e1570f2c2c
C692 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\PLAN_PACK4.md | c8e9202bf980a63b6d19f4c4b22b78c656eb08377276c22c243869e2032e607c
C693 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\CLAIMS_PLAN_PACK4.txt | 147c5060a0d28950f3a6f100fe6fd8f8748b327f7fa68d58b04236e76f764ffd
C694 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\records\planpack4.txt | ff1378e5fda3bca50555b19769592a24df820614f125b5da24e267cbfb479387
C695 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\CL131_A_8.zip | 84e84f090e53b91a885dff522db28a31123905d7545a926fdd3af7cb0945f3e7
C696 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\RELEASE_4.json | 06e4318b3da830435bcc669a235d67db640130aba1615b5f5fd33811ffa86ee8
C697 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\THREE_4.txt | 1f059a9e08e84f88dc06a31a34a4e3e086ea0fd7ee6e48eeb5d76f440ba2faf0
C698 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\INSTALL_CL131_29Q4.sh | e71a41d0580a722937fe457a60af5e02c5af38e156e304f9a84dff211eae38a1
C699 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\EXPECTED_4.txt | 5c9bfd09404a6da340b1f3215acdd96b5c85060592c9e819dea5d4e65d206940
C700 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\CONTACT_4.json | 9b13e68288e729edefabbbacd76b2f367dc9c7f3677ee81c1fb1f545ed02af14
C701 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\records\pack4.txt | 420af076a9356e544c7f976a5ad289cf6461cad66c5b4f996b30ae1496181e23
C702 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\records\verify4.txt | b04a4627b5247d2b9491379e9cb824c0a3bd0d6cae2dc84393ad090b069fc6ba
C703 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\PACK_READY_4.md | 1fef9fa2a2d1796c5fea841215cd4d1208aeb04ea87e4cf172b77ba817132408
C704 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\CLAIMS_PACK_READY_4.txt | b032d85af2db12743f248c8e837e5ff893d998e28717a5d90f4015ff2ede6e2e
C705 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\records\pack_ticket_4.txt | 97fe18c44eccfd415039340c3c86ccd657b7319ba48753d0b1b1c1bd6b7d1855
C706 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\software_4.py | 5461156c59b6ac73c4a34ddd2806826e3b8aa93d991e2002effee73457daa316
C707 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\verify_entry4.py | 4550d4a9a432d1a020c47eda3e436d7b921db7001a100732de0be903ec170e79
C708 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\PLAN_ENTRY4.md | f4dbee41dd3e0bbd52c2e0355ce92e77084ff055439c20a2de6fe978baa87a93
C709 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\CLAIMS_PLAN_ENTRY4.txt | 9e97f42e34d73e90397c94eabe2fbf7191e7d6c992d1b6c56602bc030bd4bac9
C710 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\records\entryplan4.txt | ecb5d2954fe8b13dc52949c445c18ad7e2019d269d6c2d6e283294e72e1a4f02
C711 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\records\verifyentry4.txt | 3f76664e8339407ba841a54788f3e6d642dc2fbeed5ba6daf4d40c8cc0b2419e
C714 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\records\entry4.diff | 09ab90bdf5e50577da3c0af8a5f69b84641d3d0d99f20f101eb04576578d6443
C715 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\ENTRY_CONTACT_4.json | 33ccb250c8a6fe88dba4cedc5e77dc7f7beeac14e2ad805e472ef1d9d986f61b
C716 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\records\calls_4.json | dcf9bb7e2c418ca7e6f505b886a3f519dc1666270c1f859fac1b56fec569a57e
C717 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\scan_4.py | 7a610e7dff1420312a4c0f13bcda71be2777e5001a11d9bd51681f69e753d9d6
C718 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\records\scan_4.txt | 727fd1b76b115d4235c48488dfbe77b20442a4f1a15e8bb9d7db49968c342c66
C719 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\records\premises_4.tsv | b84c125d7c4737607402050b2ef1e0636dc4d039c5805f9de974f782441aa597
C720 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\records\tail_4.json | a51a49f78200b6029067ba2e1beb0339dce570935faafcb11b6ccecd91d560d7
C5046 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649
C5820 | sha | T5\cl131_post_seed2_tools\SHA256SUMS_CL131_A.txt | ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd
C5821 | sha | T5\cl131_post_seed2_tools\tools\cl131\__init__.py | 989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126
C5822 | sha | T5\cl131_post_seed2_tools\tools\cl131\common.py | 26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa
C5823 | sha | T5\cl131_post_seed2_tools\tools\cl131\scoring.py | 3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231
C5832 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\bind131_29n.txt | 6c828e0d7c9e88219346b580fa2b7c5a0d67f778a973c27958a77e5ff02d128c
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7165 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\release131_29p_source\cache_build.py | fdafc9f08ac28cdb459d041a8a8957e7d470160f1f2f89702495473f49d6bea2
C7169 | sha | T5\cl_mainline_coord_resume_20261226\takeover\MTR_CL131_A_RELEASE_29P.md | de0f4911799e67446ac6143d9c76421b49ca302d44b14e7ec6ae56d6fb00aa1e
C7170 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_MTR_CL131_A_RELEASE_29P.txt | 625485d96521c56289be37b3c9da9803e1c02f33dc2dde5bc73bc55d710d0313
C7175 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\HANDOFF_29P.md | b51dd88cf13b8db93a1cebd876cdbb9b06ac7fff028ffbb8c5a73acf375f584f
C7176 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\CLAIMS_HANDOFF_29P.txt | a7f598247c876870d5589dcf3bd2065377c3a8920caa5c63d36bfc0b502724b3
C7300 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary_29n.json | 4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b
C7574 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\STOP_CL131_FIVE_29Q.md | 1eafa3ebf883495be020ce11d91f70fc01e154d793b1e5a41ba4705fb6ce6753
C7575 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\CLAIMS_STOP_CL131_FIVE_29Q.txt | 4d6d60790fa7e32778aa2d347daee21b68c99b1f43b7c1eef8f6e1f4c0ad9eeb
C7598 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\LOCATE_CL131_29Q3.sh | 6e6fc98aa6c2df14aafb92b50e547db6fdcc6fc2a4bf2f757d0e9feca140916f
C7607 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\HANDOFF_Q3.md | 178d1aec4fcda2b08bcc2bd80d99afa1cdb4cb22952e666412adede5ec41b6f1
C7608 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\CLAIMS_HANDOFF_Q3.txt | cea602fd942dea16548f5cc73970df8660d38ec6b2998c11905ab0dc46b5d51f
C7635 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_CL131_LOCATE_29Q3.md | f94e8f28f7d412b3a8555f1d1dc8cec491fd67869b59f6ee0130b304ce01881c
C7636 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_CL131_LOCATE_29Q3.txt | 79c187f4975bc31111c7c3d58276b9c6937a872d1fb1748641a38fdec9f6e53c
C7654 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12862_10.4.42.241\stdout.txt | 0abc0c5e1e9b4b38024cc85b3de6fc2a02cd99dd35d24121a7fcd1ec801f98ce
C7655 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12862_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C7656 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12862_10.4.42.241\meta.json | 96d8a09f1f746290cafc6d7dc192dfea75b4cc86c4646ae131b4e1cdf0141ffc
C8517 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\entry_current_o.py | f8c8973f9afe8faec12ff7d533d5be9a10896caf95890e1a42763a81dd75f9e3
```
