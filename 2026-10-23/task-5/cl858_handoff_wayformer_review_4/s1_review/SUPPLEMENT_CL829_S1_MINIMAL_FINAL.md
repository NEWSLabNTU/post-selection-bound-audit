# CL829：S1 最小判据定稿与 241 WOMD 验收续行
Tier 1 - 有人在场的单微批梯度验收；错误可在原验收范围内修正，不启动正式训练。
Action: approve T5\cl829_mtr_formal_training_entry\exec\check_attention_double.py

收件：CL829 执行方。负责人本轮同意“S1 做到足以服务这项用途即可”，不继续追求更强数值保证。本补充落实该决定和逐项审查 [C01]，补齐原派发第 B 节尚缺的 S1 单精度通过线。收到本文件及 PASS 回执后，按下述范围完成必要适配并直接执行，不另交工程候选包等放行。[C02][C03][N01]

范围：241 GPU 0，已分配 UUID GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f；只做 WOMD。训练源、环境、CL870 sm_120 扩展、任务根与共享资源口径继承 241 续行补充 [C03]。有其他计算进程不阻止开跑，按实时剩余显存与实际需求判断。不恢复 118 WOMD 工作，不占另一张卡。本文件不启动三颗正式训练。[C03][N01]

## 1 要得到的结论

S1 只回答：用于确定性和恢复验收的参考反向，是否在所测实际输入上计算了足够准确的规定梯度。它不研究最坏调度、不测全训练误差传播，不证明论文的收益空间或机制假设。正式训练继续使用原核，既有科学设置不变。[C01][C02][N01]

审查方此前没有及时给出可执行的通过线，造成等待。本文件就是该通过线，不再要求执行方等待另一份 S1 数值补充。[C02][N01]

## 2 固定输入和工作量

1. **复用已有双精度证据。** 保存的正例与改单索引反例计入 S1，不新增七类故障注入、精确 dyadic 用例或随机形状矩阵。原小用例的查询/键和值宽度相同，不能将它当成 decoder 不等宽路径的证据；不等宽在下面的实际输入中比较。[C04][C05][C06][N01]
2. **一个真实微批。** 取已定 WOMD 验收种子 20261006、冻结顺序的第一个完整微批 64，初始模型状态、训练态 dropout、32-true 和既有严格设置。沿原入口数据加载与模型构造取得两个注意力算子的实际输入和上游梯度；不做 optimizer.step，不改变训练顺序和正式配置。比较这个微批中实际调用的两类算子，包括 encoder 与 decoder 的实际不同宽度。没有追加第二至第四微批、后期 checkpoint 或压力批。[C02][C07][N01]
3. **同一次调用的同一数据。** 原核输出与参考输出按完全相同的 FP32 算子输入、索引和上游梯度比较；dropout 已实现的值直接复用，不重新抽掩码。原核每个调用取一次，参考取一次；不要为本 S1 重复三次或五次。S2 原有至少五次归因要求不被这句话改写，也不因本补充重新执行。[C02][C07][N01]
4. **没有原始张量就采集本微批。** 已读的 S2 实现保存摘要，不能从摘要重建梯度。可在现有 hook/入口上做完成本次比较所需的最小适配，按调用流式比较、释放临时量；不要求全层全张量长期归档，不建立新捕获框架。[C08][C09][N01]
5. **前向不变。** 原 S1 的替换反向后前向逐位不变属性保留。若已有相同代码/配置下的原始证据则引用；否则在本次同微批、同状态和同随机状态下完成，不另开短训练。[C02][N01]

工作量限定为上述一个微批及其算子比较，沿用已有验收预算，不新设墙钟或步时护栏；本次没有检查点训练或归档等待。计算慢时可分块/流式比较，不缩微批、不换更容易的样本、不扩展测试量。普通脚本、路径和装配错误在任务范围内修复继续；如果实际原预算不足，回报已完成比较和具体耗时，不把整套已完成验收重跑。[C03][N01]

## 3 数值通过线：事先固定，普通 FP64 实现

四个梯度逐元素判断。对每个输出元素，从索引语义独立枚举实际乘积项 p_j=a_j b_j。a_j、b_j 是本次捕获的 FP32 值，精确提升到 FP64 后相乘；用普通 FP64 求和得到 Y=sum(p_j) 和 S64=sum(abs(p_j))。不借用参考实现的分组结果或输出构建基准。可延用现有独立循环/autograd 语义并分块；实际 decoder 必须分别使用真实 query/key 与 value 张量，不能沿小用例把 value 等同于 key。[C04][C06][N01]

