## SCOPE (every tool call, in order)

| # | tool | path (all under `D:\Codex\2026-10-23\task-5\`) | pattern / range |
|---|---|---|---|
| 1 | Read | `cl417_exposure_retraining\launch\job_formal_local.py` | lines 1-867 |
| 2 | Read | same | 868-1023 (the whole file is now read) |
| 3 | Read | `...\launch\out_r2\241\00000000_04_00.0\cl417-mx-s20261007-v2\job_payload.json` | 1-1155 |
| 4 | Read | `...\cl417-my-s20261007-v1\job_payload.json` | 1-1157 |
| 5 | Bash | `diff` of the two job_payload.json files and `wc -l` of both | — |
| 6 | Read | mx-v2 `job_payload.json` | 1156-1573 |
| 7 | Read | `cl417_exposure_retraining\launch\make_payload_cl417.py` | whole |
| 8 | Read | mx-v2 `job.json` | whole |
| 9 | Read | mx-v2 `start_241.sh` | refused as too large; no content returned |
| 10 | Read | `cl128_seed2_launch_241\formal_241_corun\make_formal_payload_241.py` | whole |
| 11 | Grep | `cl117_port_entry\rev11\src\` | `entry_code_sha256\|def check_code\|ENTRY_FILES\|CODE_FILES` |
| 12 | Read | `rev11\src\entry_launcher.py` | whole |
| 13 | Grep | `rev11\src\train_entry.py` | `initial_model_state\|flow == 'segment'\|def run_inner\|def main\|run_events\|EVENTS\|def event\|def record_event` |
| 14 | Read | `train_entry.py` | 640-979 |
| 15 | Grep | `train_entry.py` | `class EventBuffer\|def attach\|def __call__\|budget='\|def write_run_record\|run_record.json\|def record_gpu_peak\|gpu_memory_peak\|gpu_allocator_limit'` |
| 16 | Read | `train_entry.py` | 360-639 |
| 17 | Grep | `rev11\src\entry_budget.py` | `def before_save\|def after_save\|...\|def settle_success` |
| 18 | Read | `entry_budget.py` | 40-490 |
| 19 | Read | `train_entry.py` | 1-80 |
| 20 | Read | `train_entry.py` | 979-989 |
| 21 | Read | `rev11\src\entry_checkpoint.py` | 28-57 |
| 22 | Grep | `entry_checkpoint.py` | `def binding_config_sha256\|BINDING_OUT` (-A5) |
| 23 | Grep | `rev11\src\entry_config.py` | `def formal_problems\|def is_formal_branch\|def check_flow\|unknown field\|not in FIELDS\|def template\|def resolve\(\|rev11\|_shamap` |
| 24 | Grep | `rev11\src\entry_env.py` | `def check_startup\|launcher_sha256\|entry_script\|def capture_startup\|heavy_modules\|def evaluate_environment\|def import_report` |
| 25 | Read | `entry_env.py` | 50-89 |
| 26 | Read | `entry_env.py` | 175-292 |
| 27 | Grep | `entry_env.py` | `^KEY_MODULES\|^HEAVY_MODULES\|^PTH_MODULES` (-A3) |
| 28 | Grep | `job_formal_local.py` | `rulings\|rng_sources\|hostname\|'host'\|'schema'\|'cl417'\|local_budget_basis\|PAYLOAD\.get\(` |
| 29 | Glob | `cl417_exposure_retraining\package_my\` | `DIFF_*.diff` (2 hits) |
| 30 | Read | `package_my\START_STEPS.md` | 1-324 of 433 shown |
| 31 | Read | `package_my\SCRIPT_SHA256.json` | whole |
| 32 | Read | `package_my\DIFF_start_my_to_cl526.diff` | whole |
| 33 | Bash | `diff` of job.json and formal_application.json (mx-v2 against my-v1); count of changed lines in frozen_roots.json; `diff` of my-v1 against my-smokeb2 job_payload.json | — |
| 34 | Grep | `package_my\watch_241_v4.py` | `terminal\.json\|completed_finished\|terminal_state\|mx_r2\|job\.pid` |
| 35 | Grep | mx-v2 `start_241.sh` | `^nohup setsid\|^printf '%s\\n' "\$SNAP"\|^idx=\|^DEPLOY_NOW` |
| 36 | Grep | `cl117_port_entry\formal_template_rev11.json` | `"run_wait_s"\|"limit"\|"interval"\|"min_free\|"others_on_card_policy"` |
| 37 | Grep | `job_formal_local.py` | `train_entry\|entry_launcher\|unattributed_mib\|initial_model_state\|\.pt\b` |

- No call left the named scope. I opened, listed and hashed no file whose name contains SEALED. I wrote nothing, ran no python and contacted no server.
- Not read: `build_replication_cl587_r2.py`, `judge_replication_cl587_r2.py`, `cpu_probe.py`, `install_watch4_241.sh`, `start_241_my_cl526.sh`, `DIFF_watch_v3_to_v4.diff`, the smoke-b2 files other than its job_payload.json, and the encoded body of `start_241.sh`.

---

## 1. Every check the job runs, and the effect of (a) an extra state file plus JSON record, (b) new event kinds, (c) one extra guarded save

The paths below are short names: `job` = `job_formal_local.py`, `te` = `train_entry.py`, `eb` = `entry_budget.py`.

**Before the entry**

| check | code | (a) | (b) | (c) |
|---|---|---|---|---|
| Payload and job record by SHA | job:1010-1011 `PAYLOAD = read_bound(PAYLOAD_PATH, PAYLOAD_SHA256)` | — | — | — |
| Decisions, entry_revision, cpu_numerics_env, data_order_seed, no ledger | job:812-836 | — | — | — |
| Resume parent (F8(2)) | job:899-900 `if run['mode'] == 'resume': problems += parent_problems(...)`. Both payloads have `"mode": "train"`, so this check is never reached | — | — | — |
| Stop request absent | job:901-902 `if present(run['control_path'])` | — | — | — |
| Card gate | job:907, 238-323 (section 3) | — | — | — |
| Local budget | job:333-343: `LOCAL['quota_bytes'] != run['reservation']`, `if present(output)`, `free - LOCAL['quota_bytes'] < LOCAL['free_floor_bytes']` | — | — | — |
| Config built from the template, written and read back | job:389-393 `doc['fields'][name]['value'] = value`; job:162-168 | — | — | — |

**During the run**

- start_wait: wait limit `run_wait_s` 1,814,400 (job:928). Sampler every 5 s (job:424-467).
- These are readings only. None of them reads files in the run's output.

**After the run**

| check | code | (a) | (b) | (c) |
|---|---|---|---|---|
| Exit code and report | job:930-937 `TERMINAL_BY_RC = {0: 'finished', 12: 'controlled_stopped'}`; `report.get('status') != terminal` | no | no | no |
| stdout size | job:501 `bounded_read(out_path, CAPS['run_output'])`; job:106-107 `if s.st_size > cap: return None`. The cap is 8,388,608 | Fails if the revision prints the per-parameter digests to stdout and stdout grows past 8 MiB: report is None and the run fails | — | — |
| Environment table | job:529-532 `if len(matched) != wanted or unmatched or unused` (reads only `run_record.json` → `import_report.environment`) | no | no | no. It would flag only if the revision changes which KEY_MODULES are loaded (entry_env.py:27-29, 180-202) |
| Steps | job:542-570, reads `step_log_rank0.jsonl` only | no, unless rows are written into that file | no | no |
| Exposure | job:573-592, reads `exposure_rank0.jsonl` | no | no | no |
| Manifest / identity | job:595-618, `sample_manifest.jsonl` against `DDIR/frozen/frozen_h_manifest.jsonl` | no | no | no |
| Events | job:621-664 (detail below) | no | **no, if the new kind names avoid the 11 names the job reads** | no |
| Allocator peaks | job:660-663 `if bool(limits) != (... is not None)`; `if len(peaks) != 1 or type(...) is not int` | no | Flags if a new row uses kind `gpu_memory_peak` or `gpu_allocator_limit`. The peak value itself is not compared | no |
| Stop records | job:654-656 `if (terminal == 'controlled_stopped') != (len(accepted) == 1)`; `controlled_stop_seen` is only reported (664) | no | Flags if a new kind is `controlled_stop_accepted` | no |
| Budget ledger | job:697-708 (detail below) | The extra file counts in `used` (eb:73-86 walks the whole root), so it flags only if `max(used) > reservation` (4,294,967,296) | no | No if the save uses before_save/after_save only (see below) |
| End record | job:719 checks the tuple `(terminal_state, completed_epochs, target_epochs, start_epoch)` | no | no | Flags if the extra save is added to `ctx.saved_epochs` (te:894) |
| Manifest SHA, events against file | job:794-796 | no | no | no |
| Lineage | job:672-689: exactly one `run_start`; `checkpoint_complete` rows `== [(e, e * per_epoch) ...]`; chained; `hash_file(row['checkpoint_path'])` | no | no | Flags only if the extra save writes a `checkpoint_complete` or `run_start` row |
| Tree listing | job:753-762 hashes every file under `WD/run_id` and emits `run_tree` | The file is listed and hashed. Informational only | — | — |
| Measure | job:727 `'checkpoint_count': len([k for k in sizes if k.endswith('.ckpt')])`; job:725 "Timing informs and is no pass condition" | Informational. A `.pt` name does not change the count | — | The recording time shows up in the epoch-1 timing window. Informational |
| Card check after the run | job:945, 965-967 | — | — | — |
| Disturbed / OOM / local_after | job:949-956, 348-355 | — | — | — |

**The event check in detail (job:623-664)**

- It groups rows by kind: `by.setdefault(e.get('kind'), []).append(e)`.
- It reads only these kinds: `sampler_record`, `shuffle_trace`, `seeded`, `data_order_seeded`, `dataset_built`, `run_end`, `controlled_stop_accepted`, `controlled_stop_seen`, `trainer_resolved`, `gpu_allocator_limit`, `gpu_memory_peak`.
- Several of them take the first row only, `(by.get(...) or [{}])[0]`, so a new kind must not reuse those names.
- Both arms have `data_order_seed == seed` (20261007). Job:641-642 then fails the run if any `data_order_seeded` row exists: `if reseeded: problems.append(...)`.
- Every line must parse (job:510-515 `yield json.loads(line)`). The entry writes rows with `json.dumps` (eb:404).
- Event rows are charged to the log sub-reserve (te:604-608, eb:402-405, `budget_log_reserve_bytes` 1,342,177,280). A large row with every per-parameter digest spends that reserve; that is a risk at the entry, not a job check.

**The budget ledger in detail (job:697-708) and the extra save**

- job:697: `if [r for r in rows if r.get('event') in ('after_save', 'post_complete') and r.get('passed') is not True]`. An extra after_save row that passed does not flag.
- job:699-700: `posted = sorted({r.get('epoch') for r in rows if r.get('event') == 'post_complete'})`, then `if posted != list(range(first, last + 1))`.
  - The segment pattern calls only `guard.before_save('initial_state', needed=limits.save_hard_limit_bytes)` and `guard.after_save(initial, 'initial_state', ...)` (te:847-850). It adds no post_complete row, so it does not flag.
  - Calling `post_complete` with the epoch `'initial_state'` would mix str and int inside `sorted`, raise TypeError, and be caught at job:789 as a failed check (`'not read: %r'`).
- job:702-704: `used = [r['used_allocated_bytes'] for r in rows if type(...) is int]` takes every logged before_save and after_save row; `if used and max(used) > run['reservation']`.
- job:706-707: the settlement must be `LOCAL_SETTLED` with `used_allocated_bytes <= reservation`.
- Inside the entry, the extra save must pass its own gates:
  - before_save: `if remaining < needed` (eb:265), where `remaining = reservation - used - margins`. The default `needed` is `2 * save_hard_limit_bytes` (eb:246); the segment call passes 134,217,728.
  - The BoundedWriter limit `budget_save_hard_limit_bytes` is 134,217,728 (eb:422).
  - after_save: `'over_reservation': used + self.unspent_margins() > self.limits.reservation_bytes` (eb:321).
  - Any failure here is a BudgetStop, entry exit 6, and the job ends `run_failed`.
- The size of an AutoBot state file is not in the files I read: not found.

## 2. Entry identity fields

**`payload['entry_revision']`** is used only in job:824-831:
```
if revision not in ('rev11', 'rev12'):
    problems.append('entry_revision must be rev11 or rev12, found %r' % (revision,))
elif revision == 'rev12' and ('cpu_numerics_env' not in fields or ...
elif revision == 'rev11' and ('cpu_numerics_env' in fields or PAYLOAD['common'].get('cpu_numerics_env') is not None):
```
- **Any new label (for example `rev11r` or `rev13`) stops the job before the card check, as `stopped_precheck` (job:903-906).**
- `rev12` requires `cpu_numerics_env` in both the template and `common`.
- So the label has to stay `rev11` unless a new job file is made, and a new job file has a SHA other than a85d4d20.
- `payload['rulings']['entry_revision']`, and the `rulings`, `cl417`, `rng_sources`, `host`, `hostname` and `schema` keys, are never read by the job (search 28 found only `PAYLOAD.get` uses at job:538, 674, 814, 824, 825, 834, 841, 994).

**`payload['template']`**
- job:389-393: `doc = json.loads(json.dumps(PAYLOAD['template']))` … `for name, value in values.items(): doc['fields'][name]['value'] = value`. A key in `common` that the template does not have raises KeyError, which ends the job as `stopped_step` (job:999-1003).
- job:825 uses the template for the cpu_numerics_env test.
- The template is not `formal_template_rev11.json`. It is `base.entry_template('rev11')` (make_payload_cl417.py:99), which is `entry_config.template()` run from `SRC['rev11']` (make_formal_payload_241.py:52, 107-112).
- Changing only train_entry.py leaves the template unchanged. A new config field would mean changing entry_config, and the entry also refuses unknown fields (entry_config.py:433 `'unknown fields: %s'`).

**`common['entry_code_sha256']`**
- The job copies it into the run config (job:382 `values = dict(PAYLOAD['common'])`).
- The job compares it itself only for a resume: job:900, and job:878-880 `if parent_entry != current_entry_sha ...: 'the parent ran other entry code'`.
- The job never names or hashes train_entry.py. Search 37 finds only job:927 `DDIR + '/entry_launcher.py'`.
- The bytes are checked by the launcher, entry_launcher.py:92-98:
  ```
  if not isinstance(bound, dict) or ENTRY_SCRIPT not in bound: raise LaunchRefused(...)
  for name, want in sorted(bound.items()):
      got = sha256_file(os.path.join(entry_dir, name))
  ```
  A mismatch exits 8, and the job ends `run_failed`.
- The start script also checks the deployed SHAs (start_241.sh:7659 `DEPLOY_NOW=...train_entry.py`).
- `entry_code_sha256` is left out of `binding_config_sha256` (entry_checkpoint.py:34-38 BINDING_OUT, 340).
- **A new train_entry.py SHA with the map changed to match breaks no job check.**

**Builder constraint**
- make_payload_cl417.py hard-codes rev11 in four places:
  - line 79: `entry_code = {n: base.sha(open(os.path.join(base.SRC['rev11'], n), 'rb').read()) ...}`
  - lines 120-121: the deployed files come from `base.SRC['rev11']`
  - line 95: `'entry_revision': 'rev11'`
  - line 105: `'rulings': ... 'entry_revision': 'rev11'`
- `SRC['rev11']` is `cl117_port_entry/rev11/src` (make_formal_payload_241.py:52).
- A revised entry in another folder therefore needs a new builder. Changing the delivered rev11 files in place is not an option.
- The builder also pins the job: `JOB_SHA = 'a85d4d20...'` (make_payload_cl417.py:34), checked by `base.read_bound(JOB, JOB_SHA)` (:67).

## 3. Card gate and terminal.json

**The card check (job:238-305)**

- **Mapping:** job:246 refuses unless `CUDA_VISIBLE_DEVICES == '1'`, `CUDA_DEVICE_ORDER == 'PCI_BUS_ID'` and `devices == [0]`.
- **Card identity** (job:251-258):
  - exactly one card has index 1;
  - its bus is `00000000:04:00.0` and its name is `NVIDIA GeForce RTX 5090`;
  - in sorted bus order, visible card 1 is the target.
- **Owner:** job:276 reads the Uid line of `/proc/<pid>/status` for each process on the card. If it cannot be read, the state is `owner_unknown` (job:277-278).
- **MPS:** job:279 `any('M' in r['type'] or PAYLOAD['mps_name'] in r['name'] for r in types) or any(PAYLOAD['mps_name'] in r['name'] for r in processes)`.
- **Compute mode:** job:281 `if card['compute_mode'] != 'Default'`.
- **own_process** (job:288-298):
  - before the run, `mine = [r for r in processes if r['uids'] and own in r['uids']]` stops the job if any process of this account is on the card;
  - after the run, only the run's own session tree counts: `r['class'] = 'run_leftover' if r['pid'] in tree else 'same_account_other'`.
- **Order and threshold** (job:299-303): the end states are tried in the order `query_unknown, card_mismatch, mps, compute_mode, own_process, owner_unknown`. Otherwise `'free_enough' if free >= PAYLOAD['corun']['min_free_mib'] else 'free_short_wait'`, with min_free_mib 16384.

**The wait (job:308-323)**
- Only `free_enough` starts the run: `START_STATES = {'free_enough': 'A'}` (job:46).
- Any end state ends the job as `stopped_card` (job:316-317).
- On `free_short_wait` it sleeps `min(PAYLOAD['wait']['interval'], left)`, which is 1800 s.
- The limit of 86,400 s is counted from the job's start (job:319-321) and ends as `never_started`.

**After the run**
- `after = card_check(run, run_pid=pid)` (job:945). Any stop makes the job `stopped_card` even if the run passed (job:965-967).
- Others seen on the card: `disturbed = bool(sampler.others_count) or bool(after['processes'] and not after['stops'])` (job:949). With `continue_disclose` the job still completes; only `mark_disturbed` gives `stopped_disturbed` (job:968-970).

**Consequence for CL612**
- Both registered payloads bind the same card: `"bus_id": "00000000:04:00.0", "index": 1, "visible": "1"`, same account.
- A v3 run and M_Y cannot overlap: the second job would end `stopped_card` with `own_process`.
- watcher v4 serialises them. It reads `'%s/mx_r2/code/job/terminal.json' % H` (watch:136) and requires `'completed_finished'` (watch:120) and `result.terminal_state == 'finished'` (watch:155). It also reads `mx_r2/code/job/job.pid` (watch:331).

**terminal.json**
- finish (job:985-989):
  ```
  row = dict(end, result=ctx.get('result'), started_runs=ctx['started'], gate_counts=ctx['gate_counts'], elapsed_s=..., time_ns=...)
  emit('done', row)
  write_exclusive(DDIR + '/job/terminal.json', json.dumps(row, sort_keys=True, ensure_ascii=True, default=repr).encode('utf-8') + b'\n', 0o444)
  ```
- write_exclusive (job:151-157) does `os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)`, a write loop, `fsync`, then `fchmod(fd, mode)`. The record is not atomic.
- finish is called once from main (job:1002-1006): on success the state is `'completed_' + ctx['result']['terminal_state']`; otherwise it is `ctx['end']` or `stopped_step`.
- An exception inside `do_run` is caught (job:999-1001). The `job_start` emit at job:994 is outside the try, so an exception there ends the job with no record.

## 4. Reads outside the job's own run

- **nvidia-smi** queries cover all cards and all compute processes (job:42-44, 248, 264, 267). A process on an unlisted card gives `card_mismatch` (job:270-271).
- **/proc of other processes:** `/proc/<pid>/status` (job:213) and `/proc/<pid>/stat` (job:222) are read for every process on the bound card, any account (job:276, 231, 444). The entry's own `/proc/<pid>/status` is read for VmHWM (job:418).
- **Filesystem:** `os.statvfs(WD)` reads the whole filesystem's free space (job:340, 351).
- **Other runs (resume only, not reached):** parent_problems reads the parent's `RUN_LINEAGE.jsonl`, config, run record and checkpoint (job:850-871).
- **Paths the job takes from the entry without checking:** `report['run_dir']` (job:776) and `report['lineage']` (job:669) come from the entry's stdout report, and `row['checkpoint_path']` is hashed as the lineage names it (job:684). None is checked against `WD + '/' + run['id']`; only list_root uses that path (job:942-943).
- **Deploy dir:**
  - reads `job/start_gpu.txt` (job:976, display only, "it decides nothing" job:975; M_Y's start script writes three lines, DIFF_start_my_to_cl526.diff:49);
  - reads `frozen/frozen_h_manifest.jsonl` (job:600);
  - writes and reads back `configs/<id>.json` (job:921-922);
  - writes and reads `logs/<id>.stdout`, and `.stderr` only when rc is not 0 or 12 (job:477, 500-501, 953-954);
  - lstat of `control/<id>.stop_request.json` (job:901);
  - writes `job/terminal.json`.
  - It does not hash the deployed `*.py` files.

## 5. Every leaf that differs: M_X v2 against M_Y v1 job_payload.json (89 leaves; diff rc 1)

| leaf | M_X v2 | M_Y v1 |
|---|---|---|
| cl417.arm | M_X | M_Y |
| cl417.filtered_frozen_h_manifest_sha256 | db89a81c… | 27d145bb… |
| cl417.inputs | …/mx_r2/inputs | …/my_r2/inputs |
| common.cache_path | …/mx_r2/inputs/data | …/my_r2/inputs/data |
| common.exp_name | cl417-mx-s20261007-v2 | cl417-my-s20261007-v1 |
| common.h5_path_map.to_prefix | …/mx_r2/inputs | …/my_r2/inputs |
| common.write_domain and top-level write_domain | …/mx_r2/runtime | …/my_r2/runtime |
| deploy_dir | …/mx_r2/code | …/my_r2/code |
| roots[0..19].basis.path (20 leaves) | …/mx_r2/code/frozen/… | …/my_r2/code/frozen/… |
| roots[0..19].h5_dir (20 leaves) | …/mx_r2/inputs/… | …/my_r2/inputs/… |
| runs[0].control_path | …mx_r2…/cl417-mx-s20261007-v2.stop_request.json | …my_r2…/cl417-my-s20261007-v1.stop_request.json |
| runs[0].id and steps[0].id | cl417-mx-s20261007-v2 | cl417-my-s20261007-v1 |
| samples | 529498 | 526206 |

`roots[i].h_count` and `file_list_sha256` differ for 18 roots and are equal for 0003 (37194, 417a0912…) and 0004 (33900, 32f2a5c2…). h_count, M_X → M_Y:

| batch | M_X | M_Y | batch | M_X | M_Y |
|---|---|---|---|---|---|
| 0001 | 10039 | 13541 | 0011 | 18426 | 27774 |
| 0002 | 37292 | 22122 | 0012 | 21861 | 27762 |
| 0005 | 34287 | 25148 | 0013 | 18614 | 28672 |
| 0006 | 41600 | 32695 | 0014 | 17311 | 30616 |
| 0007 | 38063 | 22413 | 0015 | 18780 | 36177 |
| 0008 | 33590 | 16350 | 0016 | 17098 | 17207 |
| 0009 | 32205 | 20040 | 0017 | 21973 | 29869 |
| 0010 | 23069 | 24984 | 0018 | 27560 | 29193 |
| | | | 0019 | 25221 | 27380 |
| | | | 0020 | 21415 | 23169 |

**Identical in both:**
- the `entry_code_sha256` map, with train_entry.py `a93c6010…`;
- `entry_revision` `rev11`, and the whole `template` (lines 556-1564 show no diff);
- decisions, wait, caps, gpu_target, corun, rulings;
- seed and data_order_seed 20261007, learning_rate 0.00075, precision `32-true`, strategy `auto`, load_num_workers 4, batch 128, target_epochs 100;
- local_budget, reservation, run env;
- each root's artifact_sha256, key_pattern, root_id and train_data_path.

**The other registered files**
- job.json differs in `frozen_sha` (formal_application.json, frozen_h_manifest.jsonl, frozen_roots.json) and in `job_payload_sha256` (6ea5b9af… against b409de77…).
- formal_application.json differs only in control_path, output_dir and run_identity.
- frozen_roots.json has 76 changed diff lines (content not itemised).
- M_Y start check b2 against M_Y v1 differs only in exp_name, write_domain (both places), deploy_dir, 20 basis paths, control_path and the run and step ids. Its cache_path and h5_dir still point at my_r2/inputs.