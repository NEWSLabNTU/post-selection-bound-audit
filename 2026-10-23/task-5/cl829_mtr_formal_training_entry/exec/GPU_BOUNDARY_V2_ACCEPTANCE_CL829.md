# CL829 v2 GPU runtime boundary acceptance plan

Tier 1 - A false pass could permit external writes or exercise the wrong GPU. Preserve every original attempt and refuse insufficient new evidence.
Action: none

The GPU boundary supplement authorizes this local candidate. A future attended smoke requires separate approval bound to the rendered request and config digests. The historical out-of-scope writes and older trace limitations remain in the existing inventory [C01][C02][N01].

| Property | Intended enforcement and evidence | Normal and single-field failure case |
|---|---|---|
| Task-owned files and early cache settings | The namespace receives relocated HOME/cache values before starting isolated no-site Python. Bind the two fresh output trees read-write, keep code/input mounts read-only and check effective mount flags/ancestor identities before starting the unchanged launcher. Audit resolved descriptors and restrict writes by path components [C03][C04][C05]. | Root-local relative output with a decoded descriptor passes. Replace the resolved path with an adjacent prefix or a symlink escape and refuse. Returning EEXIST for the original external cache also refuses [C06][N01]. |
| Task-exclusive named IPC | Bubblewrap creates PID and IPC namespaces. Back /dev/shm with a fresh private directory in the task root, verify its mount identity, record exclusive creation, links, users and removal, and verify the host backing directory is empty on exit [C03][C04][C05][C07]. | Fresh exclusive creation, own alias and own cleanup pass. Remove O_EXCL, unlink an unowned entry, or leave one owned name at EOF and refuse [C06][N01]. |
| Thread naming | The private PID namespace uses read-only procfs. The audit allows observed own-thread PR_SET_NAME and recognizes refused own-task comm access by trace PID/TID genealogy. A successful proc write is outside the controlled candidate [C03][C04][C05]. | Own thread name plus own comm refusal passes. Change only TID to a foreign value, or write a proc control file, and refuse [C06][N01]. |
| Character devices and assigned compute | Bind individually confirmed character nodes into a new device view. Check tuple of UUID, PCI and minor, and each node's major/minor before and within the boundary. Preserve driver ioctl records, post-run cleanup and before/after management settings. Sample actual compute by owned group across all cards. Device restriction does not decode opaque driver calls into device-level operations [C03][C04][C05][C07]. | Exact assigned node and registered shared driver channels pass scope classification. Wrong node type, unexpected node or successful unassigned GPU open refuses. A denied call to an unassigned node is retained as evidence. Driver ioctl disposition requires separate review [C06][N01]. |
| Trace and exit closure | Follow actual descendants from the first isolated Python exec through exit. Bind the trace, output and policy receipts and require full process coverage and clean shutdown. Unknown/unresolved mutations, unpaired system calls or missing exits block success [C05][C07]. | Complete tree and paired calls pass. Remove one child exit or replace a single operation with an untracked syscall and refuse [C06][N01]. |
| Science binding | Preserve the exact prior native segment apart from explicit new run identity, registration and destinations. Compare the complete config projection and re-bind source, config, packet and rendered program [C08][C09]. | Unchanged projection and exact rendered hashes pass. Change one precision field and refuse [C06][N01]. |

The target proposal is one attended RTX 4090 run on the same prior CL820 training subset (512 samples, eight microbatches of 64, accumulation 4, two updates, one epoch, seed 20261006, native v2 attention). Startup and steady-state timing may change from tracing and isolation, so these are scope validation records, with formal timing still open [C01][C07][C09][N01].

The outer controller uses the existing transport, begins with nvidia-smi, verifies missing destinations and exact input bytes, and stages only under the two new roots [C07]. It requires installed non-privileged bubblewrap and strace features. It keeps the foreground connection active, bounds the child to 400 seconds and responds to signals, timeout and broken-pipe observation by reaping the owned process group. PID namespace teardown and strace kill-on-exit protect the traced work. Preserve the first status, raw trace and any private backing entries. Missing tooling, unsupported namespace or FUSE behavior, GPU occupancy, failed mount proof or driver refusal stops the candidate before a pass. No installation or runtime fallback is part of the proposal [C03][C04][C05][C07][N01].

The assigned card must be observed under the run's own process group, and no foreign-card or remaining owned compute may be observed. Sampling has finite coverage. The device namespace excludes the old observed /dev/nvidia0 dependency. If CUDA cannot initialize without it, record the failure without exposing that device. Review the opaque ioctl records alongside bound code, process assignment observations and unchanged sampled management settings. The offline audit returns a provisional scope state for that review [C03][C05][C07][N01].

Target features and mount behavior require verification after approval. References [Bubblewrap project manual](https://github.com/containers/bubblewrap/blob/main/bwrap.xml), [strace process tracing and kill-on-exit](https://man7.org/linux/man-pages/man1/strace.1.html), [NVIDIA device minor and monitoring documentation](https://docs.nvidia.com/deploy/nvidia-smi/index.html).

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_closeout\SUPPLEMENT_CL829_GPU_RUNTIME_BOUNDARY.md | 03f77bc4ce5387086acc9e2f72a4197f1e0737d1dc978e92013a751f50c50a80
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\records\recovery_trace_inventory_r2.json | 7f8e56d98db1d9b94d815195f62e81c1aa4120c91dfa2c528b6212f62be98e83
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\gpu_boundary_v2_layout.py | 27d4e86ca8492676bf13b2e75ab6b64452a78c73d8ee9c5bc7d187af345d8116
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\gpu_boundary_v2_probe.py | 0eddd41e37c9239260e0bf5724182d175886d53c5a1a69f440ef364ca3564be1
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\audit_gpu_boundary_v2.py | 9a0956a65b29314af493a7e1c6bdb9c330fc70243b1fd87021237b5cbfe02209
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\check_gpu_boundary_v2_local.py | ee26faead91873d31821843e263020d7c4bcb16a1fa7a65410e0a5562d45bbe3
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\gpu_boundary_v2_target.py | f962d3e9d1feb5540761586dfd8c1e9d5a088356ec5144663f0f2dbffb70f56f
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\prepare_gpu_boundary_v2.py | d7ec1dc925e72c7243aa55307e8cf8d8e8fd3af010f36d6df56b94d048a8ea98
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\records\formal_basis_118_r2\base_config.json | c3446f602e9bf60c59b6a87d76c544b23380a9ec2c89116c0b3da724c84fc21c
N01 | nocode | Proposed constraints, expected cases and explicit remaining limits of this candidate
```