| 梯度 | 乘积项 | n：结构项数，零乘积也计数 |
|---|---|---|
| query | 上游 score 梯度 × 相应 key 坐标 | 该 query 有效槽数 |
| key | 上游 score 梯度 × 相应 query 坐标 | 指向该全局 key 的实际有效 query/slot 对数 |
| weight | 上游 value-output 梯度 × 相应 value 坐标 | 有效槽的 value 头宽度；padding 为 0 |
| value | 上游 value-output 梯度 × 相应 weight | 指向该全局 key 的实际有效 query/slot 对数 |

局部 key 通过所属样本前缀偏移映射到全局 key。重复引用按实际重数计入，不能去重后再算梯度。正式结构的项数上界来自每场景最多 800 token 和 decoder 的去重查询结构，具体判据使用每个元素实际 n，而非统一上界。[C07][C10][N01]

取 u=2^-24，η=2^-126，γ_n=n·u/(1−n·u)。对原核和参考分别判断：

```text
n = 0 或 S64 = 0：输出为数值零（+0 与 -0 等价）。
其余：abs(float64(output) - Y) <= 2 * gamma_n * S64 + 8 * n * eta。
输入、上游梯度、输出和基准应为有限值。
```

这是本次固定的实用验收误差预算，不是要求参考优于某次原核的经验误差，也不是 CUDA 算子的全输入域认证。两方都满足则数值项通过；参考超线不能以“原核也差不多”豁免。原核超线也保留具体见证，不能自动归咎于基准或通过调大阈值解决。[N01]

**为什么采用这个预算。** 两份问询都支持逐元素 B；本补充采用结构计数，给普通 FP64 基准及低于正常数范围的归约误差留明确余量，不采用 Codex 的精确累加器/格点证书，也不采用 Fable“任意 FTZ 构建都覆盖”的说法。它不是用任何实际 FP32 误差拟合出来的数值。[C01][C11][C12][N01]

简要推导：正常舍入部分在任意求和顺序下满足 γ_n S；把下溢或 global atomic 小加数/结果清零记成每次运算的局部绝对误差，普通乘法不清除输入时，每次乘法用 η、每次加法用 3η 是保守预算。传播后可用 4nη/(1−nu) 覆盖。普通 FP64 求和误差用 γ_(n−1,64) S，S64 本身也有这个相对误差。对本结构的 n≤800，2γ_n S64 与 8nη 覆盖这些项及 FP64 比较的舍入；不需要求精确有理数和。审查方在本会话用精确分数核算 n=1..800：令 v=2^-53、h=(n−1)v/(1−(n−1)v)，2γ_n>((γ_n+h)/(1−h))(1+v)^4，且 8n>(4n/(1−nu))(1+v)^4，均成立。这是推导复核，不是新增执行方测试。[N01]

该推导针对现有普通乘加路径，不覆盖“先将任意次正规乘法因子清零，再乘一个大数”的不同算术。CL870 现有 v2 编译记录没有开启 use_fast_math 或 ftz 选项；当前参考是逐元素乘法与求和。沿已绑定环境执行即可，不增加编译模式扫描、指数扫描、域证书或输入过滤器。若实际运行字节与现有绑定不同，按原第 0 步处理，不能默认为同一实现。[C13][C14][C15][N01]

这条线在 n=800 时，忽略极小底项，典型单项 S/n 仍约为预算的 13.1 倍；它能区分通常量级的语义错误，不保证检出任意微小漏项。后者不是本次科研用途。[N01]

## 4 实现与证据，不新增工程回合

绑定的已有起点为 check_attention_double.py [C04]、attention_reference.py [C06] 和原验收入口 [C16]；它们不是已经含有本补充判据的新执行包。本文件授权执行方在既有任务内做单精度、独立 FP64 求和、实际值宽度和单微批比较所需的最小适配，记录派生脚本/配置摘要后直接运行。Tier 1 的实际计划、差异和输出随最终交付回来，无需先交一个只完成工程准备的版本。[C03][N01]

参考反向的数学语义不因接线改变。基准可以分块但不得降低精度、复用被测梯度当预期值，或按结果挑输入。以既有双精度正反例支撑索引比较的有效性；此次不要求添加新的反例/防护/监视器。已有 A/B、S2、S3、S5 和 CPU 成果不因本补充整体重跑。[C01][C02][C04][N01]

交付最少包括：实际脚本/配置与环境绑定；本微批样本身份与顺序；每类调用/梯度的比较结果、最大预算利用率及其位置和 n、S64、误差；前向逐位结果或对应既有原件；必要修复差异。发生数值不通过时保留该输入和原始值，不调整判据后继续把它算作通过。[N01]

通过后，把 S1 并入既有验收报告，补齐三颗正式配置和原最终启动门材料，一次交付。不要再把下一步停点设为“环境包/工程候选待审”。正式三颗训练仍按既有最终启动放行，不由本 S1 补充自动启动。[C02][C03][N01]

## 5 访问范围与继承规则

