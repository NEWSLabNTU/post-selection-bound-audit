# Dispatch: independent verification of the 19 MUST findings of the packet audit (Codex, fresh session)

Open a fresh Codex session: not the one that wrote the audit, not one that drafted, reviewed or answered any consultation round, and not the session drafting the re-ask packets. Paste only the text below the line.

---

You are asked to verify, against the original documents, the 19 MUST findings of an audit of past consultation packets. The project lead has ruled that these findings are either re-asked to outside models or verified by an independent Codex session, and that the reviewer who wrote the original packets takes no part in verifying them. You are that session. You write one report. You do not run any study code, connect to any server, edit any document or contact anyone. Do not use any workflow skill, sub-agent or multi-agent orchestration.

## Rules

- All paths are under `D:\Codex\2026-10-23\task-5\`. Check each SHA-256 listed below first; stop if one differs.
- You may read any document (`.md`, `.txt`, `.json`, `.py`) in that folder needed to check a claim: packets, answers, specifications, registrations and drafts, rulings, handling records, reviews, reports and aggregate summaries. Do not open per-window or per-scene result files (`PER_WINDOW*`, scored tables, ledgers, `results\` folders beyond `SUMMARY*` aggregates). Never read, list or search for WOMD evaluation labels.
- You may run read-only `git log`, `git show --stat` and `git show <commit>:<path>` in `cl141_timestamp_repo\repo\` to establish chronology.
- Check every claim yourself from the original. Do not accept the audit's citation, wording or chronology without opening the source. Where the audit is right, say so; where it is wrong, incomplete or overstated, say exactly how.
- Do not judge whether the underlying decisions are scientifically right.

## Inputs

- The audit under verification: `cl321_audit_consultation_packets\AUDIT_PACKETS_R16_R23.md` — `465e9ca0c6248a2dfff3e0779effb287ac738205e013810ee59a5855aa037b2b`
- The dispatch it answered (lists every packet and answer with SHA-256): `cl321_audit_consultation_packets\DISPATCH_CODEX_AUDIT_CONSULTATION_PACKETS_R16_R23.md` — `e1bf6040c123c16bb90c51ec68f2f3a76e0a3c556b11f3297f9e3ce74f21db9d`
- The current WOMD addendum draft: `cl265_womd_addendum04\WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md` — `3f1734a8e25c109a8b6d1f30fb71beb7b438cced6a836a10a00ae8a95b00daa9`
- The reviewer's account of the confirmed packet gaps and the packet procedure: `cl320_rulings_round24\RULINGS_2026-11-19_1222_items9_10_level_and_P13_P14.md` — `57310db7877abaf5fdb598f4b1b936ac9353242946fa346e45cea06898bb8468`

The 19 MUST findings, by the audit's numbering: 16.1, 16.2, 16.4; 17.1, 17.2, 17.3, 17.4; 18.1, 18.2, 18.4; 20.1; 21.2, 21.3, 21.4; 22.1, 22.3; 23.1, 23.3, 23.5.

The project lead has decided that the five re-asks the audit recommends will be re-asked in full: the W1 baseline (16.1), the noise-control thresholds and their interval level (17.1), the WOMD endpoint hierarchy (21.2), the nuPlan held-out primary and key secondary endpoints (21.3), and the band level for the sign/zero readings of N6 − M1 and M2 − C-eval (23.3). A separate Codex session is drafting those packets from the originals.

## What to do, per MUST finding

1. **Claims.** Break the finding into its factual claims (what a packet said or omitted; what a document said; when it existed; what an answer reasoned or named as its change condition). For each claim: verified, partly verified, or not verified, with the source `file:line` you opened.
2. **Chronology.** Did each fact the finding relies on exist before the packet was sent? Give the evidence or say it cannot be established.
3. **Consequence.** Does each answer's own text support the audit's "yes / possibly / no"? Quote the decisive line (at most one short quote per answer) or cite it.
4. **Verdict.** Confirmed as MUST; confirmed but should be SHOULD (say why); or not confirmed (say why).
5. **Handling.** For a confirmed finding, one of:
   - **covered by a re-ask**: name which of the five, and list every fact from this finding that the re-ask packet must contain;
   - **disclose**: name the document where the disclosure belongs (WOMD addendum 04, the frozen noise-controls registration through a new addendum, or the nuPlan held-out registration) and give proposed English disclosure text of at most three sentences;
   - **needs a re-ask not among the five**: state the question and the facts the packet must contain;
   - **no action**: with the reason.

Then: (a) any SHOULD or NOTE finding of the audit that you believe is in fact a MUST, with evidence; (b) any factual error in the audit outside the 19 that would mislead the re-ask packets.

## Output

Write `D:\Codex\2026-10-23\task-5\cl323_verify_audit_musts\VERIFY_AUDIT_MUSTS.md` and print it in your reply with its SHA-256. One section per finding in the order above (claims table, chronology, consequence, verdict, handling). Then the two cross-checks. Then a summary table: finding, verdict, handling. Then what you could not establish. End with three lines: the number confirmed as MUST, the number covered by the five re-asks, and the number needing a re-ask not among the five. No praise, no summary of the project, no proposals for new experiments.
