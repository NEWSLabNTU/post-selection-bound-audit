# WOMD single-read reader specification v0.3

**Open is empty.** Dispositions 4, 7 and 8 close review findings 20, 13 and 12 respectively. The revision completes both signed-grade rows, the ten separate forecast rows and their tally, and the four categorical W2 rows. New row 272 defines the addendum forecast item counts. The quantity table contains 271 rows.

The full-text comparison against the delivered v0.2 matched the change log. The checks also verified the literal status fields in the revised rows, the empty Open section and the source-register entries. Only local document and hash checks were performed.

## File identities

| File | Full-file SHA-256 |
|---|---|
| SPEC_WOMD_READER_v0_2.md | `a800b5f3b370f54868b704b096b6da700d4ebb25c2f1508c4052c8b9bc3ac344` |
| SPEC_WOMD_READER_v0_3.md | `6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12` |
| CHANGES_SPEC_WOMD_READER_v0_2_to_v0_3.md | `00ca2e9448aaa95a7be692e98bf6064a90e0ecfb49c6ab1b52ab8ef6dc232c0d` |
| REPORT_SPEC_WOMD_READER_v0_3.md | Recorded in the delivery reply after this file was finalized. |

The report’s own full-file SHA-256 is provided externally because inserting the value here would change the bytes being hashed. This is the only requested literal omitted. All four digests can be reproduced in the output directory with

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath 'SPEC_WOMD_READER_v0_2.md','SPEC_WOMD_READER_v0_3.md','CHANGES_SPEC_WOMD_READER_v0_2_to_v0_3.md','REPORT_SPEC_WOMD_READER_v0_3.md' | Select-Object Path,Hash
```
