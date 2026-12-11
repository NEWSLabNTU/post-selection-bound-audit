# CL829 r2：118 实际越界写入停步报告

Tier 1 - 若将实际越界写入当作通过，后续验收将依赖错误的范围声明；保留首次证据，待负责人裁定后恢复。
Action: none
写于 2026-12-01 18:41。管辖版本为 research-core、核对纪律 v4、提交检查 v5；原派发 r2 与补充 01–05 的范围约束继续有效。[C01][C02][C03][C04]

## 1 决定与第 0 步

**停止新增执行步骤。** 补充 05 之前的 118 冒烟进程实际成功创建了 `/home/thsxw/.nv` 和 `/home/thsxw/.nv/ComputeCache`。两处均在授权写入目录之外，触发核对纪律 A.4；这不是解析器误判，也不按纪律 E 自行修复或豁免。[C01][C03][C05][C06][C07]

补充 05 的摘要、相邻 PASS 回执及直接绑定已在收到时通过第 0 步核对。它批准的是三个精确环境元数据例外，并增加 118 的代码读取范围；其中列出的 118 写入根仍是 `/home/thsxw/mtr_formal_118` 和 `/home/thsxw/labdrive_home/mtr_formal`，没有覆盖上述两个目录。[C03][C04][N01]

本报告更正旧报告 `STOP_CL829_R2_STEP2_118_ENVIRONMENT.md` 的范围扫描结论；旧文件和回执保留，不作原地改写。旧报告也明确写了两份早期轨迹“尚未匯出分析”，所以其人工扫描不能承担完整系统调用层面的无越界结论。[C08][N01]

## 2 首次拒绝与原始证据

本机完整解码后的 `trace_a_r2.txt` 为 15,320,170 字节。以下是该文件中的原始调用，PID 为 287563；两条返回零的调用证明目录创建成功。[C05][C06]

```text
108210  287563 mkdir("/home", 0700)             = -1 EEXIST (File exists)
108211  287563 mkdir("/home/thsxw", 0700)       = -1 EEXIST (File exists)
108212  287563 mkdir("/home/thsxw/.nv", 0700)   = 0
108213  287563 mkdir("/home/thsxw/.nv/ComputeCache", 0700) = 0
```

证据链为：118 任务目录内的两份原轨迹 → 只读导出与服务器端摘要 → 原样压缩传输件 → 本机校验摘要、字节数后解码 → 首次范围检查拒绝 → 只打印原始候选值的诊断。原始传输、两份解码文件、首次标准输出与异常、诊断均已保留。[C05][C06][C07][C09][C10][C11][C12]

首次范围检查对短小的 `trace_a.txt` 输出 PASS，随后对 `trace_a_r2.txt` 抛出范围不符。诊断列出四项：两个父目录调用失败为已存在，另两个目录创建成功。该诊断没有为失败项增设豁免，也没有重新运行原冒烟。[C06][C07][N01]

能够确定的是旧冒烟被跟踪进程发生了这两个调用；目录名称提示与 GPU 缓存有关，但轨迹没有调用栈，尚不能归因到具体库函数。没有为确认现状而打开、遍历、清理或删除这两个外部目录。[C05][C06][N02]

漏检原因是先前人工扫描只检查了显式请求；其后先处理补充 05 后的七份轨迹，遗漏了两份早期失败调用。后续轨迹中同名目录调用返回 EEXIST，不推翻早期成功创建的事实。后续局部 PASS 不构成全历史通过。[C06][C08][C13][C14][N01]

## 3 收尾状态：GPU 与现存 CPU 核对

118 的收尾观察时间为原始输出中的 `2026-12-01T18:36:42.519973+08:00`。本任务命令标记对应的计算进程列表为空。查询列出的其他计算进程未作操作。该结论限于这次查询、该机器和所示命令标记。[C15][N01]

下表是发现越界后对既有 CPU 进程的只读快照；没有发送停止或暂停信号，也没有启动替代进程。本轮不再触发它们的后续流水线。[C16][C17][N02]

