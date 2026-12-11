# 执行任务 CL v0.76.2：第 6、7 批补证——只读全批 S 重算与 H 对照（修订 §7）

替代 v0.76（b8ff37c1…）与 v0.76.1（8b0d991c…），均作废不执行。v0.76.1 的改动来自用户 16:55 审查（显式条件映射、BLOCKED 整体停止、删除量级预期、DIFFERENCES_REGISTERED = 差异已解释待裁定）；v0.76.2 的改动来自用户 17:31 审查：最终映射与记录写出只在 (c7) 之后；增加 checker 非成功路径的证据要求；耗时口径收窄。

依据：`cl74_contract_revision\H5_CONTRACT_REVISION_v0_74_APPROVED.md`（修订版 12:00，`b1022060…`，不改）§3.1–§3.4、§7；增补 `…_ADDENDUM_1305.md`（`c9c6e58e…`）；阶段 A 报告（驱动 v4 `567968a6…`、`expected_set.py` `99d29000…`、`v4_rules.py` `a3b31653…`）；B-3 报告（`9393c3c9…`，ACCEPT_EXPECT 的实现与实测即本任务的样板）。安全约束沿用 v0.51 §0 与 v0.75：先 `nvidia-smi`；SSH 只用 `-i` + `BatchMode=yes` + `StrictHostKeyChecking=yes`，不查看、不传输私钥；不 `sudo`；不 kill、不碰其他进程；不向已有终端发送输入；不下载；不登录；不删除服务器文件；生产账本只经 RPC `status`，文件读取只用 `immutable=1`；停止规则不变（任一判据不满足即停并报告，不重试、不修了再跑）。

**本提示只授权阶段 A（本地实现与测试）。阶段 B 须在串行驱动（阶段 C）全部跑完、驱动进程退出之后，另凭粘贴行「批准 CL v0.76.2 阶段 B」执行。** 不授权：重写任何批、改动 `P/code/task_CL75_h5_serial_v4/` 与 `P/runtime/task_CL75_h5_serial/` 下既有文件、改限额/外壳参数、改 writer/provenance/supervisor/验证器、关闭旧 1 GiB HELD、对训练集冻结作任何裁定、训练。

## 0. 目的与结果语义（预先写定，远端自动判，不放宽）

§7：第 6 批 r2（token `c8f9bda2…`，COMMITTED，回执 `a4e760c5…`）与第 7 批（token `12840f22…`，COMMITTED，回执 `2cf74cfa…`）在 v3 规则下提交：checker 的期望来自 A，没有算过 S 与 E_recalc；v3 的 PASS 登记了 H = A（身份表与 A 期望逐条一致）。本任务对这两批各做一次**只读**全批 S 重算与 H 对照，产物不改、账本不改，结果作为训练集冻结的登记附件，**本身不是放行判定**。

记号：A = 该批 A 期望集合（锚点, track_id）；S = 冻结 `trajectory_filter` 在冻结场景表示上的应有集合（E_stored 之并）；H = 本次 checker 从 `0.h5` 身份表重建的实际集合。

每批先逐项计算下列检查，全部登记后再映射结果：
- (c1) 身份与顺序：`EXPECT_INVALID`、`ORDER_VIOLATION` 均未出现。
- (c2) 成员一致：每个锚点 E_recalc = E_stored（`MEMBERSHIP_MISMATCH` 0）。
- (c3) 数值：§3.4(ii) 超出规则 0（容差内差异只登记）。
- (c4) H 对 A：H ∖ A = ∅、A ∖ H = ∅、重复 0、未映射 0（重建 v3 登记的 H = A）。
- (c5) H 对 S：缺（S ∖ H）、多（H ∖ S）、重复、未映射四个计数。
- (c6) D = S △ A 逐条归类：类 I / 类 II / 反向（A 含、S 不含）/ 未归类（§3.3 条件原样）。
- (c7) 收尾身份：`identity_after` = `identity_before`，tree_state 不变。

结果三选一：
- **CONSISTENT**：(c1)(c2)(c3)(c4)(c7) 全过，且 H ∖ S = ∅、S ∖ H = ∅、D = ∅。该批已提交的 H5 与 E_stored 定义一致。
- **DIFFERENCES_REGISTERED**：(c1)(c2)(c3)(c4)(c7) 全过；H ∖ S = ∅；S ∖ H 非空，且 S ∖ H 的每一条都是通过了全部类 I 条件的 D 条目，S ∖ H 与"类 I 通过条目集合"一一对应（两个集合相等）；类 II、反向、未归类均为 0。含义只有一个：该批已提交的 H5 缺少 |S ∖ H| 条按 E_stored 应有的目标，差异由已登记的 ego 参考点机制解释。逐条登记（锚点、scenario_id、track_id、A 排除原因、A 侧位移值、S 侧 moving_distance）。**不自动接受、不重写、不改变训练集冻结的前提**：§2.6 限定的是锚点范围，不许可锚点内遗漏目标；保留遗漏属于新的数据选择例外，须由用户在看到清单后明确裁定并附影响说明；重写与否也不预决。
- **BLOCKED**：其他任何组合。包括但不限于：(c1)–(c4)、(c7) 任一不过；H ∖ S ≠ ∅；S ∖ H 中任一条不是通过全部类 I 条件的条目；类 II / 反向 / 未归类任一非 0；以及"H = S 但 D ≠ ∅"——对这两批它等价于 H ≠ A，与登记的 v3 PASS 矛盾，按登记不一致处理。BLOCKED → **整个补证停止**（第 6 批 BLOCKED 则不做第 7 批），报告判据与原文，不做解释性推断，重新评估后另批。

