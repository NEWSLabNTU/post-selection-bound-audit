# Wayformer 06: bind the history cache to Lab Drive before production
Tier 1 - Mixing input locations across shares would complicate the run identity. Stage and bind the immutable NAS copy before the first window.
Action: none

CL635. CL462 owns this complete preparation. Use one NAS history-cache source for every share and any continuation of seed 20261006, starting at the first production window. Predictions, indices, receipts and production manifest use the existing local task destination. The earlier production admission refusal is preserved [C01]. No local-versus-NAS benchmark or production forward is part of this assignment. [N01]

Use the existing owner SSHFS mount on 142. Reuse an identical verified NAS cache if present in the task location, otherwise publish the registered history cache in the dedicated owner directory below. Bind the index and window shard identities from the accepted cache manifest. Verify the copy through existing digest mechanisms. Preserve the original local cache, source WAVE and old receipts. The original WAVE supplies the content identity and old locator [C02]. In the new control binding route actual index and per-window payload reads to the NAS copy, including child and resume paths. A header-only change does not establish actual consumption. If NAS becomes unavailable, preserve existing committed work for same-source continuation. No local fallback. [C02][C03][N01]

Deliver once: NAS mount and resolved cache location, bound index and copied contents, exact candidate and template digests, and the minimal WALK delta showing the reader used by production. Reuse existing code and evidence. Use the existing non-forward plan for bindable evidence; record any operation that still requires launch. Keep GPU1 MTR input and checkpoint archiving as configured. The owner has selected the storage route. The 10% admission decision remains separate; no threshold change, admission retry, approved production release, labels or GPU run here. [C01][N01]

```access
READ | pc | T5\cl807_wayformer_noise_production
READ | pc | T5\cl471_wayformer_training
READ | 142 | /tmp3/thsxw_wf/cl807
READ | 142 | /tmp3/thsxw_wf/cl788/full01_20261130_s05/full/receive
READ | 142 | /home/thsxw/labdrive_home/wayformer_cl807
WRITE | 142 | /home/thsxw/labdrive_home/wayformer_cl807
WRITE | 142 | /tmp3/thsxw_wf/cl807/s06_nas_input_prep
WRITE | pc | T5\cl807_wayformer_noise_production
WRITE | pc | T5\cl471_wayformer_training\remote\ssh142_log
```

Resolve the owner-writable branch of that mount using the established owner layout if needed; record the effective task directory. Existing bound metadata inputs and wrapper requests remain applicable. [N01]

```claims
C01 | sha | cl807_wayformer_noise_production/final_delivery_20261203/TARGET_ADMISSION_MTR_R2_STOP_AND_WALK_DELTA.md | 2296867e9e15bd29e76379ae65f02e9b79d4538a8f6abf8ad1b7c99431eaac2c
C02 | sha | cl807_wayformer_noise_production/records/package_scopefix_r2/WAVE.json | 46b3ad57e28ae9006cc328195465a5c5ebeda946e75d6938bf5c65d23afa3f7c
C03 | line | cl807_wayformer_noise_production/code/run_cl807_r2.py | 115 | contains "load_window(self.cache_path"
N01 | nocode | Owner's single-source storage decision, preparation and delivery boundaries.
```
