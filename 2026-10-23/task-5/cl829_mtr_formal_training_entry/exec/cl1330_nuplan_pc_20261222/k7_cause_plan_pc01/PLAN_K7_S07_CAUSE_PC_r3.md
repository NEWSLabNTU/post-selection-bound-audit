# MTR nuPlan 07 开发 K7 原生 S0 同机无标签查因稿 [C01][C02][C14]
Tier 2 - 把诊断误当放行会影响科学判读。保留原失败与原规则。仅作本机静态方案。[C01][C22][N01]
Action: none
Kind: supplement

本稿取代同目录 PLAN_K7_S07_CAUSE_PC_r2.md。首稿、该拒稿和对应拒绝回执均仅存沿革。本次仅补阈值、版本与权重摘要字段出处。未改程序和原判据。[C04][C05][C08][N01]

## 当前判断与原文 [C01][C14][C23]
07 原比较仍失败。C14 第 5 行既有定位汇总与 C15 第 9–18 行的身份和三路比较相合。单独与自然首位比较，在 2915 窗中全 64 查询超过 0.1 mm 有 11 窗，内含超过 1 mm 的 1 窗。[C14][C15][C10][N02]自然首位与轮转末位五字段逐元素数值相等。全查询按同一查询编号、30 帧逐帧算平面欧氏距离并取最大值，不能拿保留六路或首选的差代替。保留集合及首选编号未变也不能消除坐标超线。见 C10 第 15–16、40–47、97–109 行。[C10][C14][C15][C22]

C23 的 C04 对应 C01 第 296–298 行。第 298 行关于失败处置的原句如下。[C01][C23]

> If the coordinate line fails, the comparison does not enter scientific reading until the cause is found, the failed comparison is kept, the certificate ledger is not promoted to the registered ledger, and any change of the formal packing is the owner's ruling. [C01]

继续保留 S005 及 A01 中止。Top-1 改变按原文计数，单凭该项不判失败。不自动改成单样本，不升格证书，不恢复后续作业。本文不申请或使用旧号权限，未重读 S004、提窗、上站、装载模型或作新前向。以下原域动作均属另行决定的设计，既有记录只供定位和估算。[C01][C14][C22][N01]

## 受检窗及两种摆放 [C02][C05][C08][C15][C16]
若另准，先按 C09 与 C15 第 7–18 行绑定相同的 07 originals 作业、头、账目、分片和原输入清单。仅凭 C14 汇总不能定位窗。拟在原域以原单独行和自然首位行的全查询差严格大于 0.1 mm 重建异常集合，核对 11 窗和其中 1 窗超过 1 mm，保留异常标记。[C05][C10][C15][N02]再按原清单从零计的 index 取 k × 2915 // 60，k 从 0 到 59。沿清单原序，固定集合与异常集合按 window_id 取并集，每窗仅一次。无论交集大小，异常标记不丢。计数等于 71 减交集大小，范围 60 至 71。不能借用 06 的 74 窗，固定窗取 C08 第 77–88 行 window_list 原序索引，不按第 247 行工作进程抢占用的 (-n_actions, index) 重取。旧 C05 第 27–51 行只查异常非空及覆盖，不能单独证明与本颗名单相合。[C02][C05][C08][C09][C12][C14][C15][N01]

按 C08 第 93–112、130–141 行及 C16 第 6–28、39–46、67–91 行，从原 slot_ids、cand_ids 复用原枚举。有效槽数 v 含目标，候选数 L，动作总数 m = 1 + (v − 1) × (1 + L)，以枚举实长复核。自然首批 n = min(m, 128)。原 side 的 n_actions=3 指 S0 三个存放位置。逐窗 n 在 packings 的 first of n、last of n，头部上限 128 不能证明逐窗长度。C14 未给逐窗实长。[C08][C14][C16]

