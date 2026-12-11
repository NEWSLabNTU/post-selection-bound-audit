# Fresh Codex A4 参数代理决定 V1 审查

日期：2026-11-06  
**结论：BLOCK。** 当前决定文本存在 3 组阻断项。此结论不表示 H=19,020 或单任务 4 h 必然不可采用；阻断的是现稿对 U 选择方法、资源依据和既有用户决定的表述，尚不足以支持直接登记采纳。

## 身份、对象与范围

- 审查者：Codex 子代理 `/root/a4_parameter_decision_v1_review`。
- 独立性：`fork_turns=none`，fresh；未继承执行者会话历史。
- 请求参数：`gpt-6-astra` / `high`。实际 served model、实际 reasoning effort 未由宿主独立返回，记为 **unknown**。
- 审查关系：Claude → Codex 的 cross-model decision-text review；不将其记作执行代码已获跨家族验收。
- 被审文件：`CLAUDE_A4_PARAMETER_DELEGATED_DECISION_V1.md`。
- 已核对 SHA-256：`0b395f7eec83c5a0cd9f84d838e8534e39c7116a4ca23788c460826156897600`。
- 已核对实时预注册 SHA-256：`d9d617a75a55c6161451d46f799bd632b14bcb7080d90b3b821051d6fff99809`。

本次仅阅读本地决定稿、控制文件、相关证据和实现，并进行标量算术核对。未编辑文件、运行测试或训练、连接服务器、查询 GPU、读取真实数组、修改或开启 policy，也未释放 hold。**本审查不授予任何执行权限。**

## 阻断项

### B1：现稿的“从 20 个评估点选择最小 U”与正式入口不相容；pilot cap 与正式预算的含义也需要分开

决定稿第 33 行明确说 U 只能从长度为 H 的曲线上的 20 个评估点中选择。H=19,020 时，这些点为：

`U_k = 951 × k，k=1,…,20`。

但正式入口 [formal_training_boundary_v4.py](D:/Codex/Skillformer/aris-handoff/tools/formal_training_boundary_v4.py:142) 和实际训练实现 [formal_s6_train_v2.py](D:/Codex/Skillformer/aris-handoff/tools/formal_s6_train_v2.py:77) 都要求 `U % 20 == 0`，以实现整数间隔的 U/20 验证。由于 `gcd(951,20)=1`，上述 20 个点中，**只有最后一个 U=19,020 可以直接用于正式训练**。

因此，现稿描述的方法不能一般性地实现“找到较早的共同满足点，再选择最小 U”。若事后取整到 20 的倍数，该新 U 又不是原文要求的已观测评估点；不能把这种事后取整默认为已经登记。对任意候选 U，其 `0.75U` 是否有实际评估值、没有时如何计算最后四分之一的改善，也尚未在本决定中说明。

这不是要求增加实验，而是要求在看到曲线之前把选择方法讲清楚。可接受的修订须明确可选 U、窗口端点和与现有验证间隔的关系；若需改变现有方法，按原变更流程提出，不能由审查者自动批准。

决定稿第 42 行另把 `stage2_update_budget_cap=H` 的理由写成“较大没有意义、较小违反禁止条款”。实际 [a4_remote_stage_v4.py](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261106_A4_GAPS_V1/a4_remote_stage_v4.py:147) 只是对本次 native 校准任务检查 `cap >= updates`。据此设 `cap=H`，可以作为**每臂 pilot 的更新上限**；它并不证明 H 是正式阶段充分的收敛或资源上限。

应明确写出：

- 19,020 是本次每臂 pilot 的有限观察期限；两臂合计 38,040 updates。
- 这一字段不替代校准后的正式全网格资源估计与用户规模确认。
- H 内没有合格 U，或任务因时限提前结束时，保留失败/不确定结果，不能把 H 或最后完成点自动当作收敛 U。
- 较小预算并非天然违反禁止条款；问题在于它是否不足以容纳按规则得到的合格 U。预算不足且不允许回退时，应停止而非截短 U。

