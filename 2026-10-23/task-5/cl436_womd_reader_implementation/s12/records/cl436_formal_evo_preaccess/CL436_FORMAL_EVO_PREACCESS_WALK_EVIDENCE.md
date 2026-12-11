# CL436 formal EVO reserve local preparation

Tier 1 - Local entry preparation and review evidence. The pending deployment checks can be completed before the formal run.

Action: none

The owner ruled that the formal reader's startup check on `/mnt/evo` uses 20,000,000,000 bytes. The forwarded note and its adjacent PASS receipt bind the preparation. Deployment, a formal start and shared-log sequencing remain separate decisions [C01][C02][N01].

## Entry difference

`formal_evo_entry.py` runs outside dev35. From the deployed candidate working directory it verifies the pinned entry and environment source bytes, imports the canonical environment module, checks the archived 70,000,000,000-byte constant, assigns 20,000,000,000 to `EVO_RESERVE` and emits a bounded PID and code-identity line before delegating. It hands the original reader arguments and exit behavior through `runpy.run_module("womdr.entry", run_name="__main__", alter_sys=True)`. The candidate working directory stays at the head of the import search path as with the native module entry. The formal launch envelope supplies `--mode real` and the signed arguments to the original parser [C03][C04][C10][C13].

The rehearsal wrapper also assigned a replacement to `Writer._capacity`, restricted the reader calls to stand-in mode and rehearsal EVO directories, and imposed rehearsal task-write checks. The formal entry has one candidate-module assignment. On the proposed distinct `/home` device, the original environment check applies the configured disk budget plus the 1 GB local reserve and the original writer retains its 1 GB per-write reserve. If the write root shares EVO's device, `reserve_for` would use the shared constant there as well. The approved layout therefore requires actual device separation. The dev35 archive and its two frozen kernels retain their accepted bytes [C03][C05][C06][C08][C09][C10][C11][C12][C20].

## WALK · proposed sequence

The pending launch envelope must bind one approved absolute task root under `/home`, its one fresh reader root, a sibling launch-history directory outside that reader root, a confined `TMPDIR`, and the controller registry, audit, capture and redirection destinations. The following placeholders identify roles for that envelope, with one invocation in a new process per phase [C01][C03][C13][C17][C20][C21].

```sh
cd "$DEPLOYED_DEV35"
"$PY" -B "$FORMAL_EVO_ENTRY" --config "$SIGNED_CFG" --mode real --root "$RUN" \
  --release "$SIGNED_RELEASE" --release-sha "$SIGNED_RELEASE_SHA" \
  --launch-history "$SEED_HISTORY" seed "$REGISTERED_SEED"
"$PY" -B "$FORMAL_EVO_ENTRY" --config "$SIGNED_CFG" --mode real --root "$RUN" \
  --launch-history "$JOINT_HISTORY" joint
```

| Phase | Order and evidence |
| --- | --- |
| Before each child | The controller binds the resolved working directory, Python and ordered import roots, the external entry and digest, exact argv, run identity, history path, capture destinations and known prior registration. It records the child PID and reap receipt independently. The child installs the override before candidate entry and before construction of the writer or the environment check. The override line is bound to that child's PID [C03][C13][C14][C15][C19][C21]. |
| Seed 20261006, then 20261007, then 20261008 | The original entry opens the external history, checks mode, loads config and may create the run subdirectory. The reader checks prior state and seed order, then establishes the environment. After environment success it verifies the release, records the designated annotation regular-file existence intent and result, and records the first state-write attempt. The subsequent label-free and loaded-manifest checks precede provider construction. The provider's `scan` then creates its exclusive durable access record, fsyncs the record and directory, prepares runtime dependencies, and performs the first actual source lookup. The existence check uses metadata for the signed path [C13][C14][C16][C17][C18][C21]. |
| Joint | After the three completed seeds, the controller launches joint once on the same bound root. The original joint entry records external history and establishes the environment before opening completed products. It reduces the stored products using the original joint path. Provider construction and seed access registration belong to the seed path [C13][C15][C17][C21]. |

### Stop accounting

- A seed environment-capacity refusal precedes the release existence audit, first seed-state write and access registration for that child. Match `entry` and bounded `exit` history against independent root, phase, mode, PID and exit evidence, including the controller's prior-registry knowledge, state and access markers. A first-child clean classification requires affirmative evidence that the invocation and the prior registry were empty of occupancy and access. Missing or inconsistent evidence leaves the disposition uncertain. The external history and an empty run subdirectory can exist independently of seed occupancy [C13][C14][C17][C19][C21].
- A later refusal after any earlier seed access preserves the earlier occupancy and outputs and ends the whole sequence. The later seed can be recorded as having refused before its own claim, with the run classified as stopped after access. Joint startup refusal also ends the sequence. Retain its external exit and the bounded `run/STOP.json` when the writer could create it. A failed write or missing record is accounted for from the available independent evidence. No resumed seed, changed root or second joint follows a stop [C14][C15][C19][C21].
- The existing capacity category covers run-device disk budget, EVO availability and available RAM. Record the actual bound reserve, the stage and the resource evidence in the disposition. The 70 GB literal remains in the archived exception detail and the bounded entry presents the stop category. If the evidence does not isolate which capacity predicate failed, report the capacity source as unresolved. Keep this disposition separate from each seed's scientific gate [C10][C13][C14][C15][C21].

## EVIDENCE · verified locally and pending at deployment

