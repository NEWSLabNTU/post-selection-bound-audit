# CL286 amendment 01 · Signed pre-truth code freeze

Signed by **Codex, CL286 executor**, at `2026-11-19T17:52:27.5256781+08:00` (Asia/Taipei, UTC+08:00). The scope of this signature is the scoring and reporting successor and its synthetic acceptance evidence. Real truth-stage execution belongs to the separate dispatch after the push-52 archive.

```json
{
  "manifest_sha256": "9cab4402251921a6ea1822919a36b04ce2241305c933ce1589198aa86282ac3b",
  "package_sha256": "fa1abba15ead2a624fc4c3fed06af904e458a7c367ab2f2728347a2dc76d3143"
}
```

## Authority and identities

Push 51 is recorded in CL347 at commit `ab778c9291bc2eb58c807431a0b4d87e4ffa40f9`. The dispatch SHA-256 is `cdba01c31adcb5b3d2d7658f7588c9209174b3f86d31a6891548f4e933130a71`. All four authority documents were verified before implementation. The lead confirmed the two branch-2 sentences at 16:44 UTC+08:00, ruled at 16:58 and froze Addendum 03 at 16:59. The prior code freeze was signed at 14:36 on the same date. Their exact bytes are included below.

The prior prediction-producing tar SHA-256 is `f2495d824980be7a568ea0c8a00868d73eda2c1ef1acc3d1ec283f2da0e075b4`. The stage-B prediction manifest identifies 76,470 files and 132,790,457,160 bytes under `/home/thsxw/cl131/cl286_noise_controls_data`. Its SHA-256 is `ff2e85dbe32f4386345d5a18e8dc16ed9040eefedc0a13dd33e040de57104588`. Local and remote manifest and old tar digests match. This amendment checked the seal record and manifest identity. The full per-shard verification is in `Roles.verify_seal` at future launch. There were zero model forwards, zero real H5 opens or gets and zero amendments to the authoritative access journal during this dispatch.

## Files bound by the executor

The deployment root on 241 is `/home/thsxw/cl131/cl286_noise_controls_execution/amendment01/`. All 18 extracted members and the 266,240-byte archive were compared against the local release. Each prior identity below refers to the stage-B source or the named source copy. “New” indicates an added member without a predecessor.

