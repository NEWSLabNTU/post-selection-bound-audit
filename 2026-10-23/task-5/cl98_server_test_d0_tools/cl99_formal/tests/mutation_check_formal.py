# -*- coding: utf-8 -*-
"""CL v0.99 mutation check: each mutant is a copy of cl99_formal beside it (so the rev9 and runner paths still resolve), with one exact
replacement that must occur once, then the tests aimed at it.  A mutant is caught only when those tests fail.  Local only; writes the copy,
then removes it, and the result file.  usage: python -B tests/mutation_check_formal.py <out-json> [name ...]"""
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

REAL = Path(__file__).resolve().parent.parent
TOOLS = REAL.parent
MUTANT = TOOLS / '_cl99_formal_mutant'
FS = 'test_formal_stop'
T4 = FS + '.FourTargetedCases'
CFG = FS + '.FormalConfigRules'
FORM = FS + '.RequestFileForm'
LEDGER = FS + '.FormalOnTheLedger'
JOB = 'test_job_formal'
ENTRY_TESTS = ('rev10/tests', [T4, CFG, FORM])
WSL = 'wsl'

M = [
    # entry_stop
    ('stop: run_id not checked', 'rev10/src/entry_stop.py', "    for key in ('run_identity', 'run_id', 'branch_id'):", "    for key in ('run_identity', 'branch_id'):", ENTRY_TESTS),
    ('stop: branch_id not checked', 'rev10/src/entry_stop.py', "    for key in ('run_identity', 'run_id', 'branch_id'):", "    for key in ('run_identity', 'run_id'):", ENTRY_TESTS),
    ('stop: run identity not checked', 'rev10/src/entry_stop.py', "    for key in ('run_identity', 'run_id', 'branch_id'):", "    for key in ('run_id', 'branch_id'):", ENTRY_TESTS),
    ('stop: schema not checked', 'rev10/src/entry_stop.py', "    if doc['schema'] != SCHEMA:", "    if False:", ENTRY_TESTS),
    ('stop: request id form not checked', 'rev10/src/entry_stop.py', "    if not isinstance(doc['request_id'], str) or not REQUEST_ID_RE.match(doc['request_id']):", "    if not isinstance(doc['request_id'], str):", ENTRY_TESTS),
    ('stop: extra keys accepted', 'rev10/src/entry_stop.py', "    if not isinstance(doc, dict) or set(doc) != set(REQUEST_KEYS):", "    if not isinstance(doc, dict) or not set(REQUEST_KEYS) <= set(doc):", ENTRY_TESTS),
    ('stop: hard links accepted', 'rev10/src/entry_stop.py', "    if before.st_nlink != 1:", "    if before.st_nlink < 1:", ENTRY_TESTS),
    ('stop: directory accepted as absent', 'rev10/src/entry_stop.py', "    if not stat.S_ISREG(before.st_mode):\n        return 'invalid', dict(facts, why='not a regular file')", "    if not stat.S_ISREG(before.st_mode):\n        return 'absent', {}", ENTRY_TESTS),
    ('stop: no size cap', 'rev10/src/entry_stop.py', "    if before.st_size > MAX_BYTES:", "    if before.st_size > 100 * MAX_BYTES:", ENTRY_TESTS),
    ('stop: old request at start accepted', 'rev10/src/entry_stop.py', "    if os.path.lexists(path):\n        raise StopRefused", "    if False:\n        raise StopRefused", ENTRY_TESTS),
    ('stop: path inside the root accepted', 'rev10/src/entry_stop.py', "    if _inside(output_dir, path) or _inside(path, output_dir):", "    if False:", ENTRY_TESTS),
    ('stop: a request at the target stops', 'rev10/src/entry_stop.py', "        if epoch >= self.target:", "        if epoch > self.target:", ENTRY_TESTS),
    ('stop: invalid rows logged every epoch', 'rev10/src/entry_stop.py', "            if key not in self.seen:", "            if True:", ENTRY_TESTS),
    # entry_checkpoint
    ('checkpoint: stop read before the save', 'rev10/src/entry_checkpoint.py', "            if top:\n                ctx.guard.before_save(epoch)", "            if top and ctx.stop_watch is not None and ctx.stop_watch.at_epoch_boundary(epoch):\n                trainer.should_stop = True\n            if top:\n                ctx.guard.before_save(epoch)", ENTRY_TESTS),
    ('checkpoint: no guard after an accepted stop', 'rev10/src/entry_checkpoint.py', "            if ctx.stop_watch is not None and ctx.stop_watch.accepted is not None:  # rev10", "            if False:  # rev10", ENTRY_TESTS),
    ('checkpoint: stop path in the binding', 'rev10/src/entry_checkpoint.py', "               'formal_run_application', 'controlled_stop', 'formal_stage_cap_bytes')", "               'formal_run_application', 'formal_stage_cap_bytes')", ENTRY_TESTS),
    ('checkpoint: last complete not kept', 'rev10/src/entry_checkpoint.py', "                ctx.last_complete = {'epoch': epoch,", "                ctx.last_complete_unused = {'epoch': epoch,", ENTRY_TESTS),
    # train_entry
    ('entry: early return finished', 'rev10/src/train_entry.py', "    return None, 'the trainer returned at epoch %d of %d without an effective stop request' % (ctx.completed, target)", "    return 'finished', None", ENTRY_TESTS),
    ('entry: saved epochs not checked', 'rev10/src/train_entry.py', "    if ctx.saved_epochs != expected or", "    if False and", ENTRY_TESTS),
    ('entry: stop exit 0', 'rev10/src/train_entry.py', "EXIT_EARLY_RETURN, EXIT_CONTROLLED_STOP = 11, 12", "EXIT_EARLY_RETURN, EXIT_CONTROLLED_STOP = 11, 0", ENTRY_TESTS),
    ('entry: no stop watch', 'rev10/src/train_entry.py', "        ctx.stop_watch = entry_stop.StopWatch(", "        ctx.stop_watch_unused = entry_stop.StopWatch(", ENTRY_TESTS),
    ('entry: no start check of the control path', 'rev10/src/train_entry.py', "            stop_start = entry_stop.check_at_start(values['controlled_stop'], values['output_dir'])", "            stop_start = {'control_path': values['controlled_stop']['control_path']}", ENTRY_TESTS),
    ('entry: early return settles as success', 'rev10/src/train_entry.py', "    if state_name is None:\n        raise EarlyReturn(why)", "    if state_name is None:\n        state_name = 'controlled_stopped'", ENTRY_TESTS),
    ('entry: no end record', 'rev10/src/train_entry.py', "    files.write_new(os.path.join(run_dir, 'run_end_record.json'),", "    (lambda *a: None)(os.path.join(run_dir, 'run_end_record.json'),", ENTRY_TESTS),
    ('entry: failure row without completed epochs', 'rev10/src/train_entry.py', "        row.update(completed_epochs=ctx.completed, last_complete_checkpoint=ctx.last_complete)", "        pass", ENTRY_TESTS),
    ('entry: formal application not read before the root', 'rev10/src/train_entry.py', "        import entry_ledger\n        entry_ledger.load_formal_application(values)\n", "", ('rev10/tests', [T4 + '.test_formal_application_row_mismatch_refused_before_the_root'])),  # in non-test mode the backend reads it as well
    # entry_config
    ('config: F7 not checked', 'rev10/src/entry_config.py', "    if 'preregistered_recovery_reasons' in values and values['preregistered_recovery_reasons'] != F7_RECOVERY_REASONS:", "    if False:", ENTRY_TESTS),
    ('config: formal opens without an application', 'rev10/src/entry_config.py', "    if mode != 'test' and phase == 'formal' and not is_formal_branch(values):", "    if False:", ENTRY_TESTS),
    ('config: formal branch without a filled application', 'rev10/src/entry_config.py', "(_filled(fields.get('formal_run_application')) if mode != 'test'", "(True if mode != 'test'", ENTRY_TESTS),
    ('config: new fields leak into server_test values', 'rev10/src/entry_config.py', "            continue  # rev9: formal_stage_cap_bytes was never read outside a formal run; the two rev10 fields join it", "            values[name] = None\n            continue", ENTRY_TESTS),
    ('config: server_test may fill the stop path', 'rev10/src/entry_config.py', "            if mode != 'test' and declared_phase == 'server_test' and name != 'formal_stage_cap_bytes' and _filled(fields.get(name)):", "            if False:", ENTRY_TESTS),
    ('config: segment flow in formal', 'rev10/src/entry_config.py', "    if is_formal_branch(values) and flow not in FORMAL_FLOWS:", "    if False:", ENTRY_TESTS),
    ('config: test application in formal', 'rev10/src/entry_config.py', "            if _filled(fields.get(name)):\n                problems.append('test_application stays pending", "            if False:\n                problems.append('test_application stays pending", ENTRY_TESTS),
    ('config: an F field may stay pending', 'rev10/src/entry_config.py', "        if name not in values:\n            problems.append('formal: %s is not filled' % name)", "        if False:\n            problems.append('formal: %s is not filled' % name)", ('rev10/tests', [CFG, T4])),
    # entry_ledger
    ('ledger: formal row not compared', 'rev10/src/entry_ledger.py', "        differs = [k for k in FORMAL_ROW_FIELDS if k not in rows[0] or rows[0][k] != values[k]]", "        differs = []", ('rev10/tests', [LEDGER + '.test_application_row_must_match'])),
    ('ledger: formal cap not held to the stage', 'rev10/src/entry_ledger.py', "        check_stage(status, STAGE_NAME, self.cap_bytes)", "        check_stage(status, STAGE_NAME, status['stages'][STAGE_NAME]['cap_bytes'])", ('rev10/tests', [LEDGER + '.test_formal_cap_differing_from_the_stage_refused'])),
    # stand-in Lightning honours should_stop only as the real loop does; a stand-in ignoring it is not a mutant of the entry
    # job
    ('job: exit 11 accepted', 'job_formal.py', "TERMINAL_BY_RC = {0: 'finished', 12: 'controlled_stopped'}", "TERMINAL_BY_RC = {0: 'finished', 12: 'controlled_stopped', 11: 'finished'}", (WSL, ['terminal'])),
    ('job: a prefix accepted as finished', 'job_formal.py', "    if type(last) is not int or last < first or (terminal == 'finished') != (last == PAYLOAD['target_epochs']):", "    if type(last) is not int or last < first:", (WSL, ['terminal'])),
    ('job: stop rows not checked', 'job_formal.py', "    if (terminal == 'controlled_stopped') != (len(accepted) == 1) or (accepted and accepted[0].get('epoch') != last):", "    if False:", (WSL, ['terminal'])),
    ('job: report status not compared', 'job_formal.py', "    elif report is None or report.get('status') != terminal:", "    elif report is None:", (WSL, ['terminal'])),
    ('job: mark_disturbed continues', 'job_formal.py', "    if disturbed and policy == 'mark_disturbed':", "    if disturbed and policy == 'never':", (WSL, ['others'])),
    ('job: sightings not placed', 'job_formal.py', "    affected = affected_epochs(sampler.others, windows) if disturbed else {}", "    affected = {}", (WSL, ['others'])),
    ('job: decisions not checked', 'job_formal.py', "    problems = decision_problems()\n    if run['mode'] == 'resume':", "    problems = []\n    if run['mode'] == 'resume':", (WSL, ['before'])),
    ('job: no parent check', 'job_formal.py', "        problems += parent_problems(PAYLOAD['common']['entry_code_sha256'])", "        problems += []", (WSL, ['before'])),
    ('job: parent entry code not compared', 'job_formal.py', "    if parent_entry != current_entry_sha or", "    if False and", ('cl99/tests', [JOB + '.DecisionsAndParent.test_parent_check_f8_2'])),
    ('job: parent run record not tied to its config', 'job_formal.py', "    if run_record.get('config_file_sha256') != parent['config']['sha256']:", "    if False:", ('cl99/tests', [JOB + '.DecisionsAndParent.test_parent_check_f8_2'])),
    ('job: epoch order not checked', 'job_formal.py', "        if r.get('indices') != list(range(lo, min(lo + batch, n))):", "        if False:", (WSL, ['terminal'])),
    ('job: run wait from the card limit', 'job_formal.py', "    pid, rc, output, clock = start_wait(run['id'], argv, env, PAYLOAD['decisions']['run_wait_s'], sampler)", "    pid, rc, output, clock = start_wait(run['id'], argv, env, PAYLOAD['wait']['limit'], sampler)", (WSL, ['terminal'])),
    ('job: idle not required', 'job_formal.py', "START_STATES = {'idle': 'A'}", "START_STATES = {'idle': 'A', 'occupied_wait': 'B'}", (WSL, ['before'])),
    ('job: after-run check as before the run', 'job_formal.py', "    after = card_check(run, run_pid=pid)", "    after = card_check(run)", (WSL, ['tree'])),
    ('job: leftovers never found', 'job_formal.py', "            if int(pid) == run_pid or session_of(int(pid), target) == run_pid:", "            if False:", (WSL, ['tree'])),
    ('job: every own process a leftover', 'job_formal.py', "        mine = [r for r in mine if r['class'] == 'run_leftover']", "        mine = list(mine)", (WSL, ['tree'])),
    ('job: own workers counted as others', 'job_formal.py', "        others = [f for f in others if f[1] not in tree]", "        others = list(others)", (WSL, ['tree'])),
    ('job: same account allowed before the run', 'job_formal.py', "    mine = [r for r in processes if r['uids'] and own in r['uids']]\n    if run_pid", "    mine = [r for r in processes if r['uids'] and own in r['uids'] and run_pid is not None]\n    if run_pid", (WSL, ['tree'])),
    ('runner: decisions default', 'run_formal.py', "    problems = ['%s is not written by the formal application' % k for k, v in decisions.items() if v == PENDING]", "    problems = []", (WSL, ['local'])),
]


