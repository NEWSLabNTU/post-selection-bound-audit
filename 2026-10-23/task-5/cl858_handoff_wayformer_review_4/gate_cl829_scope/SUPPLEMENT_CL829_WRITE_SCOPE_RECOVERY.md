# CL829 写入越界处置与受限恢复

Tier 1 - 若边界写错，会再次产生外部写入或无依据重启；以保留原失败、限定本机修复和既有作业收尾恢复。本文件不启动或恢复远端计算。
Action: read-only
写于 2026-12-01 18:57，审查会话“Wayformer 装批修订审查（4）”。收件：交出停步报告的“MTR正式训练入口执行”会话。负责人本轮要求裁定此次越界及恢复范围；这是审查方依该请求作出的范围处置，不记为负责人已签署新的环境例外。[C01][N01]

## 1 越界处置

- 停步成立。保留旧轨迹及首次范围失败，不追认 `/home/thsxw/.nv` 和其 `ComputeCache` 的历史创建，也不将它们加入白名单。补充 05 的三项元数据例外继续原样有效。[C01][C02][C03][N01]
- 两个外部目录原样留置：不打开、不列目录、不删除、不改名、不变更权限。无需为了此报告确认其内容或是否为空。本次未授权对它们进行任何操作。[N01]
- 原检查输出、入口各版、配置草稿、检查点和日志原样保留。局部工程证据继续供后续审查，不称完整验收通过，不要求因目录创建事件把全部实验重跑。[C01][N01]

## 2 现在可做的范围

1. **本机修复准备。** 在本任务 `exec` 内另存启动环境修复、差异登记、保存轨迹检查和验收计划；可以运行本机不含真实训练数据的工具测试。工程方案由执行方选择，先记脚本与计划摘要，再运行自己的检查。保留原件，不改变模型、科学配置、比较项目或通过线。[N01]
2. **既有 CPU 作业。** 停步报告列出的 241、243 原作业若仍存在，允许它们按各自已发送请求自然完成，包括原请求中既定的结果、清单和退出回执写入。不发送停止/暂停信号，不改变优先级、输入或输出，不重发这两份启动请求。已退出则只收尾；异常退出仍报告，不以本文件取得自动重启许可。[C01][C04][C05][N01]
3. **只读收尾。** 可沿原 SSH 包装器运行已绑定的 CPU 状态读取脚本（参数 241 或 243）及 118 命令标记查询脚本，读取点名任务日志、退出回执和相关进程元数据。服务器首条命令仍为 `nvidia-smi`；解释器沿用保存请求的 `-I -B` 及无字节码写入方式；输出保存到本机新记录目录。查询结束退出，不留下监控循环。[C06][C07][N01]
4. **待交后续。** 本轮不新增远端成员扫描、聚类、GPU 冒烟或验收；不触发已有 CPU 作业之后的流水线。此次只恢复修复准备与收尾，下一份材料把可独立放行的 CPU 后续与 GPU 修复验证分开列出，避免不相关工作互相等待。[N01]

## 3 GPU 恢复材料：一次交齐

下列是恢复应满足的性质，具体修复与验收方法由执行方写。当前不要求未经许可先到服务器运行修复版；先交本机差异、检查结果及目标机有界验证脚本/配置/计划，审查按实际脚本摘要另行放行验证。[N01]

| 性质 | 保护的约束 | 必须失败的情形 |
|---|---|---|
| 在最早可能产生副作用的导入/初始化前设置任务内写入位置，并覆盖实际父子进程；记录有效环境与源摘要 | 原 r2 的写范围 | 子进程回落到用户目录，或配置在相关初始化后才生效 |
| 不以外部目录已存在作为修复成功条件 | 不掩盖真实旧失败 | 相同旧行为因 EEXIST 被判成“隔离修复通过” |
| 旧失败、重试和成功片段有程序生成的完整清单；逐项记录覆盖、退出及未解析调用 | 阻断此次漏早期轨迹的机制 | 少一份轨迹、漏子进程或未解析调用却报告完整通过 |
| 对新修订单独判定写范围，保留旧失败；正常任务内写入可过，任务外成功写入会拒绝 | 不事后改 P14 含义 | 把旧的成功 mkdir 加入豁免后报告历史 PASS |
| 科学参数、样本/次序、模型/算子与数值比较保持原要求；环境/入口变化重绑摘要 | 可解释的修复范围 | 为通过隔离改精度、批大小、数据或放宽比较 |

不要为构造冷启动情形删除或改名现有外部目录。如何在授权范围内证明不依赖它，由方案给出；需要新增外部操作时先列精确路径、理由及副作用，当前仍未授权。[N01]

