# A4 codec-1 执行请求 v2 草案

**DRAFT，未完成、不可执行。** 合同 `SF-OBS-BOUNDARY-20261026-v1`。用途为 `calibration_pilot / A4_calibration_only`，`not_confirmatory=true`。本请求只准备 codec-1。raw 与 output_only 只列前置决定，分别批准后才能运行。

## 入口与固定字节

| 项目 | SHA-256 |
|---|---|
| `../POST_20261103_A4_EXEC_PREP_V1/a4_remote_stage_v2.py` | `fd935ac999b681dd9664f394535eb3771120343d046b79266c6f3c256c6fba7a` |
| [codec-1 spec](DRAFT_V1/A4_CODEC1_SPEC_V2_DRAFT.json) | `735f20edecbf5d105fbf0fdb679a072a94f99163851f97293337cb64f6e70a71` |
| [三阶段 plan](DRAFT_V1/A4_CODEC1_PLAN_V2_DRAFT.json) | `acdfc604863e22fb869b9c28855e8d30706ac743930b7f0535af8ab7589374f5` |
| [codec-1 request control](DRAFT_V1/A4_CODEC1_REQUEST_CONTROL_V2_DRAFT.json) | `2464b7fca2fbdb4b745c0802256627c68cfc2b8a2a7ace1777890457407d13f7` |
| [GPU 只读 probe 批准草案](DRAFT_V1/A4_GPU_IDLE_PROBE_APPROVAL_V1_DRAFT.json) | `cf8ac5f6e6877b8a8128bfc7cfa77e44be8c52a2becc57cbe690f747dcd58803` |
| [生产模块、native 源码及证据清单](DRAFT_V1/A4_CODEC1_SOURCE_PINS_V1.json) | `1b5a0c7be542ee4ccc4583445368372223d7cd8420efe404c622899cf45d90b5` |

未来批准的远端任务入口形态为 `python -I -B <绝对路径>/a4_remote_stage_v2.py codec-1 --spec <绝对路径> --spec-sha256 <已复审且获批的SHA>`。`a4_remote_stage_v1.py` 和历史 `A4_EXECUTION_REQUEST_V1_DRAFT.md` **不得用于执行**。v2 的 whole-task 单调时钟自 `run()` 起，含模块/plan/control 认证、worker 与提交，取任务限时与授权剩余时间的较小值。CLI 的有界 spec 读取在计时起点之前，沿用已登记的 non-blocking。

## 仍待补齐

- 本地 K 冻结事实已登记为 E=4、M=2、N=2、n_min=30。A4 所需的预注册 K 条目仍待用户批准写入。plan 的 K 状态为 `PENDING_PREREGISTRATION_APPROVAL`，保留真实冻结、选取完成和 V3 决定 SHA。
- plan 要求两个 native 阶段共同的 provisional U、20 次验证、全部阶段的时限和产物上限，并提前要求两项 `codec_reference_sha256`。新 codec-1 尚未产生，后两项保持 `null`。当前 v2 整体 plan 门禁存在启动先后依赖，须先解决并复审。具体依据见[交付复审请求](A4_CODEC1_READINESS_DELIVERY_REQUEST_V1.md)。
- [U 与资源决定材料](A4_U_AND_RESOURCE_DECISIONS_V1.md)列出供选择的 H 与预算候选。真实 spec 的 paired U、stage-2 数字上限以及所有任务限额保持 `null`。raw 与 output_only 将用 `q=full`、seed 1001、lr 3e-4、分别使用 `raw_waypoint` 和 `output_only_frozen_D`，引用同一已验收的 codec-1。这里的 H 是待批准试跑期限，正式 U 仍须按预注册冻结。
- 四份 D0/V0 清单的本地候选 SHA 已验证格式。真实 D0/V0 角色根、部署后四份最终清单、模块和模型源码的远端绝对路径、控制及唯一输出根待填。旧资产 denylist 的 SHA 已记录在 source pins。任何汇总或读取真实 D0/V0 都需独立批准。
- A4 专用远端 transport、动作门禁和证据回传仍待单独交付复审。后续须指定准确命令、设备与资源、时钟和静默窗口，按用户逐动作授权。运行一次后先关门禁、再验收并登记。本地和服务器记录各自起止时间。失败、超时或状态未知保留现场，无自动重试、恢复、清理或串联。当前 hold `read2-final-20261105-hold` 继续适用。

## codec-1 复用五条件

