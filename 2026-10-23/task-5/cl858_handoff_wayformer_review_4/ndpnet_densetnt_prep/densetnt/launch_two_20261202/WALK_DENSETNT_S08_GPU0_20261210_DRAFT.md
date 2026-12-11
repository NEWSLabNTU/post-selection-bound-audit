# DenseTNT 08 GPU0 — proposed real-run walk (not released)
Tier 2 - An incorrect start can waste a multi-day GPU slot; recover by preserving the independent attempt directory and investigating before any retry.
Action: none (readiness draft). Proposed future start, only after separate owner approval: on 118, /home/thsxw/cl820/cl823/venv/bin/python -I -B <bound seed_control.py> start.

| Step and code | Inputs and output | Failure and disposition | Existing evidence |
|---|---|---|---|
| Handoff before deployment | NDPNet 07 32/32, terminal checkpoint and normal completion; physical GPU0 UUID GPU-24d17003-cd42-7adc-fa80-2da689e6f151 and no GPU occupants | Busy or incomplete: don't deploy/launch, no spend | 21:00 Taipei 384,000/387,904, PID alive, no final checkpoint yet |
| seed_control.py:73–85; seed_preflight.py:23–79 | Input and code digest binding; order_20261008.jsonl 387,903 members; 100 SQLite packs, 42,949,128,192 B; existing Python 3.10.12, torch 2.11.0+cu128; exclusive private path /home/thsxw/ndpnet_densetnt_dense_linux_20261202/formal_20261008_gpu0 | No spend on validation failure; do not start if stale outputs/duplicate or unexpected digest; retain any files created | Dec 9 read-only inputs/environment and prior same-entry 06/07 evidence; whole current seed08 preflight pending GPU0 handoff |
| seed_control.py:23–31,53–66; seed_worker.py:16–50 | Atomic run identity expected by existing native entry; only seed 20261008, batch 16, workers 0, unchanged DenseTNT config; pin correct GPU and keep launch/spawn receipts and first completed Adam step | Detached wait is for its single child; any nonzero exit blocks completion, no automatic retry or GPU1 changes | 06/07 exercise unchanged native train and optimizer. This exact GPU0-only wrapper has syntax evidence, not executed |
| womd_dense.py:158–207, seed_control.py:35–49,67–70 | Run writes checkpoint(s) and reports peaks; CPU validates last.pt, 30 epochs, original order and 727,320 Adam steps, writes completion receipt | Keep checkpoint/logs and hold downstream if verification fails; no new access or rerun without ruling | Prior 06/07 same trainer and terminal logic; seed08 not executed |

Pending: NDP07 terminal, exact GPU0 free, host output budget/preflight readback, exact remote deployment if approved, and explicit separate owner launch approval. No wait-for-GPU daemon or GPU test is proposed.
