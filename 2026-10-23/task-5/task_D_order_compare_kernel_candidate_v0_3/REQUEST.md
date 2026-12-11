# v0_3 local launch candidate; server execution pending

This revision changes only the local public-host-key selector, explicit UTF-8 JSON reads, and local execution recording. No server authorization is granted by this package. APPROVAL_PENDING.json has false flags. LOCAL_TEST_FIXTURE approval records are local evidence only, and the launch recorder rejects records marked fixture_scope/test_only.

The underlying V1-V8 code, nine fixed scopes, resource limits, stimuli, lifecycle and report protocol are byte-identical to v0_2. Validation still stops at its first error. No scope was created in the prior two failed launches. Actual scope absence remains a future server preflight check, not an assumption made by this preparation.

## Public key selection

The registered host is thsxw@10.4.42.243. The only selected key type is ssh-ed25519. The fixed fingerprint remains SHA256:byleXj0cb66aHD3OHjb/lQ181pSSKDxVNyxCYEQv2gc. Normal RSA/ECDSA public records are not part of that fingerprint set. At least one ordinary ed25519 record is mandatory; every selected ed25519 fingerprint must equal the fixed one. Duplicate identical ed25519 entries are permitted. Normal trailing comments are ignored. Truncated records, illegal base64 and all unsupported marked records, including @revoked and @cert-authority, reject. No key is added, deleted, replaced or downloaded.

The actual SSH argv remains BatchMode=yes, StrictHostKeyChecking=yes, HostKeyAlgorithms=ssh-ed25519, ConnectTimeout=5, no TTY, the existing identity pathname and known_hosts pathname. The private key contents are never read by these scripts. The public lookup is local ssh-keygen -F 10.4.42.243 using the configured known_hosts. Server identity is not claimed to have been established by local parsing alone.

## Future command; not executed

Use the same local Python3.9 interpreter shown in PREPARED_COMMAND.json with -B -S launch_once.py --execute. The wrapper reads a future separately authorized USER_EXECUTION_APPROVAL.json, which does not exist in this candidate. It must bind this new FILES.json; the older user approval and local fixtures do not authorize a server launch of v0_3.

The output is task_D_order_compare_kernel_candidate_v0_3/execution_v0_3_attempt1. Existing output is rejected without overwrite or resume. The wrapper invokes the real validation_entry.py with this root's approval/transport paths. It records raw bytes, exit status, incomplete output and unknown exit status if communicate times out. It sends no cleanup signals and does not retry on a timeout. The candidate's own original scope lifetime rules remain unchanged.

## Unchanged remote scope

Fixed cases: V1,V2,V3,V4,V5,V6,V7_SUPERVISOR,V7_DISCONNECT,V8. Scope names still end in 4bfb057bdf344c01931afe5bac661af1.scope. Each case's first external operation is nvidia-smi. The bound remote interpreter remains /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -I -S -.

Memory8GiB, swap0, tasks64 including threads; V4 separately512MiB. Own single-CPU affinity is selected from the actual allowed set and is not a hard CPU quota. Private /tmp256MiB and /dev/shm16MiB. Case budget60s, parent55s, scope45s/stop5s, whole round600s. Landlock ABI>=3 with REFER/TRUNCATE, private fixtures only, controlled namespace cleanup only. No system setting changes, no unrelated processes, no private key read, no shared-map write probes, no new framework. The exact existing case implementations define the retained stimuli and evidence rules.

V8 still requires actual received lengths/SHA/final frame, with no reverse ACK. Raw output or a zero exit does not by itself establish native-case acceptance. Real comparison remains BLOCKED_NOT_RUN; H5 and training are not authorized.

## Current local acceptance boundary

Parser tests use the three actual captured public matching records and independent negative mutations. Recorder tests include a real lightweight local child exiting1, a mocked spawn error and mocked communicate timeout. The true validation_entry.main observation uses actual Python3.9/cp936, actual ASCII transport config, a clearly named LOCAL_TEST_FIXTURE approval bound to this manifest, actual manifest checking, actual source packaging and actual local ssh-keygen. Only validation_entry.transport is replaced; it records argv/payload then raises STOP_BEFORE_SSH. Audit events record process creation. No ssh.exe connection or kernel case is permitted during this local observation.

These local results do not establish any V1-V8 Linux effect. No automatic server execution follows them.
