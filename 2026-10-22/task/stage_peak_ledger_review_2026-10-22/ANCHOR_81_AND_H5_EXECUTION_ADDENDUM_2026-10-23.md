# Anchor trial and native H5 execution addendum

The earlier anchor completion report correctly recorded that a normal `BaseDataset` import failed because UniTraj's package initializers eagerly imported the optional `natten` model dependency. Subsequent static inspection established that this dependency is not called by the dataset preprocessing or HDF5 writer. An isolated loader therefore registered only namespace package search paths pointing to the real vendored `unitraj/` and `unitraj/datasets/` directories. Python then loaded the unmodified real dataset modules from disk. No `natten` API, tensor operation, or placeholder implementation was injected; the repository and environment were not modified.

## Native AutoBot HDF5 engineering baseline

- Status: complete; writer exit 0 and benchmark exit 0.
- Fixed source reservoir: 1,024 ScenarioNet identities from the predeclared four pilot recordings.
- Native writer stopped at completed 32-source chunks after 96 source scenarios yielded 1,334 native target samples.
- Fixed read fixture: lexicographically first 1,024 native output keys.
- Layout: 3 HDF5 files, 1,334 groups, 29,348 datasets; native h5py contiguous/uncompressed dataset layout.
- Cache tree: 914,648,715 logical bytes; 914,673,664 allocated bytes; maximum file 319,721,472 bytes.
- Writer workers: 1. Reader workers: 1. CPU-only; no model forward or training.
- All three writer admission checks retained more than 8.402 TB free, above the 4 TB checkpoint.

Three advisory-cold requests processed 1,024 samples at 136.71, 129.43, and 142.51 samples/s (about 702.9–706.8 MB process read bytes per pass). Three immediate repeats processed 1,024 samples at 496.62, 503.78, and 496.95 samples/s with zero reported physical `read_bytes` in the measured processes. `POSIX_FADV_DONTNEED` is advisory, so the first numbers are request-conditioned measurements, not proof of cold-cache hardware throughput. These values do not estimate model training time.

## Remaining item

The dedicated 15-overlap, same-anchor old-vs-new comparison after actual UniTraj preprocessing has not yet been executed. The namespace-loader result shows it is technically feasible without installing `natten`, but it still needs a purpose-built mapping that assigns the old scene's correct `starting_frame` for the registered anchor and compares target-centered trajectories, masks, identities, and map polylines. No equivalence claim is made pending that run.
