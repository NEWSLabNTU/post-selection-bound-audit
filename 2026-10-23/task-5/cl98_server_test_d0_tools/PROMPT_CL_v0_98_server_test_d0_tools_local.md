# PROMPT — CL v0.98 现有实验步骤的服务器执行入口（本地准备）：T0＋T1 单元，D0 两阶段

> **状态：** 审查方草稿，等用户审定后派发。
> **范围：** 只做本地实现与测试。不连服务器，不 SSH，不部署，不停服，不迁移。服务器上的每一次执行都另行批准。

## 0. 依据与边界

**依据**（任何冲突都以排在前面的为准）：
1. `cl98_server_test_d0_tools\RULINGS_2026-10-31_1811_cl98_scope.md`（3479f038…）：用户 18:11 原文。
2. `plan_2026-10-31_first_training\RULINGS_2026-10-31_1552_baseline.md`（0f50db41…）与 `FIRST_TRAINING_CHECKLIST_v1.md`（9853633e…）。
3. CL94 rev2：清单 `rev2\DELIVERY_MANIFEST_rev2.sha256`（a1c7d508…），报告 `rev2\REPORT_rev2.md`（ca3b9a39…）。服务器测试计划用 `rev2\SERVER_TEST_PLAN_CL94_v2.md`，迁移计划用 `rev2\LEDGER_ADAPTATION_PLAN_A.md`（版本以 rev2 清单为准）。
4. CL94 rev1 附言 e96e6304…，补充裁定 1 8592e232…，补充裁定 2 2abd2a32…，rev2 附言 3400b496…。

**定位：** 这是现有实验步骤缺少的执行入口，不是通用部署平台。

**复用，不另写同类东西：**
- CL97 的 runner 框架：`runner_common_cl97.py`、`remote_lib_cl97.py`。stdin 绑定 SHA，每次 SSH 一次性执行，有证据目录和退出码表。
- CL92 fix4 的有界读取函数：拒绝链接、四态、`-S` 启动。
- rev2 的入口、启动器和 `ledger_migration_l2.py`。

**一律沿用的安全约束：**
- 每次执行前先跑 `nvidia-smi`。
- 不 kill、不修改其他用户的进程，尤其不碰 `nvidia-cuda-mps-server`。
- 不用 sudo，不把大数据复制到 `/home`。
- 不删除服务器上已有的文件，本次自己新建的除外。
- 不装、不升级 NVIDIA driver 或系统级 CUDA。
- 路径、依赖版本或实验逻辑拿不准时，停下报告。
- 不向已存在的终端发送输入。
- 只用 `ssh -i … -o BatchMode=yes`，不复用任何已有认证状态。
- 每次 SSH 单独批准，只尝试一次，不重试，不并行。

## A. 第一交付：T0＋T1 单元

### A1. 入口改动：给 `--stop-after imports` 一条最小配置路径（用户 18:11 第 3 点）

- **现状：** `rev2\src\train_entry.py` 第 632–643 行先跑完整的 `entry_config.resolve` 和 `check_flow`，再构造账本 backend，之后才进入 `run_inner`。所以 T1 也要预算、输出根这些 T-pack 字段。
- **改法：** 只对 `--stop-after imports` 生效。
  - 仍走同一个启动器、同一套导入检查（rev2 的六类结构化报告、空批准表、完整性硬拒绝）。
  - 只校验 T1 实际用到的字段：环境、启动器、源码绑定和导入绑定。
  - 不构造账本 backend，不要求训练、恢复、预算、输出根字段。
- **不做的事：** 不另写导入探针，不允许用虚构预算凑数。T2 及以后的步骤仍走完整校验。
- **交付形式：** 复制 rev2 的 src 和 tests 另存修订，附 diff。
- **反例测试至少包括：**
  - T1 缺训练字段时照常运行；
  - T2 缺训练字段时仍被拒；
  - T1 的完整性错误仍被拒；
  - T1 不触碰任何账本接口。

### A2. 单元组成与停止点

一次申请、一次 SSH，内部按顺序设停止点。如果执行方认为必须拆开，在报告里写明理由，由用户决定。

