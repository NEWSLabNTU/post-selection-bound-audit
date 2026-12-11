# S11 final tool scope

The filing covers 56 calls beginning with the exact S11 user forwarding at HQ 13645. The cutoffs are HQ 13880 (28 calls), matrix 2071 (20), and tables 2504 (8). The three *_raw.jsonl files preserve exact original call and available return lines, in order, copied byte-for-byte from the named rollout streams. There are 56, 40 and 15 raw rows respectively. Together with the call-ID indexes these records distinguish a command request from its observed return.

HQ invoked the local first positive at 13817, read its error record at 13822 and ownership at 13831, and ran the post-stop local closeout at 13849. The retained positive run reported a parent-side BrokenPipeError at recv.poll after child exit 0, child_alive false. These are separate observations: child termination does not establish a completed parent acceptance. No second positive invocation appears in the covered records.

HQ invoked the report gate at 13871; its return at 13874 is included in the raw HQ file. The adjacent receipt ends in RESULT: PASS and the filled stop report has SHA-256 8f5e2aaa3b593153bc0c1a2eddd02a7da67fbe20974b2498dd70ab829526f1c3. This is documentary PASS. The interrupted local positive remained unaccepted, and the target was not run under S11.

The snapshot includes the final scanner's invocation but cannot include its own return. Post-cutoff scope extraction, metadata and report-hash readback, this note and the final handoff are disclosed here. No recursive scans of the act of closing the scope are expected. Tool records are evidence of observed actions, not a complete system call trace.