def run_tests(root, kind, ids):
    if kind == WSL:
        wsl_root = '/mnt/' + str(root).replace('\\', '/').replace(':', '').lower()[0] + str(root).replace('\\', '/')[2:]
        cmd = ['wsl.exe', '-e', 'bash', '-c', "cd '%s' && CL99_FORMAL_UNDER_TEST='%s' bash tests/run_wsl.sh test_remote_formal.py /tmp/m.json %s" % (wsl_root, wsl_root, ' '.join(ids))]
        done = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=900)
        return done.returncode, done.stdout[-600:]
    where = root / ('rev10/tests' if kind == 'rev10/tests' else 'tests')
    done = subprocess.run([sys.executable, '-B', '-W', 'ignore', '-m', 'unittest'] + ids, cwd=str(where), capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=3000)
    return done.returncode, done.stderr[-600:]


def main():
    out = Path(sys.argv[1])
    wanted = set(sys.argv[2:])
    results = []
    for name, rel, old, new, (kind, ids) in M:
        if wanted and name not in wanted:
            continue
        if MUTANT.exists():
            shutil.rmtree(MUTANT)
        shutil.copytree(REAL, MUTANT, ignore=shutil.ignore_patterns('__pycache__', 'evidence', 'test_results', '_*'))
        path = MUTANT / rel
        text = path.read_bytes().decode('utf-8')
        count = text.count(old)
        if count != 1:
            results.append({'mutant': name, 'file': rel, 'applied': False, 'occurrences': count, 'caught': None})
            continue
        path.write_bytes(text.replace(old, new).encode('utf-8'))
        t0 = time.time()
        code, tail = run_tests(MUTANT, kind, ids)
        results.append({'mutant': name, 'file': rel, 'applied': True, 'tests': [kind] + ids, 'returncode': code, 'caught': code != 0, 'seconds': round(time.time() - t0, 1), 'tail': tail if code == 0 else tail[-300:]})
        sys.stdout.write('%s %s\n' % ('CAUGHT' if code != 0 else 'SURVIVED', name))
        sys.stdout.flush()
    if MUTANT.exists():
        shutil.rmtree(MUTANT)
    summary = {'total': len(results), 'applied': sum(1 for r in results if r['applied']), 'caught': sum(1 for r in results if r['caught']), 'survived': [r['mutant'] for r in results if r['applied'] and not r['caught']], 'not_applied': [r['mutant'] for r in results if not r['applied']]}
    out.write_text(json.dumps({'summary': summary, 'results': results}, ensure_ascii=False, indent=1), encoding='utf-8')
    print(json.dumps(summary, ensure_ascii=False))
    return 0 if not summary['survived'] and not summary['not_applied'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
