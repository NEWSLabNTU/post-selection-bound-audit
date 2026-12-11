# UniTraj / AV2 preparation — stage report

Generated: 2026-10-16 (Asia/Shanghai)  
Server task root: `/mnt/disk1/thsxw/unitraj_av2_v1`

## Safety and current resource state

- Final pre-report audit: `2026-10-16T19:45:26+08:00`.
- RTX 5090 was occupied by another user, `teacup1117`, PID `3748280`, using 7870 MiB with 82% utilization. That process was not touched.
- Host load average was 1.80 / 3.14 / 3.48; CPU was 94% idle on the second `vmstat` sample.
- `/mnt/disk1`: 15 TiB total, 3.8 TiB used, 11 TiB available (27%).
- No GPU smoke test, CUDA extension build, dataset conversion, dataset download, training, protected-resource authentication, or database access was performed.
- No `sudo`, NVIDIA driver, or system CUDA changes were made. No process belonging to another user was killed, paused, attached to, or modified.

## S2a — confirmed facts

- Miniforge is under the task root; isolated environment: `unitraj_cu128`, Python 3.10.22.
- PyTorch: `2.11.0+cu128`; `torch.version.cuda == 12.8`.
- Offline build metadata reports `sm_120` in `_cuda_getArchFlags()` and NVCC `compute_120,code=sm_120`.
- These checks did not call `torch.cuda.is_available()`, `torch.cuda.get_arch_list()`, device capability APIs, or otherwise probe the physical GPU.
- CPU imports passed for `torch`, UniTraj top-level package, ScenarioNet, and MetaDrive.
- `pip check`: no broken requirements.
- Official repositories recorded:
  - UniTraj: `https://github.com/vita-epfl/UniTraj.git` @ `dea7c7447bb5ea68d907ef7e6f50cbcad80e7476`
  - ScenarioNet: `https://github.com/metadriverse/ScenarioNet.git` @ `d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170`
  - MetaDrive: `https://github.com/metadriverse/metadrive.git` @ `fe54b03327b14bcfc17a9a04b60c8abbee4d7ab1`
  - CausalAgents: `https://github.com/google-research/causal-agents.git` @ `737b438211e44167fbc2eac1484e8a68da50e1be`

## S2a — unresolved and intentionally pending

- `unitraj.datasets` reaches model imports but stops at missing `natten`.
- MTR reports missing `knn_cuda` and `attention_cuda`. Those CUDA extensions were deliberately not compiled or tested while another user's GPU job was active.
- Installing/building `natten` may compile CUDA code, so it remains pending rather than risking a CUDA workload.
- S2 remains formally open until a real GPU smoke test and extension checks can be run when the RTX 5090 is free.

## Conversion dependency compatibility

- ScenarioNet declares Python `<3.12`; its Waymo extra specifies `waymo-open-dataset-tf-2-11-0` and TensorFlow 2.11.0. This is an older TensorFlow stack than the PyTorch 2.11/cu128 training stack.
- `nuplan-devkit` documentation targets/tested Python 3.9, while the training environment uses Python 3.10.
- Recommendation: keep three environments. Use `unitraj_cu128` for training, a Python 3.9 `convert_nuplan` environment, and a separately pinned `convert_womd` environment for Waymo/TensorFlow. No conversion environment was created and no conversion dependency was installed.

## AV2 read-only findings

Confirmed:

- Official Motion Forecasting documentation describes 250,000 scenarios, each 11 seconds long, with `scenario_id`, `timestamps_ns`, tracks, focal track, and city.
- Official public source is the anonymous S3 prefix `s3://argoverse/datasets/av2/motion-forecasting/`.
- An unsigned, metadata-only `ListObjectsV2` traversal of that prefix on 2026-10-16 produced:

  | Split | All files | Parquet files | Total bytes |
  |---|---:|---:|---:|
  | train | 399,816 | 199,908 | 50,464,592,446 |
  | val | 49,976 | 24,988 | 6,313,637,276 |
  | test | 49,968 | 24,984 | 4,395,911,870 |

  Combined: 499,760 files, including 249,880 parquet files, totaling 61,174,141,592 bytes. These are exact object-list results, not documentation estimates.
