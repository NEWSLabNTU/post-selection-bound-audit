# CL999G 7b coverage repair: updated owner review package
Tier 3 - the one protected label read is irreversible; this is a local unsigned preview.
Action: none.

## Original failure and allowance remaining

The old dispatch is spent and preserved. It exited before the audit boundary after decoding a bound digest as if it were a map. All three input systems passed; original run read no labels. In the repaired input-only attempt on 241, 4,817 windows reached prelabel_done, one begin request was emitted without ACK, and the planned exit had zero labels. The authoritative PC audit remains its original 44 bytes and the last receipt is unchanged [C01][C02].

## What is proposed

The repair binds the existing producer receipt to the frozen eligibility payload, then normalizes the counts **in memory**, keeping the registered count, all frozen inputs, the reader and statistics unchanged [C03]. The proposed new dispatch writes a separate version-specific reservation, checks the immutable first receipt and same pristine audit, and uses a new private workspace/output. The released bytes must be reviewed and separately authorized; the prior authorization is not reused. The exact draft artifacts, not a reconstructed shell command, are [C04]–[C09].
The local rehearsal refused the unsigned dispatch and reached only a mocked reservation after checking the exact command digest and pristine original audit [C10]. No second receipt or label touch took place [C10]. The verified configuration differences are limited to the version-specific release path and digest, and post-coverage entry code remains byte-identical [C10].

Remaining steps, in order: approve exact external review payload (if sent); evaluate its narrow findings; obtain a separate owner staging decision; read back the exact new bytes and check for any unexpected receipt or output [C08][C10]; obtain a fresh one-time release approval before any label read. An earlier interrupted return code or a reviewer PASS never authorizes opening the H5. The owner may stop before any phase. No API, remote writes, or GPU are part of this preview.

```claims
C01 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\formal_join_review_20261209\COVERAGE_R2_PRELABEL_READBACK_20261209.txt | f5ec1cdf01d80386d4c1829b2376f708c1438b03ee28742f36524d960244b845
C02 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\formal_join_review_20261209\HO7B_DISPATCH_ONCE_RECEIPT.json | bc0bb004df3a5cfff982d573362563cdbbc0d2501db2fe926ba2cc52f1364c12
C03 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\formal_join_review_20261209\join_entry.COVERAGE_RECEIPT_CANDIDATE.py | 41673659348855d8de38ca2d8163356d43a6151aca23df337224f87b753bec70
C04 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\formal_join_review_20261209\CODE_SHA256_COVERAGE_R2_UNSIGNED.txt | 39c21571c156fed037a3e3567c77ba87103dd22730fae4f9a3b5e92dfb29f43e
C05 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\formal_join_review_20261209\pc_launch_7b_coverage_r2_UNSIGNED.py | 2e51da0f948a2abf54c3c5397a2fa540b3df199cc3e2a6b5692cfe5436e19ebb
C06 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\formal_join_review_20261209\LABEL_JOIN_RELEASE_7B_COVERAGE_R2_DRAFT.md | ccbdd2d556eeeafbacfbbe6cc6da2553522337197e8ea61387fabf97578ee66c
C07 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\formal_join_review_20261209\REAL_BINDING_PC_AUDIT_COVERAGE_R2_DRAFT.json | 308cfb6c425c07b377f7cb3b1fb86c243c2a47ae8b917fcd45b16a6efe489460
C08 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\formal_join_review_20261209\REMOTE_COMMAND_COVERAGE_R2_DRAFT.txt | f4a54e51b06cb4e13836d8a78b2a561db2644178b156bb73b456957b8aba2449
C09 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\formal_join_review_20261209\ONE_RUN_PC_DISPATCH_COVERAGE_R2_DRAFT.json | dafda98db37e22d5ef67a136017a9d9c6956550a5612885d5e86dbb7c69048dd
C10 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\formal_join_review_20261209\COVERAGE_R2_LOCAL_COMMAND_READBACK_20261209.txt | e698b7faebf7e81f41cf2b68a55056d557e6285ed4c77b3e21f560fbf22596dd
```
