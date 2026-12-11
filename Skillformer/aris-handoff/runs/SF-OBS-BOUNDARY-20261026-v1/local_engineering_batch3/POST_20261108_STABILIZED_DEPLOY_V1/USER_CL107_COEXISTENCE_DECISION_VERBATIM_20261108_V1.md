# User decision verbatim on CL107 coexistence (2026-11-08 ~17:35 local, Claude Code session)

**Context.** The read-only probe `SERVER_PROBES/clock_20261108T1730` (17:29 local) found the other mainline's
`unitraj_av2_v1` task_CL107_formal_v3 training running on the GPU since about 13:57 local, and no a4 process of ours.

> CL107这个是正式训练，大约要训练至少3-5天，`CL107`这个任务是接受共卡的，我们的进程不会影响到他（因为其他组会也会使用服务器）。我的建议是不要等它跑完，选择并行

**What the existing reviewed tools require before acting in parallel (Claude's reading; nothing executed):**

- **Clock tool (gate v7 / runner v8).** `other_mainline_server_action_running_user_confirmed` must truthfully be true. That path
  needs the generic coexistence evidence v1: a decision JSON (job name, this user decision verbatim, the SHA of the other
  mainline's reply) and the reply file `OTHER_MAINLINE_REPLY_V1.md` from the other mainline, as was done for T7. No tool
  change is needed.
- **A4 chain v20 (readback).** The gate requires `other_mainline_gpu_job_or_waiter_running_user_confirmed` to be false for
  the whole action window and has no coexistence path for a GPU job. Executor v10's probe allow-list also stops on CL107's
  processes. A parallel readback therefore needs a new gate/common version that accepts a bound coexistence decision for
  a named GPU job, an executor whose allow-list admits exactly that job's processes, and a review. That is a tooling
  amendment; the contract and preregistration are not changed.
