# Dispatch: draft consultation packet round 28 (Codex, the session that drafted rounds 25–27)

Paste only the text below the line into the Codex session that drafted `PACKET_ROUND25`, `PACKET_ROUND26` and `PACKET_ROUND27`. If that session is unavailable, open a fresh session that has not answered, reviewed, audited or verified any consultation round of this project.

---

You are asked to draft one more self-contained consultation packet. It will later be sent, unchanged, to two outside respondents who have seen nothing of this project: a fresh Codex session, and Claude Fable 5.2 through the API.

You write documents only: do not run study code, connect to any server, edit any existing document, dispatch anything or contact anyone. Do not use any workflow skill, sub-agent or multi-agent orchestration.

The rules, completeness standard and neutrality rule of your round-25/26 drafting dispatch apply unchanged: `cl324_draft_reask_packets\DISPATCH_CODEX_DRAFT_REASK_PACKETS.md` — `8a923164aa1b00f5ae8b1b689d2ef8d7ddf9d84d58a03af8592431c8a607f7d0`. In particular:
- every fact comes from an original you opened;
- no WOMD result;
- no preference of the authors or of you on the question asked;
- current status is stated as status, with its cutoff time and reason, and labelled as not yet decided;
- avoid wording distinctive of any earlier answer.

## The question

Before the noise-control truth stage, the CL168 cross-seed writer must be given, for each of three window groups, an inclusive range of counts within which it may write its tables. Outside the range it stops before creating any file. The lead asks which ranges to set.

The three groups, as counted in memory by `cross_guard` with the writer's own filters:
- `rho_D`: replaceable windows with a defined `rho_D`;
- `st`: windows whose source does not abstain in the s→t direction;
- `ts`: the same for t→s.

The packet must let a respondent decide without guessing. It must state:
- **What is written for each group.** The statistics, the quantile method, and the quantity each summarizes, with its unit and how it is derived from truth. Also state any other window-level statistic the writer emits, such as the median of `absdJ0`, and its population.
- **Who sees the files.** Where the files stay (241 or the local machine), and what may be copied to the local machine.
- **The existing disclosure rule.** The project's rule on small cells, and how it has been applied:
  - the access-log entry 39 note on T1 cells with four or fewer windows (quote what it says about reconstructing window values);
  - the CL152 pre-write stop at four or fewer windows;
  - `SPEC_CL286_v0_3.md` line 143, which forbids the executor from choosing its own small-cell threshold.
- **The design of the six comparisons and the timing.** Three target seeds by two amplitudes. The counts become known only after the B and C truth accesses for that share. A stop at a CL168 guard ends the run after accesses that have already happened, and there is no resume. State the order of accesses.
- **The historical counts.** If the original CL168 cross-seed reports give the sizes of these groups for unperturbed seeds, report them as aggregates, with source. Do not give per-window values.
- **What the range cannot do.** The code compares each count to its range; it does not change which statistics are written. Minimum and maximum are written whatever the count.

Ask:
1. For each group: the lower and upper bounds. Should one set of ranges apply to all six comparisons?
2. The reason, in terms of what the written statistics would reveal about individual windows at the boundary.
3. Whether anything other than a count range is needed to meet the disclosure rule for these files, and what each option would cost (for example, a change to the frozen writer, which would need a reviewed re-freeze before truth).

End with the two standing questions: for each choice, the one fact absent from the packet that would most change the answer; and every fact needed and not found. Set a word limit of at most 700 words for the answers.

## Current status to state as fact

At 19:16 on 19 November 2026 (UTC+8) the lead requested this consultation before setting the ranges. No range has been set. The truth stage will not be dispatched until the ranges are set.

## Sources to open (at least)

- `cl286_noise_controls_execution\amendment01\vendor\cl168_cross.py` — `ed64ad2adefa0032fb6e03cabbf4853692dc7e24aacef63a69b2798378d00902`
- `cl286_noise_controls_execution\amendment01\vendor\wrap_cl168.py` — `2396758924f8eb9dc1498192686e6959fa76d8d3f36faa244618acf0064d5301`
- `cl286_noise_controls_execution\amendment01\cl286_roles.py` — `cf8d52cb781e619286678fb6c95242cbe22c99d19d9145df2d62c734a78104bb` (`cross_guard`, `cross`)
- `cl286_noise_controls_execution\amendment01\cl286_truth.py` — `4e9dfcfa26f00f5a0387159b61397e76f6b4466cbab03a584945837b67203bb9` (order of roles)
- `cl286_noise_controls_execution\SPEC_CL286_v0_3.md` — `4f7030b3da600d0a5a2902ab0b4b50794edc15d0c817beb274ae0cd2d963c3a7`
- `cl286_noise_controls_execution\CODE_FREEZE_CL286_AMENDMENT_01.md` — `066ac17e6a83f55517d655ab6bb724f975a3737e37d03c5374c2f1311a053b2d`
- `cl350_review_cl286_amendment01\REVIEW_CODEX_CL286_AMENDMENT_01.md` — `3e805b0a3da3c4fb79d9ed2bd580b73438b50c8d8c681461610647191194fc0f` (finding 12 only, as a factual description of what CL168 writes; do not report its advice)
- `cl168_cross_seed_s2_s3\REPORT_CL168.md` — `db732e331bca89b1a605b064d09872137fe3a5ccc28587a1fe0de8ba1f262dce`
- the dev-truth access log `cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md`: entry 39 and its note 2 only, and how small cells are governed; do not copy other entries

Do not open the reviewer's gate records or the ruling file in `cl351_cl286_amendment02\`; they contain a proposed value. Open others as needed, within the rules of the cl324 dispatch. Check each listed SHA-256 first; stop if one differs.

## Output

In `D:\Codex\2026-10-23\task-5\cl352_draft_packet_round28\`:
- `DEPENDENCY_LIST_ROUND28.md`
- `PACKET_ROUND28_v1.md`, in English
- `SOURCES_ROUND28.txt`
- `CONSISTENCY_CHECK_ROUND28.md`
- `NOTES_ROUND28.md`

These have the same contents as for rounds 25–27. Reply with the five paths and their SHA-256. Do not send or dispatch anything.

The packet then goes through a fresh-session completeness pre-check, the reviewer's gatekeeping, and resolution checks, as in earlier rounds.
