# CL807 seeds 20261007 and 20261008: label-free gates on new seed bindings with a sharded CPU gate, zero-amplitude R/V once the 08 certificate frees the MIG, then a production candidate and an unsigned release

Tier 2 - if this is wrong, seed 07 (then 08) production is admitted on gate receipts bound to the wrong seed, ledger or merge, or the MIG idles for about a day; recovered by: every step writes into new roots on 142, nothing is sealed, frozen or label-read, the seed-06 roots are not written, and production needs the owner's signature on a release that this dispatch prepares unsigned.
Action: run [C01][C65]

Written 2026-12-06 18:51, session 「Wayformer 装批修订审查（6）」 (reviewer), skills release `T5\cl635_skills_release_active`, reviewer tools v6 [C02].
Recipient: the CL462 continuation session that the owner names; it holds the MIG launch line under the handoff [C03][C58]. The owner forwards this dispatch; forwarding signs the two owner decisions in section 6 item 3.

- Inputs: the owner's message of 2026-12-06, recorded word for word in `records\OWNER_MESSAGE_2026-12-06_S07_GATES.txt` [C04]; dispatch r4 [C05]; the seed-06 gate code, gate root and production path [C01][C06][C07]; the seed-07 delivery [C08]; the model bindings file [C09]. Write targets: new roots on 142 named in the access block; this task folder on the PC. Downstream use: the owner signs the 07 release, later the 08 release. Possible spend: about 31 CPU process-hours per seed at seed 06's single-process pace, spread over up to eight processes; MIG time per seed for R/V, rehearsal and access of about 4 h at seed 06's times [C15][C16]; no label, truth or sealed read.

## 0 Owner rulings this dispatch carries

1. The 07 formal ledger (COMPLETE, INDEX e1ff1f45…, settled/include by the owner) counts as "accepted by the reviewer" under r4 section 2.3; 08 is treated the same once its disposition is done [C04][C10].
2. The cross-seed coordination check (window sets, action identities, S0 input digests of all three seeds) stays where r4 put it: after all three ledgers, before sealing [C04][C11].
3. Same computation on a new seed-07 binding; the full CPU gate starts now; zero-amplitude R/V follows once the 08 certificate parent has exited and the MIG is free; then a 07 production candidate and an unsigned release go to the owner [C04].
4. The 08 CPU gate starts as soon as 08's disposition is done and does not wait for 07 production [C04].
5. r4 section 2.3: a seed that starts positive production before all three formal ledgers exist records that change of order in its release [C12]. This applies to 07: at the 16:27:32 reading the 08 certificate had 1,457 of 2,915 pairs [C59][C13].

## 1 Order of work

Seed 07, now:
1. Step 0 and step 1 (section 7).
2. Build the seed-07 gate root `/tmp3/thsxw_wf/cl807/s07_gates_r1`: WAVE, code bundle and the seed-bound entry revision with shard and merge operations (sections 2 and 3). Write the acceptance plan (section 8) and record its digest before its first run.
3. The rehearsal-scope equivalence test of the sharded path (property S4) in `/tmp3/thsxw_wf/cl807/s07_shard_test_r1`. If it fails, run the seed-07 CPU gate in one process with the seed-bound revision, under seed 06's launcher settings [C14], and report the failure.
4. The full CPU gate in shards (section 4), the merge, then the comparison with seed 06's receipts (property S5).
5. Once the MIG is free (section 5): the chain zero, rehearsal, access, as seed 06 ran it [C47][C15][C16].
6. The 07 production candidate and the unsigned release (section 6), staged in `/tmp3/thsxw_wf/cl807/s07_production_prep_r1`. Stop there and deliver.

Seed 08, after its disposition: steps 1 to 4 at once on CPU, in `s08_gates_r1` and `s08_shard_test_r1`, while 07's GPU work or production runs; step 5 after 07's production has left the MIG (handoff GPU order [C03][C17]); step 6 in `s08_production_prep_r1`. Its bindings are in section 2.

