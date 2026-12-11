# DenseTNT 08 GPU0 — proposed evidence inventory (not released)
Tier 2 - Keep seed-specific launch, first step and terminal evidence without changing training.
Action: none.

| Evidence | Source and timing | Disposition |
|---|---|---|
| Genuine predecessor completion and card release | 118 NDPNet 07 final checkpoint/terminal receipt, process exit, nvidia-smi GPU0 UUID and occupancy together | Pending; do not conflate near-end progress with completion |
| Seed08 anchor to existing registered method | Prior DenseTNT 06/07 DESIGN/WALK/EVIDENCE and unchanged womd_dense.py 77f905febf05b0177768947ec8f65589b4f52d4225e3369ca747b424a6abda09; config b441206f7d45ec9c4158bd74f349c678b64a4ee8660c29f3809cbade8b53737d; seed order 9e516fca6f479349c235a7141ced33317e56c34e97a0074e682771620e6ca34d; pack inventory and env | Dec9 prerequisite readback in read_dense08_inputs_118_20261209.txt; repeat only the required short preflight after card release |
| Exact local proposed wrappers | s08_gpu0_draft/seed_control.py 326d26bb10573bbf0cdbd9d528d66511cdb44b778b8b9f47a855d694ed886168; seed_preflight.py d495d30c1ee2f587444eb7075b088682646ad5e5be82ef875cfe2805857aa16c; seed_worker.py fb8a1f1df89a38e3aa1224a1c7b268719faab48067f912446c52a4267527e51f | Local verified hashes, artifacts not deployed or run |
| Running seed, GPU and first spend | seed_control.py:23–31 launch PID/start ticks and seed_worker.py:32–45 first Adam hook, training header in worker log | Read once after separate launch authorization; no GPU0 first-step claim yet |
| Terminal weight and resource traces | womd_dense.py:197–207 writes loss/peaks/last.pt; seed_control.py:35–49,67–70 reopens CPU state and saves formal_20261008.complete.json only after exit 0 | Require epoch30, 727320 Adam steps, exact seed and order, and completion receipt; retain original outputs |

Prior release covers DenseTNT 06/07 on GPU1 only and is not a release for this run. No protected evaluation read, copy, deploy or formal start made during prep.
