# WOMD single-read reader specification v0.2 revision report

All 23 MUST findings were applied. Findings 12, 13 and 20 carry the pending fields specified by the lead. No finding was rejected. The quantity table contains 270 rows. Six lead dispositions are binding in the revised specification.

## Still open for round 33

| Open item | Field awaiting a ruling | Determinate output |
|---|---|---|
| 4 · signed annotation grade | The two-tail veto criterion for a numerical positive on either side, and hence its final signed grade | The numerical comparison and the independent magnitude grade |
| 7 · ten separate forecasts | Event status and tally contribution with no applicable instance, or with an undefined required point and no known miss | A finite applicable violation decides a miss. Keep all ten entries visible. |
| 8 · categorical W2 forecast | A single binary hit for P9 and the W2 component of each of P10–P12 | The observed category and its assigned probability when W2 is defined. Other components retain their own scores. |

## Verification

All named input hashes and all 56 v0.1 source-register hashes matched. The CL429 report and producer source establish the delivered training-cell identity and count. Only local documents and source text were inspected. The checks covered document bytes, comparison scope, quantity IDs, table shape, the eight disclosure literals, the six rulings and the three remaining Open items.

## SHA-256

| File | SHA-256 of the complete file |
|---|---|
| SPEC_WOMD_READER_v0_2.md | `a800b5f3b370f54868b704b096b6da700d4ebb25c2f1508c4052c8b9bc3ac344` |
| CHANGES_SPEC_WOMD_READER_v0_1_to_v0_2.md | `f131944de5eb32ddc7dc08e43aecae394da8793f4d98285a5ccafd1da0e6ee78` |
| REPORT_SPEC_WOMD_READER_v0_2.md | The delivery reply records this file’s digest after the final write. The command below reproduces it. |

Run in this report’s directory to obtain all three full-file values. Embedding the report’s own digest as a literal would change its bytes.

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath 'SPEC_WOMD_READER_v0_2.md','CHANGES_SPEC_WOMD_READER_v0_1_to_v0_2.md','REPORT_SPEC_WOMD_READER_v0_2.md' | Select-Object Path,Hash
```