现稿第 36、53 行已经保留“无满足点交用户决定”和“本次不冻结 U”，方向正确，但不足以消除上述方法冲突。

### B2：4 h 被错误升级为既有硬上限，codec 的 2.1 h 估计也未得到所引证据支持

决定稿第 19 行正确说明 4 h “作为提案保留”，但第 34 行改称“不能超出登记的单任务 4 h”，第 46 行又用“8 h 超出了登记的 4 h”作为否定理由。

实时预注册第 647 行明确写：

> Existing 4-hour plan retained as a proposal; every task needs an actual limit in its separately approved batch.

实时 policy 的 `execution_budget.per_task_limit_value` 同样说明，先前 4 h 仍是 proposal。故 **8 h 不是由于数字大于 4 就违反现有登记**；它只是另一项尚未获执行批准的候选。决定者可以在用户委托范围内选择 4 h，但应将其表述为本次资源取舍，不能伪装成已有不可超过的规则。

codec 的依据也被过度简化。所引 [合成 CPU 证据](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261106_A4_CODEC1_READINESS_V1/test-evidence/A4_CODEC1_SYNTHETIC_CPU_V1.json) 明确记录：

- `parameter_backward_performed=false`
- `optimizer_constructed=false`
- 测量内容是包含 latent Jacobian 的 loss evaluation，以及 posterior-mean ADE evaluation。

它没有实测完整参数反向和 optimizer step。原 [资源材料](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261106_A4_CODEC1_READINESS_V1/A4_U_AND_RESOURCE_DECISIONS_V1.md) 给出的完整运行情景是 **1.51 / 3.10 / 6.13 h**，并披露约 22.21 GiB 输入数组的验证与 I/O、共享资源和提交耗时尚未实测。决定稿没有说明何种完整步耗时、验证耗时及其余开销可以推出 2.1 h，却据此断言“4 h 有余量”。

修订无需强制改选 8 h，也无需为了文字审查新增真实测试。可以保留 4 h，但必须：

1. 区分实测的 loss/ADE 时间与假设的完整训练步时间。
2. 给出可复算的 2.1 h 假设，或撤回该数字。
3. 保留原材料中可能超过 4 h 的情景与 I/O 不确定性。
4. 明确选择 4 h 意味着接受完整 400 epochs 可能超时失败；超时不能用部分 codec 代替已登记完整产物，也不能自动重试。

原稿已有 fail-closed、不重试、保留现场的处置，这是正确的，但不能替代准确的资源依据。

### B3：尚未核实“用户于 2026-11-03 决定不启用预算回退”这一关键来源

决定稿第 18 行将这句话作为既有用户决定陈述，但没有提供其原文或记录位置。

本次读取的实时预注册仍保留 `budget_fallback_order` 和正式阶段前的回退时点。已查阅的 2026-11-03 codec-1 复用登记及其 fresh Codex 审查，反而明确说预算回退时点和 codec-2 去留顺序保持不变。对项目 Markdown 记录及相关 policy 文本的检索，没有找到支持“2026-11-03 已关闭预算回退”的对应原始决定。

**这不证明用户没有在其他会话作过该决定；它表示现稿的来源尚未被提供并核实。** 在将其当作既有约束写入 tracker/AMENDMENT 前，应补上可核验的用户原文和记录位置。若无此记录，应删除该历史断言，并准确区分“本次拟保留完整网格”和“既有回退机制已经被用户撤销”。

## 已核对正确及非阻断事项

### 预注册引文和 G1

U 规则、batch 32、OneCycleLR、V0 每 U/20 验证、基础设施故障最多一次重试，以及 A4 的 D0/V0、full q、seed 1001、lr 3e-4 和非确认性地位，均与实时预注册相符。A4 的“calibration only”应理解为其 native 校准结果不计入确认性网格，不应否定另行批准且条件满足的 codec-1 复用安排。