| Member | Predecessor or copy source | Old SHA-256 | Successor SHA-256 |
|---|---|---|---|
| `authority/CODE_FREEZE_CL286.md` | `cl286_noise_controls_execution/CODE_FREEZE_CL286.md` | `c077148909dbf8825ed1ec592ff9ea50381bc0f825c145314d6bcf2c1791a74f` | `c077148909dbf8825ed1ec592ff9ea50381bc0f825c145314d6bcf2c1791a74f` |
| `authority/NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md` | `cl337_noise_addendum03/NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md` | `ab5ca9e5a1917af4def28056465e020866c9784658fcf6014676bb39e9b9a504` | `ab5ca9e5a1917af4def28056465e020866c9784658fcf6014676bb39e9b9a504` |
| `authority/RULINGS_2026-11-19_1658_addendum03_freeze.md` | `cl336_rulings_rounds25_26/RULINGS_2026-11-19_1658_addendum03_freeze.md` | `e95a1b7209e32dee3f93a5dea9d8f7744c15b96aeb61f3a26e12c49b7bdb2dfc` | `e95a1b7209e32dee3f93a5dea9d8f7744c15b96aeb61f3a26e12c49b7bdb2dfc` |
| `authority/SPEC_CL286_AMENDMENT_01_v1_0.md` | `cl337_noise_addendum03/SPEC_CL286_AMENDMENT_01_v1_0.md` | `c850518bcbed69279178f6f5a8218a71a925cab9384ddb0286f06881c4610e85` | `c850518bcbed69279178f6f5a8218a71a925cab9384ddb0286f06881c4610e85` |
| `cl286_analysis.py` | `stageB/code/cl286_analysis.py` | `8a00ab88a597e56070fd8f02c295dab4fa679c8e4ad84421893f072b7856eb8b` | `c26a0aa2e985e53a406916b9b8be31054a577614e8161b45823251ee239a435e` |
| `cl286_constructed.py` | `stageB/code/cl286_constructed.py` | `4bce4301396bd8fa97f7f4957c21142c98af8796b872c3476fbdd8ffdd9af0f6` | `f3e2b60c72a1eef6fd42b6af4f46581ceff3b76da95b59b5ca2d01418a21d3ba` |
| `cl286_controller.py` | New | — | `8bbd03f3e83c832727b2f0b7a86888579e73d3bc042ec53a7f0c5ee41697f269` |
| `cl286_roles.py` | New | — | `cf8d52cb781e619286678fb6c95242cbe22c99d19d9145df2d62c734a78104bb` |
| `cl286_runtime.py` | New | — | `ad5030b6ebfa1e4a4da519363894640582cf14feddb923b7788e4da258f7ddcb` |
| `cl286_truth.py` | New | — | `4e9dfcfa26f00f5a0387159b61397e76f6b4466cbab03a584945837b67203bb9` |
| `config.json` | New | — | `486464b1330c01c914155c35fb1473a709abae2ce8135526cb863b00bef231c4` |
| `tests/acceptance.py` | New | — | `ddea1d6e7081f30844e33f0dd75fd9d58c59551af74a0e6fe474082d08328dd7` |
| `tests/fixture.py` | New | — | `9d1f2afd18481f9539f8ffb0405f0e3fdfa2ce89f3f6814d1157a04b1ebca891` |
| `tests/matrix.py` | New | — | `b2726668100b0ee36a304530e9078148ac0ab0901fb209f4e7526edafb4d0a56` |
| `tests/sitecustomize.py` | New | — | `44138d574f635af72c4f9b9891d1d4a31d0fc0d97b382d8ddf7d7c3224423838` |
| `vendor/cl168_cross.py` | `cl168_cross_seed_s2_s3/cl168_cross.py` | `ed64ad2adefa0032fb6e03cabbf4853692dc7e24aacef63a69b2798378d00902` | `ed64ad2adefa0032fb6e03cabbf4853692dc7e24aacef63a69b2798378d00902` |
| `vendor/wrap_cl168.py` | `cl189_cross_seed_wrappers/wrap_cl168.py` | `2396758924f8eb9dc1498192686e6959fa76d8d3f36faa244618acf0064d5301` | `2396758924f8eb9dc1498192686e6959fa76d8d3f36faa244618acf0064d5301` |
| `manifest.json` | New | — | `9cab4402251921a6ea1822919a36b04ce2241305c933ce1589198aa86282ac3b` |

## Entry, inputs and outputs

The local Windows entry is `amendment01/cl286_controller.py main (66–108)`. A separate dispatch after push 52 provides a registered freeze digest and a separately authenticated binding file. Its invocation has the form below. Parameter names in angle brackets denote dispatch-supplied values.

```text
python -B amendment01/cl286_controller.py --freeze-sha <signed-freeze-sha256> --bindings-sha <authorized-input-file-sha256> --remote-bindings <absolute-241-input-file>
```

The controller uses public-key SSH in BatchMode, checks the GPU inventory first and calls the fixed 241 interpreter `/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python` with `cl286_truth.py --freeze … --freeze-sha … --bindings … --bindings-sha …`. Its entry `main (235–243)` calls `run_truth_stage (135–224)`. That entry checks the production path, dev split, package, documents, resolved imports, file identities, seal contents, gates, space and roster. It obtains one journal acknowledgment for each actual access. `truth_run_01` is exclusive. The date, previous entry number and prior journal digest are read at actual use.

