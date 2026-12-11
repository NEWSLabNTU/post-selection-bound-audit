# GPU0 cannot be used for the seed-06 resume without changing the entry or the binding (2026-12-07 13:19 +0800)

User 13:1x after the a0015 OOM: "gpu0". Nothing was changed or sent for it.

- The seed configs bind the card twice (recovery15/observed/6241/MTR_WOMD_S20261006_NAS.json):
  - field gpu_bus_id, value "00000000:04:00.0" (line 260);
  - field required_process_env, CUDA_VISIBLE_DEVICES "GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581" with
    CUDA_DEVICE_ORDER "PCI_BUS_ID" (lines 391-394). The seed-07 and seed-08 configs carry the same two values.
- GPU0 is GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f, bus 00000000:02:00.0 (GPU_ATTR_READBACK_20261207_0027.md lines 11-12).
- The deployed entry_checkpoint.py (sha c5ce221f..., equal to the entry_code_sha256 value in the config; local copy
  label_free_throughput_20261206/womd/records/entry_evo_6124/entry_checkpoint.py) computes binding_config_sha256 over
  every field except BINDING_OUT (lines 35-39, 339-356). gpu_bus_id and required_process_env are not in BINDING_OUT.
- qualify_row (lines 122-128) refuses a resume when the checkpoint run's run_start binding_config_sha256 differs from
  the new run's. prepare_resume<k>.py also asserts the binding equals 62db9531....
- So a config bound to GPU0 would change binding_config_sha256 and the epoch-35 resume would be refused. Using GPU0
  needs a change to native entry code or to the bound config identity, which the recovery scope excludes ("Preserve all
  native code, scientific settings"). Not attempted.
