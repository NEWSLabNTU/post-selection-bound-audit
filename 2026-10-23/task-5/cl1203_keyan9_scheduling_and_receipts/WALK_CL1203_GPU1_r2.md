# CL1203 | 142 GPU1 resource handoff
Tier 2 - A bad transition could give a false availability signal. Recover by reading the GPU again. No training or inference is submitted.
Action: none

科研（9） · 2026-12-14 20:23 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

1. The user reserved GPU0 for the lab. On GPU1, query the UUID and PID 778564. The verified production process is still present. The remote probe used the same state function [C02][C03][C04][N01].
2. The logged PC transport sends the fixed installer. It requires the host and account, rejects an existing directory or session, creates a private directory and verifies the script hash before tmux starts [C01][C02][C07].
3. In tmux the script logs its PID and digest, then checks every 30 seconds. A query failure leaves it waiting. A changed GPU identity ends the wait without a signal. A live predecessor or another compute process prevents the free signal [C02].
4. When free, write a timestamp and notify a local tmux channel. No job loader is installed. Free memory, training success and scientific approval are separate facts. A subsequent authorized launcher must check the current card again [C02][C05][C06][N01].
5. After detaching, reconnect to inspect the pane, process, first log entries and script digest. A missing record requires diagnosis before another attempt. The natural completion branch has not run [C01][C02][N01].

```claims
C01 | exec | T5\cl1203_keyan9_scheduling_and_receipts\arm142.sh | fb7da2f76edcbdf9199b314f1e0c95ba870e951d757c6253f00d569bedf740e6
C02 | exec | T5\cl1203_keyan9_scheduling_and_receipts\gpu1_wait.sh | c5e8de0a7eadb3658728bcc506af3ada81770f7bbb1dbb82f26e321486c6f3e4
C03 | output | T5\cl471_wayformer_training\remote\ssh142_log\2851_10.2.15.142\stdout.txt | regex PROBE WAIT_TRAIN$ | exactly 1
C04 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2850_10.2.15.142\stdout.txt | c291e9bb66584f41bd15b967688925485cff3c1c1ff11bd0c7e3e80cf9855858
C05 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 345 | contains "受保护构建与键／掩码核验、无标签前向与账本"
C06 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 347 | contains "批准人、时间及确切批准摘要集合"
C07 | exec | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordinator scope, reasoning, limits, instructions in this thread and resource estimates.
```
