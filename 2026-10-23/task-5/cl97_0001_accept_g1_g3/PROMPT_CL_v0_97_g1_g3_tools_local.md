# 执行任务 CL v0.97：第 0001 批残留验收 G1 部署工具与 G3 runner——本地准备（仅本地）

启动粘贴行：「批准 CL v0.97：0001 残留验收 G1／G3 工具本地准备」。依据优先级：`APPROVAL_NOTE_CL_v0_97.md`（76a7d1bec91884aad29a468d93e79d0c71b1db82e26134e292476c9f6e3408c5）> 本提示 > 下列其余依据。**全程不连接服务器、不登记 SSH 尝试、不部署、不调用验收。**

## 0. 依据（先核完整 SHA，不符即停）

- `cl97_0001_accept_g1_g3\G1_G3_REQUEST_AND_TOOL_SCOPE_DRAFT.md` 80f9dc90d5e8ae6d045dc84d6382439f37b68c41811206e2f3724e7b1323d6ec
- `cl95_0001_residual_acceptance_prep\SERVER_PLAN_ACCEPT_0001_v3.md` 4182b767ca8cad17e0985a2c5fc362ae17be64c6cc6966166878a584bd297ee0（§1 写入披露、§3.1 G1、§3.3、§4 G3；§3.3 的启动判定由附言第 2 点替代）
- 已采纳配置 `cl95_0001_residual_acceptance_prep\SERIAL_CONFIG_C2R_v4_1_ACCEPT_0001_DRAFT.json` 629c34730bef8e2bc186ffc88a54b88fee7f13ccd1be55d2b19dfd01e8daeea2（109,657 B）；服务器基底配置 0dc9a6528161def3216bc3e011b4660b24007f50f4ace45e236d458fcfe0b9e2
- 例外 `cl96_g2_preflight_tool\APPROVAL_NOTE_0001_external_unknown_exception.md` bb5724233a425459d8f19bfff8545afa8646b8a088f90f43c4b67f43d91f37d9；补充 `cl96_g2_preflight_tool\APPROVAL_NOTE_0001_own_session_sshd_supplement.md` 2782ac95aa77342095d3ef2e839a03292fc777b75e2c113b08a409e496361edb（只对 G2 attempt_01 有效；G1 / G3 按附言第 3 点逐次判）
- G2 工具（复用其已审函数，不改原件）：`cl96_g2_preflight_tool\remote_g2_preflight_fix1.py` a8766aa49d3c686924031c5c201b89f8ee176f031f1ebfe7515a26c5e0e4c537、`run_g2_preflight_fix1.py` 8d84a1a926907795afe0db818e82fb4ec5b0af06fe194f4df71bcd00307c50d7、`DELIVERY_MANIFEST_fix1.sha256` ce0c62a416ccc0cf93a67253ac304b974827ee1b76c2518d678938e1d591feb4
- G2 证据：`cl96_g2_preflight_tool\P3_REPORT_CL_v0_96_G2.md` 9df8b4cc6cc49fa49df3586226eae97966bd664c5245cbcab332fd9f5007539d、`evidence\g2\attempt_01\stdout.jsonl` be58201a43ed91e3075ade91cc25fe2f5145e92afdd53b9787677b6a3c23709a、`G2_JUDGEMENT.json` b6120124d378497d0ad2a3c071a385b5064b35c845958fa4575f1b85bed078a8
- 驱动与预算代码本地副本：`cl83_driver_v4_1\serial_driver.py` 4ef75682df94664a36b240d25438eba19868f3da462b02ad60da1b2997d4fd70；`shared_budget.py` 69d650f2bc327bb638a092f662dfe29052483f15addf8ccb8d01ba40d3d973b4；`d_parent.py` 1f6d777b9ee3aa4209fa339c72ee06cd87f7e4d3b70b94a34e184410fbe7dc03；其余按 CL95 `INPUT_INVENTORY.md`（67fac205d84bc860c4b27b33fc1f6f709049792482d870db8fdc45779d6c097c）
- CL94 顺序约束：`cl94_ledger_a_entrypoint_rev\APPROVAL_NOTE_CL_v0_94.md` 58da581e7525e825fdf64b8c07d75e0a6a604f7193183719cab78fc221ced72a（D0 后置，不改验收依赖的账本绑定）

## 1. 共同要求

