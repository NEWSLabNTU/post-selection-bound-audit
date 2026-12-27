# CL1203 | 142 GPU1 resource wait
Tier 2 - A missed signal delays the handoff. Recover by checking GPU1 again. No model or compute reservation.
Action: launch T5\cl1203_keyan9_scheduling_and_receipts\arm142.sh

科研（9） · 2026-12-14 20:23 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

The coordinator may run this installer once through the recorded 142 wrapper after checking the release receipt [C01][C07][C08][C09]. The private tmux process observes GPU1 and its previous training PID, records a free event and exits [C02][C03][C04]. GPU0 stays with the lab [N01].

The only writes are this new directory, tmux state and the local transport records [C01][C02][C07]. On an existing slot or session, stop. Reconnect to verify the script digest, live PID and initial status. Never rerun the installer on an uncertain response [C01][C02][N01].

This leaves no process capable of opening protected data. Without the separate Wayformer approval, the single-host build, key and mask receipt and a bound forward entry, hold inference [C05][C06][N01]. The two first draft refusals concerned unbound skill hashes. The revised walk and evidence bind copies of both skills [C08][C09][C91][C92].

```access
READ | pc | T5\cl1203_keyan9_scheduling_and_receipts
READ | pc | T5\cl471_wayformer_training\remote
WRITE | pc | T5\cl471_wayformer_training\remote\ssh142_log\*
RUN | 142 | T5\cl1203_keyan9_scheduling_and_receipts\arm142.sh
RUN | 142 | T5\cl1203_keyan9_scheduling_and_receipts\gpu1_wait.sh
READ | 142 | /proc/778564
WRITE | 142 | /home/thsxw/cl1203_wf_gpu1
```

```claims
C01 | exec | T5\cl1203_keyan9_scheduling_and_receipts\arm142.sh | fb7da2f76edcbdf9199b314f1e0c95ba870e951d757c6253f00d569bedf740e6
C02 | exec | T5\cl1203_keyan9_scheduling_and_receipts\gpu1_wait.sh | c5e8de0a7eadb3658728bcc506af3ada81770f7bbb1dbb82f26e321486c6f3e4
C03 | output | T5\cl471_wayformer_training\remote\ssh142_log\2851_10.2.15.142\stdout.txt | regex PROBE WAIT_TRAIN$ | exactly 1
C04 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2850_10.2.15.142\stdout.txt | c291e9bb66584f41bd15b967688925485cff3c1c1ff11bd0c7e3e80cf9855858
C05 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 345 | contains "受保护构建与键／掩码核验、无标签前向与账本"
C06 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 347 | contains "批准人、时间及确切批准摘要集合"
C07 | exec | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
N01 | nocode | Coordinator scope, reasoning, limits, instructions in this thread and resource estimates.
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C08 | sha | T5\cl1203_keyan9_scheduling_and_receipts\WALK_CL1203_GPU1_r2.md | 6975ce6fd6e62ba7397aef4d6e2296a90e0a20e7bcd52b08bc7e495c86e8df5f
C09 | sha | T5\cl1203_keyan9_scheduling_and_receipts\EVIDENCE_CL1203_GPU1_r2.md | da8adfc646317b6f24f1d1474239e6a28f4c593df8f424eeebf4dd52879d1381
```
