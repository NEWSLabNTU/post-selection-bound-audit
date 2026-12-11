VERDICT: PASS（本地交付，0 blocking）。真实 A4 动作：**不具备执行条件**

这个 PASS 只说明这份准备包的事实准确、测试可复现、缺口交代清楚。它不授权写预注册、不授权服务器动作或 GPU 查询，也不授权 A4。

## 实际复核

1. **manifest：** 25 个文件的 SHA 全部相符。真实预注册 `d54aee7d…` 和真实 policy `410f3886…` 前后都没变。
2. **复跑（Python 3.9.13，`-I -B`）：**
   - `test_a4_readiness_v1.py` exit 0，8 个用例与交付表逐项一致。
   - `test_a4_timeout_origin_v2.py` exit 0，deadline 为 120.0。
   - 测试证据文件的 SHA 在复跑前后不变。
3. **预注册候选（我用自己的脚本独立比对）：**
   - 去掉 K 这一项后，其余 JSON 完全相等，`unresolved` 的键顺序也相同。
   - 原有的 decision、basis、proposal_items、pending 都保留了；新增的是 `status=FROZEN`、value（4/2/2/30）、frozen_by 和 4 条 evidence。
   - 4 条 evidence 按 `config/` 相对路径解析后，SHA 全部相符。
   - 符合 `frozen_entry_shape` 的要求。
4. **D0/V0 候选清单：** D0 inputs 和 targets 各 174 个父日志、60,830 条记录；V0 各 133 个、78,437 条。与已验收的账本一致。
5. **三个前置缺口：** 我核过代码，Codex 的结论都成立（`frozen_k` 读的是预注册；`validate_plan` 对整个 plan 检查 U；草案原先指向 v1）。

## 执行缺口（Codex 已如实报告，我逐项判定）

| 缺口 | 判定 | 下一步 |
|---|---|---|
| G1：plan gate 要求在 codec-1 开始前就填好 raw/output_only 的 `codec_reference_sha256` | **真实的结构死锁。** 按现行门禁，codec-1 不可能启动。 | 需要一个版本化的分阶段 plan 设计，例如 codec-1 用一份 plan，native 两阶段在 codec-1 验收后另立一份 plan，并引用同一 checkpoint。这改变门禁语义，属于第 3 级：Codex 提设计，Claude 审，用户决定。不能为了能跑而放松原有校验。 |
| G2：D0/V0 角色目录需要汇总成完整的角色根 | 真实缺口。汇总是服务器写操作。 | 用已有的 `formal_extraction_finalizer_v2` 准备汇总请求，需要用户逐项批准。汇总完成后，最终 4 个 SHA 会变，届时重绑所有请求，A4 和正式实验必须用同一组 SHA。 |
| G3：没有 A4 专用的本地 SSH 外层（runner 和动作 gate） | 真实缺口。 | 第 2 级工具交付，按惯例走真实入口到 SSH `Popen` 边界。 |

## Non-blocking

1. **frozen_by 写得不够。** `frozen_entry_shape` 要求 frozen_by 写明“批准的冻结步骤及其批准记录”，并且 evidence 要包含这份记录。现在 frozen_by 只有委托原文。用户批准写入预注册时，应当：
   - 生成该批准的原文记录；
   - frozen_by 写成“经用户委托，由 Claude Opus 5.5 按 V3 决定冻结；预注册写入经用户批准（附记录路径）”；
   - 把批准记录加进 evidence。
   这样候选 SHA 会再变一次，属于预期内的变化。写入前请按先例，先保存一份带时间戳的预注册快照。
2. **资源估算偏保守，而且不是在服务器环境上测的。** 本地用的是 CPU 单线程 torch 2.8，没有反向传播；服务器是 torch 2.7.1+cu128 加 GPU。8 h 和 16 MiB 作为上限可以，但实际耗时可能短得多。真实耗时以 A4 实测为准。
3. **提醒用户注意的方法学要点：U 规则与 OneCycleLR 的关系。** OneCycleLR 的长度跟着 H 走，run 的最后 25% 正处于学习率退火阶段，改进幅度天然会变小，“改善 < 1%”在任何 H 下都更容易满足。另外，较长 run 的前段不能当作较短 U 的独立复现，Codex 已经指出这一点。H 的选择会影响最终 U 的含义，用户做决定时应当知道这一点。本审查不替用户选 H。

## 审查者

Claude Opus 5.5（`claude-opus-5-5`），Anthropic。交付由 Codex 完成，属于 cross-family；本会话不是 fresh。只读本地文件，复跑了两个测试，没有连接服务器，没有改动任何真实文件。