```access
READ | pc | T5\cl829_mtr_formal_training_entry
READ | pc | T5\cl858_handoff_wayformer_review_4
READ | pc | T5\cl870_mtr_241_5090_short_test
READ | pc | T5\cl635_skills_release_active
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
RUN | pc | T5\cl829_mtr_formal_training_entry\exec\check_attention_double.py
READ | 241 | /home/thsxw/cl870_mtr_5090_short
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet
READ | 241 | /usr/local/cuda-12.8
READ | 241 | /home/thsxw/cl722_supp06_20261129/products
READ | 241 | /home/thsxw/mtr_formal_241
WRITE | 241 | /home/thsxw/mtr_formal_241
FORBID | 241 | /home/thsxw/womd_training
FORBID | 241 | /home/thsxw/.nv
```

系统库、驱动及本任务正常运行时资源、已授权连接方式沿用 [C03]。数据访问限 WOMD 训练数据及其训练标签，不读 dev、留出或评估输入。核对纪律 v4 原文以路径和摘要附于 [C17]；当前 research-core 的工程自行闭环原则和负责人本轮“不增加无关防护、测试与多余代码”要求优先，不将旧技能一般性建议再变成新增测试。[C03][C17][N01]

第 0 步核输入绑定和是否存在与本补充相矛盾的已存原始证据。已有材料若确已计算/查看 FP32 S1 误差，应如实报告，不能把本线称为看数前固定。当前没有把执行方尚未交出的最终短段报告判为通过，也不因其草稿存在便要求重做。[C02][N01]

本次前提阅读：两份问询、逐项审查与科研依据、原 S1 条文、241 续行范围、双精度用例/独立基准、参考反向、S2 摘要生成、CL870 v2 编译行。没有读取真实 S1 单精度误差、开发或留出标签；未运行 GPU。此处不新增跨家族问询轮次；如出现有希望改变科研结论的具体新证据，再按负责人授权调用 Claude API。[C01][C02][C03][C04][C06][C08][C11][C12][C13][N01]

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\s1_review\REVIEW_S1_SCIENTIFIC_VALUE_AND_SCOPE.md | 39ef1138b88fb794efbbfa30bb94cb0560e9e64fc205d9595e0ac79f32f67c2d
C02 | sha | T5\cl829_mtr_formal_training_entry\DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md | 2f57bffb7384b9d371c2f0f416a9d70a26a4b7cca09cd688662d1062873b89cd
C03 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_config\SUPPLEMENT_CL829_241_ENV_ACCEPT_CONTINUE.md | 6afd78bd2475431746f5d29179100108e878530959b79712874ee81001eba9cc
C04 | exec | T5\cl829_mtr_formal_training_entry\exec\check_attention_double.py | ee5ca78a250353bc3d13620ddca4e07d3532556f42cfba9f4bdd35caaf5ec565
C05 | line | T5\cl829_mtr_formal_training_entry\exec\check_attention_double.py | 16 | contains "tensors ="
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\attention_reference.py | a8e63d0bc4322a36ef6e060ceceee1e90acd6285b4d04cb2f927a7ced5b0255a
C07 | sha | T5\cl831_s1_line_consultation\CONSULTATION_S1_PASS_LINE_MTR_REFERENCE_BACKWARD_r2.md | ed77390391844ea6c4fbef1e3b6134c018721edf86fb1526198d6a2cd8318c25
C08 | line | T5\cl829_mtr_formal_training_entry\exec\attribute_native_backward.py | 23 | contains "sha256"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\attribute_native_backward.py | 100 | contains "native_forward_inputs"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\attention_reference.py | 23 | contains "offsets"
C11 | sha | T5\cl831_s1_line_consultation\fable_response.md | 45902c2f17636bd4305580985f50c252bf3d88841382b166b8e88333e9dc1dd0
C12 | sha | T5\cl833_s1_line_codex_answer\ANSWER_CL833_S1_PASS_LINE.md | 0e9f07d16f09b1b1414a36e95a741078d6277c2766a03e91f11be9ddbfbc0dd1
C13 | line | T5\cl870_mtr_241_5090_short_test\exec\ssh_log\0003_10.4.42.241\stdout.txt | 2737 | contains "attention_value_computation_kernel_v2.cu"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\attention_reference.py | 46 | contains "terms.sum(dim=1)"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\attention_reference.py | 74 | contains "(g * v).sum(dim=-1)"
C16 | exec | T5\cl829_mtr_formal_training_entry\exec\entry_r2\train_entry.py | 1bfdeee05e7ff1ac2f9b9ab89977a7dd54bf848157305bf6c1c6102a5d7c41c0
C17 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 本轮授权范围、验收性质和事先数值判据及其数学推导；不是尚未生成的派生程序行为或通过声明。
```

