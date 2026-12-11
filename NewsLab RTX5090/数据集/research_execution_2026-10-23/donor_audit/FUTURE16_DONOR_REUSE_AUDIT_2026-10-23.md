# 旧 Q2 `future16` donor 复用核验

**状态：READ-ONLY STATIC AUDIT / REUSE NOT CLEARED**  
**日期：2026-10-23**

## 结论先行

当前证据不足以批准旧 Q2 `future16` 在新 nuPlan split v2 审计中复用。阻断点不是已发现泄漏，而是无法核实三个决定性事实：

1. 本地快照缺少 `legacy_core.py` 中 `future_features` 的实际实现，因而不能列出 16 项逐项语义，也不能闭合预测时域、坐标系、单位、mask/无效值和所有输入依赖。
2. 本地快照缺少 `upstream/teacher_manifest.json` 原件及五个 `motion80/{0..4}.pt` checkpoint；只能从既有审阅报告得知服务器路径，无法独立复核五个 checkpoint 的实际 SHA256、训练身份名单或训练/调参边界。
3. 没有 donor 的精确训练 `vehicle_day`/recording 名单，故不能与新 confirmation 的 243 个精确 `vehicle_day` 做决定性的集合交集。checkpoint 已冻结、推理输入不含 labels，都不能代替训练数据隔离证明。

因此本轮判定为 **不具备合法复用的证据（HOLD）**。这不是判定 donor 一定污染，而是“无法排除与新 confirmation 重叠”。不得通过改换 donor 来绕过本门禁。

## 1. 已实际核到的调用链边界

既有报告将旧 Q2 根限定为 `q2_supplement_v3/implementation_v1`（旧 SF/WF 实现），并给出以下相对路径和文件指纹：

| 文件/位置 | 已登记 SHA256 | 可由现有报告支持的事实 | 本轮原件状态 |
|---|---|---|---|
| `upstream/data.py` | `ac7fe27e597653badbbb518ac6fc88757c44d29a04c878f9299d76dc220213fb` | 35–43、63–65、118–123：加载五个 donor；对每窗/每 outer fold 构造 `obs`，调用 `predict(donors[f], obs)`，再生成 `future_features` 与 `build184` 缓存 | 原件未落在给定本地根；仅有二级审阅证据 |
| `upstream/common.py` | `26b85d4dae7644e59417b4410dc7c93b106949be9739fa37ca107a7fe9370560` | 29–33：绑定 frozen motion protocol、VAE/z 资产及哈希 | 原件未落在给定本地根；无法沿 import 确认 `legacy_core` 的真实模块路径 |
| `upstream/features.py` | `f34ca78667d2ab7ad9a08e4f7bec64a39e5b9cf5d09df855f44e753b951f7988` | 48–53：只断言每 agent descriptor 形状为 `(N,16)`，再构成 64D frozen-future pair block，最终与 shared120 拼成 184D | 原件未落在给定本地根；逐维语义不在该函数中 |
| `upstream/shared_ranker.py` | `c3b9b5155ecb83f30046ab175015247c1f201fbc7745a6d4b212c05c08c21819` | 184D selector 的网络外形 | 原件未落在给定本地根；与 donor 训练身份无关 |

现有二级证据同时记录：`obs` 仅包含 `pool / ego / present / history_times / ego_present / skill_eligible`，并断言 `labels` 不在 donor 输入。这只能证明旧推理入口的直接输入未显式传 labels，不能证明 donor 的历史训练集未包含当前 confirmation 身份。

## 2. `future16` 的 16 项语义、时域、坐标与有效性

| 待核项目 | 本轮可确认内容 | 判定 |
|---|---|---|
| 维数 | 每 agent 为 16 维；`build184` 接收 `(N,16)` | 已确认到形状层 |
| 16 项逐项名称/数学定义 | 现有 `features.py` 二级证据只见形状断言；真实生成函数在缺失的 `legacy_core.py/future_features` | **无法确认** |
| 预测时间范围、步长、采样率 | 缺生成函数和 frozen motion protocol 原件 | **无法确认** |
| 坐标系、原点、朝向、单位 | 缺生成函数和坐标变换依赖 | **无法确认** |
| validity/mask、缺失轨迹填充值 | 缺生成函数及 donor 输出契约 | **无法确认** |
| 是否可能吸收未来/标签 | 调用处 `obs` 无 labels 是局部正证据；但 donor 训练数据与 `future_features` 内部依赖未闭合 | **不能判安全** |

