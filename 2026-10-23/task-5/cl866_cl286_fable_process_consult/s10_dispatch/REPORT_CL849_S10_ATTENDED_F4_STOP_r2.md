# CL849 S10 attended continuation: six cases supported, main witness stopped [C04][C05]
Tier 2 - this report accounts for an attended synthetic continuation; preserve accepted evidence and obtain a scoped disposition before any further execution.
Action: none
Written: 2026-12-02 01:51
Revision: Citation-only r2; supersedes the first report for document delivery. Original report and REFUSE receipt retained. [N01]
Release: research-core, cl635 discipline v4, reviewer-tools v5, as specified in the received S10 dispatch.[C01]

## 1. Disposition

F4a, F4b, F4c, F4d, F4e and F4old have retained evidence supporting their prescribed case outcomes.[C04] F4main returned 1 before obtaining its main/child positive witness.[C05] The entry returned 1 and the supplied wrapper stopped, with its original error retained.[C04][C06] Complete F4 acceptance remains **INCOMPLETE**; the authentication witness is **UNKNOWN**, not a demonstrated production authentication defect.[C04][C05][N01]

This report supersedes the current-state conclusion of REPORT_S10_EXECUTION_TOOL_STOP.md after the user's explicit retry authorization; that historical stop report and the first automatic denial remain unchanged.[C07][N01] No retry, alternate route, entry repair, changed criterion or renewed window followed the actual F4main failure.[C07][N01] This delivery grants no formal-data access, installation or release.[N01]

## 2. Authorization, sending and time

The original forwarded S10 digest and adjacent PASS receipt passed step zero, together with the original state and source bindings: 94 comparisons.[C01][C02] The first automatic review refused before process creation.[C07] The user then explicitly authorized one retry of the same wrapper, including the dispatched synthetic server continuation, under the unchanged deadline.[C07] The fresh retry precheck passed 23 comparisons, including actual time, source identities and absent destinations.[C03]

The second tool request created foreground session 44304, which was attended until its terminal exit 1.[C07] Thus the records show two tool requests and one operational wrapper start.[C07] Activation returned 0 and created AUTHORIZATION_S10_ACTIVE.json at the bound identity; entry execution returned 1.[C04][C08] The exact wrapper, pending authority, original approval and entry identities are bound by the original dispatch and preserved prechecks.[C01][C02][C03]

The first device command began at 2026-12-02T00:45:24.646006+08:00; current readback ended at 00:45:33.196879+08:00, both returning 0.[C09] F4main was invoked at 01:39:13.805362+08:00 and returned at 01:39:14.452572+08:00.[C09] These actual command times are before the original 04:42:11 Taipei cutoff, which was not extended.[C01][C09][N01] Command timestamps are local recorded times, not a new synchronization measurement.[N01]

Raw command records are in cl286_noise_controls_execution/c849/s9_ack_contract_01/future_ssh_records; wrapper records are in this directory's execution_records.[C04] The device query and current readback preceded the case sequence.[C04][C09] F4a adopted its preserved first generation and continued with generation two; the first generation was not replayed.[C04][C10]

## 3. Case-by-case evidence

The table reports saved per-generation witnesses, role order, terminal dispositions and inherited controls, independently of the aggregate marker.[C04]

| Case | Prescribed generation sequence actually observed | Case disposition |
|---|---|---|
| F4a | Historical generation 1: capacity_refused, 2 roles. New generation 2: completed, 15 roles. | PASS; forward continuation and final publication supported.[C04] |
| F4b | Generation 1: capacity_refused, 2 roles. Generation 2: completed, 15 roles. | PASS.[C04] |
| F4c | Generations 1/2: capacity_refused with 2/5 roles. Generation 3: completed, 15 roles. | PASS.[C04] |
| F4d | Generation 1: failed at the planned interruption, 5 roles. Generation 2: completed, 15 roles. | PASS, including retained partial-product archive evidence.[C04] |
| F4e | Generations 1/2: capacity_refused, 2 roles each. Generation 3: completed, 15 roles. | PASS.[C04] |
| F4old | Generation 1: failed, 2 roles. Subsequent continuation was refused with the original completed/failed-run rejection. | PASS for the intended rejection; compared original and after-denial evidence.[C04] |
| F4main | Driver returned 1; positive main/child witness absent. | STOP; no completed authentication witness or associated negative-control evidence.[C04][C05] |

