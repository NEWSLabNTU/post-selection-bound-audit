# N0 noise entry: NDPNet answer, entry with CPU stand-in checks, first hour prepared

Tier 1 - if this is wrong we lose the N0 noise runs built on this entry (card-days on 133) and the hours used for the range decision; recovered by fixing the entry, then rerunning the stand-in and the first hour (no labels are read anywhere in this line).
Action: none
Inputs: the coordinator's message after the owner chose option A [C01][C02]. Code and records under `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\`. Writes on 133 are confined to the new folder `/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/n0_20261207/`. Downstream: the coordinator; then the owner's decision on the three larger δ, after the first hour [C02].

Written 2026-12-08 00:25 by the NDPNet/DenseTNT executor session for the coordinator.

## 1 Task 1: can the NDPNet perturbation go in after `native_scene`? Yes

Read-only [C03]. These files hold the same bytes as those on 133 [C07][C08][C09][C10].

- `get_agent_features` copies `center_x` and `center_y` of every state into the float32 `position` table [C11][C12]. Nothing else in that function is computed from them. Heading, velocity and sizes come from their own fields; `av_index` comes from the SDC index.
- `native_scene` builds the agent table, the map features and the history ranks once per window [C13][C14].
- `target_graph` copies the roster's rows of the first `steps` frames of `position` with `index_select` into a new graph [C15][C16]. Map tensors are shared, not copied, and nothing writes to them [C17]. With `training=False` no `TargetBuilder` runs [C94][C18].
- So the translation can go on the graph's `agent.position` rows of the perturbed objects, after `target_graph`.
  - It uses the frames where the raw `ObjectState.valid` is true. `valid_mask` is not used because `vector_repr` rewrites it [C19].
  - N2's window-wide offsets go into a cloned position table; the record itself is never changed.
- Per draw, no per-window work is redone. A draw runs `target_graph`, `Batch` and the model, the same per-action steps as the main ledger [C20].
- Done once per window: parse, `native_scene` (agent table, map features, ranks) and the pool asserts.
- The ranks come from unperturbed positions. They feed the pool assertion and nothing else, and rosters come from the window table, so ranks enter no forward.

## 2 Task 2: the N0 entry and its CPU stand-in

**Entry.** `n0_entry\n0_ledger.py` [C23].
- One draw or action per model call. Noise addendum 01 ties positive N1/N1b batching to the batch size in the formal ledger's header [C24], and the WOMD main ledger makes one call per action [C25].
- Arithmetic as addendum 01: source value to float64, add, write back in the source dtype [C26].
- Where the offset is applied:
  - DenseTNT: the Scenario's `center_x`/`center_y` (double), changed in place and restored after each forward.
  - NDPNet: the graph rows, as in section 1.
- Rows hold key, Top-1 index, xy30 (`<f8`, 6×30×2) and scores (`<f8`). Each arm writes its own SQLite file; `timing.jsonl` holds stage times per window and arm.

**Storage: xy30, not "move each share away when done".**
- A04 fixes xy30 as the ledger format and as the comparison scope of gate R [C27].
- Measured row size: 4,672.9 B, from the stand-in's SQLite files, whose layout matches a real run's [C28]. The main ledger stores 8,778 B per row [C33].
- Option A for one seed comes to 88.3 GB [C29][C34]. 133 had 124.3 GB free at 00:06 [C31][C32]. So one seed fits.
- All three seeds come to 264.8 GB [C30], which does not fit. Before a second seed's N0 runs on 133, the first seed's N0 files have to move off 133, or that seed runs elsewhere. The move then happens once per seed, not once per share.

**Stand-in.**
- Runs on the 133 CPU because the PC has neither protobuf nor the DenseTNT Cython build. Settings: nice 19, one thread, CUDA hidden, outputs under `n0_20261207/standin_02`. Started 23:58:09 on the 133 clock [C35].
- Windows: four, by a fixed rule written before the run (L = 0, the smallest positive L, the median L, the largest L), reproduced by script [C36]. The largest is L = 239 with 7,472 actions [C37].
- Each check uses the entry's own input builders, and each has a negative control that must fail.
- Checks [C38][C39][C49]:

