# CL851 r4 pre-send review of PACKET_CL851_REV12_CAPACITY_r4.md + APPENDIX_A_CL851_r2.md — verdict: CLEAN (send)

Written 2026-12-01 by the Claude Code executor session for `DISPATCH_CL851_FABLE_PRESEND_AND_CALL_r2.md` (sha256 c2c9c784f1e740f80ad29e9d4b5a38d32fdb17a5d3fc8c87f6feb4b0948f62a4).

- Packet r4: sha256 d39614e69665ee70bcd81bebb10d2009f3c2fb587847c451b06c13c86d98bddc.
- Appendix A r2: sha256 dbb896438ae08a09e8153f3634bcece85623e434ff8fd71e5e90b2fbe7136a8f; 2,673 lines.

Per the access list I read only these two files and my own previous review, `fable\PRESEND_REVIEW.md` (15afa75b…). That file is kept unchanged. I could not compare the appendix against the source files on disk.

**Verdict: CLEAN.** No lean of substance, and no missing fact that would stop the send.

Probe: `records\check_packet_cl851_r4.py`, sha256 14af9dfc1ec9681cee503c4fcad928133c4b87994235ca3c90d09740644f9c2b, unchanged after the run. Output is in `records\check_packet_cl851_r4.stdout.txt`. It passed 25 of 26 checks. Each presence check prints the matching line, so a false OK would be visible.

The one DIFF ("wrap_cl168.py numbered lines 1..196 contiguous") is a fault in my own tool. My section parser ran past the wrap section into the config excerpt, because I did not treat the config heading as a boundary. A raw-value diagnostic (`records\diag_wrap_section.py`, c466c0a8…; output `records\diag_wrap_section.stdout.txt`) shows:

- `wrap_cl168.py` is numbered contiguously 1–196, as stated.
- The config excerpt has 70 numbered lines with gaps at 14→88 and 135→263. That is expected, because it is an excerpt ("相关行").

This meets the four conditions of discipline E (my own tool; cause found by a diagnostic that prints raw values; nothing changed; disclosed here), so I did not rerun the probe.

## 1 Status of my r1 gaps G1–G7

| Gap | Status | Evidence |
|---|---|---|
| G1 `write_json` | added | `cl286_runtime.py` line 45, defined in the appendix |
| G2 `Access` | added | `cl286_runtime.py` line 118 `class Access:` |
| G3 `persist_raw_gains` | added | `cl286_truth.py` line 634 |
| G4 `cross_transaction` and the flow after line 1062 | added | `cl286_truth.py` line 918, plus all lines 1–1149 contiguous. `vendor/wrap_cl168.py` is given in full. |
| G5 journal and transport | added | `FileJournal` (line 454), `validate_ack` (line 504); `cl286_controller.py` (655 lines) given in full |
| G6 capacity lines | added | Packet §1, and config lines 93 (`"free_bytes": 1000000000000`) and 118 (`"free_bytes": 80000000000`, desktop). Whether the run directory and DATA are on one filesystem is stated openly as not verified. |
| G7 scale of B | added, as estimates | Packet §2: A payload about 9.4 MB, marked "估算，未实测" (estimated, not measured); NPZ about 105 MB; B-role scoring table about 1.69 million rows. Config line 91 gives `"windows": 2915`. |
| minor helpers | added | `save_new`, `recover_role_result`, `no_role_attempt`, `startup_lock`, `reconcile_launch`, `starter_present` all defined |
| how continuation starts | added | Packet §0, third bullet (`--continue truth_run_01`, owner consent first) |

## 2 Lean

None of substance. Wording notes, sent as is:

- **n1:** Packet §2 says the B bound is "MB 量级" (megabyte scale) from an unmeasured estimate. It is honestly labelled, but it frames Q3's trade-off as cheap. If the real payload were much larger, the answer to Q3 could change. The respondent can see the label.
- **n2:** The header says r3 was found REVISE by a pre-send review. That is context, not a lean.

## 3 Missing facts

None that block Q1–Q5. Minor:

- **m1:** `vendor/cl168_cross.py` is not included. The appendix header says it is the cross-seed computation called by `wrap_cl168.py`, writing to DATA staging. A capacity or write failure inside it is a Q1 path between spent roles. The respondent sees the caller and the stated reason, and can ask under Q5.
- **m2:** Whether `paths.run` and `paths.data` are on the same filesystem is unknown, and the packet says so. If they are different filesystems, the two server checks against the same key are not equivalent. This bears on Q1 and Q3, and the respondent is told it is unverified.
- **m3:** The 9.4 MB and 105 MB figures are estimates (N03), and the B bound is not yet measured. This is stated in the packet.

## 4 Scope

Checked:

- that every included source is numbered contiguously;
- that each G1–G5 definition is present;
- the three config values;
- that the properties text is present (it is, lines 2655–2673);
- the two packet statements on the filesystem and the payload estimate.

Not checked: that the appendix text equals the source files byte for byte (the files are outside the access list); the SHA lines in the appendix headings; and the packet's line claims C05–C10, which the commit_gate receipt reports as MATCH.
