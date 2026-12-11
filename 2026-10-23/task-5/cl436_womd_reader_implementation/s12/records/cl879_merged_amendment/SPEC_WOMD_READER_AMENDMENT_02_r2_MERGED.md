# WOMD reader specification v0.3 · consolidated amendment 02 r2 candidate

Tier 1 - Pre-read clause draft for owner-mediated cross-family final review. An error can be corrected before the single candidate rebuild.
Action: none

Prepared by Codex for CL298. Inputs are the published reader specification and Supplement 04, the D and existence-check ruling, CL878 r2 as corrected by CL879, and the named dev34/r3 references. This draft replaces the earlier amendment 02 candidate for review. Published v0.3, projection amendment 01 r3, Supplement 04, dev34, r3 and their historical receipts remain the authenticated baselines [C04][C05][C07][C02][C01][C06][C08][C09].

## 1. Proposed clauses

### 1.1 Three-second Top-1 endpoint error

At the existing all-30-scoring-frame eligibility boundary, 3 s FDE is 1,000 times the Euclidean norm of the selected trajectory's frame-30 xy error in the registered coordinate system, in mm. Original-ledger actions use that action's stored, verified first-argmax Top-1. The final-scene census, identities, native exclusions and frame-eligibility rules are the existing ones [C04][C02][C01][C19].

Supplement reader v0.3 lines 171–173, rows 009–011, by adding three per-seed descriptive aggregates. Let `J_F(a)` be the in-memory original action FDE, `J_F(S0)` its native counterpart, and `L` the registered number of outside candidates [C04][C01].

| Aggregate field | Scene-level quantity reduced with equal scene weights within each seed |
| --- | --- |
| `E_FDE` | `J_F(S0)` for every final scene, including scenes with L=0 [C04][C01]. |
| `H_FDE` | `max(0, J_F(S0) − min J_F(a))` over the existing legal replacement set, with abstention and zero extension when there is no positive legal opportunity, including L=0 [C04][C01]. |
| `Hdel_FDE` | The nonnegative best FDE gain over the existing policy-legal deletion set on L≥1. At L=0, do not evaluate a deletion candidate for this oracle. Contribute zero and preserve the scene in the all-final denominator [C04][C01]. |

Select the oracle winners afresh in FDE. Use the existing legal action identities and registered tie convention where winner identity matters in RAM. Never reuse the ADE winner for these FDE oracles [C04][C01]. The policy-legal Hdel remains distinct from the all-occupied-slot deletion descriptor in row 012. Failed seeds' error-class summaries retain the existing archive-only disposition [C04][C01].

Use the existing three aggregate forms and reductions wherever they can be reused unchanged, with the applicable registered small-cell rule. These additions have no endpoint state, threshold or interpretation. CL879 permits point, unit and supporting-scene count when obtaining the existing aggregate form would require new aggregation logic [C04][C01]. **Proposed implementation.** Use point, mm and count for these three fields. The dev34 bootstrap also requires Hcomb, computes H/E and other legacy quantities, and has no isolated three-field entry point. An FDE bootstrap or a change to the legacy reducer would add unnecessary computation or risk disturbing existing values. Report use of the point-only option in the later candidate delivery [C01][C14][C13].

### 1.2 W4 and W2 descriptive endpoint companions

Supplement reader v0.3 lines 393–394, rows 232–233, and Supplement 04 lines 429–430 and their interpretation and pooling clauses. Add two separately identified descriptive rows. Each uses its corresponding ADE comparison's scene roster, arm decisions, fold and fallback choices, passing seeds and weights [C04][C05][C02][C01][C10].

| Aggregate field | Signed paired difference within the same seed and scene |
| --- | --- |
| `W4_FDE` | FDE(C-eval) − FDE(N6), positive when the already selected N6 trajectory improves the endpoint [C04][C05][C02][C01]. |
| `W2_FDE` | FDE(N6) − FDE(S(F0)), positive when the already selected S(F0) trajectory improves the endpoint [C04][C05][C02][C01]. |

Pair both realized trajectories inside the scene before reduction. A missing or misbound operand cannot silently shrink a roster or change a weight. Use the existing passing-seed rule. With two or three passers, weight them equally within each shared scene and then weight the distinct final scenes equally. Use the existing two-of-three qualification when applicable. With one passer its estimate remains descriptive and the pooled quantity is unavailable. With no passers there is no estimate. The normal identity and support checks must establish the same ordered roster before using the algebraic equality between the mean of per-seed paired means and the seed-within-scene mean. A mismatch blocks the aggregate. This equality is for the point estimate; it adds no resampling or interval [C04][C05][C02][C01][C15][C16].

