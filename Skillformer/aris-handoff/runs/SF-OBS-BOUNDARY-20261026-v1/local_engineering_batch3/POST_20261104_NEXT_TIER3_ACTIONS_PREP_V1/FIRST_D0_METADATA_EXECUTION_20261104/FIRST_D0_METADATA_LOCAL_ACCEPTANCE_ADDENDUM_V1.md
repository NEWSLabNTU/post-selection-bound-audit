# First historical D0 metadata local-acceptance addendum v1

This addendum does not modify `FIRST_D0_METADATA_LOCAL_ACCEPTANCE_REPORT_V1.md`. It narrows and supplements that report after the fresh Claude Opus 5.5 evidence review.

## 1. Authorization-context recovery

The complete numbered prompt, the user's partial confirmation, the clarification of item 3, and the user's final confirmation were recovered from the original Codex thread history and preserved in `APPROVAL_CONTEXT_RECOVERY_V1.json`.

The chronology is:

1. At `2026-11-04T12:58:28+08:00`, the assistant requested confirmation of four numbered facts/actions.
2. At `13:03:10+08:00`, the user stated: `现在就可以进行，1、2、4条我都确认，第三条我不知道你说的什么意思`.
3. In the same turn, the assistant explained that item 3 was the occupancy hold, named it `first-d0-metadata-hold-20261104`, described its retain/release semantics, and asked the user to reply `确认该 hold`.
4. At `13:03:28+08:00`, the user replied `确认`.
5. Policy initialization was recorded later, at `13:04:42.055386+08:00`.

The recovered context maps items 1–4 to the approval fields and fixed request binding. The final confirmation follows the hold clarification and precedes initialization by approximately 74 seconds. No wording was reconstructed from memory.

## 2. Server-clock disclosure

`parent_receipt.json.recorded_at_utc` is `2026-11-04T05:01:18.197947+00:00`, while the local runner evidence places the SSH action at `2026-11-04T13:05:19.0202444+08:00` through `13:05:22.1539575+08:00` (`05:05:19.0202444Z` through `05:05:22.1539575Z`). The receipt timestamp is therefore about four minutes earlier than the local runner interval.

The likely explanation is the previously observed server clock lag, but this action did not perform a new clock measurement. The current evidence package also did not give the reviewer the complete remote script bytes. Accordingly:

- the timestamp difference is disclosed rather than silently normalized;
- it is not used as proof that the receipt was generated during this run;
- the receipt's identity and content remain bound by the hashes already reported;
- no scientific conclusion is drawn from the timing.

## 3. Review status

The fresh cross-family review completed with `BLOCK`, scope complete, one blocking finding, response SHA-256 `ff2545458ab3c254065f92c09f580480fb771fbaa4f6eab66460e11dbbc7d386`. Its single blocker was the missing authorization context now recovered above. The four non-blocking observations remain recorded and are not treated as closed by this addendum.

This addendum is local evidence preparation only. `record-result` has not run, the policy remains fully locked, and `first-d0-metadata-hold-20261104` remains active until a later completed positive review and explicit closeout workflow.
