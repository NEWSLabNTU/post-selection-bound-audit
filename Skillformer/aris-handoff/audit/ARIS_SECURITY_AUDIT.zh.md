# ARIS 定向静态安全与执行可靠性审计

日期：2026-10-26。对象：[wanshuiyin/Auto-claude-code-research-in-sleep](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/tree/18bceb3c71c638bef58096274e1c9a6d323dbc0a)，固定 commit `18bceb3c71c638bef58096274e1c9a6d323dbc0a`（2026-10-24 提交）。

结论：**可作为本项目的实现/审阅工作流候选；当前版本不能直接承担无监督的生产实验队列验收。** 最明确的阻断是队列把失败停滞视作阶段完成，以及凭输出文件存在结束任务。下列建议来自实际文件，不是对项目作者恶意的指控。

## 范围和方法

通过 GitHub 只读接口获取固定提交的 25 份相关文本，保存在 `source-text/`，索引见 [ARIS_SOURCE_INDEX.json](ARIS_SOURCE_INDEX.json)。副本加 `.txt`，没有安装成 skill，没有执行上游代码，没有访问其外部 API/云 GPU/通知端点。

主审路径为 Codex plugin → Codex experiment-bridge → run/monitor → experiment-queue；完整阅读关键 bridge/run/monitor、queue manager/build manifest 及合同模板；安装器、更新器、pipeline/review/state/watchdog 与 mainline 版本作相关段落和危险操作检索。不是全仓逐行审计、动态沙箱测试、依赖供应链审计或“无恶意代码”认证。可选 MCP server、ARIS-monitor UI、全部 provider integrations 未覆盖。

所有定位使用固定提交，可在本地同路径 `.txt` 副本复核行号。严重性针对本 SkillFormer 工作流。

## F01 — 高：stuck 失败会释放后续阶段