## 2 Seed bindings

Each seed gets its own WAVE.json in its own gate root, with the fields of seed 06's WAVE (46b3ad57… [C18]) and these values:

| Field | Seed 07 | Seed 08 |
|---|---|---|
| seed | 20261007 | 20261008 |
| checkpoint | path and digest from `PRODUCTION_BINDINGS_CL788.json` d23bf877…, which lists 20261007 [C09][C19] | not in that file, which marks 20261008 as pending [C20]: a bindings file under a new name that adds 08's final checkpoint from its delivery; seed 07 keeps d23bf877… |
| formal | `/tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261007/formal`, INDEX digest e1ff1f45…, whose full value the script takes from the `formal_index` entry of `S07_DELIVERY_20261206.json` [C08]; `Ledger` verifies `INDEX.json` against this digest [C21] | from 08's delivery after its disposition |
| cache | seed 06's (7f5ba0c4…) [C18]; the 07 header must carry it (section 7) | same |
| rates_path | seed 06's table (b77fc966…); its producer binds the history cache index and the frozen noise code, not a ledger or a checkpoint [C22][C66] | same |
| b10_orders | seed 06's bytes (f2450491…) [C18] if its producer reads nothing seed-specific; show this from the producer, or else regenerate it with the same producer for this seed and report | same rule |
| windows (rehearsal scope) | the five rehearsal windows of seed 06's WAVE [C18] | same |
| dispatch | r4 and supplement 01, as seed 06 binds them [C23], plus this dispatch by its filled digest | same |

Window ordinals come from the history cache, not from the ledger (`run_cl807_r2.py:92` [C24]; `cl807_forward.py:46` [C25]); so all three seeds draw the same noise for the same window.

## 3 Code: a seed-bound revision with shard and merge operations

A new file beside `run_cl807_r2.py` (41dddca1… [C01]), not an edit of it. Allowed differences from it:
- the seed constant (`run_cl807_r2.py:26` [C26]) and the refusal at line 84 that admits the 20261006 rehearsal alone [C27]; the revision accepts its own seed's WAVE and refuses any other seed;
- the dispatch binding (`run_cl807_r2.py:29` [C28]): r4 stays bound and this dispatch is added;
- for 08, the bindings digest (`run_cl807_r2.py:27` [C29]) becomes the new bindings file's digest;
- two operations, `cpu-shard` and `cpu-merge`, under the properties below.
All other statements stay AST-identical to 41dddca1… [N01]; the diff goes in the delivery.

**Why sharding is worth doing (my decision).** The per-window loop of `cpu()` uses the window, its cache ordinal, its formal-ledger row and the rate table (`run_cl807_r2.py:146` [C30]). Noise vectors are drawn from the method, amplitude index and ordinal (`cl807_forward.py:106` [C31]). The counters are sums (`run_cl807_r2.py:141` [C32]). Receipts hold no timing (`run_cl807_r2.py:119` [C33]) and are written as sorted-key JSON (`storage.py:24` [C34]). So a merge of per-window records can give the same receipt bytes as one process. Seed 06's production scope took 111,342.31 s in one process [C35], 38.2 s a window; eight processes would need about 3.9 h at that pace. Production-scope R/V reads the production-scope CPU receipts (`run_cl807_r2.py:202` [C36]), and the production entry admits the receipts of both scopes (`run_cl807_production_nas_r4.py:119-120` [C37]); in one process, the MIG would wait about a day after the 08 certificate frees it. Rejected alternative: one process, as seed 06 ran. It costs about a day of MIG time on the 07, 08 and WOMD path, and it has no resume; seed 06's first attempt lost 1,112 windows of work at a guard stop [C38].

