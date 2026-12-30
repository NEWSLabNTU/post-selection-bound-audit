# AutoBot P12 29I transport-only acceptance

Tier 1 - Local exact comparison of the new shell prefix. The first payload and its evidence remain applicable.
Action: none

Check `check_prereq_envelope_r2.py` SHA-256 bb9841277ba7c7c21bdfe1e2ebf9e9379ec0fc952feaafa3400db7b167e109dd. Original request SHA-256 819fd74aa18ecc4beabd229badd225e8555c0e67c7a46ab2fc58957e092358e5. Revised request SHA-256 5ebea2b86c0786bef03acc0ef6c1534c1301afcba2e7fd49fb598d65a0cc683d.

| Required comparison | Passing reference | Single change that must refuse |
|---|---|---|
| First action | Exact silent help command with its exit guard | Omit help |
| CUDA and cache | Empty CUDA visibility, no NVIDIA devices and disabled CUDA disk cache, XDG cache blocked | Individually alter CUDA visibility, CUDA cache switch, or XDG cache location |
| Core and Python flags | Core limit zero, original interpreter and `-IBS` | Individually enable core files or permit Python site imports |
| Original probe bytes | Exact Python heredoc including terminator equals first accepted body | Change one receipt field |
| Original wrapper | Compare new complete bytes against the original wrapper's two static prohibitions, without running the wrapper | The exact requested silence and flags remain held by the full-envelope check |

First output is records/prereq_envelope_r2_first.txt. No reexecution of the original fixture or site command. Rehash both the checker and wrapper payload after local verification.
