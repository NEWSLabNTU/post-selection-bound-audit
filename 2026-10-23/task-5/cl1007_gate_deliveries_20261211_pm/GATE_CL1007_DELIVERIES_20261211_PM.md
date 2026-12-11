# 把关记录 CL1007：12-11 午后六份交付（AutoBot WOMD 第 0 步、Wayformer WOMD 08 整套、7b 依据与取回派发、MTR nuPlan 链长两份、Wayformer nuPlan 排程）[N01]

Tier 2 - 判错的代价是 Wayformer WOMD 08 在 142 GPU1 上按错的设备、种子或样本次序开训，或多对象那一次标签访问按与两条线现行落盘规则相冲突的方式执行；恢复途径：本件不启动任何东西，08 的启动另须负责人放行，多对象的访问另经派发与 WALK、EVIDENCE [N01]。
Action: none
写于 2026-12-11 12:57，会话「科研（6）」，技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

## 1 AutoBot WOMD 线（会话「AutoBot WOMD读真值审查」）[N01]

| 项 | 原件 | 结果 |
|---|---|---|
| 投影—符号产物已写出 | 回执 6752 的 stdout [C01] | 文件 152,119 字节，摘要 799d7be1…，目录里没有失败文件；内部 status 没有读过 [N01] |
| 逐折选择存盘、r̂ 不存盘 | cl298_core.py 第 189 行，预测由内存中的拟合器给出 [C02] | 属实；WOMD 上 r̂ 要在标签进程里用已存的逐折超参数重拟合，不重新调参 [N01] |
| 逐帧带方向误差不得落盘 | 读取器规格 v0.3 第 439 行 [C03] | 属实；该条把临时文件与进程间传递也算在内 [N01] |
| 组合前向入口与卡时 | forward_cl250_s3.py 第 62 行 [C13]；按历史吞吐折算，属量级估计 [N01] | 入口属实；卡时为估计，不作承诺 [N01] |

设计页第 43 行写的是把逐窗真实误差数组写进私有根 [C06]。它与 WOMD 规格第 439 行 [C03]、留出集凭据第 8 项第 29 行 [C04] 都不一致；开发集执行代码已按全程在内存的做法写 [C05]。这是我写设计页时没有先核两条线落盘规则的疏漏，TALLY +1（已有规则：先走管线再写规则）[N01]。

修订建议（待负责人同意后记台账，本件摘要即时间戳）：三个集合都改为标签进程常驻内存，逐帧误差、r̂ 与任何可还原标签的数组都不写盘；组合前向由不带标签读权限的子进程做，标签进程把组合的索引交给它、收回预测后评分；前向子进程失败可重试，不重开标签文件；标签进程自身失败则按负责人已定的规则停下报告，不重读 [C07]。估计量、三个臂、读法、封存概率都不变 [N01]。

## 2 Wayformer WOMD 08 整套（会话「Wayformer WOMD 缓存构建执行」）[N01]

| 项 | 原件 | 结果 |
|---|---|---|
| 交付件摘要与 v6 回执 | DIFF 件 [C08]，回执 RESULT: PASS | 一致 [N01] |
| 三份配置的逐键差异 | 我用 Claude Science 独立展开 extracted 下的 07 载荷与 set 下的 08 文件 | 读验 8 键、正式 11 键、申请 4 键，键名与取值同交付件第 2 节；其余键相同 [N01] |
| 四个脚本的逐行差异 | 同上，独立逐行比对 07 实跑脚本与 08 脚本 | 与交付件第 3 节一致；载荷以外的改动是路径、摘要、设备三行、标签名与下面两处 [N01] |
| 读验脚本的交卡条件 | execute_s08_readcheck_142.sh 第 14 行 [C09] | 由等 CL807 的两行换成要求 06 的 run_end_record 存在；它不判终态，终态由第 1 步的只读核对判 [N01] |
| 启动脚本绑定的 manifest | launch_s08_formal_142.sh 第 51 行 [C10] | 42fe7773… 取自 P10（同一种子 20261008）；属推断值，读验得出别的值时启动在该断言处停下 [N01] |
| 142 只读预检 | 回执 2586 的 stdout | 七个目标不存在；GPU1 上有一个进程；06 尚无结束记录 [N01] |

