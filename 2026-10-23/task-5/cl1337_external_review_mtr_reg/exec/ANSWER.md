## 1. Does the page contradict its cited sources?

**Yes.** I found one incorrect identification of a comparison, an overstatement about the AutoBot results, and a technical misdescription of two output columns. There are also two statements whose scope needs clarification.

### 1.1 The second positive W4 endpoint point is not a W4 point

**D1, line 140:**

> Reason: the W4 endpoint points are positive in both cells known to the writer [C72][C73], and the sign of W2 on ADE differs between predictors [N02].

**C72 — E11, line 208:**

> AutoBot WOMD 的终点 W4、W2 合并点为 37.069、6.818

This establishes a positive AutoBot WOMD W4 endpoint point of 37.069.

**C73 — E12, line 64:**

> 三种次要误差下 N6 − C-med 的三系统点值：minADE@6 为 −2.071，概率加权 ADE 为 −1.280，Top-1 FDE 为 +3.127。

The positive 3.127 is for **N6 versus C-med**, not N6 versus C-eval.

**D5, line 32**, defines W4_FDE as:

> `FDE(C-eval) − FDE(N6)`, positive when the already selected N6 trajectory improves the endpoint

The two points are positive, but they are not points of the same registered comparison. D2 also distinguishes the held-out comparison at line 199 from WOMD W4 at line 320.

The forecast rationale should identify the second result as an analogous held-out correction-versus-calibration comparison, not another W4 result.

### 1.2 AutoBot's pooled rows do not carry standard errors

**D1, line 109:**

> AutoBot's rows therefore carry points and standard errors, and MTR's pooled band has no AutoBot counterpart [N02].

**D5, line 45:**

> The pooled rows contain no standard-error field or numerical bound field [C29].

**D5, line 51:**

> The pooled W objects contain point, mm and support alone.

The statement is correct for nonsuppressed **per-seed** rows, but incorrect as an unrestricted description of AutoBot's rows. The preceding sentence about the absence of resampling is correct.

Strictly, the incorrect sentence is tagged N02, so this is the writer's misdescription of the amendment rather than a contradiction in the particular lines bound by C66 and C67.

### 1.3 The movement columns are correlations, not average displacements

**D1, line 38:**

> The movement columns average the displacement over six index-matched modes [C34], and at MTR each input returns its own six raw IDs [C33].

**C34 — E06, line 28:**

```python
motion = 1000. * np.linalg.norm(xy - xy[s0], axis=-1).mean(axis=-1).mean(axis=-1)
```

But the two actual output columns are defined in **C35 — E07, lines 118–119**:

```python
pooled=pooled_spearman(d, g), magnitude_motion=pooled_spearman(np.abs(d), m),
sign_motion=pooled_spearman(np.sign(d), m))
```

The intermediate movement quantity averages displacements. The two columns report Spearman correlations **with** that quantity. This is a technical wording error; it does not invalidate the stated reason for omitting those columns at MTR.

### 1.4 Two statements requiring scope clarification

- **D1, line 16:** “Unchanged: every registered element of the projection–sign addendum v0.10, of the signed MTR plan and its Annex W, and of every other registration [C03][C04][C05].”

  This is defensible if confined to the effect of adding S7 on previous registrations. It cannot describe the entire supplement. D2, line 266, imports the exact-comparison scope, and D6, line 61, says: “Each covered reading is computed a second time from the certificate-ledger scores”. D1, line 153, instead proposes: “They are not computed.” Part C is a substantive proposed exception to the existing obligation, not merely an application of formal-ledger primacy.

- **D1, line 100:** “E_FDE, H_FDE and Hdel_FDE are reported for every seed, with a failed seed's values archived and not interpreted [C62].”

  D5, line 22, says: “Failed seeds' error-class summaries retain the existing archive-only disposition [C04][C01].” The page should distinguish computing and archiving the failed seed's values from reporting its usability disposition. If “reported for every seed” means publishing the failed seed's numerical values, it contradicts the amendment.

## 2. Are registered elements missing?

**Yes. The clearest omission is N6-1se.** There are also missing qualifications concerning pooling, the placebo action populations and the projection–sign reader.

### 2.1 N6-1se and its registered contrast — Part C

**D2, Annex W, line 288:**

> Carry N6/S(F0), CG/C, N1–N5, S_donor, M1/M2/N6-1se with own-model fits, original exclusion sets/grids and no post-result reselection [C12].

**D2, line 347:**

> N6−M2 and N6-1se−N6 remain descriptive numerical contrasts.

D1, line 148, lists C(F0), CG(F0), N1–N5, S_donor, M1 and M2, but omits **N6-1se**.

It is also absent from the five certificate fixed columns in E14, line 53. The general description in E15, line 96, of the remaining descriptive arms does not establish a separate disposition for it.

Because Annex W imports the dual computation of descriptive policy readings (D2:266; D6:60–62), the page must say whether the certificate-side **N6-1se−N6** contrast is available. If it is unavailable, it should be included in the proposed exception and the corresponding reporting and bound provisions.

