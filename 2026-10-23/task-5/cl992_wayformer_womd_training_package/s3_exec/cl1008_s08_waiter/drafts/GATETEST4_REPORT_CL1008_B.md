# CL1008 side B (Wayformer WOMD 08): 142 waiter for the GPU1 hand-over after 06, rehearsed on stand-ins; not armed

Tier 2 - if this is wrong the 08 read check or training starts on GPU1 in the wrong order, collides with side A's throughput test, or GPU1 stays idle after 06; recovered by: nothing is armed [C01], the coordinator checks this delivery and writes WALK and EVIDENCE, and arming waits for the owner's forwarded release [C40].
Action: run [C02][C03][C04][C05][C06][C07][C08][C09]

Written 2026-12-11 14:17, session 「Wayformer WOMD 缓存构建执行」 (side B executor), skills release `T5\cl635_skills_release_active`, reviewer tools v6 [C10].
Recipient: 科研（6） (coordinator). Dispatch CL1008 47fb7702… [C11], step 0 passed: its receipt ends `RESULT: PASS` on those bytes [C12]; the four bound scripts carry the dispatch digests (deploy builder asserts them [C04]); no file or state contradicted a fact of the dispatch.

## 1 What is handed back (folder `T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter`)

| item | file | digest |
|---|---|---|
| waiter | `s08_waiter.py` | 8842c805… [C02] |
| acceptance plan | `ACCEPTANCE_PLAN_CL1008_S08_WAITER.md` | 2652d9cb… [C13] |
| its record before the first run | `records\PRE_RUN_SHA_cl1008.txt` (14:04:59, before any run) | [C14][C15] |
| rehearsal driver, mutants | `rehearse_s08_waiter.py`, `mutants_s08_waiter.py` | fd882d05…, 7a1da346… [C03][C16] |
| arm command (not executed) | `arm_s08_waiter_142.sh` | 19b6629f… [C17] |
| morning read-back (read-only) | `read_s08_waiter_142.sh` | 6955e1e0… [C18] |
| raw rehearsal outputs | `records\SSH_2596_stdout.txt` (deploy), `SSH_2597` (rehearsal, mutants, X2), `SSH_2599`/`2600`/`2601` (detach D01); local WSL runs `LOCAL_WSL_*` | [C19][C20][C21][C22][C23] |

On 142 everything sits in `/tmp3/thsxw_wf/womd_v1/launch/cl1008_s08_waiter` (dispatch WRITE scope): the waiter, the four bound scripts under `scripts/` at their dispatch digests, `manifest_real.json`, `ARMED_FILES.sha256`, and `rehearsal/` [C19]. Placement #2596 refused to proceed if the directory existed and read each file back with `sha256sum -c` [C04][C19].

## 2 How the waiter meets W1-W7

The waiter is one Python process (`/usr/bin/python3 -I -S -B`, 3.10.12 on 142 [C20]) that calls the four scripts with `bash`, after comparing each script's sha256 with the manifest (mismatch = stop before the call) [C24]. It sends no signal; children are waited for [C25].
- **W1:** P1 every 30 s; `P1_TERMINAL_CKPT_VERIFIED` = pass, `WAIT_FINAL_RECEIPT` = wait, nonzero exit = stop, exit 0 with neither marker = stop [C26].
- **W2:** after W1, wait for GPU1 without compute process (nvidia-smi; a failed query counts as busy) unless side A's `launch_a1` is already there; then up to 180 s for `launch_a1`; if present, wait for `t_release_unix` and GPU1 free; if absent and GPU1 got busy meanwhile, wait for it to be free [C27].
- **W3/W4:** read check, then launch, original bytes; rules as in the dispatch [C28]. **W6:** 600 s after W4 the status script once, then `done`.
- **W5:** every stop writes `STOP.json` (step, rc, reason, time) and the process exits [C39]; no retry path exists in the code.
- **W7:** run directory created with `mkdir` (a second instance stops there); deadline 12-13 00:00 +0800 checked before every wait cycle in W1 and W2 and before W3: `ABANDONED.json`, exit [C29]. Detached by `setsid nohup`, stdin from /dev/null, output to `run_r1.nohup` in its own directory [C17].

Real parameters are the defaults (30 s, 10 s, 180 s, 600 s, deadline 1797091200); the rehearsals passed shorter values as arguments, and each waiter's start event records them [C30].

## 3 Rehearsal on 142 (stand-ins), 14:10-14:15