未变部分沿用 12-08 的 WALK 与 EVIDENCE 及 06 的 WALK/EVIDENCE r2 [C11]，其范围不因本件扩大 [N01]。我的结论：这一套可以交负责人预签；启动的前置是 06 只读核对通过、08 读验通过、读验的 manifest 等于第 51 行所绑的值、GPU1 上没有别的进程 [N01]。

## 3 留出线 7b [N01]

| 项 | 原件 | 结果 |
|---|---|---|
| 第一次正式运行没有读标签 | 依据件 [C12] 及其所引 6601、6602 两份回执 | 事件序列、出错位置、PUBLIC.json 与访问记录四者一致；没有逐系统调用的记录，这一点保持未核 [N01] |
| 访问记录条数 | HO7B_LABEL_ACCESS_LOG.md，我已读原件 | 标题加第 1 条的前后两半，读取窗数 4817 [N01] |
| 22 项登记输出 | 回执 6628 的 stdout，我已读原件 | registered_output 事件 22 次，其后有 registered_sealed 与 exit 0；清单本身未回读 [N01] |
| 取回派发 | 派发件 DISPATCH_CL999H（摘要 4269657b…；审查工具把这个文件名当受保护路径、不读，所以不设声明）[N01] | 登记汇总取回本机在凭据第 8 项的范围内 [C14]；补充分析汇总同为汇总，照同一办法 [N01] |

对取回派发的两处补充：theta 描述量里有 top5_days，带 vehicle_day 名 [C15]，扫描应把这一字段单独计数，该文件在 241 上把名字换成序号后再取回；派发里写的同意人改为负责人 12-11 12:09 的答复 [C07]。未发出的文件原地改 [N01]。

## 4 MTR nuPlan 链长（会话「MTR nuPlan 执行会话」与 cl858 审查会话各一份）[N01]

| 项 | 原件 | 结果 |
|---|---|---|
| 报告摘要与回执 | 链长报告 [C16]；另一份 [C17] | 一致 [N01] |
| 每颗前向卡时 | 我用 Claude Science 重算 | 2.168、27.469、66.232 小时，合 E1 29.64、E2 68.40，同报告 [N01] |
| 甲案只用 GPU1 的接标签区间 | 同上，独立重算 | E1 为 12-25 12:53 至 12-30 05:47，E2 为 12-30 09:11 至 01-04 02:05；与报告相差数分钟 [N01] |
| 甲乙同时刻 | 报告第 0 节第 1 条的推理 | 成立：两案里 GPU1 空出来做评估的时刻相同 [N01] |
| 评估卡的现行条文 | AMEND 件第 21 行 [C18] | 三颗同一卡型、同一软件栈；条文留有另定共同评估卡型的口子 [N01] |

结论：改乙案的条件不成立，维持甲案 [N01]。吞吐实测没有跑属实，报告所用速度全部借自 CL722 微基准 [N01]。

## 5 Wayformer nuPlan 排程 [N01]

工作笔记 [C19]：第一轮策略未跑，31 槽适配在做；排程情景为 12-14 傍晚至 12-19 午后接标签，前提是有卡位，约 35 至 61 卡时。它不是放行，也不占卡 [N01]。

## 6 开发集执行会话（「CL253 prompt task」）[N01]

本轮没有交付文字。我看了它的任务目录：代码、部署包与第一阶段脚本在；开发集真值访问记录末条仍是第 83 条，文件修改时间为 12-08。cl1005_run.py（44 KB）我只读了文档串与真值相关的行，全文待交付时读 [C05][N01]。

## 7 没有读的 [N01]