A 只送索引 [0]，B 原序送 0 到 n−1，均只比较第 0 行 S0。无补齐，无跨窗拼接，不再跑末位。拟在原域逐窗并列原 packings、枚举实长、两次运行实际返回的 sizes（A 预期 [1]，B 预期 [n]）和 S0 张量摘要与原侧记的核对结果。原诊断 C05 第 54–56 行丢弃 sizes，接入时需留存。先完成全部窗原单精度 A 后 B，再按同序完成双精度 A 后 B。只向外给获准汇总，窗键、明细、模型输出和逐窗长度留在原域。身份或复现范围不符即保留并停止解释。[C02][C05][C08][C15][N01]

## 同权重与运行条件 [C08][C09][C15][C17][C18][C19][C20]
沿用 C09 的 118 GPU1 RTX 4090，UUID GPU-911e7491-9515-5b40-860a-2a3e24c60be8。作业摘要见 C09，C15 第 9 行列出种子 20261007、第 40 轮、run_id 15404687ffde446a8234d0bc8a30dbfa、权重 SHA-256（与 C09 第 4 行 checkpoint_sha256 同值） 和配套权重说明、正式配置、07 派生 A1 摘要。按 C17 第 61–109 行核对应训练锚点、运行与轮次、配置允许差异及权重摘要，严格载入同一 state_dict，不借 06 参照，不重训。保留 C18 的评估模式、无梯度前向和合成未来字段。[C08][C09][C15][C17][C18]

C19 第 74–83、149–166 行及 C20 的原环境和角色约束用于核对，沿用 C19 第 81 行的 Python 版本 3.10.12、torch 版本 2.11.0+cu128 和 C20 第 93 行的 PYTHONHASHSEED=20261007。[C19][C20]按 C08 第 145–169 行核独卡可见身份、getter 返回的 matmul_precision=highest、deterministic_algorithms=False 及 cudnn_benchmark=False，另留 cudnn_deterministic 实值。不能用 identity 手填精度代替 getter。C05 第 38 行设四线程，S004 工作进程按 C08 第 235 行设一线程。拟一进程串行诊断，沿用 S004 每进程一线程，与 06 诊断的差异需先明确。只凭既有配置不能声称本次已实装或复现。[C05][C08][C09][C15][C19][C20][N01]

## 沿用五条及原附表 [C02][C03][C04][C05]
按 C02 第 5–13 行、C03 第 17–25 行、C04 第 7–12 行及 C05 第 59–77 行，受检对象均为每窗 S0。以下保持原判定程序口径。[C02][C03][C04][C05]

- F1 受检集非空，每窗单精度 A、B 分别复现各自存档。计划写“逐位”，代码对 traj、probs、kept_ids、kept_traj、top1 用 np.array_equal，不能据此称原始字节逐位一致。[C02][C04][C05][C10]
- F2 异常标记至少一个且所有标记窗单精度 A/B 差严格大于 0.1 mm。[C04][C05][N03]
- F3 全部受检窗双精度 A/B 差不超过 0.001 mm。[C04][C05][N04]
- F4 全部受检窗双精度 A/B 折线选择变化计数均等于 0。[C04][C05][C07]
- F5 同摆放单双精度差，在 A 和 B 各自按窗升序取从零计的 len // 2 项，各不超过 0.1 mm。[C04][N05]偶数取中间两项中较大的一项，不混合两种摆放。[C04][C05]

C07 第 27–61 行包裹 apply_dynamic_map_collection，仅观察各层原返回的有序折线编号，不传 impose。取 S0 对应行，按层及查询比较编号序列，末轴任一编号不同即计一次。各窗各摆放 A/B 在每种实现中都用 Selections.start()，不带 impose。先以同权重原解码器的实际解码层数为准，逐路核对记录非空、层数等于原值、层次对应、单窗 S0 对应维度和查询顺序一致。缺层、空记录、维度或查询顺序不明，均报告无法观测，不把 C05 第 69 行 zip 截短或空和解释为无变化。此项只确认记录能否支撑判读。此计数不同于六路保留集合变化。按 C04 第 21–30 行列出受检与异常数、两种精度最大差及发生选择变化的窗数、单精度超 1 mm 伴随变化数、超 0.1 mm 未伴变化数与最大差、分摆放单双差最大值及中位数、双精度最大概率差和首选一致性。[N06][C04][C05][C07][C10][N01]

