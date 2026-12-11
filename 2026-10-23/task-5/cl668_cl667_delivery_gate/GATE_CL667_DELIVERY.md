# CL668 把关记录：CL667 交付（142 派发新稿 [C01]、241 的 WOMD 计数派发 [C02]、NDPNet 检查点取回派发 [C03]、NDPNet 决定新稿 [C04]）

级别 1 - 写错的代价是放出带缺陷的只读派发，损失一轮；恢复途径是各派发的交付回来后把关，MTR 与 NDPNet 训练启动前的放行检查再核一次。
Action: none
写于 2026-11-27 21:17，主审查会话。输入：上列四份文件、本机探针计数的脚本与输出 [C05]、探针直方图 [C06]、CL250 窗口脚本、NDPNet 的目标构造文件。写入目标：本目录。下游：负责人决定是否发出三份派发。可能的花费：无。

## 1 结论

四份文件我都同意，三份派发可以发。上一份把关记录 [C07] 第 3 节的四项都已照改，没有发现新的缺陷。

## 2 核对表

| # | 项 | 我核对的源 | 结果 |
|---|---|---|---|
| 1 | 142 派发新稿相对旧稿改了哪些 | 两稿逐行比对 | 改了四处：文件头说明、解析方式的提醒、场景库一条删去 `du` 并改报 `df`、计数说明；另加一条引用。其余逐字未动。成立 |
| 2 | WOMD 逐窗 N 在 `windows.jsonl` 而不在缓存索引 | CL250 报告里写字段的一行 [C08]；窗口脚本写出这一行的语句 [C09] | 成立。我上一份记录写“在缓存索引里”是没核的推测，交付纠正得对 |
| 3 | N 的定义：前 21 帧至少一帧有效、去掉自车 | 窗口脚本 [C10][C11] | 成立 |
| 4 | 241 派发的 W2（存的 L 与占用数同 N 的关系） | 窗口脚本 [C09] | 与写出该行的代码一致，不会因审查方写错而白停一轮 |
| 5 | 241 派发的读取范围 | 派发 [C02] 第 1 节 | 三个点名文件，不列目录、不做 `du`、不开场景。同盘有训练在读，逐窗索引是几千行的文本，顺序读一遍的负担可以接受（推断，文件大小我没有数） |
| 6 | 探针读数：5,954 窗，槽数 14、31、63 时 N 大于槽数的占比 0.8483、0.5447、0.1703 | 探针直方图 [C06]，自写脚本重算 | 相同。总体是探针的窗口，不是正式评估窗口，交付已写明 |
| 7 | NDPNet 真值张量 4 维、最后一维是朝向差并做了绕回 | 目标构造文件 [C12] | 成立。符号相反一条的前提补上了；仍是读码结论，没有运行 |
| 8 | 决定新稿撤回“论文的数出自更早的代码” | 两稿逐行比对 | 已撤回，只留核实过的三点。决定不变 |
| 9 | 取回派发：不加载，只列压缩包成员并反汇编 | 派发 [C03] | 做法安全：反汇编只解析操作码。停下条件与禁止事项写全了。提醒负责人一点：派发里写“负责人已同意这次下载”，这句成立的前提是他把这份派发发出去 |

## 3 留给之后的

- 探针读数指向 WOMD 上 63 槽时有对象可换的窗口不到两成（推断，待 241 的正式计数）。若正式计数相近，MTR 的槽数是一个要负责人定的科学问题：取 63 则 WOMD 上替换一类动作的支持很薄；取 31 则与 Wayformer 同槽数，但偏离 MTR 的默认配置。这要进第三模型设计页，等 241 的数回来再议，现在不定。
- 本机探针脚本算的中位数是下中位数，开发集脚本用线性插值；两份输出里的 L 中位数口径不同，不要并排比较。241 派发要求的是线性插值，与开发集一致。

## 4 读了什么、没读什么

读了全文：241 派发、取回派发、探针脚本与输出。逐行比对了新旧两稿的差异：142 派发、NDPNet 决定（未改动的部分上一轮已读）。读了一部分：CL250 窗口脚本里选对象与写出逐窗行的两段、目标构造文件里写朝向的一段。没读：CL250 报告正文（交付引用的两行由它的回执核过）；CL196 探针的报告；两个封存目录。

```claims
C01 | sha | T5\cl667_cl665_revisions_and_two_dispatches\DISPATCH_CL665_142_READONLY_CHECKS_AND_SCOPE_RECORD_r4.md | 8c6f68b5114d620079d93aaf905c3ace40634d85d707f5b699c8973459c9f536
C02 | sha | T5\cl667_cl665_revisions_and_two_dispatches\DISPATCH_CL667_241_WOMD_WINDOW_COUNTS_r2.md | deab664d881a07105535b35c8a81325f7a69aeb30b74e94a320711f332694ed7
C03 | sha | T5\cl667_cl665_revisions_and_two_dispatches\DISPATCH_CL667_FETCH_NDPNET_CHECKPOINT.md | b80af1de721c049d1429fdbd60dd4dea61e0a1ba40352717d3137065ca93c4d7
C04 | sha | T5\cl667_cl665_revisions_and_two_dispatches\DECISION_CL665_NDPNET_HEADING_LOSS_r3.md | a2629a7f3835ed398025f92ff2674d6ffa908dfaa2d998adaf402de3dab10744
C05 | sha | T5\cl667_cl665_revisions_and_two_dispatches\womd_probe_counts_by_K_cl667.py | 8d47c526e28b1862b6a35f03be66d4fbea9fb6036c0a921eaf818d01c399f967
C06 | sha | T5\cl196_womd_probe_stage0\results_supp01\candidate_summary.json | 91a8bea63dee7f82b348838e65d2fc5685c28220a00d67d661b1ff2ee11e5439
C07 | sha | T5\cl666_cl665_delivery_gate\GATE_CL665_DELIVERY_r2.md | ac3cf2e936ef647eb5a04927312f21e98a6317046bef002c9f6e3bb4f96a74b0
C08 | line | T5\cl250_womd_eval_ledger_forward\REPORT_CL250.md | 45 | contains "windows.jsonl"
C09 | line | T5\cl250_womd_eval_ledger_forward\window_candidates_cl250.py | 180 | contains "context_occupancy=min(n,14),L=max(n-14,0)"
C10 | line | T5\cl250_womd_eval_ledger_forward\window_candidates_cl250.py | 82 | contains "keep=masks.any(axis=1)"
C11 | line | T5\cl250_womd_eval_ledger_forward\window_candidates_cl250.py | 93 | contains "for rank,index in enumerate(order[1:],1):"
C12 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\transforms\target_builder.py | 59 | contains "data['agent']['target'][..., 3] = wrap_angle("
```
