# 噪声对照登记 v1.0 补充说明 04（冻结候选稿）：逐次收益与五项事先写明的描述性分析
Tier 3 - 这是登记文件，签字推送后不再改；写错的代价是五项描述分析在看过数据之后才定、或者定义与代码不符；恢复途径是签字之前由负责人逐字核对，并随修订 09 的跨家族终审由 GPT 一侧核对定义与代码是否一致。
Action: none
写于 2026-12-01 00:35，审查会话“CL286读真值审查”。取代草稿 v0.2 [C01]。签字另立文件：负责人按本文件的确切字节签字，签字后推送留时间戳，再进行任何噪声对照的开发集访问 [N01]。

本补充针对冻结版登记 [C02] 及补充说明 01 [C03]、02 [C04]、03 [C05]。写本稿时，与噪声对照有关的开发集访问为 0 次，N1、N1b、N2 都没有任何结果 [N02]。本补充不改任何实验定义、幅度、随机流、已封存的预测、读法与门槛，不改 15 次访问。

依据：负责人 2026-11-23 00:25 的裁定 [C06]，其四项是：现在落盘；写不成不使访问失效；只留 Top-1 ADE；五项描述性分析事先写明、没有门槛、不进登记的读法 [C07]。

## 1 多留下的量

A 角色（每颗种子一次访问）在给 N1、N1b 四个幅度打分时，对每个 L_w > 0 的窗、每个方法、每个幅度，除登记的约简量外，把逐次抽取的一个标量按抽取序号 q 的顺序原样留下 [N03]：

- Top-1 ADE 的收益 g_q = J(S0) − J(第 q 次抽取)，单位 mm，float64。它就是约简时用的那个数，不另算。

不留：真值坐标、逐帧误差、逐模态 ADE、minADE、FDE。文件只写在 241 的绑定数据区，不拷回本机；本机只留聚合量。每个文件附窗口 ID 与每窗起点，并写明冻结与绑定文件的摘要，用来把位置对回抽取与槽位。

披露：这是补充说明 01 第 6 项允许的“逐动作 ADE 标量”同一类量 [C14]。它与已封存的预测放在一起，原则上可能有助于反推逐帧真值；量级未知。

## 2 写盘失败时

逐次收益在该角色的约简结果落盘之后、访问回执落盘之前写入。写不成只记入该次访问的回执与访问条目，不使该次访问的登记结果失效，不触发重读。此时该种子的逐次收益缺失，第 3 节各项只报有文件的种子；是否另批访问取得，另行裁定。

## 3 事先写明的描述性分析

全部只作描述：没有判读门槛，没有论文句的条件，不进入登记第 5 节与补充说明 03 的分类。聚合照登记第 1 节第 6 条（窗口 → recording → vehicle-day 等权）[C15]；若给带，用补充说明 01 第 5 项的同一批日索引 [C16]。每项都按种子、方法、幅度分别报告，并报进入统计的窗口数。读回文件后，先由逐次收益重算 P、带符号均值、最坏损失、P32，须与该次访问的约简结果逐窗相等，才做下面各项。

- **D1 次数曲线。** 窗集：L_w ≥ 32 的窗（与登记的候选数对齐版同一批，1,445 个）。预算 b ∈ {1, 2, 4, 8, 16, 32}。N1：每个槽位从它的 L_w 次抽取里均匀无放回取 b 次，取这 14b 次的最大收益并与 0 取大，对全部取法求期望（由排序后的值精确计算，不抽样）。N1b：从该窗 14·L_w 次里取 14b 次，同样处理。与同种子、同窗集、已交付的 H^(b) 并列，并列出同一窗集上的满预算 P 与登记的 P32。不重算 H^(b) [N03]。
- **D2 改进频率。** 每窗：收益大于 0 的抽取占比。在 H_w > 0 的窗上另报收益不小于 0.5·H_w 与不小于 H_w 的抽取占比。
- **D3 逐槽位结构（只对 N1）。** 在 H_w > 0 的窗上：14 个槽位里有几个槽位的窗内最大收益不小于 0.5·H_w；最大收益所在的槽位是否等于该种子正式最优替换的被替换槽位。最大收益在几个槽位并列时取槽位号最小者。正式最优替换的被替换槽位取自该种子正式打分的 `windows.csv` 的 `best_swap` 列：它是该窗动作数组中最优替换的行号 [C08]，按同一窗在 `actions.csv` 中的同一行读 `o_slot` [C09]。只报重合率，不作因果表述。
- **D4 跨种子的逐次一致性。** 三颗模型种子用的是同一组扰动向量（随机流不含模型种子）[C10]。每窗、每对种子：两颗种子逐次收益的 Spearman（平均秩；抽取不足 2 次或一侧为常数的窗排除并计数）。
- **D5 方向响应（只对 N1）。** 在 L_w ≥ 32 的窗上，对每个槽位把收益对 (cos θ, sin θ) 加常数项做最小二乘，θ 由登记的随机流重算；报每窗 14 个槽位解释度的中位数 [N03]。