`judge_expected` 的状态优先级（EXPECT_INVALID → ORDER_VIOLATION → MEMBERSHIP_MISMATCH → PENDING_REVIEW → S_NE_H → D_BLOCKED）只用于报告，不用于映射：映射只看 (c1)–(c7) 的逐项结果。本任务不对差异数量作任何预期。

## 阶段 A（本地；现在可做，与阶段 C 并行，不连服务器）

1. **新工具** `cl76_supplement_6_7\supplement_committed.py`（新文件；不改 v4 的任何文件）。复用部署集中的 `expected_set.py`、`v4_rules.py`、`d_parent.py` 的外壳构造、`supervisor.py` v2、`ledger_client.py` 的 `StatusOnly` 代理，对一个 COMMITTED 批按顺序执行：
   - (a) **文件层**：账本行（只经 `StatusOnly`）为 COMMITTED，token、task、output_root 与配置一致，actual 与配置中绑定的 COMMITTED 回执记录一致（回执字段名由执行方登记）；当前产物 tree_state 等于回执所记 tree_state（沿用驱动 v4 续跑检查里对第 6 批 r2 / 第 7 批的同一核对代码）；计算 0.h5 与 provenance.jsonl 的 SHA 作为 `identity_before`。不过 → 不进外壳，BLOCKED。
   - (b) **SUPP_EXPECT 外壳**：与 ACCEPT_EXPECT 相同的第三外壳方式与参数（supervisor v2 为 PID 1；memory.max 12 GiB、swap 0、tmpfs 2 GiB；FSIZE = 该批预占 R），Landlock 写域只含控制目录 `supplement/<token>/run-*`，产物目录只读；worker 为未改的 `expected_set.py`：逐场景核 SHA 原生读取 → E_stored → E_recalc（独立深拷贝）→ §3.4(ii) 字段比较 → 把 S 写成 checker 输入并绑定 SHA → 调用原样 checker（`dee55254…`，期望 = S，identities 与 0.h5 绑定取自该批 `checker_plan.json`）→ 写 `expected_set.json`（含四个时间点）。
   - (c) **检查**：按 §0 计算并登记 (c1)–(c6)，此时**不产生**任何最终判定。(c4) 的 A 取自配置绑定的 A 期望文件（与 v3 checker 当时消费的同一份，核 SHA）。不做 VERIFY（第 6 批 r2、第 7 批的 v2.1 全量 VERIFY 已在提交时通过，§7 只要求 S 与 H）。
   - (d) **收尾**：重算 `identity_after`，必须等于 `identity_before`，tree_state 不变，得到 (c7)。
   - (e) **映射与写出**（只在 (c7) 完成之后）：按 §0 把 (c1)–(c7) 映射为 CONSISTENT / DIFFERENCES_REGISTERED / BLOCKED，写 `supplement/SUPPLEMENT_<token>.json`（`xb`；schema `cl76-supplement-v1`；字段同 ACCEPTANCE 记录，另加 `result`、(c1)–(c7) 的逐项值、`H_vs_A` 与 `H_vs_S` 四计数、S ∖ H 逐条明细、`verification_status`、`statuses`），打印到 stdout 供本机 `local_ledgers.py` 追加到 `cl74_contract_revision\SUPPLEMENT_LEDGER.jsonl`（新建、只追加；重复 token 拒绝）。(c7) 不过 → 不写记录（或只写标明 INVALID 且无 `result` 的失败记录），BLOCKED。
   - 全程不调用账本的 reserve / authorize_write / commit / hold / close_held / extend（静态检查断言）。