Properties. The executor writes the checks; each has one case that must pass and one single-field violation that must fail [N02].
- **S1 coverage.** Each window of a scope enters one per-window record; the merge refuses a missing, extra or repeated window id. Must fail: one record deleted, or one record duplicated [N02].
- **S2 same per-window computation.** The shard operation runs the statements of `run_cl807_r2.py:145-165` for each window it is assigned [C30], with the ordinal from the full-cache map [C24]. The once-per-process steps at lines 133-138 (`check_mapping` and the three steps after it) run in the merge [C39]. Must fail: an ordinal taken from the position inside a shard [N02].
- **S3 the merge keeps every key.** The merged evidence keeps each key the single process keeps, zero counts included: `Counter.update` keeps them, `Counter.__add__` drops counts that are not positive [N01]. Must fail: a fixture window with a zero-valued key, merged with `+` [N02].
- **S4 rehearsal-scope byte identity, before the full run.** For the five rehearsal windows, the nine receipts from at least two shards plus the merge are byte-identical to the nine receipts of the unchanged loop run in one process on the same inputs, in separate test roots because the receipt writer refuses an existing file (`storage.py:40` [C40]). Must fail: one window left out of one shard [N02].
- **S5 full-scope reference, after the merge.** In each of the 18 merged seed-07 receipts, the `evidence` object equals the `evidence` of the same-named seed-06 receipt in `r4_scopefix_a03/records`, which seed 06's production entry admitted from that root [C07][C41] and which seed 06 produced in one process. `window_set_sha256` is the same, and `binding` differs in the seed, checkpoint, formal and code-manifest digests alone. Reason: the evidence counts depend on inputs and noise draws, which are seed-independent, and on the number of actions per window, which the cross-seed identity check holds equal [C11]. A difference stops the work before R/V; report it with its cause and rewrite nothing [N01].
- **S6 resume.** Each per-window record is committed atomically; a stopped shard restarts, skips its committed windows and redoes the window that was in flight. Must fail: a truncated last record accepted as committed [N02].
- The merge writes `cpu_training_measured.json` (`run_cl807_r2.py:176` [C42]) from the shards' guard samples.

## 4 CPU gate resources (both seeds)

- Each shard process runs as seed 06's launcher ran the CPU gate: `CUDA_VISIBLE_DEVICES` empty [C61], one thread for each BLAS library [C62], `nice -n 15` and `ionice -c 3` [C14], and at least 1 TB free on `/tmp3` before the start [C60].
- Shard count: eight. 142 has 80 cores [C43]; eight single-threaded processes use a tenth of them. Memory: start shard 1, read its resident memory after its first committed window and read `MemAvailable`; start the other seven if eight times that resident memory is below half of `MemAvailable`, otherwise start as many as that bound allows and report. Basis for "half": it leaves the other half of free memory to MTR, phase B and the other users of 142; I found no seed-06 memory reading to derive a tighter figure from [N03].
- The CPU-gate guard reads Wayformer training run `formal-s20261008-v1` in `daemon_state.json` and returns empty samples once that run is finished at 150 epochs (`cl807_gpu_admission.py:47` [C44]; `gpu_rehearsal_r4.py:19` [C63]); confirm that state at step 1.
- **MTR nuPlan seed 20261006 on GPU1.** Baseline B0: the latest complete hour before the first shard starts, measured as phase A acceptance S1 defines it (median step interval including the supply wait, with intervals that cross an epoch left out) [C45]. Write B0, its server-clock hour and the six complete hours before it into the CPU launch receipt. At each status reading, record the latest complete hour's median and its ratio to B0. While shards run, an excess over 10% is recorded and does not reduce or stop the shards (owner decision, section 6 item 3a). Phase B on 142 yields first under its own rule against the same B0; a supplement 02 to S3 that the reviewer writes after this dispatch carries that rule [N03].
- Seed 08's CPU gate, if it starts while phase B runs: the same rule.

## 5 GPU segments (both seeds)

