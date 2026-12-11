# N0 noise entry: design page (WOMD, DenseTNT and NDPNet)

Tier 1 - if this is wrong we lose card-days on 133 (wrong forward counts, an entry that breaks a frozen gate, or a range chosen on a wrong time); recovered by rewriting before any noise forward runs.
Action: none

Written 2026-12-07 23:23 by the NDPNet/DenseTNT coordination session for the coordinator [C01]. This is a design: no code was written and no server was touched. Counts and hours come from saved scripts [C47][C58]; hours are estimates (forwards ÷ the 07 ledger rate on 133, 59.03/s [C57]).

## 1 Amplitudes and forwards the readings use (per seed, K31)

The contract r2 keeps the A04 items 9–10 noise products (K1, line 67 [C03]; K2, line 68 [C04]) and binds perturbed outputs to "their K31 protocol" (line 92 [C05]). There is no r3 yet: it is critical-path row A1 [C34]. The K31 mapping is the proposal table (lines 60–66 [C29][C30]), approved by the owner: "同意，但是要加快进度" [C33]. A04 takes N1, N1b, N2 and the pre-truth checks from the noise registration and its addenda (line 207 [C07]).

| Product | Amplitude | Used for | Forwards | Source |
|---|---|---|---|---|
| N1, one object translated | δ = 0.1 m | search reading | 2,996,460 [C55] | A04 line 240 [C09]; registration lines 40–42 [C15][C16] |
| N1b, all 31 objects translated | δ = 0.1 m | search reading | 2,996,460 [C55] | A04 line 240 [C09]; registration line 43 [C17] |
| N2, full ledger recomputed | ε = 0.1 m | retest branches 2–5 | 3,299,254 [C54] | A04 line 281 [C11]; registration lines 53–55 [C18][C19][C20] |
| N2 | ε = 0.01 m | retest step 1: R(0.01) ≥ R(0.1) | 3,299,254 [C54] | A04 line 280 [C10] |
| Gate R, N1/N1b path at zero (shared) | 0 | pre-truth check | 2,996,460 [C55] | addendum 01 line 19 [C23]; A04 line 211 [C08] |
| Gate V, N2 path at zero | 0 | retest step 1 premise | 3,299,254 [C54] | addendum 01 line 20 [C24]; A04 line 280 [C10] |
| N1, N1b | δ = 0.3, 1.0, 3.0 m | report curves only | 17,978,760 [C52] | registration line 42 [C16]; proposal line 68 [C31] |

- Reading subset 12,591,428 [C49]; gates 6,295,714 [C50]; subset + gates 18,887,142 [C51]; everything 36,865,902 [C53].
- The candidate-matched version reuses N1 draws 0–31 per slot and the first 992 N1b draws [C70]: no extra forwards.
- Open point for r3: the approved N2 count includes the order control O (148,468) [C30], but registration line 55 lists native, deletions and replacements only [C20], which is 3,150,786 [C56]. The N2 quantities I read (registration lines 57–60, A04 line 213) use no O. I recommend no O in N2 and gate V; the hours here keep O (upper side).

## 2 The entry: how a noise forward is computed

Main entry `predict_ledger_133.py` [C35], the adapter recorded in the 06 ledger [C46]:
- DenseTNT: per window, scene parse and road graph (line 76 [C39]). Per action: `vector_input` (line 95 [C41]), boundary asserts (lines 100–103 [C42]), one model call on a list of one item (line 106 [C43]), one row (line 109 [C44]). One commit per window (line 112 [C45]). Torch is single-threaded (line 25 [C36]).
- NDPNet: per window, `native_scene` (line 71 [C38]); per action, one graph batched alone (line 82 [C40]).
- Both main ledgers therefore run one action per model call. The ledger header has no `batch_size` field (line 62 [C37]).

**Frozen constraint.** Addendum 01 line 28 batches positive N1/N1b draws with the formal ledger header's `batch_size`, within one window [C26]. Gate R runs zero amplitude through that path (line 19 [C23]). For these models that means one draw per call. Batching several draws per call changes addendum 01 item 2, a reviewer-set implementation item [C27], so it needs a new addendum before any gate runs.

