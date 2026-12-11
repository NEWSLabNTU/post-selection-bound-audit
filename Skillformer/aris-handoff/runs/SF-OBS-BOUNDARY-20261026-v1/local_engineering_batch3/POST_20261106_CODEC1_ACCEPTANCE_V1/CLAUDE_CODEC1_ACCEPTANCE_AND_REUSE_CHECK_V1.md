# codec-1 验收与复用五条件核对 V1

日期：2026-11-06
合同：`SF-OBS-BOUNDARY-20261026-v1`
审查者：Claude Opus 5.5（`claude-opus-5-5`），Anthropic，cross-family，会话不是 fresh。
范围：只核对本机已回传的原件，没有连接服务器。

**结论：验收 PASS。复用条件 1、2、3、5 已满足；条件 4 尚待以后核验，目前没有违反。codec-1 可以作为正式 codec-1 复用，前提是正式网格阶段继续满足条件 4。**

## 原件

条目 `a4_codec1_task_20261106_v4` 的 ATTEMPT1。SUMMARY 显示 status=PASS、ssh_exit=0、retry=false、cleanup=false，hold 未释放。

| 文件 | SHA-256（本机重算） |
|---|---|
| checkpoint.pt | `6a315eaf34dd951f0a3efe08f3eb405ab3ca7edcd821645aba46965656157ae4` |
| provenance.json | `972446cbc17729f6187cbca5e76e32ab53129cbe39b001b70586d758ae9a054d` |
| completion.json | `82bd16a0aba46fbec1d28da1549634274fd7ee91f367f167241b4bcc933909d6` |

completion 内容：`ACCEPTED_BY_PARENT_SUPERVISOR`，SUCCESS，child exit 0。它记录的 checkpoint 和 provenance 的 SHA 都与重算值一致，`request_sha256` 等于 provenance 中的 request，即 `5c9fe18c…`。

## 结果

- 400 个 epoch 全部跑完，epoch 编号 1–400 连续，updates 共 190,400（400×476），所有数值都有限。
- `best_epoch` = 294，`best_V0_ADE` = 0.03365 m。我对 400 点 V0 曲线独立求 argmin，结果相同，且没有并列。
- 选择规则：`posterior_mean_reconstruction_record_weighted_ADE_meters`，在 V0 上选；训练角色和归一化角色都是 D0（physical_stats 由 D0 计算）。
- checkpoint 可以用 `weights_only=True` 正常加载，共 20 个张量、52,812 个参数，全部有限。结构为：encoder 60→128（LayerNorm）→128（LayerNorm）→16（即 μ 和 logvar 各 8 维）；decoder 8→128（LayerNorm）→128（LayerNorm）→60（即 30×2）。
- 资源：worker 用时 5,023 s；两侧墙钟约 84 分钟；显存峰值 allocated 21.1 MiB、reserved 26.0 MiB，上限为 2048 MiB；两次 GPU 观测都是 PASS（空闲 7,997 MiB，2 个计算进程）。这些时间是共卡条件下测得的。
- **需要披露：V0 曲线明显不平滑。** 例如 epoch 50 为 0.105，epoch 100 为 0.189，epoch 200 为 0.095；最后 100 个 epoch 在 0.036 到 0.391 之间波动。这说明登记的固定学习率 Adam 加 Jacobian 正则，训练过程并不稳定。按登记规则取 V0 最小值得到 epoch 294，这一选择本身没有问题；但报告中要附上完整曲线，并说明这种波动。

## 复用五条件（依据 `CODEC1_A4_REUSE_DECISION_V1.md`，`b7915ce2…`）

| 条件 | 判定 | 依据 |
|---|---|---|
| 1. 完全按登记的 codec-1 规格执行 | **满足** | `formal_codec_train_v2.py`（`469821f8…`）中：loss = 10×MSE + 3×anchor + 0.2×Jacobian + 0.01×KL；Adam lr=1e-3；batch 128；seed 1；完整跑满 400 epoch；physical_stats 只用 D0；按 V0 的 posterior-mean 记录加权 ADE（米）选模型。checkpoint 结构与登记的 hidden128 / LayerNorm / latent8 / 30×2 一致。 |
| 2. 代码与最终 D0/V0 清单一致 | **满足** | provenance 的 `data_sha256` 等于最终四个 SHA：`0dfa31ca…` / `7599810f…` / `611ac7f0…` / `c2ffb3d8…`；D0 60,830 条、V0 78,437 条记录 ID 齐全。训练代码 SHA、R03 提取代码 SHA、模型源码 SHA 都已记录。正式 S6 必须绑定同一个 checkpoint SHA 和同样的 codec 模型源码。 |
| 3. 完整来源账本 | **满足** | checkpoint SHA、所选 epoch、完整 400 点 V0 曲线、代码和数据 SHA、归一化来源、两次 GPU 观测、显存峰值、worker 用时、两侧起止时间（本地 16:48:51–18:12:50，服务器 16:46:13–18:10:09，钟差约 159 s）都已记录，并且通过了原有的 completion 验收。 |
| 4. raw / output_only 只作校准 | **待核验，目前没有违反** | 这两个 run 还没跑。到正式网格阶段要核对：正式 run 清单中不包含这两个校准 run，并且它们的成本按实际计入。 |
| 5. A4 启动前审查并登记 | **满足** | 复用决定在 2026-11-03 经 fresh Codex 审查 PASS（`221ca806…`），并登记在 tracker 和 AMENDMENT；A4 首次启动是 2026-11-06。 |

## 后续

- 第二阶段（raw 和 output_only）的 native 显存上限，不能用 codec 的峰值来推算，因为两个模型规模差得太多。要另外估算或测量 native 模型在 batch 32 下的峰值，并由用户确认。
- 吞吐参考：codec-1 在共卡条件下，每次更新加上分摊的验证，约 26 ms。
