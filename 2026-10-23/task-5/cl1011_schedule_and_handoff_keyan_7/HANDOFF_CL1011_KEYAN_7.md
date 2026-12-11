# 交接：统筹会话「科研（6）」交给「科研（7）」（2026-12-11）[N01]

Tier 1 - 判错的代价是新统筹按错的状态把关或排卡；恢复途径：每条都指回原件，台账 12-11 各条是时间线 [N01]。
Action: none
写于 2026-12-11 15:33，会话「科研（6）」，技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
新会话名：科研（7）。接手后先读台账 12-11 全部条目，再读本件与倒排表 [C01]，再开始把关 [N01]。

## 1 怎么开工

- 每轮先调用 research-core；交付走 delivery-gate-procedure，派发走 executor-dispatch-writing，上线前走 pre-launch-gate，读结果走 result-reading-discipline [N01]。
- 台账是 Google Doc 10Gp9ISPRjDkLHQgAeH4K-lFnHNSqGpf4rc4UEgaKFKU，末尾追加，写前先读钟 [N01]。
- 论文写作备忘是 Claude Doc Af3Saeu6RKAd7zqG6XbQJV，今天写到 8.25 的补段（CL259 的 E7）[N01]。
- 记忆文件 /areas/research-lines-status-1211.md 有负责人 12-11 的全部裁定 [N01]。
- 提交闸的用法见 cl958_reviewer_tools_v6 的 README；今天踩过的两处见台账 14:45 条 [N01]。
- 下一个空编号是 cl1012 [N01]。

## 2 各线现状与各自最近交付

| 线（会话） | 现状 | 最近交付 |
|---|---|---|
| MTR nuPlan 执行会话 | 等待程序已挂，06 训完后自动做 GPU1 吞吐实测；明早回读 | 清单 [C02]；我的把关见台账 14:41 条 [N01] |
| Wayformer WOMD 缓存构建执行 | 08 等待程序 r2 已挂；明早回读 | 清单 [C03]；把关记录 [C04] |
| Wayformer nuPlan（policy31） | 候选包冻结、未放行；等我的 WALK 与 EVIDENCE、241 GPU1、负责人放行 | 把关记录 [C05][C06] |
| CL253 prompt task（多对象开发集） | v3 试跑将完，随后冻结代码、记第 84 条、跑一次正式开发集运行 | 清单 [C07] |
| AutoBot WOMD读真值审查 | 多对象 WOMD 部分等开发集通过后的派发 | 清单 [C08] |
| 留出线7b | 解读件已接受；多对象留出集那次访问等派发 | 把关补记 [C09]；清单 [C10] |
| MTR WOMD 执行会话 | 08 在训；06、07 证书账本在 133、139 上跑 | 清单 [C11] |
| NDPNet/DenseTNT 执行会话 | 两颗 08 在训；首小时结果已取回未写交付 | 清单 [C12] |

## 3 我欠下、由科研（7）接着做的

1. 12-12 上午把关两份等待程序回读：06 终点核对、MTR 吞吐读数、08 读验与启动状态；MTR 会话的 08:07 定时在会话重启后会丢，没见回读就提醒它跑 read_waiter_cl1008.sh [N01]。
2. 用实测吞吐重算 MTR nuPlan 链，给负责人带编号的建议：评估是否改用 133、139、241 三张 5090；留出集是否放到 12/29 之后。三台还缺 nuPlan 评估入口、两个依赖包、开发集输入和最高精度确定性核对；登记里三颗同卡型一条要先读原文 [N01]。
3. Wayformer nuPlan 第一轮的 WALK 与 EVIDENCE：先读完 convert、assemble、两个 run_pipeline、core、score_store、wfledger 与 bound_launch_r3 全文，再写 [N01]。
4. 多对象在 WOMD 与留出集的两份派发（标签留在进程内存、逐帧误差与 r̂ 不写盘、组合前向由不接标签的子进程做），各带 WALK、EVIDENCE 和合成标签全链演练；开发集报告先把关 [N01]。
5. 12-13 21:00 的定时提醒挂在科研（6）会话里：提醒负责人让 MTR 会话读 MTR nuPlan 08 在 MIG 上的首轮速度。科研（7）自己记一条 [N01]。
6. 倒排表第 4 节三件待提的事 [C01]。
7. Wayformer WOMD 线问的三件事，我今天的答复见台账本条之后一条；其中 P5 是否读验证分片的未来帧，要它读代码给出文件与行号后再定 [N01]。

