# Wayformer 07 packing investigation and proposed disposition

Tier 1 - an incorrect inclusion recommendation would misstate packing evidence; recover through the preserved paired ledgers and independent owner disposition.
Action: none

Written: 2026-12-06 10:44
Research-core, research-analysis and reviewer-tools v6 r3. This handoff requests coordinator review and then owner disposition. No disposition, access_check, or 08 certificate submission is made by this record [C01][N01].

## Decision and scope

**Recommendation: include this paired comparison after coordinator review and owner disposition, retaining every action and its original e(a) and e6(a).** The observed coordinate maximum is below the registered hold line, and the existing probability/trajectory evidence explains how the four selected-mode changes arise. This is a recommendation for settling the packing gate, not a claim that later scientific readings are invariant [C01][C12][C20][C21][C22][C23][C24][N01].

The scientific purpose is to preserve the registered distinction between same-index six-mode movement and selected-trajectory movement, so later registered bounds and paired reading comparisons use the actual packing sensitivity. No outcome labels or losses enter this investigation [C01][C12][N01].

## Identity checks before analysis

The first remote reader verified the original comparison receipt, DIFFERENCES digest and both complete INDEX digests before scanning any difference row. The narrow readback verified the same identities again. Full paths and SHA-256 values, including the comparison receipt and selected prediction shards, are retained in the machine investigation: `records/S07_PACKING_INVESTIGATION_20261206_01.json` [C01][C02][C03].

| Bound artifact | Observed SHA-256 prefix |
|---|---|
| formal | `e1ff1f4510f132a0` [C01][C02][C03] |
| certificate | `31ff7d906425459b` [C01][C02][C03] |
| differences | `90860d2e85ae1a31` [C01][C02][C03] |
| packing | `ec48a0489d95bc61` [C01][C02][C03] |

The formal and certificate HEADER identities match on model/checkpoint, cache, code, K, slots and full storage, and each COMPLETE binds its own INDEX with 2915 windows and 2,563,170 actions. Interesting actions were aligned by full action identity, order and input digest. Prediction shard digests were checked before selectively reading only the four flipped action rows [C01][C02][C03][C04][C05].

## Count: coordinate investigation line

The threshold statistic is the existing `max_xy_mm`: the largest Euclidean XY displacement over the six same-index modes and first 30 frames, in mm. It is neither e(a) nor e6(a). The code uses strict greater-than 0.1 mm for investigate and strict greater-than 1.0 mm for hold [C13][C14][C15].

Scanning the existing 2,563,170 DIFFERENCES rows gives **18 actions in 4 windows** above 0.1 mm. The maximum is **0.467814921302 mm**. The original receipt counts, maximum and four flips match the scan [C01][C02][C03].

| Window label / full-ID prefix | Above-line actions |
|---|---:|
| W1 / `0ac5f9a71a41819f` | 2 [C01] |
| W2 / `4687c41d293534c8` | 6 [C01] |
| W3 / `7d1a542070079c55` | 9 [C01] |
| W4 / `a8fd8912d5b4da65` | 1 [C01] |

Maximum action: DIFFERENCES row **2313212** (one-based), window `7d1a542070079c55`, type **R**, slot **10**, candidate index **6**, object ID `34cb6837d9405484`, candidate ID `7bdfbf4d83aa54b4`. Both Top-1 indices are **5** (zero-based). Its existing **e(a)=0.000702207229 mm**, **e6(a)=0.142275614242 mm** [C01][C02].

### All above-line actions (existing values, mm)

Full window IDs and input digests remain in the bound JSON/JSONL. Slot and candidate indices are zero-based [C01][C11].

