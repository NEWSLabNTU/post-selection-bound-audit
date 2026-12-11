# Gate S full-run launch receipt

This is an execution receipt, not a rewrite of the frozen protocol or candidate files.

- Host/user: `newslab-server243`, `thsxw` (uid 1000090).
- Nohup/flock PID `1219241`; Python PID `1219245`; `/proc` start identity `616445466`.
- Actual run-start event: `2026-10-22T16:39:26Z`.
- Interpreter: `/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/bin/python`.
- Canonical plan SHA-256: `ba4009edbac1b401249e2858fbee33a6ce8a5decfc698ddb5c6736aa0cfeca06`.
- Executed config SHA-256: `a8501047eacb921ac117b2735488eaad465ae5c44b989e54cfebb88a391970a3`.
- Deploy archive: 130,639 bytes; SHA-256 `3e4be859406fd979d2c85056d8723ab37b31fec6860c85b9d68067c38cb54857`.

Runtime-recorded code hashes:

- launcher `8597fb241aa706fd4f2b10027818ee03818f1861dad492b3600e630808ff7949`
- runtime `5c493fb882e1e5da6da6e13b7f71d004779b0488ea435ef5a7320cd88ee79ad9`
- integration `40d3e028d6577fff113f789ad72d1992cd2d98207f3972ba92832ee0fbd3c1fd`
- bounded writer `6fc21db241b5a54b311c28d05e4aae1c11757af59b9b0c3b2d104fab7fbcc2db`
- format adapter `77a359f98c4f6561cb97feeb202824292868cdf6ca0941d56b3a8a908203747f`

Execution controls: Python `nice 19`, `ionice idle`, 16 GiB address-space limit, CPU-only, one recording at a time. The fixed plan contains 710 recordings, 6,887 shards and 784,557,981,696 input bytes. The logical hard limit and observed-writer stop are 900,000,000,000 bytes; 945,000,000,000 bytes is free-space planning charge only; nonwriter stop is 4 GiB and filesystem low-water mark is 4 TB.

Evidence paths:

- Code: `/mnt/disk1/thsxw/unitraj_av2_v1/code/gate_s_full_v0_1`
- Writer: `/mnt/disk1/thsxw/unitraj_av2_v1/data/scenarionet/nuplan_train_dev_v2_full_v0_1`
- Runtime/events/log/exit: `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/gate_s_full_v0_1/{run_events.jsonl,stdout.log,final_exit_code}`
- First failed interpreter attempt is retained under `runtime/gate_s_full_v0_1/failed_attempts/attempt_1`; it exited 1 before any recording and writer was empty before reviewed retry.

Verification before launch: local plan/config suite 6/6 passed; server converter import smoke passed; deployed modules compiled; runtime config loaded as 710/900GB/945GB. This run does not make strict-physical Gate F pass and does not authorize confirmation/sealed data, UniTraj cache generation, GPU, training or oracle analysis.