Report point, mm and count of distinct supporting scenes, subject to the small-cell rule. The report receives no new state, ADE threshold, A–E interpretation or forecast entry. Retain the original ADE endpoint rows, gates, bands, forecasts and wording. The W2 companion explicitly authorized by CL878 r2 §3.2 remains in scope alongside W4. This amendment adds no alternative metrics for W1, W3, the noise items or placebo ratios, and adds no minFDE@6 result [C04][C05][C02][C01].

### 1.3 Retention and disclosure

Supplement reader v0.3 lines 437–439 and rows at lines 450–452. Extend class G's closed list to the five named aggregates. Add zero columns. Withdraw the CL878 r2 per-action FDE storage proposal. Per-action FDE and endpoint residuals, choices and intermediates used to derive the new quantities stay in the seed reading process. They do not enter products, logs, errors, IPC, temporary files, staging, swap, spill or crash dumps, on any host. Joint receives the permitted aggregate objects and independently bound roster and seed metadata [C01][C04]. The same final-scene support count and suppression policy apply to both internal copies and reports. For ≤4 distinct supporting scenes retain identification, count and suppression metadata alone [C04][C01][C10].

The proposed class-G allowlist adds a seed `ENDPOINT_AGGREGATES.json` entry adjoining line 452 and a joint `ENDPOINT_AGGREGATES.json` with the two pooled rows in the joint products table. Seed entries carry the five field identities at their applicable scopes, with W fields restricted to passers. The joint companion contains the W fields under those same identities. Carry point, units and support in the ordinary aggregate object, and the registered suppression metadata in lieu of the point at small support. An unavailable pooled point is left unissued and report availability follows the existing census, without a new state field. Bind the objects to the existing seed and joint manifests. This placement preserves existing products such as `SEED_AGGREGATES.json` and `THRESHOLDS.json` and its recorded digest of the original seed aggregate, and permits separate display rows without changing the existing tables or array schemas. Include the required digest changes for the added manifested leaves in the later receipt [C04][C02][C01][C23][C15][C13].

Continue the existing publication boundary. This draft gives no permission to publish new values. Accept that no post-read FDE subgroup analysis or action reselection can be reconstructed from these five summaries. The already-authorized per-scene ADE totals and increments for N6 and the selection policy stay on 241. An approved later aggregate can stratify those existing gains by original-ledger mode switching, without a new output for that question [C02][C01][C10][C12][C16].

### 1.4 Exact-path pre-access existence and regular-file check

Supplement v0.3 lines 12, 41, 43, 49 and 503. A verified signed release may designate the exact annotation path and its `exists_regular_file` metadata operation. Durably record the release digest, release path identity, operation and order before querying. Durably record the Boolean outcome before continuing. A missing or mismatched grant, an out-of-scope or nonregular path, a false result or failure to persist required audit evidence blocks the invocation. The limited check grants no directory discovery, file-body read, hash, readability test, terminal-symlink traversal or scene-shard checks [C04][C07][C06][C20].

Before the first actual protected lookup or open, including a failed first open, durably commit the exclusive seed access record. A failed access-record write precludes the lookup. The existence audit and access record are distinct. Exhaust established label-free checks first. Runtime prerequisites whose label-free status is unresolved remain after the durable access boundary. Failure there ends the run and occupies the attempt even if the first scene has yet to open [C04][C07][C06][C21].

### 1.5 D · state, refusal and serial termination

Supplement v0.3 lines 441, 445, 460 and 503. Seed one refuses a root with state or access for a later seed. A prior own state or access also refuses, and earlier registered seeds must be complete. Record bounded preclaim refusals in the independent launch history, without new seed state or internal STOP. Preserve prior records. Claim begins at the first state-write attempt, including an uncertain write. After claim record a bounded stop where possible. Both stand-in entry points refuse a root carrying a real release before writes. The recorded release mode is checked by later seeds [C04][C07][C06][C13][C24][C25].

A clean preclaim classification requires affirmative evidence of no access or occupancy and known-empty prior registry state [C06][C11]. Match its external history to the controller's independent root, phase and seed, mode, PID and exit receipt. Preserve confirmed occupancy or access and report uncertainty when the otherwise empty invocation lacks adequate identity or registry evidence. A clean classification grants no retry. The controller stops this sequence on failure. After first access, a later refusal terminates the entire formal run, including any resumed seed, changed-root recovery or second joint. The existing stop rule for failed opens, provider/read errors, unexpected failures and nonzero wrappers applies. A usability-gate outcome remains a scientific outcome under the established dependency rules [C04][C07][C06][C09][C11].