| Check | What it tests | DenseTNT | NDPNet |
|---|---|---|---|
| P | zero amplitude: every N1/N1b draw input equals the S0 input; every N2 action input equals the unperturbed one | 24,511 inputs, 0 failures [C40] | same |
| T | all registered amplitudes: moved positions equal an independent float64 computation from raw values read beforehand; all other fields equal the unperturbed input | 81,386 inputs, 0 failures [C41] | same |
| U | every product and amplitude: objects and displacements recomputed by separate code from the registered stream | 64,736 draw lists, 0 failures [C42] | same |
| digest | window digest unchanged after every draw and at window end | 81,386 checks [C43] | same, plus 382 rows: graph position = float32 of the track's centre [C44] |
| K | marker predictor through the real loop, 7 arms; stored key set equals an independent enumeration; each row holds its own key's marker | 3 arms × 8,329 + 4 × 8,091 rows, 0 failures [C46][C47] | same |

- Negative controls: all 6 per model in P/T/U/digest failed as required, and both K controls failed for each model [C45][C48].
- Wall time: 700.3 s for the DenseTNT checks, 74.3 s for NDPNet [C38][C39].
- Check script and readback: `n0_checks_r2.py` [C50], `n0_marker_readback.py` [C51].
- Defect found and fixed. Check script r1 kept each reference input as bytes. On the largest window, after the first three had finished [C77], its RSS read 7,765,124 KiB, 7.95 GB, at 23:56:50 [C95][C53][C78]. I stopped my own two processes at 23:57 (nothing else was touched [C52]). r2 keeps per-field SHA-256 digests; its RSS read 620,384 KiB at 23:59:11 and 651,540 KiB at 00:04:16 [C96][C79][C97][C80]. The checks themselves did not change.
- Coverage: the input path of both models, every registered amplitude, and the key round trip.
- Not covered:
  - model forwards on the GPU, which the first hour covers for M/R0/V0 against the 06 ledger;
  - NDPNet on its own card and environment;
  - windows other than these four.
- CPU input cost per forward from the marker run:
  - DenseTNT: 1.479 ms (M), 1.490 ms (N1), 2.041 ms (N1b) [C54][C91][C75].
  - NDPNet: 0.078 ms (M) [C76].
  - The 07 ledger runs at 58.96 rows/s with its writer at 0.999 CPU cores [C56][C81]. So most of its time per row (1/58.96 s, 16.96 ms) is spent outside input building; the first hour measures where it goes.

## 3 Task 3: first hour, prepared and waiting on 133

- **Sample**, fixed before any forward by `first_hour\pick_first_hour_windows.py` [C57][C58][C59].
  - 95 windows, stratified by L.
  - Forwards: 58,756 for M, 58,756 for V0 and 53,723 for R0. At the 07 ledger's 22:22 rate that is 48.4 min, an estimate [C82].
- **Job** `first_hour_job_r2.sh` [C60], started at 00:06:06 on the 133 clock [C66][C67]. It sleeps until the 07 ledger's `exit_code.txt` appears [C83]; the end is estimated at 12-08 12:47 from the 22:22 reading [C55][C98]. It runs the forwards if all of the following hold, and otherwise writes `NOT_RUN` and stops [C84]:
  - that exit code is 0;
  - no `predict_ledger_133.py` runs under the thsxw account [C85];
  - the DenseTNT stand-in gate passes. `standin_gate.py` [C61] was tested on a pass case and three single-field violations [C65].
  - Its wait is capped at 12-09 12:00 [C66]. Basis: at half the 22:22 rate the 07 ledger would end at 12-09 03:12 [C86].
- **Run.**
  - 06 checkpoint on the 133 card, arms `main:0,N1:0,N2:0` rotating per window, one call per action [C87][C92][C93].
  - Its own process is limited to 2 h [C88].
  - Every 10 s it records GPU utilisation and memory, its own CPU ticks and RSS, load, and the top processes, co-tenants included [C89].