材料交付后停在远端验证前。正式训练、守护进程、S1 单精度误差以及数据专属准入各沿原条件，本文件不解除它们。此前补充中“从第 2 步继续”的语句，在本次停步后由本文的受限范围取代；其余已授权读范围、科学要求与首次失败保留规则不变。[C02][C03][C08][N01]

## 4 接收与访问范围

第 0 步核本文件相邻 PASS 回执及摘要；指出本裁定与已有文件/观测相矛盾之处。发生新的科学或范围违反按 A 停，不把它归入工具修复。自己的未交付草稿标注问题沿补充 04 处理。[C03][C09]

以下是本轮访问清单，和补充 03–05 的既有只读范围一起解释。远端 WRITE 行只描述既有 CPU 请求自然收尾的权限，不授予新作业或重新发送请求；118/142 本轮无新增写入许可。本机修复产物写入既有 `exec` 范围。[N01]

```access
READ | pc | T5\cl858_handoff_wayformer_review_4\gate_cl829_scope
READ | pc | T5\cl829_mtr_formal_training_entry
READ | pc | T5\cl635_skills_release_active
READ | pc | T5\cl722_mtr_trial_dispatch
READ | pc | T5\cl801_reviewer_tools_v5
READ | pc | T5\cl834_reviewer_dispatch_conflict_check
READ | pc | T5\cl836_reviewer_superseded_check
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
READ | pc | T5\cl823_118_mtr_short_test\exec\remote_io_r2.py
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec
RUN | 241 | T5\cl829_mtr_formal_training_entry\exec\read_durable_cpu_progress.py
RUN | 243 | T5\cl829_mtr_formal_training_entry\exec\read_durable_cpu_progress.py
RUN | 118 | T5\cl829_mtr_formal_training_entry\exec\read_cl829_gpu_cleanup_118.py
READ | 241 | /home/thsxw/mtr_formal_241
READ | 243 | /mnt/disk1/thsxw/mtr_formal_243
READ | 241 | /proc
READ | 243 | /proc
READ | 118 | /proc
WRITE | 241 | /home/thsxw/mtr_formal_241/cpu_transport_retry_control_v1
WRITE | 241 | /home/thsxw/cl722_supp06_20261129/training_identity_disclosure
WRITE | 243 | /mnt/disk1/thsxw/mtr_formal_243/cpu_transport_retry_control_v1
WRITE | 243 | /mnt/disk1/thsxw/mtr_formal_243/membership_transport_retry_v1
FORBID | 118 | /home/thsxw/.nv
```

进程元数据读取只限原查询脚本所需的本账户任务识别，不遍历其他进程内容。转交后先完成本机准备和既有作业收尾；本文件不是 GPU 启动令。[N01]

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\STOP_CL829_R2_STEP2_118_WRITE_SCOPE.md | 0ff49720d9654743fdf8fbd3846b1236625797ae463ece4f77614f6c7bf10392
C02 | sha | T5\cl829_mtr_formal_training_entry\SUPPLEMENT_05_CL829_R2_ENV118_EXCEPTIONS.md | 4e2aaa11cd762ba13e6e3b05bca41bd533bea03526e97c0e61eab8aa1205950f
C03 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cpu_timeout_retry_durable_241\request_source.sh | fb54486213434481d8447d8b5ef86e56897ce577de95c3d302b50b0f9fb90030
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cpu_timeout_retry_durable_243\request_source.sh | 95eaa9908941e999b38fde2aa54def24b96bb9862c08265bfd40a4dc194f4e3e
C06 | exec | T5\cl829_mtr_formal_training_entry\exec\read_durable_cpu_progress.py | fe883c75265566d304f1d1bcd7ea1f48fba146059f5620d322a1ffbd6db07540
C07 | exec | T5\cl829_mtr_formal_training_entry\exec\read_cl829_gpu_cleanup_118.py | 3a45c3269af8f4f33d628505c8eee997f3e817984377004792ccbf63ec4bb719
C08 | sha | T5\cl829_mtr_formal_training_entry\DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md | 2f57bffb7384b9d371c2f0f416a9d70a26a4b7cca09cd688662d1062873b89cd
C09 | sha | T5\cl829_mtr_formal_training_entry\SUPPLEMENT_04_CL829_R2_TRAINING_ORDER.md | 17a220d516a81a02d105bd629e55208efc0f365df48661df13ab9cce0de523ba
N01 | nocode | 本次处置与执行边界及验收性质要求，不宣称尚未完成的修复已具有这些行为
```