| Stage | Frozen location | Inputs, output and stop point |
|---|---|---|
| Identity before open | cl286_runtime.py 24–28, 65–112; cl286_roles.py 14–39, 50–127; cl286_truth.py 135–168 | Signed freeze, package, manifest, module resolutions, configuration, originals, scoring unlocks, cache and complete seal. The original split gate remains in effect. |
| Draft, open, close and acknowledge | cl286_truth.py 48–101, 156–168, 227–232; cl286_runtime.py 117–181; cl286_controller.py 19–63 | Draft and actual role receipts include role, seed, amplitude, counts, status and available product hashes. A1 hashes the same descriptor using positioned reads. An interruption stops the affected run. Each completed desktop append is flushed and its hash acknowledged. |
| A1–A3 | cl286_roles.py 129–167; cl286_analysis.py 21–79; cl286_truth.py 26–45 | One open per seed, 2,455 gets for replaceable windows, same truth and mask for eight shares, 460 L=0 zeros. Search uses the formal S0, all four amplitudes per method and the registered U32 matched support. |
| B1–B6 | cl286_roles.py 169–179 | One scoring process per seed and amplitude. The bound score_ledger gets all 2,915 windows once, uses its ledger’s S0′ and produces scoring/actions.csv, windows.csv, SUMMARY.json and a hash list. |
| C1–C6 | cl286_roles.py 181–232 | Count valid boundary swaps and switching best-swap windows in memory. Either count ≤4 stops before the description writer. Then CL167 preflight and CL152 run produce registered description tables including T1_B1.csv, with one open and 2,915 gets per share. |
| CL168 | cl286_roles.py 234–283 | Count valid rho_D, s→t and t→s non-abstentions before staging. Check the applicable authorized ranges. Unknown or barred support stops before files. A permitted writer uses distinct staging; successful rc, reconciliation and equal m_mm=3.2495481599264366 precede official out. A failed run retains its unofficial staging. |
| Scalar report | cl286_truth.py 104–132, 178–224; cl286_analysis.py 148–363 | Verify official scalar products again. Assemble source pairs and shares, call report_noise_controls, emit approved aggregates and provenance. STOP_REPORT_CL286.md records the stage and actual role statuses on an exception. Postprocessing has zero truth reads. |
| Desktop publication | cl286_controller.py 100–108 | Fetch the remote aggregate report or stop file into truth_run_01. Append the success section to the local REPORT_CL286.md. Per-window and per-action products stay on 241. |

The authenticated binding JSON has a `freeze_sha256`, a `files` map of role to absolute `path` and `sha256`, and a `seeds` map keyed by the three seed IDs. Each seed supplies ledger, actions, windows, t1, unlock, u32, support_windows, actions_spec and windows_spec. The bindings also name p12, p13, p23 and seal. CL168 accepts `list::<sha-list>::<entry>` or `json::<record>::<key>::<sha-list>::<entry>` for the originals. For CL168 writability, `cross_permitted.authority` names an authenticated source in `files`. Its rho_D, st and ts fields bind the inclusive ranges authorized for those groups. The subsequent dispatch must supply applicable support authority. Missing or unverifiable support triggers the registered pre-write stop. The test-only six-window bounds do not enter configuration.

`config.json` fixes the development H5 path `/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5`, expected SHA-256 `ab698b23ecddc4420488e6f5a345eb6dde27cabe2aa3814a0feb6765df0134fa`, cache and original ledger headers, 1 TB minimum free space, eight gate paths/hashes, seed-specific scalar anchors, original pair hashes, dependencies and exact package documents. Original pair anchors are p12 `cb29b19c5fbf8e536c6a81bb90a4f4025203cfdd58ef7659ba97bb8f1c48f056`, p13 `094d53a933def7b7cecb10d6b3a60fe33223f83eb71a5575c0c1b8b05c0dcbf9`, p23 `ef30c3eb7f4d0257a16f0af7816a1d6ddbda38a8f0edbe530b3212a0a01c4256`. Data is read in the original scorer schema. A scored action must match window_id, A_REP, o_slot and exact i_id. Original/retest tables bind window_id, recording_id, vehicle_day and L_w. The reductions use H_s, H_t, g_st/g_ts, H_w_mm and signed D_mm. A genuine empty winner at zero source H contributes zero. Other malformed, missing and duplicate keys stop the dependent join.

## Estimators and paper language

Seeds in order are 20261006, 20261007 and 20261008. Their incoming source keys are respectively (p12.a_t, p13.a_t), (p12.a_s, p23.a_t) and (p13.a_s, p23.a_s). For the old transfer use g_ts/H_s or g_st/H_t after aggregation. For the perturbed transfer look up each original winner on the target’s scored B′ action grid, splitting its serialized key at the first separator. R uses B’s own original winner and H′. The two incoming ratios have equal weight in T or T′. S=(R−T)/(1−T) uses the 0.1 m retest, and S′=(R−T′)/(1−T′) uses each amplitude’s retest. H̄′/H̄ is point-only at 0.01 and 0.1 m.

