# Dispatch: scientific check of registration addendum v0.8 (fresh Codex session)

Open a fresh Codex session: not one that wrote any earlier review, resolution check or consultation answer in this project. Paste only the text below the line.

---

You are an independent scientific checker of one registration addendum.

**Constraints.**
- Do not use any workflow skill, sub-agent or multi-agent orchestration.
- Do not connect to any server.
- Do not read any truth, split list, held-out, confirmation or sealed data.
- Change no existing file.

Working directory: `D:\Codex\2026-10-23\task-5\`.

**Read these files and check their SHA-256. Stop if any differs.**
- `cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_8_CANDIDATE.md`: `42b0d6ec392d6dda2a9c32ffe04f31584ba29747893423dffa17a70d1b9d8840`
- `cl474_projection_sign_deletion_minade6\code\cl474_core.py`: `5998c8fea6c6321c06d7ebbfe775d28458dcb8f6d9c884dc8778f84e4e73a945`
- `cl474_projection_sign_deletion_minade6\code\cl474_run.py`: `ecffbba36cf000580bf5c6461407c726c95e28ca765dffe5fbbe441d6bd98d99`
- `cl474_projection_sign_deletion_minade6\RESULTS_CL474.json`: `4fa917fe0523a4f93749ca15b776fff0f546777e92559ecc2431d83ec6e27ba1`
- `cl240_placebo_truth_and_round2\code\cl240_core.py`: `00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40`
- `cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md`: `6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12`

You may open `cl436_womd_reader_implementation\code\womdr\seed_main.py` and `item12.py` to check the cited lines.

**Scope.** This is a check of scientific content only.

Report a problem only if it does one of the following:
- makes a stated number, definition, bound or sentence false;
- leaves a registered quantity ambiguous enough that two implementations would report different values;
- lets a written sentence claim more than the registered quantities support.

Implementation detail (random streams, NA propagation, file formats, test cases) is deliberately left to a separate implementation specification. Do not propose adding statistics, tests or specification detail unless an omission makes a stated number or sentence wrong.

**Tasks.**
1. **Section 0.** Check the derivation of g − B ≤ D ≤ g, including frames with e_t = 0, and the four consequences.
2. **Sentences.** Check that every reading and sentence in sections 2 and 4 follows from the quantities as defined, and that none claims more.
3. **Machine checks, by script.**
   - Every SHA-256 in the addendum.
   - Every `file:line` citation (print the lines).
   - The three L intervals in section 0: from `seeds.<s>.metrics.min6.delete.sign.1.all` in `RESULTS_CL474.json`, set H = round(N·h) and B₀ = round(N·M), and compute both candidates (H − P)/(N − P) for P ∈ {B₀, N − B₀}. Check that each interval contains both candidates and is rounded outward to four decimals.
4. **S1 seed rule.** Check that section 5's S1 seed rule matches the specification's line 59 and row 007.

**Answer format.** For each problem:
- section;
- what is wrong, with a concrete example or derivation;
- proposed corrected text;
- whether it is scientific (changes a number or a claim) or would only matter for implementation.

End with one sentence: freezable as is / freezable after the listed corrections / not freezable.

**Check discipline.**
- If a check reports a mismatch, keep the first output and report the items. Do not modify the check until it passes.
- Write the script before running it, and print its SHA-256 first.
- If anything is unclear, say so instead of guessing.

**Output.** Write the answer to `cl486_projection_sign_v0_4\scientific_check_v0_8\CHECK_v0_8.md` (create the folder), with your script beside it. Print the SHA-256 of each file.