- R/V, the positive rehearsal and B10/RANK run as seed 06's chain ran them, phases zero, rehearsal and access in that order (`start_cl807_scopefix_chain_142.sh:64` [C47]), with the seed-bound revision and `CUDA_VISIBLE_DEVICES` set to the registered MIG instance (`gpu_rehearsal_r4.py:16` [C48]).
- Start condition: `bound_certificates()` finds no live certificate launch, parallel or serial, of seeds 06, 07 or 08 (`cl807_gpu_admission.py:35` [C49]), and `nvidia-smi` shows no process of another job on the MIG [N01]. The 08 four-window serial audit, compare and access_check follow the certificate pairs on the MIG (S2 final [C50]); "MIG free" means after them.
- Seed 06's times: R/V about 3 h 2 min [C15]; rehearsal and access finished by the 21:45:50 reading of the same evening [C16]. These are seed 06's figures, not a forecast for seed 07.
- MTR: recorded as in section 4. Seed 08's GPU segment starts after seed 07's production has left the MIG [C17].

## 6 Production candidate and unsigned release

1. **Candidate.** A seed-07 revision of the path that finished seed 06: `run_cl807_production_nas_r4.py` (a0df1c7c… [C06]) with the MIG memory admission and continuation that seed 06 needed to finish [C51][C64]. Allowed differences: the seed check (line 15 [C52]) and the `record_only` check (line 19 [C67]); the source root (line 11 [C07]) pointing at the seed-07 gate root; the training-control binding, bound to the MTR run current at release time, or none if MTR has ended (say which). The share worker stays AST-identical to seed 06's [N01]. Reuse seed 06's NAS input binding if its module and binding carry nothing seed-specific, and show that.
2. **Release.** Seed 06's approved release schema and its 20 shares (cb90f818… [C54]), with seed 20261007, destination `/tmp3/thsxw_wf/cl807/production_s20261007_r1`, a status other than `approved`, and the approval record left for the owner. It states: the owner's ledger ruling (section 0 item 1); the r4 section 2.3 order change (section 0 item 5); the cross-seed check before sealing.
3. **Owner decisions signed by forwarding this dispatch.**
   a. An MTR excess over 10% is recorded and does not stop or reduce the 07 and 08 gates (section 4), on the pattern of the owner's ruling for seed 06's production [C55]. Reason: MTR's hourly medians spread 1.20 times with neither CL807 nor phase B running (0.827 to 0.994 s at #2176 [C56]), so a 10% stop on one hour cannot tell CL807's load from MTR's own variation, and cutting shards on it would bring the 31 h back. Alternative: one fewer shard per breach hour, down to one process.
   b. The release proposes `mtr_excess_action` = `record_only` for 07 production, as for seed 06 [C67]; the owner decides by signing the release.

## 7 Step 0 and step 1

Step 0: for each reason given above, name any file or observed state that contradicts it; stop on a contradiction backed by a file or raw output [N01].

Step 1, readings on 142 without writes, reported together before any write:
- the 07 formal `HEADER.json` fields that the gate's constructor compares: checkpoint digest, epoch 150, store `full`, batch 128, `code_sha256` equal to the bundle's `wfledger` digest, and the cache digest 7f5ba0c4… (`run_cl807_r2.py:101` [C57]); a difference is a stop item;
- `daemon_state.json` for run `formal-s20261008-v1`: state and completed epochs [C44];
- the 08 certificate state (parent, serial launch, pairs) and the processes on the MIG;
- MTR timing for B0 and the six hours before it; `/tmp3` free space; `MemAvailable`; load average;
- whether a seed-07 CL807 root already exists, and whose (one launch owner at a time [C58]).

## 8 Acceptance plan and delivery

The plan has one row per property S1 to S6, plus the rows of r4 sections 2.1 and 2.3 that the seed-bound revision touches; each row gives the check script with its digest, the value it checks for and where that value comes from, a passing case and a single-field failing case; record its digest before its first run [N01][N02].

Deliver for seed 07: the step 1 readings; the diff of the seed-bound revision; the plan and its digest; the S4 output; the shard launch receipt with B0; each shard's exit; the merge and the S5 output; the R/V, rehearsal and access receipts; the candidate diff; the unsigned release and its digest; MTR readings; actual times. Seed 08 gets its own report later.

