# CL436 A r3 fixture setup correction

The first invocation passed the invocation and registry checks. It stopped while creating the first fabricated original shard, before entering the source inventory, extractor or adapter checks. The original traceback names the first original shard. The read-only diagnostic found its parent absent in the existing fixture output. The fixture had relied on the omitted r2 placeholder writes to create those directories.

The new fixture script explicitly creates each fabricated original ledger directory and uses a fresh fixture output path. Its comparison scope, expected values and single-field negatives are identical to the original plan. Only the local fixture preparation code changes. All three deliverable code files retain their original pinned bytes. Execute the revised fixture once and retain its output.

```text
original acceptance plan SHA-256: a38c49f12cbe4c60ca7069875c006ed31c251fd6298e29f9d78cfc00b674a685
diagnostic script SHA-256: 0317eac2bb07653bac895b2a82f554c2f29be22197addcc97e63423e6a398587
38ec4fb1b58620f83efa5f8ca0f6611bbe84af0e653021504ba9626d645c9ead  closure_fixtures.py
a8d8f11932a998dd1ad555d8c32758aff52b2c51827918f96894f380154772a5  closure_fixtures_r2.py
e9ba71602b30eaab14f8631048c64a38dd4ecf2aaffa892091f851c41eaa3764  FIXTURE_RUN_01.txt
ef5ab303474218fdb71941b40d653056bb10a6c209e2bbec8a5a8b79e82cb359  FIXTURE_PATH_DIAGNOSTIC.txt
01ceb60483213ddd08d5851f92530c2559b626490b6675d175a3052a58f06361  make_r3_diff.py
d1716e28296b2f9fbb7fde01e171a00721a96c9d7d30f3dbf4610d403cf63015  A_LOCAL_PREPARATION_r3.diff
a0970594be697b468ef925f066e99fadfc60f9cd5999461999f0abbfbc721674  FIXTURE_SETUP_r2.diff
```

