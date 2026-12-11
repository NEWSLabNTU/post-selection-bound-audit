# Registration records — push 2 (2026-11-13, UTC+08:00)

Byte-exact copies (one file renamed on copy: `reports/SUMMARY_CL139.md` is `SUMMARY.md` of task CL139). Purpose: external timestamp of the frozen Stage 2 registration amendment and the material it rests on. Documents only.

| Folder | Contents |
|---|---|
| `amendment_stage2/` | **`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md` — the frozen amendment** (SHA-256 `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`), plus the intermediate versions v0.6–v0.9 |
| `rulings/` | Verbatim user rulings of 2026-11-13 10:52 and 11:14/11:18 (final confirmation) |
| `reviews/` | Cross-family review of v0.5 (CL140), closing reviews of v0.7 (CL144 by GPT-6 Astra via Codex; CL145 by Fable 5.1, packet and reply), confirmation of fixes in v0.8 (CL147) |
| `reports/` | Label-free reports that the amendment registers as facts: CL135 (seed 2 ledger and invariants), CL137 (in-place vs compaction), CL139 (coverage simulation, with summary tables), CL143 (T3 supplement) |
| `prefixed_prompts/` | Task prompts CL143, CL144, CL145, CL147 |
| `external_views/` | Neutral packets and replies: T3 scope (cl142), reading of the coverage simulation (cl146) |

Status at push time: the amendment is frozen; the development split has **not** yet been scored against future ground truth; the confirmation split is sealed. `SHA256SUMS_push2.txt` lists the SHA-256 of every other file in this folder.