M averages windows within recording, recordings within vehicle-day, and days equally. All targets, transfers, denominators and amplitudes use one paired stratified day bundle, default seed 20261021 and 10,000 draws with UTF-8 city/day ordering and repeated-day multiplicities. The linear 0.00625 and 0.99375 quantiles give nominal 98.75% bands. Missing scientific inputs or a zero denominator make only dependent quantities unavailable. A nonfinite replicate invalidates that band while a finite point survives. T or T′ equal to one makes its dependent S or S′ unavailable. Original T can survive zero H′. Verified observed-zero headroom at a failed wrapper requires an investigation record before aggregate publication.

The Search reader checks all six required 0.1 m bands before deciding high, low or numbers only. High requires each lower endpoint >0.50 for that method. Low requires six upper endpoints ≤0.20. The Retest reader first checks V and finite R(0.01)≥R(0.1) for each seed. An upper endpoint <0 on a valid S or S′ band then emits each witness in ascending seed order, S before S′. Remaining six-band rules use inclusive lower limits 0.80, then 0.50, then l≤0≤u≤0.20, then numerical output only. The 0.01 m primed estimates have no role in branch selection. The approved templates below are bound verbatim. In the diagnostic templates {B} is the checkpoint ID.

> For each of the three checkpoints, the best of 14L [single-object / all-object] 0.1 m translations yields a mean gain more than half of mean H (nominal 98.75% lower limits).

> If only N1b qualifies as high, its √14-larger displacement prevents attributing the contrast to direction count.

> With the same number of tries, 0.1 m translations of one object or of all objects together yield at most one fifth of mean H for each of the three checkpoints (nominal 98.75% upper limits).

> For checkpoint {B} at 0.1 m, the nominal 98.75% band for S has an upper limit below zero; this comparison indicates R below T and requires investigation.

> For checkpoint {B} at 0.1 m, the nominal 98.75% band for S′ has an upper limit below zero; this comparison indicates R below T′ and requires investigation.

> At the nominal 98.75% lower limits, each checkpoint's own winners keep at least 80% of their normalized excess over cross-seed transfer under a 0.1 m perturbation.

> At the nominal 98.75% lower limits, each checkpoint's own winners keep at least half of their normalized excess over cross-seed transfer under a 0.1 m perturbation.

> Under a 0.1 m perturbation, each checkpoint's own winners retain no more than other seeds' winners transfer, to within 0.20 on the normalized scale.

## Historical gates and dependencies

| Gate | Existing signed record | SHA-256 | Relevance |
|---|---|---|---|
| P | `stageA/records/gates/GATE_P.json` | `f78b9499f3d72a3fcc27444736eecba5d66704968d7bc395eb326ea64e8a82eb` | Zero-amplitude byte identity supports the existing perturbation baseline. |
| T | `stageA/records/gates/GATE_T.json` | `9bc78fc8f45ab24b907beac88688f3ad62b9348cb8d69b48ae33781962a43fa3` | Positive-amplitude tensor and action-grid reference supports the keyed join. |
| U | `stageA/records/gates/GATE_U.json` | `3843ca2008d2711d24c69e9976126d4eef69cef908c5fe51efa75d53354a7b80` | Independent vector re-draw supports the registered translations. |
| K | `stageB/fetched/s29/gates/GATE_K.json` | `aaa496a92b76132ad9750b313f49eebca6304b89daf882f60fd386943bdab0ff` | Counts, write/read parity and cross-seed identity establish common legal actions. |
| 伪真值 | `stageA/records/gates/GATE_PSEUDOTRUTH.json` | `1eaf868ee56851c25a8ee88c980b4613d9e8ea93451ca4bf5edad52113f4180e` | Original constructed scorer and old reductions. The affected synthetic branch is exercised again below. |
| R | `stageB/fetched/s19/gates/GATE_R.json` | `8aa69eaefe9f472f0679de1c1650cc2f0e678f4cb18f48bf83374093fc4be246` | Formal S0 agreement and its registered tolerance support the Search baseline. |
| V | `stageB/fetched/s19/gates/GATE_V.json` | `86a2df43bf8946b283d487ce066091742bfbf1c55f10956d799199c0b685a1f0` | Original/retest shard identity is an explicit prerequisite for N2 decisions. |
| 第 8 闸（封存） | `stageB/fetched/s29/gates/GATE_SEAL.json` | `a229d86b9a53bcb043fe9537506cddb676582131fe6b419952c1fff5d63752a2` | The sealed ledger inventory supplies the positive predictions consumed by the successor. |

