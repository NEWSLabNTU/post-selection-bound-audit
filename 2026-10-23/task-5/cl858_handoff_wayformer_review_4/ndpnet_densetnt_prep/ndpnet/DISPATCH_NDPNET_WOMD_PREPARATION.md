# NDPNet WOMD training-data and entry preparation

Tier 1 - If training membership or supervision changes silently, the comparison addresses a different population. The preparation can be corrected before building the full dataset.
Action: run T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\womd_training_scenes.py

Recipient — NDPNet preparation executor. Deliver to the coordinating chat. Release basis — research-core [C32], the active v4 discipline and v5 claims gate. Work on the PC in the executor directory below. DenseTNT's executor owns the shared readback of 241 training inputs and 118 capacity, mount and installed packages. Use its dated receipt when available. This dispatch authorizes local source adaptation and training-input preparation. The budget is one training-scene CPU example when a locally accessible training input and dependencies are available. Full construction, GPU work, formal training and evaluation data access require subsequent disposition. [C01][C02][C03][N01]

## Begin immediately

1. Verify this file against its adjacent PASS receipt with the bound handover digest tool. [C03] Report any contrary file or raw observation. Take the clean public implementation at Git commit 814544e98171f2bd1e27e63f99aa4ba6794f05ab as the source. Work on a local copy and apply the enclosed map interpolation patch. Supply a train-only, manifest-driven native reader that separates the input paths from its output and accepts an explicitly supplied training shard. The upstream constructor may reach split-wide deletion, and its download stub raises an error. Use its scenario parsing, map geometry, topology and traffic-signal encoding. Its six interpolation calls receive two endpoints. The enclosed repair samples that straight segment at the requested number of points. [C04][C05][C06][C07][C08][C09][N01]
2. Use the enclosed train-only reader for the physical join from the original training Scenario to the accepted pair of scenario ID and target track ID. Its iterator yields the unmodified Scenario plus original indices of reference targets and can be consumed directly by the graph builder. Its CLI reads the first matched scene. The member iteration within a scene follows native track order; consume the seed order files separately for training. [C33][C34] Track the actual SDC ID separately from the supervised target. Read the manifest format and existing seed-order receipts locally now. Preserve full scene actor IDs, histories, validity, map topology, boundaries and time-indexed signals until the model-specific window and roster have been decided. A single parsed scene can serve several target records. State which fields are read at model decision time and which are training supervision. Split-specific preparation must not construct upstream validation and test datasets as a side effect. [C10][C11][C12][C13][N01]
3. Request the dated common receipt from the sibling's executor output via the coordinating chat. It covers the 100 raw training Scenario shard names, the raw checksum file and sample decode, the physical member/order files, and actual 118 device resources, storage, interpreter and graph-package versions. Source leads are 241's WOMD raw/training directory and membership_v1, and 118's own labdrive_home mount. Measurements from other models cannot establish NDPNet throughput. Proceed locally with a source adapter and an explicit training configuration schema while the receipt is pending. Record the first missing dependency if a genuine training example cannot be processed. [C01][C10][C14][C15][C16][N01]
4. If the shared delivery includes a locally readable, provenance-bound training shard and member manifest in the named PC records directory, run the enclosed reader with those two paths on CPU, then use the first supplied matched scene to exercise the native reader and graph-map producer on CPU once. Report its actual shard and scenario, matched physical target IDs, actor/polygon/map-edge counts, signal span, output bytes and elapsed time. Streaming one already-authorized local training example into a fresh executor output is sufficient. If the shared delivery contains metadata alone, state that no local native graph timing is available, return the exact training-input route and missing decision or transfer, and deliver all independent local work. Any shape assumptions should remain explicitly parameterized. [C01][C10][N01]

## Existing decisions and open research choices

Carry forward WOMD first, self-training and the choice of the public model implementation. Retain the closed head/loss choice: output head disabled, pose and heading consistency enabled at 0.5 and 0.1. Disclose that the released no-head branch constructs heading from successive predicted positions, uses the previous-minus-current ground-truth heading increment, and compares the result with the first predicted positional scale. The observed checkpoint flags support this description of the configuration. Model performance and equivalence to the paper's formula remain unmeasured. [C01][C17][C18][C19][C20]

Training record identity and evaluation focus are different. The source set has 486,484 accepted physical training targets across 100 shards. The prior MTR representation contained 507 extra targets. The three reference order files correspond to seeds 20261006, 20261007 and 20261008. Treat their target IDs as training input provenance. Do not infer an ego-only training population from an eventual ego-focused evaluation. [C10][C11]