**Choice: per-draw forwards in the main loop, batch of one (recommended).**
- Once per window: parse the scene, build the road graph, take the S0 roster, and draw the translations from the registered stream [C14][C66].
- Per draw: translate the chosen object's valid history positions before the model's own feature builder. This is the WOMD form of registration line 28 [C13]: x and y only; velocity, heading, size, type and valid flags unchanged. Then run the main per-action steps unchanged.
- N2: translate every non-ego object once per window [C18], then run the unchanged main loop.
- Cost per forward:
  - N2 and gate V: equal to a main forward by construction, 15.5 h per ε [C54].
  - N1, N1b and gate R: about equal, since they use the S0 roster (31 occupied slots plus ego in every replaceable window [C72]) and the same model call. This is an inference, measured in section 3. That gives 14.1 h each [C55].
- Three things would break this estimate:
  - The DenseTNT asserts compare against the unperturbed `scene.tracks` (lines 98–103) and must use the perturbed states. Check T supplies the independent expected values [C22].
  - Copying the whole scenario or rebuilding the road graph per draw would add per-window work to every draw.
  - NDPNet: if the translation cannot enter after `native_scene` (line 71 [C38]), every draw repeats per-window work. I have not read `womd_data`, so NDPNet's cost is unknown.

**Alternatives, decided by the first hour.**
- (B) Several draws per call: needs the new addendum. The gain is bounded by the model-call share of a forward, which is unmeasured.
- (C) Rebuild just the moved object's vectors: an engineering change inside the choice above, worth it if `vector_input` dominates. It must pass check T.

**Storage.** A04 locks xy30 [C08]; the main entry writes xy60 in float64 (lines 62 and 109). Writing xy30 halves the trajectory blob (5,760 B to 2,880 B per row). At the main row size, subset + gates take 165.8 GB per seed [C51]. Free space on `/mnt/p5plus` was 126,842,855,424 B at 22:20:22, with the 07 ledger still growing [C14][C15]. So either xy30 rows, or moving each finished noise ledger off 133, is needed.

## 3 First hour on the target card (plan; runs after a release)

- **Preconditions.** The N0 code exists, has passed checks P, T, U and K on a CPU stand-in, and the first hour is released.
- **Card and inputs.** 133 RTX 5090, after the DenseTNT 07 ledger exits (estimate 12-08 12:47 [C67]). DenseTNT 06 checkpoint, whose ledger has been read back [C46].
- **Arms.** Three arms run through the same entry, window by window in rotating order, so host drift and co-tenant load fall on all three:
  - M, the main loop;
  - R0, the N1 path at δ = 0;
  - V0, the N2 path at ε = 0.
- **Why zero amplitude.** It runs the same per-draw arithmetic as positive amplitude, and it produces no noise output, so the range decision stays open [C32]. Its rows also give an early partial check against the 06 ledger: 1e-3 m on xy30 plus Top-1 for R, bitwise for V [C08][C23].
- **Window sample.** A script fixes the sample before the first forward, from the label-free window table [C71]: windows stratified by L_w, sized for about 15 min per arm. The list digest is recorded.
- **Recorded.** Rows and wall time per arm. Per-forward stage times: perturbation, `vector_input`, asserts, model call (line 106 waits for the GPU when it converts to numpy), insert and commit. Every 10 s: GPU utilisation and memory, process CPU, load average and co-tenants. Bytes per row.
- **What each reading decides.**
  - R0/M and V0/M on the same windows give the factor on the hours in section 1.
  - The model-call share decides (B); the `vector_input` share decides (C).
  - Bytes per row decide xy30 or transfer.
  - A failed early R/V comparison stops N0 before any long run.
  - Full-product hours = forwards ÷ measured rate, by script.
- **NDPNet.** The same plan applies once its main ledger has run on its card. Until then NDPNet noise hours cannot be estimated.

## 4 For the owner's range decision (DenseTNT; NDPNet unknown)

| Option | Per seed at 59.03/s | Three seeds, one card | Per seed over measured host states |
|---|---|---|---|
| A: δ 0.1 m only, both ε, gates | 88.9 h [C60] | 266.6 h = 11.1 d [C61] | 74.8–263.2 h [C62][C63] |
| B: A plus δ 0.3, 1.0, 3.0 m (full registration) | 173.5 h [C60] | 520.4 h = 21.7 d [C61] | 145.9–513.8 h [C62][C63] |

Recommendation: run option A first in either case, since every reading needs it. Decide on the three larger δ after the first hour and before the first positive-amplitude forward. Dropping them removes no reading [C31] and must be disclosed [C32]. The main risk is that NDPNet's per-draw cost is several times its main cost (section 2); that would shift the decision more than any DenseTNT figure here.

