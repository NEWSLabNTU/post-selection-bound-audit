# CHECKPOINT_AND_OUTPUT_RULES（DRAFT_NOT_FROZEN）

**状态**：DRAFT_NOT_FROZEN。CL v0.80 P3 生成。生成后不视为已冻结；用户批准后才冻结。

**依据**

| 依据 | 位置 |
|---|---|
| 冻结规格 §5.2 | `cl68_training_gates\TRAINING_CONFIG_FREEZE_SPEC_v0_68_DRAFT.md`（`2c0da0f7…`）第 29 行；v0.68.1 稿 §5.2 |
| 接口对齐 | v0.79.1（`cdf34063…`）§3 |
| 原生入口的行为 | 来源与行号见各条 |

**标记**：未决项标"待裁定"；没有实现证据的项标"需实现证据"。

## 1. 检查点的身份与选择

| 规则 | 来源 | 状态 |
|---|---|---|
| 固定 epoch 数 = 绑定 commit dea7c744 上游 AutoBot 默认值；不早停 | v0.79.1 §3 第 22 行。上游值 `max_epochs: 100` 见 `autobot.yaml` 第 15 行（本地副本 `86c649df…`，CRLF），已抄入 `RESOLVED_MODEL_CONFIG_DRAFT.json` | 规则已写；数值为配置来源抄录，入口最终解析值待核 |
| **主检查点 = 最后一个 epoch** | v0.79.1 §3 第 23 行 | 规则已写 |
| dev matched 最优 epoch 为预登记的补充报告：密封，与主检查点同时报告，不用于放行 | v0.79.1 §3 第 23 行 | 规则已写 |
| B\* 的选择只按协议 7b | v0.79.1 §3 第 23 行 | 规则已写 |
| 原生入口的 `ModelCheckpoint(monitor='val/brier_fde', save_top_k=1, mode='min')`（`train.py` 第 32–38 行）只保留按 dev 指标最优的一份，与"主检查点 = 最后 epoch"冲突 | `train.py` 本地副本 `1e1cdb74…`；S2B 报告第 684 行 | 入口必须偏离：每 epoch 保存、不设 monitor。登记在 `ENTRYPOINT_DEVIATION_REGISTER_DRAFT.md`。**待裁定** |

## 2. 保存内容（冻结规格 §5.2）

**保存项**
- model、optimizer、scheduler、RNG（全部随机源）、epoch、global_step。
- 每 epoch 一个检查点文件，另加最近一次原子进度文件。
- 依据：v0.68 冻结规格第 29 行；TRAINING_CONFIG_DRAFT（`d225fbfc…`）第 18、43 行。

**已有证据（只限 S2B mini）**
- S2B 报告 T1（第 403 行）：自写脚本存 `epoch=0.ckpt`，从它恢复后继续到 `epoch=1.ckpt`。
- 这是 mini 工程冒烟，不是正式入口。

**仍待定**
- RNG 的具体范围：Python、numpy、torch、cuda、DataLoader 生成器。**待裁定**。
- 正式入口的保存实现：**需实现证据**。

## 3. 恢复规则

| 规则 | 来源 | 状态 |
|---|---|---|
| 恢复只接受同一 config / data / code hash | v0.68 冻结规格第 29 行（§5.2）；v0.80 P3 列出（v0.79.1 §3 本身未写这一条） | 规则已写；hash 的具体组成（哪些文件、哪些 H5 SHA）**待裁定** |
| 原生自动恢复路径与保存路径不一致（`find_latest_checkpoint` 搜 `./unitraj/<exp_name>`，保存在 `./unitraj_ckpt/<exp_name>`） | S2B 报告第 685 行 | 正式入口须显式传入恢复路径，不用自动搜索。**待裁定** |
| 恢复测试：从断点恢复后继续到下一 epoch，hash 不同即拒绝 | v0.79.1 §9 | **需实现证据**。S2B T1 只证明 mini 上能恢复续训，没有 hash 拒绝的证据 |

## 4. 输出目录

| 规则 | 来源 | 状态 |
|---|---|---|
| 输出目录固定为 `P/runtime/train_autobot_v1/<seed>/`，不用 Hydra 自动目录 | v0.68 冻结规格第 29 行 | 规则已写 |
| 原生入口 `@hydra.main(version_base=None)` 每次运行切换到新的带时间戳目录，相对路径（`./unitraj_ckpt`、`./cache`）随之改变 | S2B 报告第 686 行 | 正式入口不用 Hydra 输出目录，或固定 `hydra.run.dir`，用绝对路径。**待裁定**（见偏离登记） |
| 长期保留按协议第 111 行 | v0.68 冻结规格第 29 行 | 规则已写 |
| 种子执行顺序：20261006 先行，另两种子为明确待完成项 | v0.79.1 §3 第 24 行 | 规则已写 |

## 5. 需实现证据的项

v0.79.1 §9：以下各项现在都没有正式实现的证据。

| 项 | 要求 | 已有证据 | 状态 |
|---|---|---|---|
| SIGTERM 时保存 | 收到 TERM 先写进度与结果，再退出；worker 不写；无遗留临时文件 | S2B 报告第 392–404 行：自写冒烟脚本的 T2 模拟（只在 CPU 上，mini） | **需实现证据**（正式入口） |
| GPU 外壳 | 内核约束外壳；Landlock 写域只含输出目录与 `/dev/nvidia*`；外壳验证"容器内可见 GPU 且只能写输出目录" | 无 | **需实现证据**（GPU 外壳 V 测试另批） |
| 输出预算 | 检查点与日志的总字节上限，以及超出时的处置 | 无。参考量：S2B 第 351 行 Wayformer 单个 ckpt 182,640,606 B（不是 AutoBot 的数） | **需实现证据**；上限数值**待裁定** |
| 恢复测试 | 同一 hash 才接受；断点后继续；不同 hash 拒绝 | S2B T1（mini，无 hash 拒绝） | **需实现证据** |
| cgroup 内存上限 | 训练外壳的 memory.max | 无 | **待裁定** |

## 6. 不在本稿范围

- GPU 试跑、batch size 试跑、训练：另批。
- 确定性检查（§3.3 第 2 条）只证明固定评估条件下的重复性，不证明训练或断点恢复能重复得到同一结果（v0.79.1 §5 第 40 行）。
