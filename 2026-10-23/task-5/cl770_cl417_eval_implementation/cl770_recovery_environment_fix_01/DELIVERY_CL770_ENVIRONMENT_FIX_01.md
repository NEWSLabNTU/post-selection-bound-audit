# CL770 project environment and launcher revision

Tier 1 - the environment draft remains reviewable before the generated rehearsal.
Action: none

**Disposition** PROJECT ENVIRONMENT PREFLIGHT PASS / LAUNCHER REVISION READY FOR REVIEW. The live 241 read-only probe closed with remote rc 0. The Stage 1 payload and generated branches remain pending authorization to proceed with the new launcher. [C01][C03][C04][N01]

## Step 0 and scope

The supplement and current PASS receipt matched. Previous stop inputs and original 5208 receipt matched their bound digests. The system interpreter's missing packages and failed system BLAS import were established by 5208. The earlier project interpreter was evidence for locating the exact environment only. No earlier evidence established four isolated imports. The new read-only probe used the exact newly admitted project environment. [C01][C02][C03][C05][C06]

## Live result and observation table

SSH #5209 ran from 10:31:14 to 10:31:22 Asia/Taipei on 2026-12-02. The live sample was 10:31:15. The foreground outside and inside commands both returned 0. Raw stderr was empty. The raw request and both stream digests were checked against the original log and frozen plan. [C03][C04][C07][C08][C09]

| Property | Actual observation | Scope |
|---|---|---|
| Interpreter | Canonical `/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10`. The Python SHA starts with `181f1035a41f`. Prefix, binary digest and isolated CPU flags agreed across both views. | Live check. The observations contain the full digest. [C04][C10] |
| NumPy, h5py, Torch, OmegaConf | Actual loaded versions were 2.2.6, 3.16.0, 2.11.0+cu128 and 2.3.1 respectively. For each, origin, loaded location, version, distribution and package entry SHA agreed inside and outside. Loaded package paths lie within the exact project environment. | Live check. [C04][C10] |
| Isolation and libraries | Distinct PID, mount, network and IPC namespaces, empty CUDA visibility and no GPU device nodes. The project environment, interpreter and substitute named input projection were read-only. The one project mount was the allowed environment. Inside the view, 105 project and nine standard system shared-library mappings were seen, with no unexpected or writable library path flagged. | Live check of the in-memory projection. Future case/control/input mounts remain unobserved. [C04][C10] |
| BLAS link metadata | The system `libblas.so.3` name points through `/etc/alternatives` to the system OpenBLAS library. That chain traverses a path absent from the old projection, consistent with the failed lookup in the prior probe. The project probe imported all four packages without projecting that path. | No added system projection in this draft. [C04][C05][C11] |

## Minimal local revision

The candidate adds one literal project path to environment admission. Its executable must be the canonical `bin/python3.10` with the live interpreter SHA. The existing exact environment read-only bind covers this path. The byte comparison limits the change to environment admission and that executable check. CUDA visibility, private devices and network, input mounts, mode commands and foreground time limits retain their existing bytes. [C10][C11][C12]

The 72-entry manifest draft changes one digest, `run_generated_target.sh`. The remaining 71 entries were rehashed against the original manifest. The original launcher, manifest, production code and generator are retained. Bash syntax and eight local lexical admission cases passed. The lexical check exercised the exact environment, four scope negatives, and the three prior prefixes. It did not run the launcher. [C11][C12][C13][C14]

## Frozen call and reading roles

The saved plan and tool hashes precede the wrapper start. The single 241 call is recorded in the raw receipt. The first remote command was the read-only GPU query. The command scan found metadata, imports and in-memory namespace construction. The named project environment and specific BLAS symlink metadata were read. Local writes were the new draft directory and the existing wrapper's receipt. The request contained no payload upload, filesystem cleanup, environment write, other host or case creation. [C03][C07][C08][N01]

```text
python cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script cl770_cl417_eval_implementation/cl770_recovery_environment_fix_01/probe_project_environment_241.sh --timeout 90
```

