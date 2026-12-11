# CL829 118 smoke plan

Use one idle RTX 4090 on 118 and the verified `cl820_sample1024` training subset only. The smoke order is the input cache order, with the first 512 samples. Use seed 20261006, 64 samples per microbatch, four microbatches per update, two complete optimizer updates per epoch, and a checkpoint at the epoch boundary. Smoke uses the native kernel, strict determinism, and the bound native vehicle anchors. The test opts for a zero-worker loader to keep the smoke process tree small. Production timing remains separate.

| Property | Check and positive evidence | Single-field challenge |
|---|---|---|
| Entry and inputs are bound | `prepare_smoke_118.py`, then `entry_launcher.py`. Both training subset hashes match CL823 storage evidence. The launch binds all generated entry modules. | Change one generated module byte. |
| Effective batch and mode | `supervise_smoke_118.py` and the resulting sampler, trainer and exposure records. Expect eight microbatches of 64 and global step 2 at the first checkpoint. | Set accumulation to one. |
| Physical order | `mtr_ordered_data.py` checks the IDs returned by each sample and the exposure index sequence records the first 512 positions. | Swap adjacent rows in the ordered fixture. |
| Epoch checkpoint and replica | `mtr_runtime.py` computes typed hashes, checks the second file on the separately mounted device, then records its receipt. | Mutate one tensor element in a synthetic copy. |
| Resume and mount behavior | Follow the same checkpoint/resume mechanism with an epoch-2 end target and a bound synthetic restart reason. Trigger the mount refusal in an isolated fixture. | Bind the wrong prior epoch or an absent mount in the corresponding single-field challenge. |
| Scope and card release | `supervise_smoke_118.py` starts the traced training subprocess, enforces its deadline and reads compute occupancy after exit. Continuous file-access evidence is required before calling the smoke closed. | A protected data access, a write outside the task roots, or a residual compute PID fails the check. |

The first smoke invocation is bounded to 400 seconds of subprocess time. Record any refusal and preserve the first evidence. The smoke deployment receipt binds the plan SHA-256 and the actual launch config SHA-256.
