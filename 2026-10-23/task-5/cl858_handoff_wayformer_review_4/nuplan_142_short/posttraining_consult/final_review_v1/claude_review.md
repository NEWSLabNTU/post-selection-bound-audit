# Independent review: MTR post-training replication registration, signature candidate v1

**Verdicts: A (nuPlan) REVISE; B (WOMD) REVISE.** Both need only narrow text repairs, and no settled scientific choice needs reopening.

I had only this text. The verbatim imports (C16 §§2–4, C05 §§3.3–4.5, C07, C12 §7), the hashes and the inherited counts are unverified, and the READY-after-repair judgement assumes they say what the text claims.

## A — nuPlan: REVISE

**Blockers**

1. **The in-place comparison has no executable scope.** §3 adopts "a separately identified in-place comparison" and §11 calls it "an order-sensitivity reading". However, §5 has no row for it, §8.6 has no outcome clause, and §8.6.3 says "This revision adds no experiment". The actions, seeds, support, label-scored versus label-free status, access and reading are all unstated. §7 fixes exactly this for the B4 scalar; the in-place comparison needs the same treatment.
   - *Repair:* add one §5 row giving the action set, seeds, support, ledger, whether it is scored in the planned formal access, and "point-only, no threshold". Alternatively cite the governing clause if one already exists.

2. **Delta_MTR is ambiguous when a fit fails F3.** §8.6.1 defines it over "the three registered native day-equal S0 Top-1 ADEs" and says a failed gate "removes scientific headroom interpretation for that checkpoint". §8.6.5 instead requires "all three eligible systems" and says one checkpoint cannot supply "the registered three-fit Delta". With two usable fits and one failed, Delta is either a three-fit mean including the failed fit or NA. Every Delta-relative theta, control and held-out sentence depends on which.
   - *Repair:* one sentence choosing either "computed from all three registered fits regardless of F3" or "NA unless all three pass", plus the consequence for §8.6.2.

3. **The prior-knowledge disclosure in §2 is incomplete.** It covers AutoBot development and CL800 but says nothing about AutoBot held-out results (N6 minus C-med, S minus N6) or any Wayformer nuPlan outcomes. Since §8.6.2 pre-registers those same held-out contrasts for MTR, their known or unknown status changes how "prospective" reads. The deferral to "the owner records any additional results" is acceptable only if those items are named.
   - *Repair:* add explicit known/not-known lines for both, or make them mandatory fields of the Signature A record.

**Suggestions (non-blocking)**

- **Competing sentence texts in §8.6.2.** The table is headed "Fixed sentence template" and uses "alone", while the later text says the C05 sentences with "only" govern and the table is "an explanatory rendering". Rename the header so only one fixed text exists.
- **Dangling "§5A" in §7 step 4.** "under §5A order" should read "C19 §5A", because this document's §5 is the reuse map.
- **Delta lock versus action scoring.** §8.6.1 locks Delta "before computing or seeing any formal or certificate policy gain", but §7 step 2 computes action-level gains in the same join. Say explicitly that keyed primitives may be written before the lock, while aggregates and policy gains may not be read.
- **Cell 1 template.** The "{AutoBot | MTR | both models} contained zero" slot allows "MTR" alone, which contradicts the known AutoBot bands. Restrict it to "AutoBot | both models".
- **Stale status text.** §10 says "not a launch, execution audit or signature gate" and §9 says "This English draft", in a document titled as a signature candidate.
- **Missing position case.** The joint-position table omits the case where x is outside both bands on opposite sides. Add "report numerically".

## B — WOMD: REVISE

**Blockers**

1. **The signature scope omits the action and output conventions.** Annex W imports "§§3.1 and 4 (output, feature and checkpoint conventions)". However, the compact-versus-in-place edit convention and the "Output binding already settled" paragraph (64 probabilities, tie rule, storage) are in §3, not §3.1. The Signature B list in §11 also omits the context-edit ruling. As written, the WOMD replacement and deletion menu semantics are unsigned.
   - *Repair:* import §3's action convention and output binding by name, and state whether the in-place sensitivity runs on WOMD.

2. **The text contradicts itself on whether this is the WOMD registration.** The annex is titled "WOMD registration". Yet W.5 says "Carry signed MTR packing clauses into the eventual WOMD registration", the §9 table lists "Separate registration and reader release", and Annex W allows "an explicitly identified subsequent annex". A reader cannot tell whether Signature B freezes the WOMD estimands, or whether packing and dual-scoring scope are still open.
   - *Repair:* state that Signature B is the scientific registration, bind packing now by citing C01 §10.4, and list only reader and access release as remaining.

3. **WOMD checkpoint designation is not explicit.** §4's ruling and table name only nuPlan runs, seeds and paths. W.1 says only that epoch counts are "those of signed MTR".
   - *Repair:* one sentence fixing the WOMD seeds and "completion of the final configured epoch (N)" per predesignated run, with identity receipts pending.

4. **The prior-knowledge disclosure omits AutoBot's WOMD results.** W.1 discloses AutoBot development and CL800, but not whether AutoBot's W4/W2/W1/W3 results or WOMD noise results are known. Those are the direct precedent for the A–E language.
   - *Repair:* state known or not known, or require it in the Signature B record.

**Suggestions (non-blocking)**

- **Fold rule.** In W.2, specify how the "integer SHA256" is formed (hex digest to big-endian integer, UTF-8 input).
- **Seed fallback.** Delta_MTR_W is defined as a mean "over the usable designated fits" and then set to NA for one usable fit. Put that exception in the definition itself.
- **Single-read ordering.** The wrapper's m depends on seed 07's usability. State how that is settled within the one-read-per-seed plan.

## Checked and found sound

- **Estimands:** the sign convention, the W1 = W2 + W4 identity, the completeness of the A–E states, the 36-column F0 count, the noise and retest branch orders, the B4 identity and its scalar sufficiency, and the √31 statement.
- **Portability claims:** the separation of nested-refit (WOMD) from frozen-policy (nuPlan) claims.
- **Evidence boundaries:** runtime bindings, checkpoint hashes and consumption receipts are correctly labelled as later execution evidence. The A/B signature separation and the zero-access authorization are clear.