五条全过沿用 C02 原判语“原因查明：单精度舍入，被折线选择放大”，否则“原因未查明”。单列证据边界。C12 第 93–113 行的 06 原例中，超 1 mm 的两窗均伴随变化，仍有 7 窗超 0.1 mm 未伴变化。[C04][C12][N06]不能把每个超线都归给折线，也不能预判 07。[C02][C04][C12][N01]

## 注意力实现的混杂和本机可行性 [C03][C06][C07]
C06 第 19–64 行把同一模型、意图点、浮点输入及默认浮点类型转双精度，最近邻仍用连续单精度坐标返回索引。另把 attention_utils 和 attention_utils_v2 的两算子换成 PyTorch 分块实现，按索引收集并屏蔽空槽，点积沿末轴求和，加权值沿槽轴求和。精度与归约实现同时改变。F5 限制典型偏差，不能单独排除实现差异或异常窗尾部偏差。[C03][C04][C06]

静态可行的独立对照是沿用相同分块、掩码、索引、最近邻包装和两个替换函数，保留原单精度模型、意图点、输入与默认类型。两个函数使用传入张量类型，无须把双精度结果转回。若另定采用，独立进程串行复用同一权重和受检窗，记录两摆放实际输出类型。各摆放比较原算子单精度与同公式单精度，再比较同公式单双精度，同时看各自 A/B 差和折线变化。若仅换实现就消除差异或改变选择，需保留实现混杂。若同公式单精度仍复现、同公式双精度收缩，可支持精度敏感，不能证明唯一原因。此项仅评估源码可行性，未运行，不增改 F1–F5。[C03][C05][C06][C07][N01]

## 显存估计与不能直接复用的环节 [C05][C06][C08][C11][C12][C13][C21]
C11 第 6–7、89–92 行及 C12 第 6–7、92–120 行，06 K7 期间 GPU1 点采样 11860 MiB，结束后另时点 24 MiB，粗差 11860 − 24 = 11836 MiB。C13 第 6–7 行的 12428 MiB 属前段，不能算 K7 峰值。两个时点差含背景变化，既不证明进程独占，也不保证覆盖峰值。按同型单进程约 12 GiB 量级规划，独立单精度对照串行按同量级预估，不叠加，不折半。未取得 07 本次峰值或当前可用量。[C11][C12][C13][N01]

C06 第 27–40 行按每块约 2^27 个元素分块，单个收集张量折算单精度约 512 MiB、双精度约 1024 MiB。乘积和收集张量可同时在内存，另有索引、拼接、工作区、模型、分配器与上下文。分块目标不能当作整机上界。旧 C05 第 13、23 行依赖 C21 第 296–302 行的空卡检查，不能原样套用。若另批，须显式签定本诊断单进程增量并传给 C08 第 296–314 行的 card_free(job, increment_mib)。该函数只比较 GPU1 实余和传入量。外层另核未体现的承诺，只扣一次。以上估算不设新门槛。[C05][C06][C08][C21][N01]

原诊断还写带窗键的明细。实际接入前需另定原域读取边界、同机单进程及线程差异、是否附同公式单精度对照、明细留域与汇总出口。当前没有新签发、站点操作或生产判定。[C05][C08][C14][N01]

