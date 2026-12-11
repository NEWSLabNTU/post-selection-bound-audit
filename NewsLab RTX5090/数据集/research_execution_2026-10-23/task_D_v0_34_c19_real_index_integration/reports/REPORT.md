# D v0.34：常规真实路径通过；index-only 在源提交核验处阻断

## 决定所需结果

- **常规路径 PASS（真实运行）**：同一 `convert_nuplan/bin/python`，D 新版 `production_cli.py run` → C v1.9 dispatcher → 2 个原登记 recording／2 个原登记锚点真实转换 → 每 recording 一次提交 → 五文件索引一次提交 → 持久化并核验新 `INDEX_VALIDATION_RECORD.json`。不是派发桩。测试按明确隔离配置在索引后退出，未执行 AutoBot、Wayformer、H5 或训练。
- **index-only BLOCKED（已执行，非准备状态）**：以第 6 批真实 24 recording 的失败回执、冻结顺序及独立 SQLite backup 作输入；C v1.9 `index_only_entry.py:77–78` 在任何索引预占前拒绝 `source allocated bytes changed since commit`。没有新索引输出、预占、提交或 HELD。D 没有修改 C 或跳过这一闸。
- **生产不变**：a1、a2 各自前后规范业务记录 SHA 相同；原生产 scheduler 仍为四对象唯一打开者。原新旧两笔 HELD、原场景、旧 partial index 均未操作。仅本次新建隔离服务在有限测试结束后按精确身份正常停止；没有生产服务重启。
- **预算 DRAFT 的四道数值闸通过，不等于恢复获准**。所有生产、关闭、恢复、续跑、WF、全量 H5、训练标志为 false。

## C 当前必须处理的接口缺口

`SOURCE_ALLOCATION_BLOCKER.json` 的服务器取样时间为 `2026-10-24T21:45:15.149980981+08:00`。

24 个 recording 中，仅 ordinal 0（`2021.05.21.11.47.54_veh-27`）分配量不同：

| 字段 | 实测 |
|---|---:|
| 原账本提交 | 937,721,856 B |
| 当前同口径树分配 | 937,713,664 B |
| 原提交减当前 | 8,192 B |

其余 23 个当前分配量等于提交量。首个 recording 的原整树哈希是 `153e6d76ec5f51b11248f7184b372a5d1b0a68eaad713ed8404497abe3c0848f`，当前按同一“相对文件路径+NUL+文件内容”算法是 `afa2b0fe28684895d55c2640b39e70072b77267ca55abf2051a1ab0f0d5f472c`，也不相等。因此仅放宽分配量相等条件，仍会被 `read_recording_inputs()` 的整树哈希条件拒绝；不能据差 8 KiB 就声称已证明具体清理原因。

v0.33 已独立保存全部 3532 个发布场景的逐文件 SHA，与各 recording manifest 完全一致；24 recording 顺序、summary/mapping 键顺序与冻结 batch_rows 闭合。这证明发布场景内容，不证明原提交包含的辅助/runtime 文件整树从未变化。C 需要明确并实现**旧已提交 recording 的可复用内容绑定**，保留原账本提交/事件证据，同时区分发布内容与辅助树；不能把整树条件直接静默跳过。D 未改 C，待所有者交付后才继续受影响步骤。

## 实际测试证据

### 常规微批

回执：`server_evidence/ordinary/dispatch.result.json`；真实 D CLI exit 0 在 `server_evidence/a1/reports/ordinary_cli.exit.json`。

- 2 recording／2 scene，原微测 tiny01，身份/顺序未重选。
- scene+index 总提交 `8,052,736 B`；索引提交 `40,960 B`。
- 索引五 payload 逻辑合计 `21,573 B`；按五文件分别取整+余量后，实际申请并获批 `368,640 B`，writer 使用的 grant 正好等于计算需求并成功。
- index 最大值 `134,217,728 B` 是最大 **reserved**，不是 payload 额度，也没有把该最大值全额预占。
- 新验收记录 SHA `a89efb8d86b5a3e68aa9102d89d7f0e6abb61f8016793310f456d70a237e6a86`；adapter 持久化后实际调用 C resolver，返回路径及五文件哈希均绑定。记录状态仅 `INDEX_COMMITTED`，不是样本门控 PASS，更不是训练批准。
- server namespace：`/mnt/disk1/thsxw/unitraj_av2_v1/isolation/d34_idx_a1/regular`。

