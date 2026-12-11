# Review round 2: verdict and disposition of its non-blocking items

- Review: `API_REVIEW_ATTEMPT4/RESPONSE_TEXT.md`, **VERDICT: PASS**. Reviewer: `claude-fable-5-1`, effort high, served by
  the same model (REVIEWER_IDENTITY.json: no fallback, stop_reason end_turn). This is a **same-family provisional**
  review: the OpenAI credit ran out at the first attempt of round 2 (ATTEMPT2, HTTP 429, nothing processed), and the
  user had authorized the Claude fallback. ATTEMPT3 (effort xhigh, 64,000 max tokens) spent all of its output on
  thinking and returned no verdict; ATTEMPT4 is the usable one.
- Round 1 (`API_REVIEW_ATTEMPT1`, gpt-6-astra, cross-family) was BLOCK; its five items were fixed (REVIEW1_FIXES_V1.md)
  and round 2 confirmed each in the code.
- Reviewer scores do not unlock the test split, revise the contract or prove anything about venue acceptance.

## Non-blocking items

1. **Complete-run acceptance on real trainer output.** Done before launch, as suggested:
   `test_accept14_real_complete_v1.py` on the server (`SERVER_TESTS/t0450`) fed sanity round 3's lraw1001 through
   supervisor `classify_run` (COMPLETE), remote `batch_evidence`, `decode_gz`, `check_returned`, `complete_run`,
   `diagnostics_check(complete=True)` and `diagnostic_gates`, as `accept_runs` calls them: 200 step rows, 20
   validations, step-0 12.68, gate pass, no evidence failure. No code changed.
2. **Post-load check does not subtract siblings' remaining headroom.** Accepted residual: the measured growth past the
   6,144 MiB reservation is about 1 GB per run (Q reserved peak 7,186 MiB), inside the 2,048 MiB margin the user kept;
   the scheduler's admission check does subtract siblings' unallocated caps. No change (it would alter the reviewed
   closure).
3. **One malformed COMPLETE run would fail the whole batch terminal.** Accepted residual: it needs on-disk corruption of
   bytes the parent already verified; the evidence is still returned and every run can be re-judged offline. Noted for
   a later version.
4. **Recorder cap vs. a full run.** Measured: rolling snapshot 89 MB (178 MB at its replacement peak), steps about 8 MB,
   scheduled diagnostics about 15 MB. In sanity, L (lr 1e-4) had no pre-clip norm above 100 in 200 updates; Q
   (lr 3e-4) had 5 of 100 above 100, giving 1 anomaly row. Even 5% of all updates over 100 adds about 76 MB (total
   about 277 MB < 335 MB). Only an anomaly every 10 updates for the whole run would overflow; such a run would very
   likely fail the numerical gate anyway. Accepted residual.
5. **One-shot readback vs. worst-case volume.** Realistic volume about 180 MB base64 against the 512 MiB cap.
   Accepted; a repeat readback would need a new entry.
6. **Rare non-training failures not re-admitted** (deadline while waiting for the lock; CUDA OOM at the reservation).
   Accepted residual; such a run is CHILD_FAILED / UNKNOWN and its records are kept.
7. **6 h per run under three-way sharing.** The user's ceiling; with CL107 present at most two of ours fit, which is the
   case sanity measured (2.5-4 h estimated per run). A time-out is reported with its phase.
