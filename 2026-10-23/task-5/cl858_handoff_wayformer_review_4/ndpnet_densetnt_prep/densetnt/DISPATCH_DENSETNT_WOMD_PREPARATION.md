# DenseTNT on WOMD — source readback, native vector adapter and training entry

Tier 1 - An incorrect join, time origin or loss mask changes the training task. Rebuild the candidate from the named training records after resolving the discrepancy.
Action: run T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\womd_source_readback.py

Written 2026-12-02 20:34 (Taipei). Recipient is the DenseTNT preparation executor for the two-model WOMD handoff [C01]. Forwarding authorizes the server reads below, a bounded training-source sample on the PC, and local adapter and training-entry preparation. Keep server writes, data construction beyond the sample, GPU allocation, training launches and evaluation partitions outside this dispatch. Deliver independently of the NDPNet implementation. [N01]

## Source and common readback

The study asks whether object-list interventions also affect a model implemented outside UniTraj. Use the published M2I WOMD DenseTNT vector configuration at commit a0ac39245216c678cfd39dcbca6f121cc3d59da9, from scratch. The published M2I marginal example enables raster input. Describe this run as the M2I pure-vector DenseTNT variant with a study-specific WOMD adapter. [C02][C03]

At receipt, check this file against the adjacent PASS receipt, verify the bound inputs, and record concrete contradictions before acting. Follow the active v4 check discipline and v5 commit gate from the environment release. Attach the v4 discipline [C06] by reference including sections A–F. [C01][C06][C07]

1. DenseTNT owns a single shared source/host readback for both lines. Save timestamped evidence under this dispatch's sibling directory `executor/records` for NDPNet to consume immediately. Credit equivalent contemporaneous evidence from the other line if already available. Use each host's existing logged transport and start with nvidia-smi. Use the CL820 logged function with its PC record root pointed to the new records directory, and the CL131 wrapper with a dedicated local log path there. The 241 wrapper's return value after a connection is distinct from the remote return code in its metadata. [C08][C09][C10][N01]
2. On 241, read the raw checksum manifest, compare the selected names with the bound shard list, stat those exact train files, and verify the digest of the sample shard 00008 against the manifest. Read the small membership certificate and use its file paths and digests against the saved production receipt. The common physical identities are pairs of scenario ID and center track ID. There are 486,484 reference members and 507 additional MTR records outside the reference set. The three seed files specify reference input order. They do not establish the minibatch order of these new entries. [C04][C05][C11][C12][C13]
3. Read raw training Scenario records from shard 00008. Join their integer track IDs and normalized scenario IDs to this shard's references. Save one matched serialized Scenario on the PC with shard name, record index/offset, its SHA, joined center and raw SDC ID. A saved byte offset plus an identified record is acceptable when transfer is unavailable. Return that locator promptly for NDPNet. Limit the missing-label survey to this shard: count matched centers, unmatched IDs, current-valid centers, valid 60th endpoints, records with any missing intermediate label and records with zero valid future steps. Read training masks from the raw member tracks. The historical converter iterates Scenario messages and normalizes scenario IDs [C14]. Its raw format differs from the tf.Example features parsed by the upstream M2I reader [C15]. Historical reference preprocessing assigns zero to the final position of a future-validity view [C16]. An old H5 validity value cannot by itself establish the raw endpoint validity.
4. On 118, report GPU models/UUIDs, free and used memory and current compute, usable CPU memory, free space and access mode of the named storage candidates. Check the existing interpreter and installed distributions by metadata for torch, NumPy, Cython, protobuf, WOMD Scenario bindings, TensorFlow, Lightning, PyG, torch-cluster and torch-scatter. Distinguish observed package presence from a working binary/import. Report whether an existing read path can serve the raw records or whether a transfer/build is needed. On 241 also identify the usable existing Scenario-reader interpreter and space on the raw mount. Record co-resident work without changing it. An absent raw path or package is a reportable finding. Do not traverse other projects searching for it. [C17][N01]

