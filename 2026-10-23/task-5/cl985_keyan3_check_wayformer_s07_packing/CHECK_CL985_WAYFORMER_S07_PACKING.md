# 核对记录：Wayformer seed 20261007 装批调查与"纳入"建议

Tier 1 - 判断错的代价是把一份不该进入读数的装批比较纳入，或把该纳入的排除；恢复途径是两份原账本与完整差异流都绑定未改，可按负责人另一裁定重做处置回执。
Action: none
统筹「科研（3）」记于 2026-12-06 10:58，skills 发布 `T5\cl635_skills_release_active` [C01]。所核的是执行方的调查报告 r4 [C02]、机器调查原件 [C03]、越线清单 [C04]，以及「Wayformer 装批修订审查（5）」的统筹审阅 [C05]。

## 1 结论

同意建议负责人裁定纳入（include），保留全部动作及原始 e(a)、e6(a)，cause_resolved 保持 false。理由是已推送的补充说明 03 本身就这样规定：坐标差超过调查线只要求冻结前调查，超过暂停线才要求找到原因后才能进入读数 [C06]；Top-1 改变本身不使比较失败，只有参照间隔超过最大概率差两倍才算完整性失败，改变的动作进入 e(a) 与第 4、5 节的全部界限 [C07]。本次最大坐标差落在两条线之间，四次翻转都可由概率差达到。代码也按此执行：调查状态需要审查记录与负责人处置，只有暂停状态的纳入才要求原因已解决 [C08]。

## 2 我在云端用 Claude Science 从原件独立重算的

| 项 | 结果 |
|---|---|
| 越线动作 | 18 个，分布在 4 个窗口，都高于调查线，没有一个高于暂停线；最大值与报告一致 [C04] |
| 四次翻转的首选模态 | 由存的六个概率重算首个最大值，与存的 Top-1 全部一致；第 1620495 行证书侧两个模态概率恰好相等，按首个最大值取模态 1 [C03] |
| 可达性 | 四次的正式侧间隔都不超过最大概率差的两倍，都可达 |
| e(a) 与 e6(a) | 由存的前 30 帧轨迹重算，四次都与报告逐位一致；同编号模态的差很小，选中不同模态造成的差在一百多毫米，与各自账本内两个竞争模态的间距相当 |
| 翻转与越线是否重叠 | 动作与窗口都不重叠 |
| 调查原件的状态字段 | complete；没有读标签、没有重跑比较、没有重生成预测、原文件未改 [C03] |

## 3 转发文本

审查（5）给的转发文本里，packing 回执摘要 ec48a048… 与调查原件摘要 8cc396e6… 都与原件一致 [C03]。负责人若同意，原样转发给「CL462 接续任务」即可。

```claims
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C02 | sha | T5\cl788_wayformer_ledger_stage_b\REPORT_S07_PACKING_INVESTIGATION_20261206_01_r4.md | c8da60702c35e7c3216662aad712e9c3de10b6e43fd2124e076ca6dcd75ec2fd
C03 | sha | T5\cl788_wayformer_ledger_stage_b\records\S07_PACKING_INVESTIGATION_20261206_01.json | 8cc396e6f7c33841bb021770c41b36735c52931dfbc691a0648a7c790b9cec29
C04 | sha | T5\cl788_wayformer_ledger_stage_b\records\S07_PACKING_CROSSINGS_20261206_01.jsonl | 5279b60089f4fb2fce58326c4ab5b48fff659c7e6c725f4303823a258a5aba12
C05 | sha | T5\cl788_wayformer_ledger_stage_b\COORDINATOR_REVIEW_S07_PACKING_20261206.md | d80444bf702693fb5882bbdb342af84605bd1fadc0360f9197e5077838f21d66
C06 | line | T5\cl141_timestamp_repo\repo\push_cl786_2026-11-30\wayformer_amendment03\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 9 | contains "requires investigation before freeze"
C07 | line | T5\cl141_timestamp_repo\repo\push_cl786_2026-11-30\wayformer_amendment03\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 20 | contains "A Top-1 change does not by itself fail the comparison"
C08 | line | T5\cl788_wayformer_ledger_stage_b\code\packing_gate.py | 38 | contains "receipt['status'] == 'hold'"
```
