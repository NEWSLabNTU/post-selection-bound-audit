# K bounded-bracket operational-fix execution request (UNAPPROVED)

Status: LOCAL VERSIONED FIX; FRESH CLAUDE OPUS 5.5 PASS REQUIRED BEFORE EACH SERVER ACTION.

- Root cause: the shared extraction-era role validator expects `role_freeze.sha256`, while the authorized input-only K policy binds the identical SHA at `input_only_K.control_sha256.freeze`.
- Fix: `formal_k_boundary_v7.py` creates a validation-only projection from that authenticated K field and runs the unchanged shared role validator. `k_select_worker_v4.py` reuses the roles returned by the corrected K gate.
- No role, K rule, threshold, data scope, contract, or preregistration field changes.
- Remote root: `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/k_bracket_real_v2_20261106` (must not already exist).
- Roles remain D0/A inputs only; no B, targets, DB, map, exclusions, GPU, A4, or training.
- Upload and read are separate one-shot actions; no retry, cleanup, reconnect, or threshold relaxation.
- Upload plan SHA-256: `a9dab94b1ef93c340780dec0b5b38d9b3666fc2a0a66a61c43b1b559bbb24a89`
- Read plan SHA-256: `d3e0210b4f74ed001304834195ef08f8c8ff57cfec537df57cb8016d20eca01d`
- Spec SHA-256: `44613867a7b67fbc5b6825ca2bb092364e5420453b32b335bf6985652e6527a6`
- Control policy v2 SHA-256: `ae4a58b57f1149828193ed441785c3a3a189a70b206dcef8960da02890c489c9`
- Control request v2 SHA-256: `7ec21c6997ed4ae2af3696a26864da201c9104b367c449fa804a77522d041590`
- Standing authorization SHA-256: `379a32e23899f960aea8917b189209fb0b9f4e4f756614fd0318932cb2b22fff`

Exact runner commands use `k_select_runner_v4.py` and are authorized only after fresh Opus PASS is bound in the approval JSON.
