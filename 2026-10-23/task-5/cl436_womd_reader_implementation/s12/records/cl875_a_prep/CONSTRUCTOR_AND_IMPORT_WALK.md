# CL436 runtime setup disposition

## What the retained receipt establishes

The retained on-host constructor transcript is `s12/records/SSH_r17_unitraj_constructors.txt`, authenticated by the dispatch. Its companion is `s12/records/X05_constructors.txt`. The observed module hashes for the three relevant source identities were:

```text
base_dataset.py                 c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3
autobot_dataset.py              620f04d3a80dbb66d6c17bd49f2ec09a80d3c735a2034c20392e14e7b8084a41
window_candidates_stage0_v2.py  8c81801cd462d8abd225dd48d3ee1fc49b9c6ded217fa1919ee0fa87739b1fa1
```

AutoBot lines 6–7 delegate to BaseDataset. BaseDataset lines 28–37 select the configuration's `val_data_path` entry in validation mode, assign flags and fields, create an empty list and dict, and dispatch `self.load_data()`. The matching Stage0 source lines 45–47 override that method with `pass`. At the recorded class identities, the constructor body itself does not enumerate that configured path or populate the cache. A configuration lookup can still resolve an OmegaConf interpolation. The receipt establishes the body and virtual dispatch. The YAML values, resolvers and actual launch-time module identities were outside the receipt.

## Call sequence and placement

| Dependency or operation | Producer and caller | Proposed disposition |
| --- | --- | --- |
| Exact annotation existence | Candidate `seed_main.run_seed` passes the verified annotation path and grant to `launch_history.annotation_exists` after release verification. The prior provider checked it in `_prepare`. | Allow the exact designated metadata operation with intent and result in the external history. Keep annotation content open in `RealProvider.annotations`, after the single scan. |
| Stage0 module and import paths | Candidate `provider.py` functions `_prepare` and `scan`. Stage0 lines 21–42 prepend UniTraj and MetaDrive, read and digest-check ScenarioNet `common_utils.py`, execute the path-loaded ScenarioNet `__init__.py`, synthesize the dataset package path, import Torch, NumPy, OmegaConf and AutoBot, and digest-check BaseDataset. | Review the full source and runtime closure in a later scoped binding. Keep unresolved imports after the durable real-access record in the candidate. Nothing in this delivery authorizes a real import probe. |
| BaseDataset and AutoBot construction | `provider._prepare` loads `unitraj/configs/config.yaml` and `unitraj/configs/method/autobot.yaml`, merges the method, overrides the reader keys, then calls `ST.Stage0Dataset(conf, is_validation=True)` and assigns frame 0. Stage0 lines 102–111 corroborate the config sources and override family. | The constructor body can be considered label-free once the class bytes, validation-path scalar, resolver behavior and import closure are bound. The candidate keeps compute setup after access because those bindings are open. |
| Annotation protobuf | `provider._prepare` takes `proto_dir` from the verified annotation metadata, checks `causal_labels_pb2.py`, prepends its directory and imports `CausalLabels`. | Bind the exact generated module and import closure separately. A proto directory overlapping a protected root blocks an earlier import walk. Keep setup after access in this candidate. |
| First real converted scene and annotation bytes | `provider.scan` commits the exclusive run entry and completes setup before opening the first bound scene. `provider.annotations` opens and authenticates the bound annotation after the scan. | A failed durable write prevents setup and any source opening. A setup error after the write consumes the attempt even when the first scene was never opened. Review this placement consequence before formal use. |
| Stand-in seed imports | Routine hooks, `bound_modules`, feature preflight and Projection Sign core precede the provider. Item 12, Arms and Noise load the later modules listed in r6 C, with search-path effects from scorer, frozen code and CL298 helpers. | `import_walk.py` reproduces the seed import checkpoints under an audited stand-in process. The approved expectation must bind the full loaded module identities and search order on the intended interpreter. |
| Stand-in joint imports | The joint module loads release identities at thresholds, then the frozen CL172 analysis, Step 1a, Item 11, Readings and the Projection Sign joint core. The frozen CL172 module adjusts the search path. | Use a separate joint expectation and bound wording. Probe the conditional readings import as a possible path, then report actual coverage from seed gate outcomes. |

## Outstanding binding and limits

For a later real-use review, the runtime owner needs to supply the exact `real.stage0_code`, `real.unitraj_root`, both YAML inputs, the identity and resolution of `val_data_path`, ScenarioNet `common_utils.py` and `__init__.py`, MetaDrive, the generated proto and its imports, the interpreter, package and native-library identities, and the complete newly loaded modules by phase. Protected-root declarations must be canonical, with no hidden alias into an approved inventory. These are scoped requests for future evidence. The local fixture uses a fabricated module and a mocked durability fault; it establishes the checker and boundary behavior only.
