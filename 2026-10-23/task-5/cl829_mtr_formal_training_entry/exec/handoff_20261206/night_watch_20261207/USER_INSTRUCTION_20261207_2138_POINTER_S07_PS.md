# User instruction, 2026-12-07 about 21:38 (chat, verbatim)

> 更新指针：指到 07 a0001（pid 3177161）。
> GPU1 上的 3178547：只读查清是谁的进程（ps 看属主和命令行）。如果不是我们的，只记录，不发任何信号。今天 a0014、a0015 在第一个 batch 就爆显存，07 现在只剩约 8 GB 余量。如果 07 因此中断，按已定规则：等 GPU1 显存空出来，再从同一个检查点续跑。
> 第 1 轮结束后的回读和检查点续跑分支的预演，照你说的做。

## Done under it

- ps check: call #6337, 21:39:03–21:39:05, script ps_gpu1_3178547.sh (request_sha256 f6723309…4b13), stdout d7ced8b2….
  - 3178547: owner **another account (waynecheng191)**, started 21:15:29, command
    `/mnt/evo/waynecheng191/env/WC/bin/python swin-t/alloc_pass.py --model swin_base_patch4_window7_224.ms_in1k --seed 2 …`;
    parent 1446431 `bash swin-t/run_queue_r31g.sh 1 b` (same account, running since 00:15:14, i.e. a job queue that can
    start further jobs on GPU1). **Not ours. Recorded only; no signal sent.**
  - Ours: driver 322219 (thsxw, since 13:50:09) and 07 child 3177161 (thsxw, parent 322219, since 21:14:04, mode train,
    config sha 770006…147d).
  - GPU1 at 21:39:05: 26397 MiB used / 5753 free / 100 %; 3177161 20826 MiB, 3178547 5536 MiB (it read 4928 at 21:25,
    3196 at 21:30). GPU0: 483287 6218 MiB, 2383974 2036 MiB.
- If 07 stops on out of memory: standing rule; the driver copy waits for ≥22528 MiB free on GPU1 (wait_for_card), then
  resumes from the same checkpoint (or, before 07's first checkpoint, the zero case: new train attempt a0002).
- Pointer: update_pointer_s07_a0001.py, dry run first (record POINTER_UPDATE_20261207_S07_A0001.md).
