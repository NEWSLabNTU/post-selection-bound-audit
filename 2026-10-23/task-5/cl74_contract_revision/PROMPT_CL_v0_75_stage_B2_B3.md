# 执行任务 CL v0.75 阶段 B 补充：B-2（只读补读 `BoxParameters`）与 B-3（仅第 8 批验收）

依据：`cl75_driver_v4\STAGE_B_REPORT.md`（SHA `8fc978f18b9b70bc25f93640d1b5b7311f2d5b4c5826845d71fd853fab161ee0`）；修订 §2.5（`H5_CONTRACT_REVISION_v0_74_APPROVED.md`，`b1022060…`，不改）；`PROMPT_CL_v0_75_driver_v4_accept_resume.md`（`9d228c98…`）阶段 B 条款。安全约束沿用 v0.51 §0 与 v0.75：每次任务先 `nvidia-smi`；SSH 只用 `-i` + `-o BatchMode=yes` + `StrictHostKeyChecking=yes`，不查看、不传输私钥；不 `sudo`；不 kill、不碰其他进程；不向已有终端发送输入；不下载；不登录；不删除服务器文件；生产账本只经 RPC `status`，文件读取只用 `immutable=1`。

审查方对 STAGE_B 的裁定（已定，不再讨论）：
- 阶段 B 在 devkit 核对处停止是正确的；"无法判断"按"不符"处置符合 v0.75 条款。
- 14 项中 `pacifica 1.461 m` 一项以 `half_length = length / 2` 为前提，因此独立成立的是 12 项、待定 2 项。
- SSH 前对远端脚本的两处修改（`first_stat`；等价写法）已登记，可接受；此后远端脚本任何改动都在报告 §6 式的登记下进行。
- 服务器上本次新建的 `P/code/task_CL75_h5_serial_v4/`（15 个文件，0444）与 `P/runtime/task_CL75_h5_serial/serial_config_v4.json`（`0fb017ff…`）**保留**：不删除、不改名、不重部署。B-3 以逐文件核对代替部署。
- 阶段 B 的 `stage_b\` 目录与 `evidence\SSH_EXIT.json` 原样保留，不再使用 `run_stage_b.py` / `remote_stage_b.py`。

---

## B-2：只读补读（一次 SSH；需粘贴行「批准 CL v0.75 阶段 B-2」）

目的：补齐 §2.5 唯一未判定的一环——`half_length` 的定义原文及其在运行时的来源。

**只读**：不部署，不改 `P/code/task_CL75_h5_serial_v4/` 与 `P/runtime/task_CL75_h5_serial/`，不打开产物目录，不连调度器、不发 RPC，除读文件、`nvidia-smi`、`id`、`hostname`、`date` 外不启动进程；不 import、不执行 devkit 代码。

**读取**
1. `P/env/miniforge3/envs/convert_nuplan/src/nuplan-devkit/nuplan/common/actor_state/vehicle_parameters.py` **全文**（4,314 B）：先核 SHA 仍为 `abef0f3869261467dec6d5641d0554efe99d9314d0338ccc77cbc6be9b3705d5`（不同 → 登记新旧 SHA 并停）；全文登记进报告附录，不再按 AST 节点截取。
2. 静态解析找 `BoxParameters` 的定义：若在本文件，登记类体与行号；若由 import 引入，按 import 语句静态解析到 `src/nuplan-devkit` 下的文件路径，核文件存在，登记该文件 SHA、字节数与全文（超过 20 KB 时只登记该类及文件头 import 段，并说明）；若该类另有基类，沿 MRO 继续，直到找到 `half_length` 的定义或穷尽。
3. 按 Python 属性查找顺序登记 `get_pacifica_parameters()` 所建实例上 `half_length` 的**实际来源**：property / 类属性 / 某个 `__init__` 内的实例赋值。注意 `VehicleParameters.__init__` 没有调用 `super().__init__()`（STAGE_B 附录 A 原文），基类 `__init__` 内的赋值在运行时不会执行：若 `half_length` 只在这样的 `__init__` 中定义，登记为"运行时不可达"并停（这与转换曾成功运行相矛盾，需另查，不在本次解释）。

**判定（预先写定，远端脚本按此自动判，不再放宽）**
- 成立：解析到的定义与 `length / 2`、`length / 2.0`、`length * 0.5`、`0.5 * length` 之一 AST 等价（property 的 `return` 表达式或赋值右侧均可），且其中的 `length` 解析为 `VehicleParameters` 类体内的 `self.length = front_length + rear_length`（已核）。此时 14 项全部成立，§2.5 的 1.461 m 在代码链上成立。
- 其他任何写法、无法解析、或"运行时不可达" → 不符 → 停，报告原文，不做任何解释性推断。

**交付**：`cl75_driver_v4\stage_b2\STAGE_B2_REPORT.md`：更新后的 14 项核对表；`half_length` 的来源、文件、行号、原文；1.461 m 是否在代码链上成立；SSH 时间（服务器 CST）、stdin SHA、事件序列、证据文件 SHA；远端与本地脚本 SHA。交付后停。

---

## B-3：仅第 8 批验收（另一次 SSH；现在可以本地准备与演练，但只有在 B-2 报告经审查且收到粘贴行「批准 CL v0.75 阶段 B-3」后才连服务器）

**新脚本**：`cl75_driver_v4\stage_b3\remote_stage_b3.py`、`run_stage_b3.py`，证据目录 `stage_b3\evidence\`；不触碰 `stage_b\` 下任何文件。

**远端顺序**
1. `nvidia-smi` → identity → 服务器时间。
2. 预检（只读）：代码目录恰好 15 个文件，逐个 SHA 与 `stage_b\evidence\PAYLOAD_MANIFEST.json`（`2afe0f9f…`）相同、mode 0444、无其他条目（含 `__pycache__`）；控制目录只有 `serial_config_v4.json`（`0fb017ff…`），无 `acceptance/`；任一不满足 → 退出，不验收，不改任何东西。
3. 预检通过后，按 v0.75 阶段 B 原条款与 stage B 载荷中原样保留的参数执行 `accept_residual`：批 8，token `b7e7505aaaf54087aa1aa77c625496bf`，output_root `P/data/h5/train-s02-batch-0008-autobot-full`，期望 tree_state `096c41814e9b7b49ee30a7cede055bfd5adf2575dccccadd13c8cfbf2765a5da`，manifest `9f7c9ac3b841b36eaf4a6ab271ef5c6ab008cf169e31672e0f9b0d9792203493`；无 `--ruling`（不存在裁定）。账本只经 `StatusOnly`。启动与结果收集方式沿用 stage B 载荷的设计（报告写明）；若需轮询，只读、间隔 ≥ 10 min。
4. 写入范围只允许：`P/runtime/task_CL75_h5_serial/acceptance/<token>/run-*` 与 `acceptance/ACCEPTANCE_<token>.json`；产物目录只读。

**本地演练（SSH 前，WSL）**至少四条路径：预检通过 → 进入验收；代码目录多/少/改一个文件 → 退出；控制目录已有 `acceptance/` → 退出；验收任一层失败 → 不写 ACCEPTANCE、产物目录不变。

**报告** `cl75_driver_v4\stage_b3\STAGE_B3_REPORT.md`：三层逐项结果；验收前后 tree_state 与产物身份（0.h5 / provenance SHA）；S / E_recalc / A / D 计数与归类（类 I 条目逐条列出锚点与 A 排除原因）；§3.4(ii) 字段比较统计（within_tolerance 条数、out-of-rule 条数）；判定状态与 status_label；ACCEPT_EXPECT 与 ACCEPT_VERIFY 回执（`ru_maxrss`、`memory.peak`、墙钟、`expected_set.json` 四个时间点、checker 墙钟）；VERIFY v2.2 结果；写入控制目录的文件清单与 SHA；ACCEPTANCE 记录全文与本地 `ACCEPTANCE_LEDGER.jsonl` 追加结果；RPC `status` 读到的账本状态（CLOSED_RESIDUAL、actual、reserved）。

**审查方登记的期望（不是放行依据，偏离按驱动规则处置并报告）**：S = H = 33,590；D 只有 1 条正向 ego 差异（锚点 `("2021.05.26.17.38.48_veh-47", 1622065746000411)`），归类 I；类 II / 反向 / 未归类 = 0；产物 tree_state 前后均为 `096c4181…`。

交付后停；阶段 C 另凭粘贴行「批准 CL v0.75 阶段 C」。
