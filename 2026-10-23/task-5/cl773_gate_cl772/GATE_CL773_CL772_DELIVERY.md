# CL773 把关：CL772 交付（CL715 补充 02/03：28 窗重建、41 条带的严格范围、两颗种子的标注）

级别 1 - 写错的代价是论文里“开发集读数不受装批影响”与“单行前向账本可作参照”两句的范围写错；恢复途径是两份账本、车日序列与已存带都在，可重算，没有任何东西冻结。
Action: none
写于 2026-11-29 22:08，审查方（写 CL771、CL772 的审查会话），skills 发布 `T5\cl635_skills_release_active`。输入：报告 [C01]、标注 [C02]、SHA 清单 [C03] 及报告点名的 records 与 code。写入目标：本文件；我的重算脚本与输出 [C04][C05]。下游：CL715 这条线收尾；论文方法部分与披露句；Wayformer 与 MTR 的装批读法。可能的花费：无。

## 0 服务的句子

论文 AutoBot 方法部分：开发集上每个登记读数在正式装批与逐动作单行前向之间，带端最多能移动多少、会不会跨过 0 或 Δ；以及共卡期间写成的单行前向分片能否作参照。

## 1 结论

- **接受交付 [C01]。** 两项结果都由我独立核过：
  - R 项，结果 (a)：28 窗、17,371 个动作逐位相同，含 0.862 mm 那一窗、两个对照窗与 25 个共卡期的窗；重建全程 GPU0 上只有本次的进程。
  - M 项：我用自己的实现，从执行方的车日序列重算了全部 41 条带 [C04][C05]：已存带全部重现，两端范围与执行方的相差在 1e-9 内，读法全部不变。最紧的是 20261006 的 θ2（上端范围离 0 最近 0.0086 mm）与 20261008 的 U(R_swap)（0.046 mm）。
- **CL715 这条线的开发集装批检查到此可以收尾**，不需要再跑任何东西。
- **范围（论文照此写）：** 只比了两种装批；策略类读数的界是在拟合好的策略及其选择固定时（CL771 第 1 节更正 2）；带端的范围是严格上界，依赖逐窗界（三角不等式）与登记的带构造。

## 2 核对表

| # | 项 | 源 | 结果 |
|---|---|---|---|
| 1 | 交付文件摘要 | 设备重算 [C01][C02][C03] | 相符；清单 208 行 `sha256sum -c` 全过 |
| 2 | 计划与脚本摘要先于首次运行 | 两份 `plan_and_script_shas_before_cl772_*` 对现文件重算；文件时间 | 全过；list/compare/days 记于 21:45:44，本机自测文件 21:45:46–47；bands 记于 21:56:57，自测 21:57:00，M_BANDS 21:58:09 |
| 3 | 名单先于重建写定 | `R_LIST_RECORDED` 首行与文件时间；s37 的启动行 [C06] | 21:52:41 记下，重建 21:54:04 开始 |
| 4 | 名单规则与代码一致 | `cl715_s02_list.py` 的阈值与选取函数 [C07][C08] | 总体按分片时间不早于 22:33:54；第 3 项按窗口编号 SHA-256 取最小 20 个；第 4 项按 m 降序、并列按 SHA；与裁定记录 S3 一致 |
| 5 | 总体大小 | 报告；CL715 s29 的 1,123 个共卡前分片 | 2,915 − 1,123 = 1,792，与报告相同 |
| 6 | 逐位比较的范围 | `cl715_s02_compare.py` 的数组清单 [C09] | 轨迹、概率、Top-1、动作类型、槽位、候选序号六种数组，dtype、形状与字节都比 |
| 7 | 重建结果 | s37 原始输出 [C10] | same 28、different 0、两个对照都相同、outcome a |
| 8 | 重建期间卡上只有本次进程 | s37 的 util.log 与 procs.log 原文 | 16 次采样，GPU0 只有 pid 2227301（thsxw）或无；利用率 8–19%，显存 738 MiB；前后为 0%、20 MiB |
| 9 | 车日序列是对的序列 | s38 原始输出的摘要行 [C11] 与我对它重算；序列的点与 b 等于 K3 | 摘要相符；33 条序列的均值与 b 等于 K3 与 X 的值（执行方 M4）；且由它重现了已存带的 θ̂、ŝe、q、两端与索引摘要（我重算，第 10 行） |
| 10 | M 项的范围与读法 | 我的实现 [C04] 的输出 [C05] | 41 条全部重现、范围全部一致、读法全部不变；最近三条与报告相同 |
| 11 | 范围是上界 | 执行方 M2：2,706 次扰动；我在 CL772 的合成核对 300 次 | 都在范围内；只按 ± b 判时 41 条每条都有落在外面的（618 次），说明 ± b 不够、本次的范围是必要的 |
| 12 | 标注文件 | 标注全文 [C02] | 两颗各三句，前两句与最终报告第 1 节第 8 条相同，第三句与裁定一致；吞吐一段照写 |
| 13 | 241 上的进程与文件 | s42（#158） | 执行方读数，未核；新增约 28 MB |
| 14 | 执行方自报的三处工具失误 | 报告第 10 节；s41、s43b 文件头 | 名单本身与摘要在重建前已记，不影响 R1；其余两处只影响表格与注释 |
| 15 | 任务目录之外的读取 | 报告第 8 节对补充 02 第 6 节 | 都在点名范围内；PROPOSAL 与 VOID_NOTE 在点名的文件夹里，读一次，不作前提 |

