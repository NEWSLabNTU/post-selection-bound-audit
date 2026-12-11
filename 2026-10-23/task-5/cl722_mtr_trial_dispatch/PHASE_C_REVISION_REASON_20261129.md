# CL722 Phase C revision reason

Supplement 02 and its Step 0 ruling authorize the new Phase C labels. Phase C retains the bound single MIG guard, formal Wayformer guard, training-only file certificates, deployed model code, timer boundaries and seven-call native-step trace. The original Phase B scripts and artifacts are retained.

C1–C3 use a one-epoch non-shuffled loader with drop-last, four warmup steps, eight workers and prefetch two. The child process sets `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` before Torch imports. The revised observer records when each new cumulative allocator maximum first appears and keeps measured rows from any completed timed steps before an OOM.

C4 starts independent processes on the bound MIG. Each takes a distinct stride through the first 384 training records and preloads its share before synchronized full native eval forward. The aggregate counts forwards completed wholly within the common monotonic-time interval and keeps per-worker peak allocations. The coordinator creates no CUDA context. A ladder stops after its first recognized OOM or startup failure.

The new R7 reader enforces the previous segment's end offset as a hard floor and reports shortened baselines. The first floor is reconstructed by reproducing the archived Phase B R5 statistics from the bound live timing path. Launch-to-terminal wall time is taken from the launcher start timestamp and terminal file timestamp. The subsequent launch guard enforces the wait capped at 900 seconds.