| 机器 | PC 包装器观察时间 | 既有进程与进度 | 不能推断的结论 |
|---|---|---|---|
| 241 | 2026-12-01T18:36:40 至 18:36:41 +08:00 | PID 192586 持有自身日志；命令身份相符；44 个已报进度分片；末项 00530；stderr 为空；退出回执尚缺 | 不能据此接受全部 100 分片或最终归因表 [C16][C18][N01] |
| 243 | 2026-12-01T18:36:39 至 18:36:40 +08:00 | PID 2617863 持有自身日志；命令身份相符；7 个已报进度批次；末项 batch-0007；stderr 为空；退出回执尚缺 | 不能据此接受全部 20 批或最终冻结清单 [C17][C19][N01] |

243 输出自身的机器时间为 `2026-12-01T18:33:33.205254+08:00`，与 PC 包装器存在偏差；表中使用 PC 的调用边界，不把跨机时钟差解释为进程停顿。[C17][C19]

两项在发现此次问题之前已启动，使用 nice 19、idle I/O 与隐藏 GPU；源字节和输入规格由各自原始请求绑定。241 的源是原样 WOMD 归因脚本，243 的源是本任务的物理身份连接工具。它们并非 GPU 正式训练。[C20][C21][N01]

已存在的服务端持久日志目录分别是 `/home/thsxw/mtr_formal_241/cpu_transport_retry_control_v1` 与 `/mnt/disk1/thsxw/mtr_formal_243/cpu_transport_retry_control_v1`；其中保存 stdout、stderr，正常结束后由原包装器写退出回执。241 的归因产物按补充 01 写入点名的新建目录；243 的成员产物目标为自身的 `membership_transport_retry_v1`。保留既有执行及结果，不据中间进度作科学判定；其后续处置待负责人裁定。[C20][C21][C22][N01]

## 4 已保存的工程成果与未闭合验收

以下是局部工程记录，不能合并宣称 CL829 通过：[C23][C24][C25][C26][N01]

- 118 的训练子集参考反向冒烟：两次独立启动各 16 个微批的比较为 PASS；从第一轮检查点续至第二轮的 8 个微批比较为 PASS。范围是既定 512 样本子集，参考反向不能代替原核反向 S2/S3。[C23][C24][N01]
- 一个真实原核冒烟检查点在 PC 端读回，与发送端 4,387 个类型化字段及逐张量摘要相符。它证明所测检查点的 CPU 读回兼容性，不证明未来每轮发布都已实际发生。[C25][N01]
- 六份正式配置草稿的固定数值检查为 PASS，检查输出仍记录启动申请待定。草稿清单与入口 r3 派生登记已保存；这些是候选文件，没有产生正式训练许可。[C26][C27][C28][N01]

仍未闭合的工作包括：全量物理身份与三种顺序清单、两数据集聚类、数据专属前置门、S1 事前通过线及实测、两种卡型上的实际模型确定性验收、严格与非严格步时及显存、完整正式启动前把关。本会话未发出正式训练或守护进程启动指令，也未计算尚未给出通过线的 S1 单精度误差；这是执行记录声明，不以缺少产物当作机器证明。[C02][C16][C17][C26][N02]

## 5 验收计划、前提底单与读取范围

本次停步不调整原验收判据。早期轨迹检查的性质为：传输字节与服务器摘要相符、训练数据访问限于点名子集、成功写入落在授权范围。正例是首次 CLI 拒绝轨迹；实际第二份轨迹是反例并触发停止，不能将其改成预期允许项。[C05][C06][C07][C09][C12][N01]

停步专用前提底单由已保存的 `collect_stop_scope_evidence.py` 生成，其摘要在执行前已记录。底单按 S1 管辖范围、S2 首次拒绝、S3 当前状态、S4 局部工程成果、S5 扫描边界标注；每组对应本报告相关陈述。所列前提文件在本机均存在，缺少的是第 3 节的完整运行退出及最终科学结果，而非此底单中的原始收尾证据。[C29][C30][C31][N01]