| Difference row | Window | Slot | Candidate | Object ID | Candidate ID | max XY mm | e(a) mm | e6(a) mm |
|---:|---|---:|---:|---|---|---:|---:|---:|
| 1229417 | W1 | 14 | 95 | `ad4da02fa6cd59f0` | `faf351fd4f955df1` | 0.137392831 | 0.000690981 | 0.036237685 [C01][C11] |
| 1230407 | W1 | 24 | 95 | `13f1d899c1c75275` | `faf351fd4f955df1` | 0.102630821 | 0.000266025 | 0.028856654 [C01][C11] |
| 2184067 | W2 | 5 | 25 | `3b17bdfbbe5754c5` | `6d2d8f667514517b` | 0.109908638 | 0.000641485 | 0.033146863 [C01][C11] |
| 2184220 | W2 | 8 | 25 | `ab354200ad905fed` | `6d2d8f667514517b` | 0.197399641 | 0.000704943 | 0.056840862 [C01][C11] |
| 2184628 | W2 | 16 | 25 | `e9f860566c8a5c51` | `6d2d8f667514517b` | 0.186440623 | 0.001086841 | 0.052594021 [C01][C11] |
| 2184883 | W2 | 21 | 25 | `c6c2b13a509252dc` | `6d2d8f667514517b` | 0.151354726 | 0.000615919 | 0.042910920 [C01][C11] |
| 2185036 | W2 | 24 | 25 | `7796e10bc62c5ce0` | `6d2d8f667514517b` | 0.339223329 | 0.000855063 | 0.094880851 [C01][C11] |
| 2185138 | W2 | 26 | 25 | `8c7fea2c38e55aff` | `6d2d8f667514517b` | 0.112791896 | 0.000712265 | 0.032122841 [C01][C11] |
| 2313058 | W3 | 10 | -1 | `34cb6837d9405484` | `None` | 0.100671380 | 0.000891578 | 0.030695448 [C01][C11] |
| 2313206 | W3 | 10 | 0 | `34cb6837d9405484` | `13c57b344309542b` | 0.160075484 | 0.000654197 | 0.048703081 [C01][C11] |
| 2313207 | W3 | 10 | 1 | `34cb6837d9405484` | `19435c3fc33a5213` | 0.193847648 | 0.001315745 | 0.059033201 [C01][C11] |
| 2313210 | W3 | 10 | 4 | `34cb6837d9405484` | `68dce0b8fa6758e8` | 0.212415300 | 0.000981362 | 0.065270934 [C01][C11] |
| 2313212 | W3 | 10 | 6 | `34cb6837d9405484` | `7bdfbf4d83aa54b4` | 0.467814921 | 0.000702207 | 0.142275614 [C01][C11] |
| 2313215 | W3 | 10 | 9 | `34cb6837d9405484` | `a0ee6df64f885f10` | 0.201008214 | 0.001069009 | 0.062678439 [C01][C11] |
| 2313217 | W3 | 10 | 11 | `34cb6837d9405484` | `bc900783a6ba567e` | 0.241502957 | 0.000920193 | 0.073784714 [C01][C11] |
| 2313218 | W3 | 10 | 12 | `34cb6837d9405484` | `d8c37461c81b553c` | 0.355568440 | 0.001140223 | 0.107414284 [C01][C11] |
| 2313219 | W3 | 10 | 13 | `34cb6837d9405484` | `f130536b05795457` | 0.270843926 | 0.001173807 | 0.082898890 [C01][C11] |
| 2315975 | W4 | 8 | -1 | `78b807a416aa58ef` | `None` | 0.113459441 | 0.000833997 | 0.030975846 [C01][C11] |

## Count: four Top-1 flips and overlap

There are four flipped actions in four windows. **None overlaps the 18 above-line actions; their four windows also do not overlap the four above-line windows.** All four are replacements. All indices below are zero-based [C01][C02][C03].

| Flip / difference row | Window prefix | Slot / candidate | Object ID / candidate ID | Top-1 F to C | max XY mm | e(a) mm | e6(a) mm |
|---|---|---|---|---|---:|---:|---:|
| F1 / 269359 | `90dc858b2e2bc39d` | 22 / 18 | `416f8b3b6dcd5b63` / `bef799c60aef5f5a` | 1 to 5 | 0.003015783 | 130.339717037 | 0.000923528 [C01][C03] |
| F2 / 1092393 | `1683a614359adf51` | 27 / 32 | `60d389c71f195d43` / `f7ff53b722695171` | 1 to 5 | 0.007629627 | 149.811365576 | 0.001332159 [C01][C03] |
| F3 / 1620495 | `48ef30424bc506ea` | 6 / 54 | `e3caf05702975def` / `abdcdf96c3e257ee` | 5 to 1 | 0.007648231 | 119.239339634 | 0.002294366 [C01][C03] |
| F4 / 2493821 | `d409b33c56003ea8` | 1 / 98 | `7ac722a189525e82` / `e3793f91a91d544c` | 5 to 0 | 0.005762955 | 158.553706795 | 0.001524615 [C01][C03] |