## 2. Implementation locations for the single later rebuild

The following is a proposed trace from dev34. The baseline and r3 remain available with their historical receipts [C08][C09].

| Location | Proposed observation or handoff |
| --- | --- |
| `scorer/ego_scorer.py` and `womdr/scoring.py` | The primitive already computes `fde_top1_last_valid` on the first-argmax trajectory. Observe that value in the original-ledger path in the existing per-mode scoring loop, after its scorer-identity check, through a seed-local accumulator. Do not add FDE to the returned action rows, order controls, stores, noise paths or serializers [C19][C18][C01]. |
| `womdr/seed_main.py` and `womdr/items18.py` | Use the registered S0/replace/delete action identities and `L` before reducing the per-seed FDE E/H/Hdel. Keep the ADE action rows, winners, original reducer inputs and gate untouched. The separate seed aggregate write precedes the seed manifest and completion marker [C13][C14][C01]. |
| `cl298/cl298_core.py`, `cl298/cl259_core.py` and `womdr/arms.py` | Bind an in-process observer after the already fixed fold and arm decisions. C-eval's corrected residual is the existing outer-fold `Rout`. Realized N6 uses `Rout − c6_out`, with the existing gate applied to the correction. For S(F0), use the acted choice `jS` within the swap mask, adding that Top-1 trajectory's displacement from S0 to `Rout`; use `Rout` on its existing fallback. The swap-relative index is mapped back by the existing ledger order. Evaluate the final coordinate of each already chosen residual for the two pair differences. Keep the realized ADE values, search, tuning, gate decisions, diagnostics and published arm outputs on their original path [C17][C26][C12][C02][C01]. |
| `womdr/environment.py` and controller boundary | Preserve the current in-process single-worker path, disabled swap and dump protections. Pass no private FDE intermediate out of that process. The later A records the actual Linux protections and access boundary [C22][C12][C01][C03]. |
| `womdr/writers.py`, `womdr/joint_main.py` and `womdr/readings.py` | Allowlist the new class-G objects alone. Check their seed manifests, common final-list identity/fold bindings and support before reducing the two W points. Keep the ADE reader on its current input and output objects. Extend the output checker only for the five named aggregate fields and their permitted metadata [C23][C15][C16][C01]. |
| Entry, provider, launch history and r3 controller | Carry forward the dev34 existence and access boundary and use the r3 controller's independently bound refusal logic. Retain the prior output evidence at its own scope [C24][C21][C20][C09][C11]. |

## 3. Research-core property acceptance plan

Status is planned. The executor binds the exact candidate, same-input dev34 comparator and read-only checkers in the later 241 A materials, with checker path and SHA-256 per property and a recorded plan digest before the first execution. Proposed checker locations are `A_CHECKS/check_endpoints.py` (E), `A_CHECKS/check_invariance.py` (I) and `A_CHECKS/check_access_and_D.py` (D), within the later signed A package. The locations are placeholders for the bound files. Use fabricated inputs within the separately authorized 241 A. The comparator on the matched fabricated acceptance input forms part of that single A package; it does not authorize a second full rehearsal. Synthetic results carry no weight for the paper endpoints [C01][C02][C03][C08].

