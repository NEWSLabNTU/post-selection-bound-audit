# CL298 v0.1　复审核记

下表逐项列出草稿的文字、可选解释和本规格据以执行或停止的位置。复审时请区分需要作者裁定的科学定义与只需核对交付记录的运行事实。（DISPATCH_CODEX_WRITE_SPEC_CL298.md:21–28,34–50）

## 一　待裁定或待核

| 事项 | 原文、备选与本稿处理 |
|---|---|
| C-eval 的 P10、P3 都空 | 补充说明写“该层不修正”，对应零修正；CL279 补充规定表值为 NaN，WOMD 任何排除集出现 NaN 即停。原实现先以 P3 回退，若仍无值，严格模式遇非有限即报错。两者在没有触发的场景上可以给出相同结果，触发时行为不同。本稿保留严格停线，双空时由审查方决定是否另行允许零修正。不要把 N6 自身缺层时关门与 C-eval 双空混同。（WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_4.md:68；PROMPT_CL279_SUPPLEMENT_01.md:12；analysis_core.py:50–66；cl245_core.py:34–39；cl259_core.py:102–111,119–125） |
| N6-1se 的冻结及单位不足 | 草稿 §10 明列其确切定义待确认。§6 指定 N6 的 α*、κ*、被选设定的 U*、逐场景样本 SE 和最小出手率/网格号；另可设想全局最大 U、对候选 U 或各折均值估 SE，但这几种均不符合 §6，本稿不用。单位数 0 或 1 时，样本方差无定义；退回 N6、取 SE=0、记缺失均会引入草稿未定的行为。本稿遇此停报待核，不生成阈值；SE=0 只用于指定的合成恒等式或真实样本方差恰为零。开发集的车日归并为接口说明，无真实 nuPlan N6-1se 回测。（WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_4.md:84,158–159；DISPATCH_CODEX_WRITE_SPEC_CL298.md:17,44,49；cl290_run.py:443–470；DEFINITION_MEMO_CL253_F0.md:17） |
| 描述配对的区间水平 | §7 把 98.75% 的适用范围限定为四终点及第 9、10 项，但 §5、§7 又要求 C-eval−C-train、N6−M1、M2−C-eval、N6-1se−N6 有带，未给描述带的数值水平。沿用另行登记的描述带水平、或明确授权在替身演练中对这些量也用 98.75%，是不同选择。CL279 对所有 keys 共用一个 level，其旧默认 98.33% 不能决定本问题。本稿只固定 W1–W4 为 98.75%，描述值共用场景重抽、另传待核水平；该值未定时不得宣告 C 的区间交付完整。（WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_4.md:68,90–92,107；stand_in.py:28–31,53–57,155–166；SPEC_CL279_v1_1.md:79–83；DISPATCH_CODEX_WRITE_SPEC_CL298.md:15,23,46） |
| N6 轴的单位写法 | §6 将 g 标作 mm，却又写 g(v_k)=1，修正式省写 mm→m；若对 v_k 直接用毫尺度的 gate_score 归一，会与 CL259 冻结实现差一层单位。§6 同时要求“照 CL259…原样”。本稿据所指实现取 mean_t‖v_k,t‖=1，m_k 是毫米，κ·m_k 除以 1000 后乘轴；请确认登记稿是否补出这个约定。M1 的 m_k/g(r̂) 为同单位比值，不再作此换算。（WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_4.md:74,78,82；SPEC_CL259_v1_2.md:52–57；cl259_core.py:84–99,119–125；cl248_core.py:42–44；SUPPLEMENT_01_CL290_PART1.md:19） |
| 描述臂清单是否正式冻结 | 草稿 §10 保留“全部搬”或冻结前明定删减两种选择；本次派发已明确让执行方实现 N1–N5 与 S_donor 全部。交付按完整清单，最终登记范围仍待作者确认。§10 另列的噪声对照五处改动属于其他任务。（WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_4.md:72–86,137–146,158–161；DISPATCH_CODEX_WRITE_SPEC_CL298.md:11–15,50） |
| CL290 三个 M1/M2 参考文件的整件绑定与现场环境 | 两对逐窗列确定存在；可读报告 §5 指向交付清单，但未逐一给出三颗种子 CSV 的完整 SHA。本次起草只读一个表头。不能把表头摘要、SUMMARY 摘要或当前服务器文件自己算出的 SHA 当作独立交付绑定。执行时从既有 part1/SHA256SUMS_CL290_PART1.txt 定位对应真实条目并与服务器原件核对；路径、版本、线程/BLAS、资源与本次专属新目录同时只读核实。核不到即停。这是输入核实，不能改为只比聚合值。（REPORT_CL290_PART1.md:142,159,163–165；cl290_run.py:802–803,817–822,909–924；CODE_FREEZE_CL290_PART1.md:22–25；DISPATCH_CODEX_WRITE_SPEC_CL298.md:21,26,42,48–49） |

## 二　已有来源可以判定的差异

- **精确复现。** CL279 对收益和有限 τ 用容差，其报告列出了非零差。CL298 明定 float64 数值完全相等，按 CL290 的 `array_equal` 和 `same_choice` 验收；正负零位型不同不算失败。微小差异的具体成因待实测，起草阶段不归因。不要把“CL279 通过”当作 B 的无条件保证。（backtest.py:45–93；REPORT_CL279.md:40–48；SUPPLEMENT_01_CL290_PART1.md:13–15；cl290_core.py:97–100,117–137；DISPATCH_CODEX_WRITE_SPEC_CL298.md:34）
- **零 SE 恒等式的并列。** N6 容差选择可能使 U* 与全网格最大 U 不同。固定 (α*,κ*) 后，SE=0 的可选集合是 U≥U*；这些行都在原 N6 的 U 容差集合中。原 `select_step` 在同一 (α,κ) 内已依次比较 rate、grid，故在派发给定的并列前提下可精确比较所选 τ。新选择器仍只用字面不等式，不添加容差；不把恒等式改成一般的“一个标准误必选同门槛”。（cl259_core.py:264–273；cl245_core.py:45–52；WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_4.md:84；DISPATCH_CODEX_WRITE_SPEC_CL298.md:17）
- **供体、冻结参数和读法。** 池是层内秩近邻，排序以速度键和 ID 字节消歧；“速度最近”不能改作绝对速度差最近或同折限制。M2 是同一外折上下文的供体预测，用受体的轴和门槛重判；M1/M2 没有独立 chosen，但其收益、act 均有逐窗真参照。干跑 M2 的描述分支照 WOMD §7；CL290 的 N6−M2 读法不搬。（cl240_core.py:101–118；cl259_core.py:243–255；DESIGN_CL290_v0_1.md:59–60,81；SUPPLEMENT_01_CL290_PART1.md:16,19；cl290_run.py:780–803,817–822,883–890；WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_4.md:82–85,107）
- **旧入口。** `NuPlanTruth` 检查旧任务的固定条目文件；新入口应绑定本次真实预记。`stand_in.main` 把 feature_dir 当输出父目录，默认又指回 /mnt/evo。读取和输出参数必须拆开，新任务只在授权的新目录写入。旧默认水平、旧编号、旧输出位置均不能直接带入。（adapters.py:131–148；stand_in.py:28–31,169–190,216–218,238–246；DISPATCH_CODEX_WRITE_SPEC_CL298.md:46–49）