除此之外在这份文件上做的任何统计，都标明是看过结果之后做的。

## 4 论文里的写法

> We applied the registered high, low, or numbers-only rule using the paired day-bootstrap bands at 0.1 m across the three seeds. We also prespecified descriptive analyses of how often perturbations improved ADE and how the best gain varied with the number of draws. These analyses had no decision thresholds and did not enter the registered classification.

先报登记的分类（包括只报数值的结果），再报描述性结果。描述性结果与登记句子方向不一致时，两者都照实报告。

## 5 H^(b) 的出处

三颗种子同一张表、同为 1,445 窗、b = 1、2、4、8、16、32：种子 20261006 见 CL182 报告 [C11]，种子 20261007 见 CL155 报告 [C12]，种子 20261008 见 CL169 报告 [C13]。分析时从各自的 CSV 读，不从报告抄。

```claims
N01 | nocode | 签字与推送的程序安排，不是对代码的断言
N03 | nocode | 登记的定义，不是对现有代码的断言；代码是否照此留下字段由 CL819 复审核对
N02 | nocode | 访问次数的状态陈述，依据是正式访问日志之外的 CL286 各记录；审查方未打开受保护的日志
C01 | sha | T5\cl536_rulings_0025\NOISE_CONTROLS_REGISTRATION_ADDENDUM_04_DRAFT_v0_2.md | 46d8e39f535f4e94fb4a0ccd2413b28c99e8f726a15e767fab37c0ecd70d5c30
C02 | sha | T5\cl286_noise_controls_execution\amendment02_authority\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79
C03 | sha | T5\cl286_noise_controls_execution\amendment02_authority\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | ddf33b5f0bb532f758c2a2209763fdbeab1b2924c50231371da7398bab274a89
C04 | sha | T5\cl286_noise_controls_execution\amendment02_authority\NOISE_CONTROLS_REGISTRATION_ADDENDUM_02_ERRATUM.md | 9b1255ffa486ffefa44489c3d582890bfe3c806445f47fc6700a5d20f86a3820
C05 | sha | T5\cl337_noise_addendum03\NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md | ab5ca9e5a1917af4def28056465e020866c9784658fcf6014676bb39e9b9a504
C06 | ruling | T5\cl536_rulings_0025\RULINGS_2026-11-23_0025_cl286_raw_gains.md | 11 | contains "你要我裁定的全部照办"
C07 | line | T5\cl536_rulings_0025\RULINGS_2026-11-23_0025_cl286_raw_gains.md | 18 | contains "五项描述性分析事先写明，没有门槛，不进登记的读法"
C08 | line | T5\cl162_policy_pipeline_code\code\inputs\cl131\scoring.py | 128 | contains "'best_swap': int(np.flatnonzero(k == A_REP)[np.argmax(swaps)])"
C09 | line | T5\cl162_policy_pipeline_code\code\inputs\cl131\scoring.py | 107 | contains "row = {'window_id': side['window_id'], 'a_type': int(k[j]), 'o_slot': int(o[j]),"
C10 | line | T5\cl286_noise_controls_execution\SPEC_CL286_v0_3.md | 45 | contains "发生器输入不含模型种子"
C11 | line | T5\cl182_seed1_scoring_store_b6\REPORT_CL182.md | 394 | contains "common support (L_w >= 32): H^(n) \| Top-1 ADE \| (i) \| n=1"
C12 | line | T5\cl155_seed2_posthoc_analyses\REPORT_CL155.md | 88 | contains "\| 1 \| 2,455 / 40 \| 36.707"
C13 | line | T5\cl169_seed3_posthoc_replication\REPORT_CL169.md | 166 | contains "\| 1 \| 2,455 / 40 \| 38.323"
C14 | line | T5\cl286_noise_controls_execution\amendment02_authority\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 50 | contains "含逐窗、逐动作的 ADE 标量"
C15 | line | T5\cl286_noise_controls_execution\amendment02_authority\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 33 | contains "登记的三级聚合"
C16 | line | T5\cl286_noise_controls_execution\amendment02_authority\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 40 | contains "BOOTSTRAP_SEED = 20261021"
```
