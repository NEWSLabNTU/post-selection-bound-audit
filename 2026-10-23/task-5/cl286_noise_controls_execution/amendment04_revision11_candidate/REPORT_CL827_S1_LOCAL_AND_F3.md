# CL827 S1 | Revision 11 local regression and F3 disposition
Tier 1 - A false pass would leave recovery after a published access untested on the native host. Preserve the result of each stage. [C18]
Action: none

## Step zero and candidate identity

S1 attributes the first wait to the fixture writing sequence 2 for A1, whose journal sequence is 1. The initial stop and journal remain archived. The correction derives both filenames and the acknowledgement sequence from the native journal. The assertions are unchanged. [C19][C04]
The revision 11 candidate differs from revision 10 in one production insertion and one new test. After a completed worker returns a nonzero exit code, the parent atomically persists that receipt before journal exchange. The stopped branch is unchanged and F2 does not apply. The S1 manifest and complete diff supersede the first-stop inventories for the current test bytes. [C01][C02][C03]

## Local execution

The corrected unit plan and script digests were recorded before the fresh run. All 24 inherited cases met their criteria. [C05][C06][C08]
Across the four revision and exit-code combinations, A1 ran once per case over both generations. For exit 1, revision 10 reached the second journal exchange and rejected the changed payload, whereas revision 11 recovered the original published payload and accepted it. Removing the durable exit evidence triggered the specified rejection. Both zero-exit cases accepted recovery and retained the producer's receipt bytes. [C07][C08]
The fresh matrix started at its first row under the recorded plan. Ten rows matched, including the designated revision 07 distinct-import negative control. Against revisions 08 and 10, each comparison found all 15 reduced payloads byte-identical and the final report identical after the predeclared metadata exemptions. Completed continuation reopened no role. Seven fault scenarios and 45 receipt checks matched. [C09][C10]

## F3 stop before SSH

The F3 plan binds two generations of one run, A1 completing with exit 1, an A2 acknowledgement timeout, native recovery, journal acceptance and final publication. The local controller checked both evidence paths. These are preparation records. The F3 run, its remote terminal records and final publication evidence are absent. [C11][C12][C13][C18]
The original local capacity assertion requires 80,000,000,000 free bytes. The first call raised AssertionError before SSH. Its individual Python exit code and contemporaneous free-byte count were not separately captured. A subsequent native read and a timestamped local read corroborated the shortfall. At the dated local observation the available space was 53,212,446,720 bytes, a deficit of 26,787,553,280 bytes. The remote request count was zero. [C13][C14]
Resume F3 under the original criteria after local capacity meets the threshold and the staged identities and authorization window are current. The completed local checks support candidate review. Native recovery remains open. [C11][C13][C18][C20]

## Scope and evidence

The source map groups premises, context and tooling. The bounded scan covers the HQ and three agent tool-input streams through its recorded UTC cutoff. It is a lexical inventory with explicit limitations. The matrix also captured observed file opens and its scoped tool calls. The synthetic unit negative edited one field in its own fixture. The subsequent closeout tail consists of reading the saved records, hashing them and preparing and checking this local report. [C15][C16][C17][C21][C22]
The referenced unit and matrix directories contain original stdout, stderr and return codes. Earlier stopped artifacts are retained. No real development H5 access, formal release or remote observation is claimed. [C06][C07][C09][C10][C13][C19]