最小补件是：与上述 SHA 锁定版本对应的 `upstream/common.py`、其实际 import 解析到的 `legacy_core.py`（含 `predict` 与 `future_features`）、frozen motion protocol 配置以及这些文件/配置的 SHA256。无需提供任何 confirmation DB 或结果。

## 3. checkpoint 身份与 SHA256

现有审阅报告记录的五个 checkpoint 路径为：

```text
/root/autodl-tmp/selector_selection_conditioned_v1/motion80/0.pt
/root/autodl-tmp/selector_selection_conditioned_v1/motion80/1.pt
/root/autodl-tmp/selector_selection_conditioned_v1/motion80/2.pt
/root/autodl-tmp/selector_selection_conditioned_v1/motion80/3.pt
/root/autodl-tmp/selector_selection_conditioned_v1/motion80/4.pt
```

本轮按约束未连接服务器，给定本地根中也没有这些 checkpoint 或 `teacher_manifest.json` 原件。因此：

- 实际 checkpoint 文件 SHA256：**不可复核**；本轮没有加载模型，也没有对大模型做反序列化。
- manifest 声称的五个 SHA256：**原件不可见，不能抄作已独立核验结果**。
- checkpoint 内部训练轮次、optimizer state、best-step/early-stop 身份：**不可复核**。

最小补件是 `teacher_manifest.json` 原件（含其自身 SHA256），以及五个 checkpoint 的离线 `sha256sum` 清单；若 checkpoint 资源可控，再只做流式哈希，不加载权重。

## 4. donor 训练身份、调参与 fold 映射

现有报告称 `teacher_manifest.json` 记录各 donor 的训练 scene/recording，并由 `data.py` 按 outer fold 索引 `f` 选择 `donors[f]`。由于 manifest 原件和名单缺失，本轮不能给出：

- donor 0–4 各自训练的精确 scene/recording/vehicle-day 名单；
- donor 的 validation/调参/early-stop 数据；
- donor fold 与旧 Q2 outer fold 的逐身份排除关系；
- 旧 fold 到新 split v2 vehicle-day fold 的合法映射。

新协议的 fold 规则已明确：每个城市层按 `SHA256("selector-fold-v1|" + vehicle_day)` 升序并从 fold 0 开始轮转分配，且 auxiliary network 也必须 fold 内隔离。旧 donor 的整数编号 `0..4` 不能仅凭编号等同于新 fold 0–4；必须用精确 canonical `vehicle_day` 名单重建并证明每个评估日未进入对应 donor 的任何训练、验证、调参或 checkpoint 选择数据。

## 5. 已批准 ID 元数据的精确集合核验

本节只读取登记 CSV 的身份元数据；未读取 DB、轨迹、标签、收益或 confirmation 结果。集合键使用 CSV 的完整 canonical `vehicle_day` 字段（如 `2021.05.17_veh-35`），没有用 recording 前缀猜测“物理车”。

### 5.1 新 confirmation 边界

- `split_registration_v2/splits/confirmation_recordings.csv`：243 行、243 个唯一 `vehicle_day`。
- SHA256：`e0a2073f17297a5d72a81e958339a193eb91c24f172d611149514c51c9572494`。
- split v2 登记报告与 JSON 均记载 confirmation 为 243 recording / 243 vehicle-day。

### 5.2 旧 mini 与旧 80 开发日相对新 split v2

| 已知旧集合 | 精确规模 | 与新 train 的交集 | 与新 development_v2_full 的交集 | 与新 confirmation 243 日的交集 |
|---|---:|---:|---:|---:|
| v1 `development_recordings.csv` | 80 recording / 80 vehicle-day | 80 日 | 0 日 | **0 日** |
| v1 `mini_membership_check.csv` | 52 recording / 35 vehicle-day | 52 recording / 35 日 | 0 recording / 0 日 | **0 recording / 0 日** |

相关身份文件 SHA256：

- v1 `development_recordings.csv`: `4c92ec62f45ae9aae9f785abb2812953ad7a8e945c7a9be9ffed5654c03e329a`
- v1 `mini_membership_check.csv`: `1075e5becda832474c1c59ea81cbaf62a16485d515cfc7396a15d675f60e0fc4`

