# v0b05 hold release record

- Occupancy window: `v0b05-hold`
- Actual release time: `2026-11-04T00:24:42.5340268+08:00`
- User decision: release after confirming the failed first parent is preserved, the other 51 planned parents remain `NOT_STARTED`, no residual run is indicated, and the execution policy is fully locked.
- First parent: `2021.07.23.00.10.00_veh-47`
- First-parent ledger state: `FAILED_PRESERVED`; its extraction attempt and output are retained without cleanup or mutation.
- Other planned parents: `51` entries remain `NOT_STARTED`.
- Batch summary: `STOPPED_PARENT_FAILURE`, `unclosed_running_parent=null`, worker SSH returned, and no retry or automatic reconnect occurred.
- Residual-process basis: the preserved runner/worker evidence shows the launched worker returned and the driver closed with no unclosed parent. Direct command-line enumeration through Windows CIM was unavailable in the local sandbox, so this record does not claim an additional server-side process scan.
- Policy SHA-256 at release: `b2ce742a3610d1818d1d91e3f26836dd94a08da987a782f60ebf38aac23b655d`; `execution_forbidden=true`, all action authorization switches false, and no active action/approval remains.
- Effect: the user may again approve server actions for the other mainline. This record does not authorize any new SkillFormer server action.

