# 第 0001 批残留验收：G1 / G3 申请与工具范围（草稿，待用户审阅）

状态：DRAFT_FOR_REVIEW。审查方起草。本文件不批准任何服务器操作，也不是工具。依据：
- 计划 `cl95_0001_residual_acceptance_prep\SERVER_PLAN_ACCEPT_0001_v3.md` 4182b767ca8cad17e0985a2c5fc362ae17be64c6cc6966166878a584bd297ee0（§2 审批门、§3.1 G1、§3.3、§4 G3、§5 G4）
- 例外 `cl96_g2_preflight_tool\APPROVAL_NOTE_0001_external_unknown_exception.md` bb5724233a425459d8f19bfff8545afa8646b8a088f90f43c4b67f43d91f37d9
- 补充 `cl96_g2_preflight_tool\APPROVAL_NOTE_0001_own_session_sshd_supplement.md` 2782ac95aa77342095d3ef2e839a03292fc777b75e2c113b08a409e496361edb
- G2 证据 `cl96_g2_preflight_tool\P3_REPORT_CL_v0_96_G2.md` 9df8b4cc6cc49fa49df3586226eae97966bd664c5245cbcab332fd9f5007539d、`evidence\g2\attempt_01\stdout.jsonl` be58201a43ed91e3075ade91cc25fe2f5145e92afdd53b9787677b6a3c23709a、`G2_JUDGEMENT.json` b6120124d378497d0ad2a3c071a385b5064b35c845958fa4575f1b85bed078a8
- CL94 附言 `cl94_ledger_a_entrypoint_rev\APPROVAL_NOTE_CL_v0_94.md` 58da581e…（D0 排在 G3 正常完成、证据取回之后）

## 1. 现在需要用户定的事（不定则工具不能写完）

1. **G0：确认配置候选。** 计划 §2 的 G0 尚未批准。候选 `cl95_0001_residual_acceptance_prep\SERIAL_CONFIG_C2R_v4_1_ACCEPT_0001_DRAFT.json` 629c34730bef8e2bc186ffc88a54b88fee7f13ccd1be55d2b19dfd01e8daeea2，只新增 `$.acceptance[1]`，期望树值 25a1e50d071e7ad4f3c81e647ca3f5eca0f082b21ccb257f83a98dd5708ae6a0（历史 close_held 回执中的记录值）。G2 本次观测：长读前后两次树值都等于该值、`0.h5` 完整 SHA 等于绑定值（G2_JUDGEMENT 均为 True）。确认后它仍是「候选值」，直到 G1 部署且 G3 的 `load_config` 通过。
2. **G3 启动前的四闸判据怎么写。** 计划 §3.3 原文是「`passed` 须为 true，四闸都看，不通过就不启动」。在 external 例外下，G3 runner 的启动前判据须改为：两道阶段闸为 True；`gate_realtime` / `gate_completion` / `four_gates_passed` 只允许因隔离账本读取视图未确认而为未知；部分余量检查 free − 生产账本 inflight ≥ 4,000,000,000,000 B；其余不放宽。这是对计划 §3.3 的明确替代，须由你写定，runner 才能实现。
3. **G3 启动前进程引用重读遇到本会话 sshd 不可读怎么办。** [推断] G3 的 SSH 也会有自己的 sshd 祖先进程，按 G2 同一读法很可能再次出现 `own_session_unreadable=1`；而 14:30 补充明确不自动适用于新会话、新 PID。若不预先写定，G3 runner 会在启动前停下。可选：
   - (a) 预先批准同一结构的运行时判据：唯一缺口为 `own_session_unreadable`、对象须经祖先链确认属于本次 SSH、其他缺口为 0、可读引用为空、false 为空；满足则继续，并在报告中逐项登记该 PID 与 start_ticks。
   - (b) 不预批，出现即停、报告，再逐次裁定（代价：G3 那次 SSH 可能白跑一次）。
   驱动自身在 SD 1517 的扫描对不可读进程静默放过（据 `TOOL_NOTES.md` §2 的源码对照），这一点不受此项影响。