| Property and checker | Passing witness and governing rule | Single-field failing witness |
| --- | --- | --- |
| Frame, mode and units · E [C04][C02][C19] | Hand-compute Euclidean xy at the 30th scoring frame for an all-valid scene where an earlier frame and another mode differ. Use first argmax and mm. | Feed frame 29 or, in a separate case, a different mode. Require a mismatch against the hand result. |
| E and full support · E [C04][C01] | Native per-seed FDE mean equals the equal-scene mean of the existing S0 identities, including an L=0 scene. | Omit that L=0 scene from the support. |
| FDE-specific H · E [C04][C01] | Use two legal replacements with different ADE and FDE winners, plus an abstaining scene. Check the FDE winner, nonnegative gain and the all-final denominator. | Reuse the ADE winner for the differing scene. |
| Policy-legal Hdel · E [C04][C01] | Use an L≥1 legal deletion with positive FDE gain and an L=0 scene whose physical deletion would improve FDE. Check zero for the latter, with both scenes counted. | Admit that L=0 deletion to the legal oracle. |
| W4 paired direction · E [C04][C05][C02][C01] | On matched scenes and unchanged arm and fold choices, compute C-eval minus N6 by hand. Include one fallback to C-eval and one acting N6. | Reverse the sign. In a separate case, change one arm's scene key. |
| W2 paired direction and independence · E [C04][C05][C02][C01] | On matched scenes, use the existing S action and fallback and compute N6 minus S(F0). Choose data for which W2 differs from W4. | Substitute W4's operand pair. |
| Seed scope and weights · E [C04][C05][C02] | Exercise one, two and three passers with a common final roster and distinct per-seed points. Check paired arithmetic, count by scenes, the two-of-three qualification and no pool for one passer. | Include one failed seed in the pool or, separately, change one fold/roster binding. |
| Scope, suppression and retention · E/I [C04][C02][C01] | Check five new field identities, the two distinct W rows, registered output form or documented point-only option, counts-only disclosure on a four-scene cell and aggregate-only files and logs. Draws, thresholds, states and forecasts remain ADE-only. Trace seed-local data lifetime and the Linux environment boundary. | Attempt one per-action FDE field at the serializer. Separately expose one under-threshold point in a four-scene aggregate. Both must be refused. |
| Existing-output invariance · I [C08][C02][C01] | Compare dev34 and the rebuilt candidate on the same fabricated input. Require identical existing numeric values, fields, columns and registered product payloads, with the authorized G additions and derived administrative identities accounted for. Record any path the evidence did not exercise. | Change one existing Top-1 ADE value, or its column in a separate comparison. Require refusal even if all five new aggregates agree. |
| Existence and durable access ordering · D [C07][C06][C04] | In an isolated fabricated path exercise the exact signed designation and ordered intent/result. Establish that the later access record is durable before any actual source lookup. | Change just the authorized path or, independently, fail one audit/access write. Require refusal before the corresponding lookup. |
| D and controller identity · D [C07][C06][C09][C11] | With fabricated invocation receipts, a matching known-empty preclaim refusal leaves prior records intact, reports externally and produces no new internal seed state or STOP. Existing access/claim, mode mismatch and post-first-access stop behavior remain covered by D. | Reuse a valid history with the wrong root or an unknown registry in separate cases. Require uncertainty and no continuation. Inject a later refusal after a recorded first access and require whole-run stop. |

Keep the original failing evidence and report the affected clause if implementation would change arm trajectory selection or existing scoring logic, if any FDE intermediate can be persisted or reconstructed through IPC, swap or crash dumps, or if an existing registered numeric result would change. This also applies at the serializer or protected-path boundary. Report which existing outputs and branches the A comparison actually exercised. A pure engineering failure on 241 follows the separately authorized A scope and CL877 with original evidence retained. Touching a scientific or formal access boundary triggers the stop and report rule [C02][C01][C03].

## 4. Review, implementation and release order

1. Return this consolidated draft to the owner for transfer to a different model family for final review before the owner's signature. This review point is document-only [C01][C02].
2. After the clause decision, implement the minimum reviewed change and rebuild once from the exact dev34 archive. Preserve dev34, r3 and the earlier receipts. Submit the digest-bound candidate, complete difference, selected aggregate implementation and pre-run checker bindings with the next materials [C01][C02][C08][C09].
3. Submit the precise input bindings, fixed command, and separately authorized read-only 241 memory and disk observations together with CL417 second-pair and MTR WOMD occupancy. The synthetic acceptance checks execute in that separately authorized A. Formal access and shared-log operation require their own decisions [C01][C03][C07].

CL877 permits returning an item to the executor only if leaving it would waste the formal read or make a registered number, row or reading disagree with the registration, or if it would block server execution and cannot be detected on the server at zero label cost [C03]. Record other proposed work as out of scope. Preserve the CL871 §1 protected paths, no-host scope for this draft, and the distinct formal review of shared access-log order. No candidate change, fixture run, host contact, A, formal access or shared-log operation is part of this handoff [C03][C01][C07].

## 5. Premises and open evidence

| Role | Material and use |
| --- | --- |
| Premise | CL879 and CL878 r2 supply the five quantities, supersession and stop conditions. The reader v0.3 and Supplement 04 supply the legal domains, comparison arms, scope and weights [C01][C02][C04][C05]. |
| Premise | The D and existence ruling, original amendment candidate, dev34 and r3 bind the prior boundary and current implementation locations [C07][C06][C08][C09]. |
| Premise | The named dev34 scorer, seed, arm core, joint and writer sources underwrite the implementation walk and the point-only recommendation in Sections 1–2 [C18][C13][C14][C17][C15][C23]. |
| Context | CL878 storage disposition explains the recoverability problem and the scope of existing per-scene ADE outputs. CL877 controls sequencing and return criteria [C10][C03]. |
| Tooling | Local PowerShell digest readback and v5 document check. The draft was generated in the new records directory from the named premises. Actual 241 inputs, host observations, candidate and A checker identities/results remain future release evidence [C01][C03]. |

