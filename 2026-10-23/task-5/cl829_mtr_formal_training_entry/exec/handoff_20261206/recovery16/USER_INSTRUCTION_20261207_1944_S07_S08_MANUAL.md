# User instruction 2026-12-07 ~19:4x +0800: no auto-resume rebuild; manual watch and resume for 07 and 08

Recorded 2026-12-07 19:44:45 +0800 (clock read just before writing). The user's message in chat, verbatim:

> 1. 不为 06 重建自动续跑 r2，07、08 也不建；r1 留档不部署。07、08 沿用人工轮询加续跑：每 30 分钟一次，06 完成后继续轮询 07（不是只确认一次起跑）。遇到 CUDA 启动超时就从最后一个已归档的检查点续跑，绝不重跑。遇到第一个 batch 就爆显存、没留下新检查点的，等 GPU1 空出足够显存后从同一个检查点再续。这些都属工程处理，不必逐次请示，事后记录即可。
> 2. 趁 06 结束前（预计 21–22 点）只读核对：训练入口对续跑过的种子，终态和 run_end_record 是怎么写的；用 a0016 的实际产物推演 complete_chain（:57–84）能否通过 a0003…a0016 的整条链。若判断过不了，在 06 结束前报来，并准备好按同一驱动以 mode train、尝试 a0001 手工启动 07 的命令，不要等驱动以 serial_exit 退出后才处理。
> 3. 07 起跑后，回读第一次 optimizer 更新和第一轮的时长，报一次。

Standing effect (my reading, for later sessions):
- The auto-resume package r1 (T5\cl829_auto_resume_prelaunch, PROPOSAL a6717e4d) stays filed; no r2, not deployed.
- 06, 07, 08: one read-only poll every 30 minutes; after 06 completes, keep polling 07.
- A CUDA launch timeout: resume from the last archived checkpoint as a new attempt, never a fresh rerun.
- A first-batch out-of-memory failure with no new checkpoint: wait until GPU1 has enough free memory, then resume from the
  same checkpoint.
- Both are engineering handling: no per-event request to the user; record afterwards.
- Unchanged: no signals to any process, run_three_seeds_nas.py not modified in place, pointer updates still need the
  user's own yes each time.