- The official API schema defines unique `scenario_id`; it does not expose a Motion Forecasting `log_id`.
- `slice_id` **does exist** in the official API schema as an optional internal-bookkeeping field. However, the approved val sample below does not contain a `slice_id` column.
- Approved sample: `val/00010486-9a07-48ae-b493-cf4545855937/scenario_00010486-9a07-48ae-b493-cf4545855937.parquet`, 158,651 bytes. Its SHA256 exactly matched the user-provided value `adffa33264b509a781a0e18dc795fd78e1076feab5a085b4e2f3eb1d219f5c0f` before it was opened.
- Sample columns: `observed`, `track_id`, `object_type`, `object_category`, `timestep`, `position_x`, `position_y`, `heading`, `velocity_x`, `velocity_y`, `scenario_id`, `start_timestamp`, `end_timestamp`, `num_timestamps`, `focal_track_id`, `city`.
- The sample's `start_timestamp` is `3.15977348259577e+17` and `end_timestamp` is `3.15977359159577e+17`, each stored as a `double` and repeated as a single unique value. Their integer representations are `315977348259577024` and `315977359159577024`; both are 18-digit magnitude and differ by 10,900,000,000 (10.9 seconds if interpreted as nanoseconds). The sample establishes values and scale but not their epoch/reference origin.
- The official loader reconstructs `timestamps_ns` by evenly interpolating these start/end values for `num_timestamps`.
- Data/docs license: CC BY-NC-SA 4.0; API code: MIT.

Still unresolved:

- Whether other released Motion Forecasting parquet files ever contain/populate `slice_id`; one approved val file cannot establish universal absence.
- Timestamp epoch/reference origin.
- A stable mapping from Motion Forecasting `scenario_id` to an original log-level ID.

## Full nuPlan read-only findings

- Official public descriptions report roughly 1,200–1,300+ hours, four cities, and 15,000+ logs depending on release/page wording.
- Official setup documentation states that archive access requires registration/account agreement and documents `nuplan-v1.1` mini/trainval organization plus map packages.
- Exact train/validation/test database counts and archive sizes, and exact map package sizes, were not reliably available in the public pages reviewed: **需用户登录后核实**.
- No authentication was attempted, no database was opened, and no SQL was run.
- Inventory was limited to the task root and conventional public shared-data paths; no nuPlan dataset was found. Other users' homes/private directories were not traversed.

## WOMD and CausalAgents read-only findings

- Official WOMD documentation describes 103,354 original 20-second segments at 10 Hz, split 70/15/15, then broken into 9-second scenarios/windows.
- Scenario-format exact per-split downloadable sizes/counts were not confirmed from the reviewed unauthenticated public pages: **需用户登录后核实**.
- Official WOMD scenario schema has a unique `scenario_id`; `timestamps_seconds` starts at zero. The TFExample form exposes `scenario/id` and state timestamps in microseconds.
- CausalAgents labels require Google sign-in and Waymo license acceptance; no protected listing/download was attempted.
- Public CausalAgents labels are TFRecords of `CausalLabels`, keyed by `scenario_id`; causal agent IDs correspond to WOMD track IDs. The released perturbations are based on the WOMD validation data and therefore form an additional-label subset/use case rather than a replacement for WOMD. Original WOMD data is required to use the labels meaningfully.
- Mapping classification to the original 20-second segment: **insufficient information**. The public repo directly keys labels to a WOMD scenario ID, but the reviewed public schema/repo does not expose a documented parent-20-second-segment identifier. No mapping was inferred from filename or naming similarity.

## Data-space status

| Dataset | Raw official size | ScenarioNet-converted size | UniTraj/cache size |
|---|---:|---:|---:|
| AV2 Motion Forecasting | 61,174,141,592 bytes across the anonymously listed train/val/test prefixes | 待转换实测 | 未知/待实测 |
| Full nuPlan | 需用户登录后核实 | 待转换实测 | 未知/待实测 |
| WOMD scenario format | 需用户登录后核实 | 待转换实测 | 未知/待实测 |

## Stop point

S2a non-GPU preparation and read-only research are complete to the safe limit. S2 remains open. Pending: `natten`, MTR CUDA extensions, physical GPU smoke test, and any sample-based AV2 field verification. No dataset conversion, full download, or training was started.
