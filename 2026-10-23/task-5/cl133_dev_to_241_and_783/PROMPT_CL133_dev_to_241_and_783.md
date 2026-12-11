# PROMPT CL133：dev 数据搬到 241，并补齐 783 个缺口 ego（Claude Code）

用户 2026-11-11 15:37（+08:00）同意："同意"。他同意的是以下安排：
- dev H5 和 dev 场景一次性从 243 传到 241 `/mnt/evo` 的新目录；
- 之后 783 个缺口 ego 的补齐和重现验证在 241 上做，不在 243 上做（243 的 sda 被种子 1 占约 81%）。

`T5` = `D:\Codex\2026-10-23\task-5\`。`P` = 243 的 `/mnt/disk1/thsxw/unitraj_av2_v1`。

## 0. 背景（必读）

- `T5\cl131_post_seed2_tools\REPORT_CL131_A.md` §1.2、§1.4：dev 数据的位置与 SHA、dev H5 的构建工具与配置、783 个缺口的来源（`trajectory_filter` 第 1015 行的移动距离 < 2 m 对 ego 同样生效）。
- `T5\plan_2026-10-31_first_training\GATES_SIGNOFF_RECORD_v1.md`（`41f7af8e…`）第二节、`RULINGS_2026-11-03_1640_gates_signoff.md`（`ef6b3b19…`）：
  - 评估总体是冻结的 2,915 个合格 ego 对象；
  - B1 补齐"须不改变上下文、坐标、时间切片或预算，合并后不重不漏"；"配置开关不算正确性证明"；
  - 乙层要闭合三项：B1 实现验证、783 项独立确认、dev-v1 残留验收。"dev-v1 残留验收"指什么，请从 CL82/CL85 等材料里找出原文；找不到就在报告里写"未找到"，不要自己定义。
- CL131 阶段 B 正在进行，它的 B8（L_w 计数）等本任务第 1 步完成后在 241 上跑。本任务不碰 CL131 的目录 `/home/thsxw/cl131/` 和 243 的 `P/runtime/task_CL131_probe/`。

## 1. 第 1 步：传输（用户已批准，本地准备好后直接执行）

- **源（243，只读）：**
  - dev H5：`P/data/h5/dev-v1-autobot-full/0.h5`（22,508,087,979 B，SHA `3b1639a8…944c`，全文以 CL82 为准）和同目录 `provenance.jsonl`（`3ee3a65e…968a`）；
  - dev 场景：`P/data/scenarionet/task_D_dev_anchors_2026-10-23_v1/`（2,915 个 pkl，约 11.13 GB）；
  - 清单：`P/code/task_CL75_h5_serial_v4/inputs/dev_scene_manifest.json`（`31a32838…5e75`）、`dev_targets_ego.csv.gz`（`b8437ddb…8b28`）。
- **目标（241）：** `/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/` 下新建子目录，保持源的相对结构。目录名必须含 `dev`（种子 2/3 的训练入口拒绝含 dev 的路径，这样不会误读）。
- **方式：** 由 241 用已有的拉取密钥从 243 拉（`rsync -a`），243 端用 `--rsync-path="nice -n 19 ionice -c2 -n7 rsync"`，241 端 `nice -n 19`。单路传输，不并行。
- **传输前：** 先在 241 上 `df -B1 /mnt/evo`。传输后剩余空间若会低于 150 GB，不传，停下报告。
- **传输后核对（全部通过才算完成）：**
  - 0.h5 和 provenance.jsonl 在 241 上算全文 SHA，与 CL82 的记录一致；
  - 场景：数量 2,915；若 manifest 里有逐文件 SHA 或大小，逐个对照；没有就对照文件数与总字节数，并在 241 上为每个 pkl 算 SHA 存档，作为以后的基线；
  - 两份清单的 SHA。
- 完成后写 `STEP1_TRANSFER.md`（路径、字节数、SHA、耗时），并在对话里告诉用户第 1 步完成，以便通知 CL131 开始 B8。**然后直接进入第 2 步，不用等。**

## 2. 第 2 步：783 个缺口 ego 的补齐（在 241 上，CPU）

**目标：** 产出一份覆盖全部 2,915 个窗口的 dev H5（新文件，不覆盖旧文件），满足：
1. 对 ego 中心对象**豁免** `trajectory_filter` 的移动距离条件；其他条件（类型、有效比例、锚点有效）以及所有非 ego 对象的过滤**一律不变**。
2. 上下文、坐标、时间切片、读取配置（`c99862…`：`masked_attributes=[z_axis,size]`、`remove_outliers=false`、`only_train_on_ego=false`、15 槽、21/60 帧）都与旧 dev H5 相同。

**做法：**
- 以旧 dev H5 的写入代码为基准：`run_full_autobot_h5.py`（`e7f999e0…`）、`base_dataset_provenance.py`（`8eb457b6…`），SHA 核对一致后，只做实现豁免所需的最小改动；改动写成 diff 存档。
- 本地先用合成夹具测：豁免只作用于 ego；非 ego 的移动距离过滤照旧；豁免后的 ego 记录与不豁免时能通过过滤的 ego 记录，在同一输入下逐元素相同。
- 241 上先验证环境：`/mnt/evo/thsxw/unitraj_av2_v1/env/.../unitraj_cu128` 能否导入写入器需要的全部模块（metadrive、scenarionet 等）。缺模块就停下报告，**不安装任何东西**。
- 用新写入器对 2,915 个 dev 场景完整构建一次，输出到 `/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/`。单进程，`nice -n 19`。

**验收（三项都过才算闭合 B1 实现验证与 783 项独立确认）：**
1. **重现：** 新 H5 中与旧 H5 相同身份（recording、锚点时间戳、中心对象 ID）的全部记录（不只是 2,132 个 ego，也包括非 ego 记录），所有张量字段逐元素相同；provenance 中与身份和输入有关的字段相同。任何差异逐项列出，不解释成"可忽略"。
2. **不重不漏：** 新 H5 的 ego 记录恰好 2,915 条，与冻结清单 `dev_targets_ego.csv.gz` 逐行一一对应（无重复、无缺失、无多余）；非 ego 记录集合与旧 H5 完全相同。
3. **783 项独立确认：** 对新增的 783 条 ego 记录，用场景的 `sdc_id` → 规范 ego 轨迹的路径独立确认中心对象就是 ego；锚点帧与冻结清单的时间戳一致；并报告它们在旧过滤下被排除的原因（移动距离值），确认全部 < 2 m。

验收中计算 ego 记录与清单的对应只用身份字段，**不读未来真值字段**（`center_gt_*`、`obj_trajs_future_*` 等）。重现比较需要逐元素比较所有字段时，未来字段只做新旧相等比较，不输出、不汇总其数值。

## 3. 约束

- 执行任何服务器任务前先 `nvidia-smi`；不 kill 或修改其他用户的进程，不动 `nvidia-cuda-mps-server`；不用 sudo；不安装或升级任何东西；SSH 用密钥加 `-o BatchMode=yes`，不向已存在的终端发送输入。
- 不碰种子 1/2/3 的进程、写域和训练数据目录；不碰 CL131 的目录。
- 243 上只读，不写任何文件。旧 dev H5 不改不删。
- 241 上只写 `/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/` 和本任务的临时目录 `/home/thsxw/cl133/`（代码与日志）。
- 不读 confirmation 和 sealed，不列其目录。
- 本机只写 `T5\cl133_dev_to_241_and_783\`。
- 遇到不确定的数据路径、依赖版本或实验逻辑，停下报告，不要猜。

## 4. 停下报告的条件

源文件 SHA 或大小与记录不符；241 空间不足；传输后核对不过；写入器 SHA 与记录不符；环境缺模块；需要改动豁免以外的写入逻辑；验收任一项不过；"dev-v1 残留验收"的含义需要用户决定。

## 5. 交付

`REPORT_CL133.md`（第 1 步与第 2 步分节，含验收三项的结果表、diff、所有路径与 SHA）、`STEP1_TRANSFER.md`、`SHA256SUMS_CL133.txt`。
