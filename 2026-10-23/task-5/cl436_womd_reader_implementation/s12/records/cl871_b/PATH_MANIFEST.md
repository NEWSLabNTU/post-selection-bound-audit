# CL436 item B path manifest

## Proposed host data input boundary

Within each seed directory the authorized data keys are the three literal metadata names and the NPZ relative names from the authenticated index. Each shard is parsed from the bytes whose SHA was checked. Seed pins below are from the CL250 phase B report §§4–5 and seed 3 report §10 digest table.

| Seed | Exact original ledger directory | INDEX.json SHA-256 | HEADER.json SHA-256 |
|---|---|---|---|
| 20261006 | `/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261006` | `a540ac6f084f4ca96a01b39f148b343a2d430fea234e9d567174e7492bb9dba9` | `54f2277a5b8521217dc2f8d066ecbfa7f2c8d6f6ec33746932b5260d4e841fe1` |
| 20261007 | `/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261007` | `e312c05e1b2de6e4a1e1592887542d2357003989f69e6018c898ab6938b682eb` | `d1a0bd25ac81db95f7bac65dc919f5a87805a1f3e3580cb7baffa8eafca1f307` |
| 20261008 | `/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/ledger_20261008` | `377c0ffb857496769b7cd9d25ab4eb2c0deb10ac4451ff3859ffc6a93bdfa616` | `f9878fb40e41ceb8e990df0908bfb97f5c5599b08c2340ed969604a24d98165c` |

Each scoped `ACTION_IDENTITIES.jsonl` is bound by `018e82f10d4fa7db33a94952b3631d8101fe3c38fdbb68cfe3faa46d732091c5`. Each original seed binds 5,858 windows and 2,505,514 actions including controls. The script's seed-specific data path is fixed. A later host approval must specify the executable and access entries. Existing protected-name exclusions remain in force.

## Proposed host output boundary

- Under `/home/thsxw/cl436_womd_reader/cl871_b/attempt_01/<seed>/`, `per_window.csv` has keys `seed,superset_index` and values `byte_identical_pairs,numerically_equal_pairs,exposed_pairs`.
- The same directory holds `receipt.json`, with coverage, metadata and shard digest checks, completion and exit state.
- On success stdout has a single seed JSON row, with the three counts and `exposed_windows`. Errors are written to stderr and receive administrative disposition. A failed count produces no successful stdout totals.
- Local writes for this delivery are under `cl436_womd_reader_implementation/s12/records/cl871_b`. Fixture sources are local generated files. Host inputs and outputs have no current readback.
