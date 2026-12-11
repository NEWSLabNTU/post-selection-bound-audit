# Anchor-centered 81-frame trial — completion report

Status: ScenarioNet engineering trial **complete**; downstream UniTraj preprocessing comparison **blocked before execution** by the existing environment dependency chain. This is not a Gate C result, a scientific protocol change, or permission to resume the stopped 710-recording conversion.

## Frozen selection

- Fixed inputs: the registered 15 pilot recordings / 134 shards only.
- Deterministic slots: one lexicographically selected old-C6 overlap and one metadata-only stress candidate per recording.
- Stable selection SHA-256: `750c3909ac7d435eea99418d4e13260921a8327a459ab355b6c6e4d633317bb2`.
- Selected: 30 (15 overlap, 15 stress). No selected recording was replaced after observing conversion results.
- Stress coverage: all 15 selected stress cases have `missing_goal_at_anchor` and `missing_goal_at_start`; 3 also have `edge_scene`. Twelve overlap cases have no stress label and 3 have `edge_scene`. The eligible pool contained no `empty_route_at_start` or `route_none_at_start` candidate in any of the 15 recordings, so those categories remain untested.

## Construction and result

Each candidate was built directly as a `NuPlanScenario` from its registered native start lidar token with `extraction_offset=0` and `subsample_ratio=0.5`. Duration was mechanically set to `(registered_end_us - registered_start_us + 1) / 1e6`, where the one-microsecond endpoint guard expresses the intended closed interval; there was no padding, stitching, timestamp movement, or output truncation.

The actual installed ScenarioNet converter published all **30/30** cases with **0 failures**. Total serialized logical bytes were **98,004,980**; the directory used 98,111,488 allocated bytes at the completion snapshot. The writer remained below the 5 GB engineering cap, and filesystem free space was 8,403,445,719,040 bytes, above the 4 TB checkpoint floor. Server exit code was 0.

The independent time audit reconstructed all 30 SDK sequences and found:

- all sequence hashes equal the pre-conversion registered `[0::2]` hashes;
- all lengths are exactly 81;
- frame 20 is exactly the registered integer timestamp/token anchor in every case;
- observed 10 Hz gaps range from 99,865 to 100,114 microseconds;
- maximum absolute deviation from the nominal anchor-relative 100 ms grid is 1,597 microseconds.

The gap tolerance used by the harness was the existing broad diagnostic bound, not a newly frozen missing-frame criterion. The exact hashes, 81-frame identities, and small observed deviations are the evidence here; they do not revise the earlier coverage audit or establish target/object/map eligibility.

## Preserved failures and corrections

All failed smoke directories remain on the server.

1. `smoke`: fixed 8.0 s lost an endpoint in one case and exact-100000-us equality rejected harmless timestamp jitter. No pickle was published.
2. `smoke_v2`: endpoint guard fixed frame identity; conversion then exposed an incorrect maps-root invocation. No pickle was published.
3. `smoke_v3`: actual root was used, but the DB source map identifier was incorrectly passed as the package version. No pickle was published.
4. `smoke_v4`: package version was fixed, but DB `location` rather than its source-map identifier was passed as `map_name`. No pickle was published.
5. `smoke_v5`: installed semantics (`map_root` actual extracted directory, package version `nuplan-maps-v1.0`, DB source-map identifier as `map_name`) passed both fixed cases; 2/2 published.

These were parameter-binding repairs against installed source. They did not change the selected anchors or scientific sample list.

## Downstream preprocessing comparison

The requested comparison after actual UniTraj preprocessing was not run. Importing `unitraj.datasets.base_dataset.BaseDataset` in the existing `unitraj_cu128` environment imports `unitraj.datasets.__init__`, then model/FMAE modules, and fails at `ModuleNotFoundError: No module named 'natten'`. Installing a package or injecting placeholder modules was outside authorization and would weaken interpretability. Consequently, no claim is made about equality of target-centered trajectories, masks, agent identities, or map polylines between old and new scenes.

## Server evidence and hashes

- Manifest: `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/anchor_81_trial_v0_1/anchor_81_manifest.json`, file SHA-256 `20fdc9123db276bdce6a4d3d25ff577d00f19781b30fc2926745745cf6a6e5fb`.
- Full result: `/mnt/disk1/thsxw/unitraj_av2_v1/data/scenarionet/anchor_81_trial_v0_1/full/trial_result.json`, SHA-256 `56c49149a91160a471a56f70560e8779963bb1c33efabdd79d0e70a38fcb6c10`.
- Passing smoke result SHA-256: `99e0288b386b3af9d44a8a4ca6a6a5a1fe74609959eef05c28149edbb87cb582`.
- Final trial harness SHA-256: `74b10dc392af4aba75ef7bbf639b352b3b2c2be1aabf5394f680e975b0021f7d`.
- Time audit SHA-256: `1c945c34ba11b0a21556e2d6cd76cff795f6a94124e806946e166e73982d397b`.

The independent 72-hour GPU occupancy logger remained alive at the completion snapshot (PID 158058, nice 19) and had four samples then; its three-day result is not yet complete and is not summarized here.