For F4a–F4e, the audit matched each saved final comparison to its raw marked output: 15 roles, six crosses, the prescribed role sequence, real_HDF5_opens=0, and matching report digests.[C04] Each case has one bound final publication in its continuation-session evidence and one appended report marker.[C04] Applicable saved single-field controls matched their expected outcomes; the inherited F4a generation-one contract remained credited from S9.[C04][C10] These observations concern the synthetic fixtures, not a full-scale N rerun or scientific result.[N01]

At each recorded generation's terminal witness, the owned PID, process group and starter flags were false.[C04] This is observation-time evidence for the recorded case generations, not a continuous assertion about every server process.[N01] F4main lacks a child-exit witness; its SSH command returned 1 and its local wrapper ended.[C04][C07] A fresh server-wide exit survey was not sent after the stop.[N01]

## 4. First operational failure and its scope

The saved F4main stderr first shows SystemExit: 0 from the help path, then AttributeError because the interactive main module lacks __file__, followed by the driver's assertion that the main/child positive witness is absent.[C05] The failure is in constructing the intended main-module witness; the intended authentication outcome remains unmeasured.[C05][N01]

The bound driver invokes the native script with -i and --help.[C11] The parent helper accesses main.__file__ before preparing its witness directory and starting the spawn child.[C12][C13] Consequently, the observed exception precedes that helper's child-start statement; this is a source-order inference tied to the saved traceback, not a separate live process query.[C05][C12][C13][N01] The current evidence does not establish why this Python interactive session lacks that attribute, or whether a revised witness would succeed.[N01]

No source was patched and no F4main command was resent.[C07][N01] A future disposition can target this witness construction while retaining the six supported case outcomes; this report neither selects a repair nor authorizes a rerun.[N01]

## 5. Preservation and local audit qualifications

The post-run audit compared the five complete pre-run inventories and the named candidate members.[C02][C04] S7, S8 and the older c849F4a tree are unchanged; S9 changes are new execution records.[C04] The 41 candidate members still match their pre-run digests.[C09] The active c849F4aS8 journal and report retain their exact prior prefixes, with new continuation-session evidence and append records.[C04][C09]

The first inventory classifier did not recognize 13 new task/access_log_pending records and labelled them outside its intended-write categories.[C04] Its output is preserved without revision.[N01] A separately saved local evidence-summary script read these records and matched their original prefixes, entry digests, entry bytes and number/file names against the authorized synthetic journal: all 13 linked.[C09][C14] The controller's journal append writes such pending records before appending the journal bytes.[C15] These files are inside the active desktop write scope granted by S10; they are disclosed as a classifier coverage omission, rather than silently omitted from the difference list.[C01][C09][N01]

The post-run inspection script and plan were saved and their digests recorded before execution; its output has not been replaced.[C04][C16][C17] The summary script supplements that output without changing the operational predicates or rerunning any case.[C09][C14][N01] Local preservation evidence does not prove remote immutability after the last retained witness.[N01]

## 6. Plan, premise inventory and tool scope

PLAN_EXECUTOR_S10.md carries the existing property/check/origin/negative-case rows into this run and credits the prior S9 offline acceptance without repeating it.[C10] The receipt chain, actual authorization, readback, witnesses, saved controls, final comparisons, publications and original failures are the premises supporting sections 1–5.[C01][C04][C07][C09]

The final_02 scan covers the main session and the three existing agent streams: 204 direct calls, 187 after the prior cutoff.[C07] Its index preserves exact raw lines for original forwarding, first denial, explicit retry authorization, actual invocation/session creation, terminal exit and failure readback.[C07][C18] Directly typed SSH count is not the number of nested connections made by the bound controller.[C07] The individual command evidence remains under the original execution-record paths.[C04]

The scan cutoff precedes the returned post-run audit, local summary and this report/gate.[C07] After that cutoff, work consisted of reading saved evidence and bound local sources, the post-run and summary scripts, writing this report and its local document gate.[N01] Two local source-location reads used nonexistent paths: amendment04_revision12_candidate/cl286_local_controller.py and c849/s7_f4_01/PLAN.md. Their original errors remain in the main rollout; neither caused a remote action or a change to acceptance.[N01] The controller path was then recovered from the already saved STEP0 candidate list.[C02][N01] A wait on an expired orchestration cell returned cell-not-found; the existing foreground session was subsequently polled by its session ID, without restarting it.[C07][N01]

Closed by role: governing S10/S9 authority and plans; activation/entry identities; current-readback and generation witnesses; retained comparison/publication evidence; preserved source/tree checks; main-witness producer/checker sources; and main/agent tool-call provenance.[C01][C02][C04][C07][C09][C10][N01] Expected but absent: completed main positive/child witness and whole-chain aggregate result.[C04][C09] Protected production journals, real data contents and the private consultation prior remain outside this task's reading scope.[C01][N01] No conclusion of full F4 acceptance, production readiness or formal-data authorization is drawn.[N01]

