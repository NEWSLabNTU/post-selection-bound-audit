# CL1207B | One scheduled pause for MTR nuPlan 07 on 142 GPU1, offline preparation [C14][C15]
Tier 1 - Offline only. An unusable proposal delays the handoff. Preserve all earlier files and stop before deployment.
Action: read-only

科研（9） · 2026-12-14 21:15 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]
To CL829 MTR nuPlan训练. Owner requests local offline implementation and verification before signing. No server connection, deployment, stop, signal, reservation, GPU work, real data or label read, training launch, registration change or reuse of an earlier launch. Use both research skills, existing gates and sealed source identities. Work only in the new directory below with synthetic fixtures [C14][N01]. Do not change the original entry or config. Return a source delta, offline verification receipt, proposed bindings and operator walk with SHA-256 and path in one block. Report the first unresolved blocker now [C03][C04][C14][C15][N01].

Implement the server tmux handoff for review. Keep GPU0 with the lab. Keep the single 07 starter and its watchdog mutually exclusive with Wayformer. Bind readiness to approved 7b, build, key/mask and forward release receipts plus card and successful predecessor checks. If ready before 07 starts, give the card to Wayformer first, void the exception, then start 07 once. Otherwise keep the existing 07 launch. At first complete readiness during 07 issue one identity-bound controlled request. Stop only after the next completed epoch publishes, replica and original match the lineage and the process exits correctly [C07][C15]. Launch the approved forward once, then resume at the verified next epoch only on clean terminal confirmation [C15][N01]. Fail closed on stale state, races, missing approval, failed forward, invalid or duplicate attempts. No delete, no signal, no second instance. Design for server-only operation. Do not emit a usable production request here [C07][C08][C09][C10][C11][C13][C14][C15][N01].

The existing runtime excludes this reason and the automatic watcher refuses a controlled stop. Preserve the original registration and restrict the proposed exception to this exact signed deviation, immutable parent, unique request and fresh attempt. Never classify it as infrastructure failure. The original 08 ruling cannot license this run. Preserve the owner decision before any validation or test output, request, times, ancestry and replica proof [C06][C07][C08][C09][C12][C14][C15][N01].

Verification list. Cover the two orderings, one-shot mutual exclusion, refusal of unsafe state and continuation at the next epoch. Check weights, optimizer, LR scheduler progress, AMP scaler if active and explicit inactivity under 32-true, Python, NumPy, Torch CPU and every visible CUDA RNG, loader generator, sampler epoch and full order. Bind to the existing comparison and CUDA supplement. For actual restart implement capture of the last and first five training-loss steps with LR, epoch and global step, detect discontinuity or uncertainty and stop for review. Do not invent a scientific threshold or choose a checkpoint by loss. If a human judgment or an extra owner rule is required, isolate it as a blocker. No extra experiments or change to scientific settings. Original failures retained. Return without deploying [C01][C02][C03][C05][C14][C15][N01].

```access
READ | pc | T5\cl829_mtr_formal_training_entry\exec
READ | pc | T5\cl1207_mtr07_resume_equivalence_142
READ | pc | T5\cl1203_keyan9_scheduling_and_receipts
READ | pc | T5\cl1206_wf_nuplan_7b_142_dispatch
READ | pc | T5\cl1104_ruling_mtr08_restart_basis_lab_card
READ | pc | T5\cl471_wayformer_training\remote\ssh142_log\2863_10.2.15.142\stdout.txt
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\*
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\tools\test_stop_resume_cpu_r4.py | 8d36ca8f7db0d4a704472ce2c61c9a931b223385ebc025bde21fed33123529a6
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\package\acceptance\tools\compare_acceptance.py | d87fbe62e246fa7848dcc335ebb4762247ec4e1d956cdf56ecaaf8462aecc7f3
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\nuplan_mig08_acceptance_20261206\configs\r2\MTR_NUPLAN_S20261007_CANDIDATE.json | 395e93580bd427bb20a132c5bc4be8760cd467e46133edc32c6cfb58e70767f4
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\facts\FACTS_S07.json | 0f29a4490c9153d7fb439c91b89d22799bf4e31f4a012b461d8a7c9a441c53e4
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\ACCEPTANCE_PLAN_RESUME08_20261213_r3.md | 3bdc535703b4a6ff967361faf3d1730660ec81b82be06f0bdc452ccfade91231
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\nuplan_mig08_acceptance_20261206\configs\r2\registration_s07.json | fe64079c438703d312bc3c04faa39096af7c893f1c927524e514ea3636cd254d
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\entry_stop.py | 6dece0b72b716d36dfab7578ee7e75ed32adfe1fff16b031f84888f02fe303c9
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\mtr_runtime.py | 79049d728e6cbf13a0a49c5eb5dff508016b128c1a35cf2863b4416f2d09514a
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\tools\auto_resume_142.py | 594409ad4d83473246a385f4b4fbb52227a39127bab90a124f99cac2f954736a
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\tools\derive_resume.py | decde9e5984f99ff6728e0d42b31c409dce6f625f8129dce162c4b959b08ab3e
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\package_r1\chain_mtr.py | bc3016c116f36316310e86c349679e60f71d9933300bd8a96d41997356748eaa
C12 | sha | T5\cl1104_ruling_mtr08_restart_basis_lab_card\RULING_CL1104_MTR08_RESTART_BASIS_LAB_CARD.md | 847c810bee5cd1fc94c4f5ece0171a6dfa5364f1ce44623357b64bef116f9ca4
C13 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2863_10.2.15.142\stdout.txt | 101a3c573128f079035d7015f48a67f7adf9bffd6293f3144b76bbd2d6d3a75b
C14 | sha | T5\cl1207_mtr07_resume_equivalence_142\RECORD_CL1207A_CONDITIONS_AND_COVERAGE_r2.md | 3dff271479333cde7ddd0f016371fa7ee7c28617dcf5cab98f10228f8dacb107
C15 | sha | T5\cl1207_mtr07_resume_equivalence_142\RULING_SIGN_CL1207_MTR07_ONE_SCHEDULED_PAUSE_r2.md | b849cb60996e49936c2c0d8e0219ded3e2e45f21c96c4329ccbe5d0b794801a6
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