The native loader uses 11 history frames and 80 future frames. The existing study's frame convention puts the decision at raw frame 20 in a 91-frame record. That leaves 70 real future frames. Its 60-frame reference training window covers raw frames 21 through 80. At the published 11/80 setting, ranking supervision requires valid future observations at 3, 5 and 8 seconds; marking the last ten positions invalid would suppress classification for every target at the shared anchor. The matching routine separately selects horizon-relative indices and tolerances. Record the scientific consequences of adapting either point before setting the target window. [C14][C21][C22][C23][C24]

Leave K, neighbour eligibility and tie-breaks, history/anchor/horizon, per-target loss eligibility and normalization, classification horizons, effective batch and training schedule, and checkpoint choice open for the current consultations and owner review. Report source constraints now. Upstream trains on a union of target types, its two dynamic losses divide by the vehicle count, and its decoder constructs the query mask from the prediction mask. A change limited to zeroing context losses can change effective weights. A future evaluation query must be available from the designated target without its future validity. The source has a fixed random seed and a validation-ranked checkpoint callback. These are entry adaptation points. Do not install candidate settings as production defaults or build a corpus around them. [C25][C26][C27][C28][C29][C30][N01]

For the later intervention, separate dropping a named actor from bringing an explicit alternate into the list. The design must preserve the target, observation time and map; changing the node set requires consistent native graph indices. Preserve the raw decoder mode ranking and disclose the score convention. A decision about the comparison belongs in the common scientific record. [C01][C31][N01]

## Return

Provide the local adapter/diff and exact source/inputs, completed evidence, obstacles and the remaining steps to the first training run. For schedule estimates, separate conversion per scene, expansion per target, I/O, environment setup and training time. A one-scene timing supports a labeled preliminary conversion estimate when its denominator is known. The training estimate needs the selected effective batch and actual steps per second on the candidate card; report it as pending until those exist. Report how many scenes and targets were actually processed. [N01]

Acceptance properties: (1) native map geometry and topology come from the source Scenario, including boundaries and signal history; substituting flattened MTR polylines fails this property. (2) a target record binds to its exact physical ID in its own scenario; the same row count with another target fails. (3) preparation stays in its declared split and scope; the stock datamodule opening validation during fit fails. Credit existing evidence and keep one small example for an otherwise unmeasured behavior. Apply the existing v4 discipline [C02] including its step-0 receipt check, delivery premise list, recorded property plan and server readback limits. Do not add an independent test framework. [C01][C06][C10][C12][N01]

