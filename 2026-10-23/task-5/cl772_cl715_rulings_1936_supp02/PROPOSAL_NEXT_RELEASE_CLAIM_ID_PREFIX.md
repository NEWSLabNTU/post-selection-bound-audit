# Proposal for the next skills/tools release: claim ids that commit_gate does not recognise as tags

Tier 0 - if wrong we lose machine binding between sentences and claims in reviewer files; recovered by re-running the gate after the change.
Action: none

## Observation (second count, across sessions)

- commit_gate v4 recognises sentence tags only as `[C<digits>]` (`TAG = re.compile(r"\[(C\d+)\]")`), but accepts claims blocks whose ids use any prefix.
- Files that passed the gate with other prefixes, so their sentence-to-claim binding was never machine-checked: CL716 reading rule (R01-R05), CL716 ruling (U01-U03), CL716 supplement 01 (S01-S04), CL742 ruling (K01-K13), CL771 gate record (G01-G38). CL772 r1 drafts (R, D) were refused for other reasons and reissued with C ids.
- Counted once in TALLY on 2026-11-29 19:55 (cl772); the user ruled on 2026-11-29 21:33 that this is the second count across sessions, so under research-core section 8 it becomes a mechanism.

## Mechanism (for the next release)

1. commit_gate refuses a claims block whose ids do not match `^C\d+$`.
2. commit_gate refuses any bracketed tag of the form `[<Letter><digits>]` in the prose that is not a defined claim id.
3. Self-test gains two cases: a file with K-prefixed ids (must REFUSE) and a file with an undefined `[C99]` tag (must REFUSE).
4. Files already delivered are not reissued; their claims are still checked as claims, only the sentence binding was missing.
