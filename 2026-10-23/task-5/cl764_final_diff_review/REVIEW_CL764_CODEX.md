VERDICT: REVISE

The receipt passed and all 18 digests matched. This was a static review of the specified code, diffs, tests and rehearsal records.

**Items 1–8.** The Top-1 tables and marginals, window centering, matched identities, nested and pair-equal means, three-system arithmetic means, shared stream-11 draws, registered stream-1 draws, inclusive g/h and type-7 quantiles implement the specified calculations. Items 6–7 use training weights, any-two identities and window RMS scales. Item 8 averages signed coefficients before branching for observed and reference projections and handles zero projection and zero denominator separately. Item 5 introduces no inferential threshold.

Two qualifications matter. In `supp07.py:228–232`, a recording with no adjacent pair of derived windows disappears from the denominator for dropped recordings, as does a day containing only such recordings. Count those units from the declared population or explicitly label the restricted denominator. In v0.15 §3(7), line 38, the equal-scale identity requires a **positive** common scale. With constant gains within each window, the ratio is 0/0 and `supp07.py:319` correctly returns undefined.

**Item 9.** `run_planted.py:409–421` protects the computation only. An unavailable module at the deferred import, or a quota error while flushing the new JSON, escapes before DONE and MANIFEST. P26 injects a compute exception only. Separate failure-record persistence from ordinary group completion and qualify the freeze record's “any exception” claim. WALK line 10 and EVIDENCE line 13 should identify the surviving evidence when the new file itself is missing or partial. Recomputing from real gains requires a separate ruling.

**Reporting.** After 05 precedence and an existing L*, the four branches partition the eligible cases. In v0.15 line 60, specify the in-range wording for (d) explicitly: borrowing (a)'s first-clause rule must not borrow its tail description. R10's row (d) should match.

**Provenance.** `supp07.py:40,356` embeds v0.14. Bind the deployed r3 package and its implementation-base digest to the final signed protocol and timestamp in WALK/EVIDENCE before real access. EVIDENCE line 11's sub-1e−12 comparison applies to slots; C16 reports an action-level difference near 1.9e−12. C15 line 36 should distinguish the count g=3 from the registered position 4/1000.
