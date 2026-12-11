# Amendment v5.4 addendum (2026-11-12): the certified view for occupancy checks; replacement of two used slots

中文摘要：
- **问题：** v5.4 只让启动前提接受"已认证"，漏改了占用检查（执行器的 policy_precheck，以及 gate、runner 共用的 conflict）。原任务在账本中仍是 LAUNCHED，第 1 项上传因此在任何 gate 步骤和 SSH 之前被拒；按设计，上传的探测槽和时钟槽已经用掉。
- **修复：** common v24 新增 `certified_view(policy)`：原批次已认证时，仅在做检查时把原任务的占用视为已释放，账本本身不改。`conflict` 和执行器的 active 检查都改用这个视图。
- **槽位替换：** 用户原话"同意"（约 08:50 台北时间）。两个已用槽位原样归档到 BATCH_CALLS_REPLACED/…，并附 REPLACEMENT.json。
- **新规格：** 因代码清单改变，旧规格作废。新规格 BATCH_LIVE2（c9b6ac42…483f），实时 amended_state 仍为 NEXT_ATTEMPT(qraw1002,1)。本地套件 13/13、7/7 通过。

## Change
- `a4_action_common_v24.py`: `conflict = v23.conflict` is replaced by `conflict(policy, plan) = v23.conflict(certified_view(policy), plan)`. `certified_view` returns a copy with the original task's `remote_occupancy` set to RELEASED only if it is in ACTIVE and `original_certification_v1.light_check(policy)` holds; otherwise it returns the policy itself.
- `execute_delegated_action_v14.py` (derive swap appended in `RERUN_BUILD_PARTS/derive_executor_v14.py`): the `active` set of `policy_precheck` uses `c.certified_view(policy)`.
- Unchanged:
  - `dependencies` (v5.4 already accepts `light_check`);
  - every policy write (the gate writes the real policy);
  - all other checks.