```access
READ | pc | T5\cl858_handoff_wayformer_review_4\handoff_ndpnet_densetnt
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records
READ | pc | T5\cl649_three_model_tech_survey\repos\NDPNet
READ | pc | T5\cl649_three_model_tech_survey\REPORT_CL649.md
READ | pc | T5\cl667_cl665_revisions_and_two_dispatches\DECISION_CL665_NDPNET_HEADING_LOSS_r3.md
READ | pc | T5\cl669_gate_three_deliveries\GATE_CL669_THREE_DELIVERIES_r2.md
READ | pc | T5\cl829_mtr_formal_training_entry\exec\DELIVERY_CL829_WOMD_PHYSICAL_MEMBERSHIP.md
READ | pc | T5\cl829_mtr_formal_training_entry\exec\build_membership.py
READ | pc | T5\cl829_mtr_formal_training_entry\exec\records\cpu_recovery_241_womd_membership_full_v1_verify.txt
READ | pc | T5\cl206_womd_train_pilot\REPORT_CL206.md
READ | pc | T5\cl815_labdrive_speed\exec\DELIVERY_CL815_LABDRIVE_SPEED_20261201.md
READ | pc | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md
CHECK | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\native_map_interpolation.patch
WRITE | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\executor
RUN | pc | T5\cl834_reviewer_dispatch_conflict_check\handover_digest.py
RUN | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\womd_training_scenes.py
```

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\handoff_ndpnet_densetnt\HANDOFF_NDPNET_DENSETNT_WOMD.md | 088bce79ef151f133e73a28b7eb14c8b525fd76cccd53e013d65e5d16d6d8f94
C02 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | exec | T5\cl834_reviewer_dispatch_conflict_check\handover_digest.py | 9fe66067028f862ef74b251e08f81895d5232be570889c91fec8f784235f6100
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\native_map_interpolation.patch | e1ee3b7e18051430da4a3e9e428583b17b12f6cc6ee64ee9d5a79c30227c802c
C05 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\datasets\waymo_dataset.py | 220 | contains "raise NotImplementedError"
C06 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\datasets\waymo_dataset.py | 937 | contains "shutil.rmtree(os.path.join(self.root, self.dir))"
C07 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\datasets\waymo_dataset.py | 950 | contains "os.remove(os.path.join(self.processed_dir, name))"
C08 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\datasets\waymo_dataset.py | 509 | contains "torch.from_numpy(interp_arc"
C09 | line | T5\cl649_three_model_tech_survey\REPORT_CL649.md | 249 | contains "814544e98171f2bd1e27e63f99aa4ba6794f05ab"
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\DELIVERY_CL829_WOMD_PHYSICAL_MEMBERSHIP.md | 56d268e92a1aa18adf10ed1bd5ba7ab9d8d63f6785392ece5b2ad76a749c6b37
C11 | line | T5\cl829_mtr_formal_training_entry\exec\build_membership.py | 40 | contains "identity = id_field(group['scenario_id']), id_field(group['center_objects_id'])"
C12 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\datamodules\waymo_datamodule.py | 71 | contains "WaymoDataset(self.root, 'val'"
C13 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\datasets\waymo_dataset.py | 798 | contains "enumerate(scenario.dynamic_map_states)"
C14 | sha | T5\cl206_womd_train_pilot\REPORT_CL206.md | c62145d2e33775acae87cfa26a855638f627cea23fc8a4ea0862b170368d56a7
C15 | sha | T5\cl815_labdrive_speed\exec\DELIVERY_CL815_LABDRIVE_SPEED_20261201.md | ef01168307da372011d617d1d3c6e89f14da2311b10e2e28127396445b80ce74
C16 | server | Shared 241 train-only inputs and candidate 118 storage, devices and software | executor verifies in step 1
C17 | sha | T5\cl667_cl665_revisions_and_two_dispatches\DECISION_CL665_NDPNET_HEADING_LOSS_r3.md | a2629a7f3835ed398025f92ff2674d6ffa908dfaa2d998adaf402de3dab10744
C18 | sha | T5\cl669_gate_three_deliveries\GATE_CL669_THREE_DELIVERIES_r2.md | daae739c0acbef0b15216f1a0b9fc84f975db8b52162ed7282ec5b7075a08758
C19 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\losses\motion_consistency_loss.py | 65 | contains "dt_theta = gt_head[:, :-1] - gt_head[:, 1:]"
C20 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\losses\motion_consistency_loss.py | 87 | contains "head_target = traj_refine_best[:, :loss_steps, output_dim + output_head]"
C21 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\datamodules\waymo_datamodule.py | 44 | contains "TargetBuilder(11, 80)"
C22 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\predictors\NDPNet.py | 195 | contains "[:, [40, 60, 90]].all(dim=-1)"
C23 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\metrics\utils.py | 98 | contains "num_steps * 3 // 8 - 1"
C24 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\metrics\utils.py | 96 | contains "thres = target.new_tensor"
C25 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\predictors\NDPNet.py | 189 | contains "data['agent']['target_mask']"
C26 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\losses\motion_consistency_loss.py | 49 | contains "vehicle_mask.sum().clamp_(min=1)"
C27 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\losses\motion_consistency_loss.py | 99 | contains "vehicle_mask.sum().clamp_(min=1)"
C28 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\modules\NDPNet_decoder.py | 208 | contains "mask_dst = data['agent']['predict_mask'].any("
C29 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\train.py | 28 | contains "pl.seed_everything(2023"
C30 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\train.py | 55 | contains "ModelCheckpoint(monitor='val_minFDE'"
C31 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\predictors\NDPNet.py | 393 | contains "pi_eval = torch.sigmoid(pi[eval_mask])"
C32 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_v2\research-core_read_snapshot.md | 4707a609a3fc1fe63df82a892e0b4533b7b2e82e5424aeb6893d99bca7be6d38
C33 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\womd_training_scenes.py | 0dc85a2dc72464a9d2f10474d91caa4753f4726a0a3229689fe6788adfea37bf
C34 | line | T5\cl211_womd_train_repilot\convert_training_pilot.py | 47 | contains "sid=scenario.scenario_id.split"
N01 | nocode | Scope of this reversible preparation, available evidence, future research dispositions and requested deliverable.
```
