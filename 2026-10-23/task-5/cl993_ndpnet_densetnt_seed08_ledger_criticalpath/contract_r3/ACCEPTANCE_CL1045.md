# CL1045 verification plan
Checker tools/check_and_bind_cl1045_r2.py SHA-256 56579d53219619a35017b3536a76798821fc7a7dc1e2a117202baa6436f9f7ad.
B1/B3: bind the two verified original source files only; compare optimizer, target-rate roster and proposal section identity/counts. Expected case: 1e-3 equals 0.001. Single-field violation: altered learning rate fails before candidate creation.
B2/B5: remove only added annotations and compare candidate body against CL1043 exactly; verify unchanged R1 digest. Expected match: body differs only in three tagging rows. Single-field violation: changed non-tag byte fails byte comparison.
B6: use official unmodified v6 against the resulting candidate SHA and preserve all receipts.