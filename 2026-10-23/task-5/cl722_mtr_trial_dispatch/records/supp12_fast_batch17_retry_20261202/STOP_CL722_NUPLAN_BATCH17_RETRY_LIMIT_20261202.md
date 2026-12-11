# CL722 nuPlan 第 0017 批传输停点

Tier 2 - 复用有效分块需要保留本轮传输回执和失败原文。续跑入口继续核对两端互斥锁、任务身份和训练正常终态。
Action: none

142 已验收 **16/20 批**。第 0017 批在同一偏移 6308233216 经三次自动重试后退出。最后一次发送端退出码为 124，接收端得到短流。**47 个有效分块、6,308,233,216 字节**保留在 142。第 0017 批整文件验收待完成。[C01][C02][C03][C04]

14:22 两端查询均成功，分别用时约 39 秒和 37 秒。142 没有 r4 接收者，243 没有第 0017 批的旧发送者。新一轮的数据通路待验证。[C04][C05][C06][C07]

完全相同的 r4 启动器、绑定源码、恢复清单和原部署回执已备妥。从第 0017 批续跑时会核验已完成批次并复用已有回执。启动新一轮有限重试待负责人裁示。[C01][C04][C08]

- [C01 SUPPLEMENT_12_CL722_R3_RELEASE.md](<D:/Codex/2026-10-23/task-5/cl858_handoff_wayformer_review_4/gate_cl722_s11/SUPPLEMENT_12_CL722_R3_RELEASE.md>)
- [C02 relay_resume_r4_events.jsonl](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp12_fast_reconnect_20261202/relay_resume_r4_events.jsonl>)
- [C03 nuplan_r4.stderr.txt](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp12_fast_reconnect_20261202/nuplan_r4.stderr.txt>)
- [C04 142_batch17_range_recheck_stdout.txt](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp12_fast_20261202/142_batch17_range_recheck_stdout.txt>)
- [C05 243_batch17_range_recheck_stdout.txt](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp12_fast_20261202/243_batch17_range_recheck_stdout.txt>)
- [C06 142_batch17_range_recheck_meta.json](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp12_fast_20261202/142_batch17_range_recheck_meta.json>)
- [C07 243_batch17_range_recheck_meta.json](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp12_fast_20261202/243_batch17_range_recheck_meta.json>)
- [C08 launch_relay_r4.ps1](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp12_fast_batch17_retry_20261202/launch_relay_r4.ps1>)

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl722_s11\SUPPLEMENT_12_CL722_R3_RELEASE.md | 8be987fec36cc2ad3b4d52a6311a07cfaa810126e4a8aa7c38e0da09c7200994
C02 | sha | T5\cl722_mtr_trial_dispatch\records\supp12_fast_reconnect_20261202\relay_resume_r4_events.jsonl | e38459dcf296ae46ae6d2d035020224f7d316ab170699d1aef3907e62b10581b
C03 | sha | T5\cl722_mtr_trial_dispatch\records\supp12_fast_reconnect_20261202\nuplan_r4.stderr.txt | 6efc21389b58cb48162ffbf6cf433e78053471b5d910fb8b9b641cb4fc17be44
C04 | sha | T5\cl722_mtr_trial_dispatch\records\supp12_fast_20261202\142_batch17_range_recheck_stdout.txt | afd25c41222e407448690c7c650d8d07e6216a941518334b81f4c8a3e2bc1610
C05 | sha | T5\cl722_mtr_trial_dispatch\records\supp12_fast_20261202\243_batch17_range_recheck_stdout.txt | 3f7ca03e97c2d72efba402d8a42168df6a0e622706884859622fdb3d0c587566
C06 | sha | T5\cl722_mtr_trial_dispatch\records\supp12_fast_20261202\142_batch17_range_recheck_meta.json | 3d2a2b3d71a1991f9186ab116b1cd387270b8c858a422681c629df7687511c41
C07 | sha | T5\cl722_mtr_trial_dispatch\records\supp12_fast_20261202\243_batch17_range_recheck_meta.json | 4b24568cc96b55a9c3fc1db2e68499c59cd19ca359bcd5cb1a2b8dc0e28887a1
C08 | exec | T5\cl722_mtr_trial_dispatch\records\supp12_fast_batch17_retry_20261202\launch_relay_r4.ps1 | 820007bc67a56060176c11b1b6b3661c7879cbb25ad63125b134c80f373bb9d5
```
