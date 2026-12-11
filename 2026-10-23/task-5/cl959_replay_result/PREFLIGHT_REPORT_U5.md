CL934 dispatch, step-0 audit (read-only; I worked only inside /home/claude/rp/wd2011594 and opened no file or folder with a protected name)

**BLOCKING**

1. **The CL928 permission contradicts the handoff, and the dispatch's own rule then says stop.** Dispatch L42 says "section 1 of the coordinating handoff applies in full" and also "You may read your own earlier record for dispatch CL928". That record's folder name contains a protected word. Handoff §1.A (HANDOFF_CL872 L21–22) says such names are "一律不打开、不列内容、不 grep". Dispatch L71 says "If this dispatch contradicts a governing file, report the contradiction and stop." The bound gate record (GATE_CL929 L9) admits that the coordinator's own opening of that folder "违反了交接第 1 节 A 条的字面". Without that record, one clause in all three headers can only be marked "cannot verify": "照 Codex 会话对派发 CL928 的核查给的替换句" (r8 L5, version page r5 L5, erratum r4 L5). GATE_CL929 does not quote the replacement sentences. To clear this, the owner has to say either "do not read it, record cannot verify" or "reading it is permitted".

2. **The commit gate tool and write permission are missing from the access block.** The deliverable (L75) requires "commit gate v5 passed" and a new folder under T5 (L9). The access block (L11–40) has only READ and FORBID lines: no WRITE line, and no line for the gate tool. Only the handoff names the tool: T5\cl801_reviewer_tools_v5\commit_gate.py (L187), with superseded_check to run first (L182), and that usage is written for the coordinator's environment. This blocks a fresh executor. It is MINOR if the recipient session already ran the gate for CL928.

**MINOR**

3. **Unsupported attribution about which versions got the fixes.** Dispatch L46 says "applied your replacement sentences [C05]. The files are now: supplement r8…". But C05 (GATE_CL929 §3, L28–30) says the fixes went into r7, version page r4 and erratum r3. No permitted file says why those versions were voided or what changed from r7 to r8. The content itself is fine: my diffs against r6, r3 and r2 match each header's change list exactly (4, 6 and 4 changes).

4. **Some history sources are not bound.** None of these is in the access block or the copied directory:
   - supplement claim C01 (cl914 r2)
   - erratum claim C14 (cl921, the first draft)
   - CL912, cited in r8 L13 ("r2 相对 CL912 的五处改动保留")
   - CL911 and CL913, cited in r8 L15
   
   So these history sentences can only be "cannot verify", even though the task (L50) asks for the section 0 history paragraphs to be checked. The receipts show MATCH for C01 and C14.

5. **The folder-name word list is incomplete.** Dispatch L42 lists truth, sealed, confirmation, judgement. Handoff L22–23 also bans 真值, 封存, DEV_TRUTH, names ending in _s, and clNNNs_*. The recipient's session name contains 真值.

6. **The 98.75% level is not in the executor's files.** Workflow 2 says numbers come only from the executor's original report or results file. The "名义 98.75%" in r8 L110 is in neither: REPORT_CL900 L12 gives only 10,000 replicates and seed 20261021, and the RESULTS_CL900.json options are replicates, seed, band_scope and band_strata. The r8 N03 claim line sources the level to the registration. CL923 L15 already recorded this as cannot verify.

7. **Likely findings during the check itself (not step-0 stops):**
   - (a) Frozen v1.0 L226 forbids reading, before the held-out read, "任何一臂'选出的行是否全不出手'的标志". r8 L89/L115 and version page L20 make a pre-label fail bit readable, and that bit reveals "至少一个系统的 S 有出手". Meanwhile version page L16 says every change is an addition and the display rules are unchanged. GATE_CL929 L20 says CL928 judged the bit correct, so this should be raised only with a reason, as dispatch L54 allows.
   - (b) Dispatch L52 requires the revision log to list every addition. Version page L18–21 leaves out several additions in r8:
     - the two quantiles
     - the group contributions (G′ to x′ and x, G″ to x)
     - the threshold rule (L52)
     - the boundary rules (L71)
     - the borrowed display threshold (L69)
   - (c) Version page L31 calls C09 "起草方对照冻结件全文的复核". But CL924 L83 says this round re-read only §§4.3, 5, 6, 7 and 11; the full text was read at drafting time.

**Checked and correct**
- All 8 digests in the dispatch match.
- All three receipts end in RESULT: PASS, and their "sha after fill" equals C01–C03.
- Every sha and line claim in the three files verifies, except C01 and C14, whose files are absent.
- The disclosure numbers match REPORT_CL900 L26, L29 and L46, and the band endpoints are rounded outward. 71.6% = 6.37560551 / 8.89886709.
- Erratum "前两处在同一句内" matches addendum 05 L80.
- The owner's quotes match ledger lines 4609, 4635, 4658, 4686, 4689 and 4762.
- Commit 6a6fee3b is at ledger L4692.
- The last ledger entry is 00:03, before the 00:08 cutoff.
- r8 L15 "343 行" is correct.

**Could not check**
- The CL928 record (protected name).
- The void r7, version page r4 and erratum r3 (absent).
- cl914, cl921, CL911, CL912, CL913.
- commit_gate.py and the research-core / cl635 release (not bound).
- Sealed priors and access logs (forbidden).
- The owner's 00:49 and 00:53 messages (after the snapshot).
- Whether the frozen addendum's push still stands, beyond the ledger entry.
- Whether CL915 was written by the recipient session: the ledger says only "GPT 一侧".
