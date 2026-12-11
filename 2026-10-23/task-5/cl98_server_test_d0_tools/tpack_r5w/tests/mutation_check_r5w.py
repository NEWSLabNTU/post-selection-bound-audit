"""CL v0.98 T4-T6 wait-and-run: do the tests bite?  Each mutation weakens one defence in a temporary copy; the named group must then report a failed check, with an unchanged copy clean first.
Linux groups, inside the private tmpfs:  tests/wsl_private_tmpfs.sh python3 -B -I tests/mutation_check_r5w.py <out-json> full card wait ends start status
The local group on Windows:  python -B tests/mutation_check_r5w.py <out-json> local"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REAL = Path(__file__).resolve().parent.parent
JOB, ST, RS, RN, RU = 'job_r5w.py', 'remote_r5w_start.py', 'remote_r5w_status.py', 'run_r5w.py', 'run_r5w_status.py'
BUSY = "        if processes:\n            state = 'shared' if free >= PAYLOAD['corun_free_mib'] else 'memory_wait'\n"
IDLE = "            state = 'idle' if used <= target['unattributed_mib'] else 'unattributed_wait'\n"
M = (
    # ---- the exp_name of the first server run
    ('exp_name follows the run identity', JOB, "values.update(run_identity=run['id'], output_dir=output,", "values.update(run_identity=run['id'], exp_name=run['id'], output_dir=output,", 'local'),
    ('exp_name follows the run identity, seen in the deployed configs', JOB, "values.update(run_identity=run['id'], output_dir=output,", "values.update(run_identity=run['id'], exp_name=run['id'], output_dir=output,", 'full'),
    ('exp_name follows the root', JOB, "values.update(run_identity=run['id'], output_dir=output,", "values.update(run_identity=run['id'], exp_name=output, output_dir=output,", 'local'),
    ('exp_name left out of the shared fields', RN, "'exp_name': EXP_NAME, 'float32_matmul_precision'", "'float32_matmul_precision'", 'local'),
    ('another field follows the run', JOB, "values.update(run_identity=run['id'], output_dir=output,", "values.update(run_identity=run['id'], seed=20261006 + len(run['id']), output_dir=output,", 'local'),
    # ---- criterion B
    ('B: threshold ignored', JOB, BUSY, "        if processes:\n            state = 'shared'\n", 'card'),
    ('B: strict instead of at least', JOB, "state = 'shared' if free >= PAYLOAD['corun_free_mib']", "state = 'shared' if free > PAYLOAD['corun_free_mib']", 'card'),
    ('B: used taken for free', JOB, "state = 'shared' if free >= PAYLOAD['corun_free_mib']", "state = 'shared' if used >= PAYLOAD['corun_free_mib']", 'card'),
    ('B: another threshold in the runner', RN, "GPU_ALLOCATOR_LIMIT_MIB, CORUN_FREE_MIB = 4096, 8192", "GPU_ALLOCATOR_LIMIT_MIB, CORUN_FREE_MIB = 4096, 4096", 'local'),
    ('B: compute mode not read', JOB, "        if card['compute_mode'] != 'Default':\n", "        if False:\n", 'card'),
    ('B: MPS by type not read', JOB, "any('M' in r['type'] or PAYLOAD['mps_name'] in r['name'] for r in types)", "any(PAYLOAD['mps_name'] in r['name'] for r in types)", 'card'),
    ('B: MPS by name not read', JOB, "any('M' in r['type'] or PAYLOAD['mps_name'] in r['name'] for r in types) or any(PAYLOAD['mps_name'] in r['name'] for r in processes)", "any('M' in r['type'] for r in types)", 'card'),
    ('B: only M, not M+C', JOB, "any('M' in r['type'] or", "any(r['type'] == 'M' or", 'card'),
    ('B: MPS on other cards counted', JOB, "types = [r for r in table_rows(gpu_lines(GPU_TABLE, raw, 'table')) if r['gpu'] == str(target['index'])]", "types = table_rows(gpu_lines(GPU_TABLE, raw, 'table'))", 'full'),
    ('B: table query not made', JOB, "        types = [r for r in table_rows(gpu_lines(GPU_TABLE, raw, 'table')) if r['gpu'] == str(target['index'])]\n", "        types = []\n", 'card'),
    ('B: other cards counted', JOB, "            elif uuid == card['uuid']:\n", "            else:\n", 'full'),
    # ---- own process, unknowns
    ('own: this account passes', JOB, "    if mine:\n        stops.setdefault('own_process', []).append(", "    if False:\n        stops.setdefault('own_process', []).append(", 'card'),
    ('own: only all-uids-equal counts', JOB, "    mine = [r for r in processes if r['uids'] and own in r['uids']]\n", "    mine = [r for r in processes if r['uids'] == [own]]\n", 'card'),
    ('query: a failed query passes', JOB, "    if result['returncode'] != 0 or not result['complete']:\n        raise QueryUnknown(", "    if False:\n        raise QueryUnknown(", 'card'),
    ('query: a table row of another form passes', JOB, "            if not m:\n                raise QueryUnknown('a process table row has another form: %r' % line)\n", "            if not m:\n                continue\n", 'card'),
    ('query: no process section passes', JOB, "    if len(heads) != 1:\n        raise QueryUnknown('%d process tables' % len(heads))\n", "    if len(heads) != 1:\n        return []\n", 'card'),
    ('query: a table that does not end passes', JOB, "    raise QueryUnknown('the process table did not end')\n", "    return rows\n", 'card'),
    ('query: bad target memory passes', JOB, "            raise QueryUnknown('target memory: %r' % (exc,))\n", "            used, total = 0, 32607\n", 'card'),
    ('owner: an unreadable owner passes', JOB, "                    stops.setdefault('owner_unknown', []).append('owner of process %s not known: %r' % (pid, exc))\n", "                    pass\n", 'card'),
    ('card: bus and model not compared', JOB, "        if card['bus_id'].lower() != target['bus_id'] or card['name'] != target['name']:\n", "        if False:\n", 'card'),
    ('card: bus order not compared', JOB, "        if sorted(f[2].lower() for f in cards)[int(target['visible'])] != target['bus_id']:\n", "        if False:\n", 'card'),
    ('card: a process on a card not listed passes', JOB, "            if uuid not in known:\n", "            if False:\n", 'card'),
    # ---- waiting
    ('wait: low memory stops instead', JOB, "WAIT_STATES = ('memory_wait', 'unattributed_wait')", "WAIT_STATES = ('unattributed_wait',)", 'card'),
    ('wait: unattributed stops instead', JOB, "WAIT_STATES = ('memory_wait', 'unattributed_wait')", "WAIT_STATES = ('memory_wait',)", 'card'),
    ('wait: unattributed goes as idle', JOB, IDLE, "            state = 'idle'\n", 'card'),
    ('wait: unattributed recorded as low memory', JOB, IDLE, "            state = 'idle' if used <= target['unattributed_mib'] else 'memory_wait'\n", 'wait'),
    ('wait: idle limit strict', JOB, "state = 'idle' if used <= target['unattributed_mib']", "state = 'idle' if used < target['unattributed_mib']", 'card'),
    ('wait: no limit', JOB, "        if left <= 0:\n", "        if False:\n", 'wait'),
    ('wait: limit from the first wait, not the start', JOB, "        left = PAYLOAD['wait']['limit'] - (time.monotonic() - START)\n", "        left = PAYLOAD['wait']['limit'] - (time.monotonic() - ctx.setdefault('wait_from', time.monotonic()))\n", 'wait'),
    ('wait: never_started also after runs', JOB, "'wait_limit_after_partial' if ctx['started'] else 'never_started'", "'never_started'", 'wait'),
    ('wait: wrong terminal for no runs', JOB, "'wait_limit_after_partial' if ctx['started'] else 'never_started'", "'wait_limit_after_partial'", 'wait'),
    ('wait: reads the ledger while it waits', JOB, "        time.sleep(min(PAYLOAD['wait']['interval'], left))\n", "        read_status()\n        time.sleep(min(PAYLOAD['wait']['interval'], left))\n", 'wait'),
    ('wait: sleeps past the limit', JOB, "        time.sleep(min(PAYLOAD['wait']['interval'], left))\n", "        time.sleep(PAYLOAD['wait']['interval'] * 4)\n", 'wait'),
    ('wait: another interval in the runner', RN, "WAIT_INTERVAL_S, WAIT_LIMIT_S = 1800, 86400", "WAIT_INTERVAL_S, WAIT_LIMIT_S = 600, 86400", 'local'),
    ('wait: another limit in the runner', RN, "WAIT_INTERVAL_S, WAIT_LIMIT_S = 1800, 86400", "WAIT_INTERVAL_S, WAIT_LIMIT_S = 1800, 3600", 'local'),
    ('wait: a run started without its check', JOB, "    check = wait_for_card(run, ctx)  # before its config, its reservation and its root\n", "    check = {'state': 'idle', 'path': 'A'}\n", 'wait'),
    ('wait: only the first run checked', JOB, "    check = wait_for_card(run, ctx)  # before its config, its reservation and its root\n", "    check = wait_for_card(run, ctx) if not ctx['started'] else {'state': 'idle', 'path': 'A'}\n", 'wait'),
    ('wait: path not recorded', JOB, "config_sha256=config_sha, path=check['path'], gpu_state=check['state'], memory=memory,", "config_sha256=config_sha, gpu_state=check['state'], memory=memory,", 'wait'),
    ('wait: snapshot not kept', JOB, "        emit('gpu_gate', check)\n", "        emit('gpu_gate', {k: check[k] for k in ('run', 'state', 'path', 'elapsed_s')})\n", 'full'),
    # ---- ledger and runs
    ('ledger: no read before a run', JOB, "        problems = ledger_problems(run)\n", "        problems = []\n", 'ends'),
    ('ledger: a daemon gone passes', JOB, "        problems = ['the ledger did not answer: %r' % (exc,)]\n", "        problems = []\n", 'ends'),
    ('run: the limit not required in the events', JOB, "    if len(limits) != 1 or limits[0].get('limit_mib') != PAYLOAD['common']['gpu_allocator_limit_mib'] or limits[0].get('device') != PAYLOAD['gpu_target']['logical']:\n", "    if False:\n", 'ends'),
    ('run: another limit passes', JOB, "limits[0].get('limit_mib') != PAYLOAD['common']['gpu_allocator_limit_mib'] or ", "", 'ends'),
    ('run: the peaks not required', JOB, "    if len(peaks) != 1 or type(peaks[0].get('max_memory_allocated')) is not int or type(peaks[0].get('max_memory_reserved')) is not int:\n", "    if False:\n", 'ends'),
    ('run: a failed run goes on', JOB, "    elif rc != step['expect']:\n        why.append('returned %r, expected %r' % (rc, step['expect']))\n    if rc == 0 and report is None:\n", "    if rc == 0 and report is None:\n", 'ends'),
    ('run: a failed run is retried', JOB, "        if not ok:\n            finish(", "        if not ok and step['kind'] == 'run' and step['id'] not in ctx['configs'] and False:\n            pass\n        if not ok:\n            ok = {'run': do_run}.get(step['kind'], lambda *a: False)(dict(step, id=step['id']), ctx) if False else ok\n        if not ok and ctx.setdefault('again', 0) == 0 and step['kind'] == 'run':\n            ctx['again'] = 1\n            emit('retry')\n            do_run_again = subprocess.Popen([PAYLOAD['interpreter'], '-B', '-I', '-S', DDIR + '/entry_launcher.py', '--mode', 'segment', '--config', DDIR + '/configs/' + step['id'] + '.json', '--config-sha256', ctx['configs'][step['id']][1]], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, env=os.environ)\n            do_run_again.wait()\n        if not ok:\n            finish(", 'ends'),
    ('run: the five entries not read at the first run', JOB, "    if step.get('check_environment') and rc == 0 and report:\n", "    if False:\n", 'ends'),
    ('run: the first run does not open with the table', RN, ", 'expect': 0, 'check_environment': True}", ", 'expect': 0}", 'local'),
    ('run: another allocator limit', RN, "GPU_ALLOCATOR_LIMIT_MIB, CORUN_FREE_MIB = 4096, 8192", "GPU_ALLOCATOR_LIMIT_MIB, CORUN_FREE_MIB = 8192, 8192", 'local'),
    ('run: a compare difference goes on', JOB, "    elif differences:\n        why.append('%d differences' % len(differences))\n", "", 'ends'),
    ('finish: no terminal file', JOB, "    write_exclusive(DDIR + '/job/terminal.json', json.dumps(row, sort_keys=True, ensure_ascii=True, default=repr).encode('utf-8') + b'\\n', 0o444)\n", "", 'wait'),
    # ---- start
    ('start: KillUserProcesses yes passes', ST, "    if explicit is True or effective is True:\n        problems.append('KillUserProcesses is yes')\n    elif", "    if False:\n        pass\n    elif", 'start'),
    ('start: a yes in the files alone passes', ST, "    if explicit is True or effective is True:\n", "    if effective is True:\n", 'start'),
    ('start: a yes from logind alone passes', ST, "    if explicit is True or effective is True:\n", "    if explicit is True:\n", 'start'),
    ('start: undetermined passes', ST, "    elif explicit is None and effective is None:\n", "    elif False:\n", 'start'),
    ('start: a comment counts as a value', ST, "            if m and not stripped.startswith(('#', ';')):\n", "            m = KILL_LINE.match(line.lstrip('#'))\n            if m:\n", 'start'),
    ('start: drop-ins not read', ST, "    return [LOGIND['main']] + [names[n] for n in sorted(names)]\n", "    return [LOGIND['main']]\n", 'start'),
    ('start: another section counts', ST, "        elif section == '[Login]':\n", "        else:\n", 'start'),
    ('start: a value that is no boolean passes', ST, "                problems.append('%s: %r' % (path, exc))\n", "                pass\n", 'start'),
    ('start: the first look at the card skipped', ST, "problems = check_ledger() + check_logind() + card_stop()", "problems = check_ledger() + check_logind()", 'card'),
    ('start: the logind check skipped', ST, "problems = check_ledger() + check_logind() + card_stop()", "problems = check_ledger() + card_stop()", 'start'),
    ('start: the ledger check skipped', ST, "problems = check_ledger() + check_logind() + card_stop()", "problems = check_logind() + card_stop()", 'start'),
    ('start: an existing directory passes', ST, "            if exists_at_all(path):\n                problems.append('already exists: %s' % path)\n", "            pass\n", 'start'),
    ('start: another file list passes', ST, "    if meta['sha256'] != root['file_list_sha256']:\n", "    if False:\n", 'start'),
    ('start: another account passes', ST, "    if (ident.get('user'), ident.get('hostname')) != (PAYLOAD['account'], PAYLOAD['hostname']):\n", "    if False:\n", 'start'),
    ('start: attached to the SSH', ST, "    out_fd = os.open(JOB_DIR + '/rows.jsonl', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)\n", "    out_fd = 1\n    os.open(JOB_DIR + '/rows.jsonl', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)\n", 'full'),
    ('start: no session of its own', ST, "cwd=DDIR, start_new_session=True, close_fds=True)", "cwd=DDIR, close_fds=True)", 'full'),
    ('start: stdin not closed off', ST, "proc = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=out_fd,", "proc = subprocess.Popen(argv, stdout=out_fd,", 'full'),
    ('job: bound files not compared', JOB, "    if sha(data) != want:\n        raise Refused('%s differs from the SHA it was started with' % path)\n", "", 'start'),
    # ---- status
    ('status: a checkpoint or sample list sent', RU, "RECORD_NAMES = tuple(n for n in ('reservation.json',", "RECORD_NAMES = tuple(n for n in ('sample_manifest.jsonl', 'reservation.json',", 'status'),
    ('status: no file cap', RS, "    want = min(CAPS['file'], room, s.st_size)\n", "    want = min(room, s.st_size)\n", 'status'),
    ('status: no group cap', RS, "    want = min(CAPS['file'], room, s.st_size)\n", "    want = min(CAPS['file'], s.st_size)\n", 'status'),
    ('status: the group cap not said', RS, "    if room <= 0:\n", "    if False:\n", 'status'),
    ('status: a long file sends its start', RS, "        if s.st_size > want:\n            fh.seek(s.st_size - want)\n", "", 'status'),
    ('status: a link is followed', RS, "        if stat.S_ISLNK(s.st_mode):\n            raise ValueError('unauthorized symlink component: %s' % cur)\n", "", 'status'),
    ('status: a reused PID reads as the job', RS, "same_start=same, running=bool(same) and not ended)", "same_start=same, running=True)", 'status'),
    ('status: running from the wrong start time', RS, "        same = None if now is None else (now == ' '.join(str(started.get('lstart')).split()))\n", "        same = now is not None\n", 'status'),
    ('status: the ledger PID not read', RS, "    ledger_row = ps_row(PAYLOAD['ledger_pid'])\n    emit('ps', who='ledger_daemon', row=ledger_row, recorded_pid=PAYLOAD['ledger_pid'], running=ledger_row['returncode'] == 0)\n", "", 'status'),
    ('status: terminal not read', RU, "JOB_FILES = ('job.json', 'job_started.json', 'rows.jsonl', 'stderr.txt', 'terminal.json')", "JOB_FILES = ('job.json', 'job_started.json', 'rows.jsonl', 'stderr.txt')", 'status'),
    ('status: another daemon PID', RU, "LEDGER_PID = 2553001", "LEDGER_PID = 2553002", 'local'),
    ('status: content not compared', RU, "'mismatch': [r['path'] for r in metas if r.get('state') == 'read' and r.get('sent') != 0 and (table.get(r['path']) or {}).get('sha256') != r.get('sha256')]", "'mismatch': []", 'local'),
    ('status: an unclear SSH passes', RU, "    code = 1 if result['exit_code'] != 0 or result['remote_completion_unknown'] else 0\n", "    code = 0\n", 'local'),
    ('status: reads share a group', RU, "    return 'read_%02d' % ((used[-1] if used else 0) + 1)\n", "    return 'read_01'\n", 'local'),
    # ---- runner
    ('runner: job started judged from exit 0 alone', RN, "    elif done.get('started') is True:\n", "    elif True:\n", 'local'),
    ('runner: an old identity', RN, "    ('x-t4-a', 'T4', GIB, 4),", "    ('t4-a', 'T4', GIB, 4),", 'local'),
    ('runner: the job script not scanned', RN, "    problems += ['job script: %r' % (p,) for p in scan['problems']]\n", "", 'skip'),
)


def run_tests(copy, group, out):
    env = dict(os.environ, CL98_R5W_UNDER_TEST=str(copy), PYTHONDONTWRITEBYTECODE='1', PYTHONIOENCODING='utf-8')
    if group == 'local':
        argv = [sys.executable, '-B', '-W', 'ignore', str(REAL / 'tests' / 'test_run_r5w.py'), str(out)]
    else:
        argv = [sys.executable, '-B', '-I', str(REAL / 'tests' / 'test_remote_r5w.py'), str(out), group]
    try:
        cp = subprocess.run(argv, env=env, capture_output=True, timeout=900)
    except subprocess.TimeoutExpired:
        return 'timeout', None
    try:
        return cp.returncode, json.loads(Path(out).read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return cp.returncode, None


def make_copy(work):
    if work.exists():
        shutil.rmtree(work)
    work.mkdir()
    for name in (JOB, ST, RS, RN, RU):
        shutil.copy2(REAL / name, work / name)


def main():
    only = sys.argv[2:]
    labels = set(filter(None, os.environ.get('CL98_R5W_ONLY_LABELS', '').split('|')))
    base = Path(tempfile.mkdtemp(prefix='r5wmut'))
    copy = base / 'm'
    make_copy(copy)
    controls = {}
    groups = sorted({m[4] for m in M if m[4] != 'skip' and (not only or m[4] in only)})
    for group in groups:
        code, doc = run_tests(copy, group, base / 'o.json')
        controls[group] = {'exit': code, 'failed': doc and doc['failed'], 'failures': doc and doc['failures'][:3]}
    results = []
    for label, name, old, new, group in M:
        if group not in groups or (labels and label not in labels):
            continue
        make_copy(copy)
        src = (copy / name).read_bytes().decode('utf-8')
        if src.count(old) != 1:
            results.append({'mutation': label, 'file': name, 'group': group, 'caught': False, 'problem': 'pattern occurs %d times' % src.count(old)})
            print(ascii(label), 'PATTERN', src.count(old), flush=True)
            continue
        (copy / name).write_bytes(src.replace(old, new).encode('utf-8'))
        (base / 'o.json').write_text('')
        code, doc = run_tests(copy, group, base / 'o.json')
        clean = controls[group]['exit'] == 0 and controls[group]['failed'] == 0
        caught = clean and code != 0 and (code == 'timeout' or (doc is not None and doc['failed'] > 0))
        results.append({'mutation': label, 'file': name, 'group': group, 'caught': caught, 'exit': code, 'control_clean': clean, 'first_failures': doc and [c['check'] for c in doc['failures'][:3]]})
        print(ascii(label), 'caught' if caught else 'NOT CAUGHT', code, flush=True)
    missed = [r for r in results if not r['caught']]
    Path(sys.argv[1]).write_text(json.dumps({'controls': controls, 'total': len(results), 'caught': len(results) - len(missed), 'not_caught': missed, 'results': results}, indent=1, ensure_ascii=False), encoding='utf-8')
    print('controls', {k: (v['exit'], v['failed']) for k, v in controls.items()})
    print('%d mutations, %d caught, %d not caught' % (len(results), len(results) - len(missed), len(missed)))
    shutil.rmtree(base, ignore_errors=True)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
