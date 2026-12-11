# First historical D0 authoritative-ledger import execution report V1

## Result

User-approved local import completed successfully on `2026-11-04` without a server connection:

1. D0 revision 346 (`006e2b7c…ee49`) plus transition 347 (`c8b034d8…ea3b`) produced revision 347 (`bcc26847…cb0b`). The target parent moved from `NOT_STARTED` to `RUNNING`.
2. Revision 347 plus transition 348 (`083ea1de…ca88`) loaded and validated receipt `a93bf387…fe3a`, then produced revision 348 (`0ee4375a…dfe2`). The target parent moved from `RUNNING` to `ENGINEERING_ACCEPTED`.

Both transitions ran once and returned exit code 0. There was no retry, cleanup, overwrite, or workaround.

## Final authoritative D0 state

- ledger revision: `348`
- ledger SHA-256: `0ee4375a2c558d342661c51d4eed5304ae8c4798f16e90a374cfd184eecddfe2`
- `ENGINEERING_ACCEPTED`: `174`
- `NOT_STARTED`: `0`
- `RUNNING`: `0`
- `FAILED_PRESERVED`: `0`
- imported parent: `2021.05.14.00.01.18_veh-30`
- attempt ID: `first_d0_extract_v1_20261031_attempt1`
- terminal record kind: `parent_receipt`
- terminal receipt SHA-256: `a93bf387a169ae983a37c50878f4955fdcece636071cf383a93e107d9ea7fe3a`
- active attempt: `null`

Revision 348 binds revision 347 by its exact path and SHA `bcc26847de683e0bed05dbb5a7c87e44a2d7322ccb3dbb0f694cc05d53abcb0b`.

## Boundaries

- no server connection;
- no numeric-array or other real-data read;
- no `execution_policy.json` modification (SHA remains `6030fc83dda410099f38598580902b2904cb9f68dca226cdfe0c01e4ecc3b49a`);
- no V0 retry, read-2 execution, K freeze, A4, GPU, or training action;
- this is an engineering ledger import, not a scientific conclusion.