| Flip | Formal top-two margin | Certificate top-two margin | Largest six-probability difference | Reachable under registered margin bound |
|---|---:|---:|---:|---|
| F1 | 1.4901161193847656e-08 | 2.2351741790771484e-07 | 1.6391277313232422e-07 | yes [C01][C03][C16] |
| F2 | 5.9604644775390625e-08 | 4.4703483581542969e-07 | 2.6822090148925781e-07 | yes [C01][C03][C16] |
| F3 | 2.384185791015625e-07 | 0 | 2.0861625671386719e-07 | yes [C01][C03][C16] |
| F4 | 3.5762786865234375e-07 | 2.6822090148925781e-07 | 3.2782554626464844e-07 | yes [C01][C03][C16] |

### Existing six-mode probabilities

The following are stored float32 probabilities represented as exact Python floats, in native mode order. The full first-30-frame XY trajectories of only these four actions are retained in the bound machine investigation and raw readback [C01][C03].

- F1 formal: `[0.18483951687812805, 0.24104216694831848, 0.08240020275115967, 0.1838647574186325, 0.0668112188577652, 0.2410421520471573]` [C01][C03].
- F1 certificate: `[0.1848394274711609, 0.2410420924425125, 0.08240014314651489, 0.18386481702327728, 0.06681124866008759, 0.24104231595993042]` [C01][C03].
- F2 formal: `[0.19673819839954376, 0.2509063482284546, 0.06855706125497818, 0.1809404045343399, 0.051951706409454346, 0.2509062886238098]` [C01][C03].
- F2 certificate: `[0.19673819839954376, 0.2509060800075531, 0.068557009100914, 0.1809404343366623, 0.05195171758532524, 0.2509065270423889]` [C01][C03].
- F3 formal: `[0.18765974044799805, 0.24886824190616608, 0.05823192745447159, 0.16945673525333405, 0.08691487461328506, 0.24886848032474518]` [C01][C03].
- F3 certificate: `[0.1876596063375473, 0.2488684505224228, 0.05823199078440666, 0.16945672035217285, 0.0869147852063179, 0.2488684505224228]` [C01][C03].
- F4 formal: `[0.22733627259731293, 0.20622563362121582, 0.12640275061130524, 0.14604584872722626, 0.06665286421775818, 0.22733663022518158]` [C01][C03].
- F4 certificate: `[0.2273366004228592, 0.20622564852237701, 0.12640273571014404, 0.14604583382606506, 0.06665283441543579, 0.2273363322019577]` [C01][C03].

## Supported explanation and unresolved cause

**Count/readback:** each stored Top-1 equals the first maximum recomputed from its six probabilities. Every formal margin is at most twice the largest six-probability change. For F3 the certificate probabilities of modes 1 and 5 are exactly tied, and the registered first-maximum rule selects mode 1 [C01][C03][C12]. F1 and F2 move from mode 1 to 5, while F4 moves from mode 5 to 0 [C01][C03][C12][C16].

**Theorem applied to observed outputs:** e(a) compares the two selected trajectories, whereas e6(a) compares matching mode indices. Small same-index movement does not bound the distance between two distinct modes selected on opposite sides of a probability near-tie [C13][C14][C16][N01].

The measured separations between the competing modes within each individual ledger closely match the selected cross-ledger e(a), while all matching-mode means stay small. This supports the explanation that the large e(a) of these four actions comes from selecting distinct existing modes, rather than a same-index trajectory moving by that amount [C01][C03][N01].

| Flip | Formal competing-mode mean separation, mm | Certificate competing-mode mean separation, mm |
|---|---:|---:|
| F1 | 130.339878940 | 130.339606842 [C01][C03] |
| F2 | 149.811687311 | 149.810673341 [C01][C03] |
| F3 | 119.239056721 | 119.238176307 [C01][C03] |
| F4 | 158.552639014 | 158.554369007 [C01][C03] |

**Inference and limit:** the stored results are consistent with small numerical differences between the two packing shapes moving near-tied probabilities across their selection boundary. They do not identify a particular operation, kernel, summation order or GPU mechanism. No internal numerical trace or new forward was obtained. The cause of the 18 coordinate-line actions is likewise unresolved; they are separate from the flipped actions [C01][C02][C03][N01].

