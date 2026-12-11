# CL787 Stage A Wayformer ledger

Stage A's executable example is the synthetic suite. Run it from this directory with `python -X utf8 -B test_stage_a.py --scratch <new-local-directory>`. It uses NumPy and CPU PyTorch, creates its own stand-in epoch-150 checkpoint, and preserves the generated artifacts for inspection.

The core interfaces are in `wfledger.history`, `adapter`, `ledger`, `packing`, `scoring`, and `preflight`. An approved caller supplies the native history-only Wayformer pool and its manifest/config/source digests. The existing Wayformer training source at `wayformer.py:160–178` establishes the tensor assembly. The adapter calls the feature-only internal forward and applies the upstream softmax after it.

The two ledger directories have separate headers and immutable, indexed NPZ window shards. The packing comparison writes a row per action plus a digest-bound receipt. A `hold` or `investigate` receipt cannot authorize scoring in this package. Each scoring directory starts with an access record and uses separate receipts for formal scores, formal radii, certificate scores or failure, and certificate radii. A line without a passing receipt is an incomplete artifact.

The cache accepts projected native history rather than importing the raw ScenarioNet runtime. A Stage B release still has to bind the history producer, checkpoint factory/config/source, ordered window manifest, H5 identity, speed list, and the authorized access principal and split. The exported scoring entry accepts a generated synthetic source. There is no production unlock or read of source labels in Stage A. Existing CL131 and registered artifacts are external read-only references.

The radius proof and its scope are in ERROR_RADIUS_CL787.md.
