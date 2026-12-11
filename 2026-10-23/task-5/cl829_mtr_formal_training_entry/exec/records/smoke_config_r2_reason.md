# CL829 118 smoke retry

The first segment exited at the configuration validator with launcher exit 2 and no compute process afterward. The primary receipt is `smoke_118_segment-a/remote.txt`. Direct source values are in `smoke_config_v1_diagnostic.txt`. The inherited server-test schema requires the formal-only first-seed lineage field to stay pending and the disk floor to be a positive integer.

The new config uses the inherited pending marker and a positive 1-byte floor, the representable equivalent of relying on the fixed local quota. It uses a fresh output path and fresh trace names. The local reservation remains 8 GiB. The signed configuration, source, data, sample prefix, microbatch, accumulation, native attention, strict mode, GPU, checkpoint rule, and comparison criteria stay fixed. Validate the revised config with the same `entry_config.resolve` and `check_flow` before attempting the one smoke retry. The original files remain in place.