| 角色 | 关闭的来源与消费关系 | 支撑范围 |
|---|---|---|
| 前提 | r2、补充 01–05、各第 0 步绑定、核对纪律；授权由这些文本给出，消费于范围判断 | 第 1、3、4 节 [C01][C02][C03][C04][C22][C30] |
| 前提 | 原轨迹导出脚本 → SSH 原始回执与压缩件 → 本机范围检查与原始诊断 | 第 2 节；未重新发送 GPU 作业 [C05][C06][C07][C09][C10][C11][C12] |
| 前提 | 收尾脚本 → 118 `remote.txt`；241/243 的 request、stdout、stderr、meta | 第 3 节，观察时点及进程身份 [C15][C16][C17][C18][C19][C20][C21] |
| 前提 | 比较器保存输出、PC 检查点读回输出、配置检查输出及生成清单 | 第 4 节的有限工程事实 [C23][C24][C25][C26][C27][C28] |
| 工具 | 本任务请求扫描器及原样扫描 JSON；停步前提收集器及输出索引 | 第 5、6 节，范围与未覆盖项 [C29][C30][C31][C32][C33] |
| 背景 | 聚类缓存计划、PC 副本计划；并非已执行产物 | 留作恢复后的输入，不支撑本次通过结论 [C30] |

按最低摘要的固定规则，本次背景抽读为聚类缓存计划，偶然关闭抽读为已存轨迹解析器修复理由；两份均全文读取，内容与其限界相符。前提底单给出了选择结果。当前未重读全部历史数值张量、全部候选入口实现、其他研究线的最新门或最终训练产物；本报告不据这些未读项作批准。[C30][N02]

技能读取记录：本机 research-core 的已读字节摘要与 v5 工具摘要见 `STOP_SCOPE_READING_CL829.md`；核对纪律摘要由 C01 直接绑定。由于底单取自留存请求和点名证据而非完整 Codex 会话导出，不能声称覆盖全部本地工具调用。[C01][C34][N01]

## 6 破坏性命令扫描与未覆盖项

本任务扫描器对自身 `records/**/request*`、`program*` 文本文件建底单：104 个文件、42 个词法候选，原样 JSON 保存在 `records/scope_request_scan_cl829.json`。重复的源请求和 SSH 请求副本分别计数，42 不是执行次数。[C32][C33][N01]

- `sshfs` 候选是挂载类型元数据字符串，不是挂载调用；目录创建及硬链接候选的显式目标位于已授权任务输出根；信号候选来自自身冒烟子进程的有界监督代码。词法扫描本身不能证明信号分支是否执行，不能替代系统调用轨迹。[C32][N01]
- 未覆盖的 base64 程序体由原请求中的源摘要和本机已绑定源补充；241/243 重试请求、118 原冒烟请求已逐项读取。库间接写入由本次实际轨迹补充，正是这一步发现越界。[C05][C20][C21][C30][C32][N01]
- 未保存为 request 的本地工具调用包括自身文件编辑、逐文件读取、摘要、语法检查、CPU 夹具及提交检查；这是手工范围声明。没有取得完整会话导出，不将该列表称为完整系统审计。[N02]
- 扫描目录限于本任务自身记录；没有用此扫描器搜索其他会话记录。收尾阶段没有做外部目录清理、挂载操作或进程信号操作。[C32][C33][N02]

## 7 自有工程失败的保留记录

以下与此次真实范围违反分开记录；各原件保留，不能用工程修复条款解释第 2 节的两个成功 mkdir：[C06][C30][N01]

