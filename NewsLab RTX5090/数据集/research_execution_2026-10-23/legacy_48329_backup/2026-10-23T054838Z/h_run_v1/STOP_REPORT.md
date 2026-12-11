# h_run_v1 接续停止报告

本轮尚未完成最终 report.md。按照执行提示词第 4 步第 5 条，在报告核对中发现冻结分析输出缺项后停止；没有修改冻结分析代码、前向代码或抽样表，没有重跑前向。

## 已完成的接续工作

- SF/WF 正式阶段于 UTC 2026-10-14T04:37:08Z 正常结束，两个进程退出码均为 0。
- 两个 COMPLETE 标记均 complete=true、all_finite=true；SF 正式计数 153,586，WF 148,860，与注册逐项一致；两份正式记录的 SHA256 与 COMPLETE 相符。
- 已通过 code/reg.sh 运行原有 code/ledger.py。最终账和累计账均 304,632 次，四次前向尝试全部通过，差额为 0，equals_registered=true、fully_explained=true。
- SF/WF 分析前均核对原冻结哈希，五项全部通过。只运行原冻结 analyze.py，各一次；正常退出，输出统计格分别为 217、428。
- 按提示词第 8 步保存运行后 GPU 检查，GPU 1 MiB、无计算进程；已登记进程在检查时全部退出。
- 已运行原有 snapshot_after.sh。19 份快照比较 TOTAL_DIFFERING_LINES=0，既有目录没有新增或改动，既有 __pycache__/.pyc 条目一致。
- 已生成全部现有输出 SHA256 清单，并启动整体本机回拷。复制和逐文件核验的最终状态另见 transfer/ 下的核验记录。

## 发现的缺项与出处

冻结注册第四节第 6 条（source/REGISTER_AS_RECEIVED.md:88）规定：

> 误差量（D、D_pert、D_rem、I、G1、S_w，以及 M = 1 口径的均值与 Abs(Δ)）同时报 mm 与相对值（除以 J_1(S0) 的均值）。

冻结代码 analysis_code/analyze.py:303–314 的名次描述表，只渲染 swap 的平均 D、删除的平均 D_rem 和平移的 Abs(Δ) 的 mm 值，没有相对值表。相应 rank CSV 仅保存原误差均值、概率和计数字段，没有对应的相对值及归一化基线字段。这是名次描述表的量纲报告缺项；未据此判定已有主口径数值错误。

已核对的输出字段：

```text
rank_swap_SF_top1.csv: out_rank,in_decile,n,windows,mean,P_pos
rank_delete_SF_top1.csv: rank,n,mean,P_pos
rank_shift_SF_top1.csv: rank,delta,n,windows,abs_mean
```

分析代码冻结时间 UTC 2026-10-14T03:24:49Z，analyze.py SHA256 为 5867c67ed2eb7b7d3f8ae4a861bf8e34ff720de232bef62a66587a40ad51d632。冻结文件和所有原始分析输出原样保留。

## 为什么停止

执行提示词第 4 步第 5 条（source/PROMPT_AS_RECEIVED.txt:88）明确要求：

> 冻结后发现分析代码缺陷，先停止并报告，不自行修改继续；获准修复后，重新通过第 2 条的全部人工数据测试，并冻结新哈希。

因此没有通过报告脚本私自补算，没有改动 analyze.py，也没有重做核验或正式运行。报告装配草稿只在本机 work/ 中准备，未上传或执行。

## 已读取结果的范围

在所有正式运行完整结束后读取了完成标记、计数、两本账、原分析代码与人工数据测试输出。为核对这一缺项，读取了 SF 的 rank_swap_SF_top1.csv、rank_delete_SF_top1.csv、rank_shift_SF_top1.csv 各自表头和前两条数据行，以及冻结渲染代码。已生成的分析 JSON 和完整结果章节已作为文件回拷；本轮未对它们补算或修改。

## 待人工决定

是否授权修复名次描述表的相对值报告缺项，或明确注册第四节第 6 条对名次表的适用口径。在获得新指示前，保留旧冻结版本与全部输出，不自行修复、重跑分析或宣布最终报告完成。若授权修复，将按提示词保留修改前后的代码和输出，披露原因、差异、已读结果与新哈希，全部人工数据测试通过后重新冻结。