- cl1005_run.py 全文、WAYFORMER 排程笔记所引的各原件、MTR 两份报告所引的 CL722 原件正文：均在本机，本轮没有打开；本件的结论不以它们的正文为据的部分已在上表逐项注明 [N01]。
- 服务器上的状态我不连，全部来自各线回执 [N01]。

```claims
C01 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6752_10.4.42.241\stdout.txt | 10df413d2cf1885500830d25c741687743787a0126a0f6d50600307832c46e4f
C02 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | 189 | contains "return fit(K, alpha).predict(X[idx]).reshape(-1, 30, 2)"
C03 | line | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md | 439 | contains "per-frame errors, residuals, signed-error series"
C04 | line | T5\cl997_heldout7b_approval_package\CRED_7B_ITEM08_LEDGER_RETENTION_BUDGET_FINAL_v2.md | 29 | contains "不留逐帧与末帧误差"
C05 | line | T5\cl1005_multi_object_autobot_dev\code\cl1005_run.py | 12 | contains "Nothing derived from truth leaves memory except aggregates, per-fold choices and per-window scalars."
C06 | line | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 43 | contains "这一次访问在私有根内写出逐窗真实误差数组"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\LEDGER_SNAPSHOT_20261211_1200.txt | 8535 | contains "私有根里的逐窗真实误差数组只用于本次多对象分析"
C08 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\seed08_prep_20261211\DIFF_WAYFORMER_WOMD_S08_VS_S07_20261211.md | 2bdadae90efca2362fcf09c05a08779d6bc0584dc700e6e7831d8242cd452e43
C09 | line | T5\cl992_wayformer_womd_training_package\s3_exec\seed08_prep_20261211\set\execute_s08_readcheck_142.sh | 14 | contains "run_end_record.json"
C10 | line | T5\cl992_wayformer_womd_training_package\s3_exec\seed08_prep_20261211\set\launch_s08_formal_142.sh | 51 | contains "assert start['manifest_sha256']=='42fe77736aea879734f6238023543867e37f73ed43fbd10b1a8f83eddfb9063a'"
C11 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\dot_cl992_t1_20261208\WALK_EVIDENCE_CL992_S06_R2.md | 2dba365050c2e5e2e3a648cb1409b81f668676aaa2c95c25bd808b783d50cb33
C12 | sha | T5\cl999_heldout_protected_build_prep\EVIDENCE_7B_SINGLE_LABEL_ACCESS_AND_MULTIOBJ_FIELDS_20261211.md | 13136af33eab9c2005087f5bbcc08b74c91e3bbf7e434b8988e1efd581b828b7
C13 | line | T5\cl250_womd_eval_ledger_forward\forward_cl250_s3.py | 62 | contains "def forward_batch(adapter, built, arrays, n):"
C14 | line | T5\cl997_heldout7b_approval_package\CRED_7B_ITEM08_LEDGER_RETENTION_BUDGET_FINAL_v2.md | 26 | contains "登记分析程序；本机只收登记汇总"
C15 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_registered.py | 169 | contains "r['top5_days'] = st.top_days(values, names)"
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\REPORT_MTR_NUPLAN_CHAIN_ESTIMATE_20261211.md | 80b1ef6b5f7163324021cd59122f6f0d5e07f9920cbaeda6132b633e8a601662
C17 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\MTR_NUPLAN07_7B_PREP_AND_CHAIN_20261211.md | 742c6ca107b82cd8256268fe9f8dfb93e283d925fa493bf2a2612f4f0feb3767
C18 | line | T5\cl858_handoff_wayformer_review_4\schedule_20261206\AMEND_CL824_CL829_NUPLAN_08_MIG.md | 21 | contains "若另定共同评估卡型由既有评估安排明确"
C19 | sha | T5\cl704_wayformer_line_roadmap\WAYFORMER_NUPLAN_SECOND_ROUND_PREP_AND_CAPACITY_20261211.md | dfbf9208d5bd435c2fa78e8994ea1d885942bcdadae7807f12371899ba579a7f
N01 | nocode | gate record of six deliveries; states what was checked against which original and what was not read
```