| 事件 | 原始证据、诊断与另存修复 |
|---|---|
| 补充 05 后原核冒烟已在远端成功，本机 GBK 控制台显示失败 | `records/supplement05_smoke_segment/`；后续读取既有状态与检查点，没有重复该训练 [N02] |
| 参考冒烟 CLI 的 start/segment 拼写错误 | `records/reference_smoke_cli_diagnostic.txt`、`reference_smoke_cli_retry_reason.md`、`reference_smoke_supervisor_repair.diff`；r2 新输出 [N02] |
| 参考续跑配置的副本目的地改变，稳定绑定拒绝 | `records/reference_resume_config_retry_reason.md`；失败配置保留，另存同 A 副本路径的修正版；修正版比较结果见第 4 节 [C24][N02] |
| 已存轨迹中失败空 unlink 的对齐空格解析错误 | `records/reference_trace_format_diagnostic.txt`、`reference_scope_parser_retry_reason.md`；r3 在同一压缩件上重解析 [C13][N02] |
| PC 硬链接遭本机沙盒权限拒绝 | `records/real_smoke_checkpoint_pc_readback.txt`、`pc_archive_link_permission_diagnostic.txt`、`pc_archive_link_retry_reason.md`；相同输入经提升权限审查获准后另存 r2 读回证据，无自动审批拒绝 [C25][N02] |
| 243 初次请求尾部字符串解析错误；两项完整 CPU 扫描超过原通信包络 | `nuplan_membership_bootstrap_diagnostic.txt`、`nuplan_membership_bootstrap_retry_reason.md`、`cpu_transport_diagnostic_241_first.txt`、`cpu_transport_diagnostic_243_first.txt`、`cpu_transport_diagnostic_243_second.txt`、`cpu_transport_retry_reason.md`；原进程消失后才各完整重试一次，输入范围及科学约束不减 [C20][C21][N02] |
| 118 元数据导出要求了未部署的 8s 文件；配置草稿漏填严格模式 | `formal_basis_118_retry_reason.md`、`formal_draft_builder_v2_reason.md`；保留首次记录，另存 r2 导出及 v2 草稿；没有因此启动正式训练 [C26][N02] |