No statement about accuracy, realized gain, best-action stability or final reading invariance follows from this label-free investigation. In particular, the small number of flips is not grounds to drop their existing e(a) values. They remain in all applicable registered bounds and paired reading comparisons [C01][C12][N01].

## Review recommendation and conditional continuation

Method: retain the original formal/certificate ledgers and differences unchanged; settle this investigate result through the existing access_gate decision path only after coordinator review and explicit owner disposition [C01][C20][C21][C22][C23][C24][C25][N01]. Its code requires an investigation record and matching owner disposition, and separately reserves cause-resolved inclusion for a hold result. This observation is investigate, below the hold line [C01][C20][C21][C22][C23][C24][C25][N01].

Reason for include: existing full comparison passed its identity/valid-probability/first-maximum checks, the difference stream matches its receipt, no unreachable flip is recorded, and four selective readbacks reproduce the stored metrics and explain the selected-mode switch. Main limitation: the arithmetic source of the small changes remains unknown and downstream scientific invariance is not yet evaluated [C01][C02][C03][C04][C05][C12][C16][C20][C22][C23][C24][N01].

What would change the recommendation: a bound-identity contradiction, an unreachable flip or an inconsistency in stored first-maximum/trajectory metrics, or contrary registered disposition. One alternative is owner exclusion of this comparison; that would retain all evidence and must propagate the excluded status rather than silently treating the pair as settled/include [C01][C20][C21][C22][C23][C24][N01].

Owner disposition is pending. This report creates neither an owner decision nor access_check. After disposition, the existing access_gate can consume the digest-bound investigation plus owner record to create a new access_check. The original stopped terminals remain preserved. The old 08 waiter has exited; its actual dependency path requires 07 settled/include, so merely writing a disposition cannot revive that process. A separate, recorded continuation must recheck the target and enter at 08 certificate while preserving its completed formal. No such continuation is submitted here [C01][C08][C09][C17][C18][C19][C20][C21][C22][C23][C24][N01].

## Reproducibility, reading closure and tooling correction

Earlier local report gates refused missing sentence-level claim tags [N01]. This revision corrects only claim placement [N01]. Both earlier reports and refusals are retained [N01].

Premises: original comparison producer and packing_gate consumer, matching ledger metadata, the complete existing difference stream, and four existing action output rows. Governance: signed Amendment 03 text sections 1-3 and relevant sections 4-5A, original full-ledger release, and 08 segmented authorization. Context: previous stopped-status receipt. Tooling: two saved remote readers, local extractor and scalar cross-check/summarizer. Unread: labels, truth, checkpoints, unrelated prediction rows, and GPU/internal execution traces. Full files are not opened merely to infer numerical causes unavailable from them [C01][C02][C03][C04][C05][C06][C07][C08][C09][C10][C12][C17][C18][C19][N01].

SSH #2157 completed hashes, row counts and selected-action identity alignment, then returned rc=1 because my reader incorrectly assumed the stored trajectory had two channels. The actual producer stores five. I retained that reader/error and corrected only the narrow readback under a new filename [C04][C05][C26]. SSH #2158 returned rc=0, reading the four flipped actions only. The difference stream was not rescanned for counts, and no original prediction or comparison was regenerated. A local scalar Euclidean calculation independently checks those four stored e(a) and e6(a) values; the original values remain authoritative in the tables [C01][C02][C03][C04][C05][C06][C07][C26][N01].