| Role | Evidence |
|---|---|
| Prerequisites | Bound supplement, current PASS, prior stop raw and original launch/manifest sources. [C01][C02][C05][C06][C11][C14] |
| Live originals | `cl131_post_seed2_tools/phase_b/ssh_log/5209_10.4.42.241` with request, meta and streams. Verified observations are in `records/environment_observations.json`. [C03][C04][C09][C10] |
| Tools | Frozen plan/probe, existing SSH wrapper, saved receipt verifier, draft builder and local admission checker. Their outputs are held in the new directory. [C07][C08][C12][C13][C15] |
| Pending after this supplement | Upload of the reviewed payload, live case mounts, both foreground generate calls and generated Stage 1 readbacks. Separate approval still governs later production phases. [C01][N01] |

```claims
C01 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_stage1_stop/GATE_AND_SUPPLEMENT_CL770_ENVIRONMENT_01.md | ee6f40be02ee925bdf32463f9133f159ba30dffa25a384a64a77056d22dccbe3
C02 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_stage1_stop/CLAIMS_GATE_AND_SUPPLEMENT_CL770_ENVIRONMENT_01_2.txt | ec3a4474359dd0d6d7e244e9b8451ea8e6690091d3e87aa876b01c03724a8fcc
C03 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5209_10.4.42.241/meta.json | 0c964216fdf799c988e0c6ca0c1321776e77903a07eb605a3fba8b1339b7bbdb
C04 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5209_10.4.42.241/stdout.txt | 7aadc6ff2b64f72a5817cd564d5bee93bf99165f51e7305ea23b6e09f6bf5dda
C05 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5208_10.4.42.241/stdout.txt | bd35b93adcd2ac60a21531d5274d4b92bb3b2ec93ba97e473bfc06924edc4b7e
C06 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5130_10.4.42.241/stdout.txt | a1e81fe279f63cd41b04e1cfb7f809a26a888020e894328e31969064151c53ae
C07 | sha | cl770_cl417_eval_implementation/cl770_recovery_environment_fix_01/records/environment_probe_freeze.json | 4c8289612bb0f44253c6119a13a94dd85eb3e96bff5b73bc510309f616cf6e29
C08 | sha | cl770_cl417_eval_implementation/cl770_recovery_environment_fix_01/probe_project_environment_241.sh | 5d10b2c8392dec11eef8fe6e2908cb7c6db4f2e10691f1bc440dd068d1b7b3a6
C09 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5209_10.4.42.241/stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C10 | sha | cl770_cl417_eval_implementation/cl770_recovery_environment_fix_01/records/environment_observations.json | c2e47f0f3527891ce7f3a2dd6fe601425db5504bade500122206d51fd9646a51
C11 | sha | cl770_cl417_eval_implementation/cl770_recovery_environment_fix_01/launcher_environment_01.diff | 140c35e894db7c028eae37999a4b7f76cebbb5a663c55ab3b8d8cfd2d0197620
C12 | sha | cl770_cl417_eval_implementation/cl770_recovery_environment_fix_01/records/launcher_draft_check.txt | 84ead5e498bc4c964cea4288f58b642be497b77c3da9af86ec76eedd7e512cd8
C13 | sha | cl770_cl417_eval_implementation/cl770_recovery_environment_fix_01/records/local_admission.stdout.txt | 750d1af8f32b5c8a97b4f3452133c2cd0f46aee26c6fba782c5264abe8cbcaee
C14 | sha | cl770_cl417_eval_implementation/cl770_recovery_environment_fix_01/TARGET_PACKAGE_ENV_FIX_01.sha256 | b24948eafcf92ed1d4d99aa899e83b5b878f9b6a6cdc2bbb634d65a7fe73da41
C15 | sha | cl770_cl417_eval_implementation/cl770_recovery_environment_fix_01/records/verified_environment.txt | 7f93b6bf80913eee047f7071d9f7c0da21613895df27eea0d5cb927cc1467b0b
N01 | nocode | Bounded scope and work that remains pending under separate approval.
```
