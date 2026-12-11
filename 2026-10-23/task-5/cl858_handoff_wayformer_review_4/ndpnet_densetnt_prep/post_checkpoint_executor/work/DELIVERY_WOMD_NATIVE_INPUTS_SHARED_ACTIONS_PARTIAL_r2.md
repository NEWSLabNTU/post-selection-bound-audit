# WOMD native inputs and shared actions — partial delivery and A6 stop

Tier 1 - The model interfaces are exercised, but accepting source-side coverage as 118 coverage would invalidate the input handback. Recover by transferring the preserved archive and running the prepared full readback.
Action: none

## Decision and step 0

**A remains incomplete. B's shared-action-to-native-model-to-writer interface has passed the requested four-action CPU exercise for both models, using distinctly identified rehearsal weights.** The final upload to 118 ended with `Connection reset by 10.2.15.118 port 22` and exit 255. No full 118 readback is claimed. This is a new A6 stop; the original dispatch and both continuation dispositions remain the governing scope [C01][C02][C06][C10][C21][C23].

The received dispatch and continuation digests matched their PASS receipts. The earlier local traversal and shared-volume inventory incident were disposed of by the owner-forwarded rulings. No new scientific contradiction was found in the public index or the successful source builds. The present blocker is the failed final upload [C01][C02][C06][C25][N01].

## 1. Input product and the uncompleted A requirement

The four registered public index files were opened on 241. The exact retained sequence has 5,858 windows, from 5,867 indexed minus nine registered exclusions. The build retained the physical SDC at raw20 and the complete history-eligible ordered pool, reconstructing CL250 order by concatenating context and outside before the K=31 cut. It retained 3,247 windows with outside candidates and 2,611 without; the outside lists total 96,660 IDs. No raw80 endpoint filter was applied [C03][C04][C25][C27][C28][C29][C30].

The source is the 20 named CL250 validation shards under `/mnt/evo/thsxw/womd_eval/raw/validation` on 241. Native Scenario payloads preserve original track IDs/type, raw0–20 state/validity, SDC/pose, native static map/topology and signal history through raw20. Future state, signal and timestamp rows are dropped immediately after deserialization; prediction annotations are removed. The same descriptor set used by the training bridge is bound below [C03][C04][C19][C25][C31].

The initial build produced 5,858 payloads. After diagnosing slow low-priority reads from the 241 mechanical `/home` volume, a second build streamed the same projection from the NVMe raw source. It compared **all 5,858 native payload hashes** to the first build, with identical results. Both builds have separately appended public access start/end records: 5,867 deserializations apiece, 11,734 in total, zero stored future fields. This is accounted input building, not evaluation scoring [C14][C15][C25][C31].

Products now available:

- 241 initial native projection: `/home/thsxw/ndpnet_densetnt_evalprep_20261203/native_v1` [C25][C31].
- Complete PC archive: `native_history_stream_v1.tar`, 2,661,324,800 bytes, bound by C05. It contains the native payloads, ordered compact action table and summary [C05][C06].
- PC extracted table: `source_delivery/windows.jsonl`; summary: `source_delivery/summary.json`. Native compressed payload bytes total 2,653,450,001 [C03][C04].
- Failed-upload destination on 118: `/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/buffered_v1/native_v1.tar`. Its completeness is unverified. Earlier partial transfer products are retained in the task-private roots and are not accepted inputs [C06][N01].

The prepared full readback compares the ordered registered key sequence, physical SDC/raw20 pose, payload hashes, complete ordered IDs, native map/track counts, historical signal lengths, absence of future rows and exact population counts. **It has not run.** Consequently there is no accepted 118 per-window proof, and the requested lab-drive complete-copy/readback remains pending [C17][C24][N01].

## 2. Shared action table and native prediction interface

The common representation contains a baseline roster and ordered outside list for each window. It reconstructs S0, compact deletion without refill, compact replacement with the outside actor appended, and move-to-end order controls including the last-slot identity. Across the retained set it yields **3,299,254 actions per model/seed**. The all-action local check covered those reconstructed rosters, zero-neighbour cases and the expected single-ID negative case [C04][C08][C11].