```claims
C01 | sha | cl788_wayformer_ledger_stage_b/records/S07_PACKING_INVESTIGATION_20261206_01.json | 8cc396e6f7c33841bb021770c41b36735c52931dfbc691a0648a7c790b9cec29
C02 | sha | cl788_wayformer_ledger_stage_b/records/S07_PACKING_INVESTIGATION_20261206_01_RAW.txt | 4837b995a26fec790c5948ee223644e9d0fd28b294101ed66f8ee06a088a58ea
C03 | sha | cl788_wayformer_ledger_stage_b/records/S07_FOUR_FLIPS_READBACK_20261206_02_RAW.txt | 0f41b6a70858cbf531e8c19a04bf1f767edc8019b8cbbd2d5070be6b256b7887
C04 | exec | cl788_wayformer_ledger_stage_b/records/investigate_s07_packing_20261206_01_142.sh | bd33dc0992b7ae6c25a30001b7cbbb102d991934c8870269291b5bdc2df321a6
C05 | exec | cl788_wayformer_ledger_stage_b/records/read_s07_four_flips_20261206_02_142.sh | 50399ccb9690e0d3b9bf6a32a25b65feb142924757dc4aed310429d1dd6c61e1
C06 | exec | cl788_wayformer_ledger_stage_b/records/parse_s07_packing_investigation_20261206_01.py | cda417209240e78d7a8bc41981b33d5c15b8f0c5e18b4a4b6b12b22354aca715
C07 | exec | cl788_wayformer_ledger_stage_b/records/summarize_s07_packing_20261206_01.py | 22e3b59cff8adb8d575d237152dcc2e151f015eff1a210ee3be49673093c305b
C08 | sha | cl788_wayformer_ledger_stage_b/REPORT_S07_S08_CERTIFICATES_STATUS_20261206_02.md | 03d94550ba62ba0c2cb256a82b3ab110846542e91648981b266cd1b1aff0577d
C09 | sha | cl788_wayformer_ledger_stage_b/OWNER_AUTHORIZATION_S08_SEGMENTED_20261205.md | b5fa346794a6f330c88b0350bd59f53cb683fd5007315160dd769b73027d8c1b
C10 | sha | cl788_wayformer_ledger_stage_b/records/research_core_20261205_SKILL.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C11 | sha | cl788_wayformer_ledger_stage_b/records/S07_PACKING_CROSSINGS_20261206_01.jsonl | 5279b60089f4fb2fce58326c4ab5b48fff659c7e6c725f4303823a258a5aba12
C12 | sha | cl141_timestamp_repo/repo/push_cl786_2026-11-30/wayformer_amendment03/AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
C13 | line | cl471_wayformer_training/cl787_stage_a/wfledger/packing.py | 31 | contains "e = 1000 * np.hypot"
C14 | line | cl471_wayformer_training/cl787_stage_a/wfledger/packing.py | 34 | contains "e6 = distances.mean(axis=2).max(axis=1)"
C15 | line | cl471_wayformer_training/cl787_stage_a/wfledger/packing.py | 10 | contains "INVESTIGATE_MM, HOLD_MM = 0.1, 1.0"
C16 | line | cl471_wayformer_training/cl787_stage_a/wfledger/packing.py | 22 | contains "return reference_margin <= 2 * max_probability_difference"
C17 | line | cl788_wayformer_ledger_stage_b/records/run_s08_segmented_20261205.py | 88 | contains "decision['status'],decision['comparison']"
C18 | line | cl788_wayformer_ledger_stage_b/records/run_s08_segmented_20261205.py | 90 | contains "outputs=original.certificate_route(WORK,SEED)"
C19 | line | cl788_wayformer_ledger_stage_b/records/run_s08_segmented_20261205.py | 85 | contains "07 has not completed its disposition"
C20 | line | cl471_wayformer_training/cl787_stage_a/wfledger/packing.py | 79 | contains "receipt = dict(schema='cl787-packing-v1'"
C21 | line | cl471_wayformer_training/cl787_stage_a/wfledger/packing.py | 75 | contains "write(dict(window_id=left['window_id']"
C22 | line | cl788_wayformer_ledger_stage_b/code/packing_gate.py | 15 | contains "file_sha(path.parent / 'DIFFERENCES.jsonl')"
C23 | line | cl788_wayformer_ledger_stage_b/code/packing_gate.py | 23 | contains "required = dict(schema='cl788-packing-disposition-v1'"
C24 | line | cl788_wayformer_ledger_stage_b/code/packing_gate.py | 38 | contains "receipt['status'] == 'hold'"
C25 | line | cl788_wayformer_ledger_stage_b/code/packing_gate.py | 31 | contains "evidence = json_verified(ruling['investigation']"
C26 | line | cl471_wayformer_training/cl787_stage_a/wfledger/adapter.py | 47 | contains "trajectory.shape != (count, MODES, FUTURE, 5)"
N01 | nocode | This investigation and include recommendation do not constitute owner disposition, access permission, restarted production, scientific invariance or identification of an unobserved floating-point cause.
```
