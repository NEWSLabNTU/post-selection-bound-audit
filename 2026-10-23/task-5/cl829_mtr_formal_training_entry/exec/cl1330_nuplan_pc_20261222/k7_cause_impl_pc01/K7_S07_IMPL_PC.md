# MTR nuPlan 07 K7 查因候选与合成核收 [C01][C02][C06]
Tier 2 - 合成只能证明候选在替身输入上的行为，不能据此解释真实超线。原比较保留，A01 仍停。[C01][C06][N01]
Action: none
Kind: supplement

## 已做及证据边界 [C01][C02][C05][C06]
本机只实现原域内存计算接口。C03 为合成计划，C04 为运行前摘要，C06 第 1–3 行对照候选、原判定函数和本机作业描述。C05 第 62–115 行以预制数组替代运行结果，不调用模型、设备或站点。未使用 S004、真实权重、输入、旧票或新前向。历史判语是候选字段，不能拿合成样例当成 07 已查明原因。[C01][C02][C03][C04][C05][C06][N01]

C07 是首次读取配置命令和退出错误的摘录，原记录在本会话。默认对象转换无法同时容纳 WEIGHT_DECAY 和 weight_decay。C08 另存，仅改为区分大小写的 -AsHashtable 并列核 07 派生件。C09 第 1–6 行两份摘要与预期相合，两个键均在，MOTION_DECODER.NUM_DECODER_LAYERS 均为 6。未改 C17、C18 或旧核验项。[C07][C08][C09][C17][C18]

## 原域接口及缺口 [C01][C02][C10][C11][C12][C13][C14][C15][C16]
1. C02 第 30–43 行 admit 的 ledger 指 C14 的 07 版。job_bytes 是 C15 原字节。按 GPU1 固定身份核可用量，扣尚未反映的承诺一次后对照另签的正整数增量，不设空卡线。账号、现场用户、时窗和授权由原岗外层核，候选没有查询或发令入口。两进程须分时，各自在装载前独立准入。估量不等于已签增量。[C01][C02][C14][C15][N01]
2. C02 第 71–109 行 select_windows 接 C14 的 window_list 原清单与已鉴真的同序 (side, data) 流。外层须先核原头、清单、身份、各分片和顺序。固定 60 与超线 11 窗同键去重，严重 1 窗含在其中。核单独、首位和末位的记录及张量摘要，首末五字段按元素数值相等。只取 A 单独与 B 自然首位，不重复轮转。实际交集、各窗 n 仍未知。[C01][C02][C11][C14][N01]
3. C02 第 112–202 行 run_variant 只接受另行绑定的 runtime。原岗按 C14 的 build_adapter 和 C16 的评估适配器提供同权重对象、实际 flags、单线程、合成未来字段、原 E 和原 07 ledger、按窗已鉴真的内存三元组 (meta, arrays, digest)。主进程 previous 初始为空，先 original32 后 formula64。新进程独立装同权重只做 formula32。ops 来自 C12，等实现单精度把两个注意力模块切换到与双精度相同的两个原函数，沿同样最近邻包装，不改默认类型。C12、C13 原工具自带旧入口，不能调用其 main 或沿用旧空卡判断。[C01][C02][C11][C12][C13][C14][C16][N01]
4. selections 由 C13 的 Selections 包裹原解码器。各次 start 不传 impose。对照实际 sizes、适配器 batch_sizes、存档装批及 S0 张量。每路取六层原始查询轴上第 0 行折线编号。C02 第 125–148、197 行还需 runtime.query_order 从已核解码器取得各层真实查询顺序。C13 第 27–61 行仅留选择序列和边界距离，不直接给原始查询编号。不可用合成的恒等序列替代实际证据。层数、维度或顺序缺证时不能判无变化。[C02][C05][C13][C16][N01]
5. C02 第 205–268 行 summarize 仅收同序三路私有结果和 C10 的 judge。原五条只用原单精度与双精度。by_n 逐自然批长分列三实现各自 A/B 差、固定摆放的两种单精度实现差、固定公式的单双精度差及原始单双差，保留折线变化数和超线数。按批长分组仍同时含窗构成和同批伙伴差异，不能解释成批长的独立因果效应。只返回聚合，不外发键、逐窗记录或轨迹。实际分进程内存交接和允许外发的字段仍须另核。[C01][C02][C10][N01]