- **Then**, automatically, `compare_first_hour.py` [C62] against the 06 ledger, opened read-only:
  - R0 draws vs the 06 S0 row: within 1e-3 m on xy30 and the same Top-1;
  - V0 and M vs 06: bitwise;
  - one negative control each for R and V.
- **Hours.** `estimate_hours.py` [C63] applies a rule fixed now: L-stratified seconds per forward, per-window setup, and N1b from R0 plus the stand-in's extra N1b input time. It was tested on synthetic timing with known answers [C64]. It reports option A and option B per seed and for three seeds, with O and without O (the coordinator asked for hours with O [C06]).
- When the job has finished, I copy its files, run the estimator and send results and hours to the coordinator in one file. A PC-side watcher stops when the desktop app closes; the 133 job does not depend on the PC.

## 4 Open points for the coordinator

1. **Window index of the random stream.**
   - A04 numbers windows by sorting the 241 cache list by scenario_id [C68]. N0 sorts the window table on 133 instead [C69][C70].
   - Both hold 5,858 windows [C90][C71]. That they hold the same scenario_ids is not verified (the 241 list is not on the PC).
   - At zero amplitude a draw moves nothing, so the first hour's outputs do not depend on this.
   - I will check it read-only on 241 before the first positive-amplitude forward.
2. **Float32 grid at ε = 0.01 m.** Both models take float32 world coordinates, so the displacement that lands is rounded to the float32 grid. This is the models' input precision and is present in every ledger.
   - At the SDC position, the median window's grid is 0.00048828 m and the largest is 0.00390625 m, at 41.9 km from the origin [C71][C72].
   - In 1,833 of 5,858 windows the grid is at least 0.0009765625 m, 2^-10 m [C73]. At the largest grid, ε = 0.01 m is 2.56 grid steps [C74].
   - The landed offset can differ from the drawn one by up to one grid step in DenseTNT (both the moved and the original value are rounded) and half a step in NDPNet.
   - This bears mostly on the 0.01 m level. Whether that reading needs a note, or a per-window record of the landed displacement (the entry can store it at no forward cost), is for you to decide before the first positive forward.
3. **O in N2** stays open for contract r3 [C06]. The estimator reports both.
4. **NDPNet noise hours** need a forward on the card NDPNet's main ledger uses. This first hour runs DenseTNT, not NDPNet [C87]. NDPNet input building costs 0.078 ms per forward on the 133 CPU [C76], so its model call will set its hours.

