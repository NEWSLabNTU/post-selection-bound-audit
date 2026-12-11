# K bounded-bracket operational-fix execution request (UNAPPROVED)

Status: LOCAL VERSIONED FIX; FRESH CLAUDE OPUS 5.5 PASS REQUIRED BEFORE EACH SERVER ACTION.

- Root cause: the shared extraction-era role validator expects `role_freeze.sha256`, while the authorized input-only K policy binds the identical SHA at `input_only_K.control_sha256.freeze`.
- Fix: `formal_k_boundary_v7.py` creates a validation-only projection from that authenticated K field and runs the unchanged shared role validator. `k_select_worker_v4.py` reuses the roles returned by the corrected K gate.
- No role, K rule, threshold, data scope, contract, or preregistration field changes.
- Remote root: `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/k_bracket_real_v2_20261106` (must not already exist).
- Roles remain D0/A inputs only; no B, targets, DB, map, exclusions, GPU, A4, or training.
- Upload and read are separate one-shot actions; no retry, cleanup, reconnect, or threshold relaxation.
- Upload plan SHA-256: `766dd3f02fefae95113616f4ba445c1657b9a07b847865efdc4d6e52bb45635a`
- Read plan SHA-256: `c77dd129ca5742ed5bc7db5594643e6417eb9e19db508d842deaa35110f8b956`
- Spec SHA-256: `8dd3c3e2f3eb1f75ce10cd012041bfea8d549046d4b71744c58afcf6fb742821`
- Control policy v2 SHA-256: `ae4a58b57f1149828193ed441785c3a3a189a70b206dcef8960da02890c489c9`
- Control request v2 SHA-256: `7ec21c6997ed4ae2af3696a26864da201c9104b367c449fa804a77522d041590`
- Standing authorization SHA-256: `379a32e23899f960aea8917b189209fb0b9f4e4f756614fd0318932cb2b22fff`

Exact runner commands use `k_select_runner_v4.py` and are authorized only after fresh Opus PASS is bound in the approval JSON.