## 4 今天我犯的错（都属已有规则覆盖）

- 提议新对照前没查 CL259 已有的 E7 终点 [N01]。
- 转给 7b 的话里同时要求写位置句和不写位置句 [N01]。
- 回答负责人时写“只剩三颗没训完”，没有核对 [N01]。
- 备忘里一个时间是手写往后凑的，随即改正 [N01]。
- 多次在回复里列“未读”而照样下结论；负责人的规矩是先读完 [N01]。

## 5 仍未读的（接手后按需先读）

- Wayformer nuPlan：见第 3 节第 3 条所列，另有两版合成输入生成器、部署脚本、验收计划各版差异 [N01]。
- Wayformer WOMD 等待程序 r2 的演练与违反脚本、部署脚本 [N01]。
- MTR：两份 ssh 原始输出、评估卡探针输出、今天 #2602 探针原始输出（本机未找到）[N01]。
- 三份清单（AutoBot WOMD、多对象开发集、7b）只读了任务表与不确定处 [N01]。

```claims
C01 | sha | T5\cl1011_schedule_and_handoff_keyan_7\SCHEDULE_TO_1229_20261211.md | 05f5bf6976ab6d5581420e4e38cce96609fd1b077eadb9f87ec4f2326c00f1c7
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\server_todo_20261211\SERVER_TODO_BEFORE_1229_MTR_NUPLAN_20261211.md | 2df2e18f33678183f649af18400a703b6b6e7b64642b364a6eaa944fc831a3b8
C03 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\line_todo_20261211\TODO_SERVER_CL992_TO_1229.md | 101c8ce0309b367bc3bf789713245b9c4d816ef8b2add3e3fbfa5c230055c6b6
C04 | sha | T5\cl1008_gpu1_handover_20261212\GATE_CL1008_SIDE_B_R2_ARMED.md | beac98c8b275116c532e5ae9db4c821e5ef17d04ead401b45f78bf8fd5b24801
C05 | sha | T5\cl1010_gate_wf_nuplan_policy31_bundle_20261211\GATE_CL1010_WF_NUPLAN_POLICY31_BUNDLE.md | 43cd0d3788a577278bf114e135ceb61796e253e82a4b6bb279ceadb0821f16d2
C06 | sha | T5\cl1010_gate_wf_nuplan_policy31_bundle_20261211\GATE_CL1010_R2_SUPPLEMENT_CHECK.md | 0a57187b87107afbb08f8514e65b05f5a74f3de33ef82dc6f76a4e16b9ee5c3b
C07 | sha | T5\cl1005_multi_object_autobot_dev\SERVER_TODO_TO_20261229.md | 5cca8c52afbbee9c6ff84ae37414c29c7c8fc1ea28dac54248add5383bf616ba
C08 | sha | T5\cl893_autobot_rehearsal_result_review\SERVER_TODO_AUTOBOT_WOMD_TO_20261229.md | 885c4aee031542262a0c934858e66586e733941a124824f091d2ab559052725d
C09 | sha | T5\cl1009_gate_7b_reading_20261211\GATE_CL1009_R2_7B_READING_REBIND.md | 1af496fd36626e8a4f5e06e96f26d790f9098c2f47bfb106cebf2edb3f4527c2
C10 | sha | T5\cl999_heldout_protected_build_prep\SERVER_TODO_7B_LINE_BEFORE_1229_20261211.md | 26d43f0227f7490fc1ddd2b63a77411e50765a5f0188a46d5029101831341e9f
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\server_todo_womd_20261211\SERVER_TODO_BEFORE_1229_MTR_WOMD_20261211.md | 3d4e754f361e24ac24018ddfdfd173bb54e1cd61641a24621aad71c57b4c5d3e
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\SERVER_WORK_TO_1229_20261211.md | ce4c95e2d0eae0f8ec852ac109344eaf1d2402cfa4f03d9da36e1474126a9924
N01 | nocode | handoff note between coordinator sessions; states pointers, owed work and errors, no statement about code
```