The earlier freeze carries the full R investigation and the accepted predecessor records. `amendment01_checks/INPUTS_ON_241.sha256` records the independently read remote identities. The dependency paths below bind the resolved study imports for the scoring, description, statistical and wrapper roles, as well as their metadata. Vendored files were separately verified on deployment.

| Absolute path on 241 | SHA-256 |
|---|---|
| `/home/thsxw/cl131/formal_s20261007/code/cl131/__init__.py` | `989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126` |
| `/home/thsxw/cl131/formal_s20261007/code/cl131/cache_build.py` | `b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3` |
| `/home/thsxw/cl131/formal_s20261007/code/cl131/common.py` | `26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa` |
| `/home/thsxw/cl131/formal_s20261007/code/cl131/invariants.py` | `d63d43a6b1d8c9a5b403f10f91bb9ec58232e1a5153344c99b183781fe17bfc0` |
| `/home/thsxw/cl131/formal_s20261007/code/cl131/ledger.py` | `45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5` |
| `/home/thsxw/cl131/formal_s20261007/code/cl131/lw_report.py` | `a81005df7cda325b086a5d1e4f55f3af9dafb45e256836e72ff24fa0875b71b4` |
| `/home/thsxw/cl131/formal_s20261007/code/cl131/model_adapter.py` | `24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb` |
| `/home/thsxw/cl131/formal_s20261007/code/cl131/native_rows.py` | `a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa` |
| `/home/thsxw/cl131/formal_s20261007/code/cl131/predictor_quality.py` | `e49f026fc27575b713547537ebb0c34b03a3a4e4fd23c5e737001e0593f5db4e` |
| `/home/thsxw/cl131/formal_s20261007/code/cl131/scoring.py` | `3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231` |
| `/home/thsxw/cl131/formal_s20261007/code/cl131/semantics.py` | `ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289` |
| `/home/thsxw/cl131/formal_s20261007/code/cl131/speed.py` | `795735dd5bda8f6d059e07f48a8283463848dbbc546ecd3c012ee7b701fc1dd2` |
| `/home/thsxw/cl131/cl286_noise_controls_execution/code_b/cl286_forward.py` | `713616707dde5e0e2eef5073ec3d16e1deda4e59b8fa0a1491fbc8d9934737d2` |
| `/home/thsxw/cl131/formal_s20261006/cl182/cl152_desc.py` | `072fa085b7e8fe954778b7593d1cc9791fbf472b5cb209f978f1d754d5905e59` |
| `/home/thsxw/cl131/formal_s20261006/cl182/cl167_wrap.py` | `cb7b0d3826419ab6ecf28a53c1ec11a700c3cd76510d43f2b08fc5fa3b5668c4` |
| `/home/thsxw/cl131/cl286_noise_controls_execution/amendment01/vendor/wrap_cl168.py` | `2396758924f8eb9dc1498192686e6959fa76d8d3f36faa244618acf0064d5301` |
| `/home/thsxw/cl131/cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py` | `ed64ad2adefa0032fb6e03cabbf4853692dc7e24aacef63a69b2798378d00902` |
| `/home/thsxw/cl131/cl152_desc/stat_inference.py` | `f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df` |
| `/home/thsxw/cl131/cl152_desc/inputs/development_v2_full_recordings.csv` | `8998cbaa6b69655307d024c820ae6d3e4d5964a86f582b41f96b290863bac2df` |
| `/home/thsxw/cl131/formal_s20261006/cl182/inputs/a3_783.csv` | `b40aafc4dd72ec5abfb251dd8af8aeb876dc87c73397596c396a940b2691070d` |
| `/home/thsxw/cl131/cl168_cross_seed/cl152_desc.py` | `072fa085b7e8fe954778b7593d1cc9791fbf472b5cb209f978f1d754d5905e59` |
| `/home/thsxw/cl131/cl168_cross_seed/inputs/development_v2_full_recordings.csv` | `8998cbaa6b69655307d024c820ae6d3e4d5964a86f582b41f96b290863bac2df` |
| `/home/thsxw/cl131/cl168_cross_seed/stat_inference.py` | `f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df` |
| `/home/thsxw/cl131/cl151_scoring/cl100_f3_scorer/ego_scorer.py` | `2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5` |
| `/home/thsxw/cl131/cl151_scoring/cl100_f3_scorer/reference_predictors.py` | `c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb` |
| `/home/thsxw/cl131/cl168_cross_seed/cl100_f3_scorer/ego_scorer.py` | `2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5` |
| `/home/thsxw/cl131/cl168_cross_seed/cl100_f3_scorer/reference_predictors.py` | `c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb` |

