# SkillFormer × ResearchStudio → ARIS 交接包

日期：2026-10-26。状态：**研究核心已冻结；执行参数尚待测试前登记；本机 mini 初始运行检查通过，正式 S1–S9 尚未开始。**

先读 [实验合同](idea-stage/docs/research_contract.md)，再读 [执行计划](refine-logs/EXPERIMENT_PLAN.md)。合同限定研究问题与结论边界；计划把 ResearchStudio 的 S1–S9 转成具有依赖和验收产物的任务。

本包另包含 [ARIS 静态安全审计](audit/ARIS_SECURITY_AUDIT.zh.md)、[本地工程核对](audit/LOCAL_PROJECT_INVENTORY.zh.md)、[待登记参数](config/preregistration.json) 和 [执行范围](config/execution_policy.json)。两个 JSON 是本项目的交接记录，**不是 ARIS 已实现的权限开关或参数格式**。

## 已确认的工程位置

- 用户给定外层目录：`\\wsl.localhost\Ubuntu-22.04\home\thsxw\real-Skillformer-master`
- 实际 Git 工程：`/home/thsxw/real-Skillformer-master/real-Skillformer-master`，发行版 `Ubuntu-22.04`。
- Windows 对应路径：`\\wsl.localhost\Ubuntu-22.04\home\thsxw\real-Skillformer-master\real-Skillformer-master`
- Git HEAD：`f963a8d0d3bbb6aedde789d05acf1799cce59702`；工作区有现存修改。HEAD 相同不代表实际源码与 ResearchStudio 的公共快照相同。
- 本交接包：`D:\Codex\Skillformer\aris-handoff`，WSL 下为 `/mnt/d/Codex/Skillformer/aris-handoff`。

已确认 mini 数据、地图、VAE 和若干 scene checkpoints 存在；旧权重的数据来源仍未形成符合本协议的证明。mini 的 64 个 DB 片段、52 个父日志已经由本次 smoke 的只读数据库元数据扫描核实，正式四角色划分仍未完成。

用户补充实验室 RTX 5090 服务器和完整 nuPlan 可用。路线为本机 mini 先验证工程，再按需要从完整数据选取足量独立日志；不默认全量训练。初始检查结果见 [mini pilot 记录](pilot/README.zh.md)。

## 如何交给执行者

初始授权是合同整理和只读审计；用户随后允许本机 GPU 上的 mini 小规模 pilot。当前 pilot 限于有时限的环境、缓存身份与 codec 运行检查，结果另存 `pilot/`。未来开始完整实验实现时，将下列提示与本目录一起交给执行者；执行工程应使用独立目录，保留现有工作区及历史实验。

```text
读取 aris-handoff/idea-stage/docs/research_contract.md、
aris-handoff/refine-logs/EXPERIMENT_PLAN.md、
aris-handoff/audit/LOCAL_PROJECT_INVENTORY.zh.md、
aris-handoff/audit/ARIS_SECURITY_AUDIT.zh.md、
aris-handoff/config/execution_policy.json 和 preregistration.json。

研究题目已经确定。从 experiment-bridge 的“已有计划”入口接入。
使用已核对的本地 SkillFormer 工程，不重新 clone 默认分支来替代本地修改。
核心合同优先于 ARIS 的自动改题、自动消融、结果驱动修订和写作默认行为。
先检查本次实际授权，再推进相应阶段；AUTO_DEPLOY=false 本身不保证禁止 sanity 运行。
只在已有授权范围内实现和修复；所有训练、推理和队列启动都须符合登记的阶段与预算。
先完成 P0 的来源/协议核验及测试前参数登记，正式 B 结果在全部相关选择冻结后才能读取。
有失败时保存错误与失败产物；stuck、文件存在、AI reviewer 高分都不是阶段科学验收。
任何改变假设、主指标、数据角色或必要对照的建议只写 AMENDMENT_REQUEST.md，
不得自行改写本合同，也不得自动执行该变更。负结果照常交付。
```

`bootstrap/AGENTS.md.template` 面向 Codex，`bootstrap/CLAUDE.md.template` 面向 Claude Code。它们保留为交接模板；当前项目根目录另有实际生效的 `AGENTS.md`，ARIS 已按固定提交安装到项目本地。

## 本次交付与核验

- ResearchStudio 原目录 27 个校验条目全部与其 `SHA256SUMS` 一致。
- ARIS 审计固定到 `18bceb3c71c638bef58096274e1c9a6d323dbc0a`；相关源码保存为 `.txt` 审计文本，未执行。
- 合同保留三个观测条件、三个 native head、六种条件动作、两类投影、日志聚类不确定性，以及原始证伪条件；S9 分开判定经验反转与机制解释。
- SkillFormer 源码、权重、数据及 ResearchStudio 原材料保持原状。ARIS 已项目本地安装，并对 queue 做了未推送的本地加固与工程自检；生产队列和正式训练仍关闭。获准的 mini 检查记录与正式 S1–S9 结果区分保存。
- queue 加固证据见 [ARIS queue 项目本地加固记录](audit/ARIS_QUEUE_HARDENING_20261026.md)；它关闭原审计的 F01/F02，但不解除协议、数据、预算和正式测试门禁。

在 PowerShell 中执行 `./tools/Verify-Handoff.ps1` 可检查本包封存清单。该检查只能发现字节变化，不是对代理的访问控制；拥有写权限的执行者仍能改文件。因此合同同时要求版本留痕，正式实验还需要执行层的数据/预算限制。

