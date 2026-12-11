# K bounded-bracket real-input local preparation report V1

Status: `PASS_LOCAL_STABLE_INPUTS_ONLY`

This report covers local preparation only. No server connection was made, no
numeric array was opened, the real execution policy was not modified, K was
not computed or frozen, and A4/GPU/training were not started.

## Prepared scope

- Contract: `SF-OBS-BOUNDARY-20261026-v1`.
- Roles: complete frozen D0 (174 parents) and A (45 parents), inputs only.
- Engineering records: D0 60,830; A 17,620; total 78,450.
- Receipt copies: 219, each bound to the accepted catalog and its SHA.
- A timeline metadata: four fixed files, yielding exactly 45 frozen A parents;
  non-A rows retained by the reviewed adapter: 0.
- `A_future_read=false`; `B_access=false`; no targets, DB, maps, exclusions, or
  numeric arrays were opened by this preparation.
- Missing-ego-pose compact gate projection: 0 missing across the accepted 352
  parent read-1 scope.
- Anchor-comparison compact gate projection: complete D0/V0 comparison with
  28,770 differences, pinned to the accepted full report; row-level details
  are deliberately not uploaded because the full file exceeds the 8 MiB
  per-item loader cap.

## Capacity check

- Stable upload items: 259.
- Raw files: 6,172,982 bytes.
- Canonical package JSON: 8,242,683 bytes.
- Gzip: 1,353,711 bytes.
- Base64 gzip: 1,804,948 / 2,097,152 bytes (86.1%).
- Largest allowed individual upload remains 4 MiB in the stable preparer and
  8 MiB in the reviewed plan loader; all prepared items pass.
- Input-array bytes reported by accepted receipts, but not opened here:
  D0 10,355,479,824; A 2,999,556,960.

## Local checks

1. Python 3.9 `-I -B` syntax check: PASS.
2. Stable preparer: PASS after two fail-closed local-only corrections.
3. Exact stable validator: PASS (`D0=174`, `A=45`, `A timelines=45`,
   `max_records=78,450`).
4. Finalizer syntax check: PASS.
5. Finalizer given the authorization template instead of an authorized policy:
   refused with exit 2 before creating output, as required.

The two stopped attempts are preserved:

- `STABLE_BUNDLE_V1` is incomplete. The first stop exposed a wrong hard-coded
  frozen-table total (489 instead of the actual 443). The second stop exposed
  an incorrect source lookup for `interface_observations.py`.
- `STABLE_BUNDLE_V2` is the only passing stable bundle. The preparer now checks
  the exact frozen role counts D0=174, V0=133, A=45, B=91 and pins the reviewed
  S2 source at its actual location.

## Exact pins

- Stable summary: `0e8757e7a69c5f332c226bbf09e621ccdace66c7a5f277e6838dfe0888b90293`.
- Finalization inputs: `8ee70087c8b1c24bd6841979ecba042ef24fcca1afbc53ad30959b20e0598c49`.
- Authorization template: `d39fbe35961690c9f93eb84e6cadd5079f234807fc00bbc6a1c34443afed7212`.
- Exact K control request: `5d80df7ce1df62fbbabb657d347e78a2c7f45ebb50111a8213b29010f122f00b`.
- D0 catalog: `d1a04be33d22f37eddf6af3804dec2147e1cc5fac441003ee8de85643101539b`.
- A catalog: `b0d904ea0548c2af7e6a504db442c28b75c346a880fedd44d7adda315382f645`.
- Missing-pose projection: `136f21fa076eaee4ea951248bc46a5b01b29a9dfd0736717c934007328544013`.
- Anchor-comparison projection: `f33e7d6d705055323676b585889dbe9822fad4d930d94c5a5366b43ba27a8452`.
- Preparer / validator / finalizer:
  `c7da7ccfaafad6e44d5cd40d3792f63178db43ee3423d530edeece497ebf3e1c`,
  `d701b08ca42cf901e79c6fb20a483003ad9c36f3fd230e421ac4f4d00a6b2f43`,
  `9e10b985796105fceddaa8f73ba2837f3a5f3062e819cd901781efdc4217c7ac`.

## Still required

The prepared bundle is intentionally not executable. The following remain:

1. Explicit user authorization of the exact `input_only_K` policy derived from
   the template, including a time-bounded expiry. This is authorization to run
   the already reviewed bounded check, not a K freeze.
2. A fresh server clock record (at most 24 hours old).
3. Run the local finalizer with those two exact pins; it will produce plans and
   an unapproved request, or refuse without writing output.
4. Fresh cross-family limited review of the finalized spec, plans, request,
   authorized policy, and clock.
5. Separate user approvals for one-shot upload and one-shot real read.
6. After the result, an explicit user decision is still required to freeze K.

The active `read2-final-20261105-hold` and the current all-locked real policy
remain unchanged by this work.