1. **前置：** `nvidia-smi`（含 compute-apps）、身份、时钟、`boot_id`。
2. **部署测试代码：** 在 `project_root` 内新建目录，排他创建，路径在申请里写定。只写入 A1 修订后的入口代码、启动器和必要的源文件；逐个写入后回读核对 SHA。不覆盖，不删除。部署后停止点：任一文件不符就停。
3. **T0 只读读取：** 范围按计划 v2 的 T0 一节：
   - 12 份源码；
   - precision 解析链文件；
   - `upstream_config_yaml`、`method_yaml`；
   - `unitraj_root` 下的绑定源文件；
   - 四个 `.pth` 的全文与 SHA。

   另加用户 15:52 第 6 项要求的第 9–20 批回执（见 A3）。不读 H5，不做目录普查。
4. **生成 T1 配置：** 按预先批准的确定性规则生成，见 A4。生成后停止点：规则有任何条件不满足，就不执行 T1。
5. **空表 T1：** 运行 `--mode segment --stop-after imports`，批准表为空。返回 0 就保留空表；因环境问题返回 9，就把完整读数带回，交用户集中裁定。不为走流程强造一次失败，也不加第二次 T1。

### A3. 第 9–20 批回执（只读）

只读下表 12 个文件，先核对回执 SHA，再提取 `0.h5` 和 `provenance.jsonl` 的记录值。SHA 不符时只登记，不提取，也不补查。

| 批 | 路径（`/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/` 下） | 已登记回执 SHA |
|---|---|---|
| 0009 | `train-s02-batch-0009/run-1793170699599229445/BATCH_RECEIPT.json` | d06936419f02b036425f5b593be646bfa22d967c2bced8b40c43b8475de7eaba |
| 0010 | `train-s02-batch-0010/run-1793170699599229445/BATCH_RECEIPT.json` | acf035d72d1a056bd99e461b0a2d144232fff7a22801e215bd5c80f926e8bcc4 |
| 0011 | `train-s02-batch-0011/run-1793170699599229445/BATCH_RECEIPT.json` | c76028dd05e65aa7e3a9a63853ffe590c95d78855b99f7e9728b3b5c8923ef7b |
| 0012 | `train-s02-batch-0012/run-1793170699599229445/BATCH_RECEIPT.json` | 2635996c6e18e96a0287d3141521807818591c744d144cce119e3d706fcdd6c7 |
| 0013 | `train-s02-batch-0013/run-1793170699599229445/BATCH_RECEIPT.json` | f64ef8eac9d9936da0912a29561ee4a99989bca94d2df2ccbfb8834bd0c623d5 |
| 0014 | `train-s02-batch-0014/run-1793170699599229445/BATCH_RECEIPT.json` | 970a11900cb93182fb4c1b4df33f2c1fd4231d63f86b526112d265540c83a3db |
| 0015 | `train-s02-batch-0015/run-1793170699599229445/BATCH_RECEIPT.json` | c5ee5ee1e7efbc65d1acdb3a0b5517f5f3a55b161cb32394a54a2108a111b280 |
| 0016 | `train-s02-batch-0016/run-1793170699599229445/BATCH_RECEIPT.json` | c3490a6ac071fb8ae534e62c6023f539b8c5e20d1905824176d6d35fd064637f |
| 0017 | `train-s02-batch-0017/run-1793170699599229445/BATCH_RECEIPT.json` | 122842c4bbe3882ced1d4d667e1a889f53f2c0e7024ca0d7d500f7e76e7ad064 |
| 0018 | `train-s02-batch-0018/run-1793170699599229445/BATCH_RECEIPT.json` | 06f9b62a5d4cc1a84f13f77a04e7d172164c37ef47a528a3d061aa62ffe57ee6 |
| 0019 | `train-s02-batch-0019/run-1793170699599229445/BATCH_RECEIPT.json` | 15e76a2a026e3c8859feb0f60b59f9885d26ca5cf4c1adad3978d84aee229d78 |
| 0020 | `train-s02-batch-0020/run-1793170699599229445/BATCH_RECEIPT.json` | f0a440361bd6189f555a31d575d22b4b43d5090c4ba38e9543aa0edc9c480ee7 |

（来源：`cl93_registration_fill\TRAINING_SET_FREEZE_v5_DRAFT.md`。执行方开工时须对照原文核一遍。）

### A4. T1 配置的生成规则（必须在申请里完整写出，随批准生效）

- **输入：** rev2 模板、申请中已批准的值、本次 T0 读数。
- **用 T0 读数填绑定字段的条件：**
  - CL92 有记录的项：T0 读到的 SHA 必须与 CL92 stdout（6614a79e…）一致才填入。不一致就停在这里，不执行 T1。差异如实报告，原因可能是环境在两次观察之间变了。
  - CL92 没有记录的项：标为「首次读取」后填入，并在报告里单列。