[queue_manager.py L208–212](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/blob/18bceb3c71c638bef58096274e1c9a6d323dbc0a/skills/experiment-queue/scripts/queue_manager.py#L208) 的 `phase_complete` 接受所有 job 为 completed **或 stuck**；L343–352 把非 OOM 失败或达到重试上限的失败归为 stuck；L382–385 随即把阶段标 completed，而 L194–204 只检查依赖阶段的 completed。

静态可推导的触发：某阶段唯一必需 codec/训练任务失败→stuck→phase completed→依赖阶段可运行。最后 L393–429 也把包含 stuck 的队列打印为 All jobs done。这里的终止语义不能代替成功依赖。

本项目要求：MUST_RUN 上游必须全部验证成功；任何失败阻止相应依赖，末尾分别统计成功/失败/取消/不确定。该行为在修复或替代验证前阻断多阶段无人值守部署。

## F02 — 高：输出存在可能提前判完成并终止任务

[queue_manager.py L146–151、266–273](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/blob/18bceb3c71c638bef58096274e1c9a6d323dbc0a/skills/experiment-queue/scripts/queue_manager.py#L266) 只检查 `glob` 是否命中 expected_output，且先于进程/OOM 检查。L324–329 判 completed 后直接结束对应 screen。

若训练启动时已存在旧 checkpoint，或运行中提前写出第一个 checkpoint/JSON，调度器可能把它当最终成功并结束尚未完成的训练。没有检查本 run、退出码、文件完整性、配置身份或最终原子提交。manifest 示例本身就使用普通 checkpoint 路径，因而与本项目密切相关。

要求：唯一 run 输出目录；成功证据只在退出码 0、最终 schema/记录数/有限性与本 run/config 验证后生成；不能将普通 checkpoint 的存在用作最终完成条件。未经验证的 queue 状态不能进入 S8/S9。

## F03 — 高：默认执行范围大，AUTO_DEPLOY=false 的文档位置不足以构成硬保护

[Codex experiment-bridge L32–41](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/blob/18bceb3c71c638bef58096274e1c9a6d323dbc0a/skills/skills-codex/experiment-bridge/SKILL.md#L32) 默认为 AUTO_DEPLOY=true、并发 4；L184 起要求 sanity 调用 run-experiment，L212 起描述全量部署，AUTO_DEPLOY=false 的 checkpoint 则出现在 L239。它是供模型解释的流程文本，没有代码强制阻止此前的 sanity/部署。

当前用户后续已允许本机 mini 的小规模 pilot；这不等于放开整个 q×head×seed×codec 搜索或服务器操作。交接必须明确允许的阶段、机器、任务数和预算，且在**任何**运行入口前检查。不能靠单个 AUTO_DEPLOY=false 标签保证无执行。

## F04 — 高：现有工作区可能被整体提交推送；凭据/指标可能外发

[Codex run-experiment L61–70](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/blob/18bceb3c71c638bef58096274e1c9a6d323dbc0a/skills/skills-codex/run-experiment/SKILL.md#L61) 的 `code_sync: git` 示例包含 `git add -A && git commit ... && git push`。当前 SkillFormer 有大量既有未跟踪实验资料，这会扩大提交范围。

同文件 L116–123 示范从 AGENTS.md 取得 W&B API key 并拼接到远程命令；L177–181 及 [monitor L87–91](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/blob/18bceb3c71c638bef58096274e1c9a6d323dbc0a/skills/skills-codex/monitor-experiment/SKILL.md#L87) 依已有 Feishu 配置触发通知。这些是有配置条件的功能，不代表本次发生了外发。

本项目禁用自动 Git sync/W&B/Feishu；凭据只走运行环境的安全配置，不写合同、AGENTS 或日志。将来远程同步限定明确文件与目标。外部 reviewer 也只传所需代码/方法/脱敏证据，不能默认为数据上传许可。

## F05 — 中高：预算只是提醒，队列没有完整耗时/费用上限

[bridge L357–358](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/blob/18bceb3c71c638bef58096274e1c9a6d323dbc0a/skills/skills-codex/experiment-bridge/SKILL.md#L357) 对超预期时间和 GPU-hours 的处理是标记/警告。queue_manager 有 OOM 最大尝试数，但没有总 GPU-hours、费用上限或每 job wall-time 强制终止；运行循环可持续重试 step 错误（L421–427）。

本机空闲 GPU 允许 pilot，不表示无限占用。正式运行需实际 timeout、指定 GPU、总时限/预算与有限重试；监控不能把超时直接判成研究失败，更不能跳过依赖继续烧算力。

## F06 — 中高：自动消融与可更新合同会偏离预先承诺

[bridge L312–321](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/blob/18bceb3c71c638bef58096274e1c9a6d323dbc0a/skills/skills-codex/experiment-bridge/SKILL.md#L312) 在主结果为正时自动调用 ablation-planner 并追加计划，而 L352 又要求不自行发明计划外实验。[上游合同模板](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/blob/18bceb3c71c638bef58096274e1c9a6d323dbc0a/templates/RESEARCH_CONTRACT_TEMPLATE.md) 是随实现/训练更新的工作文档，并非不可改题的预注册。

本项目采用固定核心合同、另存结果、测试前参数登记及版本化修订。额外消融只能列建议，不能自动加入确认性结论；full pipeline 的 idea-discovery 和自动 review 修改环节不直接覆盖本研究。

## F07 — 中：项目安装仍有全局副作用与版本漂移

[install_aris_codex.sh L397–401](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/blob/18bceb3c71c638bef58096274e1c9a6d323dbc0a/tools/install_aris_codex.sh#L397) 在新装、无选择参数且 quiet/非 TTY 时选择全部 skills；L494–501 写用户全局 `~/.aris/repo`；L679 起建立指向上游目录的 symlink；L761 起更新项目 AGENTS.md。仅限“项目安装”不等于无全局写入。

安装器不直接联网下载，但 symlink 会随上游文件变化；固定本次 commit 后仍自动更新同一 checkout，会使审计失效。[smart_update_codex.sh](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/blob/18bceb3c71c638bef58096274e1c9a6d323dbc0a/tools/smart_update_codex.sh) 默认目标是全局 skill 目录；它本身不执行 git pull，只在管理安装冲突时提示这条更新路线。其默认是 dry-run，并对非相同本地副本要求手动合并，这些是已有保护。

后续安装选择明确的 Codex 项目路径、明确 skills 及解析到的依赖清单，先审查实际写入清单。固定上游版本，更新时重新核对。不要把 `--quiet` 当成仅“少输出”。

## F08 — 中：队列输入本质上是可执行 shell 配置

[queue_manager.py L104–109、238–256](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/blob/18bceb3c71c638bef58096274e1c9a6d323dbc0a/skills/experiment-queue/scripts/queue_manager.py#L238) 用 shell=True 执行；cmd 和 conda_hook 有意支持 shell，而 screen_name/job id、conda env 的部分插值没有统一 quoting。job id 还成为日志路径与 `EQ_<id>` screen 名。

这不是一个安全解析任意外来 JSON 的执行器。应当只接受由本项目产生并审查的 manifest，限制 id/路径/环境名，绑定正确 run 名称，不能让论文、日志或第三方返回内容生成直接执行的命令。不同队列同 job id 还可能碰撞 screen，唯一 run 前缀必须落实。

另见 [build_manifest.py L74–83](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/blob/18bceb3c71c638bef58096274e1c9a6d323dbc0a/skills/experiment-queue/scripts/build_manifest.py#L74)：输出白名单未带入 skill 文档支持的 conda_hook/gpu_free_threshold_mib 字段。使用 grid builder 后应核对实际 manifest，不能假定环境设置全被保留。

## F09 — 解释边界：fresh reviewer 不自动等于跨模型独立审核

Codex mirror 默认用 native fresh reviewer；[pipeline L113–126](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/blob/18bceb3c71c638bef58096274e1c9a6d323dbc0a/skills/skills-codex/research-pipeline/SKILL.md#L113) 已区分同家族 provisional 与 known-cross-family accepted，允许通过 provisional-advances 推进恢复状态。

保留其真实 reviewer 身份与等级。上游内部 accepted/provisional 均不能替代本合同 S9 的证据要求，更不代表真实会议录用。跨模型 provider 的调用范围和费用需单独明确。

## 已看到的正向控制

- Codex plugin manifest 只声明 skills 路径，所读该 manifest 未配置自动 hooks/MCP；这不代表全仓其它安装路径没有可选服务。
- 项目安装器检查常见 symlink 父目录冲突，保存 manifest，卸载会核对 symlink 目标，不简单覆盖真实路径；本审计不把所有 rm 都当作漏洞。
- bridge 要求 sanity、代码审查、对真实 labels 评分；失败要求查日志；run-experiment 要求成果持久化后才按已记录实例销毁。
- pipeline 明确 heartbeat 只观察进展，不能决定论文质量；review/state 区分执行与接受。这些规则应保留。

## 针对本线的采用决定

现在可完成合同/代码准备及用户已允许的有界本机 mini 检查。ARIS 尚未安装；本轮任何自写检查都与 ARIS 上游执行隔离。

将来启用 experiment-bridge 时，先固定来源与有效配置；禁用自动改题、自动消融、自动外发。正式 queue 前必须解决 F01/F02 并实现实际预算/超时控制。没有把本报告建议当作已经完成的补丁，也没有在上游开 issue、提交 PR 或修改源码。