### index-only：两次均为写前停止

1. a1：D 的 backup 被自己的非 immutable 辅助读函数打开，产生 0 B WAL 与 32768 B SHM，C 拒绝非独立快照。无索引 reserve。旧证据保留。
2. a2：新目录、新 SQLite backup，使用 immutable 只读核验，完整性 `ok` 且无侧文件；C 随后在真实源 recording 提交一致性处拒绝。无 reserve/输出。常规微批没有重跑。

源快照是 SQLite 支持的 `Connection.backup`，来源连接为 mode=ro；不是裸拷贝活库。生产记录、原备份和旧 partial 文件均未改。

下列真实规模用例仍 **NOT_RUN / blocked by source preflight**：3532-scene 五文件成功写入；新旧 summary 逐项语义及键序对照；旧 partial resolver 拒绝；实际 index-only 超最大额度预占前拒绝且无 HELD；少一个 allocation quantum 写前拒绝；真实副本额外 HELD 拒绝。C 11/11 本机合成测试不替代这些结果。常规微批已经证明其自身 exact required grant 能成功，不把该小规模结果推广到全部用例。

## 预算草案

`config/MACHINE_PLAN_DRAFT_V0_34.json` SHA：`04fc6e9330929b96840119f729f6e65b72f5ecb2f2cd24bb849758158b4bfde8`。

- 第 7–20 批仍 436 recordings／49,751 anchors，批次顺序和冻结样本不变。
- recording 新 logical = 原 logical ×1.25 向上取整到 4 KiB，initial=max；共享函数仅加一次余量。合计新 reservation 上限 `438,498,009,088 B`；最大单笔 `5,015,048,192 B`。这是操作余量，不保证未来数据必然适配；不启用扩额链。
- 第 6–20 批 15 个新 index：15 × 128 MiB = `2,013,265,920 B`（1.875 GiB）。不再并列旧按 anchors 常数项。第 6 批原 24 recording 的 `13,609,668,608 B` 已提交，不再 reserve 或重复计费。
- 当前旧 index HELD 38,092,800 B 和旧零写入 HELD 1,073,741,824 B 各在现状 reserved 中计一次。当前 `inflight_unwritten=1,075,056,640 B`；已落盘字节不从 df 再扣一次。
- scenes 完成投影 `697,354,784,768 B <= 900,000,000,000 B`，余量 `202,645,215,232 B`。
- scenes 即时含最大下一笔投影 `261,858,557,952 B <= cap`。
- 当前 available `8,311,254,433,792 B`；扣在途未写和最大下一笔后 `8,305,164,328,960 B >= 4 TB`。
- 扣在途未写及全部剩余 scenes + AutoBot 任务上限后 `7,853,847,318,528 B >= 4 TB`。
- AutoBot/Wayformer stage next/completion 闸也逐项列于 `BUDGET_NUMERIC_CHECK.json`。WF future=0，因为仍未授权；既有占用仍保留计费。

以上是当前快照下的保守 operational-max 完成预测，并非物理硬上界或分层均值估计。四闸都仍为 hard reject，等号通过。执行前仍需新鲜检查。本 draft 明确不可直接生产启动。

## 固定四列余量证据

`FOUR_COLUMN_MARGIN_TABLE.json` 共 126 行：批 2–6 的 120 recording、5 个旧 index、1 个新微批 index。实际提交/残留、初始/最终预占、最大额度、写前峰值需求分开；新微批峰值未取回则明确 null/NOT_RETRIEVED，不用计算值冒充实测峰值，不为此重跑。

## 下一步边界

仅 C 的源提交核验接口阻塞 index-only 真实规模接合。D 的普通路径已完成，不应重跑。收到 C 的局部修订后才能在新隔离目录继续上述未运行用例；不自动把隔离成功转成生产批准。本轮没有 close-held、生产第 6 批恢复、批 7–20、H5 或模型任务。