### Shared readback invocation

Use the bound readback [C38] on stdin once per nominated host, with its host number as the positional argument. On 118, set the CL820 transport module's RECORDS to the new PC records directory and call its logged function first with nvidia-smi, then with python3 -I -S -B - 118 and the readback bytes as stdin. On 241, create a local request script beginning with nvidia-smi and an exit-on-error condition. Then use /mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2/bin/python if executable, falling back to python3, with -I -B - 241, CUDA hidden and the same readback bytes in a quoted stdin here-document. Set a wrapper timeout for one 425 MB sample shard plus the member files. Save stdout, stderr and remote exit on the PC. The 118 snapshot measures package metadata; the 241 readback obtains raw validity and a matched physical locator when the Scenario decoder is available. [C08][C09][C10][C12][C38][N01]

## Candidate experiment for preparation

These values are reviewer proposals for consultation. Source discovery, the physical member join, a bounded training sample and the independent vector adapter interface can proceed. Keep horizon, roster, membership policy, optimizer budget and batching configurable or provisional until the owner resolves the common design. Do not implement a changed loss or start a full build on the strength of this table. [C01][N01]

| Quantity | Candidate and consequence |
|---|---|
| Training identity and time | Use one target and one loss contribution per common physical training record, from the three recorded seed lists for 20261006, 20261007 and 20261008. Use each member's center even when it differs from SDC. Use SDC for eventual evaluation. The shared raw training anchor is index 20. Pass raw indices 10–20 as eleven observed frames and 21–80 as sixty future frames at 10 Hz. The shorter history retains the native vector's ten motion segments. At this anchor a 91-frame Scenario cannot supply eighty real future frames. Side-by-side comparisons use the common first 30 predicted steps. [C04][C05][C18][C19] |
| Neighbours and intervention | Put the center at slot zero. Among other tracks valid at raw frame 20, retain up to 31 by squared planar distance to the center, ties by numeric physical track ID. Use the same rule in training and evaluation. Keep the remaining ranking for replacement. For deletion, remove the designated polyline and compact without refilling. For an explicit replacement, insert the prescribed outside ID in the designated slot. Keep center, time, map and other identities fixed. These two lines share a capacity and eligibility rule. Historical lists can include anchor-invalid actors after valid actors, so the choice can change membership even at the same K. [C20][C21][N01] |
| Representation | Convert raw Scenario tracks and map elements into the M2I actor and road-vector inputs. Preserve local-frame convention, map geometry, directions, feature types, actor IDs, validity and remapped road IDs; document sampling, grouping and any truncation needed to construct the Example-style fields. Feed the native dense goal grid and model. Never infer the native map from MTR H5. Before independently claiming the data pipeline, disclose any ScenarioNet or UniTraj transformation actually reused. [C01][C15][C22][C23][N01] |
| Training objective | Prefer retaining the full member index and using genuine observed labels. Native goal classification requires a valid final target and uses its nearest grid goal. Upstream zeros invalid target positions before a full-trajectory Smooth L1 loss, including intermediate positions. If raw steps are missing, return affected counts before finalizing the loss. Recommend computing regression on valid positions, preserving unit per-record weight for records with regression support, and computing endpoint supervision on valid 6-second endpoints. Explain how the goal-conditioned regression is defined when the endpoint is missing and whether such a record supplies a training gradient at all. No invented endpoint, silent substitution of an earlier endpoint, or silent member deletion. If ground-truth goal conditioning makes the proposal infeasible in its original form, give the affected denominator and the least invasive explicit alternative. [C24][C25][C26][C27][N01] |
| Budget and checkpoint | Propose 30 complete epochs per seed, fixed final epoch 30; seed the process that actually initializes the model and consumes the ordered members. Recommend Adam at 0.001, multiplying by 0.3 after each five complete epochs, hidden size 128. Use the vector config's goal and lane options. Propose eight simultaneously padded records per replica and 64 records per optimizer update via correctly weighted accumulation if necessary. Include the partial final update without dropping or duplicating members. Report the actual group size and effective batch separately. This preserves the paper's per-replica padding group in the proposed schedule while allowing one-card training. Checkpoint selection uses no evaluation score. [C02][C03][C28][C29][C30][C31][N01] |
| Evaluation grouping | Recommend one scene and one intervention per forward, for baseline and variants alike. The global mask slices the row dimension twice before softmax, so joint batching can change which padding a variant sees. Keep the model implementation intact. Take Top-1 by the largest native score after native six-goal selection (M2I's vehicle marginal inference reference uses speed-scaled NMS with base threshold 7.2). Preserve score scale. This batching choice remains a design proposal. [C03][C32][C33][C34][C35][C36] |

## Work and return

Prepare the smallest adapter and reader/entry configuration needed to call the chosen vector network through its normal model interface. Use a fresh PC working copy under `executor`, preserve upstream sources, and return the diff and exact inputs. Show how the input reader consumes the seed-specific member list through an epoch, handles a partial batch, and produces the final epoch checkpoint. Trace a train member from Scenario to its target polyline, frame origin, road features, grid label and model loss. Include the fixed 80-step helper in this trace: the upstream trajectory-type helper indexes history plus 80, so its use with shorter tensors needs disposition. Establish which future-derived training metadata, if any, the prediction path actually consumes. The eventual inference input must be constructible from permitted history and map fields. [C02][C15][C19][C24][C26][C37][N01]

Use the matched training example for one local CPU pass through preparation and the loss/model if the necessary runtime is available. For an unlabelled deletion pairing, compare the actual retained identities and forward separately. A bounded CPU backward on this training example counts as entry evidence. Supply a measured sample byte count and elapsed construction time, with the number of scenarios and centers. Extrapolate time-to-build from the corresponding stage and denominator, state transfer assumptions, and distinguish measured rates from extrapolations. Give steps per epoch from the actual eligible rows and effective batch. GPU step time, peak memory and time-to-training remain open until measured on the proposed device; if needed, return one specific short-run request with candidate config, spend and code identity. No broad test project or GPU run belongs to this preparation. [C01][N01]

Return one English delivery with shared readback, exact source and sample identities, representative eligibility evidence, implementation diff/config, estimate and open decisions. For each acceptance property give the constraint, the real output and one single-field violation the check would detect: wrong center/anchor; fabricated endpoint or omitted member; refilled deletion or changed map; a missing final partial batch; a duration quoted without a measured denominator. Use existing outputs for these properties where available. Record the acceptance-plan digest before its first use; attach scope and premise records under [C06]. Resolve ordinary engineering issues within these bounds. Stop after delivery. [N01]

```access
READ | pc | T5\cl858_handoff_wayformer_review_4\handoff_ndpnet_densetnt
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt
READ | pc | T5\cl649_three_model_tech_survey\repos\M2I
READ | pc | T5\cl654_cl649_report_gate\GATE_CL649_REPORT_r2.md
READ | pc | T5\cl635_skills_release_active
READ | pc | T5\cl202_womd_train_shards\TRAIN_SHARDS_v1.txt
READ | pc | T5\cl206_womd_train_pilot\REPORT_CL206.md
READ | pc | T5\cl211_womd_train_repilot\config_pilot.py
READ | pc | T5\cl211_womd_train_repilot\full_code\convert_training_pilot.py
READ | pc | T5\cl208_womd_train_full_data\source_readback\base_dataset.py
READ | pc | T5\cl250_womd_eval_ledger_forward\window_candidates_cl250.py
READ | pc | T5\cl829_mtr_formal_training_entry\exec\DELIVERY_CL829_WOMD_PHYSICAL_MEMBERSHIP.md
READ | pc | T5\cl829_mtr_formal_training_entry\exec\build_membership.py
READ | pc | T5\cl829_mtr_formal_training_entry\exec\records\cpu_recovery_241_womd_membership_full_v1_verify.txt
READ | pc | T5\cl776_server118_survey\exec\records\known_hosts_118_ed25519
READ | pc | T5\cl820_labdrive_loader\exec\transport.py
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
READ | pc | /home/thsxw/cl131/
NOWRITE | pc | /home/thsxw/cl131/ # ssh_log.py lines 12 and 38 are text checks on incoming commands
READ | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
NOWRITE | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/ # ssh_log.py lines 12 and 38
READ | pc | /home/thsxw/cl464/venv310/bin/python
NOWRITE | pc | /home/thsxw/cl464/venv310/bin/python # transport.py line 116 belongs to the unused 142 CLI branch
RUN | pc | T5\cl820_labdrive_loader\exec\transport.py
RUN | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor
READ | 241 | /mnt/evo/thsxw/womd_train/raw/training
READ | 241 | /home/thsxw/mtr_formal_241/membership_v1
READ | 241 | /mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2
RUN | 118 | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\womd_source_readback.py
RUN | 241 | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\womd_source_readback.py
READ | 118 | /proc/meminfo
READ | 118 | /proc/self/mountinfo
READ | 118 | /home/thsxw/labdrive_home
READ | 118 | /home/thsxw/cl820/cl823/venv
READ | 118 | /home/thsxw
```

On 118, the home and mount roots above permit stat, free-space and access-mode reads, plus installed-package metadata under the named venv. They do not authorize enumerating home or lab-drive contents. Transports use their existing SSH configuration and credentials through SSH. A failed connection returns the actual diagnostic, while independent PC drafting can continue within the scope of v4. Host reads use normal system tools and the two named environments, without installs or remote writes. [C06][C08][C09][N01]

The three PC transport path literals marked NOWRITE are references inside unused CLI logic and command-text checks. They grant no remote access. [C08][C09][N01]

SUPERSEDED-OK ssh_log.py The sibling cl447_s15 wrapper belongs to another experiment. This dispatch uses the original 241 transport bound to this model handoff's source readback.

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\handoff_ndpnet_densetnt\HANDOFF_NDPNET_DENSETNT_WOMD.md | 088bce79ef151f133e73a28b7eb14c8b525fd76cccd53e013d65e5d16d6d8f94
C02 | sha | T5\cl649_three_model_tech_survey\repos\M2I\configs\densetnt.yaml | b441206f7d45ec9c4158bd74f349c678b64a4ee8660c29f3809cbade8b53737d
C03 | sha | T5\cl654_cl649_report_gate\GATE_CL649_REPORT_r2.md | 2d620b63691068a2699fbb2d56dc51cdaaecff3f55cd5ca961793c46ef1b215d
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\DELIVERY_CL829_WOMD_PHYSICAL_MEMBERSHIP.md | 56d268e92a1aa18adf10ed1bd5ba7ab9d8d63f6785392ece5b2ad76a749c6b37
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cpu_recovery_241_womd_membership_full_v1_verify.txt | 05534692d9b32573959ea6e7b0b53242b810c0f762d1b2801f4f65823dd3484a
C06 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C07 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
C08 | exec | T5\cl820_labdrive_loader\exec\transport.py | 4edd621460af459f5a0dbcfcf5eb1165a157e349ba0de125947b57847c1ebab3
C09 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C10 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | 59 | contains "return 0"
C11 | sha | T5\cl202_womd_train_shards\TRAIN_SHARDS_v1.txt | 1965287ebc2bd2bc05165b6cf4f150ea69f9372d00c82681a53a9c1363e169b4
C12 | sha | T5\cl206_womd_train_pilot\REPORT_CL206.md | c62145d2e33775acae87cfa26a855638f627cea23fc8a4ea0862b170368d56a7
C13 | line | T5\cl829_mtr_formal_training_entry\exec\build_membership.py | 40 | contains "id_field(group['scenario_id']), id_field(group['center_objects_id'])"
C14 | line | T5\cl211_womd_train_repilot\full_code\convert_training_pilot.py | 47 | contains "sid=scenario.scenario_id.split"
C15 | line | T5\cl649_three_model_tech_survey\repos\M2I\src\waymo_tutorial.py | 143 | contains "tf.io.parse_single_example"
C16 | line | T5\cl208_womd_train_full_data\source_readback\base_dataset.py | 1018 | contains "future_mask[-1]=0"
C17 | server | Current source availability, host, storage, dependencies and utilization | executor verifies in step 1
C18 | line | T5\cl211_womd_train_repilot\config_pilot.py | 39 | contains "b['past_len']==21 and b['future_len']==60"
C19 | line | T5\cl649_three_model_tech_survey\repos\M2I\src\utils_cython.pyx | 412 | contains "int history_frame_num = 11"
C20 | line | T5\cl250_womd_eval_ledger_forward\window_candidates_cl250.py | 87 | contains "distance[~masks[:,-1]]=1e10"
C21 | line | T5\cl649_three_model_tech_survey\repos\M2I\src\utils_cython.pyx | 448 | contains "for i in range(agent_num)"
C22 | line | T5\cl649_three_model_tech_survey\repos\M2I\src\utils_cython.pyx | 93 | contains "decoded_example['roadgraph_samples/xyz']"
C23 | line | T5\cl649_three_model_tech_survey\repos\M2I\src\utils_cython.pyx | 185 | contains "goals_2D_len = 0"
C24 | line | T5\cl649_three_model_tech_survey\repos\M2I\src\dataset_waymo.py | 724 | contains "np.argmin(utils.get_dis(goals_2D, labels[final_idx]))"
C25 | line | T5\cl649_three_model_tech_survey\repos\M2I\src\dataset_waymo.py | 567 | contains "gt_future_is_valid[0, history_frame_num:"
C26 | line | T5\cl649_three_model_tech_survey\repos\M2I\src\modeling\decoder.py | 191 | contains "assert labels_is_valid[i][final_idx]"
C27 | line | T5\cl649_three_model_tech_survey\repos\M2I\src\modeling\decoder.py | 167 | contains "F.smooth_l1_loss(predict_traj, torch.tensor(gt_points"
C28 | line | T5\cl649_three_model_tech_survey\repos\M2I\src\run.py | 416 | contains "torch.optim.Adam(model.parameters(), lr=args.learning_rate)"
C29 | line | T5\cl649_three_model_tech_survey\repos\M2I\src\run.py | 52 | contains "p['lr'] *= args.weight_decay"
C30 | line | T5\cl649_three_model_tech_survey\repos\M2I\src\utils.py | 76 | contains "default=30.0"
C31 | line | T5\cl649_three_model_tech_survey\repos\M2I\src\run.py | 373 | contains "format(i_epoch + 1)"
C32 | line | T5\cl649_three_model_tech_survey\repos\M2I\src\modeling\vectornet.py | 286 | contains "attention_mask[i][:length][:length].fill_(1)"
C33 | line | T5\cl649_three_model_tech_survey\repos\M2I\src\modeling\lib.py | 98 | contains "get_extended_attention_mask"
C34 | line | T5\cl649_three_model_tech_survey\repos\M2I\README.md | 86 | contains "--nms 7.2"
C35 | line | T5\cl649_three_model_tech_survey\repos\M2I\src\utils.py | 989 | contains "threshold = threshold * speed_scale_factor"
C36 | sha | T5\cl858_handoff_wayformer_review_4\handoff_ndpnet_densetnt\LEDGER_JOURNAL_EXCERPTS.md | 992b4609437ce7c201ab3dbbf5824d590e95dcd71f2ea9b832886010bc0f605e
C37 | line | T5\cl649_three_model_tech_survey\repos\M2I\src\utils_cython.pyx | 656 | contains "i = history_frame_num + 80"
C38 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\womd_source_readback.py | 8b9963fb46f404ce52faed94359425168c25fd1f0eaf3718c07437686ea27047
N01 | nocode | Preparation authority, proposed decisions, example violations, requested evidence and boundaries.
```
