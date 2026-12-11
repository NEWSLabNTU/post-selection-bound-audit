# Dispatch: Codex writes the execution specification for the noise controls (CL286) (fresh session)

Open a fresh Codex session. Paste only the text below the line.

---

You are asked to write a task specification and a task brief that another agent (Claude Code) will execute on a lab server. You write documents only: you do not run anything, connect to anything, or write analysis code. The experiment is already defined by a frozen registration; your job is to turn it into instructions that can be followed literally against the existing scripts, after reading those scripts yourself. A reviewer will check your documents line by line against the same scripts, so every statement you make about a script must carry the file and line it rests on.

## What to read

All paths are under `D:\Codex\2026-10-23\task-5\`. You may read the files and folders listed here and nothing else. Do not search the disk, do not open other folders, do not connect to any server, do not run code other than computing SHA-256 values.

The definition (check the SHA-256 first; stop if it differs):

1. `cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md` — `b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79`. Sections 1 to 3 and 5 are what must be implemented; section 7 (the second dataset) is out of scope for this task.

The scripts the experiment must bind (read them fully):

2. Folder `cl131_post_seed2_tools\tools\cl131\` — all twelve `.py` files (hashes in `cl286_noise_controls_execution\SHA256SUMS_cl131_tools_local.txt`). These build action tensors (`semantics.py`), run the ledger (`ledger.py`), load the model (`model_adapter.py`), read the cache (`cache_build.py`) and score against truth (`scoring.py`).
3. `cl189_cross_seed_wrappers\wrap_cl168.py` and `cl189_cross_seed_wrappers\WRAPPER_BINDING.md`.
4. `cl168_cross_seed_s2_s3\cl168_cross.py`.

How the formal runs these controls must match were actually executed (read what you need):

5. Folder `cl182_seed1_scoring_store_b6\` — the brief `PROMPT_CL182_seed1_scoring_store_b6_v5.md`, the report `REPORT_CL182.md` and the shell scripts: how one seed's ledger was scored, how the descriptive tables (the "T1_B1" file that the wrapper reads) were produced, with which paths and unlock files.
6. Folder `cl183_seed1_cross_seed_and_slices\` — brief and report only: how the wrapper was called for the cross-seed pairs.
7. `cl253_swap_information_final_and_cg_f1\code\config_real.json` — current server paths of the three seeds' caches, ledgers, unlock files and tools.
8. `cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md` — the format of an access-log entry (the last two entries are enough).

Models of form and tone for your two documents (do not copy their content):

9. `cl268_womd_training_ego_bias\SPEC_CL268_v1_1.md` and `PROMPT_CL268_v1_1.md`.
10. `cl279_womd_analysis_port\SPEC_CL279_v1_1.md` and `PROMPT_CL279_v1_1.md`.

## What to write

Write in Chinese, in the style of items 9 and 10, into `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\`:

**A. `SPEC_CL286_v0_1.md`** with these parts:

1. Purpose and scope: N1, N1b and N2 of the frozen registration on the three nuPlan seeds (20261006, 20261007, 20261008), development split only.
2. Data and bound code: for every file the executor must use, the server path (from item 7 or the formal-run records), what it is, and the SHA-256 where a local copy exists. Where a path or hash cannot be determined from the files you were given, write "待核" and say what the executor must check read-only before starting; never guess a path.
3. How each perturbation is constructed, in terms of the actual arrays and functions: which fields of which arrays change, by which indices, in which order random numbers are drawn, how a draw becomes a row of a forward batch, and how the batches are formed. Follow the registration exactly; where the registration leaves a degree of freedom that affects numbers, list it under "open questions" (part 9) instead of choosing silently.
4. The label-free stage (no development truth): code, the zero-amplitude checks of registration section 1 item 7 with the exact batch shapes of the formal ledger, the action-count checks, and the test of the scoring and summary code on constructed trajectories. State what is compared with what, and the pass condition.
5. The forward stage: which forwards, how many actions each (derive the counts from the scripts and the registered numbers and show the arithmetic), storage format and estimated bytes, GPU rule (below), resumability, what is written where.
6. The truth stage: the order "all code frozen and hashed, then the first truth read"; reading development truth only through `scoring.py`'s `H5Truth` after `check_split`, with the same unlock files as the formal scoring; one read per seed and per perturbed ledger where a ledger is rescored; the text of the access-log entries the executor must draft.
7. Aggregation, intervals and every reported quantity of registration sections 2 and 3, each tied to the function that computes it; how `wrap_cl168.py` is called for N2 (all arguments), and how the per-window table is used to compute S with its interval as registration section 5 requires.
8. Outputs, report contents, the exact list of tests, stop conditions, and a "does not do" list.
9. Open questions: every point where you could not decide from the files, each with the two readings and what number it would change.

**B. `PROMPT_CL286_v0_1.md`**: the short brief for the executor, pointing to the specification, with the most important rules first, the server rules below verbatim, the writable locations, and the reporting files.

**C. `BOUND_FILES_CL286.txt`**: one line per local file the specification binds: SHA-256, two spaces, path relative to `D:\Codex\2026-10-23\task-5\`.

**D. `NOTES_FOR_REVIEWER_CL286.md`**: at most one page: what you are least sure of, in order.

## Rules that the specification and the brief must contain or respect

- Server rules, to be reproduced verbatim in the brief:
  - 执行任何任务前必须先 `nvidia-smi` 检查
  - 不要 kill 或修改任何其他用户进程，尤其不要动 `nvidia-cuda-mps-server`
  - 不允许使用 `sudo`
  - 不要把大型数据集复制到 `/home`
  - 不要删除服务器已有文件，除非确认是本次迁移自己创建的
  - 不要安装或升级服务器 NVIDIA driver，不要安装系统级 CUDA toolkit
  - 遇到不确定的数据路径、依赖版本或实验逻辑时停下来告诉我，不要猜
  - 不向任何已存在的终端发送输入；SSH 用密钥加 `-o BatchMode=yes`
  - 需要登录、认证或接受条款的列举或下载一律不尝试；不复用本机或服务器已有的认证状态
  - VPN：`rasdial NEWSLAB442`，只试一次
- GPU: an idle card first; otherwise a card with at least 8 GiB free; never change the batch size to fit; stop on out-of-memory; report the card and the other processes on it. A training run of another experiment may occupy one card for the next day; the forward stage must be able to wait for the user to trigger it and must not poll.
- Disk: do not write when `/mnt/evo` has less than 70 GB free; state the estimated bytes before writing.
- Long jobs run detached on the server and do not depend on the SSH session.
- Existing checkpoints, caches and formal ledgers are read-only. New outputs go to new directories created by this task.
- Development truth coordinates, per-window errors that would reveal them, and quantiles of very small cells are never written to any file; only gains and aggregates are.
- The confirmation set and the sealed set are never read or listed.
- No workflow skill, no sub-agents, no multi-agent orchestration, for you and for the executor.
- Tests: an exact, closed list. No extra tests, robustness checks or reports beyond what the registration and this dispatch require.
- Nothing in the specification may change a definition, an amplitude, a random stream, a threshold or a reading of the registration. If you believe the registration cannot be implemented as written at some point, say so under open questions and stop short of rewriting it.

## Your own rules

- Every factual statement about a script, a path or a number carries its source as `file:line` (or `file` for a record).
- Do not invent paths, hashes, counts or timings. Unknown means "待核".
- Do not recommend new experiments or changes to the registration.
- Do not use any workflow skill, sub-agent or multi-agent orchestration.
- When done, print the SHA-256 of the four files and the list of open questions in your reply.