G1 两阶段设计确实解决尚未训练 codec 就需要提供其未来 checkpoint SHA 的依赖问题。静态检查的 v2 gate 保留导入的阶段检查，并验证 predecessor completion、producer request、checkpoint 与继承字段；现有证据支持采纳这个分阶段设计的理由。

两份被引审查的 SHA 均相符，但范围需要准确标注：

- `50179285…`：**G1 PASS、G2 本地准备 PASS；整份回复因 G3 B1 而 BLOCK**。
- `d4126158…`：**G3 B1 修复 PASS**，不是第二份独立的 G1 全面复审。

本次没有重跑那些测试，也不把既有 PASS 扩大为真实执行批准。

### H 与墙钟算术

D0、V0 计数与来源材料一致：

| 项目 | 核对结果 |
|---|---:|
| D0 一遍的等效更新数 | 60,830 / 32 = 1,900.9375 |
| H 的等效 D0 遍数 | 10.0056 |
| 验证间隔 | 951 updates |
| 每臂总验证记录数 | 1,568,740 |
| 2 updates/s、500 条/s | 3.5132 h |
| 20 updates/s、2,000 条/s | 0.4820 h |
| 慢端情景距 4 h 的剩余时间 | 1,752.52 s，约 29.2 min |

上述算术正确，但时长尚未包含完整启动、加载、复核、模型计量及提交等开销。2 updates/s 与 500 条/s 是假设，不是经实测证明的“悲观下界”；共享机器可能更慢。因此应称情景估计，不能据此保证落在 4 h 内。

72 个 native run 的计数正确。将同样速率机械应用于全部 run，约为 **1.446–10.540 天**，另加未计开销、共享等待和 codec 等任务。原稿“1.5–10 天”可改为“约 1.45–10.54 天的 native 计算与验证情景估计”。这不是完整项目历时承诺。

捕获的 `wayformer.1.json` 确实是 70 epochs、batch 16。但历史训练 epoch 配置没有证明历史收敛位置，更不能给出当前 D0、目标和调度器下“四遍内大概率不收敛”的概率依据。这句话应降格为工程判断。原稿披露 OneCycle 长度与 H 绑定、不能把长轨迹前段当作短 U 的独立复现，是正确且必要的。

### 字节上限和回传

合成产物估计为 `9,366,202 + 217,639 = 9,583,841 B`，约 9.14 MiB。16 MiB 是有余量的候选上限，但依然是估计。

16 MiB 经 base64 后约 21.33 MiB；24 MiB 回传上限另留约 2.67 MiB 给封套。按既有公式，`R=ceil(24 MiB / 256 KiB/s)=96 s`，算术正确。256 KiB/s 不是实测速率，原 G3 B1 复审要求在获批 upload 中记录吞吐并校核 R，此条件应继续保留。

native 的 `output_bytes` 不能只靠参数量计算。生产 provenance 还包含 D0/V0 record IDs、逐 update 的 loss/学习率、验证记录和控制信息，见 [formal_training_run_v4.py](D:/Codex/Skillformer/aris-handoff/tools/formal_training_run_v4.py:89) 与 [formal_s6_train_v2.py](D:/Codex/Skillformer/aris-handoff/tools/formal_s6_train_v2.py:93)。准备第二阶段时应将这些固定规模项、序列化开销和 completion 一并计入；无需依赖真实训练结果来定合理上限。

## 处置意见

**本版不宜作为已采纳决定登记。** 保留 V1 原件，修订上述 U 选择方法与 cap 语义、4 h/2.1 h 资源依据及预算回退来源后，再审决定文本。无需为消除这些文字和方法问题启动服务器、增加真实实验或变更 policy。

本次 BLOCK 仅针对该决定文本；不修改合同、预注册、U、K、hold 或任何执行授权。