Final interface files are `predict_ledger_r3.py`, `shared_actions.py` and `run_ledger_r3.sh`. The first two are usable with any completed input root through the explicit CLI. The convenience wrapper currently names the planned buffered input path; do not invoke it against the failed-upload destination [C07][C08][C09][C06][N01].

NDPNet loads the Lightning state into build_model, uses the explicit ordered history roster through target_graph(training=False), calls center_prediction, and transforms its six refined center-local paths once using the raw20 SDC pose. DenseTNT loads its trained model state, uses vector_input with training labels disabled, do_train=False, do_eval=True, model.eval(), and one window/action per forward. Its native decoder's world coordinates are retained. Native mode order and scores are preserved [C07][C22][C23].

Each SQLite prediction row records model, seed, checkpoint hash, window/SDC, anchor, action key, consumed physical ID order, outgoing/incoming actor, Top-1 index, six 60-step xy paths and six scores. Arrays are little-endian float64: xy shape (6,60,2), scores shape (6,). Coordinates are WOMD world xy in metres. The comparison takes xy[:, :30, :]; Top-1 is xy[top_index, :30, :], with zero-based argmax of the native six scores. The compact table joins by (window_id, action) [C07][C23].

The checkpoint hash and torch loader consume the same immutable byte buffer. The formal path requires NDPNet epoch32 with matching seed/member/update identity, or DenseTNT epoch30 with matching seed/order/member/batch/update identity [C07][C22].

## 3. What actually ran for B

Both models used window `637f20cafde22ff8`, physical SDC 2406 and raw20. The four actions were S0, D:1, R:1:0 and O:1; deletion removed 1584, replacement appended 1691, and reorder appended the removed 1584. The ordered IDs were checked at the native encoder boundary and preserved in the SQL join. Each model wrote and read back four records. The final r3 outputs are identical to r2 in trajectories, scores and physical identities [C10][C23][C32].

Rehearsal checkpoints, not formal terminal weights:

- NDPNet: `/home/thsxw/ndpnet_womd_prep_20261202/one_center_checkpoint/20261006/epoch32.ckpt` [C23].
- DenseTNT: `/home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007/rehearsal_20261006/last.pt` [C23].

Final remote rehearsal products are under `/home/thsxw/ndpnet_densetnt_evalprep_20261203/rehearsal_MODEL_r3`, containing predictions.sqlite, receipt.json and rehearsal.json. The receipt identifies both checkpoint hashes and both final SQLite hashes. PC r2 trajectory/SQLite readback is under `rehearsal/MODEL`; the r3 equality evidence and final identities are in `records/rehearse_sample_118_r3.txt` [C10][C23][C32].

The observed formal NDPNet epoch32 paths for both seeds were absent. DenseTNT seed 20261006 had a rolling last.pt at epoch 6; its seed 20261007 path was absent at the recorded inspection. Terminal-checkpoint inference remains pending for both models. Each seed can proceed independently once its final checkpoint, completed input root and suitable capacity are available; the live serial training queues retain their devices [C12][C13][N01].

## 4. Minimal later prediction commands and storage

118 working directory: `/home/thsxw/ndpnet_densetnt_evalprep_20261203`. Runtime: `/home/thsxw/cl820/cl823/venv/bin/python`. Use the task-private runtime/cache environment shown in run_ledger_r3.sh. The following commands are for a later formal ledger run, after A and terminal-checkpoint readiness; they were not executed here. B names the completed, independently read-back input root; O is the project lab-drive output root [C07][C09][N01].

```bash
R=/home/thsxw/ndpnet_densetnt_evalprep_20261203
B=/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1
O=/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203
P=/home/thsxw/cl820/cl823/venv/bin/python
cd "$R"
# Repeat independently with seed=20261007 when that seed is ready.
seed=20261006
"$P" -B predict_ledger_r3.py --model ndpnet --seed "$seed" \
  --checkpoint /home/thsxw/ndpnet_womd_prep_20261202/formal_06_07/$seed/epoch32.ckpt \
  --inputs "$B" --output "$O/ledger_ndpnet_$seed" --device cpu
"$P" -B predict_ledger_r3.py --model densetnt --seed "$seed" \
  --checkpoint /home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007/formal_$seed/last.pt \
  --inputs "$B" --output "$O/ledger_densetnt_$seed" --device cpu
```

