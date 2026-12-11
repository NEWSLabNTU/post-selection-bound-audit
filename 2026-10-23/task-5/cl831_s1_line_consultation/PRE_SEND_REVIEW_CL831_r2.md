# CL831 发送前审查 r2：S1 通过线问询包第 2 版

审查对象：`CONSULTATION_S1_PASS_LINE_MTR_REFERENCE_BACKWARD_r2.md`（sha256 ed77390391844ea6c4fbef1e3b6134c018721edf86fb1526198d6a2cd8318c25）。
审查人：Claude Code 会话“S1问询发送”，2026-12-01，按派发 r2（3823ca8b…）。第 1 版审查 `PRE_SEND_REVIEW_CL831.md`（5e3da9b4…）对应第 1 版包，原样保留；本文件只管第 2 版包。
判断标准：Fable 只看得到包的文本（派发 r2 第 1 节）。本文件不写我对五个问题的看法。
引文与代码摘录由 `records_r2\check_cl831_r2_step0_and_quotes_fix1.py`（19332789…）核过，输出 `records_r2\check_r2_step0_quotes_fix1_out.txt`，52 行全部一致。其中包括第 3 节两段代码摘录，去掉空白后与内核源码逐字相同。第一次运行有 1 行不同，原因在我自己的核对脚本，见报告。

VERDICT: CLEAN

理由：第 1 版审查的 G0–G7 与 L1–L4 都已消除。新写的句子里没有发现很可能改变回答、或让回答者照包答不了的问题。剩下的五条都很小，列在第二节。

## 一、第 1 版各条是否消除

| # | 第 1 版的问题 | 第 2 版的处理（行号是第 2 版的） | 结论 |
|---|---|---|---|
| G0 | 要求读源文件，而 Fable 读不到 | 第 0 节（9–11 行）：所需材料都在包里；读不到文件就引包的节号；缺的事实写进第 5 问，不要假设 | 消除 |
| G1 | 没写批偏移取键 | 第 3 节（63–73 行）写了三个整型输入和 key_start_idx 公式，附反向代码摘录（摘录与源码一致）；第 2 节写明编码器各批的键数不等、解码器相等；第 2 问加了“missing or wrong batch offset”；第 3 问加了“unequal key counts” | 消除 |
| G2 | 没写双精度测试和不过即停 | 29–31 行；第 2 问加了一句，问双精度测试与单精度线各管哪些故障 | 消除。新加的这一问见第二节 N2 |
| G3 | 没写卡型，也没写每种卡型各做 | 33–35 行；第 4 节开头写“on each card type” | 消除。型号细节见 N1 |
| G4 | 项数与上限；“hundreds or more” | 42、47、49–56 行写了 D、H、各输出的项数和结构上限，并注明没在真实批上测过；原来那句已删 | 消除。与源码一致（解码器 D 64/32 由 transformer_decoder_layer.py:50 与 MTR.yaml:28 得出；每行去重见 MTR.py:566；64 个查询共用一份基础下标见 MTR.py:540） |
| G5 | 零元素 | 57–59 行 | 消除 |
| G6 | 前向核保持原样 | 21 行 | 消除 |
| G7 | 严格确定性模式 | 34 行 | 消除 |
| L1 | 省掉了负责人的委托 | 25–27 行写明委托，并说明标尺还没有数值形式 | 消除 |
| L2 | “merely”，以及没有出处的负责人原话 | 128 行改成“There are two risks to weigh”，两种风险并列，不再归给负责人，也去掉了“merely” | 消除 |
| L3 | 三条候选详略不一 | A、B、C 各列了“Parameters to fix”；C 加了“原核的比值并列报告”，与 B 的原核一句对称；A 去掉了 R 的示例值 | 消除 |
| L4 | 项数夸大 | 同 G4 | 消除 |

## 二、第 2 版新写内容里剩下的问题

| # | 原句 | 问题 | 推向哪边，或哪个问题需要 | 是否足以改变回答 |
|---|---|---|---|---|
| N1 | “nuPlan trains on a whole NVIDIA A100-PCIE-40GB (not MIG)”（33 行） | 所引的 CL829 r2:50 只写了“整卡 A100（非 MIG）”。“PCIE-40GB”在 CL829 r2 全文里没有出现（核对脚本 B 段）。这一型号可能另有出处，但不在包的 claims 里。 | Q1、Q3 只需要 A100 与 4090 两种卡，用不到具体是哪一款 A100 | 否 |
| N2 | “Which of these faults would the float64 correctness test of section 1 catch, and which would the single-precision line have to catch?”（141 行） | 这一问预设了双精度测试的检出可以算到 S1 的账上。但包里没有写这项测试用什么输入、对照的“baseline”是什么（29 行只写了“the baseline computed in float64”）。所引的源文件 CL829 r2:84 也只写了“基准”，没有更多。所以这不是包里本可补而没补的事实。 | 轻微推向“单精度线只管精度类故障”，也就是更松的线。问法本身是两边都问的 | 否。回答者可以在第 5 问里指出 baseline 没写清 |
| N3 | “The two operators are hand-written CUDA kernels doing plain float32 multiply-adds (section 3)”（35 行） | “multiply-adds”可能被读成融合乘加（FMA）。第 3 节的摘录显示，反向里每个乘积先单独舍入，再做 atomicAdd。 | Q1 里 m 怎么数（乘积的舍入算不算一次） | 否。摘录本身给出了事实 |
| N4 | “It replaces the first version [C01], which failed its pre-send review [C02].”（5 行） | 能读文件的回答者（Codex）可以照着 C01、C02 去读第 1 版包与第 1 版审查。第 1 版审查不含对五个问题的看法，只列了缺的事实与倾向。 | 不推向某个答案 | 否 |
| N5 | 34–35 行写了 matmul 精度设置，说它管的是两个算子周围的 PyTorch 矩阵乘 | 包里没写 S1 比较时，参考实现本身在什么精度设置下运行。所引的源文件也没有写。 | Q1、Q2（参考实现若用 matmul 实现，会受这项设置影响） | 否。源文件里没有这项事实；回答者可以在第 5 问提出 |

## 三、核过、没有问题的地方

- 第 1 节各条转述（19–31 行）与 DEVIATION r2:35、CL824 r2:12、19，以及 CL829 r2:24、27、50、76、84、86 一致，所在段落也看过，没有说过头。
- 第 2 节的规模：对象上限 32、折线 768（CL829 r2:24），近邻 7（MTR.yaml:7），8 头，编码器 D 32（MTR.yaml:15、17），解码器每个中心对象 64 个查询，基础 256 加动态 128 个下标。这些都与源码一致。
- 第 3 节两段摘录与 weight kernel_v2.cu:186–206、value kernel_v2.cu:201–210 逐字相同（去掉空白比较）。106 行说 shared_value_indices 已经含了偏移，与 value kernel:59–60 一致。
- 三条候选线与两种风险的写法对称。五个问题没有暗示答案。第 3 问列的输入类别各方面都覆盖到了，没有偏向。
