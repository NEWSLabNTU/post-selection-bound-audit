# CL770 positive-control training coverage

The 243 count uses the P1 training source index, CL107 formal job and root records and verified training manifest entries. Cohorts are the registered X and Y vehicle numbers. For each cohort, retain a recording only when its own arm excluded it and the other arm retained it. Provide candidate counts and exclude dates removed in both arms. Verify all 705,832 training-provenance rows were read. Never count a data shard or recording as a window.

An eligible window has an individually bound scene, an H5 target whose center identity equals scene ego, a matching anchor, 21 valid historical frames and 30 valid evaluation frames, matching scene and H5 validity masks and 51 finite increasing timestamps. A fabricated all-valid window passes. A one-field H5-mask change causes authority disagreement and a matching invalid future frame remains ineligible. Count unique recording/anchor keys. Output coverage tallies and estimates only.

Apply the registered seed's 2,915 windows, 1,688,922 actions, 12,452,154,388 bytes and 35:47 ledger baseline per arm. These are historical workload estimates applied to both arms. The request does no training, scoring, cache or ledger construction and opens only the proven training paths.