这证明旧 mini 和旧 80 开发日如今都位于新 train，且它们本身不与新 confirmation 243 日重叠。**但它不证明 motion donor 的训练数据仅由这两个集合组成。** 在 donor 精确训练/调参名单缺失时，仍然必须写“无法排除 donor 曾使用新 confirmation 身份”。

## 6. 调用次数、缓存与原协议成本档

冻结协议 `EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md:247–255` 要求：

- 主成本档每窗恰好一次**目标预测器**前向；selector 不得为候选反复调用目标预测器。
- 端到端计时包含候选构造、**辅助网络**、selector 和一次目标预测器前向；缓存 oracle 特征不属于部署输入。

旧 motion donor 有独立的 checkpoint 和 `predict(donors[f], obs)` 调用，因此它是独立辅助模型，不是目标预测器的那一次前向。旧链的实际计数应区分：

1. **历史离线缓存构建**：为一个窗口生成全部五个 outer-fold 版本时，每折调用对应 donor 一次，即 5 次 donor forward / window，随后写入 `features{f}.npz`。
2. **selector 从既有缓存推理**：0 次 donor forward，但这只省掉离线重算，不代表部署成本消失。
3. **未预缓存的单一 fold 在线/真实部署路径**：至少 1 次相应 donor forward / window，再加 1 次目标预测器 forward / window；`timing.py:35–55` 的既有审阅记录明确在线计时会实际调用 donor。

所以，若未来16获准复用，报告必须单列 donor latency/显存并计入完整管线；不能只报 selector 读取缓存的时间，也不能把 donor 计入“恰好一次目标预测器”而不另账。

## 7. 复用准入门槛

只有以下证据全部齐备并通过，结论才可从 HOLD 改为可复用：

1. 固定版本的 `common.py`、真实 `legacy_core.py/future_features`、motion protocol 与 VAE/z 资产路径及 SHA256，完成 16 项、时域、坐标、单位、mask、缺失值和输入依赖的逐项审计。
2. `teacher_manifest.json` 原件及自身 SHA256；五个 checkpoint 的路径、离线 SHA256 与 manifest 一致。
3. 每个 donor 的 train/validation/tuning/checkpoint-selection 精确身份名单，至少落到 canonical `vehicle_day`；逐 donor 与新 confirmation 243 日做严格集合交集并得到 0。
4. 用新规则重建 vehicle-day 5 folds，证明每个评估日对应 donor 对该日及其全部 recording/window 完整排除，而非按 recording 名前缀或 donor 编号推断。
5. 在冻结硬件与 batch=1 协议下，将在线 donor forward 纳入 median/IQR/P95/peak-memory 与调用计数。

## 8. 本轮读取的主要本地证据

- `D:\Codex\2026-10-22\task-2\POLICY_DEFINITION_REVIEW_READY_V0_1_2026-10-23.md`，SHA256 `c4598a30dc164182fb7ae05d493a05c18a975e569e5cd532e010a09cf63ce1d6`
- `D:\Codex\2026-10-22\task-2\IMPLEMENTATION_READINESS_INVENTORY_2026-10-23.md`
- `D:\Codex\NewsLab RTX5090\冻结实验协议与数据边界\EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md`，SHA256 `9e69eb484969e2f9bf224880da41befdcbb4d35f8c71eeacc8a0110b504c9583`
- `D:\Codex\NewsLab RTX5090\数据集\split_registration_v1\SPLIT_REGISTRATION_V1_REPORT.md`，SHA256 `78b5207a75f84ce8d5d93fcf746fdf5cac70245285b1ce8e1a1cb5459343a95e`
- `D:\Codex\NewsLab RTX5090\数据集\split_registration_v2\SPLIT_REGISTRATION_V2_REPORT.md`，SHA256 `87ebb9cf68b16a18d49d21a3901c1ae76c6b7dfe229968ed44effcde7a061dac`
- `D:\Codex\NewsLab RTX5090\数据集\split_registration_v2\split_registration_v2.json`，SHA256 `3ae01ecfb11cc4bff439a86367d124633ac92f5b93203f2fc6ca9c51b9ee503b`

本轮未训练、未连接服务器、未读取或打开 confirmation DB、未读取模型结果/收益、未修改冻结协议、未加载 checkpoint。
