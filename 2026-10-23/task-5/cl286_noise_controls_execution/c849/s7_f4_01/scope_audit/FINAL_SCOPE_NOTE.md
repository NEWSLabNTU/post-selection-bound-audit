# S7 scope supplement at the first connection stop

final_01 covers 260 tool invocations: HQ 92, remote-preparation 57, main-witness 48 and comparison 63. The exact cutoff lines and tool arguments are in its coverage and per-branch files. The earlier PRE_SEND_REVIEW dispositions remain applicable.

The scan's direct_transport_shell_calls fields are empty because the sole real SSH attempt was an indirect subprocess invocation from run_s7.py, not a literal shell SSH command. The actual argv is ssh_records/00_nvidia_smi.before.json; the corresponding after record reports 255, stderr says connection to port 22 was denied, and stdout is empty. The driver raised before its read-only Python probe, uploader, preparer or case loop. No inference of zero SSH is made from the scan's empty direct-call fields.

Local indirect invocations after the preparation snapshot were the unchanged-source desktop controls, actual publish-to-consumer control, source/payload pinning, the S7 orchestrator, and local closeout/scope scripts. The contract negative controls changed copies of observed identity maps; the original package was retained. The closeout compared the 41 candidate members, previous S6 inventory and current executable pins without differences.

One metadata label in prepare_desktop.py was incorrect: its printed producer_sha256 describes the subsequently reused driver-source variable. It was explicitly excluded from binding evidence before controls; actual native-source digests were recomputed by the controller-copy checks. No corrected output was substituted for that original print.

This inventory records tool calls and known entry-point effects. It is not a machine-wide filesystem/network trace and makes no claim about actions outside these four sessions. Work after this cutoff consists of local reporting or a separately authorized continuation, which requires its own supplemental records.