## Acceptance and reproduction

The local final run passed **626 of 626 assertions in 17 named cases**. The main suite supplied 383, independent stop-receipt replays supplied 180, the Windows journal supplied 47, and the Linux descriptor/protocol probes supplied 16. Each failed-stop case passed by producing the expected stop, with its observed role counts and file disposition. All 13 stop cases and their durable records are in STOP_EVIDENCE.json. Each assertion ID, case, expected value, observed value and result is in ACCEPTANCE.json.

| Evidence | Expected and observed |
|---|---|
| Constructed seventh-gate entry and matrix, 246 assertions | CL131 scorer, original CL168 ties/negative gains, signed keyed lookup, abstentions, duplicate/missing/wrong-target keys, schema, roster, repeated-day replicates, endpoints, denominator and nonfinite cases. Both method/contrast directions, inclusive limits, shuffled witnesses and literal sentences passed. |
| Full success, 89 assertions | 3 A + 6 B + 6 C opens, 15 closes, 15 completed receipts. Six replaceable plus one L=0 fixture window. A had 18 gets and 144 eight-share draw evaluations. B and C together had 84 gets. Total 102 gets. First identity on first handle. Zero postprocessing opens or gets. Six official wrapper sets and one aggregate report. |
| Synthetic scalar oracle | At 0.1 m R=3/4, T=3/8, S=3/5, T′=1/4, S′=2/3, H̄′/H̄=1/2. At 0.01 m the primed points and point-only headroom ratio match their separate hand expectations. The companion N1b point and both endpoints equal 1/8 for each seed. Search produced N1-1 (N1 only) and Retest N2-3 on this constructed report. |
| Authentication and access stops | Manifest, config, helper digest and shadowed actual import each stopped before any open. A1 identity mismatch logged one open, zero gets, one close and zero accepted scores. |
| Disclosure guards | CL152 switching counts of four and three, and boundary count of four, stopped ahead of C's writer and open. CL168 barred and unresolved support each stopped before its writer or staging. |
| Unofficial staging | Wrapper rc, failed reconciliation and m_mm disagreement each kept staging unofficial. Official out and final report were absent. On success official promotion followed the wrapper and independent reconciliation checks. |
| Protocol and journal | Windows used a disposable journal, starting at entry 8, verified all 15 independently hashed numbered appends and duplicate refusal. A separate Linux probe tested multi-block positioned reads of a regular binary fixture, short reads, partial construction, refused duplicate gets, bad acknowledgments and the printed prerequisite stop. |

The synthetic Linux run used Ubuntu 22.04, CPython 3.10.12 and NumPy 2.2.6. The registered 241 interpreter is CPython 3.10.22 with NumPy 2.2.6. The wheel used locally was `numpy-2.2.6-cp310-cp310-manylinux_2_17_x86_64.manylinux2014_x86_64.whl`, SHA-256 `fc7b73d02efb0e18c000e9ad8b83480dfcd5dfd11065997ed4c6747470ae8915`. Windows journal verification used native CPython 3.9. Local Linux commands below are relative to the CL286 task directory. Set PYTHONPATH to the absolute successor tests and module directories and a Python environment containing the stated NumPy. Set CL286_TRACE to an existing empty per-run trace directory to enable the H5/forward/write tripwires and record child processes. The fixtures bind local copies of the registered study helpers in the surrounding workspace. Directories below are disposable test destinations.

