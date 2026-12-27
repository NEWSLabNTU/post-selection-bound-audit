# Plan amendment 01, CL1014 phase A: builder r2 (converted root resolved once)

Amends `ACCEPTANCE_PLAN_P5A.md` (44723cb6...). Rows, properties, expected values and violation cases are unchanged.

## What happened (rehearsal r1, 241 call #6836, 20:39:56-20:39:59)

- Every build case (R1s, R1, V2, V4) refused before any scene was opened: `REFUSED missing or ambiguous source for 7e56d643fe08a4ed`. The checks that need a build output then failed on a missing file (exit 1), as expected.
- Cases that did not need a build behaved as planned: R0 `P1_PASS keys=5858 sha256=cde6c99c...`; V1A refused on count 471; V1B refused on digest; V6 refused on P5 and the outside folder does not exist.
- Read-only diagnostic (#6837, `scripts/diag_sources_241.sh` cca2994a...): the manifest row is correct (one hit, same shard folder, `.pkl`, file exists), but `/mnt/evo/thsxw/womd_train` is a link to `/home/thsxw/cl829_evo_relocated_20261202/womd_train` (created 12-03). The r1 check `path.resolve(strict=True) != path` therefore failed for every scene.

## Change (my own builder, before any scene was read)

`build_eval_wf_r2.py` resolves the converted root once and requires every manifest and every scene file to resolve to exactly `<resolved root>/<shard>/<file name>`. A link below the root is still refused; the root itself may be a link. Diff against r1: lines 77-80, 86-87, 94-95, plus the docstring. The violation copies V2 and V4 are made from r2 by the same generator. `alter_copy.py` names `cases_r2`.

## Consequence for P5 and disk

The rehearsal folder `/mnt/evo/thsxw/womd_train/cl992_p5_rehearsal` is under the same link, so its bytes are on the filesystem holding `/home/thsxw/cl829_evo_relocated_20261202`, not on `/mnt/evo`. The P5 check compares the target path as written with the allowed prefix (no change). The r2 script prints `df` for the resolved folder and stops if fewer than 20,000,000,000 bytes are free there.

## Kept

r1 outputs stay on 241 in `code_r1` and `cases_r1` (nothing deleted). r2 writes `code_r2` and `cases_r2` beside them.
