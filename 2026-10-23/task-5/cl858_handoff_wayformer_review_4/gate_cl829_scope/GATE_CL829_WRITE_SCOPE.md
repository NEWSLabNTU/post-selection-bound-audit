# CL829 补充 05 后越界写入：停步成立，分范围恢复

Tier 1 - 错误处置会追认未经授权的远端写入，或无故废弃可保留的工程证据；以原始轨迹、原授权和分范围处置恢复，不签发训练许可。
Action: none
写于 2026-12-01 18:57，审查会话“Wayformer 装批修订审查（4）”。依据当前 research-core、CL635 核对纪律 v4、提交检查 v5。[C01][C02]

## 决定

接受此次停步及对旧范围结论的更正。两个成功目录创建属于真实 A.4 越界；补充 05 的环境元数据例外不能覆盖它。保留首次拒绝，禁止把该轨迹改判 PASS。外部目录原样留置，不删除、移动、遍历或追认其后续写权限。[C01][C03][C04][C05][N01]

恢复本机工程准备和点名的只读收尾；既有 CPU 作业可按原请求自然完成，但不发信号、不重启、不接后续作业。GPU 冒烟、GPU 验收、新增远端计算及正式训练暂不恢复。具体执行边界由相邻补充给出。本次不改变研究判据、训练成员、顺序、精度或环境例外表。[N01]

## 逐项核对

| 交付事项 | 原始来源与核对方法 | 结论 |
|---|---|---|
| 来件身份、相邻回执 | 停步报告；审查脚本核摘要及回执结尾 | 摘要与用户来件一致，回执 PASS。[C03][C05][C06] |
| 前提绑定 | 底单的文件逐一重算字节数与摘要 | 42 项无差异；这只证明身份相符，不替代内容判断。[C05][C07] |
| 越界事实 | 原压缩传输件重新解码，与已存轨迹逐字节对照；逐行提取目标目录调用 | 旧轨迹中两个 mkdir 返回 0。两次父目录 EEXIST 不算成功创建；已存证据足以裁定越界，无需打开远端目录。[C05][C08] |
| 原授权 | r2 与补充 01–05 全文 | 118 写根未含 `.nv`；补充 05 只列三项模块元数据例外。不能追溯合法化此次写入。[C04][C09][C10][C11][C12][C13] |
| 漏检与后续局部 PASS | 旧环境报告、首次拒绝、后续轨迹检查输出、范围解析器全文 | 旧报告明确尚未导出早期轨迹。后续 EEXIST 的空成功列表不能覆盖早期成功创建；按既有目录状态通过也不能证明下次冷启动安全。[C14][C15][C16][N01] |
| 118 收尾 | 收尾脚本、保存的远端输出 | 支持所列时间、所用命令标记下的本任务计算进程为空；不是本次新查询，也不证明所有历史时刻无进程。[C17][C18] |
| 241/243 既有 CPU 核对 | 保存 stdout、meta、两份原请求；241 内嵌程序解码比对；243 的成员工具与次序工具全文 | 18:36 PC 快照分别 44/100、7/20，退出回执缺失。两请求末段写自己的结果/回执，不串接聚类或训练；保留同一作业自然收尾，不授予重新发送请求的权限。[C05][C19][C20][C21][C22][N01] |
| 工程成果 | 两份比较输出、检查点读回输出、配置检查输出及两个生成清单 | 保存输出确有两次启动/续段 PASS、检查点兼容与配置固定字段 PASS；保留为对应修订的局部证据。本次没有重跑数值比较，不接受其作为完整 S1–S3、P1–P14 或正式启动证明。[C23][N01] |
| 工程错误清单 | 报告第 7 节、请求扫描原样候选、范围解析修正理由 | 区分本机工具修正与远端越界。命令词法扫描不能看到库间接写入，也不等于完整会话或系统审计；保留首错及所有修订。[C03][C24][N01] |
| 未闭合事项 | 报告、六份配置清单的 pending 字段 | 保留待办，不从无产物推断未执行。S1 通过线及正式启动均未因本记录获得许可。[C03][C23][N01] |

## 处置理由、风险及发现机制

1. 此次有证据的损害是未经授权创建外部目录。不能据目录名断言具体库函数，也不能推出训练结果已污染或外部目录为空。无需为了这次裁定清理它们；清理将引入新的外部状态操作。[C05][N01]
2. 不采纳“增加 `.nv` 白名单后直接继续”：这会把历史失败改成允许项，并保留对用户级外部缓存的依赖。修复应保持原写根，具体实现交执行方，修改后的运行环境须重新绑定。[C04][C09][N01]
3. 原冒烟监督器设了若干临时/缓存目录，却在已有保存轨迹里仍产生越界；当前只能确认隔离不完整，不能凭环境变量名称宣布修复。静态访问清单与事后轨迹都不是执行时写入约束。[C25][C05][N01]
4. 发现规则失败在“只扫显式请求”和“后续片段覆盖早期失败”。恢复材料要用程序生成轨迹清单，把首次失败、重试、成功片段及其父子进程对应起来；漏一份或结果未解析即不得声称覆盖完成。旧失败继续作为负例；修复后的新运行另算。[N01]
5. 下次 GPU 许可需绑定具体修订脚本、配置及事前验收计划。性质包括：启动前设置并继承写范围约束；数据和科学配置不变；不能因外部目录已存在而误过；从启动到退出的轨迹闭合。先交本机修复与验证方案，再审查有界的目标机验证，不要求先进行未经许可的 GPU 实测来取得许可。[N01]

## 阅读角色与限制

