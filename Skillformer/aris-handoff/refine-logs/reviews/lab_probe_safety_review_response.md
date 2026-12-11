**Verdict: NO-GO for reuse of the current remote probes. GO-WITH-NITS for local-only planning under the updated policy.** Reviewer: fresh Codex agent, same-family provisional. I used only local reads; no network, probe execution, or file changes.

The revised execution policy now clearly requires prior explicit approval for DB/schema access, cache initialization, remote writes, extraction, installation, deployment, background work, GPU jobs, and heavy scans. Formal training and B remain locked.

Blocking fixes before future probe execution:

1. **Bound I/O and prevent incidental writes.** The server probe repeatedly traverses the extraction and broader project tree. `sort | head` limits output, not traversal or sorting; `sort` can spill temporary files. Python launches lack isolated/no-bytecode startup. Future versions need approved exact scope, file/byte/time limits, and hardened invocation.
2. **Enforce the manifest read cap before reading.** The manifest probe reads the entire file before applying `MAX_BYTES`; its current limit controls output only.
3. **Fail closed on incomplete or failed verification.** Shell probes use `set -u` without reliable error propagation and finish with successful `printf`. The integrity probe prints `all_mechanical_checks_pass=false` but still exits successfully. It also silently tolerates directory traversal errors and follows file symlinks through `stat()`. A future validator must reject these conditions.

Per-probe assessment:

| Probe | Static finding |
|---|---|
| `lab_server_readonly_probe.sh` | No explicit mutation or DB-content open; unbounded metadata scans and possible `sort` temporary writes. |
| `lab_split_readonly_probe.sh` | Reads CSV headers and registration JSON; no DB open. Python startup and failure propagation need hardening. |
| `lab_split_integrity_probe.py` | Reads registration CSVs and DB metadata only; missing I/O bounds, strict file-type/traversal validation, and failure exit. |
| `lab_manifest_readonly_probe.py` | Reads fixed manifest files; ineffective pre-read size bound. |
| `lab_split_ids_readonly_probe.py` | Reads registered identity CSVs, including confirmation/sealed20 identities for exclusion checks; no training use or DB open. |
| `lab_split_rows_readonly_probe.py` | Reads only train/development identity/stratum fields; no DB open. Both CSV probes need bounded, hardened execution. |

Capacity arithmetic checks pass: `564 + 146 = 710`, `5315 + 1572 = 6887`, `710 − 100 = 610`, `710 − 117 = 593`, and `564 − 117 = 447`. City/archive subtotals match 356 train candidates and 133 development candidates. The aggregate files alone cannot independently reproduce the vehicle-day exclusions or identity intersections; those remain recorded prior observations, not independently revalidated by this review.

Non-blocking wording/evidence fixes:

- Replace “signed registration CSV” with “hash-matched registration CSV”; no signature verification is shown.
- Clarify that hashes cover registration files, while DB checks cover paths and sizes—not DB byte integrity or semantic parent identity.
- Replace “干净蓄水池” with “排除已知暴露后的候选池”; complete historical provenance remains unresolved.
- Absolute “no remote writes” is stronger than these scripts establish. They contain no explicit write operations, but incidental filesystem effects were not measured.

Preserve the six original sources byte-for-byte with hashes as historical evidence. Retire their runnable entry points using immediate failure stubs; prepare any approved successor separately. Policy-only blocking is appropriate for today’s local work, but insufficient to certify these scripts for future remote reuse.