## 9 Stop items

- A step 1 field in section 7 differs.
- S4 fails: run in one process (section 1 step 3) and report. S5 fails: stop before R/V.
- A gate receipt whose status is not `pass`.
- A process of another job on the MIG at the R/V start.
- Free space on `/tmp3` below 1 TB [C60].
- Work this dispatch does not cover that would need a write outside the access block.

Not opened: labels, truth, sealed payloads, the CL807 window `.json` and `.npz` prediction files of any seed, MTR checkpoints [N01].

```access
READ   | pc  | T5\cl807_wayformer_noise_production
WRITE  | pc  | T5\cl807_wayformer_noise_production\*
READ   | pc  | T5\cl788_wayformer_ledger_stage_b
READ   | pc  | T5\cl471_wayformer_training\cl787_stage_a
READ   | pc  | T5\cl286_noise_controls_execution\stageB\code
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\cl471_wayformer_training\remote\ssh142.py
WRITE  | pc  | T5\cl471_wayformer_training\remote\ssh142_log\*
READ   | 142 | /tmp3/thsxw_wf/cl807
READ   | 142 | /tmp3/thsxw_wf/cl788/full02_20261130_r6
READ   | 142 | /tmp3/thsxw_wf/cl788/full01_20261130_s05/full/receive
READ   | 142 | /tmp3/thsxw_wf/formal_v3_2/daemon_state.json
READ   | 142 | /tmp3/thsxw_wf/train/formal-s20261007-v1/checkpoints/epoch=150-b0f892601a67d454b.ckpt
READ   | 142 | /tmp3/thsxw_wf/train/formal-s20261008-v1/checkpoints
READ   | 142 | /home/thsxw/labdrive_home/wayformer_cl807
READ   | 142 | /home/thsxw/cl464
READ   | 142 | /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002
WRITE  | 142 | /tmp3/thsxw_wf/cl807/s07_gates_r1
WRITE  | 142 | /tmp3/thsxw_wf/cl807/s07_shard_test_r1
WRITE  | 142 | /tmp3/thsxw_wf/cl807/s07_production_prep_r1
WRITE  | 142 | /tmp3/thsxw_wf/cl807/s08_gates_r1
WRITE  | 142 | /tmp3/thsxw_wf/cl807/s08_shard_test_r1
WRITE  | 142 | /tmp3/thsxw_wf/cl807/s08_production_prep_r1
RUN    | 142 | T5\cl807_wayformer_noise_production\code\run_cl807_r2.py
NOWRITE | 142 | /tmp3/thsxw_wf/cl807/r4_scopefix_a03
NOWRITE | 142 | /tmp3/thsxw_wf/cl807/production_s20261006_r1
NOWRITE | 142 | /tmp3/thsxw_wf/cl807/production_s20261007_r1
NOWRITE | 142 | /tmp3/thsxw_wf/cl788
NOWRITE | 142 | /tmp3/thsxw_mtr_formal
```

The RUN line names the seed-06 gate entry; the seed-bound revision of section 3 is derived from it and runs under the same line once its diff is in the delivery [N01].