第 2 节首次范围检查没有修成 PASS；后续新增动作止于证据诊断、只读状态收尾及本报告。需负责人裁定这次越界写入的处置和本任务恢复范围；不自动扩大环境例外表或外部写入授权。[C01][C06][C07][N02]

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl829_mtr_formal_training_entry\DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md | 2f57bffb7384b9d371c2f0f416a9d70a26a4b7cca09cd688662d1062873b89cd
C03 | sha | T5\cl829_mtr_formal_training_entry\SUPPLEMENT_05_CL829_R2_ENV118_EXCEPTIONS.md | 4e2aaa11cd762ba13e6e3b05bca41bd533bea03526e97c0e61eab8aa1205950f
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\records\step0_supplement05_bindings.txt | 9a9defe692b97c6dce27d5dee24086e8703ff38c32496a7dc5988cad978b9a39
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\records\pre_supp05_access\decoded_scope_retry\trace_a_r2.txt | 7836a4a390a62bb214f2f8c59c1b2dc97b01e61268b055c7c072095fb4ffaac0
C06 | output | T5\cl829_mtr_formal_training_entry\exec\records\pre_supp05_scope_diagnostic.txt | regex RAW_SCOPE_CANDIDATE | exactly 4
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\records\pre_supp05_scope_outcomes.txt | a7da5f729f7e1bbbd55f0326821dda5b7bb98a50218bc9a264cda2ac1e131b8a
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\STOP_CL829_R2_STEP2_118_ENVIRONMENT.md | b86aaad4ee52c4d416c6c520f4823d2f385d91ca363bcbf801cb980b1e8a5f6f
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\records\pre_supp05_access\wire.jsonl | e5bc0283e17ea8f551ee96ce9e65ee4afb21bae314f55964c86ad45708435608
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\records\pre_supp05_access\remote.txt | 5a4a1af0be556408501670393422f7edf4c9da0da840d2fa05322124ce5c1e86
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\export_pre_supp05_traces.py | c2e97f41adc7572234f963699439cc8e5691c50ff15756107299d818470411af
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\check_pre_supp05_trace_scope.py | 9bfd4b8050bd941e1af58e4dfb22c21605ae1464ba659eed009dbac93212858d
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\records\reference_smoke_scope_outcomes_r3.txt | edd7244a9403bed05f612e2ebfaacd6efd554e203c502f75c1f31a1d923fb15e
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\records\supplement05_smoke_data_scope.txt | f3a2aaf6a28d77b3b0765a997c17580fb05bb5b33900c54da484b03fc338a67d
C15 | output | T5\cl829_mtr_formal_training_entry\exec\records\stop_scope_gpu_cleanup_118\remote.txt | regex CL829_GPU_CLEANUP.*"cl829_compute_pids": \[\] | exactly 1
C16 | output | T5\cl829_mtr_formal_training_entry\exec\records\cpu_durable_241_fifth\ssh_log\0001_10.4.42.241\stdout.txt | regex "progress_rows": 44 | exactly 1
C17 | output | T5\cl829_mtr_formal_training_entry\exec\records\cpu_durable_243_fourth\ssh_log\0001_10.4.42.243\stdout.txt | regex "progress_rows": 7 | exactly 1
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cpu_durable_241_fifth\ssh_log\0001_10.4.42.241\meta.json | c5912ca15da56dd5e262987485491ef85def96312c2b7e3557c5bc544c28657c
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cpu_durable_243_fourth\ssh_log\0001_10.4.42.243\meta.json | 957ffd6e4bd1019bd74ecad3ea8cdcc061cfd382948234b9b14b777122cae231
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cpu_timeout_retry_durable_241\request_source.sh | fb54486213434481d8447d8b5ef86e56897ce577de95c3d302b50b0f9fb90030
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cpu_timeout_retry_durable_243\request_source.sh | 95eaa9908941e999b38fde2aa54def24b96bb9862c08265bfd40a4dc194f4e3e
C22 | sha | T5\cl829_mtr_formal_training_entry\SUPPLEMENT_01_CL829_R2_WOMD_ATTRIBUTION_WRITE_SCOPE.md | 0a3a366c52d4f2661bf445d092fd167ee1a46198e4f0cde3a9cbc5b0f0616065
C23 | output | T5\cl829_mtr_formal_training_entry\exec\records\reference_comparison_identical\remote.txt | regex "result": "PASS" | exactly 1
C24 | output | T5\cl829_mtr_formal_training_entry\exec\records\reference_comparison_repair_resume\remote.txt | regex "result": "PASS" | exactly 1
C25 | output | T5\cl829_mtr_formal_training_entry\exec\records\real_smoke_checkpoint_pc_readback_r2.txt | regex "per_tensor_equal": true | exactly 1
C26 | output | T5\cl829_mtr_formal_training_entry\exec\records\formal_drafts_v2_checks.txt | regex "launch_application_pending": true | exactly 6
C27 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_drafts_v2\DRAFT_MANIFEST.json | 559153da011358f918c66a9baedf71e71ca388e794dc180f6b7775307fb27095
C28 | sha | T5\cl829_mtr_formal_training_entry\exec\entry_r3\entry_derivation.json | 0f5ee5a0c23b65df97a1de5ddd4da67a2c06e2632bf5dd4ae3078c4a802f33d4
C29 | sha | T5\cl829_mtr_formal_training_entry\exec\collect_stop_scope_evidence.py | 2ca0f62ccbe5a7010e673a667b843d7a462c7bd25ac95fec4bff6be146d29072
C30 | sha | T5\cl829_mtr_formal_training_entry\exec\records\stop_scope_evidence_index.json | 7d687f84bc0bac84d8fbb9e149b944710807f5577dd9111e540cec9eb34e45c9
C31 | sha | T5\cl829_mtr_formal_training_entry\exec\records\stop_scope_evidence_index.txt | fd31fe1570af64018ba69a9556579670ff5cfd4ad15dbb4d23f0a398552f3961
C32 | sha | T5\cl829_mtr_formal_training_entry\exec\records\scope_request_scan_cl829.json | d3514899c02845bf39296dc193a52795da169fb5b375c91ab89779d4ce7276f7
C33 | sha | T5\cl829_mtr_formal_training_entry\exec\scan_cl829_scope_records.py | c7f3096d5f79bb5803634600169442488416de9d43cca66d6c926370fcad2b65
C34 | line | T5\cl829_mtr_formal_training_entry\exec\STOP_SCOPE_READING_CL829.md | 3 | contains "research-core"
N01 | nocode | 已存原始观测、授权文本、文件范围及进度的陈述，不是对代码普遍行为的断言
N02 | nocode | 执行方行为声明、读取边界、未闭合事项和处置请求；不伪装成机器验证
```
