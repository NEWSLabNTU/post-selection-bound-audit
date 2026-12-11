# v0b07 batch-extract engineering acceptance report v1

## Decision

`PASS_LOCAL_ENGINEERING_ACCEPTANCE_PENDING_RECORD_RESULT`

The reviewed v5 validator accepted all 13 planned V0 parents. This is an engineering extraction result only: it does not authorize a loader, another batch, K, A4, GPU work, training, or a scientific claim.

## Fixed evidence

- Acceptance spec: `LOCAL_ACCEPTANCE_V1/V0B07_FULL_BATCH_ACCEPTANCE_SPEC_V1.json`, SHA-256 `48d06bc4c1b74d3c552972b422f149dc70828c6c9430676dfbdc0954f3906f9e`.
- Validator result: `LOCAL_ACCEPTANCE_V1/V0B07_FULL_BATCH_ACCEPTANCE_RESULT_V1.json`, SHA-256 `49819e81780cc27259a7cc9d6a6d7a2177cafdfcf87d2faffc8507413310d6dc`.
- Validator v5: SHA-256 `78076c4ec391a27338eb5e53821c723f2bc5031a02f8161d93946438328eda07`.
- Runtime plan: SHA-256 `638da90595ae4800c8dffd483a5ce2cd363dc2f9141d4cc3b662efa96b346976`.
- Batch summary: SHA-256 `66879f6a1db7ae7228be6fdd32f7cad2a0883d10418192337a1c5475a0b590d9`.
- Pre-run ledger revision 240: SHA-256 `91ff19d236346e9bd68af34df22c74fa9010f93acdf9df568467296b2df2dc3e`.
- Post-run ledger revision 266: SHA-256 `309e9c4cc5652f9d949b9b7c65dbd4462b82d5bb8cac545ffea3977db19855d4`.
- Fresh Codex reviewer: GPT-6 Astra, same-family provisional, ultra reasoning, fresh context; verdict PASS with 0 blocking. Response SHA-256 `9a27576af3199722fcaf5cbd369735c5c1c0a0d30afb44ed051c5f9dd962f739`.

## Engineering totals

- Planned / accepted / remaining: `13 / 13 / 0`.
- Records / formal exclusions / extractor grid: `2,971 / 1,493 / 4,464`; the equality `2,971 + 1,493 = 4,464` holds.
- Physical read: `7,086,657,536 B` total; maximum per-parent limit ratio `30.79%`.
- `rchar`: `18,383,712,962 B` total; maximum per-parent limit ratio `25.41%` under the adopted V0 ×1.1 formula.
- Output: `508,967,935 B` total; maximum per-parent limit ratio `64.27%`.
- Maximum RSS: `951,396 KiB`.
- Sum of GNU worker wall times: `461.36 s`.
- Local SSH span: `2,984.05 s` (`09:35:06.882124`–`10:24:50.931578`, Asia/Shanghai).

## Gate evidence

- `71` gate samples were retained; `29` failed the hard gate and `32` failed the conservative cooling gate while waiting. No failing sample was discarded.
- Total sampled wait span across parents: `1,745.35 s`; largest single-parent wait span: `511.69 s`.
- Observed ranges: load1 `8.03`–`303.17`; MemAvailable `34,594,856`–`47,925,436 KiB`; I/O PSI some avg60 `0.14`–`62.55`; full avg60 `0.06`–`44.66`.
- Extraction started only after each parent's required consecutive passing samples. Thresholds were not relaxed.

## Boundary

The local validator read JSON and binary log metadata only. It did not open `.npy` arrays, run the loader, calculate prediction errors, inspect B or mini, use a GPU, or make a scientific interpretation. Release of `v0b07-hold` is a separate post-record-result action.