- **其他要求：**
  - 批准表必须为空。
  - 生成的配置完整写入证据，记录其 SHA。
  - 生成规则本身作为一个函数，在本地用夹具测试。

### A5. T1 环境：在申请里集中提出，由用户定

- **[审查方建议] T1 不初始化 CUDA**（只记录 `torch.version.cuda`），cuDNN 运行时版本留到 T2/T4 再读。理由：GPU 是共享卡，CL92 读到有未知进程占用 7,251 MiB；而 T1 的目的只是导入检查。
- **环境变量：** 白名单和取值逐项列出，由启动器在解释器启动前设置或校验。

### A6. 失败、证据与退出码

- 沿用 CL97 的退出码表与证据目录形式。
- 每个停止点触发时，保存已发生的动作和证据，报告后停。不重试，不清理。
- 部署目录在失败时原样保留，并登记。

### A7. 第一交付的内容

- A1 修订与反例测试。
- T0＋T1 runner 与远端脚本、最终 stdin SHA。
- 读写清单。
- T0T1 申请草稿：列出所有需要用户批准的值，包括部署路径、解释器路径、环境变量、CUDA 选项、SSH 上限、各取回上限。
- 夹具测试结果。
- 交付清单。

交付后停。

## B. 第二交付：D0（本地准备；服务器执行分两阶段，各自另批）

### B1. 阶段 1：只读预检（一次 SSH）

读取：
- 守护进程身份：PID、start_ticks、UID、argv、`--config` 路径、socket 路径。
- 实际加载的账本代码与配置的 SHA。
- 数据库逻辑快照及其 SHA。
- ACTIVE 计数。
- HELD 行逐字段（含 973eb53b…）。
- 本账号的在用客户端扫描。

读完停下，交用户看。

### B2. 阶段 2：执行（一次 SSH，须绑定阶段 1 的身份读数）

1. **核对身份：** 重新读取守护进程身份，PID、start_ticks、UID、argv、配置、socket 必须与阶段 1 完全一致，否则停。不按进程名查找或杀进程。
2. **停服：** 只向该 PID 发一次 SIGINT（账本第 633–653 行的 `finally` 会关闭数据库并删除 socket）。
   - 等待有上限，时长写进申请。
   - 只有同时满足以下两点才算停止成功：该身份已退出（按补充裁定 2 的四态判断），且 socket 已消失。
   - 超时仍未退出：报告后停，不改发 SIGTERM 或 SIGKILL。
3. **备份：** 把数据库排他复制到新路径，记录 SHA。L1、L3 的新文件写到新路径，旧文件保留。
4. **L2：** 调用 `ledger_migration_l2.py`，单事务完成。逻辑 diff 只允许出现两处变化，之后回读核对。HELD 973eb53b… 逐字段不变。
5. **L4 重启：** 用新文件和新配置以脱离方式重启守护进程（沿用 CL97 的脱离方式），读回 `status`，核对：
   - 新阶段上限为 17,179,869,184 B；
   - `fixed_overhead_bytes` 为批准值；
   - 旧 HELD 仍在计费；
   - 其余阶段不变。
6. **失败处置：** 按补充裁定 1，先靠事务回滚。只有需要从备份恢复时，才在服务停止状态下核对后恢复。其他情况报告后停。

### B3. 申请中要写定的值

- `fixed_overhead_bytes`：按用户 18:11 第 3 点的语义处理。若训练阶段没有预占和结算之外的阶段级文件，建议值为 0（[已核] 账本第 211 行接受 0 ≤ fixed < cap）；若有，列出具体对象后再给值。不照搬旧阶段的 4 GiB。
- 备份路径与新文件路径。
- SIGINT 的等待上限。
- 两次 SSH 各自的上限。
- 重启后的读回项。

### B4. 第二交付的内容

- runner 与远端脚本：两阶段各一份，stdin SHA 分别绑定。
- 夹具测试：守护进程替身覆盖 SIGINT 正常退出、超时不退、身份漂移、socket 残留、迁移失败回滚、重启失败。
- 读写清单、D0 申请草稿、交付清单。

交付后停。

## C. 不在本 CL 内

- T2–T8 的工具。
- 正式训练。
- 任何批准条目的填写。
- 973eb53b… 的处置。
- 训练前决定裁定单。
- 一切服务器执行。
