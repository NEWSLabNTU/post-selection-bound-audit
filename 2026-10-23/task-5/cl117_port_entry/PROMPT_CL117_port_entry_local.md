# CL117：训练入口移植到其他 5090 服务器（rev11，本地实现）

## 目的
让 seed 1 正在使用的正式训练入口（rev10）能在 243 以外的服务器上运行，用于 AutoBot 种子 2、3（以及之后可能的 seed 1 迁移评估）。本任务只做**本地**实现、本地测试和服务器工具准备：不连接任何服务器，不部署，不训练，不运行任何服务器工具。

## 已裁定的设计约束（逐条执行，不得更改）
用户裁定 `cl117_port_entry\RULINGS_2026-11-10_0100_port_choices.md`（SHA256 `05e5df10a00c7db2a1e88f2bccf544db2214433126389650f337031f8dbed160`）：
1. **h5 路径**：`file_list.pkl` 原文件不动、其 SHA 绑定不变。入口在数据集建好后，在内存里把每个样本的 `h5_path` 前缀从 `/mnt/disk1/thsxw/unitraj_av2_v1` 换成目标机的项目根，并核对：每个根目录映射后的路径都等于已绑定 `h5_dir` 下的 `0.h5`；每个根目录被映射的样本数等于该根的 |H|；映射后不存在任何仍以旧前缀开头的路径。
2. **环境**：环境里的文件一个不改。启动器设置 `PYTHONPATH` 指向目标机上拷过去的 `repos/MetaDrive` 与 `repos/ScenarioNet`；环境例外条目（`approved_environment_exceptions`）按目标机路径重新表达，文件 SHA 必须与 rev10 绑定值完全相同。
3. **预算**：目标机上不用账本。payload 声明"本地预算模式"：本次运行输出目录的固定配额 + 目标磁盘剩余空间下限；运行开始前、每次保存前、每次保存后都检查，不满足就按 rev10 账本模式的拒绝语义停止。登记为偏离。243 上的账本模式代码路径保持原样。
4. **跨机验证**：在目标机（241）空闲卡上，用移植后的入口、种子 20261006、只含根目录 0001 的数据，跑前 123 步，与 seed 1 在 243 上记录的前 123 步逐步按字节比对（`loss_hex`、`lr_hex`、每批样本身份）。

另外两条：第 5 条是审查方追加的设计，随本 PROMPT 一并请用户批准；第 6 条是用户 01:00 原文。
5. **D2 未裁定**（种子 2、3 是否共用 seed 1 的数据顺序）。rev11 增加一个**必须显式给出**的 payload 字段 `data_order_seed`：等于 `seed` 时，入口行为与 rev10 逐字相同（不做任何额外 RNG 调用）；不等于时，仅在构建数据集之前立刻 `np.random.seed(data_order_seed)`，构建完成后不再改动其他随机源。formal 模板中该字段留空，由 D2 裁定后填写。
6. **seed 1 不动**（用户原文）。本任务不涉及 seed 1 的任何操作。

