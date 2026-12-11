# Changes to the WOMD single-read reader specification, v0.2 to v0.3

Line numbers identify the original v0.2 file. When several rows shared the same text, one entry lists every affected line.

### v0.2 line 3 · Version following the three rulings

**Before.** Draft v0.2 for reviewer disposition

**After.** Draft v0.3

### v0.2 line 155 · Disposition 8 · forecast conventions

**Before.** Only the single binary hit field for this category awaits Open 8. P10–P12 have three independent outcomes each.

**After.** For a defined pooled AF W2 state report `not scored: categorical forecast`. For W2 NA report `not applicable` with no category marked. Score the second and third items of P10–P12 independently on their own binary events and required quantities. Report counts by item under row 272.

### v0.2 line 155 · Disposition 7 · forecast conventions

**Before.** A finite out-of-range applicable instance decides a miss even on incomplete support. Open 7 governs the pending status and tally fields in the remaining incomplete cases.

**After.** Apply the ordered decision in Disposition 7 to unrounded values. Row 267 reports all ten outcomes, including each not-scorable reason.

### v0.2 lines 247–264, 266–286, 288 · Disposition 4 · remove the obsolete veto cross-reference from the other annotation rows

**Before.** see Open on veto

**After.** Removed the obsolete cross-reference.

### v0.2 lines 265, 287 · Disposition 4 · signed grades

**Before.** Matched: positive iff lower>0.5 and point≥0.55 and no sign veto; no signal iff entire band in [0.47,0.53]; otherwise indeterminate

**After.** Use the distance-rank-matched signed quantity and F95. With n≥150 and a computable point and band, return `criterion met; two-tail veto not registered; grade not assigned` if lower>0.5 and point≥0.55, or `no signal` if the whole band lies within [0.47,0.53], endpoints included. Return `cannot judge` in every other case

### v0.2 lines 265, 287 · Disposition 4 · grade population

**Before.** Annotated final L≥2, per seed/side; own defined support

**After.** Annotated final L≥2, per passing seed and side on its own defined support

### v0.2 lines 265, 287 · Disposition 4 · insufficient support and missing inputs

**Before.** Count n, missing class/pair or abstaining oracle excluded as applicable; n<150 indeterminate; Open 4 awaits the two-tail veto criterion for the final signed grade when its numerical positive test passes

**After.** Count n and exclusions as applicable. With n<150 or a required point or interval unavailable, return `cannot judge` and identify the reason. Apply Disposition 4 to paper wording

### v0.2 lines 405–406, 409, 412 · Disposition 8 · categorical forecast fields

**Before.** Missing required operand → inapplicable; separate component statuses, no NA as other. P3 small cell per A:479. Open 8 awaits only the single binary hit/miss field for the observed W2 category

**After.** For a defined pooled AF W2 state, report the observed category, the three stated probabilities in order and `not scored: categorical forecast`. If the W2 state is NA, report `not applicable` with no category marked. Keep this item outside the hit/miss counts

### v0.2 lines 418–427 · Disposition 7 · ten event decisions

**Before.** Name every miss, value, applicable seed/pair count; a finite applicable miss decides the event. With empty support or an undefined required point and no known miss, the event status and its contribution to the ten-entry tally await Open 7

**After.** Apply Disposition 7 in order to instances whose seeds all passed. Any finite out-of-range value → `miss` (list every violating instance and value, even if another input is missing). Empty set → `not applicable: no applicable instance`. Any remaining required value without a finite real result → `not applicable: undefined value` (name each affected instance). Otherwise → `hit`. Use unrounded values and inclusive interval endpoints

### v0.2 line 428 · Disposition 7 · fixed-denominator tally

**Before.** Number of the ten predictions hit, with values/identities for every miss

**After.** Report `h hit, m missed, k not scorable` with h + m + k = 10. Include counts of passing seeds and applicable pairs/directions, every miss with its instance and unrounded value, and every not-scorable entry with its reason

### v0.2 line 428 · Disposition 7 · tally presentation

**Before.** Keep all ten entries visible. A finite applicable miss is decisive. Open 7 awaits the status and tally contribution of an event with no applicable instance or an undefined required point and no known miss

**After.** Count both not-applicable statuses in k. Name each instance with an undefined value for that status. Show all ten entries and omit the hit rate

### v0.2 line 432 · Disposition 8 · add the required report tally

**Before.** No addendum item-count row followed row 271.

**After.** New quantity row 272 reports the 17 binary item counts, including separate P13/P14 statuses, and lists four categorical items separately. It preserves small-cell P3 as unavailable with its registered reason, excludes archival P1′ and omits a hit rate.

### v0.2 line 467 · Disposition 4 · stand-in check

**Before.** including any reviewer-disposed Open case

**After.** including the three signed-grade labels and the wording restriction in Disposition 4

### v0.2 line 521 · Distinguish the six earlier rulings from the three added below

**Before.** These six lead rulings

**After.** The following six lead rulings

### v0.2 lines 547–551 · Move items 4, 7 and 8 into the dispositions section and leave Open empty

**Before.** Open listed a pending two-tail veto for the signed grade (549), event status and tally for incomplete support (550), and a binary score for categorical W2 items (551).

**After.** Three binding entries under “Dispositions of 2026-11-20” cite the authenticated CL434 dispatch. Disposition 4 binds the three signed-grade labels, eligibility and paper wording. Disposition 7 binds the ordered event decisions and ten-entry tally. Disposition 8 binds the four categorical outcomes and 17-binary-item report. The Open heading now has an empty body.

### v0.2 line 555 · Account for row 272

**Before.** 270 data rows

**After.** 271 data rows

## Full-text comparison

From `cl430_womd_reader_spec/out/`:

```powershell
git -c core.autocrlf=false diff --no-index --no-ext-diff --unified=0 -- SPEC_WOMD_READER_v0_2.md SPEC_WOMD_READER_v0_3.md
```

The full-text comparison shows no other difference.
