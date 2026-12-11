# Independent review of v2: Signature A (nuPlan) and Signature B (WOMD)

**Verdict: both READY for owner signature of these bytes.** I had the candidate only, so the cited sources (C01–C56), the v1 diff and the verbatim incorporations of C16 and C05 are not verified.

## Signature A (nuPlan): READY

**F3 versus native scale (§8.6.1, §8.6.5).** The distinction is clean and consistent.
- Delta_MTR is the three-seed formal-ledger mean, locked before any formal or certificate policy gain.
- A failed F3 does not erase a valid native input; it is reported separately and keeps its restriction on downstream interpretation.
- No two-seed, single-seed, AutoBot or certificate substitute is allowed, and no access is added.
- §8.6.5 says the same in both directions: one usable fit cannot supply the scale, and a failed F3 does not make a valid input missing.
- Whether a failed-F3 seed's formal-ledger native value actually exists depends on C01's access definitions, which I could not see. The "valid and available through the registered accesses" condition makes the rule determinate either way.

**Surviving readings (§8.6.1 table).** I read the five rows as coherent, with row 5 governing.
- When the scale is unavailable, policy gains (theta, U, selector matrices, the B4 OOF panel) stay uncomputed.
- Rows 2 and 4 preserve only non-policy or separately authorized outputs, such as per-fit headroom in mm, ranks, additivity and eligible directed pairs.
- The table keeps missing scale, failed F3, incomplete fits and missing bands distinct, and three-fit requirements are not relaxed.
- This matches §7 steps 2 and 5, where the oracle panel is selected before the lock and nested fitting comes after it.

**B10 scope (§5 closing paragraph).** The control is bounded: seed 20261007 only, compact versus in-place on every replacement in the bound timing list, same replacement identities, not an all-seed endpoint. It is kept distinct from the per-seed permutation and changed-batch work, and the Wayformer count is disclaimed.
- §3 also illustrates an in-place deletion input, but no section attaches a scored reading to it. I take §5 as controlling, so in-place deletion is unscored. I do not flag this as material; if the owner intended otherwise, that would be a scope change rather than a clarification.

**B4 (§7), NMS/Top-1 (§3.1), held-out wording (§8.6.2), noise branches (§8.6.3–4).** These are internally consistent, and I found no ambiguity that changes what is scored or claimed.

**Knowledge declaration (§12.A).** It is separate, blank, means "uncompleted" until filled, and is bound to the signing record rather than edited into the candidate bytes.

## Signature B (WOMD): READY

The Annex W header makes B self-standing, and §11 confirms that A does not imply B.

- **Edits and outputs:** explicitly imported from §3 and §3.1 (compact deletion with no admission, compact replacement, 64-query storage, actual NMS six, lowest-raw-ID tie rule).
- **Epoch:** final completed epoch 40 per predesignated WOMD run. The nuPlan paths in §4's table are expressly not imported.
- **Order:** WOMD has its own remove-and-restore-last comparison per seed (C08 §4 item 6, CL197 §3A), expressly not the nuPlan seed-07 writeback.
- **Packing:** formal groups of 128 plus a one-action certificate, formal primacy, scene weighting and Delta_MTR_W rather than Delta_MTR. Noise and non-ego ledgers are outside dual scoring.
- **Access:** one process per seed, formal before certificate, no certificate refit, and no import of nuPlan's fifteen noise accesses.
- **B4 scalar:** excluded in three places (Annex W header, W.5, §11).
- **Scale and seeds (W.2):** the definition and the usable-seed table agree, with NA at one or zero passers.
- **Endpoints (W.3):** the A–E branches are exhaustive and ordered.
- **Knowledge declaration (§12.B):** separate from §12.A, with WOMD-specific named outcomes.

One observation, not material: the header imports §3.1's uncertainty and projection definitions, but W.1 maps no WOMD uncertainty or projection reading. I read these as dormant definitions, since no WOMD support is registered for them, so nothing extra is scored.

## Implementation receipts (not part of either signature)

These are correctly labelled in §§3, 4, 9, 11 and W.1 as later execution evidence:

- the MTR editor and adapter runtime binding, and the no-reranking check;
- final attempt IDs, hashes and archive receipts for seeds 07 and 08, and zero-based epoch verification;
- S4 and the synthetic-future checks;
- MTR's own tie inventory and the timing-list identities;
- WOMD physical-identity-to-row mapping, actual consumption and run paths;
- reader and label-access releases;
- the completed §12 declarations in the signing records.