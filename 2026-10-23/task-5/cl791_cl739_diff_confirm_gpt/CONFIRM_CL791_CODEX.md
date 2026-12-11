REVISE

The original receipt passed. C01–C18 matched. Both 49-member archives matched their manifests. Only the watchdog and group runner changed. All 90 freeze-record references mapped to the stated final2 source lines.

**Deadline — PARTLY.** The CL785 write-error and blocked-write cases are resolved. On 241 the groups exited after 2.04 s and 16.98 s respectively (`faults.log:73,83`). Final2 introduces a failure before the bounded wait. If the Linux cgroup task limit is reached after the reader starts, starting the additional publisher thread at `s07_watchdog.py:64` can raise RuntimeError. Control goes to lines 122–129 and the watchdog exits without reaching SIGKILL at line 67. A group stuck in the signal-blocked compute loop can survive the deadline plus 45 s indefinitely. The driver continues polling at `driver_planted.py:421–425`. Ensure publisher startup failure still reaches the signal.

**05 publication and driver parsing — RESOLVED.** The writer closes each temporary file before replacement (`run_planted.py:279–285,443–452`). The interruption cases left the respective public targets absent (`faults.log:18,32`). Both policies retained all 18 r2 output files byte-for-byte (EVIDENCE r4b:20). I found no further change to 05 values or driver classification.

**Freeze and walkthrough wording — PARTLY.** Freeze r3:247 and WALK r4:14 omit the startup failure above. WALK:16 correctly uses the rc inside DONE. WALK:13 and freeze:260 still say DONE implies complete. A fit failure sets DONE.rc to 1 (`run_planted.py:442–444`), and the driver records fit_incomplete (`driver_planted.py:383–386`). Annex r2b:9–17,21–22 gives the correct binding and test instructions. Its rationale at line 23 incorrectly counts editing the already-changed runner as a third file.

**Evidence item 9 — RESOLVED.** EVIDENCE r4b:12 identifies per-attempt end status and stderr when publication fails. The driver records the end at lines 389–395 and continues polling a live group at lines 421–425.

**Missing fact.** The supplied logs exercise failures inside the publisher. They do not establish that a publisher thread can always start on 241 at the deadline.
