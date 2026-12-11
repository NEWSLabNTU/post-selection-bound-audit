# nuPlan for NDPNet and DenseTNT: read-only survey of 118, 243 and 133, and adapter design

Tier 0 - Read-only readings and a design document; nothing starts, stops or writes on any server. The two ways to do harm are touching the running DenseTNT 20261006 ledger on 133 and opening protected nuPlan splits on 243; both are excluded below.
Action: read-only

Written 2026-12-06 15:12 by the NDPNet/DenseTNT coordination session under the skills release `T5\cl635_skills_release_active` [C01]. The owner approved the third WOMD seed and the K2/K4/K5 items at 14:39 with “同意，但是要加快进度” [C02]. For nuPlan the coordinator asked today for two things and nothing more: a read-only survey of hosts and scene fields, and an adapter design. No adapter code is run on a server, no build, no training and no GPU work is asked for here.

Apply research-core and the check discipline `T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md` [C26] from its line `---` to the end. Subagents are allowed; re-derive their conclusions with a saved script and record their tool calls.

## Step 1 (precondition, report together with the rest)

Report which of 118, 243 and 133 this session can reach read-only, and through which logging wrapper. Send through the line's original `ssh_log.py`; do not use the retired copy `ssh_log_cl447_s15.py`. For a host you cannot reach, skip its part, say so, and the owner routes that part to a session that can. Part B needs 243.

## Part A: one reading per host (118, 243, 133)

Take one reading per host; a retry after a connection failure is the same reading. Record the server clock and the PC clock for each.

1. Every GPU: index, UUID, name, MIG mode, memory total, used and free, utilisation. For each compute process: GPU UUID, PID, used memory, owning user, elapsed time and command name. Mark which processes belong to this project by command line.
2. Free bytes of every local and network filesystem mounted on the host, with its device and mount point.
3. 133: GPU and filesystem readings and nothing else. Do not list, read or open anything under the DenseTNT ledger's project root `/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203` [C29], and send no signal to its process (PID 631115 at launch) [C27]. The executor reported the ledger running since 14:58:52 on a card shared with another process, which held 26,206 MiB at 14:58 [C23].
4. 118: the two cards are RTX 4090 [C28]. At 11:27 the executor read GPU0 at 22,587 of 24,564 MiB and 91 % and GPU1 at 11,894 MiB and 55 % [C21][C22]. A fresh reading replaces these; do not read the training runs' directories.
5. For context, not in scope: 139 was read at 14:51 [C24]; its single RTX 5090 had 16,922 MiB free [C25].

## Part B: nuPlan scene fields on 243 (CPU, read-only)

The goal is to know, before any adapter is written, whether the ScenarioNet nuPlan scenes on 243 carry every field each model's native input reads, and which fields must be derived.

What each model reads from a WOMD Scenario today:
- NDPNet (native `waymo_dataset.py` in `T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\executor\native\datasets`): per lane the left and right boundaries with their feature identifiers and types [C07][C08], the speed limit [C14], entry and exit lanes [C10], left and right neighbours [C11]; per time step the traffic-signal lane states [C09]; crosswalk, speed-bump and driveway polygons; stop signs; per track position, heading, velocity, length, width, validity and type. Default lengths are 11 history and 80 future steps [C12][C13].
- DenseTNT (`scenario_to_m2i.py` in `T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal`): polylines of lanes, road lines and road edges with their type codes [C15], crosswalk and speed-bump polygons, stop-sign positions; per track centre, length, width, heading, velocity, validity and type [C17]; anchor 20 and horizon 60 [C16]. It does not use traffic lights [C18].
- A ledger record of the ScenarioNet 0.0.1 nuPlan converter says each lane carries a centreline, a polygon, entry/exit and left/right neighbour identifiers, that left boundaries appear as separate line features inside road blocks, and that there is no per-lane right boundary [C06]. Confirm or correct this from the scenes themselves.

Scope of the reading:
- Root on 243: `/mnt/disk1/thsxw/unitraj_av2_v1` [C03]. Scenes: the training batch `data/scenarionet/train-s02-batch-0001` [C04]. Training futures are training labels and may be opened.
- Do not open or list nuPlan development, held-out, confirmation or sealed scene sets, including `data/scenarionet/nuplan_train_dev_v2_full_v0_1` and any `dev` anchor set [C05]. The raw nuPlan databases are not needed.
- Choose the scenes by a deterministic rule recorded before the first read, enough to cover every map location present in batch 0001's summary.
- Print structure, never coordinates or trajectories: keys, dtypes, shapes, enum vocabularies, presence counts per field across the inspected scenes, sampling interval, frames per scene, and the full SHA-256 of each file opened.
- CPU at low priority, `python -I -B`, no files written on 243 (no cache, no temporary file) [N01]. The output comes back through the wrapper to the PC.
- Also read, from their configuration files, the history and future lengths and sampling rate used for nuPlan by the models already trained on it (AutoBot, Wayformer, MTR), so the design can say whether each scene has enough frames for NDPNet (11 + 80) and DenseTNT (21 + 60) and how that compares with the other models.

## Part C: adapter design (a document; no server execution)