```claims
C01 | sha | cl879_keyan2_ruling_endpoint_in_memory/RULING_CL879_ENDPOINT_IN_MEMORY_AGGREGATES.md | 76dd44de7cbe633a243ae0dd23ee782f41dfec2a5d2143dcd66c35be0f80af54
C02 | sha | cl878_keyan2_ruling_womd_endpoint_outputs/RULING_CL878_WOMD_ENDPOINT_OUTPUTS_r2.md | 66f80656ae1e48414d0ece62094b92d650675a0c09fce48da48a6894d6de6e41
C03 | sha | cl877_keyan2_note_stop_local_rounds_a/NOTE_CL877_STOP_LOCAL_ROUNDS_MOVE_A_TO_241.md | 2d5928362586a71ce0ef1d5d721e4b1e6df2c18caa87b38d8fa5960c62c59eee
C04 | sha | cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md | 6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12
C05 | sha | cl428_womd_addendum04_freeze/WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C06 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/READER_AMENDMENT_02_r1_CANDIDATE.md | 13959643e331c29989833d2c738cd053f12ea07b030235ca0580384d615fccc3
C07 | sha | cl871_handoff_autobot_womd_access_review/RELEASE_B_241_AND_R3_RULINGS.md | 9348c2d9969a5365e8ba3316219cd66d870dd986ce672d51a624446b380a8fce
C08 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34.tar | b7777a7916129f632863bd9d16067c01054069a46f1ded9c67981c009ea7b815
C09 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep_r3/DELIVERY_CL436_A_LOCAL_CLOSURE_r3_TAGS.md | c0701edc1e61eb16ccd3441aae18dc3c6523fe8c25799c5d3a5f9cb07caf6441
C10 | sha | cl871_handoff_autobot_womd_access_review/CL878_ENDPOINT_STORAGE_DISPOSITION.md | 40e6956966760030e8fa2e67a81bd224e9fc0574f0ce6bd402f53cfbd9d501c1
C11 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep_r3/a_control.py | 1ec245985b8daa5bc77c0a20211080c4cc1b27c53a8fc3077eaf0f76b8ce46f7
C12 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/womdr/arms.py | debec0c5b78329ae569f6bf9874ebfeaed797477d2350ee2f177515a4aa8a7f0
C13 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/womdr/seed_main.py | 25a183eaa3a1ea2cf2d0052c6def9eac1955c0d1a68c312720730f8f59ef63fb
C14 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/womdr/items18.py | 0d06e9c3d0bf69a2d6643596bd19456eee9ead89a7b390dab67e021122a1cb3a
C15 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/womdr/joint_main.py | fff0653b9ef507f6b95e63ac8e5e3c694afaea5290dfd0ca36a9c2b9c8afdd9b
C16 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/womdr/readings.py | b21747f48262a55359320a14e701b647f20c0b31e146774fdffc6dd8474b2bdd
C17 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/cl298/cl298_core.py | a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6
C18 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/womdr/scoring.py | f2a090627eb0523e7c958462d00aade395a15e9a5896412285ceb3ef355d02ad
C19 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/scorer/ego_scorer.py | 2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5
C20 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/womdr/launch_history.py | 30a08711fee85deae6f8acd88f2c6c019c0507e87928ebc2e6aa200c3bd94b88
C21 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/womdr/provider.py | b4e841c76a2fa20f2877af1753481f35ee8bc0fefade4d7c5fdf661c72728dfc
C22 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/womdr/environment.py | de414135c6002e4627a02e76c671f6cda54559acc49f7aac92fedb53cf06a8b1
C23 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/womdr/writers.py | e392c6cc85a36856beaf7305143fa3c8d62ba75899d1bec2873839a0d03cb36d
C24 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/womdr/entry.py | aaefbc08459321f54a004c98cda12024cbecc8f9de0dc953e4c174ee2a72e17e
C25 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/womdr/release.py | eff5a314389f556c0b5c170df13d9a8495ea97ca6369108fe8335afc6d1c6e27
C26 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/cl298/cl259_core.py | 1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68
```