4. **G3 等待上限。** 计划 §4.4：由 G3 批准定，先例 18,000 s；单外壳外层上限 22,200 s，等待上限可能先到。
5. **G1 与 G3 分两次 SSH（计划原样）还是合并为一次。** 审查方建议按计划分开：G1 写后核对完成、证据取回、你看过之后，再单独批准 G3。

## 2. 工具范围（一个本地准备任务，暂名 CL v0.97；仅本地，不连服务器）

**G1 部署工具（`deploy_config_g1`）：**
- 远端只做：写前核（目标不存在；`serial_config_c2r_v4_1.json` 仍为 0dc9a652…；`CODE` 清单与 0444 不变；无运行中驱动或 `h5-*` scope；`CTRL/acceptance/TOKEN` 与记录不存在）→ 排他创建 `CTRL/serial_config_c2r_v4_1_accept_0001.json`（`O_CREAT|O_EXCL`，0444，内容由 stdin 载荷带入，SHA 等于 629c3473…）→ 写后核（全 SHA、大小 109,657 B、mode，`CODE`、`OUT` 清单不变）。
- 用绑定 python 以 `-B -I` 只读跑一次路径型 `load_config`，结果登记（计划 §3.2 表中「G1 已完成时」一行）。
- 不写代码目录、裁定文件、账本；写失败只报告，不清理已写部分。

**G3 runner（`accept_residual_g3`）：**
- 启动前同一次 SSH 重读（计划 §4.1）：§3.3 输入与按 §1 第 2 项写定的判据、账本行（CLOSED_RESIDUAL、actual 10,810,093,568、task、root）、进程引用（按 §1 第 3 项写定的处置）、`CTRL/acceptance` 下无 `TOKEN` 目录与记录、已部署配置 SHA。读取规则复用 CL96 fix1 已审的远端函数（逐级 lstat、拒绝链接、四态、有界），不重新发明。
- 启动：方案 A，argv 按计划 §4.1 模板（不带 `--ruling`），`start_new_session`、stdin `/dev/null`、`close_fds`、cwd = `CTRL`，日志写 `acceptance/TOKEN/run-launcher-<ns>/`；runner 的 argv / cwd / fd 不引用 `OUT`，参数经 stdin 载荷传入。
- 等待驱动退出（上限按 §1 第 4 项），不发信号、不 kill、不清理、不重试。
- 运行后同一次 SSH 读取（计划 §4.5）：新条目 SHA / 大小 / mode、写入范围比对、实际字节合计（只登记）、`CODE` / `OUT` 清单比对、RPC `status`；取回 ACCEPTANCE 记录、最终报告、`expected_set.json`、`verification.json` 全文（有界，按实际存在），供本地按计划 §4.3 逐字段核。
- 本地判定只输出「§4.3 各字段是否相符」，不写「已验收」，G4 另批。

**共同要求：** 每个工具一个启动行、一份 stdin、两步 `--confirmed`；一次 SSH，无重试；先 `nvidia-smi`；夹具覆盖写前任一条件不符即不写、排他创建冲突、写后 SHA 不符、四闸例外判据各分支、进程引用各缺口类型、驱动 rc 非 0 / REFUSED / 异常 / 等待上限到达、§4.3 各字段不符；变异检查；交付读取清单、diff、夹具结果与最终 stdin / runner SHA 后停。

## 3. 顺序

CL v0.97 工具本地准备 → 审阅 → G1 执行批准（一次 SSH）→ G1 报告审阅 → G3 执行批准（一次 SSH）→ G3 报告与 §4.3 核对 → G4 本地登记批准 → 之后才轮到 CL94 的 D0。各步单独批准；任何一步未正常完成，先裁定后续处置。

## 4. 随执行申请披露（计划 §1，原样沿用）

控制目录没有运行中聚合硬上限；RLIMIT_FSIZE 只覆盖外壳内进程且只限单个文件；启动前空间检查只是快照；共享盘其他写入不受约束；不增加监控中止、kill 或清理权限；B-3 只作执行先例。外加本次：external 总量未证，完整磁盘闸与四闸仍为未知（例外附言第 4 点）；WRITE 的 -9 原因未定，外壳参数与 WRITE 相同，这一风险照实保留。