- 新文件只在 `cl97_0001_accept_g1_g3\`；其余目录只读。复用 CL96 fix1 的读取函数（逐级 lstat、拒绝链接、四态、有界、读后复核），以复制 + diff 方式派生，不改原件。
- 每个工具：一个写死的启动行、由已采纳配置自动生成并绑定 SHA 的 stdin、两步 `--confirmed`（不带时只做本地扫描、退出 5、不建 attempt）、`evidence\<gate>\` 下已有 attempt 即退出 4、一次 SSH、无重试、先 `nvidia-smi`。
- **本会话 sshd 缺口（附言第 3 点）：** 远端每次独立核对新 PID、start_ticks、UID、PPID、session / cgroup 与从当前执行进程回溯的祖先链；只有唯一缺口属于该会话 sshd 的受限 `/proc` 项、其他覆盖缺口为 0、可读引用为空时，判据保持 None 并另记 `own_session_sshd_gap_accepted` 与实际身份；不按进程名，不沿用 G2 的 PID，不扩展到其他不可读进程。
- 输出判定分三栏：工具原判定 / 按点名风险例外的评估 / 是否允许继续；不写「四闸通过」。

## 2. G1 部署工具（启动行建议「批准 CL v0.97：G1 配置部署」）

远端顺序：`nvidia-smi` → 身份与时钟 → **写前核**（`CTRL/serial_config_c2r_v4_1_accept_0001.json` 不存在；`CTRL/serial_config_c2r_v4_1.json` 全 SHA = 0dc9a652…；`CODE` 清单、SHA 与 0444 不变；无运行中驱动或 `h5-*` scope；进程引用按 §1；`CTRL/acceptance/<TOKEN>` 与 `ACCEPTANCE_<TOKEN>.json` 不存在）→ **排他创建**（`O_CREAT|O_EXCL|O_WRONLY`，先以 0600 写入 stdin 载荷中的配置字节，fsync，`fchmod` 0444，关闭；载荷内配置 SHA 必须等于 629c3473…）→ **写后核**（lstat 为普通文件、非链接、0444、大小 109,657 B、全 SHA 629c3473…；`CODE`、`OUT` 清单不变）→ **load_config**：用绑定解释器以 `-B -I` 在子进程中按部署路径调用驱动的 `load_config`（只读，argv / cwd 不引用 `OUT`），记录返回码、输出与异常。
- 写前任一条件不符 → 不写，退出。排他创建失败、写入或核验失败 → 报告后停，**不覆盖、不删除、不补救**；已写部分原样保留并登记。
- 只写这一个文件；不写代码目录、裁定文件、账本或 `acceptance/`。

## 3. G3 runner（启动行建议「批准 CL v0.97：G3 残留验收一次运行」）

- **启动前同一次 SSH 重读：** 已部署配置全 SHA = 629c3473…；计划 §4.1 所列各项；当前树（与 25a1e50d… 比较）；`0.h5` 的 stat（不全读）；账本行（CLOSED_RESIDUAL、actual 10,810,093,568、task、root）；进程引用按 §1；`CTRL/acceptance/<TOKEN>` 与记录不存在；四闸按附言第 2 点：两道阶段闸 True、输入完整一致、free − 生产账本 inflight ≥ 4,000,000,000,000 B，`isolation_read_view_confirmed` / `gate_realtime` / `gate_completion` / `four_gates_passed` 只允许因 external 视图缺口为 None，其他任何 False / None 即不启动。
- **启动：** 方案 A，argv 按计划 §4.1 模板（不带 `--ruling`），`start_new_session`、stdin `/dev/null`、`close_fds`、cwd = `CTRL`，日志写 `acceptance/<TOKEN>/run-launcher-<ns>/driver.{stdout,stderr}.log`；runner 的 argv / cwd / fd 不引用 `OUT`，参数经 stdin 载荷传入，SSH 远端命令不含产物路径。
- **等待：** 固定上限 50,400 s（附言第 4 点）；期间不发信号、不 kill、不清理、不重连。到达上限、断连或结果不明 → 保存证据、记 `remote_completion_unknown` 后停；不宣称远端已退出。
- **运行后（同一次 SSH，能走到时）：** 计划 §4.5 各项；取回上限：`expected_set.json`、`verification.json` 各 64 MiB，最终报告 8 MiB，ACCEPTANCE 记录 2 MiB；超限或读取中变化记不完整，不据截断内容判通过。
- **本地核对：** 按计划 §4.3 逐字段比对；结论只写各字段相符 / 不符 / 未取得。通过 = 驱动 rc 0 + 报告 PASS + 实际 ACCEPTANCE 内容与绑定相符，三者同时成立；不写「已验收」，G4 另批。

## 4. 夹具与变异（只用合成目录、桩 SSH、桩驱动）

覆盖：G1 写前每项不符即不写；排他创建冲突；写入中失败；写后 SHA / 大小 / mode 不符；`load_config` 失败；本会话 sshd 缺口的适用与不适用（另有其他缺口、可读引用命中、身份链不符、沿用旧 PID）；G3 四闸例外各分支（阶段闸 False、部分余量不足、出现允许外的 None）；驱动 rc 非 0 / REFUSED / 异常 / 等待上限到达；取回超限与读取中变化；§4.3 各字段不符；stdin SHA 不符、启动行不符、已有 attempt。附变异检查（含删掉排他标志、删掉写后核、放宽例外集合、按进程名放行）。

## 5. 交付后停

交付：两套工具（远端脚本 + runner）、`READ_WRITE_LIST_CL97.md`（逐项路径、上限、写域）、`DIFF_from_cl96_fix1.diff`、`FIXTURE_RESULTS.md`、`TOOL_NOTES.md`（源码口径对照与未复现项）、更新后的 G1 / G3 执行申请草稿、`DELIVERY_MANIFEST.sha256`、两份最终 stdin 与 runner SHA。不连接服务器，不登记 SSH 尝试，不部署，不调用验收。G1、G3 执行另批。