```claims
C01 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\records\COORDINATOR_MSG_20261207_N0.txt | 2 | contains "下一步请交一页噪声入口 N0 的设计"
C02 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C03 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\REVIEWED_WOMD_ANALYSIS_SPEC_r2.md | 67 | contains "A04 items 9–10 use their specified noise products"
C04 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\REVIEWED_WOMD_ANALYSIS_SPEC_r2.md | 68 | contains "exact K31 noise/count binding is a pre-scoring signoff dependency"
C05 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\REVIEWED_WOMD_ANALYSIS_SPEC_r2.md | 92 | contains "Bind repeated/perturbed outputs and their K31 protocol for retest/noise"
C06 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\REVIEWED_WOMD_ANALYSIS_SPEC_r2.md | 59d7f84b5e2bad46887f02740c880b3f79adbd5a4320994973c2d012e686ad10
C07 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 207 | contains "含 N1、N1b、N2 与读真值之前的八项核对"
C08 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 211 | contains "CL250 锁定的 xy30"
C09 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 240 | contains "只用 δ = 0.1 m"
C10 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 280 | contains "N2 零幅全账本逐动作逐位一致（闸 V，第 3 条），且三颗种子各自的点值 R(0.01 m) ≥ R(0.1 m)"
C11 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 281 | contains "只有 0.1 m 的 S、S′ 进入第 2–5 支"
C12 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C13 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 28 | contains "平移一个对象 = 把它全部有效历史帧的"
C14 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 30 | contains "Generator(PCG64(SeedSequence([20261117, 实验号, 幅度序号, 窗口序号])))"
C15 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 41 | contains "每个非 ego 占用槽位恰好 L_w 次"
C16 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | contains "δ ∈ {0.1, 0.3, 1.0, 3.0} m"
C17 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 43 | contains "N1b：全对象同时扰动"
C18 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 53 | contains "窗口里的每个非 ego 对象"
C19 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 54 | contains "ε ∈ {0.01, 0.1} m"
C20 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 55 | contains "原生、全部合法删除、全部合法替换"
C21 | sha | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79
C22 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 16 | contains "T 非零幅的改动恰好是该改的"
C23 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 19 | contains "R 零幅的预测（N1 / N1b，全部批）"
C24 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 20 | contains "V N2 不变"
C25 | sha | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | ddf33b5f0bb532f758c2a2209763fdbeab1b2924c50231371da7398bab274a89
C26 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 28 | contains "批大小取该种子正式账本头里的 `batch_size`"
C27 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 54 | contains "第 2–5 项是实现细节，由审查方定"
C28 | sha | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 56d8d5df4e313294fa397ccb5739de4eea862cd3b8b6efebe71d96f6698d1b82
C29 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 60 | contains "每颗每个幅度 2,996,460 次前向"
C30 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 64 | contains "每颗每个 ε 3,299,254 次前向（S0 5,858、D 148,468、R 2,996,460、O 148,468）"
C31 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 68 | contains "更大幅度的 ρ“只作曲线展示”"
C32 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 84 | contains "由负责人在任何噪声输出出来之前决定是否删 0.3、1.0、3.0 m 三条曲线"
C33 | ruling | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\LEDGER_SNAPSHOT_20261206_1450.txt | 7091 | contains "同意，但是要加快进度"
C34 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\CRITICAL_PATH_NDPNET_DENSETNT_20261206.md | 70 | contains "A1 分析合同 r2 → r3"
C35 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py | 68cce20c5e9fe84efe049781bb051cb59acdac950693b4a58eec7c317f225109
C36 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py | 25 | contains "torch.set_num_threads(1)"
C37 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py | 62 | contains "xy_shape=[6,60,2]"
C38 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py | 71 | contains "record=native_scene(scene,features,[row['sdc_id']])"
C39 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py | 76 | contains "scene=cls.FromString(raw);worldmap=bridge.roadgraph(scene)"
C40 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py | 82 | contains "Batch.from_data_list([target_graph("
C41 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py | 95 | contains "item=bridge.vector_input(scene,roster,20,60,dargs,False,worldmap)"
C42 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py | 100 | contains "assert np.array_equal(capture['states'],expected)"
C43 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py | 106 | contains "result=model([item],torch.device(args.device))"
C44 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py | 109 | contains "db.execute('INSERT INTO predictions"
C45 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py | 112 | contains "db.commit()"
C46 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense07_concurrency\records\check_readback06_01.txt | 13 | contains "PASS metadata adapter_sha256: observed '68cce20c5e9fe84efe049781bb051cb59acdac950693b4a58eec7c317f225109'"
C47 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\tools\noise_forwards_n0.py | 8ded237640d8a58494d0f8f729fe8392bf58e0ee5e7ade1e19d5b6edeb6c5508
C48 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\N0_FORWARDS_20261207.txt | 98f3b9b0e361e258296a8e7bd690a124e8b6a4f3a9328e69dafe34977b56b97d
C49 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\N0_FORWARDS_20261207.txt | regex ^TOTAL reading subset: 12,591,428 forwards = 3\.8164 main ledgers; 59\.3 h per seed | exactly 1
C50 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\N0_FORWARDS_20261207.txt | regex ^TOTAL zero-amplitude gates: 6,295,714 forwards = 1\.9082 main ledgers; 29\.6 h per seed | exactly 1
C51 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\N0_FORWARDS_20261207.txt | regex ^TOTAL reading subset \+ gates: 18,887,142 forwards = 5\.7247 main ledgers; 88\.9 h per seed; 165\.8 GB at the main row size$ | exactly 1
C52 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\N0_FORWARDS_20261207.txt | regex ^TOTAL remaining amplitudes: 17,978,760 forwards = 5\.4493 main ledgers; 84\.6 h per seed | exactly 1
C53 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\N0_FORWARDS_20261207.txt | regex ^TOTAL all: 36,865,902 forwards = 11\.1740 main ledgers; 173\.5 h per seed | exactly 1
C54 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\N0_FORWARDS_20261207.txt | regex ^N2 at 0\.1 m: 3,299,254 forwards; 15\.5 h; 29\.0 GB$ | exactly 1
C55 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\N0_FORWARDS_20261207.txt | regex ^N1 at 0\.1 m: 2,996,460 forwards; 14\.1 h; 26\.3 GB$ | exactly 1
C56 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\N0_FORWARDS_20261207.txt | regex ^main ledger 3,299,254 \(S0 5,858, D 148,468, R 2,996,460, O 148,468\); S0\+D\+R without O 3,150,786$ | exactly 1
C57 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\N0_FORWARDS_20261207.txt | regex ^06 ledger bytes per row 8,778; rate 59\.03 fwd/s$ | exactly 1
C58 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\tools\noise_range_options_n0.py | 45f7db3688d908fb6bf46706dc8cbc550d86ab3ae30a9f31311e5f4890ea4dc5
C59 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\N0_RANGE_OPTIONS_20261207.txt | 1ba5d6892c91914513ece14ab1e2c420df6c7a83d708d24ff4aee2105edfd906
C60 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\N0_RANGE_OPTIONS_20261207.txt | regex ^rate 59\.03 fwd/s \(07solo\): per seed gates 29\.6 h; option A 88\.9 h; option B 173\.5 h; difference B-A 84\.6 h$ | exactly 1
C61 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\N0_RANGE_OPTIONS_20261207.txt | regex ^rate 59\.03 fwd/s \(07solo\): three seeds option A 266\.6 h = 11\.1 d; option B 520\.4 h = 21\.7 d; difference 253\.8 h = 10\.6 d \(one card\)$ | exactly 1
C62 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\N0_RANGE_OPTIONS_20261207.txt | regex ^rate 70\.17 fwd/s \(06late\): per seed gates 24\.9 h; option A 74\.8 h; option B 145\.9 h; difference B-A 71\.2 h$ | exactly 1
C63 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\N0_RANGE_OPTIONS_20261207.txt | regex ^rate 19\.93 fwd/s \(06shared\): per seed gates 87\.7 h; option A 263\.2 h; option B 513\.8 h; difference B-A 250\.6 h$ | exactly 1
C64 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense07_concurrency\records\server_13_both.txt | 8 | contains "available_bytes": 126842855424"
C65 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense07_concurrency\records\server_13_both.txt | 8 | contains "start": "2026-12-07T22:20:22"
C66 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 32 | contains "方向角 θ = 2π·u 与位移 (δ·cos θ, δ·sin θ) 用 float64 计算"
C67 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense07_concurrency\records\eta133_07_01.txt | 5 | contains "end estimate 2026-12-08T12:47+08:00"
C68 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense07_concurrency\scripts\read133.sh | 14 | contains "W = Path('/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203')"
C69 | sha | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\K31_COUNTS.txt | 281dd3fc9c759f1517eda3b710f81b456578f0bad9f37faf2920bb2821ee7d87
C70 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\K31_COUNTS.txt | regex ^candidate-matched draws per L_w>=32 window: N1 31x32 = 992 ; N1b first 992$ | exactly 1
C71 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py | 24 | contains "7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90"
C72 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\K31_COUNTS.txt | regex ^n_occ among replaceable windows \{31: 3247\}$ | exactly 1
```
