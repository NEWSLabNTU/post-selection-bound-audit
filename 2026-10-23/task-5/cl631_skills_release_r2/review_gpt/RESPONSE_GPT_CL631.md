1. **Partly.** CORE_SKILL_r2.md:18,31 restores the required tier rationale, GPT review and both packages’ pre-access checks. commit_gate.py:23–24,126–134 searches prose alone. A tier-0 dispatch whose server host appears only in a deferred server claim escapes the promised floor.

2. **Resolved.** DISPATCH_CHECK_DISCIPLINE_v4_DRAFT_r2.md:38 requires a PASS receipt matching the received bytes. CORE_SKILL_r2.md:39 requires checking the plan digest’s timing against the executor’s tool record.

3. **Partly.** CORE_SKILL_r2.md:48–50 restores orphan handling, premise-only reading, generation records and amendment chains. Its process-identity test still accepts a replacement file copied after startup with its old modification time preserved. Matching that file to the reviewer’s copy cannot establish which bytes the process loaded. Require launch-bound identity evidence or mark the premise open.

4. **Partly.** TEMPLATE_DESIGN_OUTCOME_r2.md:7,14 fixes both the noisy placebo and the same-sentence escalation. READING_GPT_CL630_REVIEW.md:20 still describes the CL436 deferral as awaiting owner confirmation. The owner can settle that deadline at release reading.

5. **Partly.** EDITS_OLD_SKILLS.md:181,209,237 fixes the three cited textual conflicts. CORE_SKILL_r2.md:8 pins a release per dispatch and gate, but neither it nor v4_r2:4 settles a delivery under an old dispatch received after activation. Specify acceptance under the dispatch version and reading scope under the current gate tier.

6. **Partly.** DISPATCH_CHECK_DISCIPLINE_v4_DRAFT_r2.md:13,19 distinguishes authorized action from unexpected failure, but a planned negative case that deliberately exercises a genuine guard refusal still meets both “proceed” and “always stop.” Distinguish the fixture’s expected refusal from refusal of the executor’s own operation.

7. **Resolved.** DISPATCH_CHECK_DISCIPLINE_v4_DRAFT_r2.md:46–49 restores the pre-send exclusion, same-record parser retry, prohibition on resending, diagnostic evidence and old/new diff.

8. **Resolved.** DISPATCH_CHECK_DISCIPLINE_v4_DRAFT_r2.md:43 covers name-only traversal and explicitly propagates the boundary to workflows and subagents.

9. **Partly.** commit_gate.py:70–81,126–144 checks block placement and tag definitions, but a tier-0 order reading “Run the migration now” with an empty final claims block passes without an executable. CORE_SKILL_r2.md:55 requires refusal. Use a required document/action type for this mechanical check. Proposition meaning can remain a reviewer duty.

10. **Partly.** commit_gate.py:29–40 rejects explicit outside-root and protected-looking paths. Lines 104–107 authorize a glob pattern before expansion. A broad pattern can enumerate protected directories; even a literal path in a different, unnamed task passes if its name looks ordinary. Enforce the dispatch’s authorized inputs before enumeration.

11. **Partly.** scan_session.py:50–58 refuses empty and missing-marker inputs and discloses gaps. A marked shell call reading an ordinary relative filename still leaves that filename out of the base list (lines 15,64–66). reviewer_tools/README.md:33 supplies a Codex fallback, while v4_r2:40–41 still mandates the shared script. Align the executor instruction and require reconciliation of missing coverage.

12. **Resolved for sequential reruns.** commit_gate.py:53–54,163–170 handles escaped pipes and creates numbered receipts. SELFTEST_RESULT.txt:1,13 records both successful passes. I inspected the supplied results and source without independently rerunning them.

**New defects introduced by r2**

- **Blocking — Legitimate low-tier dispatches are refused.** commit_gate.py:23–24,131–136 treats “no truth access” as tier 3 and “no approval is granted” as an approval requiring an executable. The standard constraint itself can eliminate the low-tier route. Derive authority from declared actions and use mentions to flag inconsistencies.
- **Should-fix — Edited times inherit validation.** commit_gate.py:62–69,139 exempts a line number permanently once a placeholder has appeared there. Editing the timestamp on that line retains the exemption. Bind it to the exact generated value.
- **Should-fix — The self-test cannot signal regression to its caller.** run_selftest.sh:4–5 prints verdicts without asserting them; the final echo can return success even when the good fixture failed. Compare each actual outcome with its expected outcome and propagate failure.

Activation may proceed after the user's reading and the blind replay: **no**.