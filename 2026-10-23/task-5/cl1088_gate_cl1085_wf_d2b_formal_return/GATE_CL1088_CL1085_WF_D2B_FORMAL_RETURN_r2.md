# 把关 CL1088：Wayformer nuPlan D2-B 正式读取的回报（CL1085）接受 [C01]

Tier 1 - 判错的代价是一个开发集日表被错当成可用；恢复途径：记录都在，表没有次数预算，但再读要负责人定 [N01]。
Action: none

写于 2026-12-13 13:23，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

本件取代同目录未交付的第一版：那一版过门被拒，原因是工具不让绑访问记录本身，改绑同字节的快照，正文其余未变 [N01]。

## 结论

接受。开发标签表读了一次，退出码 0，16 个点值与正式拟合的报告逐位相同，日表与 F1 都完成 [C01][C02][C03]。这次读取已用掉，不再读 [N01]。

## 逐项

| 项 | 依据 | 结果 |
|---|---|---|
| 报告与闭合草稿的摘要 | 本机重算 | 与转来的相同 [C01][C04] |
| 执行方回执 | r3 回执末行 | PASS [N01] |
| 只读了一次 | 运行记录里一个开表时间、非合成；开表标记一份 | 成立 [C05][C06] |
| 用的是放行的那份授权与配置 | 运行记录第 6、9 行 | 与放行件所绑相同 [C07][C08] |
| 比较两侧是否独立 | 见下节 | 不是同一份文件；是同一套报告代码的重算 [C09][C10] |
| 内部核对 | internal_check.json 16 行 | 全过；另写的汇总与报告值差不超过 2.3e-16 [C11] |
| F1 | 读回记录第 25 行 | rc 0 [C12] |
| 访问记录 | 本机重算，与 13:07 的快照比 | 摘要与快照相同，执行方没有动 [C13][N01] |
| 没有用卡、没有读确认集或留出集 | 执行方自述 | 未核，我不连服务器 [N01] |

## 最大差正好是 0，是否自己比自己

不是 [N01]。

- 参考一侧是正式拟合那次进程写下的 `report_P7.json`，摘要绑在正式配置里，开表之前读入 [C09][C14]。
- 重算一侧是这次进程打开标签表后，用报告器重新算出的值 [C10]。
- 两侧用的是同一套报告代码、同一环境、同样的输入，所以逐位相同是该有的结果 [N01]。它证明的是日表与正式拟合出自同一次计算，可以拿来做推断；它不是另一套实现的独立复核 [N01]。
- 独立的那一层是内部核对里另写的汇总，12 个单系统点里有 7 个与报告值差在 1e-17 到 2.3e-16 之间，不是 0，说明确实走了另一条算路 [C11]。

## 数（开发集，单位毫米）

三系统均值：theta1 0.011，theta2 0.014，theta3 0.144，theta4 0.210 [C15][C16][C17][C18]。按天的标准误依次约 0.65、0.59、0.18、0.19 [C15][C16][C17][C18]。四个点都远小于锁定的 Δ_WF 2.488 [C19]。

## 欠

- 第 91 条闭合条目未追加，等负责人在本会话同意后由我写 [N01]。
- 第 88 至 90 条（拟合）的闭合条目没有草稿，要先读拟合的回报再写 [N01]。
- 未读：`f1_results.json` 全文、`environment.txt`、两份部署与读回脚本 [N01]。

```claims
C01 | sha | T5\wayformer_posttraining_ports\policy31\cl1085_d2b_formal\REPORT_CL1085_WF_D2B_FORMAL_r3.md | 2d4ef88c947f023fca916c325db787dd02fb173eece44be0a16a6eb59a76ab9a
C02 | sha | T5\wayformer_posttraining_ports\policy31\cl1085_d2b_formal\records\compare.json | 6d8a8a6b6cc457befc42ff160bf6e1d4cc511a00ce26c186aee8f09eb8156b4d
C03 | sha | T5\wayformer_posttraining_ports\policy31\cl1085_d2b_formal\records\exit_code.txt | 9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa
C04 | sha | T5\wayformer_posttraining_ports\policy31\cl1085_d2b_formal\DRAFT_ACCESS_CLOSEOUT_91_CL1085.json | df1a693e17d128026935a9f3e347afa4e23a73b87f44dcc697c476eb0f4253ad
C05 | line | T5\wayformer_posttraining_ports\policy31\cl1085_d2b_formal\records\run_record.json | 81 | contains "2026-12-13T13:15:46+0800"
C06 | line | T5\wayformer_posttraining_ports\policy31\cl1085_d2b_formal\records\run_record.json | 80 | contains "false"
C07 | line | T5\wayformer_posttraining_ports\policy31\cl1085_d2b_formal\records\run_record.json | 6 | contains "60d158cd76bf5a2d069427c30a12eb7c1f0eb62b21624f311aa910e5cb8750b3"
C08 | line | T5\wayformer_posttraining_ports\policy31\cl1085_d2b_formal\records\run_record.json | 9 | contains "07c8f1efc6763158d346a9b8f48118c58bc77a23fcbb12f81b0fa8db37d2c594"
C09 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_dayseries_b.py | 113 | contains "ref = CMP.reference_points(load_json(a.reference))"
C10 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_dayseries_b.py | 132 | contains "rep = RP.Reporter(dev, lab, a.delta, SI, RP.Options())"
C11 | sha | T5\wayformer_posttraining_ports\policy31\cl1085_d2b_formal\records\internal_check.json | f68ee8b0b7b1ec1b9bd0846e101f305a26327c7c01db0ea4aa3796ea9a40f980
C12 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7286_10.4.42.241\stdout.txt | 25 | contains "CL1085_F1_DONE rc 0"
C13 | sha | T5\cl1085_wf_d2b_formal_release\ACCESS_SNAPSHOT_CL1085_D2B.bin | 0bafe307a7472d2c5ac0d824af6076de7c4dfbe34089a5fd5a8ac4090cda4848
C14 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\FORMAL_CONFIG_CL1083_CANDIDATE.json | 53 | contains "ea2f76012f045e62fe194e8752bd6dcdd46e5818719214a9ab9f159d74ba1526"
C15 | line | T5\wayformer_posttraining_ports\policy31\cl1085_d2b_formal\records\f1_summary.csv | 14 | contains "mean3,theta1,0.010984770769074892,0.6673656190690719,0.6568083947231506,0.6467378163431389"
C16 | line | T5\wayformer_posttraining_ports\policy31\cl1085_d2b_formal\records\f1_summary.csv | 15 | contains "mean3,theta2,0.01391243126077501,0.5598254220121703,0.5961418283471349,0.5861639341127115"
C17 | line | T5\wayformer_posttraining_ports\policy31\cl1085_d2b_formal\records\f1_summary.csv | 16 | contains "mean3,theta3,0.14436918434041485,0.1176550477056235,0.17602093793130882,0.17738661348727053"
C18 | line | T5\wayformer_posttraining_ports\policy31\cl1085_d2b_formal\records\f1_summary.csv | 17 | contains "mean3,theta4,0.2096650913850314,0.13788294952472177,0.1902891592973471,0.18996633114615266"
C19 | line | T5\wayformer_posttraining_ports\policy31\cl1085_d2b_formal\records\run_record.json | 10 | contains "2.4881979157507845"
N01 | nocode | 统筹的把关结论、读法与未核说明
```
