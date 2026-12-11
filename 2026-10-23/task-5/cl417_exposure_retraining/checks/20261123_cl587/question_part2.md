
| item | file | SHA-256 | evidence |
|---|---|---|---|
| **the script** | `G\script\mx_replication_241_r2.sh`, 15,974 bytes | **`8d481bc928b4058c5a038f28a03023e6fc1b83bf00e93613a9cfc989abb1b3c1`** | verbatim in Appendix B |
| its generator | `G\build_replication_cl587_r2.py` | `8695ffa5cbbdc0e81fc54a4e0db2b95e03300e82ccc6dc0fa3913a3c817519bc` | `G\records\build_02\output.txt`: `ssh_log.py`'s DENY and `rm` rules find nothing |
| copied comparison code | lines 23, 28, 31-45, 48-101 of `compare_runs.py` (`9b7b89ca…`) | block `2cdf4ac1…` in both | `G\check_copied_text.py`, `G\records\copied_02\output.txt`: `BYTE-EQUAL`, 3,553 bytes |
| **the judge** | `G\judge_replication_cl587_r2.py` | **`e6e7ee0deff8dd8579d8b4fb0c3cc0858b7dc7eae5e384df452c22b8ee71e264`** | E1-E4 as section 3; E5 as written and E5′ (section 0) side by side |
| local test | `G\localtest\` r2 (world, 9 cases, case judge) | frozen in `G\records\frozen_02\frozen.sha256` (10 files) | **9 of 9 as expected on its one run** (`G\records\localtest_02_judge_output.txt`, Appendix C) |

r1 of the script, judge and local test (`c5305b10…`, `bb234b99…`, 8 of 8 on its one run, `G\records\localtest_01_judge_output.txt`) stays. r2 follows the independent review, not a failure (section 2). Reason: `G\FIX_r2_REASON.md`; diffs in `G\records\build_02\`.

How the script works (all read-only):

- **Start.** `nvidia-smi` first, then one marker line, then `exec nice -n 19 env CUDA_VISIBLE_DEVICES= "$PY" -I -B -`, with `$PY` as M_X v2's `start:9`; no idle I/O class.
- **No here-document.** The Python program is the rest of the same stream: bash reads a script from a pipe one byte at a time, so Python reads exactly the text after the `exec` line, and nothing goes to a temporary file. The local test feeds the bytes through a pipe, as `ssh_log.py` does.
- **Part A**, for each of the three `WD`, each in its own guarded part:
  - whether it exists;
  - the identity folders, and the run folders under `runs/`;
  - sizes and complete-line counts of the four files. For v2's step and exposure logs, size only (section 5: read only through the first K lines);
  - the lineage's `checkpoint_complete` rows (epoch, global step, path, recorded SHA), with each file's existence and size.
- **Part B**, for v1–v2 and b1–v2, each only if both sides have exactly one run folder with a step log:
  - E1 and E2 field by field;
  - E3 and E4: K is the complete lines of the shorter (static) side, and only the first K lines of v2's files are read, as a stream;
  - rows compared by `!=` on the parsed rows. E3's first difference prints the row, the field names and both values; E4's prints the row only;
  - the epoch and batch of the first and last compared rows are printed, so "K at least one epoch" can be read;
  - E5: `torch.load(map_location='cpu', weights_only=False)` and the copied `deep_compare`, with sizes and available memory printed first. It skips if a file is larger than a quarter of the available memory, and skips (reported) if loading fails. It stops after a 2,400 s budget and names the epochs not compared;
  - per epoch: the count, the first five differences and every difference path.
- **Output.** Every line states `observed=` beside `expected=`. A missing directory is a result. An exception in one part prints `X_ERROR` and the next part runs.

The local test (WSL only; no process imitates a daemon, watcher or entry):

- **Stand-in world:** synthetic run folders at the three real `WD` paths in private tmpfs. v2 has 15 rows (4 per epoch) and checkpoints for epochs 1-3; v1 has 10 rows plus a partial last line and checkpoints 1-2; b1 has 3 rows.
- **Stand-in torch:** the venv's `torch` unpickles; its `Tensor` class lives in module `torch`, so `deep_compare`'s tensor branch runs.
- **Run conditions:** every tmpfs read-only, and the script's bytes piped into `bash --noprofile --norc -s`.
- **Cases** (summary lines written before each run): all equal; step row 0 differs; step row 6 differs; exposure row 3 differs; a seeded digest differs; a checkpoint's `binding_config_sha256` differs; a checkpoint tensor differs; v1 absent; a checkpoint that cannot be loaded.
- **What the binding case shows:** under E5 as written it fails with one difference, at exactly that path, as 241 will. Under E5′ it passes, while the tensor case fails under both.
- **Result:** in every case script rc 0, empty stderr, all eight mounts read-only, and the judge's lines exactly as written.
- **Not covered:** real torch and real Lightning checkpoints (with possibly unsupported types or `hyper_parameters`), real file sizes and time, 241's filesystem permissions, the ssh route itself.

## 2 The independent review

Workflow `wf_2a0e7686-824`: four lenses (fidelity, safety, judge, real data), each finding attacked by a second agent. 9 standing, 5 refuted (`G\records\review_01\summary.txt`, Appendix D). Acted on in r2: S2, S5, S6, S8 (skips were judged FAIL), S3 (observed/expected on every line), S9 (part A guarded per run). S1/S7 is section 0. S4: the 2,400 s budget bounds only the checkpoint part, so the send will allow 4,200 s. Refuted, among others: the point that b1 might be a segment run whose rows differ by construction. I did not re-derive the refuted points; none changes the script.

## 3 Points of the dispatch I read one way, for your confirmation

- Part A asks line counts for each run folder's four files; section 5 says v2's step and exposure logs are read only through their first K lines. For those two files of v2 the script gives size only.
- K: v1 and b1 have stopped, so they are the shorter side; their complete lines are counted, and a partial last line is left out.

## 4 GPU 1 (operator rule 2)

poll4 at 15:05:33: GPU 1 25,801 MiB used (24,199 at 13:59), of which M_X's entry 10,258 (its last reading). Once M_X ends that leaves an estimated 17,064 MiB free, about 680 MiB above the 16,384 threshold.

## 5 My slips since the CL574 delivery

- One inline `python -I -B -c "import ast…"` syntax check of the script's Python part (rule 10; result not used: the local test runs that part for real).
- One stray empty `python -I -B -` here-document in a reading command (Python printed its banner and exited; nothing touched).
Both are in the scan (Appendix F). Drafts of today edited in place before they were run, hashed or cited (your ruling 2 item 7 of CL574): the r2 copies made for editing (builder, world, case judge), `question_body.md`, `question_part2.md` (rewritten whole) and `finish_cl587q.sh`.
