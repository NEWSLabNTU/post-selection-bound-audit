# Checkpoint backup: AutoBot (UniTraj) trained on full nuPlan, three registered seeds

Private backup. Not a release. The weights were trained on nuPlan v1.1 and are kept for the agent-selection audit study only; any redistribution is a separate decision.

| Seed | File | Bytes | SHA-256 |
|---|---|---:|---|
| 20261006 | `s20261006/epoch=100-b067089d59cd14d7d.ckpt` | 18,228,455 | `84e51bcd26bffdcfdac323cc730616cc30ebc6f924a8735a054c123b4d03ff70` |
| 20261007 | `s20261007/epoch=100-b32f9d9371c094e85.ckpt` | 18,228,455 | `e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645` |
| 20261008 | `s20261008/epoch=100-b64f61b32ff894cdf.ckpt` | 18,228,519 | `2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381` |

Each seed folder also holds that run's `RUN_LINEAGE.jsonl` (101 lines: run start plus one line per epoch). The last line's `checkpoint_sha256` equals the SHA-256 above. `SHA256SUMS.txt` lists every file in this backup.

All three are the last epoch (100) of the registered formal runs; no checkpoint was selected by any validation or development metric.
