# CL286 合成 N 演练：守卫日志及工具审计补证
Tier 1 - 覆盖范围误判会影响后续访问裁定；从既有原件复核，缺失项保留 UNKNOWN。[C01]
Action: none

收件为原会话 01a1f36e-a5a2-7350-bebc-94cd46eba177。CL635 active / v4。P1–P5 已签收。交一份本地补证附件给统筹独立复核。远端请求、GPU、重跑和正式访问预算均为零。执行旧文件中的命令不属于本派发。[C01][C02][C03]

## 第一步与读取边界
核验前只读消息点名的四件。核验后以 T5 = D:/Codex/2026-10-23/task-5 为根，按 C01–C10 逐件定位。原始材料限于 C02 所列的本次合成 N 运行和本地记录：从 C05、C07 以及已绑定的 driver、守卫与记录生成代码追踪具体的准备回执、重定向、取回清单、两代运行记录；只打开有来源指针且与两项问题直接相关的文件。工具审计从 C06 的 source 精确路径开始，可经同一线程 id 的本地元数据指针或分页线程接口定位续段，只提取工具事件及关联的状态元数据。禁止从项目根、会话库、日志总目录递归列名或检索；不读取聊天正文、保护文件、真实 H5、正式访问日志、真值和封存判断。脚本间接读取也守此界。来源不明只记缺口。先核原计划与本派发是否冲突，再开展独立项。[C02][C04][C05][C06][C07][C10]

## 一、P6 按原守卫范围判定
按准备阶段、第一代、续接与第二代，列出有关进程/入口、守卫安装点与生效时段、stdout/stderr 的写入与重定向、对应远端原日志和本地副本。每行列证据路径、字段/行或时间、长度/摘要以及有无截断、轮换、缺段。优先回答准备 stderr、运行 run.log、runner.stderr.txt 和 stderr.txt 各覆盖什么。逐项核 P14_DENIED 或等效拒绝事件及其对象，区分尝试、守卫拒绝和实际打开；拒绝事件须解释，不能当成成功打开。原生自报零次应注明字段来源。[C03][C04][C05][C08][C09]

建议判决须附理由：已证明原计划范围的守卫生效、记录覆盖和观察结果支持性质，方可建议 PASS；有直接相反证据则列明事实并建议 FAIL；缺任一关键覆盖则 UNKNOWN，列缺失的具体阶段、进程或日志。空文件、无关键词、桌面 rc 0 或原生 passed 单独都不能闭合覆盖。不新增系统级跟踪要求。[C01][C04][C08][C09]

## 二、工具历史范围与动作审计
给出同一会话已覆盖分片、起止时间/条目、来源、连续性依据和未知区间。以前次扫描为起点，检查嵌套 functions.exec、脚本调用、批量命令和可识别的间接作用；将调用 id 与现有返回状态或原回执关联。对涉及读取边界、破坏性动作、VPN/SSH、恢复驱动或重试的候选逐项列“文本提及 / 实际调用 / 已拒绝未执行 / 执行结果未知”、对应裁定、对象范围、结果证据及影响。已有通过项引用原件；无法透过脚本或缺少返回时保留未知。工具审计覆盖与 P6 分别下结论。可引用调用号、行号与必要摘要，不复制可能含保护内容的正文或原始载荷。[C01][C02][C06][C10]

## 缺证处置和交付
本地证据穷尽即交。有依据可指认远端缺件时，写明确切已知位置、对应阶段、可解决的问题和以后定点只读的条件，交统筹另裁；位置未知就标未知。即使 SSH 已恢复，本任务仍以本地材料收尾。出现保护边界或证据矛盾按 v4 保存定位、停止受影响步骤，完成可独立的部分。严禁以重新启动、resume、模拟故障、重跑 N 或正式真值访问补证。[C01][C02][C10]

在 T5/cl286_noise_controls_execution/N_FINAL_REPORT_20261125/ 下新增 ADDENDUM_P6_TOOL_AUDIT.md、相邻 CLAIMS 回执及 SHA256SUMS_P6_TOOL_AUDIT.txt。若目标已存在，新增版本并保留旧件。附件包括结论、上述两张证据表、未核项、工程偏离及其影响、前提/生成来源和读取范围；新写的本地核对脚本与输出如支撑判断，一并列路径与摘要。文件末附 claims，使用 C11 校验；清单覆盖定稿、回执和新证据，不自引。回传附件/清单的绝对路径与 SHA-256、回执末行、P6 建议、审计覆盖情况和剩余缺口。证据项为 UNKNOWN 时如实交付；文档门禁拒绝则依 v4 保留原始回执并报告。交后停止，正式真值访问仍待独立裁定。[C01][C02][C10][C11]

```claims
C01 | sha | GATE_CL286_N_FINAL_R1_CONDITIONAL.md | 689373874a2da66ca888a8219455d5e84316297813cef87f99ed4e3ef6c4f2c2
C02 | sha | DISPATCH_CL286_N_FINAL_REPORT_20261125.md | 3d439f7c5cc00e9f4b579d80bdbb4e273c04cd3e861865918e207717204e301f
C03 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/REPORT_CL286_N_FINAL_r1.md | 7e1d94671ad74f305cf1784f30489f7fc9578c2e6a722d5e9d06a5424bf7deb3
C04 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/ACCEPTANCE_PLAN.json | 743fbb092a0714915519b7412b175bcd1b3eb9707d2715d58105aa35d3f90b4a
C05 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/FETCH_INDEX.json | 13b2e8d4b191916176800abbbc7ee51472b807a825794f95bd9d93938dbe9ad3
C06 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/SESSION_TOOL_SCAN.json | feac62f50c08c6cadf0e9e5237ee6738a7460857ca748f9dc4534b1c2c512625
C07 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/PREMISES.json | 13c1388a8433ea072cec7978b02c825cd0d0bee270f9fa25aa0370bff383daff
C08 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/records/p14_common.py.numbered.txt | adf9bb1dfc450a92c69f916193e003beb4eec80a3060b58dc07a4f2c638e5ad9
C09 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/NATIVE_RESULT.json | eefe0dab0817918c0344048fe357dda423ed3e5c392d7a5a4722a49eb1f49ea4
C10 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C11 | sha | cl637_reviewer_tools_v4/commit_gate.py | 0a15c9ddda3055962f1b7ccd6771c8f0f96061fa189d3b576ec188ebd8c2b0b6
```