## 3 分析

- **R 项说明了什么，没说明什么。** 共卡期写成的 25 个窗，与独占卡上的重建逐位相同；两个独占期写成的对照窗也重现。这说明这台机器、这套确定性设置下，对方满载的共卡没有改变这些分片的数值。28 窗按事先写定的规则选，包括 m 最大的 5 个与 0.862 mm 那一窗，所以“共卡造成了最大差”这一解释被排除；没有重建的另 1,764 个共卡期分片是推断，但没有理由与这 25 个不同。
- **M 项把读数的结论从“± b 下不变”换成了严格的“带端怎么动都不变”。** 最大可能移动是 b 的 4.6–89 倍，与 CL772 合成核对的两类情形一致：界均匀时约 5 倍，集中在少数车日时更大。最紧的 θ2（20261006）是逐系统的次要读数，它的上端为 −0.00972，最多移到 −0.00858，仍在 0 以下。
- **剩下的一处范围是策略选择固定。** 不建议测：要测就得用开发集标签重新拟合策略，这是一次新的标签访问；而论文评估的就是在正式账本上拟合好的这几个策略，“评估它们是否取决于装批”已经由界回答；重拟合的稳定性是另一个问题。照实写进范围。

## 4 接下来（我的建议）

1. **论文写法（待负责人确认后写进写作备忘）。** 方法部分一段，英文：“We compared the registered batched forward pass (batch size 128) with a per-action single-sample forward pass on all 1,688,922 development actions of each of the three seeds. Top-1 identity changed for one action in each of two seeds, both at top-two probability margins within one float32 unit; both seeds were admitted after this comparison was seen, a disclosed deviation. Using per-window triangle-inequality bounds and the registered stratified bootstrap-t band construction, we bounded how far each end of every registered development band could move between the two passes, with each fitted policy's choices held fixed; no end could cross 0 or Δ, the smallest margin being 0.009 mm. Single-sample shards written while another job shared the GPU were reproduced bit for bit on an unshared GPU (28 windows chosen by a fixed rule).”
2. **带到另两个模型。** 负责人已采纳 Wayformer 与 MTR 先登记并列条款（裁定记录 r2 第 2 节第 7 条）。审查方补充（待确认）：同一份装批读法里，把“带两端放宽 b”换成本次的严格范围、两个方向都查；车日序列与范围脚本照本次的做法。理由：读法 CL716 第 3 节第 3 条的缺口就出在这里，另两个模型不应再从旧写法起步。由管那两条线设计页的会话写，随各自已有的最终跨家族复审。
3. **留出集。** 读法第 4 节表中第一种结果的下一步（留出集沿用批 128；7b 里另加一份留出集单行前向账本）仍未裁；到 7b 那一步，读完留出集登记再提，不从开发集结构推留出集。

```claims
C01 | sha | T5\cl715_autobot_single_sample_ledger\REPORT_CL772_SUPP02_20261129.md | 1633758982c76ef8ef9085d867571e739ffa8bcbd55f4e9be8330edb6955bcd7
C02 | sha | T5\cl715_autobot_single_sample_ledger\ANNOTATION_CL772_SEEDS_20261006_20261008.md | b11a7b20d9fce9bac22025596cb0371e39bcd8f5ae9f48258abef5ebc5981354
C03 | sha | T5\cl715_autobot_single_sample_ledger\records\SHA256SUMS_CL772.txt | 45a4b047356aedcae16b9fde907fde36747420e39d346444794602cf1c7e070f
C04 | sha | T5\cl773_gate_cl772\recompute_m_cl773.py | ff27e651e442f26b9555a0ed8ebdcaaada2c3681965d10d093133b666c7d77a3
C05 | sha | T5\cl773_gate_cl772\recompute_m_cl773_run1.txt | 18be03992a12d70aba635361c8f846ace394a96cf1b0508f01ddc9cea3d54892
C06 | line | T5\cl715_autobot_single_sample_ledger\records\s37_rebuild_a1_out.txt | 16 | contains "rebuild start 2026-11-29T21:54:04+08:00"
C07 | line | T5\cl715_autobot_single_sample_ledger\code\cl715_s02_list.py | 43 | contains "item3 = sorted(rest, key=wsha)[:n3]"
C08 | line | T5\cl715_autobot_single_sample_ledger\code\cl715_s02_list.py | 47 | contains "ranked = sorted(cand, key=lambda w: (-m[w], wsha(w)))"
C09 | line | T5\cl715_autobot_single_sample_ledger\code\cl715_s02_compare.py | 25 | contains "ARRAYS = ('traj', 'probs', 'top1', 'a_type', 'o_slot', 'i_index')"
C10 | output | T5\cl715_autobot_single_sample_ledger\records\s37_rebuild_a1_out.txt | regex different.:0,.outcome.:.a.,.same.:28 | exactly 1
C11 | line | T5\cl715_autobot_single_sample_ledger\records\s38_days_out.txt | 30 | contains "DAYS_SHA256 8fe3327619cc24bf4962ba67304fd65d31d39890878f9dfcb64486eb7d2d801e"
```