```claims
C01 | sha | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\PLAN_DIAG_FLOAT64_K7.md | 97323d5dcfd24ab587fbda77f16a804bbb846f0c968d0aa5a4d6ccbf435bba10
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\PLAN_DIAG_FLOAT64_r2.md | 6309b7c3a3ebd52d8e98ef45e5d81af36149dad0921faf5fbc8e098987b73541
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\judge_float64_r2.py | 85876d5573cf3e6c072c2eaa2804c71422ad450a34b1bbe7be461b380e02302f
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\diag_float64_originals.py | 2557733d2002cf4facd625ad3df55786f7e603d94e9a13ece6e470c1e8a87283
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\diag_float64_r3.py | 8708d533e96067e028e30fe2c176446ac9878d09c3d0078254dbfb9b132461f9
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\diag_map_selection_r2.py | d6fc56b9b739b155071afef90df80fbfad6c2cd8949a71fc78f0a5f92b7ec537
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\resource07\ledger_4090_s07_pc.py | 9a565d5a47d2df677bbb09a79443405e42882cbbb2b89d489573889ca4decd79
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\prod_r1\jobs\checks_gpu1_s07\gpu1_originals_s07.json | 99c75e7e382741b6718cd7fd47abf2de53be105ea0b0dcb2030b1d6a68dcaeda
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\compare_ledgers.py | 8d20eafa65ae0f46eaa4f262df420dcb50429e61ab47493ac48dcec598538a0d
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_diag64_k7_read_06_out.txt | 986388dbde8bcf159c3e9931d855319eb8b6a30bb28909e5dca285888bf1801c
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_diag64_k7_read_07_out.txt | 21946ec38fa4e85862a10471b0222ad9750c657074e33677e9f127581f1af082
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_diag64_k7_read_05_out.txt | ebfdd039b591c05ebe4086c0460107bd1037aaee19053168138fe16f53906bec
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\mt07_MT07NU118_20261222_A01_LOC_K7_02.txt | 930431b0a7c882faaf05e9209f12344f1f4b421dffbc1e8b1bb97f3036d116b4
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_s004_reader_pc01\request.sh | 908379f7b10d3f1a3df2287e56283f7632aef4cff019d301f6553c62c35e2450
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_s004_reader_pc01\records\trace_sources01.txt | 4f4f8837b10dd9a908b575c00f03943f4fde98e61d90c12caaa50d5357c26183
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\formal_model_118.py | 643911881d12fe6d7840a05fc8044d4d9af6f3f42edd86802ddf1d3910093192
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\derived_r4\mtr_adapter_tp.py | 6580fd95caaf7f216aa2072adae5050527f32f97f0fe9aa6505487ef7aab094d
C19 | sha | T5\cl1330_keyan10\mt\nuplan07_case\case07.py | 894f4ecff6c050a9ff1b861c11d79e986cbbf74b92302df26f9aef7c06ac9f71
C20 | sha | T5\cl1330_keyan10\mt\nuplan07_case\CASE.json | 963dac90cc47953f794adb5d5e970e34bd499da5daca29e4f515ace5cfa28fd9
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\ledger_4090_r2.py | 6bcf1ea2594c0a972611db50c0c867cec08b0ea86c106f216b936a7f9f43d86e
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\ACCEPTANCE_PLAN_4090_CHECKS.md | 686611e57ed7168b177ff736f152e0ba97e05a42be0717f327ffd8dadc924846
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\REPORT_CL1017_21_PACKING_CAUSE_20261212.md | 58fb42acc5df6f1a496ce5d83901cbd7b41c647b29e4102f92b6105e9ce9c0e4
N01 | nocode | Administrative scope, budget assumptions, dispatch conditions and limits. No execution authority.
N02 | nonvalue | 0.1 | C10 第 16 行 INVESTIGATE 从米换算至毫米的原调查阈值，对应 C15 第 18 行的分组。
N03 | nonvalue | 0.1 | C04 第 9 行原 F2 复现阈值，单位毫米。
N04 | nonvalue | 0.001 | C04 第 10 行原 F3 双精度阈值，单位毫米。
N05 | nonvalue | 0.1 | C04 第 12 行原 F5 分摆放中位数阈值，单位毫米。
N06 | nonvalue | 0.1 | C04 第 25 行原附表的分组阈值，沿用 C12 第 109 行的分组定义，单位毫米。
```