```claims
C01 | exec | T5\cl807_wayformer_noise_production\code\run_cl807_r2.py | 41dddca1cc74eca8e116aa0bfa19a36c2c4fe6e54bcbb756746e37c019c5bc32
C02 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C03 | line | T5\cl788_wayformer_ledger_stage_b\HANDOFF_CL462_CONTINUATION_20261206.md | 7 | contains "GPU order remains 08 certificate closeout, CL807 07 noise, CL807 08 noise"
C04 | line | T5\cl807_wayformer_noise_production\records\OWNER_MESSAGE_2026-12-06_S07_GATES.txt | 2 | contains "全量 CPU 门立即开跑，零幅 R/V 在 08 证书父进程退出、MIG 空出后接上"
C05 | sha | T5\cl807_wayformer_noise_production\DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r4.md | 143778a5fafe028377aaa36e15b9494dffb70c3f5a6f35d28684c12e6513c2c0
C06 | sha | T5\cl807_wayformer_noise_production\code\run_cl807_production_nas_r4.py | a0df1c7ce9d6ea7b7053e6f79dee9f40e4bb9a28d43d8d9bb3d12385ae91a25c
C07 | line | T5\cl807_wayformer_noise_production\code\run_cl807_production_nas_r4.py | 11 | contains "SOURCE = Path('/tmp3/thsxw_wf/cl807/r4_scopefix_a03')"
C08 | line | T5\cl788_wayformer_ledger_stage_b\records\S07_DELIVERY_20261206.json | 1 | contains "seed_20261007/formal/INDEX.json", "sha256": "e1ff1f4510f132a03680f6be09d0fa871a5b8409fe65965e43e478497bf14a59""
C09 | sha | T5\cl788_wayformer_ledger_stage_b\PRODUCTION_BINDINGS_CL788.json | d23bf8779ba17abb78f5b03f2d280d9eeec6dbdd9c1568ad01e7324566fd09ac
C10 | line | T5\cl807_wayformer_noise_production\DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r4.md | 82 | contains "20261007、20261008 的门在各自正式账本经审查方接受后，用摘要相同的代码跑"
C11 | line | T5\cl807_wayformer_noise_production\DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r4.md | 82 | contains "跨种子身份核对（三颗窗集、动作身份、S0 输入摘要相同）在三份账本齐后、封存前做"
C12 | line | T5\cl807_wayformer_noise_production\DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r4.md | 85 | contains "若某颗在三份正式账本齐之前开始正幅生产，该颗的放行记录写明这一次序变化"
C13 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_CERTIFICATE_LIGHT_20261206_02_RAW.txt | 42 | contains "json=1457 npz=1457 pairs=1457"
C14 | line | T5\cl807_wayformer_noise_production\records\start_cl807_s4_cpu_142.sh | 20 | contains "/usr/bin/nice -n 15 /usr/bin/ionice -c 3"
C15 | line | T5\cl807_wayformer_noise_production\REPORT_CL807_FULL_RV_PASS_AND_REHEARSAL_PROGRESS_20261203.md | 6 | contains "实际耗时约 3 小时 2 分钟"
C16 | line | T5\cl807_wayformer_noise_production\REPORT_CL807_COMPUTE_CHAIN_COMPLETED_20261203.md | 6 | contains "台北时间 21:45:50 只读核对：本次接续链总退出码为 0"
C17 | line | T5\cl788_wayformer_ledger_stage_b\HANDOFF_CL462_CONTINUATION_20261206.md | 28 | contains "07 starts once its own release passes and the 08 certificate GPU segment has released the MIG"
C18 | sha | T5\cl807_wayformer_noise_production\records\package_scopefix_r2\WAVE.json | 46b3ad57e28ae9006cc328195465a5c5ebeda946e75d6938bf5c65d23afa3f7c
C19 | line | T5\cl788_wayformer_ledger_stage_b\PRODUCTION_BINDINGS_CL788.json | 10 | contains "/tmp3/thsxw_wf/train/formal-s20261007-v1/checkpoints/epoch=150-b0f892601a67d454b.ckpt"
C20 | line | T5\cl788_wayformer_ledger_stage_b\PRODUCTION_BINDINGS_CL788.json | 350 | contains "pending_checkpoint"
C21 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\ledger.py | 78 | contains "self.index = json_verified(index, expected_sha256)"
C22 | line | T5\cl788_wayformer_ledger_stage_b\code\rank_rates_s06.py | 31 | contains "INDEX_SHA = '7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d'"
C23 | line | T5\cl807_wayformer_noise_production\code\run_cl807_r2.py | 85 | contains "need((doc['dispatch_sha256'], doc['volume_sha256']) == (DISPATCH_SHA, VOLUME_SHA), 'release bytes differ')"
C24 | line | T5\cl807_wayformer_noise_production\code\run_cl807_r2.py | 92 | contains "self.wids = window_ordinals(self.cache['windows'])"
C25 | line | T5\cl807_wayformer_noise_production\code\cl807_forward.py | 46 | contains "ordered = sorted((row['window_id'] for row in rows), key=lambda wid: wid.encode('utf-8'))"
C26 | line | T5\cl807_wayformer_noise_production\code\run_cl807_r2.py | 26 | contains "SEED = 20261006"
C27 | line | T5\cl807_wayformer_noise_production\code\run_cl807_r2.py | 84 | contains "r4 only authorises the 20261006 rehearsal; full positive wave needs its own release identity"
C28 | line | T5\cl807_wayformer_noise_production\code\run_cl807_r2.py | 29 | contains "DISPATCH_SHA = '143778a5fafe028377aaa36e15b9494dffb70c3f5a6f35d28684c12e6513c2c0'"
C29 | line | T5\cl807_wayformer_noise_production\code\run_cl807_r2.py | 27 | contains "BINDINGS_SHA = 'd23bf8779ba17abb78f5b03f2d280d9eeec6dbdd9c1568ad01e7324566fd09ac'"
C30 | line | T5\cl807_wayformer_noise_production\code\run_cl807_r2.py | 146 | contains "window, ordinal, meta = self.window(wid), self.wids[wid], self.meta[wid]"
C31 | line | T5\cl807_wayformer_noise_production\code\cl807_forward.py | 106 | contains "EXP[draw.method], draw.amplitude_index, draw.ordinal, count, draw.amplitude)"
C32 | line | T5\cl807_wayformer_noise_production\code\run_cl807_r2.py | 141 | contains "zero, positive, markers = Counter(), Counter(), Counter()"
C33 | line | T5\cl807_wayformer_noise_production\code\run_cl807_r2.py | 119 | contains "data = dict(gate=name, status='pass', binding=self.binding, window_set_sha256=ws, scope=scope, evidence=info)"
C34 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\storage.py | 24 | contains "sort_keys=True"
C35 | output | T5\cl807_wayformer_noise_production\records\CL807_STATUS_20261203_170551_RAW.txt | regex "position": 2915, "scope": "production", "seconds": 111342\.31 | exactly 1
C36 | line | T5\cl807_wayformer_noise_production\code\run_cl807_r2.py | 202 | contains "== ('pass', scope, self.binding, ws), f'CPU gate differs for {name}')"
C37 | line | T5\cl807_wayformer_noise_production\code\run_cl807_production_nas_r4.py | 120 | contains "admit(run.positive_receipts('production'),run.binding,run.all_sha,'production',share_plan('production'))"
C38 | line | T5\cl807_wayformer_noise_production\REPORT_CL807_CPU_TRAINING_GUARD_STOP_20261201.md | 13 | contains "1,112/2,915 窗"
C39 | line | T5\cl807_wayformer_noise_production\code\run_cl807_r2.py | 135 | contains "check_mapping(self.wids, wmap)"
C40 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\storage.py | 40 | contains "with Path(path).open('xb') as handle:"
C41 | line | T5\cl807_wayformer_noise_production\code\run_cl807_production_nas_r4.py | 110 | contains "run=Production(SimpleNamespace(work=SOURCE,wave_sha=WAVE_SHA))"
C42 | line | T5\cl807_wayformer_noise_production\code\run_cl807_r2.py | 176 | contains "cpu_training_measured.json"
C43 | line | T5\cl463_a100_survey\REPORT_CL463.md | 75 | contains "Neoverse-N1，80 核，1 个 NUMA 节点"
C44 | line | T5\cl807_wayformer_noise_production\code\cl807_gpu_admission.py | 47 | contains "return {}, None"
C45 | line | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 22 | contains "the median step interval over the window, where the interval includes the data-supply wait"
C47 | line | T5\cl807_wayformer_noise_production\records\start_cl807_scopefix_chain_142.sh | 64 | contains "for phase in zero rehearsal access; do"
C48 | line | T5\cl788_wayformer_ledger_stage_b\code\gpu_rehearsal_r4.py | 16 | contains "MIG_UUID = 'MIG-1f985427-c4d5-5325-8248-9d6294931ce8'"
C49 | line | T5\cl807_wayformer_noise_production\code\cl807_gpu_admission.py | 35 | contains "for launch in (source / 'certificate_r7_a01/launch.json', source / 'serial.launch.json'):"
C50 | line | T5\cl992_wayformer_womd_training_package\S2_WAYFORMER_WOMD_GPU_FINAL_20261206.md | 19 | contains "先是 Wayformer nuPlan 08 证书，及其后的四窗串行审计、比对与 access_check"
C51 | sha | T5\cl807_wayformer_noise_production\code\cl807_mig_memory_admission_v5.py | a860b81ad397c711f30708a230b48af37053edb770c8ca3c6692e97150a79449
C52 | line | T5\cl807_wayformer_noise_production\code\run_cl807_production_nas_r4.py | 15 | contains "doc['seed']!=20261006"
C54 | sha | T5\cl807_wayformer_noise_production\PRODUCTION_RELEASE_APPROVED_CL807_S06_NAS_r4.json | cb90f81867dcd0ed25e097a869b3cbc3d556e99702d1e512aad3893ce4227f23
C55 | line | T5\cl807_wayformer_noise_production\AUTHORITY_CL807_S06_RECORD_ONLY_r2.md | 10 | contains "单独的越线不得拒绝或中止 06"
C56 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\REPORT_CL992_S3_PHASE_B_PREP_01.md | 20 | contains "0.827, 0.894, 0.994, 0.934, 0.868 and 0.836 s"
C57 | line | T5\cl807_wayformer_noise_production\code\run_cl807_r2.py | 101 | contains "== (doc['checkpoint']['sha256'], 150, 'full', 128, code_sha256(), self.cache_sha),"
C58 | line | T5\cl788_wayformer_ledger_stage_b\HANDOFF_CL462_CONTINUATION_20261206.md | 9 | contains "Use one launch owner at a time."
C59 | line | T5\cl788_wayformer_ledger_stage_b\records\S08_CERTIFICATE_LIGHT_20261206_02_RAW.txt | 2 | contains "2026-12-06T16:27:32+08:00"
C60 | line | T5\cl807_wayformer_noise_production\records\start_cl807_s4_cpu_142.sh | 9 | contains "-ge 1000000000000"
C61 | line | T5\cl807_wayformer_noise_production\records\start_cl807_s4_cpu_142.sh | 12 | contains "export CUDA_VISIBLE_DEVICES=''"
C62 | line | T5\cl807_wayformer_noise_production\records\start_cl807_s4_cpu_142.sh | 13 | contains "OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1"
C63 | line | T5\cl788_wayformer_ledger_stage_b\code\gpu_rehearsal_r4.py | 19 | contains "TRAIN_RUN = 'formal-s20261008-v1'"
C64 | sha | T5\cl807_wayformer_noise_production\code\run_cl807_resume_memory_v5.py | 951e6420381ad4543abee485a12e5db9d4ec3e1c76979375ee984ed4f93f81c1
C65 | exec | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C66 | line | T5\cl788_wayformer_ledger_stage_b\code\rank_rates_s06.py | 22 | contains "FROZEN_SHA = '713616707dde5e0e2eef5073ec3d16e1deda4e59b8fa0a1491fbc8d9934737d2'"
C67 | line | T5\cl807_wayformer_noise_production\code\run_cl807_production_nas_r4.py | 19 | contains "06 MTR record-only ruling is not bound"
N01 | nocode | a requirement on the executor or the reviewer's procedure, or a statement of what a check covers, not an assertion about what existing code does
N02 | nonacceptance | names must-fail cases the executor writes into its own acceptance plan; the cases themselves are in that plan, not here
N03 | nocode | a judgement or a forward reference of the reviewer's, stated with its basis; no existing file records it
```