## 基线（只读，不得修改原件）
- 部署中的入口：`D:\Codex\2026-10-23\task-5\cl98_server_test_d0_tools\cl99_formal\rev10\src\` 共 13 个文件。审查方已核对：13 个文件的 SHA256 与 seed 1 正式运行 payload 的 `entry_code_sha256` 逐一相同。
- 正式运行实际部署的 payload：`cl107_formal_v3\evidence\formal\attempt_01\PAYLOAD.json`（SHA256 `e222075394798db547fcc7301914707e7dce61118f5cd9d7c99dc925828601af`），其中 `payload_fields.static["job_payload.json"].b64` 是实际的 `job_payload.json`。这是移植的权威来源。
- 正式 job 与启动工具：`cl98_server_test_d0_tools\cl99_formal\` 下 `job_formal.py`、`run_formal.py`、`remote_formal_start.py`、`stdin_formal.py`、`run_formal_status.py`，以及 `cl107_formal_v3\` 下与 v3 有关的文件（`DIFF_run_formal_v2_to_v3.diff`、`T8_ROOTS_V3.json`、`DEVIATION_TRAINING_ORDER_A.md`）。
- 已在 241 上验证过的事实：`cl120_port_probe_241\REPORT_CL120.md`（`1cc430b6…`）、`cl121_trainspeed_241\REPORT_CL121.md`（`6cd951c4…`）。要点：拷过去的环境能导入 torch/h5py；默认 site 下 metadrive/scenarionet 导入失败，设 PYTHONPATH 后成功；整包导入 `unitraj.models` 会因 natten 失败，但 rev10 的 route 包方式（只注册 `unitraj.datasets`/`unitraj.models` 的搜索路径）不需要 natten；`file_list.pkl` 中 `h5_path` 全部是 `/mnt/disk1/...` 绝对路径；241 GPU1 bus `00000000:04:00.0`，GPU0 `00000000:02:00.0`。
- 241 上已有的拷贝（CL116，只这些可用）：`/mnt/evo/thsxw/unitraj_av2_v1/` 下 `env/miniforge3/envs/unitraj_cu128`、`repos/MetaDrive`、`repos/ScenarioNet`、`isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch`、`code/task_CL107_formal_v3`、`data/h5_trainorder/train-s02-batch-0001-autobot-full`（完整，SHA 已核）。`train-s02-batch-0002-autobot-full` 是截断的残缺文件，**禁止使用**。139 上的完整拷贝（CL118）仍在传输中，本任务不依赖它。

## 工作目录与允许写入的范围
只在 `D:\Codex\2026-10-23\task-5\cl117_port_entry\` 下新建文件。任何已有目录（包括 rev10、cl107、cl116、cl118、cl119、cl120、cl121）一律只读。

## 交付物（按顺序）
**P1 `PORT_DESIGN.md`**：把 rev10 入口、formal job、`job_payload.json` 中所有与 243 绑定的内容逐项列表（`job_payload.json` 中含 `/mnt/disk1` 的 158 行逐行覆盖；其他文件中的 243 路径、GPU bus id、账本 socket、写入域等全部列出）。每项归入且只归入一类：(a) 由目标机 payload 生成器直接写成目标机原生值；(b) 运行时内存映射（只允许 `h5_path`）；(c) 按目标机路径重新表达、SHA 不变的绑定（环境例外条目）；(d) 目标机上不适用并登记为偏离（账本）；(e) 不变。任何一项无法归类 → 停止并报告。

**P2 `rev11\src\`**：从 rev10 复制 13 个文件后做**最小**修改，只实现上面 1、2、3、5 条所需的改动，外加按 payload 指定 GPU bus id。附 `REV11_CHANGES_FROM_REV10.md`（每处改动的文件、行号、理由、对应裁定条款）与 `DIFF_rev10_to_rev11.diff`。不得顺带重构、改名或"顺手修复"其他问题；发现其他问题只记录在报告里。243 账本模式下，rev11 的行为必须与 rev10 逐字相同（同一 payload 下）。

**P3 payload 生成器 `make_payload_rev11.py`**：从上述权威 `job_payload.json` 出发，生成目标机 payload：
- `p_seg_241.json`：241、只含根目录 0001、种子 20261006、`data_order_seed`=20261006、4 个 loader worker、batch 128、segment 模式跑 123 步、本地预算模式（配额与剩余空间下限写成显式数值，在报告中给出依据，不得留默认值）、GPU 由服务器工具在运行时选空闲卡后写入的方式在报告中说明。
- `formal_template_rev11.json`：种子 2、3 用的模板，`host`、`data_order_seed`、GPU 字段留空（`null`），其余与 seed 1 的 formal payload 保持一致或按 P1 归类改写。

**P4 测试**（本地；只写下面这些，外加原有 rev10 测试套件全部回归，不要额外扩展）：
1. 路径映射：全部映射成功通过；某根的映射数 ≠ |H| → 拒绝；映射后路径不等于已绑定 `h5_dir/0.h5` → 拒绝；映射后仍有旧前缀 → 拒绝；243 模式（不映射）行为与 rev10 相同。
2. 本地预算：开始前空间不足 → 拒绝；保存前超配额 → 停止；保存后低于下限 → 停止；正常 → 通过。
3. `data_order_seed`：等于 `seed` 时，在测试夹具上生成的样本清单与 rev10 字节相同，且没有额外的 `np.random.seed` 调用；不等于时清单不同，且两次运行彼此相同；字段缺失 → 拒绝。
4. 环境例外重新表达：路径换成目标机、SHA 相同 → 通过；SHA 不同 → 拒绝。
5. rev10 原有测试全部通过（列出数量与结果）。

**P5 服务器工具（只准备，不运行）**，每个都是"一个工具 = 一次 SSH、一次性 evidence 目录、SHA 写死在 runner 里"，与 CL114–CL121 的 runner 写法一致；**远端脚本里每一个可能读 stdin 的子命令（ssh、python、任何解释器）都必须显式 `-n` 或 `< /dev/null`**（CL116 第一次启动就是因为缺这一点失败的），并用"会读空 stdin 的假命令"做本地测试证明脚本能跑到结束标记：
- `tool_241_seg\`：在 241 上部署 rev11 到新目录 `/mnt/evo/thsxw/unitraj_av2_v1/code/task_CL117_rev11`（已存在则 STOP），按 CL121 的规则选空闲卡（已用显存 < 1000 MiB 且无计算进程，先 GPU1 后 GPU0，都不空闲就 STOP），用 `p_seg_241.json` 跑 123 步，输出到新目录 `/mnt/evo/thsxw/unitraj_av2_v1/runtime/task_CL117_seg`（已存在则 STOP），完成后打印步记录文件的 SHA256 与行数。先 `nvidia-smi`。
- `tool_243_steplog\`：对 243 只读读取 seed 1 正式运行的步记录文件中 epoch 1 的前 123 行与对应样本清单（路径从 CL107 的 evidence 与状态读取记录中确定，写进报告并说明出处；找不到确切路径 → 在报告中列为待定，不要猜）。只读，不碰运行中的进程，不向任何终端输入。
- `compare_seg.py`：本地比对两边的前 123 行：`loss_dtype`、`loss_hex`、`lr_hex`、每批样本身份逐项按字节比较，输出逐步差异表；不做任何容差。

**P6 `REPORT_CL117.md` 与 `DELIVERY_MANIFEST_CL117.sha256`**：列出全部交付文件的 SHA256、测试结果、P1 中归入 (d) 的偏离清单（供登记）、未决事项。然后停止。

## 禁止
- 任何 SSH、服务器读取或写入；运行任何服务器工具；安装任何软件包。
- 修改任何已有目录中的文件（包括 rev10 与权威 payload）。
- 超出上面 1–5 条的入口改动；扩大测试范围；顺手重构。
- 对 D2 做出取舍或填写 `data_order_seed` 的 formal 值。
- 在报告中写"预期/预告"的 SHA；只写实测值。

## 停止条件（停止并报告，不自行处理）
- P1 中任何一项无法归类，或实现某条裁定需要改动 `file_list.pkl`、H5、环境文件或 rev10 原件。
- rev10 原有测试在改动前就不能全部通过。
- 本地预算模式无法在不改变 243 账本模式行为的前提下实现。
- 任何需要服务器信息才能继续、而现有报告里没有的事实。

批准语句：「批准 CL117：训练入口移植本地实现（rev11）」
