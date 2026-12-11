# CL436 rehearsal A · local preparation delivery

Tier 1 - Local, replaceable preparation for reviewer disposition.
Action: none

Prepared by Codex for CL298. The received dispatch matched its adjacent passing receipt. This delivery covers the reader amendment candidate, dev34 rebuild, constructor disposition and A rehearsal materials. It returns at the local review point. No host command, formal-access operation or rehearsal launch was issued during this dispatch. [C01][C06]

## Candidate and provenance

The authenticated dev33 archive and independent 97-member manifest were the baseline. A clean independent rebuild from the complete diff and that baseline produced the same 98-member archive. The source tree is at `candidate/dev34`. The original registrations, baseline and prior run evidence retain their original identities and evidentiary scope. [C04][C05][C07][C08][C09][C10]

Both build outputs have SHA-256 `b7777a7916129f632863bd9d16067c01054069a46f1ded9c67981c009ea7b815` [C07][C08].

| Changed member | Property and consumer |
| --- | --- |
| `womdr/entry.py` | The seed and joint dispatch enforce the mode guard and bind the external attempt history. The bounded exit is consumed by the launcher and audit review. [C10] |
| `womdr/joint_main.py` | Runs the mode guard before its Writer path, including direct stand-in calls. [C10] |
| `womdr/launch_history.py` | Exclusively creates external invocation evidence, fsyncs events and records exact annotation metadata intent, Boolean outcome and ordinal. The signed release digest identifies the nominated path without publishing it. [C10] |
| `womdr/provider.py` | Moves unbound runtime setup past the durable access boundary, removes its old annotation metadata check, and makes file and POSIX directory fsync failure stop setup and access. [C10] |
| `womdr/release.py` | Gives the exact grant to the seed, separates lexical protected comparisons from admitted path resolution and enforces reader mode. The summary is written by seed one. [C10] |
| `womdr/seed_main.py` | Checks existing attempts and later seed state/access before the first-seed claim. Early refusal returns a bounded reason without internal state or STOP. The first write claims the attempt. Later seeds consume the earlier release record including mode. [C10] |
| `womdr/writers.py` | Uses the same bounded stop serializer for returned labels and internal STOP. External history also receives state and exit classification. [C10] |
| `standin/harness.py` | Affected early cases consume invocation status and verify the absence of new internal records. The real-without-release case consumes its external launch history. [C10] |

See the separately versioned amendment candidate for the exact base and projection amendment digests and clause mapping. See the constructor walk for what the retained source proves and what requires later scoped binding. [C02][C11][C12]

## A package and interfaces

- `build_a_release.py` consumes one SHA-pinned A binding. It requires `purpose=CL436-A`, `mode=standin`, a fresh absolute run root, declared protected roots, canonical positive inventory roots, separately scoped reader credential roots, an exact inventory of file/path/hash/group rows, the A config and administrative bindings, the complete required item map and the separately provided 30-set CL308 root. Credible run-specific envelopes, ruling and timestamp are produced by the later authorized process and provided as input to the builder. They are absent from the local fixture. Paths and hashes for the actual 241 inventory still need binding. [C18][C03]
- `check_a_staging.py` checks the staged inventory, cache, stage-0 context length and three original ledger indexes and their identified leaves. The staging owner must bind the remaining explicit noise-wave and gate leaves, population receipts, stage markers, CL429 tables, CL250 controls, supplement 04 and code/cores. Stage-A shared artifacts are checked against the signed positive inventory by the release builder. [C21][C18][C03]
- `generate_a_inputs.py` accepts SHA-bound stage JSON with `purpose`, a census file and one original-S0 NPZ entry per registered seed. Entries each give a same-directory leaf and digest. Census rows contain `id`, `cached` and label-free `track_ids`. Each NPZ contains Unicode `ids`, `probs [N,M]`, integer `top1 [N]` and `traj [N,M,30,2]`. The approved later staging path materializes those extracts from actual ledgers. The generator validates first-argmax identity, uses the dispatch's exact ASCII domains, NUL bytes, original UTF-8 IDs, full big-endian SHA integer and PCG64, and emits one adapter shared by all three seeds. On a cached scene with available track IDs, stand-in annotations choose the UTF-8-smallest distinct ID and record unresolved count zero. [C19][C01]
- `check_a_inputs.py` independently checks baseline assignment, directions, 30-frame shape, Euclidean endpoint, full adapter ordering, zero unresolved annotations and all-nine missing-target rows [C20]. Reversed enumeration used identical fabricated trajectories by scene. The local fixture used seven cached scenes. A requires 5,858 cached scenes and 5,867 pre-native scenes. [C20][C14][C03]
- `import_walk.py`, `serial_a_policy.py` and the serial design state the review interfaces for seed and joint imports, external history, repeated T3, serial process status and external RSS. The host-specific wrapper remains a draft pending exact signed paths, environment and commands. [C23][C24][C25]
- `check_a_outputs.py` reports gate-dependent coverage and registered, stored numerical checks from ordinary CL168 and CL176, N2 CL168, eligible prefix reconciliations and pooled W1=W2+W4. It links each seed to one synthetic-adapter access and checks joint projection wording against the control binding. The scorer decomposition and T6, probability sum and RNG mean assertion lack exported measured residuals in the relevant reader outputs. CL176's positive-maximum tie stop and the F joint stop are independent of gate outcomes. Row 145 suppression and the pooled main/companion mappings remain in the existing pre-access docket. [C22][C03][C06]

