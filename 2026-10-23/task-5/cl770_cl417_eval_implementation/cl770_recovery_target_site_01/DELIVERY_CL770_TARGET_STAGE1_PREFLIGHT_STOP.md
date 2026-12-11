# CL770 target Stage 1 preflight stop

Tier 1 - generated CPU preparation. The environment selection remains recoverable before shipment.
Action: none

**Disposition** STOP AT SITE PREFLIGHT. SSH #5208 connected to 241 from 10:16:46 to 10:16:47 Asia/Taipei on 2026-12-02 and returned remote rc 24. The read-only dependency gate refused progression. The original foreground receipt and both streams were verified against the preflight script and receipt digests. [C01][C02][C03][C04][C05]

## Step 0 and site results

The exact dispatch, its current PASS receipt and references C01 through C06 matched. All 72 locked payload entries matched locally. Earlier CPU lock evidence put the other proven NumPy/h5py interpreter beneath `/mnt/evo`, outside the current read scope and launcher admission. The earlier system probe had already observed an unavailable h5py. The gate allowed for an unsuccessful live preflight and did not attest a usable interpreter. We tested the already known in-scope system candidate and did not inspect the out-of-scope environment on the server. [C01][C06][C07][C08][N01]

| Property | Observation | Disposition |
|---|---|---|
| Site identity and scratch | `newslab-server-241`, `thsxw`, UID `1000090`. Available bytes 36,924,801,024 against the 536,870,912-byte minimum. Both named case roots and their parent were absent at the sample. | Pass. [C03] |
| GPU metadata | The first command was the read-only GPU sample. GPU0 free 29,290 MiB and GPU1 free 27,151 MiB. Both utilization readings were 100%. | Sample only. No device allocation. [C03][C05] |
| Bound system interpreter | Canonical `/usr/bin/python3.10` and launcher-compatible `ENV_ROOT=/usr/bin`. Python 3.10.12. Both views used isolated Python and empty `CUDA_VISIBLE_DEVICES`. | Identity and CPU flags recorded. [C03] |
| Outside dependencies | NumPy 1.21.5 and Torch 1.8.0a0 loaded at their system origins. h5py and OmegaConf were unavailable. Outside environment command rc 22. | Refused. [C03] |
| Read-only namespace | `/usr/bin/bwrap` created distinct PID, mount, network and IPC namespaces. The interpreter and the named substitute mount reported read-only. The private device view exposed no NVIDIA nodes, and the account home was absent inside. | Isolation facts passed on the in-memory probe. [C03][C05] |
| Inside dependencies | h5py and OmegaConf were unavailable. Both NumPy and Torch failed to import with `libblas.so.3: cannot open shared object file`. Inside command rc 22. | Refused. Root cause of the absent library in this projection remains unverified. [C03] |
| Payload and generation | 72/72 hash-verified on the PC. Stage 1 stopped before package upload, scratch creation or either generate invocation. | No remote generation, H5 stat token, campaign draft or later branch evidence was produced. [C05][C06][N01] |

Continuation depends on a separately bound in-scope interpreter whose four dependencies load under a launcher-compatible read-only projection, or on a reviewed revision of the scope and launcher binding for the existing external environment. The previous CPU evidence for that external environment establishes NumPy and h5py only. Its Torch, OmegaConf and isolation would still require an in-scope preflight. [C01][C08][N01]

## Bound inputs, command and retained evidence

The exact request and the observation/expectation plan were hashed in `records/preflight_freeze.json` before execution. The wrapper invocation was the single authorized front-facing call below. The wrapper process returned 0 and the actual SSH receipt returned 24. The inner probe returned synchronously through `timeout` and `bwrap`; the request contains no detached command and created no case tree. The raw server stderr is empty; package diagnostics are in stdout. There was no repeat call. [C02][C03][C04][C05][C09]

```text
python cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script cl770_cl417_eval_implementation/cl770_recovery_target_site_01/preflight_241.sh --timeout 90
```

| Role | Files and scope |
|---|---|
| Prerequisite | The current dispatch/receipt, earlier delivery/plan/gate, unchanged launcher and generator, and exact 72-member manifest support authorization and local payload identity. [C01][C06][C07] |
| Background | The exact prior CL770 CPU interpreter lock and SSH #5129 stdout supplied the canonical candidate. They were treated as historical evidence. [C08][C10] |
| Tool | The existing `ssh_log.py`, saved `preflight_241.sh`, and `verify_stage1_preflight.py`; the latter checked the exact payload and original #5208 receipt. Local Git Bash initially failed at the Windows sandbox object-access boundary. The same syntax check passed with the elevated tool invocation before the one remote preflight. [C05][C06][C09][N01] |
| Raw remote records | `cl131_post_seed2_tools/phase_b/ssh_log/5208_10.4.42.241`, containing the original request, stdout, stderr and meta. Scope covered GPU metadata, named root metadata, and the specified system interpreter and private views. [C02][C03][C04][C05] |
| Command scan | Reviewed the single frozen request and its received copy. It contains the foreground GPU query, identity/disk/root metadata reads, imports and the private in-memory projection. No upload/extraction, filesystem cleanup, process-directed signal command, package install, alternate host or rerun appears. Local writes were limited to the preparation directory and the existing wrapper receipts. [C05][C09][N01] |

```claims
C01 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_target_prep01/DISPATCH_CL770_TARGET_STAGE1_APPROVED.md | 047b96cc9d475e007194d7c809813b3917aea181842dcaa261e5bf9934bbb18a
C02 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5208_10.4.42.241/meta.json | 2b245c9251a278ac1f2413fb60a8e17e0ab950936397aa4922719ae7b86445a4
C03 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5208_10.4.42.241/stdout.txt | bd35b93adcd2ac60a21531d5274d4b92bb3b2ec93ba97e473bfc06924edc4b7e
C04 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5208_10.4.42.241/stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C05 | sha | cl770_cl417_eval_implementation/cl770_recovery_target_site_01/preflight_241.sh | c73f1b59cacaaeb0bebbe8f13c65657c4bd8215292404e44100ce223ced00ac8
C06 | sha | cl770_cl417_eval_implementation/cl770_recovery_target_site_01/records/local_package_check.txt | 698c2af665b79ce5333d36cec05f40e6d660f81df528a099cc605479a9ff3db4
C07 | sha | cl770_cl417_eval_implementation/cl770_recovery_target_prep_01/TARGET_241_CPU_PLAN.md | b4ed7266d83d11c9685259215607274352b8cdc3b5436d2e6aee34ab23f8fb68
C08 | sha | cl770_cl417_eval_implementation/cl770_real_entry_integration_01/IMPLEMENTATION_LOCK_REAL_ENTRY_01.json | 08f06bd47bb35f20b73e23262e628f85c72bd30cdf6c80860d732eb4d26764cc
C09 | sha | cl770_cl417_eval_implementation/cl770_recovery_target_site_01/records/preflight_freeze.json | 7389c1131dcf6ddb82e9cd70e4566273cb60b4f0966ab0378ff48a8b146747ba
C10 | line | cl131_post_seed2_tools/phase_b/ssh_log/5129_10.4.42.241/stdout.txt | 14 | contains "python3_command=/usr/bin/python3"
N01 | nocode | Dispatch scope, bounded next condition, and actions not carried out in this stage.
```
