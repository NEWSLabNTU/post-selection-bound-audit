# 派发：稳定化方案"A + 恢复原版初始化 + 稳定范数裁剪"（本地实现与 AMENDMENT 起草）

日期：2026-11-07。本派发只涉及本地工作，不包括任何服务器动作。

## 依据

| 文件 | SHA-256 |
|---|---|
| 外部审查 `API_CONSULT_ATTEMPT2/RESPONSE_TEXT.md`（gpt-6-astra，max） | `4df6605d…` |
| Claude 对照 `CLAUDE_EXTERNAL_CONSULT_COMPARISON_V1.md` | `42a42681…` |
| 用户决定原文摘录 `USER_STABILIZATION_DECISION_VERBATIM_20261107_V1.md` | `f50b4e7b…` |

## 任务一：零 GPU 的初始化核对（先做）

1. 在 CPU 上构建两套模型并比较：
   - 一套按原版 `current-wayformer-wayformer.py` 第 102–123 行的 `init_weights` 初始化；
   - 另一套是现行 native 的 `SceneModel`。

   逐类比较参数分布（Fourier `freqs`、Linear、MHA in_proj/out_proj、LayerNorm、`query`、regressor），给出各自的标准差，并与理论值对照。xavier gain √2 时，标准差为 √2·√(2/(fan_in+fan_out))。
2. 确认原版入口中 `init_weights` 遍历的模块范围。原版之后会恢复冻结 VAE 的参数；native 必须**绝不重置冻结 codec**，用 codec 参数初始化前后的 hash 来证明。
3. 外部审查指出，公共 `query` 是在 regressor 之后才初始化的，因此 paired seed 不能保证不同 head 的 `query` 初值相同。请核对并说明。

## 任务二：本地实现（新版本，旧文件全部保留）

1. **恢复原版初始化。**
   - 在 native 构造完成后，按原版 `init_weights` 的规则初始化场景模型的所有可训练模块，包括 Fourier `nn.Embedding` 频率；冻结 codec 不在范围内。
   - 对三类 head 统一适用。
   - 本 native 中原有的 `query` 初始化（`normal_ std 0.01`）在原版中如何处理，请对照原版说明；若原版里没有这个参数，就保留现状并写明。
2. **稳定范数裁剪（窄版）。**
   - 先检查 loss 和梯度元素是否有限，非有限仍判 FAIL_STOP，与现行一致。
   - 元素全部有限时，先按原路径计算 FP32 总范数。只有当它为 +inf 时，才改为对各张量先转 FP64 再求范数，然后在 FP64 下求总范数，并按 `min(1, 5/(norm+1e-6))` 缩放原 FP32 梯度。缩放系数需防止下溢。随后照常执行 optimizer 和 scheduler。
   - 这种情况下 FP64 范数本身如果也非有限，判 FAIL_STOP。
   - 记录每个这类事件：步数、FP64 范数、缩放系数、top-10 参数。
   - 正常步的计算必须与现行逐位一致。
3. **参数集合修正。** 裁剪的参数集合改为"优化器中有梯度的可训练参数"。断言冻结 codec 的所有 `.grad` 均为 None，参数 hash 前后不变。
4. **A：持久化。**
   - 每次计划内的 V0 评估之后，原子地写出截至当时的曲线，以及最低 ADE 的 checkpoint（并列时取最早的那个），并绑定 run、更新步、数据和代码的 SHA。
   - 失败时只登记 `CALIBRATION_PREFIX_ONLY`，不晋升为正式产物，也不进入正式选择或 B 的评分。
5. **测试（CPU 合成数据，WSL 中用服务器同款 conda Python）：**
   - 初始化分布与原版规则一致，codec 不变；
   - 正常步与现行逐位一致；
   - 构造"元素有限、FP32 总范数溢出"的情形，结果与 FP64 预言值一致，梯度方向保留；
   - 元素出现 NaN 或 ±inf 时判 FAIL_STOP；
   - A 的持久化在中途失败时仍保留已写出的前缀；不出现半写状态；失败结果不被晋升。

## 任务三：AMENDMENT 与预注册 diff 草案

1. 在 `AMENDMENT_REQUEST.md` 中新增条目，写明三项改动的确切预注册修改，并引用依据文件。
   - "稳定范数裁剪"会取代 11 月 7 日写入的 `LIGHTNING_TOTAL_NORM_OVERFLOW_V1` 中"清零"那一支，必须写明这是偏离原版 Lightning 的修订，并说明理由。
   - 写明 A 的 U 规则改为采用共同的认证前缀，并写入两项科学限制：负改善同样满足"小于 1%"的判据，但不代表收敛；校准时 H 的前缀与正式运行 `total_steps=U` 的学习率轨迹不同。
   - 写入披露清单（依据外部审查 §3.4）：初始化规则、完整的 LR 和 β1 轨迹、范数计算精度、每个 head 和每个 q 的裁剪/溢出/失败统计、实际算力、所有旧失败及其计入成本、修订时已经看到的结果、joint head 未使用 `use_z_norm`。
2. 生成预注册的精确 diff 草案：按字节修改并保留 CRLF，给出修改前和修改后的 SHA。**不得写入。**
3. 提交 `STABILIZATION_DELIVERY_REQUEST_V1.md`，附实现、测试证据、AMENDMENT diff 和预注册 diff 草案，交 Claude 复审。

## 禁止

- 写入预注册或合同；
- 连接服务器；
- 启动训练；
- 释放 hold；
- 修改冻结 codec 及其产物。

readback ATTEMPT2 照原计划进行（watchdog 退出后、用户另行批准），取回的清零日志用已审的分析器分析，结果并入本次交付。