A later owner may select cuda after assigning suitable non-training capacity. This preparation reserves no GPU and performs no full formal ledger production [N01].

The actual schema/action-count estimate is 20,171,408,069 logical bytes per model/seed. Each four-row rehearsal SQLite occupies 49,152 bytes; extrapolating its 12,288 bytes/row gives a conservative planning value of 40,541,233,152 bytes per model/seed, or 162,164,932,608 for four ledgers. This is an estimate, not a measured full ledger. The recorded lab-drive free space was 20,584,112,713,728 bytes [C11][C12][C23].

## 5. Engineering record, remaining action and premise coverage

The NDPNet first smoke failed before graph construction because native map protobuf classes had not been installed before feature initialization. r2 moved feature initialization after load_scenario; r3 additionally bound hashing and loading to the same checkpoint bytes. The old scripts, original failure, reasons and diffs are retained. Both final four-action regressions passed [C07][C10][C23][N01].

The direct and buffered mechanical-disk copies were intentionally interrupted through identity-checked PC-owned transport processes; their outputs remain. The source tar diagnostic showed disk wait. Its own I/O priority was adjusted to best-effort 7 with nice19, without changing training processes. The successful rebuild then used NVMe input and streamed the same payloads. The final 118 upload was not retried after its connection reset [C06][C16][C25][N01].

A concrete proposed continuation is `resume_upload_118.py`, bound by C18 and **not executed**. It checks the complete PC archive digest, uploads to a fresh `recovery_v1` project directory, verifies the archive on 118, extracts it and runs the full prepared readback. It requires no new raw-shard deserialization. After successful readback, the complete archive can be placed in the authorized lab-drive project root and the final A/B handback completed. The earlier full_readback and collect scripts remain preparation tooling; their destination constants must match the accepted recovery root before use [C05][C17][C18][N01].

Acceptance properties and revisions are recorded in ACCEPTANCE_PLAN.md, ACCEPTANCE_ADDENDUM.md and ACCEPTANCE_FINAL.md. The last binds the final A reader before any full 118 readback and records the final B regression [C24].

Premise mapping: input population/source identity supports section 1 (C03–C06, C19, C25, C27–C31); adapter/actions and actual forwards support sections 2–3 (C07–C11, C22–C23, C32); checkpoint/storage observations support sections 3–4 (C12–C13); access receipts and retained script/SSH records support section 5 (C14–C16). Governing texts are C01–C02 and C20–C21. Context credited: the bound CL722 input-build accounting precedent. Tooling: existing transports, project packaging scripts and the reviewer commit gate [C01][C02][C16][C20][C21].

The Codex-owned scan covers 88 task-private scripts/receipts at its capture point, with manual disclosure of desktop-only operations. Its single script text match is the scanner's own keyword pattern. It is not a complete desktop-transcript scan. The proposed resume script was written after that scan and is separately bound by C18. Unread/unexecuted: full 118 native readback, formal terminal-weight inference and full ledgers; no evaluation outcome scoring was performed. No inference is made from their absence [C16][C18][N01].