## Local tool record

Work used Windows PowerShell, CPython 3.9.13, NumPy 2.0.2 and SciPy 1.13.1. The candidate build and checks used `python -B`. An isolated Windows fixture stubbed the Linux resource module and injected narrow environment, release and durability failures. Module resolution was tested in a separate fabricated child. No actual YAML resolution, dataset construction or real-provider source opening was exercised. [C14][C12]

```powershell
$P = 'D:/Codex/2026-10-23/task-5/cl436_womd_reader_implementation/s12/records/cl875_a_prep'
python -B "$P/build_candidate.py" reproduce --output "$P/rebuilt_review" --patch "$P/candidate/dev34_vs_dev33.diff"
python -B "$P/local_fixtures.py"
```

Run the fixture command from a clean copy of the delivery with the expected directory structure [C13]. It claims its fixture output directory exclusively. The three pre-run plan revisions, original outputs and superseded changed fixture/checker source are retained. Run 01 flagged an expression and config-digest keyword error. Run 02 flagged credential-root containment. Run 03 ran 12 tests and returned OK. The test set covered D boundaries, exact metadata scope and audit ordering, a failed access write, shared synthetic data, staged-input and release shape checks, import identity, serial no-restart and bounded output checking. It used fixtures and scoped fault injection. [C17][C13][C15][C16][C14][C26]

## Premises and later review owners

| Scope | Evidence standing and owner |
| --- | --- |
| Scientific premise | B closed with zero numerically equal within-window pairs in the three ledgers. W2 and W4 motivate A. The scientific reviewer interprets the registered results and uses this package only as implementation preparation [C06]. [C06][C03] |
| Candidate behavior | The local fixtures and reproduced archive establish the changed local paths. The code reviewer checks the diff and accepts amendment 02 separately. The original independent T1, T2, T3, Report 12 and S1 evidence remains evidence for its own run. [C10][C14][C01] |
| Later A authorization | The AutoBot WOMD reviewer and owner bind exact 241 inputs, output boundaries, new code and user ruling. The 241 operator supplies stage manifests, generated adapter receipt, the pinned native dependency and import audit records, T3, fresh root, capacity and CL417/MTR occupancy, and executes the four serial phases only under that later release [C03][C25]. [C03][C25] |
| Later formal decision | The runtime owner supplies missing native setup identities. The reviewer adjudicates the conservative after-record placement and failed-setup consequence. The owner and reviewer align on the formal external registry and shared access record before any formal release. [C12][C11][C06] |

The package manifest binds the plans, scripts, outputs, amendment, constructor disposition, launch draft and candidate artifacts. [C26]