The supplied evidence establishes the omission from the page. It does not conclusively establish whether that particular contrast can be recovered by some other permitted computation.

### 2.2 A roster mismatch blocks the pooled point, not just the band — Part B

**D5, line 35:**

> The normal identity and support checks must establish the same ordered roster before using the algebraic equality between the mean of per-seed paired means and the seed-within-scene mean. A mismatch blocks the aggregate. This equality is for the point estimate; it adds no resampling or interval [C04][C05][C02][C01][C15][C16].

D1, line 108, states only:

> A roster that differs between passing seeds gives no pooled band [N02].

That leaves the pooled point rule at D1:101 insufficiently qualified.

For W4_FDE and W2_FDE, the amendment explicitly requires the common ordered roster **before pooling the point estimate**. The new MTR bootstrap does not remove that requirement. The page should explicitly block both the pooled point and the pooled band on a roster mismatch.

### 2.3 The two separate item 12a action populations — Part C

**D2, Annex W, line 285:**

> Carry donor/sign/rotation placebo constructions, separate replacement/native-mode action sets, declared numerator and denominator populations and arithmetic mean of per-fit ratios.

**D2, line 64:**

> The no-action baseline remains available even when q(S0) is outside R(S0).

D1:161 proposes a bound using the S0 displacement plus the largest displacement over legal replacements, then applies it to the numerator and denominator of an item 12a ratio “likewise.”

That does not specify the registered **native-mode placebo** case. Its candidates are the actual retained native six, with the independent full-64 no-action baseline. It is not a search over legal context replacements.

Since D1:159 promises a bound for each of the missing readings, the page should distinguish the two action populations and state the applicable bound or unavailability for each. A replacement-menu bound alone does not establish a bound for the native-mode menu.

### 2.4 The S7 hook and reader-amendment requirements — Part A

The proposed S7 extension follows the K4/K5 precedent, but three procedural requirements of that precedent are not fully stated.

| Registered element | Source | What D1 leaves unstated |
|---|---|---|
| Projection hook **after item 12** | D4:74; D3:151 | D1:59 specifies the single read, but not the hook's position within it. |
| Donor-sequence digests recorded by both producers | D4:75 | D1:36 requires recomputation and comparison, but does not expressly require recording the hook's digest as well as item 12's digest. |
| Outputs through rows added by a reader specification amendment | D4:75; D3:153 | D1:40 specifies the shape of the summaries, but not the amendment through which those outputs are authorised. |

In particular, **D4, line 75**, says:

> Outputs go through rows added by a reader specification amendment, structured as S1's rows 273–286 with the site name and site_index replaced

Matching the structure of those rows and registering their use in a reader amendment are distinct requirements.

K4 and K5 originally govern S5 and S6. Their relevance to S7 comes from D1's express adoption of that extension-site precedent, not from an assumption that the NDPNet/DenseTNT contract independently registers MTR.

### 2.5 Two projection rules worth making explicit

These are already substantially incorporated by reference, so I would distinguish them from the definite omission in §2.1:

- **Exact tier arithmetic — D3:72:** “Tier comparisons use exact rational arithmetic on integer counts.” D1:45 repeats the thresholds but not the comparison arithmetic.
- **Empty donor pools — D3:168–169:** “A window with an empty pool keeps all its actions in L, K and p, and contributes nothing to the donor entry.” Such windows are also counted and reported. This case can occur under the draw construction shown in E08:110.

I would not count fixed6, replacement groups or the movement columns as silent omissions: D1:38 expressly identifies and proposes their exclusion. Likewise, the new MTR resampling is expressly distinguished from AutoBot's no-resampling rule.

## 3. Materials still needed

**None to establish the findings above.** The supplied documents are sufficient to answer both existence questions affirmatively.

For an exhaustive check of the remaining citations, however, I would need the following omitted material:

| D1 claim | Material | What remains to be checked |
|---|---|---|
| C05 | `SIGNATURE_B_WOMD.md` | Actual signature scope and knowledge declaration |
| C17 | `SUPP02_MTR_WOMD_PROJECTION_12B_20261222.md` | Synthetic acceptance requirement and first-read release status |
| C23 | `FREEZE_RECORD_PROJECTION_SIGN_v0_10.md` | Actual freeze status and version binding |
| C27 | `admin_join_10587.txt`, line 21 and relevant surrounding record | DenseTNT completion, date and result-file disposition |
| C45 | `projection33.py` | Candidate projection implementation, if its conformity is to be checked |
| C70 | `endpoint34.py` | Actual retention and handling of the replicate means |
| C71 | `SUPP04_MTR_WOMD_FDE_AGGREGATES_20261222.md` | FDE failure isolation and no-reread instructions |

I would additionally need the full certificate delivery discussion referenced by E15 — particularly its section 3 — and the relevant journal-writing code to determine the actual recoverability of N6-1se and resolve the apparent FDE-storage question raised by E14:51. The presence of `FDE` and `gain_FDE` in that column list alone does not prove that individual FDE values are persisted.

No evaluation labels, protected result values or new evaluation read are needed for this documentary review.