| 条件 | 启动前核对与现状 | 完成后核对 |
|---|---|---|
| 1. 完全按登记规格执行 | 当前预注册 `codec_training_and_selection_provenance`、request control、source pins 固定参数和实现。codec-1 seed 1、完整 400 epochs、原生 TrajectoryVAE hidden 128/LayerNorm、latent 8、输出 30×2。Adam lr 1e-3、batch 128。生产 loss 为 10×重建 MSE、3×`mu[:2]` 对物理特征 anchor MSE、0.2×原生 Jacobian 正则（10 个采样）、0.01×KL。物理归一化只用 D0；每 epoch 用 V0 posterior mean 重建，取按记录加权的米单位 ADE 最低 epoch。**规格已核对，执行待证。** | 核 `provenance.json` 中 `training_request/result`、实际模块/native 源码 SHA、400 次 history、最小 V0 ADE 与 `best_epoch`、D0 physical stats 来源。较早 best epoch 不缩短训练。 |
| 2. 与正式实验使用同一代码及最终 D0/V0 清单 | [D0/V0 清单与来源索引](DRAFT_V1/D0_V0_MANIFEST_SOURCE_PINS_V1.json)固定 307 份终态回执和 614 份单父 manifest，四个角色级候选 SHA 见交付复审请求。训练模块 `formal_codec_train_v2.py` SHA `469821f8962b35593c2ad22964c90c12eec63401ba9720611b6ae42c2b202a26`，捕获 native VAE 及其余代码 SHA 见 source pins。**本地来源核对通过，最终部署及正式同绑待证。** | A4 和正式请求的四份最终 manifest、全部相关训练和 native 源码 SHA 必须相同。逐 SHA 对照 A4 provenance 与最终正式请求。正式 loader 会检查四份数据 SHA，复用审查同时单独检查代码 SHA。 |
| 3. 完整来源账本 | **PENDING_AFTER_RUN**。验收位置与方法见下节。 | 核验 checkpoint、所选 epoch、V0 曲线、代码和数据 SHA、归一化、资源、双侧起止时间及成功收据。 |
| 4. 两条 native run 只校准 | plan 的共同授权边界 `not_confirmatory=true`。raw 和 output_only 的未来控制须分别明确同一字段。**草案已标识，正式运行登记待证。** | 正式 q×head×seed×codec×trial 索引排除这两条校准；校准实际成本（包括失败）照记。 |
| 5. 复用决定先审查登记、后启动 | 复用决定 SHA `b7915ce244a7872754465c768404baee73cf8f22eefe0cbbf1fce7bf6249f546`；fresh Codex 决定文本 PASS SHA `221ca80626f25d952ab504c19c5c4298a68ff628ede4981a9e4eb04ca1e3e6b0`。审查者 `/root/codec1_reuse_decision_review`，请求 GPT-6-Astra/ultra，实际服务模型未确认。相对 Claude 决定文本为 cross-model；相对 Codex 执行仍 same-family/provisional。2026-11-03 08:25:30.649342 UTC 的登记记录 SHA `a9b254357ab36227fb839cb116dce13664e18024ab35ecd37122d3ba883afa62`，对应 tracker 第 1427 行与 AMENDMENT 第 504 节。**登记已核，实际启动时序待证。** | 保留启动前审查登记证据，比较实际启动时间。交付复审、用户逐动作批准与复用验收各自独立。 |

### 完成后验收

计划在经批准的唯一 codec-1 输出根中验收 `checkpoint.pt`、`provenance.json`、`completion.json`。校验大小和各自 SHA，检查 completion 的父 supervisor 成功、child exit 0、attempt/request/freeze/artifact 关联。provenance 核 400 epochs 的连续训练、V0 曲线、最佳 epoch、D0 归一化、四数据 SHA、生产与 native SHA。动作记录补齐本地/服务器起止时间、共享资源状态、资源限额、实际 worker/总耗时、stdout/stderr 与回传字节/SHA。具体路径和回传上限随正式 transport 草案固定。逐项验收后才提交 codec-1 正式复用批准；codec-2 继续沿用已登记设计。

## GPU 只读 probe

未来需独立批准 `a4_gpu_idle_probe_v1.py`（SHA `d518464441ed3b9c99bb0d9c30f04bb62f62fd2694e0bd0ec64f8b93aba4dc29`）及精确的审批 JSON SHA。仅一次执行以下两条只读命令，各自 10 秒超时。入口检查命令返回的 stdout 不超过 65,536 B，拒绝 stderr 与异常格式。

```text
nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=pid --format=csv,noheader,nounits
```

恰好一个 GPU，计算进程数 0 且显存使用严格低于 1024 MiB 才是 exit 0。忙为 exit 3；查询或格式失败为 exit 2。无 CUDA context、无训练权限、无自动轮询或重试。探测结果只反映当时状态。实际任务启动前仍须走原现场空闲检查。