- **Main, #2597:** 15 of 15 cases PASS (A01-A15, one per plan row) [C31]. Stand-in scripts log each call and exit with a set code; GPU1 is a stand-in file; side A is a thread creating `launch_a1`, `t_release_unix` and GPU entries on a timetable; intervals 0.5 s, window 4 s, status delay 2 s, recorded [C30].
- **Single-point violations, #2597:** 14 of 14 mutant waiters (one property broken each) made their case FAIL [C32]. The deadline mutants were stopped by the driver's 40 s limit on its own child.
- **Detachment D01, #2599-#2601:** a stand-in waiter started in the arm command's form ran in its own session (SID = PID 3621689 [C33]); after that SSH call ended it went on through W1-W6 to `done` and exited [C34].
- **X2, real P1 read-only:** with the waiter's interpreter path it printed `WAIT_FINAL_RECEIPT 129` (06 at epoch 129) and exit 0 [C35]; GPU1 held PID 1359 (33,060 MiB) at that time.
- The same driver and mutants ran first under WSL on the PC (15/15, 14/14) [C22][C23]. After D01 no waiter of mine runs on 142 [C34].

## 4 Arm and read-back (not executed)

- Arm (after release): `python -I -B cl471_wayformer_training/remote/ssh142.py 10.2.15.142 --script cl992_wayformer_womd_training_package/s3_exec/cl1008_s08_waiter/arm_s08_waiter_142.sh --timeout 60` from T5. It checks `ARMED_FILES.sha256`, refuses if `run_r1` exists, starts the waiter and prints its first events and process line [C17].
- Morning: the same wrapper with `read_s08_waiter_142.sh`: events, STOP/ABANDONED, waiter in /proc or not, GPU1 processes, step outputs, then the 08 status script [C18].

## 5 Points for the coordinator

1. **W1 can stop on a torn read.** The P1 script parses every line of 06's `RUN_LINEAGE.jsonl` [C36]; if a poll reads while 06 appends a line, the parse error exits nonzero and W1 stops the chain, as the dispatch requires. The bytes are fixed; I did not add a retry. The risk is small (one short append per epoch; 30 s polls), but a stop at night would leave GPU1 idle until read.
2. **W2 release wait is bounded by the deadline.** If side A's `launch_a1` exists but its chain dies before writing `t_release_unix` (its GPU stage has a 2,670 s timeout and the file follows it unconditionally [C37]), the waiter waits until 12-13 00:00 and abandons.
3. **Window granularity:** 5 s steps; with 6 s it waited 10.0 s in D01 [C38]; 180 s is a whole number of steps.
4. **Ordering with side A:** side A's condition M1 requires `womd-s20261008-v1-readcheck.json` to be absent [C11]; my W3 writes it. Once my window ends, side A cannot start; if side A has not started by then, 08 goes first.
5. My choices where the dispatch gives no number: P1 poll 30 s, GPU poll 10 s.
6. **Deviation:** a record line had a typed time window ("14:05-14:12"); a correction line follows it [C15].

```access
READ   | pc  | T5\cl1008_gpu1_handover_20261212
READ   | pc  | T5\cl992_wayformer_womd_training_package
READ   | pc  | T5\cl829_mtr_formal_training_entry
READ   | pc  | T5\cl635_skills_release_active
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
WRITE  | pc  | T5\cl471_wayformer_training\remote\ssh142_log\*
READ   | 142 | /tmp3/thsxw_wf/womd_v1
WRITE  | 142 | /tmp3/thsxw_wf/womd_v1/launch
```

