# First historical D0 ledger import — local dry-run report V1

## Outcome

The reviewed receipt can be imported by the unchanged `formal_extraction_ledger_v2.py` sequence on a copy of the authoritative D0 revision 346 ledger:

1. `NOT_STARTED -> RUNNING` produced dry-run revision 347.
2. `RUNNING -> ENGINEERING_ACCEPTED` loaded and validated the real local receipt bytes, then produced dry-run revision 348.
3. The final dry-run ledger contains 174 `ENGINEERING_ACCEPTED`, zero `NOT_STARTED`, zero `RUNNING`, and zero `FAILED_PRESERVED` D0 parents.

The authoritative ledger directory was not modified. Revisions/transitions 347 and 348 remain absent there.

## Fixed evidence

- authoritative ledger revision 346 SHA-256: `006e2b7ce396db3a60eeba3b1d27bfa3081ccfe1b455475e06ec3d107b1dee49`
- parent receipt SHA-256: `a93bf387a169ae983a37c50878f4955fdcece636071cf383a93e107d9ea7fe3a`
- ledger tool SHA-256: `e5ef502fa7e5945e9b17dc39d5d3c8dd71b196b2f2dc350172422dbb23f41bc5`
- dry-run revision 347 SHA-256: `71af67cdd1321ae88de55022cd3f9dd17d350eef64a3dfacb08a4d659cc2a0fc`
- dry-run revision 348 SHA-256: `8abf022ecc9fb69d2b7ad633017836f2b2505cd76111aabfffee2f69e249b339`

## Fail-closed observations

- An initial `python -I -B` invocation stopped before parsing because this legacy ledger tool imports its sibling module by name. It created no output. The supported invocation is Python 3.9 with `-B`, matching the existing tool's design.
- The first terminal-transition test vector accidentally contained a 63-character policy digest. The unchanged tool refused it with `transition fields differ` and created no revision 348. That failed vector is preserved. A corrected independent vector was then accepted.

These are local preparation observations, not production transitions and not server actions.

## Remaining authority

The earlier import design explicitly requires separate user authorization for the two local authoritative-ledger transitions. This report does not supply that authorization. Production transition timestamps must be created after that approval, and any refusal must stop the sequence without retry or cleanup.
