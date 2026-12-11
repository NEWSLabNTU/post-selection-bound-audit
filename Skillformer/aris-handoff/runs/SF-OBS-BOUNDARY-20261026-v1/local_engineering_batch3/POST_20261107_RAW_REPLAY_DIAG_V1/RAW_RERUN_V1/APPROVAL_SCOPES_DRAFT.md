# A4 ordinary raw rerun approval scopes

Draft for review. Upload, detached launch and readback each need a separate user approval bound to the finalized plan, this delivery's review, and the runtime evidence. The readback must bind the actual registered launch plan and marker. The entries below are ATTEMPT1.

| Action | Entry | Scope and limits |
| --- | --- | --- |
| Static upload | `a4_raw_bundle_20261107_v1` | Write and verify only the 39 bundle files in the unique bundle root. 120 s and 2 MiB return. |
| Detached raw launch | `a4_raw_task_20261107_v1` | Use the accepted D0/V0 stores and the exact historical codec-1 predecessor. Stage `raw`, H=19,200, 36,000 s, cap 7,168 MiB, free memory requirement 9,216 MiB, output 44 MiB, original task return 60 MiB, handshake up to 300 s. |
| Independent readback | `a4_raw_readback_20261107_v1` | Read evidence from the bound task root, perform the process census, and return the allowed raw artifacts. 120 s and 64 MiB envelope, including base64 and evidence overhead. |

Launch scope to include verbatim:

> read /proc/<pid>/cmdline only for signal candidates; never signal unitraj_av2_v1
>
> retain only pid, comm, ppid and starttime for unknown processes

Readback scope to include verbatim:

> read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
>
> retain only pid, comm, ppid and starttime for unknown processes
>
> read training/gradient_norm_zeroed.jsonl as optional raw evidence within the approved output and readback caps

Before each approval, the user runs the read-only `ps -u thsxw -o pid,ppid,sid,stat,etime,comm,args` and confirms R1. The other mainline has no GPU task or idle waiter, and will have none throughout the approved window. The approval must reflect the actual coexistence, quiet period, VPN, clock and mutex facts. Each action uses the existing full-lock init/open/close/record-result flow. Only the exact runner command receives `require_escalated` for the action itself, with a method record. No retry, cleanup or automatic reconnect. `read2-final-20261105-hold` stays active.

```powershell
python.exe -I -B <absolute-path-to-a4_action_runner_v14.py> --policy D:/Codex/Skillformer/aris-handoff/config/execution_policy.json --plan <absolute-final-plan> --plan-sha256 <final-plan-sha256>
```

The bundle must register upload PASS with all SHAs matched before launch can open. Acknowledged launch registers `LAUNCHED`; the original refusal and unresolved rules apply. A valid terminal readback can release this task's occupancy under the gate's existing independent scan rule. The hold is separate. This scope contains no output_only action and no U freeze.