```claims
C01 | line | T5\cl1008_gpu1_handover_20261212\DISPATCH_CL1008_GPU1_HANDOVER_PREP.md | 68 | contains "写好挂起命令与早晨回读脚本，不执行挂起"
C02 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\s08_waiter.py | 8842c805094d20a02dfc5c7e549129bc406695ec9d51699d5ce6fb4aa9e01915
C03 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\rehearse_s08_waiter.py | fd882d05b7acf8bef48c117e0810beff1f4b7be4d12734e75148637823b796d9
C04 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\make_deploy_cl1008.py | 682bd5efcb90b6846257a862ab476016f9ae60df4bb07aafdf90325a7a97cb8b
C05 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\rehearse_main_142.sh | da3255fa11e58440b02594826dd0bc1f80453b1f536ac5a380bee1d10e0e1bf4
C06 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\rehearse_detach_142.sh | 4bd2b440774e94a9bd8187080d728468bb9b3513f99472626b6916e5f2b4a7d3
C07 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\read_d01_142.sh | bc53062f67132c20c8a065110ebfd067c7467e6891ac81de1dafaab410e2f8aa
C08 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\prep_d01.py | fb907156117bfa0c8e35b1dbd34616a329f1b41293193adf37214c4513422a5f
C09 | exec | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C10 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C11 | line | T5\cl1008_gpu1_handover_20261212\DISPATCH_CL1008_GPU1_HANDOVER_PREP.md | 39 | contains "乙方的 08 读验配置文件 `/tmp3/thsxw_wf/womd_v1/configs/womd-s20261008-v1-readcheck.json` 不存在"
C12 | line | T5\cl1008_gpu1_handover_20261212\CLAIMS_DISPATCH_CL1008_GPU1_HANDOVER_PREP_3.txt | 2 | contains "draft sha256 after fill: 47fb770260598db2891b64b1629d17bd6be81b89bcfc1727043df81045be3262"
C13 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\ACCEPTANCE_PLAN_CL1008_S08_WAITER.md | 2652d9cb9419320e743e11e7afbcd147bf6ab1fbd912d026d3d427c91387abaf
C14 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\PRE_RUN_SHA_cl1008.txt | 2 | contains "2652d9cb9419320e743e11e7afbcd147bf6ab1fbd912d026d3d427c91387abaf *ACCEPTANCE_PLAN_CL1008_S08_WAITER.md"
C15 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\PRE_RUN_SHA_cl1008.txt | 17 | contains "Correction appended 2026-12-11 14:10:24 +0800"
C16 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\mutants_s08_waiter.py | 7a1da34694865481dccaf361201c9bc23a6af9d0b568771c2f32c280726c5137
C17 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\arm_s08_waiter_142.sh | 11 | contains "setsid nohup /usr/bin/python3 -I -S -B "$B/s08_waiter.py" --run-dir "$B/run_r1" --manifest "$B/manifest_real.json" > "$B/run_r1.nohup" 2>&1 < /dev/null &"
C18 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\read_s08_waiter_142.sh | 6955e1e0a9629525e5a0ff2dccb0210e71ee06db0a6a06a63e8c50273dce2c1e
C19 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\SSH_2596_stdout.txt | 45 | contains "DEPLOY_CL1008_OK"
C20 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\SSH_2597_stdout.txt | 8 | contains "Python 3.10.12"
C21 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\SSH_2597_stdout.txt | b8efae67b1d86c33f3cbb622142a4a0467df65b6b997bdb902b74fc0b99914a3
C22 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\LOCAL_WSL_REHEARSAL_r1.txt | 31 | contains "REHEARSAL PASS 15/15"
C23 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\LOCAL_WSL_MUTANTS_r1.txt | 15 | contains "MUTANTS PASS 14/14 detected"
C24 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\s08_waiter.py | 76 | contains "stop(step, None, 'digest of %s is %s, manifest %s' % (p, got, want))"
C25 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\s08_waiter.py | 80 | contains "rc = subprocess.call(['bash', p], stdout=f, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL)"
C26 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\s08_waiter.py | 126 | contains "stop('W1', rc, 'P1 output holds neither P1_TERMINAL_CKPT_VERIFIED nor WAIT_FINAL_RECEIPT')"
C27 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\s08_waiter.py | 155 | contains "if r and not pids:"
C28 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\s08_waiter.py | 179 | contains "stop('W3', rc, 'read-check output lacks READCHECK_CONTENT_PASS')"
C29 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\s08_waiter.py | 16 | contains "DEADLINE_DEFAULT = datetime.datetime(2026, 12, 12, 16, 0, 0, tzinfo=datetime.timezone.utc).timestamp()"
C30 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\rehearse_s08_waiter.py | 13 | contains "FAST = ['--p1-poll', '0.5', '--gpu-poll', '0.5', '--mtr-window', '4', '--status-delay', '2']"
C31 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\SSH_2597_stdout.txt | 39 | contains "REHEARSAL PASS 15/15"
C32 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\SSH_2597_stdout.txt | 55 | contains "MUTANTS PASS 14/14 detected"
C33 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\SSH_2599_stdout.txt | 7 | contains "3621689 3621675 3621689 Ss"
C34 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\SSH_2601_stdout.txt | 28 | contains "D01_DONE"
C35 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\SSH_2597_stdout.txt | 61 | contains "WAIT_FINAL_RECEIPT 129"
C36 | line | T5\cl992_wayformer_womd_training_package\DRAFT_READ_P1_WAYFORMER_WOMD06_142.sh | 8 | contains "rows=[json.loads(s) for s in (root/'RUN_LINEAGE.jsonl').read_bytes().splitlines()]"
C37 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\derived_r4\launch_tp_a1.sh | 138 | contains "t_release_unix"
C38 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\SSH_2600_stdout.txt | 10 | contains ""waited_s": 10.0"
C39 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\s08_waiter.py | 52 | contains "with open(os.path.join(a.run_dir, 'STOP.json'), 'x') as f:"
C40 | line | T5\cl1008_gpu1_handover_20261212\DISPATCH_CL1008_GPU1_HANDOVER_PREP.md | 71 | contains "负责人转发放行后再挂起"
```
