# 派发 CL1157：DenseTNT 三份派生件在 241 上的到站验收（读取线）

Tier 1 - 判错的代价：错序或字段不符的派生件进了读取，动作配不上；恢复途径：验收不读标签，可重做，派生件可从源库重新导出 [N01]。
Action: run T5\cl131_post_seed2_tools\phase_b\ssh_log.py

写于 2026-12-14 01:04，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付接收格式件的会话（读取线）[C01]。

SUPERSEDED-OK ssh_log.py 同目录的 ssh_log_cl447_s15.py 是已退役的副本，连接照用原件 [C02]

转发即可执行 [N01]。**本件不批准：** 读标签或真值；回原始评估分片；占卡；删除任何文件；写访问登记 [N01]。

## 0 什么时候开始

导出线把三份派生件传到 241 的 `/home/thsxw/womd_recv_v1/densetnt/`，三份都核过之后最后写 `LANDED_CL1156.json` [C03]。**这个文件在了才开始**；不在就不读那个目录里的件，回头再看，用读完即退的命令 [N01]。在它出现之前，PC 上的接线与合成测试照做 [C04]。

## 1 性质

| 编号 | 性质 | 保护什么 | 必须失败的情形 [C05] |
|---|---|---|---|
| A-1 | 每份的字节数与 SHA-256 等于 `LANDED_CL1156.json` 与随附清单里写的 [C03] | 验的就是到站的那一份 | 清单里的摘要改一位，报错 [N01] |
| A-2 | 行数与行宽符合你的格式件 [C01] | 固定行宽读取 | 截掉最后一行，报错 [N01] |
| A-3 | 由行内动作序号与窗口表逐窗重建键，与你 241 上共用历史表的窗口双向对上，不缺不重 [C01][C06] | 动作与窗口配对 | 调换两行，报错 [N01] |
| A-4 | 逐行有限；首个最大值等于行内的 `top_index`；**不核分数之和**，按你自己的更正与冻结合同 [C07][C08] | 分数口径 | 把一行的 `top_index` 改成别的模态，报错 [N01] |
| A-5 | 三颗各自绑定：种子、权重摘要、源库摘要与随附清单一致 [C01] | 不拿错颗 | 用 06 的清单去验 07 的件，报错 [N01] |

## 2 约束

- 只用 241 的 CPU，nice 19，线程不超过 4 [N01]。
- 输出写到 `/home/thsxw/womd_recv_v1/reader_check/`，不写 `/mnt/evo`：那个盘余量紧 [C09]。
- 你的格式更正请作为一份勘误随交付给我，我要拿它对合同 [C07]。
- 报：三颗各自验收用时与峰值内存。这是正式读取机时估计缺的实测依据 [C10]。

## 3 交付

验收计划（摘要在第一次运行前记下）、脚本与摘要、三颗各条性质的结果、各条必须失败情形的原始输出 [C05]、勘误、用时。交付后停下。

**停下来报的：** 任何一条性质在真实件上不过；要碰访问块之外的路径；原因说不清。工程问题自己修了接着做，逐次列出。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C11]。

```access
READ   | pc  | T5\cl1157_dispatch_reader_arrival_check_densetnt_241
READ   | pc  | T5\cl436_womd_reader_implementation
WRITE  | pc  | T5\cl436_womd_reader_implementation\k31_cl1027\*
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /home/thsxw/womd_recv_v1/densetnt
READ   | 241 | /mnt/evo/thsxw/cl1137_reader_real_inputs
WRITE  | 241 | /home/thsxw/womd_recv_v1/reader_check
FORBID | 241 | /mnt/evo/thsxw/womd_eval/formal_v1
```

```claims
C01 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\R9_RECEIVING_FORMAT_r2.md | f8077739a13f0494b68f1b96357bae2964afe1ae8af4afa145df0633ec584213
C02 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C03 | sha | T5\cl1156_release_densetnt_derived_transfer_133_nas_241\RELEASE_CL1156_DENSETNT_DERIVED_TRANSFER_133_NAS_241.md | da5a176dc06036217fe75e64bb96f30f1d7913e4f5726414eb0fd80874e267e6
C04 | sha | T5\cl1152_gate_reader_cl1137_real_inputs_and_dates\GATE_CL1152_READER_CL1137_REAL_INPUTS_AND_DATES.md | 7931cc4774dbaec9883ee19115b847d1ca6104c305f4344ea92f081e8ab83f97
C05 | plan | CL1157.A-1:A-5
C06 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\REPORT_CL1137_K31_r3.md | 4be1fbf447294accd41d72796abff99412e7fd74530157ea64fa8c6c7b97d266
C07 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 30 | contains "DenseTNT q=exp(s−logsumexp(s)) over six emitted full-grid log scores after NMS"
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 118 | contains "rather than feeding sigmoid/log scores into probability consumers"
C09 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1153_export\STEP1_CL1153_NAS_PATHS_AND_SPACE_20261214.md | 15 | contains "`/mnt/evo` 可用 154,311,401,472 字节"
C10 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\REPORT_CL1137_K31_r3.md | 31 | contains "不能据此给正式总机时"
C11 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 统筹的决定、要求、范围、约束与未核事项
```