```sh
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
python3 -B amendment01/tests/acceptance.py amendment01_work/final/group1 constructed success manifest config import 'shadow import' 'h5 identity' four
python3 -B amendment01/tests/acceptance.py amendment01_work/final/group2 three 'boundary four' 'cross barred' 'cross unknown' 'wrapper rc' reconcile 'm mismatch'
python3 -B amendment01_checks/verify_stops.py amendment01_work/final/stop1 manifest config import 'shadow import' 'h5 identity' four 'cross barred'
python3 -B amendment01_checks/verify_stops.py amendment01_work/final/stop2 three 'cross unknown' 'wrapper rc'
python3 -B amendment01_checks/verify_stops.py amendment01_work/final/stop3 'boundary four' reconcile 'm mismatch'
CL286_CASE='guard probes' python3 -B amendment01_checks/probe_guards.py
python3 -B amendment01_checks/collect.py
python3 -B build_amendment01.py
```

The guard probe stdout is saved as amendment01_checks/GUARD_PROBES.json. On Windows, with the successor tests and module directories on PYTHONPATH, run `python -B amendment01_checks/windows_journal.py` under the case label `windows journal` and save UTF-8 stdout as WINDOWS_JOURNAL.json before collection. The temp directory is amendment01_work. The tests create only disposable synthetic ledgers and a temporary journal. Fixture unlock, identity and disclosure thresholds apply only to those fixtures. Final line counts cover all six successor modules including their inherited lines. 1,224 of 1,334 executable lines ran. Every unexecuted line and its reason, function range and case-to-assertion map are in COVERAGE.md. LINE_AND_BRANCH_EVIDENCE.json gives the per-case line events and observed branch transitions. The desktop live-SSH/report CLI and remote live CLI were intentionally outside this deployment run. Hardware, disk and uninduced corruption failures also account for uncovered lines.

## Signed evidence identities

| Local file | SHA-256 |
|---|---|
| `amendment01_checks/ACCEPTANCE.json` | `f985c86d4b5adc4794d98995d86d503fdfc7516e4f3f8732e20d58563b76a4ce` |
| `amendment01_checks/COVERAGE.md` | `4f072761bbff8cbaef9316afd440e21efc4635307a4fba4ff4b5d6e7987d208b` |
| `amendment01_checks/DEPLOYMENT.md` | `15134fe701ed3cf5f9182ac3bdda04f855f9bc75fbc340f4b4154fc0522d94b2` |
| `amendment01_checks/GUARD_PROBES.json` | `9a98360181294afa057282407e2ff870b685e6e2e2d5a5f18c038617f67e44df` |
| `amendment01_checks/INPUTS_ON_241.sha256` | `9bcb464a3c34a174d75508521432a394f7b156429334b383acacebdd24c2c3f8` |
| `amendment01_checks/LINE_AND_BRANCH_EVIDENCE.json` | `37562e23a84b3c844d3a59723a72e90f49eeee60d03346c5cd3bd493c8239054` |
| `amendment01_checks/STOP_EVIDENCE.json` | `008549a05d05f21820535561bf0dc8e284a44482e511d1043c2dc9e59cf53190` |
| `amendment01_checks/WINDOWS_JOURNAL.json` | `b4e2d2b30bc6bc60c5448d0b2d90ba4013e24a424ee1a9a2e8de9387616be908` |
| `build_amendment01.py` | `5a72cae3c195111ca27432d714677e6fd364bb3514a8390270799a6e16ffc49a` |
| `amendment01_checks/collect.py` | `84de47cc37b159f97803f3aca7233baa18af35a88e6a3e8552dfbf2da2c89275` |
| `amendment01_checks/probe_guards.py` | `052075428d5834d1265453511cc1bd5748f1a606b0f9c6dae697b6893a4e93ca` |
| `amendment01_checks/verify_stops.py` | `ae5d5cf6760223d20feedd677e66fec53a03cd010d12f846a940c16a6b61ed8b` |
| `amendment01_checks/windows_journal.py` | `369abdbe5c673b7dc4e4e577c9e7c7244fddd2b780def4befe6a3443bb884901` |

The archive was published on 241 at `2026-11-19T17:51:54+08:00` according to its clock. The package readback measured all 18 members at their final paths. The first real access and any publication of a measured result require the separate truth-stage dispatch and its independently supplied bindings. This freeze signs zero real accesses.