```claims
C01 | sha | cl871_handoff_autobot_womd_access_review/DISPATCH_A_PREPARATION_CL298.md | 9e6946fb708e3189d5777842160db490826912e67cf3a67858d2a397ad2bee03
C02 | sha | cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md | 6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12
C03 | sha | cl436_womd_reader_implementation/s12/src/SECTION_12_ITEMS_A_TO_F_r6.md | c926c1a0f6394b2c6b5cde5857619f2a7e365f92be1ce87c1a8ce45f96535a8f
C04 | sha | cl436_womd_reader_implementation/s12/stage/dev33.tar | 07f382a5455e6d9dfb0d0a4fa60fc4378c7d222369ccb7917a6163ecd0e78d7e
C05 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_candidate_and_originals/CODE_SHA256SUMS_CL436_dev33.txt | eb1202d990af1455e5449f12dd4f4da0f088e0230bfd516fff5b1ab0e9c782a5
C06 | sha | cl871_handoff_autobot_womd_access_review/RELEASE_B_241_AND_R3_RULINGS.md | 9348c2d9969a5365e8ba3316219cd66d870dd986ce672d51a624446b380a8fce
C07 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34.tar | b7777a7916129f632863bd9d16067c01054069a46f1ded9c67981c009ea7b815
C08 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/reproduction_01/dev34.tar | b7777a7916129f632863bd9d16067c01054069a46f1ded9c67981c009ea7b815
C09 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34.tar.sha256 | 57a9908d588a1d3e2a92eb1c3a52951a9460b8f898f399f8a26be98019ae4ea3
C10 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34_vs_dev33.diff | 3741baad4a44fe675b4ed50a4fbcc8e32bd79a2001b894c468be61225b1cc292
C11 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/READER_AMENDMENT_02_r1_CANDIDATE.md | 13959643e331c29989833d2c738cd053f12ea07b030235ca0580384d615fccc3
C12 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/CONSTRUCTOR_AND_IMPORT_WALK.md | c6f7465525392b2053dd2893de97eb36785c90cdf2e6028bda1a1b1c4f3aeb12
C13 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/A_LOCAL_ACCEPTANCE_PLAN_r3.md | 6d1b0d17109c1cb458394e7847f7e8c074900202a1abca94cb18de66c4b158e0
C14 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/FIXTURE_RUN_03.txt | 04024ee6271d4dca909cabd20f020a330eb68234e5c2d79f794b4c27a52cb3ed
C15 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/FIXTURE_RUN_01.txt | b64b603623d4a714864794eed70281f76e327a4fa33cee72fb968db581265471
C16 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/FIXTURE_RUN_02.txt | b5709818e10125fa6b1b05a5d0746e2c292c5eec37bcf2290b678f1ab664546e
C17 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/build_candidate.py | b9b85e979443cb8fb2946ef43de6d698d512dce2c19216aa17799ea033b12bc5
C18 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/build_a_release.py | 2f4631a0c52a1b12f71783e642d8ae9ed4dedd3337db76437f1a2dcc417f1b52
C19 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/generate_a_inputs.py | 2305e63c5fed617092d573f87e6a6cb73812691bfb4af724dfe0a070527d3151
C20 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/check_a_inputs.py | b46f782cc8a30dc14dc3113113ef4f249021f1c502744b97e6e6df38197266eb
C21 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/check_a_staging.py | 8e077122b39c753c0a3981b4b9d3bdc72bae53452b46721e5ffa800744098e59
C22 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/check_a_outputs.py | 495fad6f233654294e17a5c7d4910277c8f1fc4157cfc407d89c26c124e79f96
C23 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/import_walk.py | 3ea30f94a9c5fec34c60a18fb173d5597af83a884f4ea0aefecb5a57f573384f
C24 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/serial_a_policy.py | 07cea957a51e61a68858e187d5ca9de4df654618fc30e37b60b31bf073854436
C25 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/A_SERIAL_LAUNCH_DRAFT.md | fea68502e4cad8dcd9f50725ae916edd759b1a7b4a6b40fb347928da8c0c42c4
C26 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/PACKAGE_SHA256SUMS.txt | 227e27279b7bdbfd27d32bbd51f3c0b7afda4ad8caf94a7cca039a2640c4ae3e
```