This r2 report supersedes the initial local report draft. The first report gate resolved T5 to its default home-directory path; the invocation now sets the documented T5_ROOT to the actual workspace. The earlier REFUSE receipts are retained. This revision places the negative-case evidence tag inside its assertion sentence; no comparison or expected result was changed [C33][N01].

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\DISPATCH_WOMD_NATIVE_INPUTS_AND_SHARED_ACTIONS_r2.md | 883e0fd2bc42f69150699f81d73669cdca3c9c997b7f0c7277219515e2c71080
C02 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\RULING_118_PROJECT_PATHS_AND_SOURCE_CONTINUATION.md | 49e0a1ebe468c1c04b3b0aacbbbc1f0cd10d700f640a8a2d2c66a3bbb11110ee
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\source_delivery\summary.json | b812adc247a960a40ffea6ff9e15ed4ab6b76b43cc9313f02ed77bea06a5eabb
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\source_delivery\windows.jsonl | 7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90
C05 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\native_history_stream_v1.tar | 83db559aaeb17960ea9e345d8c14c1fd52449a1a7119bb7d71e3578bd71aa794
C06 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\records\transfer_streamed.txt | 71c97bcc5ad67ca5d26e0790e18494409489236898c12c0fc99be0adb9f7da5e
C07 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\predict_ledger_r3.py | a98a65c13b5db52dee015979932796ce5f81c5de4c67354aee9ec22cb5cecdfa
C08 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\shared_actions.py | 36419fc0410243d129e1d4e4256e21ac088d70d78f62f9b28cf83f298ec7ab1a
C09 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\run_ledger_r3.sh | 6d46a69854f16f70ceb4fd56054acfc7c7a0c4de4d76b2a5dc6f364e15040b32
C10 | output | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\records\rehearse_sample_118_r3.txt | regex R3_REGRESSION .*expected=identical observed=identical four_actions=4 | exactly 2
C11 | output | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\records\action_checks.json | regex "actions": 3299254 | exactly 1
C12 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\records\runtime_status_118.txt | 0c62c63f782288997276cf724360a5ed30fdc653e440ca3a08db75bcb823ac69
C13 | output | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\records\rehearsal_readback_pc.txt | regex DENSE_FORMAL_CURRENT.*"epoch": 6 | exactly 1
C14 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\records\access_append.json | 2470c0066d273993a5c2127bdc83f34c170a7f507084424d63cfd8edfa94cc88
C15 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\records\access_append_stream.json | bdb7e1a5a6c19974a32f8bbdb6e3eba82bcb50ed54db8cef4e31aced5ebcf4a3
C16 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\records\premise_scan.json | 3e53859357d278c9754266d0898cd6a7ff627509faa85a06bad4753d7716562a
C17 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\readback_118_r2.py | 55472e68247151635d9a70b752e4e3c4bc423f6066a66a527b25e1ff30661499
C18 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\resume_upload_118.py | 2be1049910263cabb5b31e336f86d97aaa34720e818f51a1e8ffedf0f72050a4
C19 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\scenario_descriptor_set.pb | 3b305b7c8d28dfa5ee60618d7cd48c5c91aeb5c242f633ef50392776c5bf309a
C20 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
C21 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C22 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\predict_ledger_r3.py | 24 | contains "checkpoint_bytes=args.checkpoint.read_bytes()"
C23 | output | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\records\rehearse_sample_118_r3.txt | regex LEDGER_RESULT | exactly 2
C24 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\ACCEPTANCE_FINAL.md | 2ccf157bbb53624cf74e134f894d66e4669cbfb0b66c52ed8c4ae3d31b998f80
C25 | output | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\records\transfer_streamed.txt | regex "rebuild_payload_hash_matches": 5858 | exactly 1
C27 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\indexes\stage0\windows.jsonl | 968ef87069c6d46ab80eb243a2455bc9d039feb2e36bc44fff555be407f15bac
C28 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\indexes\cache\WINDOWS.jsonl | cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f
C29 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\indexes\EXCLUDED_INPUT_WINDOWS.jsonl | ae4127bfed3b81f47ea854a3d04efeae5c83fdc7f4dcc147f2329000dd9b7d7d
C30 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\indexes\INPUT_SUMMARY.json | d8d296a4f9be277f2e770b1f6d69db1a2cf19258087444eb2a5cb78c9fc43471
C31 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\build_stream.py | f04105c92e1f0969778e2111db50e30077b86103360e52d620610f460bb67af3
C32 | output | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\records\rehearsal_readback_pc.txt | regex "action": "R:1:0" | exactly 2
C33 | line | T5\cl801_reviewer_tools_v5\commit_gate.py | 16 | contains "T5_ROOT"
N01 | nocode | Execution-scope account, pending-work disposition, retained incident history and proposed continuation; not an approval to resume the stopped upload.
```
