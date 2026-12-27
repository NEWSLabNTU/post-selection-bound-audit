# CL1250 | MTR nuPlan 07 on 142, one CPU-only disk contention measurement [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-15 11:32 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

To CL829 MTR nuPlan. Use research-core and research-analysis. The owner permits one short synthetic measurement. This is a reversible scheduling diagnostic, with no change to either training configuration. Never start 08 [C01][C02][N01].

The same training paths occur in both configurations. In a 30.355 s snapshot sdc was 99.2% busy, 892 reads/s and 19.964 MiB/s on /tmp3. The 07 process tree read 19.963 MiB/s. The earlier training intervals did not overlap [C03][C04][C05][C06][C07][C08][C09][C10].

Run one before, during and after comparison against the running 07 on 142. Privately and exclusively create the directory below and one synthetic regular file, at most 1 GiB. CPU only. Count creation time against a hard upper limit of 300 seconds of additional disk pressure. Use bounded, paced random reads of that file only during the loaded interval, cap the added demand at the observed single-job rate [C02][C08][N01]. Prefer direct I/O if supported, with no cache flush or eviction. Keep the pre/post observation free of added reads. Measure actual load achieved and completed 07 microbatches per wall second, disk busy and read rate per interval. Record training file or epoch transitions where known, times and limits. Distinguish a probe from a real second training job [C02][C07][C08][C09][C10][N01].

Before activation verify identities on 142 per CL1220, including the script as actually sent and the target mount. Check 07 still active and progressing. Stop adding load promptly if it stalls, if the probe target already exists or is uncertain, or on resource conflict or error. Preserve the file, do not retry the load. Report an inconclusive comparison as such. Local preparation fixes within scope are delegated. No GPU job, changes to existing processes, cache manipulation, study data, model access, cleanup or changes outside the named scope. Only timing logs, administrative metadata and system counters for observations [C02][N01]. No additional tests. Use the existing logged SSH wrapper. Return gated report, actual scripts, aggregate readings, system receipts and their paths with digests. No external uploads by executor [C02][C11][C12][N01].

```access
READ | pc | T5\cl1250_mtr142_mig_io_readiness
READ | pc | T5\cl1220_multiobj_readiness_and_deployment
READ | pc | T5\cl471_wayformer_training\remote
READ | pc | T5\cl829_mtr_formal_training_entry\exec
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\cl1250_142_probe\*
WRITE | pc | T5\cl471_wayformer_training\remote\ssh142_log\*
READ | 142 | /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261007-a0001/runs/*/timing_rank0.jsonl
READ | 142 | /tmp3/thsxw_mtr_formal/cl1250_io_probe
WRITE | 142 | /tmp3/thsxw_mtr_formal/cl1250_io_probe
WRITE | 142 | /tmp3/thsxw_mtr_formal/cl1250_io_probe/*
```

```claims
C01 | sha | T5\cl1250_mtr142_mig_io_readiness\OWNER_CL1250_CARD_RETURNED.txt | 20a7c5aef3e832f2d0e13e08f9f7528171f8af33eea2ea10d833413dd368bb7a
C02 | sha | T5\cl1250_mtr142_mig_io_readiness\OWNER_CL1250_IO_SCOPE.md | 9bd5f07aa383401b9ec974a0d4832d26b4c301331e5cc92526ffde964c795d66
C03 | sha | T5\cl1250_mtr142_mig_io_readiness\inventory142.sh | 6b209b00f8a542286fb25be01e05416ddad9da12ffb7639e7991d29a11f7d786
C04 | sha | T5\cl1250_mtr142_mig_io_readiness\meter142.py.sh | b3e73bca42bee3e958a1c2c209ae33f4c60c57c8b3121ec5a922886fd7a2476a
C05 | sha | T5\cl1250_mtr142_mig_io_readiness\state142.sh | 71770dc359f6877031756c0803b3261373b05ef320df77c6d605c59e5bd1cee5
C06 | sha | T5\cl1250_mtr142_mig_io_readiness\timing142.sh | 717ea71fa89bf1bf4c847c72188533114756912721f1148d3c901b4171236a09
C07 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3030_10.2.15.142\stdout.txt | a7ba53259ed771eeb9c0fc525ade97f2dcc4ed13fe5821ec5aab61c08e44eed7
C08 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3031_10.2.15.142\stdout.txt | 0f1685a746e1b90f3080f158cf98273f693d03f70f7f74413f9ad0f8e5a307bf
C09 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3032_10.2.15.142\stdout.txt | 5fc6e033770b826ab020a6b933ea52109b31d4466b930972368d972b57b11faa
C10 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3033_10.2.15.142\stdout.txt | eedea5f0c72e91503260d78a3ef5fbbfddf2f810ead6e8f1d4ea4164591ffdb9
C11 | sha | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md | 0f2d1fdb01712ae412806b4e0efedcbd6278d978906e45a44a9f857f8fe0f426
C12 | sha | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