2. **部署集**：`P/code/task_CL76_supplement_v1/`（新目录）= v4 部署集 15 个文件的原样副本（SHA 相同）+ `supplement_committed.py`；配置 `SUPPLEMENT_CONFIG_v1.json` 由服务器配置 `0fb017ff…` 派生：只改 schema、代码目录、`code_sha256`，新增 `supplement` 段（第 6、7 批的 token、output_root、COMMITTED 回执 SHA 与其中的 tree_state / actual、manifest SHA、预占 R、A 期望文件 SHA）；其余绑定（修订版 SHA、规则版本 `cl74-v0.74-rev1200-b1022060`、checker、MetaDrive、`a_ego_exclusions`、读取配置、外壳参数）逐键相同。
3. **测试**（输出存 `cl76_supplement_6_7\evidence\`）：
   - 流程测试（真实账本模块 + 伪外壳，仿阶段 A §4.2）：CONSISTENT；S ∖ H 为 1 条类 I → DIFFERENCES_REGISTERED，明细逐字段齐全，记录中无任何"接受"字样；**混合错误各一例均 BLOCKED**：类 I 缺失 + 一条反向；类 I 缺失 + 一处成员不一致；类 I 缺失 + 一个整数字段差 1；类 I 缺失 + H 多出一条身份；类 I 缺失 + checker 用 A；类 I 缺失 + checker 先于绑定启动；S ∖ H 含一条未归类；H = S 但 D ≠ ∅；账本行非 COMMITTED、tree_state 与回执不符、actual 与回执不符 → 第一层拒绝不进外壳；`identity_after ≠ identity_before` → 记录无效并停；第 6 批 BLOCKED → 第 7 批不启动；静态检查无账本写调用、无 remove/unlink/rmtree/truncate/rename/kill。
   - WSL Landlock：SUPP_EXPECT 外壳对产物目录六种写入全被拒，只能写 `supplement/<token>/run-*`。
   - 映射时点：`identity_after ≠ identity_before` 的用例中不得存在任何带 `result` 字段的记录；步骤顺序断言 (c1)–(c6) → (c7) → 映射。
   - **checker 非成功路径的证据**（不要求重跑真实全批）：(i) 引用第 8 批真实 checker 以 exit 1 结束时仍写出的 `checker.stdout.json`（4,932,638 B，v0.72/v0.73 已登记）作为真实 checker 在不符时仍输出全部比对字段的证据，并在报告中指明其中 missing / extra / duplicates / unmapped 字段的位置；(ii) 本地用真实 `expected_set.py` 走实际 worker/checker 接口，checker 替身返回 exit 1 并附不符报告（S 缺一条、H 多一条各一例），确认 `expected_set.json` 仍含 S、E_recalc 比较、`H_vs_S` 四计数、checker 输出与四个时间点，驱动据此能完成 (c1)–(c6)；(iii) 若本地有绑定 checker（dee55254…）副本且能构造小 H5 夹具，再以真实 checker 跑一次 (ii) 的两例；做不到则写明。
   - 本机登记簿 `append_supplement`：只追加、重复 token 拒绝、既有字节为前缀。
   - 真实场景 worker 不必重测（`expected_set.py` 未改，沿用阶段 A 7/7 与 B-3 服务器实测）。
4. **交付** `cl76_supplement_6_7\STAGE_A_REPORT.md`：文件与 SHA、配置派生 diff、测试逐条结果、与 B-3 的 ACCEPT_EXPECT 实现的差异清单（应只有：第一层改为 COMMITTED 回执核对、无 ACCEPT_VERIFY、(c1)–(c7) 显式检查与三分映射、记录与登记簿名称）。交付后停。

## 阶段 B（一次 SSH；条件：阶段 C 驱动已退出且 `SERIAL_RUN_REPORT_v4.md` 已交付，并收到粘贴行「批准 CL v0.76.2 阶段 B」）

1. `nvidia-smi` → identity → 服务器时间。
2. **只读预检**：驱动 v4 进程不存在（`run` 命令行的进程为 0）；第 6 批 r2 与第 7 批账本行 COMMITTED；`P/code/task_CL76_supplement_v1/` 与 `supplement/` 目录均不存在；`P/code/task_CL75_h5_serial_v4/` 15 个文件 SHA 不变；任一不满足 → 退出，不部署。
3. **部署**：按阶段 B 的方式（`xb` 写入、fsync 重读核 SHA、0444）写入新代码目录与配置；不改既有目录。
4. **执行**：先第 6 批 r2，再第 7 批；启动与等待沿用 B-3（远端自行启动同一条子进程命令、日志在 `supplement/<token>/run-launcher-<ns>/`、阻塞 wait + 60 s 心跳，超时不 kill、不发信号）。**第 6 批结果为 BLOCKED 时不启动第 7 批。**
5. **写入范围核对**：新增条目只在 `P/code/task_CL76_supplement_v1/` 与控制目录 `supplement/` 之内；`acceptance/`、`serial_config_v4.json`、两个产物目录、v4 代码目录清单（含 mtime）不变。
6. **报告** `cl76_supplement_6_7\STAGE_B_REPORT.md`：每批 (c1)–(c7) 逐项值、`identity_before/after`、S / E_recalc / A / H 计数与 H_vs_A、H_vs_S 四计数、D 归类与 S ∖ H 逐条明细、§3.4(ii) 统计、四个时间点、外壳回执（墙钟、ru_maxrss、memory.peak、max 事件、swap）、SUPPLEMENT 记录全文与本机登记簿追加结果、结束后 RPC `status` 读到的两行账本状态。交付后停。阶段 B 不含任何对训练集冻结的裁定。

## 预计开销（估计，依据 B-3 与第 9、10 批实测）
每批 SUPP_EXPECT 约 12–14 min（扫描 0.16 s/场景 + checker ≈ 1.5 min）；这只是 EXPECT 量级，`identity_before/after` 的两次 0.h5 哈希与收尾另计（B-3 实测两者合计约 40 s，服务器页缓存状态不同时可能更长）。两批一次 SSH。