```claims
C01 | sha | T5\cl866_cl286_fable_process_consult\s10_dispatch\SUPPLEMENT_CL849_S10_ATTENDED_F4_CONTINUATION.md | a5b713ebcd49037faf7c7ac9d9604021407546e8bcdeb8c3c92ccec7bd7ec53c
C02 | sha | T5\cl866_cl286_fable_process_consult\s10_dispatch\local_records\STEP0.json | d9ebfd1244d1ceb922db46714ae37c113b2e91ebc0d6a8b43032bdf6c669394e
C03 | sha | T5\cl866_cl286_fable_process_consult\s10_dispatch\local_records\RETRY_PRECHECK.json | 64a020ab590513f790a8f1d58cf422a08699821f9095bff34b40df8364017d40
C04 | sha | T5\cl866_cl286_fable_process_consult\s10_dispatch\local_records\POSTRUN_EVIDENCE.json | 21eb7bc273272f9d31dbf17741ccc9360d4c571080f197c1f9087b6ce5efa07b
C05 | sha | T5\cl286_noise_controls_execution\c849\s9_ack_contract_01\future_ssh_records\F4main.stderr.txt | bb9b5ba4873024330ab69d27b98898637baac1b5cfd40a71327a423a3c36ef5f
C06 | sha | T5\cl866_cl286_fable_process_consult\s10_dispatch\execution_records\ENTRY.stderr.txt | df8a1834db6a619f8a99e958298104fd28a1e022581c5298f5f64679845e1ef9
C07 | sha | T5\cl866_cl286_fable_process_consult\s10_dispatch\local_records\final_02\REVIEW.md | 2f0382dcab2aa7256b4e69c00d291fc1a6285dbc9ef7683cf4936afaa29a1153
C08 | sha | T5\cl866_cl286_fable_process_consult\s10_dispatch\AUTHORIZATION_S10_ACTIVE.json | 0e6f8b633896fb87246e3a20062a6b1819b25e23a308e9639f56a7fde481a478
C09 | sha | T5\cl866_cl286_fable_process_consult\s10_dispatch\local_records\S10_EVIDENCE_SUMMARY.json | 8af41c8756ce7615fddabad3f2568ab444f3093363efbbb2adbec67bdc7c05f8
C10 | sha | T5\cl866_cl286_fable_process_consult\s10_dispatch\PLAN_EXECUTOR_S10.md | 3a07efe9d6c2ec561f5ec7d46d98b75317f676fd914d3ff8c52dc01321719fc0
C11 | line | T5\cl286_noise_controls_execution\c849\s7_f4_01\payload\f4_main_driver.py | 35 | contains "p=subprocess.run"
C12 | line | T5\cl286_noise_controls_execution\c849\s7_f4_01\payload\f4_main_auth.py | 73 | contains "assert Path(main.__file__).resolve()"
C13 | line | T5\cl286_noise_controls_execution\c849\s7_f4_01\payload\f4_main_auth.py | 83 | contains "p=ctx.Process"
C14 | sha | T5\cl866_cl286_fable_process_consult\s10_dispatch\local_records\summarize_s10.py | 8d2433889387436abe4911ab82b38def780637361cc3de2834ae89d016078462
C15 | line | T5\cl286_noise_controls_execution\amendment04_revision12_candidate\amendment04\cl286_controller.py | 116 | contains "durable_local_record(pending_directory(path)"
C16 | sha | T5\cl866_cl286_fable_process_consult\s10_dispatch\local_records\postrun_evidence.py | 206565362cf797bb71ef76a67d403e2606b3f6590492e508e12e7ec4752fac98
C17 | sha | T5\cl866_cl286_fable_process_consult\s10_dispatch\local_records\POSTRUN_EVIDENCE_PLAN.md | 7bb19f2c6f5bda19c12b7e4d3a4fa4ddf4da7e047cf1d1bb13041b4f4d6a7d5d
C18 | sha | T5\cl866_cl286_fable_process_consult\s10_dispatch\local_records\final_02\EXTRACT_INDEX.json | 93fbb4650a57d46574aab82af7b34604ae941df381b4ffe1eddaef5d41a9a802
N01 | nocode | Executor provenance, explicit scope limits, observation-time qualifications and pending disposition; no new execution instruction or unobserved production claim
```