```claims
C01 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\records\COORDINATOR_MSG_20261207_N0_RANGE_A.txt | 2 | contains "先做 A（δ 0.1 m 的 N1/N1b、ε 0.1 与 0.01 m 的 N2、零幅闸 R 与 V）"
C02 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\records\COORDINATOR_MSG_20261207_N0_RANGE_A.txt | 2 | contains "0.3/1.0/3.0 m 三条曲线等首小时实测之后、第一次正幅前向之前再定"
C03 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\records\COORDINATOR_MSG_20261207_N0_RANGE_A.txt | 4 | contains "（1）只读 NDPNet 的 womd_data"
C06 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\records\COORDINATOR_MSG_20261207_N0_RANGE_A.txt | 7 | contains "N2 是否含 O 留到合同 r3 再定，工时先按含 O 估"
C07 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\sources_sha133_01.txt | regex ^1ac2bf8f\S+  /mnt/p5plus/\S+/sources/ndpnet/formal/womd_data\.py$ | exactly 1
C08 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\sources_sha133_01.txt | regex ^09255ab4\S+  /mnt/p5plus/\S+/datasets/waymo_dataset\.py$ | exactly 1
C09 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\womd_data.py | 1ac2bf8fe2b2daf4ebdf6c8dd1d31c1f9453fc1bd82e4b007e6f6bd9bd854418
C10 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\executor\native\datasets\waymo_dataset.py | 09255ab448d0ed5aa29c3928b31c98292430277850dfac224122a101957fcc6d
C11 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\executor\native\datasets\waymo_dataset.py | 293 | contains "position[agent_idx, :num_states, 0] = torch.tensor([state.center_x"
C12 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\executor\native\datasets\waymo_dataset.py | 295 | contains "position[agent_idx, :num_states, 1] = torch.tensor([state.center_y"
C13 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\womd_data.py | 30 | contains "def native_scene(scene, features, member_ids):"
C14 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\womd_data.py | 46 | contains "agent = features.get_agent_features(proxy)"
C15 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\womd_data.py | 54 | contains "def target_graph(record, center_id, roster=None, training=True):"
C16 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\womd_data.py | 74 | contains "agent[name] = src[name][:, :steps].index_select(0, rows)"
C17 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\womd_data.py | 67 | contains "data[key].update(fields)"
C18 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\womd_data.py | 83 | contains "data = TargetBuilder(HISTORY, FUTURE)(data)"
C19 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\executor\native\datasets\waymo_dataset.py | 281 | contains "if self.vector_repr:"
C20 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py | 82 | contains "graph=Batch.from_data_list([target_graph(record,row['sdc_id'],roster,training=False)])"
C23 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger.py | dac5ce251557084fccfc90524eb5e4955852ea41f84622fe2303c285f1bc9a59
C24 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 28 | contains "批大小取该种子正式账本头里的 `batch_size`"
C25 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py | 106 | contains "result=model([item],torch.device(args.device))"
C26 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 32 | contains "源坐标先转成 float64，加上位移，再转回源数组的 dtype 写入"
C27 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 211 | contains "CL250 锁定的 xy30（前 30 帧的 x、y）"
C28 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\N0_NUMBERS_20261208.txt | regex ^stand-in sqlite bytes per row: .* ; pooled 4672\.9$ | exactly 1
C29 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\N0_NUMBERS_20261208.txt | regex ^option A per seed: 18887142 forwards x 4672\.9 B = 88\.3 GB$ | exactly 1
C30 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\N0_NUMBERS_20261208.txt | regex ^option A three seeds: 56661426 forwards x 4672\.9 B = 264\.8 GB$ | exactly 1
C31 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\N0_NUMBERS_20261208.txt | regex ^133 /mnt/p5plus free 124336840704 B = 124\.3 GB$ | exactly 1
C32 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\launch_first_hour_01.txt | regex ^/dev/nvme1n1p1 983349346304 848993697792 124336840704 | exactly 1
C33 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\N0_FORWARDS_20261207.txt | regex ^06 ledger bytes per row 8,778; rate 59\.03 fwd/s$ | exactly 1
C34 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\N0_FORWARDS_20261207.txt | regex ^TOTAL reading subset \+ gates: 18,887,142 forwards | exactly 1
C35 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\launch_standin_02.txt | regex ^LAUNCHED pid 302394 job \S+/standin_02 at 2026-12-07T23:58:09\+08:00$ | exactly 1
C36 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\PICK_STANDIN_20261208.txt | regex ^REPRODUCED standin_windows\.txt$ | exactly 1
C37 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\PICK_STANDIN_20261208.txt | regex ^c9584e07f386939f n 31 L 239 actions 7472 inputs built 118922$ | exactly 1
C38 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\N0_STANDIN_SUMMARY_20261208.txt | regex ^checks_dense result PASS windows 4 failures 0 seconds 700\.3$ | exactly 1
C39 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\N0_STANDIN_SUMMARY_20261208.txt | regex ^checks_ndp result PASS windows 4 failures 0 seconds 74\.3$ | exactly 1
C40 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\N0_STANDIN_SUMMARY_20261208.txt | regex ^checks_(dense\|ndp) count P_inputs 24511$ | exactly 2
C41 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\N0_STANDIN_SUMMARY_20261208.txt | regex ^checks_(dense\|ndp) count T_inputs 81386$ | exactly 2
C42 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\N0_STANDIN_SUMMARY_20261208.txt | regex ^checks_(dense\|ndp) count U_draws 64736$ | exactly 2
C43 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\N0_STANDIN_SUMMARY_20261208.txt | regex ^checks_(dense\|ndp) count digest_checks 81386$ | exactly 2
C44 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\N0_STANDIN_SUMMARY_20261208.txt | regex ^checks_ndp count premise_rows 382$ | exactly 1
C45 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\N0_STANDIN_SUMMARY_20261208.txt | regex ^checks_(dense\|ndp) negative \S+ fails as required$ | exactly 12
C46 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\N0_STANDIN_SUMMARY_20261208.txt | regex ^k_(dense\|ndp) result PASS failures 0$ | exactly 2
C47 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\N0_STANDIN_SUMMARY_20261208.txt | regex ^k_(dense\|ndp) arm \S+ rows (8329 expected 8329\|8091 expected 8091) failures 0$ | exactly 14
C48 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\N0_STANDIN_SUMMARY_20261208.txt | regex ^k_(dense\|ndp) negative (swap\|missing_key) fails as required$ | exactly 4
C49 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\N0_STANDIN_SUMMARY_20261208.txt | regex ^checks_(dense\|ndp) n0_sha256 dac5ce25\S+ checks_sha256 1f8459dd\S+$ | exactly 2
C50 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_checks_r2.py | 1f8459dd8d7854d6754d8e609861b3f556ccfe554c9fafcf5cd951e9dd1a5a39
C51 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_marker_readback.py | 91c954b9b791d0caf1721a340686cbeb45efcab0acf21b09f6392cf9d8f75262
C52 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\stop_standin_01.txt | regex ^NONE_LEFT$ | exactly 1
C53 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\status_standin_01_b.txt | regex ^ 301201 +19 +98\.2 +7765124 | exactly 1
C54 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\N0_STANDIN_SUMMARY_20261208.txt | regex ^k_dense cpu_marker arm main_0 forwards 8329 input_ms_per_forward 1\.479 | exactly 1
C55 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense07_concurrency\records\eta133_07_01.txt | 5 | contains "end estimate 2026-12-08T12:47+08:00"
C56 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense07_concurrency\records\eta133_07_01.txt | 4 | contains "rate 58.96 rows/s over 67.3 min"
C57 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\PICK_FIRST_HOUR_20261208.txt | regex ^sample windows 95 actions \(M and V0 forwards\) 58756 n\*L \(R0 forwards\) 53723 list sha256 6512bc47\S+$ | exactly 1
C58 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\PICK_FIRST_HOUR_20261208.txt | regex ^REPRODUCED first_hour_windows\.txt$ | exactly 1
C59 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour\first_hour_windows.txt | 6512bc4717bc34fa25a38a9e91ea5c90e8a2cea5ad39838fecfb4fca443b3ee7
C60 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour\first_hour_job_r2.sh | 24b068d2403d7aa038867a7e2399ecc51fd2b79a3a7789ce349b6b17afcb8208
C61 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour\standin_gate.py | a5a651c8b6221457a976ff4f377f7ca2f85e861a011e3db5b8b16dcdc7a751ed
C62 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour\compare_first_hour.py | 4adf5a9419c99f1d1ff226c9794b096c6573cb1d76907af6accd09e99d5c99be
C63 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour\estimate_hours.py | b0a5ebfba7711be1da338dfeca63d693e07e14ea88ce74e3b5eafffbe09bba64
C64 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\TEST_ESTIMATE_HOURS_20261208.txt | regex ^TEST PASS \{'run_a': True, 'run_b': False\}$ | exactly 1
C65 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\TEST_STANDIN_GATE_20261208.txt | regex ^TEST PASS$ | exactly 1
C66 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\launch_first_hour_01.txt | regex ^LAUNCHED pid 305378 job \S+/first_hour_01 cap 2026-12-09T12:00:00\+08:00 standin \S+/standin_02 at 2026-12-08T00:06:06\+08:00$ | exactly 1
C67 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\launch_first_hour_01.txt | regex ^(24b068d2\S+  \S+/code/first_hour_job_r2\.sh\|dac5ce25\S+  \S+/code/n0_ledger\.py\|a5a651c8\S+  \S+/code/standin_gate\.py)$ | exactly 3
C68 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 210 | contains "`cache/WINDOWS.jsonl`（`cde6c99c"
C69 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\final_evidence_r4\native\windows.jsonl | 7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90
C70 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\preflight_01.txt | regex ^7ebad77d\S+  \S+/native_v1/windows\.jsonl$ | exactly 1
C71 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\N0_NUMBERS_20261208.txt | regex ^windows 5858 sdc .coordinate. max 41924\.2 m median 5145\.3 m min 22\.0 m$ | exactly 1
C72 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\N0_NUMBERS_20261208.txt | regex ^float32 grid at the sdc coordinate: max 0\.00390625 m median 0\.00048828 m$ | exactly 1
C73 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\N0_NUMBERS_20261208.txt | regex ^windows with float32 grid >= 0\.0009765625 m .*: 1833$ | exactly 1
C74 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\N0_NUMBERS_20261208.txt | regex ^epsilon 0\.01 m over the largest grid: 2\.56 grid steps$ | exactly 1
C91 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\N0_STANDIN_SUMMARY_20261208.txt | regex ^k_dense cpu_marker arm N1_0 forwards 8091 input_ms_per_forward 1\.490 | exactly 1
C75 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\N0_STANDIN_SUMMARY_20261208.txt | regex ^k_dense cpu_marker arm N1b_0 forwards 8091 input_ms_per_forward 2\.041 | exactly 1
C76 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\N0_STANDIN_SUMMARY_20261208.txt | regex ^k_ndp cpu_marker arm main_0 forwards 8329 input_ms_per_forward 0\.078 | exactly 1
C77 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\status_standin_01_b.txt | regex ^WINDOW_DONE | exactly 3
C78 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\FIRST_HOUR_TIMES_20261208.txt | regex ^r1 rss KiB 7765124 = 7\.95 GB 7\.41 GiB$ | exactly 1
C79 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\status_standin_02_a.txt | regex ^ 302398 +19 +98\.2 +620384 .*n0_checks_r2\.py | exactly 1
C80 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\status_standin_02_e.txt | regex ^ 302398 +19 +99\.8 +651540 .*n0_checks_r2\.py | exactly 1
C81 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense07_concurrency\records\eta133_07_01.txt | 6 | contains "supervisor_live True cpu cores 0.999"
C82 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\FIRST_HOUR_TIMES_20261208.txt | regex ^first-hour forwards 171235 minutes at 58\.96/s 48\.4$ | exactly 1
C83 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour\first_hour_job_r2.sh | 15 | contains "$R7/exit_code.txt"
C84 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour\first_hour_job_r2.sh | 22 | contains "07 ledger exit $rc7"
C85 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour\first_hour_job_r2.sh | 27 | contains "if pgrep -u thsxw -f predict_ledger_133.py > /dev/null; then"
C86 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\FIRST_HOUR_TIMES_20261208.txt | regex ^rate 29\.48 end 2026-12-09T03:12\+08:00$ | exactly 1
C87 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour\first_hour_job_r2.sh | 51 | contains "--model densetnt --seed 20261006"
C92 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour\first_hour_job_r2.sh | 53 | contains "--arms main:0,N1:0,N2:0"
C93 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour\first_hour_job_r2.sh | 53 | contains "--rotate --device cuda:0"
C88 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour\first_hour_job_r2.sh | 50 | contains "timeout --signal=TERM 7200"
C89 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\first_hour\first_hour_job_r2.sh | 44 | contains "sleep 10"
C90 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 210 | contains "里的 5,858 个窗口，按 scenario_id 的 UTF-8 字节序升序"
C94 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\womd_data.py | 81 | contains "if training:"
C95 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\status_standin_01_b.txt | regex ^DATE 2026-12-07T23:56:50\+08:00$ | exactly 1
C96 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\status_standin_02_a.txt | regex ^DATE 2026-12-07T23:59:11\+08:00$ | exactly 1
C97 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\status_standin_02_e.txt | regex ^DATE 2026-12-08T00:04:16\+08:00$ | exactly 1
C98 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\outputs\FIRST_HOUR_TIMES_20261208.txt | regex ^rate 58\.96 end 2026-12-08T12:47\+08:00$ | exactly 1
```