```claims
C01 | sha | cl286_noise_controls_execution/amendment04_revision11_candidate/CANDIDATE_SHA256SUMS_S1.txt | a9a80da3e2694ecd623d12e7eed050a5e5130e1f529041914580a2b6c1ef304e
C02 | sha | cl286_noise_controls_execution/amendment04_revision11_candidate/CANDIDATE_S1.diff | 92f906e2adf97ffe9a6dc9f9b5e3550426ddb1dc1ec85c149d761bf607bd667d
C03 | sha | cl286_noise_controls_execution/amendment04_revision11_candidate/SCOPE_DIFF_S1.txt | 52376366946eea97a9756b9e26132e3a28979df3563ba03a24c302277487a7a0
C04 | sha | cl286_noise_controls_execution/cl827_unit_s1/fixture.diff | a9bd0f80325cd8a849914a5b1c5762af84a6d1c13defd4e005b1bf8d09190901
C05 | sha | cl286_noise_controls_execution/cl827_unit_s1/pre_run_plan.sha256 | b5483fda0cabdcac4359696d55c798fd44826bd3eb0043a17188e9a21753db0b
C06 | sha | cl286_noise_controls_execution/cl827_unit_s1/old_checks.stdout | e07a5476c0472fabe4dd3720c7ae34fd852b11739f576813c417de9cd1dc95f8
C07 | sha | cl286_noise_controls_execution/cl827_unit_s1/new_checks.stdout | e5cded8341f9a1321d9521006b93c8cf0afe5123363c7260ae428e502a340cb6
C08 | sha | cl286_noise_controls_execution/amendment04_revision11_candidate/UNIT_S1_READBACK.jsonl | 1bbe1768c54804c02965aaf899f1d21a9e8dc6bb5eae0b7e555058475c2ec879
C09 | sha | cl286_noise_controls_execution/cl827_matrix_s1/records/PLAN_BEFORE.json | 16d50029150590fe050a952f08e683eaa6e7ec9bda7ee7d60c22bc1f2b76aa17
C10 | sha | cl286_noise_controls_execution/cl827_matrix_s1/records/REGRESSION_SUMMARY.json | ae4f9d026788332153e32747cb7110a2678dff08e2c493ae3bdcc4617aa98406
C11 | sha | cl286_noise_controls_execution/c827/BEFORE_RUN.json | 52b5c0fdfc8d0c81d94fd634fd1d04f859373ce3ee6deee00ad3b3e85a121b3e
C12 | sha | cl286_noise_controls_execution/c827/BOUNDED_PATHS.json | 6002227d5dab65d2cd89d36e0c563f7412095c75104d81313a91c4334afbadfb
C13 | sha | cl286_noise_controls_execution/c827/FIRST_LOCAL_GATE_REFUSAL.json | 8a4181cd8ee81d58115b019ad5e204867af0148ac21225d04bc6d0bd4d4d8fa6
C14 | sha | cl286_noise_controls_execution/c827/LATEST_LOCAL_CAPACITY.json | 649845f0f213d4d6f481e37e3205637ebd5199d59ed4637cee3d2f63e6d33cb6
C15 | sha | cl286_noise_controls_execution/amendment04_revision11_candidate/s1_audit/final/summary.json | 8004ce78532b8bea24f20cc28813ba700552e165f25e548f107789251207124d
C16 | sha | cl286_noise_controls_execution/amendment04_revision11_candidate/s1_audit/SOURCE_MAP.md | cfb90678e78ae1c60bf5b0e037640d243bb7767f33fa67d45b694e2cf2223b73
C17 | sha | cl286_noise_controls_execution/cl827_matrix_s1/records/MATRIX_OBSERVED_OPEN_PATHS.jsonl | bbd1ab2a093e7ae64ca0e26af40b6bfe01be1c892179380180138cb4577c75a9
C18 | sha | cl286_noise_controls_execution/c827/ACCEPTANCE.md | 3f75e9033b49eb8a008930b220fc07db878ddbaa209d08fe3ac555bbcfa206fd
C19 | sha | cl286_noise_controls_execution/amendment04_revision11_candidate/REPORT_CL827_REVISION11_FIRST_STOP.md | a519f5cf91db70d37004319834c76be352f22ddb9bc36f0b5ed89d7cc23bd287
C20 | sha | cl286_noise_controls_execution/c827/APPROVAL.json | 8c464e001d163b2b516ec06b652810073cb2855f6c0dbc55959f2e47edb4d22d
C21 | sha | cl286_noise_controls_execution/cl827_unit_s1/scope.json | d2f6f0ff1e0f02128fb835000e954f3f64b181edd3cc2f065bc07c6e3e9e7792
C22 | sha | cl286_noise_controls_execution/cl827_matrix_s1/records/MATRIX_TOOL_CALLS.json | 71f2d3fd63d6b053703fd7948f8a5c76456ce39c36b08d4eb5d03e79110c17ae
```