全文：报告、授权 r2 与补充 01–05、核对纪律、旧环境报告、前提底单、范围检查/诊断/导出器、CPU 两份请求与实际调用的成员/次序/归因源码、收尾查询脚本、局部结果输出、配置与派生清单。二进制传输与长轨迹由保存的审查脚本完整解码校验并扫描目标调用，未将机器扫描说成人工逐行通读。[C05][C06][C07][N01]

背景抽读：底单按最低摘要选出的聚类缓存计划；偶然关闭抽读：底单按最低摘要选出的范围解析修正理由，均全文。其余背景按角色关闭。当前会话此前无自有 incidental closure 可抽；本次审查脚本与完整输出均已读。[C07][N01]

未作：全部历史张量的数值重验、候选入口完整验收、服务器新查询、外部目录检查、任何受保护数据读取。它们不由本次停步裁定获得通过。已有服务器状态一律是执行方报告，本次只核保存证据，未核当前现场。[N01]

技能来源：已实际重读 `C:/Users/12254/.codex/skills/research-core/SKILL.md`，实测 SHA 见本机读取记录。路由技能未独立安装；使用 CL623 包内全文与 CL632 发布修改作为流程参考，并由当前 research-core、核对纪律和 ENVIRONMENT 的 v5 更新优先，不声称取得云端现行技能。账本已读与本线相关的当日条目，研究日志已读末尾。[N01]

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl801_reviewer_tools_v5\commit_gate.py | 755a908666bc260db8b5b671214490df46deae168bb4dd71fc0b791985360489
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\STOP_CL829_R2_STEP2_118_WRITE_SCOPE.md | 0ff49720d9654743fdf8fbd3846b1236625797ae463ece4f77614f6c7bf10392
C04 | sha | T5\cl829_mtr_formal_training_entry\SUPPLEMENT_05_CL829_R2_ENV118_EXCEPTIONS.md | 4e2aaa11cd762ba13e6e3b05bca41bd533bea03526e97c0e61eab8aa1205950f
C05 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_scope\audit.stdout.txt | 48af782add576eb6e9149f71df1b10abf0ce9b2754cf67930a712184d8036fd2
C06 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_scope\audit_scope.py | e52743d8a6071412e6135db8bcaf2500038ce34534c2d9716110d14bcb9ac13d
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\records\stop_scope_evidence_index.json | 7d687f84bc0bac84d8fbb9e149b944710807f5577dd9111e540cec9eb34e45c9
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\records\pre_supp05_access\decoded_scope_retry\trace_a_r2.txt | 7836a4a390a62bb214f2f8c59c1b2dc97b01e61268b055c7c072095fb4ffaac0
C09 | sha | T5\cl829_mtr_formal_training_entry\DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md | 2f57bffb7384b9d371c2f0f416a9d70a26a4b7cca09cd688662d1062873b89cd
C10 | sha | T5\cl829_mtr_formal_training_entry\SUPPLEMENT_01_CL829_R2_WOMD_ATTRIBUTION_WRITE_SCOPE.md | 0a3a366c52d4f2661bf445d092fd167ee1a46198e4f0cde3a9cbc5b0f0616065
C11 | sha | T5\cl829_mtr_formal_training_entry\SUPPLEMENT_02_CL829_R2_READ_SCOPE.md | 67b7c36e64bc25c21e40b2ab0748f67e080a1d8840a49f144b41716657a7075e
C12 | sha | T5\cl829_mtr_formal_training_entry\SUPPLEMENT_03_CL829_R2_ACCESS_BLOCK.md | d8e8a1eab5e83bdca27d45f40bda7ea44404a586b1cc06d3d1468727b91eeaa4
C13 | sha | T5\cl829_mtr_formal_training_entry\SUPPLEMENT_04_CL829_R2_TRAINING_ORDER.md | 17a220d516a81a02d105bd629e55208efc0f365df48661df13ab9cce0de523ba
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\STOP_CL829_R2_STEP2_118_ENVIRONMENT.md | b86aaad4ee52c4d416c6c520f4823d2f385d91ca363bcbf801cb980b1e8a5f6f
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\records\reference_smoke_scope_outcomes_r3.txt | edd7244a9403bed05f612e2ebfaacd6efd554e203c502f75c1f31a1d923fb15e
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\check_pre_supp05_trace_scope.py | 9bfd4b8050bd941e1af58e4dfb22c21605ae1464ba659eed009dbac93212858d
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\read_cl829_gpu_cleanup_118.py | 3a45c3269af8f4f33d628505c8eee997f3e817984377004792ccbf63ec4bb719
C18 | output | T5\cl829_mtr_formal_training_entry\exec\records\stop_scope_gpu_cleanup_118\remote.txt | regex "cl829_compute_pids": \[\] | exactly 1
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cpu_timeout_retry_durable_241\request_source.sh | fb54486213434481d8447d8b5ef86e56897ce577de95c3d302b50b0f9fb90030
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cpu_timeout_retry_durable_243\request_source.sh | 95eaa9908941e999b38fde2aa54def24b96bb9862c08265bfd40a4dc194f4e3e
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\build_membership.py | 05d7e7953f67e68d28e993f950fee272f5bfe1ddf2a839c69e827a45ef3ca665
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\reference_order.py | 6f9af198d47e779c835e5c9d24c0423ee4685836a9168d049e9d68c6c51f8eee
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_drafts_v2\DRAFT_MANIFEST.json | 559153da011358f918c66a9baedf71e71ca388e794dc180f6b7775307fb27095
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\records\scope_request_scan_cl829.json | d3514899c02845bf39296dc193a52795da169fb5b375c91ab89779d4ce7276f7
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\records\smoke_118_segment-a-r2\request.py | 7362aa7a4213108cb3376fc8bd2798c7446e9c48beb003cf3a22608e48580cc9
N01 | nocode | 本次处置、证据限界及待交性质，不宣称未验证的代码行为或现行服务器状态
```