| Evidence | Local result | Evidence required at the authorized deployment |
| --- | --- | --- |
| Bytes and member identity | The accepted dev35 archive, the full 99-member manifest and each local member matched byte for byte. The receipt separately lists `cl298/cl298_core.py` and `cl298/cl259_core.py`, and binds the external entry, original environment and original entry digests [C03][C05][C06][C07][C08][C09][C10][C13]. | Reconcile the exact deployed archive and member set, including the two kernels, against those hashes. Verify the actual entry separately outside the candidate, and exclude unmanifested deployed content such as stale bytecode. Bind interpreter, search roots, loaded origins and code-manifest closure. `alter_sys=True` temporarily presents the candidate module as `__main__`. The future real-mode manifest check remains the candidate's [C03][C07][C18]. |
| Effective value per process | The local check imported the accepted environment source and found the one changed module binding. A stubbed delegation verified unchanged CLI arguments and propagation of the entry's exit. A changed environment source was refused before import. The local check does not execute the Linux environment check, writer, seed, provider or joint [C03][C05]. | Bind the digest of the external entry before launch and match its bounded line to controller PID and phase. Record the canonical environment and entry paths, source digests, original 70,000,000,000 and effective 20,000,000,000. Capture the original candidate history and capacity outcome separately from the override line [C03][C10][C13][C17][C19]. |
| Mount and write placement | The candidate confines the runtime root and temporary directory to the configured task root. The earlier design identified separate `/home` and EVO mounts. Current device IDs, output paths, free bytes and the formal budget remain unobserved in this preparation [C10][C12][C20]. | Record canonical paths, mount identity and device number for `/mnt/evo`, the approved `/home` task root, the reader root, `TMPDIR`, launch history, audit and all writable parents [C01][C10][C20]. For new files, bind their existing resolved parent and the final file's device at creation. Check writable descriptors and dependency scratch or cache locations, and exclude redirections or nested mounts into EVO. Bind the read-only input paths from the signed inventory. Capture available and budgeted bytes from the two devices and the 1 GB local reserve before admission. This establishes the placement basis for the task's EVO zero-write requirement [C01][C10][C12][C20]. |
| Stop and access record | Source walk completed for preclaim refusal, existence, durable access and joint stop. The synthetic refusal evidence from rehearsal A retains its own scope [C01][C13][C14][C15][C16][C17][C19][C21]. | Retain the real controller's independently bound before-and-after administrative state, histories and exit receipts under the signed root. Apply the stop accounting above and preserve earlier records. Formal admission and shared access-log coordination are owner decisions [C01][C19][C21][N01]. |

```claims
C01 | sha | cl893_autobot_rehearsal_result_review/NOTE_CL436_FORMAL_EVO_RESERVE_PREACCESS.md | 83b5426010358bc601ea00dabe828bc75f7dc7d29e1147dc51cd760739ecd3bb
C02 | sha | cl893_autobot_rehearsal_result_review/CLAIMS_NOTE_CL436_FORMAL_EVO_RESERVE_PREACCESS.txt | c95e2f489952698e516c21fb5ae99164270b5f0fea8279103f7d6d2ed4d156ef
C03 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_evo_preaccess/formal_evo_entry.py | 604a5dbc74adc67453be7521f88836491fd727a03ac2bc8bfa5718badb8aabee
C04 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_evo_preaccess/FORMAL_ENTRY.diff | 43836c5c7ef848d6305bfe2e0ab32af06812aa68745880bd4437287ca49269db
C05 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_evo_preaccess/LOCAL_EVO_PREACCESS_CHECK.json | 403aec0504db32f5a1a556f5ba28fc07c0d02869092ca4c14352b3409ac81316
C06 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35.tar | c2c407d71645e205cc03079e24e3e48a199d9089a48c16419fca93015d6acd4b
C07 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35.tar.sha256 | 09dfa22b1b0ca5369482bf7ed26f9f335382f9b6b90fb5f07fa2eaa60cb9ddf5
C08 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl298_core.py | a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6
C09 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl259_core.py | 1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68
C10 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/environment.py | de414135c6002e4627a02e76c671f6cda54559acc49f7aac92fedb53cf06a8b1
C11 | sha | cl436_womd_reader_implementation/s12/records/cl889_a_241/attempt02/cl888_rehearsal_capacity.py | 55d227ae9cd0fbd235706b66ff8a8f589e58b35ef104edfff12d6b969cf37a75
C12 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/writers.py | 6a3935a6f2884f3500d3f1f0b91ab1e1b2ac3a15ed96b0f3569cded4b408caba
C13 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/entry.py | aaefbc08459321f54a004c98cda12024cbecc8f9de0dc953e4c174ee2a72e17e
C14 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/seed_main.py | c53e6535ce7602fc125ea339818069db215e3cf4b25d6b6c4c6d158b7fdc231a
C15 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/joint_main.py | e2547ec8907933bf18fec7f066ecb37785a5c6919312cb0f0102242a87973710
C16 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/provider.py | b4e841c76a2fa20f2877af1753481f35ee8bc0fefade4d7c5fdf661c72728dfc
C17 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/launch_history.py | 30a08711fee85deae6f8acd88f2c6c019c0507e87928ebc2e6aa200c3bd94b88
C18 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/release.py | eff5a314389f556c0b5c170df13d9a8495ea97ca6369108fe8335afc6d1c6e27
C19 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep_r3/a_control.py | 1ec245985b8daa5bc77c0a20211080c4cc1b27c53a8fc3077eaf0f76b8ce46f7
C20 | sha | cl436_womd_reader_implementation/s12/src/SECTION_12_ITEMS_A_TO_F_r6.md | c926c1a0f6394b2c6b5cde5857619f2a7e365f92be1ce87c1a8ce45f96535a8f
C21 | sha | cl436_womd_reader_implementation/s12/records/cl879_merged_amendment/SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 3f0745eabdc85201bdd2d833b28a21a1702727a2d9195341272537e0ceca26d1
N01 | nocode | The owner ruling in this conversation confirms the 20 GB threshold. It grants local preparation for this handoff; this report is not a release.
```