For each model, a table from every field its native input reads to its ScenarioNet nuPlan source, marked present, renamed, derived (with the rule) or absent (with the consequence). In particular:
- NDPNet lane boundaries: the derivation rule for right boundaries and boundary types, and how it is checked without truth.
- Traffic signals for NDPNet: present or absent in the scenes, and what NDPNet's `traffic_signal` option would do in each case.
- Lane, road-line, road-edge and agent type vocabularies mapped to the Waymo enumerations each model's code uses.
- Time base: sampling rate, and how each model's native history and horizon fit the nuPlan windows used by the other three models.
- Training cohort: how the training samples would be chosen so they match the nuPlan training set of the other models, and how the count compares with 705,832 [C19]. The MTR line's nuPlan inputs exist on 243 for 20 of 20 batches [C20].
- Source: raw ScenarioNet scenes, or one of the converted forms already on 243 (AutoBot and Wayformer H5, MTR inputs). Name the one you choose and why each other one is worse for these two models.
- Disk: bytes per seed of each model's nuPlan input, derived from its WOMD input size and the nuPlan scene count, with the derivation.
- Effort: days of work and CPU hours for adapters, checks and a full build, labelled as estimates with their basis, and what remains untested.

Engineering choices are yours. Before the first read in Part B, record an acceptance plan for the inventory script (must-pass: the scenes chosen by the recorded rule are read; must-fail: a path outside the scope above is refused before it is opened) and its digest.

## Deliver to `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\nuplan_survey`

- The raw output of each host reading and of the field inventory, with both clocks.
- A table per host from Part A.
- The field table from Part B.
- `DESIGN_NUPLAN_ADAPTERS_NDPNET_DENSETNT.md` from Part C.
- The inventory script, its acceptance plan and plan digest, the wrapper log, and a scope record of agent tool calls if agents were used.
- A list of what you could not read and why.

Stop and report if any part would need a write on a server, a GPU, or a protected split.

```access
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep
READ | pc | T5\cl635_skills_release_active
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
READ | pc | T5\cl441_wayformer_host_survey
WRITE | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\nuplan_survey
READ | 243 | /mnt/disk1/thsxw/unitraj_av2_v1/data/scenarionet/train-s02-batch-0001
READ | 243 | /mnt/disk1/thsxw/unitraj_av2_v1/repos
READ | 243 | /mnt/disk1/thsxw/unitraj_av2_v1/env
READ | 243 | /mnt/disk1/thsxw/unitraj_av2_v1/code
```

```claims
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C02 | ruling | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\LEDGER_SNAPSHOT_20261206_1450.txt | 7091 | contains "同意，但是要加快进度"
C03 | line | T5\cl441_wayformer_host_survey\REPORT_CL441.md | 92 | contains "/mnt/disk1/thsxw/unitraj_av2_v1"
C04 | line | T5\cl441_wayformer_host_survey\REPORT_CL441.md | 103 | contains "data/scenarionet/train-s02-batch-0001"
C05 | line | T5\cl441_wayformer_host_survey\REPORT_CL441.md | 111 | contains "nuplan_train_dev_v2_full_v0_1"
C06 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\LEDGER_SNAPSHOT_20261206_1300.txt | 1822 | contains "没有按车道的右边界"
C07 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\executor\native\datasets\waymo_dataset.py | 413 | contains "for boundary in lane.left_boundaries"
C08 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\executor\native\datasets\waymo_dataset.py | 437 | contains "for boundary in lane.right_boundaries"
C09 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\executor\native\datasets\waymo_dataset.py | 804 | contains "scenario.dynamic_map_states"
C10 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\executor\native\datasets\waymo_dataset.py | 827 | contains "lane.entry_lanes"
C11 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\executor\native\datasets\waymo_dataset.py | 860 | contains "lane.right_neighbors"
C12 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\executor\native\datasets\waymo_dataset.py | 87 | contains "num_historical_steps: int = 11"
C13 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\executor\native\datasets\waymo_dataset.py | 88 | contains "num_future_steps: int = 80"
C14 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\executor\native\datasets\waymo_dataset.py | 410 | contains "lane.speed_limit_mph"
C15 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\scenario_to_m2i.py | 16 | contains "if kind in ("lane", "road_line", "road_edge"):"
C16 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\scenario_to_m2i.py | 56 | contains "anchor != 20 or horizon != 60"
C17 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\scenario_to_m2i.py | 63 | contains "state[i, j] = (value.center_x, value.center_y, value.length, value.width,"
C18 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\scenario_to_m2i.py | 43 | contains "does not encode traffic lights"
C19 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\LEDGER_SNAPSHOT_20261206_1300.txt | 2852 | contains "nuPlan 全量 705,832 笔"
C20 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\LEDGER_SNAPSHOT_20261206_1300.txt | 3863 | contains "nuPlan 243 已建 20/20 批"
C21 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\status_once_20261206.txt | 3 | contains "0, GPU-24d17003-cd42-7adc-fa80-2da689e6f151, 22587 MiB, 24564 MiB, 91 %"
C22 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\status_once_20261206.txt | 4 | contains "1, GPU-911e7491-9515-5b40-860a-2a3e24c60be8, 11894 MiB, 24564 MiB, 55 %"
C23 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\full_preflight.txt | 5 | contains "3643790, 26206 MiB"
C24 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\survey139.txt | 1 | contains "2026-12-06T14:51:34+08:00"
C25 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\survey139.txt | 4 | contains "32607 MiB, 16922 MiB, 15188 MiB"
C26 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C27 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\full_launch.txt | 1 | contains ""pid": 631115"
C28 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\status_once_20261206.txt | 15 | contains "NVIDIA GeForce RTX 4090"
C29 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\HANDOFF_NDPNET_DENSETNT_COORDINATION_2.md | 14 | contains "/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203"
N01 | nocode | Constraint on how the executor runs its own read-only inventory on 243; it asserts nothing about what any existing code does.
```