## 合成结果与剩余条件 [C02][C05][C06]
C06 第 4–25 行记录 24 项核对的后续部分和总计，含文件摘要。合成重合 1 窗，并集 70，批长覆盖 1、3、32、63、128。五条正例均真，分别触发 F1–F5 反例，F5 检查偶数上中位数。空层、短层、维度不符、查询逆序、批长不符和余量少 1 MiB 均按计划被拒。原样例按带符号零的数值相等核对。两算子替换只核对接口，不证明真实内核、显存、层序或三路数值结果。[C03][C05][C06]

原岗仅交 PC 候选，实际操作还需另批及本人明确许可。真实链的来源许可、同域同次受理、原用户 GPU1 准入、解码器层顺序依据、进程边界和汇总范围尚未实核。未修改原件或登记。[C01][C02][N01]

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_cause_plan_pc01\PLAN_K7_S07_CAUSE_PC_r3.md | 8dedd034b8e50639decf8781c12d48df389f6d495496daf94a81359044aa5f45
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_cause_impl_pc01\cause07.py | 8927ef2b4eacdbeff8549f5e945507fe3a838fe56ed86b9d2831e27b76cb8bf9
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_cause_impl_pc01\PLAN.txt | 05b9e437ed5fd2296bbd25fd7dc982ed3556f57314bc3b2e79b841c4b5750eba
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_cause_impl_pc01\PRE01.sha256 | c10b40f6dbd5b7f6d1cd38e6dfe462a93126fa0be27a12fa345561cec9792fd1
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_cause_impl_pc01\synthetic01.py | 37887baa0c0974768bafdaf1f456a08f9d6a5e51bd213c68a7e2d3807321b26d
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_cause_impl_pc01\records\synthetic01.txt | 11f2340cf8495a03cff25637a04b636063c985d3ec8048cd28b2086a58ff7702
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_cause_impl_pc01\records\parse01_excerpt.txt | 88b5776b42e2c92541721b94fe7689e990b045c0e2e090229a32823447c2be5d
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_cause_impl_pc01\config02.ps1 | eef188f5127c89e8f7ed19bce5c1e5b200cb6d483734faf3f904e30d5359aea1
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_cause_impl_pc01\records\config02.txt | 96e68a369c7999e2fff6e4afadee3093d3e9999a2b24cc6558312fb4feb1954b
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\judge_float64_r2.py | 85876d5573cf3e6c072c2eaa2804c71422ad450a34b1bbe7be461b380e02302f
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\diag_float64_originals.py | 2557733d2002cf4facd625ad3df55786f7e603d94e9a13ece6e470c1e8a87283
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\diag_float64_r3.py | 8708d533e96067e028e30fe2c176446ac9878d09c3d0078254dbfb9b132461f9
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\diag_map_selection_r2.py | d6fc56b9b739b155071afef90df80fbfad6c2cd8949a71fc78f0a5f92b7ec537
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\resource07\ledger_4090_s07_pc.py | 9a565d5a47d2df677bbb09a79443405e42882cbbb2b89d489573889ca4decd79
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\prod_r1\jobs\checks_gpu1_s07\gpu1_originals_s07.json | 99c75e7e382741b6718cd7fd47abf2de53be105ea0b0dcb2030b1d6a68dcaeda
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\derived_r4\mtr_adapter_tp.py | 6580fd95caaf7f216aa2072adae5050527f32f97f0fe9aa6505487ef7aab094d
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\a1_rebind_01\replacement\payload\A1_DERIVED_FROM_06_SEED07.json | b45874cd1a51206ffdc769c25e7d46f7427597ebc25401da403c6c41581edffb
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\payload\A1_EVAL_CONFIG.json | 2ffa4d2f987c1713d5ad314ff788716c6d494970f3d8b73d9d84dc6e1433591d
N01 | nocode | Administrative scope, budget assumptions, dispatch conditions and limits. No execution authority.
```
