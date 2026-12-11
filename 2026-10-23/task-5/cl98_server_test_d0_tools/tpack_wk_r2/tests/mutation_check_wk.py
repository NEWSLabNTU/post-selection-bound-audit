"""CL v0.98 WK mutation check, Linux side: each mutation is one defect put into a private copy of the tool; the fixture tests (test_remote_wk.py, test_remote_rb.py) must catch it.  The control copy, unchanged, must pass.  Inside the private tmpfs: tests/run_wsl.sh mutation_check_wk.py <out-json> [name part ...]
A test run's output goes to a file: a run that stops early can leave a process holding a pipe open, and nothing here waits on a pipe.  The parts that need real numpy and torch are in mutation_local_wk.py, on the Windows side."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

REAL = Path(__file__).resolve().parent.parent
FILES = ('APPROVAL_NOTE_CL_v0_98_WK_r2_local.md', 'job_wk.py', 'remote_wk_start.py', 'run_wk.py', 'run_wk_status.py', 'wk_cpu.py', 'make_wk_window.py', 'job_rb.py', 'remote_rb_start.py', 'run_rb.py', 'run_rb_status.py', 'make_rb_inputs.py')
J, S, R, T, JB, SB = 'job_wk.py', 'remote_wk_start.py', 'run_wk.py', 'run_wk_status.py', 'job_rb.py', 'remote_rb_start.py'
WK, RB = 'test_remote_wk.py', 'test_remote_rb.py'
MUTATIONS = [
    # B1: a segment that fails takes its tier out, and only that
    ('a B1 failure stops the job', J, "    if stop or (why and step['role'] != 'b1'):\n", "    if why:\n", [(WK, 'select')]),
    ('a disturbed segment keeps its tier', J, "        if disturbed:\n            tier.append('seen sharing the card')\n", "", [(WK, 'select')]),
    ('others in a sample not seen', J, "    disturbed = bool(sampler.others) or ", "    disturbed = ", [(WK, 'select')]),
    ('a worker on the card counted as another process', J, "others = [f for f in apps if f[0] == self.card_uuid and f[1] not in ours]", "others = [f for f in apps if f[0] == self.card_uuid and f[1] != str(pid)]", [(WK, 'select')]),
    ('untimed segment keeps its tier', J, "        if timing is None or timing.get('timing') != 'usable':\n            tier.append", "        if False:\n            tier.append", [(WK, 'select')]),
    ('a broken timing row still timed', J, "    if problems:\n        return dict(out, timing='not usable', timing_problems=problems[:20])\n    first = ", "    first = ", [(WK, 'select')]),
    ('warm-up not left out', J, "    timed = rows[PAYLOAD['window']['warmup']:]\n", "    timed = rows\n", [(WK, 'full')]),
    ('exposure order not compared', J, "        if seen != order:\n", "        if False:\n", [(WK, 'select')]),
    ('exposure compared as a set', J, "        if seen != order:\n", "        if set(seen) != set(order):\n", [(WK, 'select')]),
    ('loss not checked finite', J, "        if not math.isfinite(value):\n            problems.append('epoch %r batch %r: loss is %r' % (r.get('epoch'), r.get('batch_idx'), value))\n            break\n", "", [(WK, 'select')]),
    ('loader workers not read', J, " or sampler.get('num_workers') != workers", "", [(WK, 'select')]),
    ('dataset manifest not compared', J, "    if built.get('manifest_sha256') != PAYLOAD['manifest_sha256'] or built.get('samples') != ROOT['h_count']:\n", "    if False:\n", [(WK, 'select')]),
    ('memory peaks not required', J, "if len(peaks) != 1 or type(peaks[0].get('max_memory_allocated')) is not int or type(peaks[0].get('max_memory_reserved')) is not int:", "if False:", [(WK, 'select')]),
    # memory and M
    ('M from MemTotal only', J, "'m_twice_kib': min(found['MemTotal'], found['MemAvailable'])", "'m_twice_kib': found['MemTotal']", [(WK, 'memory')]),
    ('M from MemAvailable only', J, "'m_twice_kib': min(found['MemTotal'], found['MemAvailable'])", "'m_twice_kib': found['MemAvailable']", [(WK, 'memory')]),
    ('M not applied', J, "        elif 2 * peak > m_twice:\n", "        elif False:\n", [(WK, 'memory')]),
    ('M taken as the whole reading', J, "        elif 2 * peak > m_twice:\n", "        elif peak > m_twice:\n", [(WK, 'memory')]),
    ('RSS in place of PSS', J, "value, basis = (tree['pss_sum_kib'], 'pss') if tree['pss_sum_kib'] is not None else (tree['rss_sum_kib'], 'rss_substitute')", "value, basis = (tree['rss_sum_kib'], 'rss_substitute')", [(WK, 'full')]),
    ('the tree not followed', J, "            todo.extend(children.get(pid, []))\n", "            pass\n", [(WK, 'full')]),
    ('meminfo never read', J, "    if step.get('read_meminfo') and ctx['meminfo'] is None:\n", "    if False:\n", [(WK, 'full')]),
    ('meminfo trusts the reported size again', J, "    data = read_to_end(path, TEXT_CAP)\n", "    data, _meta = bounded_read(path, TEXT_CAP)\n", [(WK, 'full')]),
    # the rule
    ('the most workers chosen', J, "        selected = min(w for w in left if rate[w] * den >= best * num)\n", "        selected = max(w for w in left if rate[w] * den >= best * num)\n", [(WK, 'full')]),
    ('the best chosen, not the fewest near it', J, "        selected = min(w for w in left if rate[w] * den >= best * num)\n", "        selected = max(left, key=lambda w: rate[w])\n", [(WK, 'full')]),
    ('the ratio turned round', J, "rate[w] * den >= best * num", "rate[w] * num >= best * den", [(WK, 'full')]),
    ('a disqualified tier counted', J, "    left = [w for w in PAYLOAD['tiers'] if rows[w]['qualified']]\n", "    left = [w for w in PAYLOAD['tiers'] if rows[w]['timed_s']]\n", [(WK, 'select')]),
    ('no candidate goes on', J, "    if selected is None:\n        ctx['end'] = {'state': 'no_candidate'", "    if selected is None and False:\n        ctx['end'] = {'state': 'no_candidate'", [(WK, 'select')]),
    ('the baseline is always tier 0', J, "    ctx['baseline'] = 'wk-b2b-w0' if selected == 0 else 'wk-b2b-sel'\n", "    ctx['baseline'] = 'wk-b2b-w0'\n", [(WK, 'full')]),
    ('tier 0 chosen still runs B2b-sel', J, "    if step.get('skip_if_selected') is not None and ctx['selected'] == step['skip_if_selected']:\n        emit('step_result', id=step['id'], kind='run'", "    if False:\n        emit('step_result', id=step['id'], kind='run'", [(WK, 'select')]),
    # B2a, B2b, B3
    ('B2a difference ignored', J, "            if first_difference:\n", "            if False:\n", [(WK, 'stop')]),
    ('B2a consumer problems ignored', J, "        why.extend(report['problems'][:20])\n    facts = ", "    facts = ", [(WK, 'stop')]),
    ('B2a workers not checked', J, "    if not why and facts.get('workers') != step['workers']:\n", "    if False:\n", [(WK, 'stop')]),
    ('B2a with the card visible', J, "    env.update(PAYLOAD['cpu_env'])\n    return env\n", "    return env\n", [(WK, 'full')]),
    ('compare differences ignored', J, "    elif differences:\n        why.append('%d differences' % len(differences))\n", "", [(WK, 'stop')]),
    ('the order compare skipped', J, "'compare': do_compare, 'select': do_select}", "'compare': lambda s, c: True, 'select': do_select}", [(WK, 'full')]),
    ('a disturbed run after B1 goes on', J, "    if disturbed and step['role'] != 'b1':\n", "    if False:\n", [(WK, 'stop')]),
    ('a failed run after B1 goes on', J, "    if stop or (why and step['role'] != 'b1'):\n", "    if stop:\n", [(WK, 'stop')]),
    ('the environment table not read', J, "    if len(matched) != wanted or unmatched or unused:\n", "    if False:\n", [(WK, 'stop')]),
    # limits and the card
    ('the run phase not applied to a run', J, "    limit = time_left(ctx)\n", "    limit = PAYLOAD['wait']['limit']\n", [(WK, 'stop')]),
    ('a wait that passes goes on', J, "    if rc is None:\n        stop.append(", "    if False:\n        stop.append(", [(WK, 'stop')]),
    ('path B: busy starts', J, "START_STATES = {'idle': 'A'}", "START_STATES = {'idle': 'A', 'occupied_wait': 'B'}", [(WK, 'card')]),
    ('the ledger not read before a run', J, "        problems = ledger_problems(run)\n", "        problems = []\n", [(WK, 'card')]),
    ('an own process on the card waits', J, "        stops.setdefault('own_process', []).append(", "        processes.append(", [(WK, 'card')]),
    # the start
    ('start: floor ignored', S, "if type(free) is not int or free - status.get('inflight_unwritten_bytes', 0) - total - LEDGER['deploy_ceiling_bytes'] < LEDGER['floor_bytes']:", "if False:", [(WK, 'refuse')]),
    ('start: cap ignored', S, "    if stage and need > LEDGER['cap_bytes']:\n", "    if False:\n", [(WK, 'refuse')]),
    ('start: input batch unchecked', S, "    if (known.get(ROOT['acceptance_task_id']) or {}).get('state') != ROOT['acceptance_state']:\n", "    if False:\n", [(WK, 'refuse')]),
    ('start: key count unchecked', S, "    if len(keys) != root['h_count'] or len(set(keys)) != len(keys):\n", "    if False:\n", [(WK, 'refuse')]),
    ('start: window not written', S, "        written = write_read_back(DDIR + '/' + spec['dir'] + name, data)\n", "        written = write_read_back(DDIR + '/' + spec['dir'] + name, b'[1, 2]\\n' if name == 'wk_window_indices.json' else data)\n", [(WK, 'full')]),
    ('status: logs not listed', T, "'log_ids': [s['id'] for s in R.STEPS if 'id' in s]", "'log_ids': []", [(WK, 'full')]),
    ('plan: tier 8 left out of B1', R, "B1_ORDER = ((0, 'f'), (2, 'f'), (4, 'f'), (8, 'f'), (8, 'r'), (4, 'r'), (2, 'r'), (0, 'r'))", "B1_ORDER = ((0, 'f'), (2, 'f'), (4, 'f'), (4, 'f'), (4, 'r'), (4, 'r'), (2, 'r'), (0, 'r'))", [(WK, 'full')]),
    ('plan: the window for the 805 runs', R, "('wk-b2b-w0', 'B2b', RESERVATION, 2, 0, 't7')", "('wk-b2b-w0', 'B2b', RESERVATION, 2, 0, 'window')", [(WK, 'full')]),
    # A: the read-back job
    ('rb: the T8 tree not compared', JB, "    if tree != want:\n", "    if False:\n", [(RB, 'stop')]),
    ('rb: a list not hashed', JB, "        if got != root['file_list_sha256']:\n", "        if False:\n", [(RB, 'stop')]),
    ('rb: inputs problems go on', JB, "    if problems:\n        finish({'state': 'stopped_input'", "    if problems and False:\n        finish({'state': 'stopped_input'", [(RB, 'stop')]),
    ('rb: the saved step not checked', JB, "    if meta.get('epoch_completed') != 1 or meta.get('at_epoch_boundary') is not True or state.get('global_step') != INPUTS['steps'] or meta.get('global_step') != INPUTS['steps']:\n", "    if False:\n", [(RB, 'stop')]),
    ('rb: Lightning epoch taken for the completed epoch', JB, "    if meta.get('epoch_completed') != 1 or", "    if state.get('epoch') != 1 or", [(RB, 'full')]),
    ('rb: RNG sources not checked', JB, "    if state.get('rng_sources') != sorted(INPUTS['rng_sources']):\n", "    if False:\n", [(RB, 'stop')]),
    ('rb: the replay not checked', JB, "    if order.get('replayed') is not True or order.get('order_equal') is not True or order.get('samples') != INPUTS['samples'] or order.get('roots') != len(INPUTS['roots']):\n", "    if False:\n", [(RB, 'stop')]),
    ('rb: the read-back\'s own problems ignored', JB, "    why.extend(report['problems'][:20])\n", "", [(RB, 'stop')]),
    ('rb: its exit ignored', JB, "    elif rc != 0:\n        why.append('returned %r' % (rc,))\n", "", [(RB, 'stop')]),
    ('rb: on the card ignored', JB, "    if seen['on_card_count']:\n", "    if False:\n", [(RB, 'stop')]),
    ('rb: a changed root ignored', JB, "    if not unchanged:\n", "    if False:\n", [(RB, 'stop')]),
    ('rb: the card visible', JB, "    env.update(PAYLOAD['cpu_env'])\n", "", [(RB, 'full')]),
    ('rb: a wait that passes reads as a stop', JB, "    if rc is None:\n        finish({'state': 'wait_limit_passed'", "    if False:\n        finish({'state': 'wait_limit_passed'", [(RB, 'stop')]),
    ('rb start: T8 running unchecked', SB, "    if running:\n        problems.append('the T8 job %d is still running' % T8['pid'])\n", "", [(RB, 'refuse')]),
    ('rb start: a reused PID read as T8', SB, "        running = ticks == T8['start_ticks']\n", "        running = True\n", [(RB, 'refuse')]),
    ('rb start: T8 records unchecked', SB, "        if data is None or meta['sha256'] != spec['sha256']:\n", "        if False:\n", [(RB, 'refuse')]),
    ('rb start: T8 file sizes unchecked', SB, "            ok = stat.S_ISREG(s.st_mode) and s.st_size == f['size']\n", "            ok = stat.S_ISREG(s.st_mode)\n", [(RB, 'refuse')]),
    ('rb start: the T8 row unchecked', SB, "    if len(t8) != 1 or t8[0].get('state') != 'COMMITTED' or t8[0].get('token') != LEDGER['t8_token'] or t8[0].get('output_root') != T8['root']:\n", "    if False:\n", [(RB, 'refuse')]),
    ('rb start: the token unchecked', SB, " or t8[0].get('token') != LEDGER['t8_token']", "", [(RB, 'refuse')]),
    ('rb start: floor ignored', SB, "if type(free) is not int or free - status.get('inflight_unwritten_bytes', 0) - LEDGER['deploy_ceiling_bytes'] < LEDGER['floor_bytes']:", "if False:", [(RB, 'refuse')]),
]


def run_tests(under, targets):
    env = dict(os.environ)
    env['CL98_WK_UNDER_TEST'] = str(under)
    env['CL98_WK_FAIL_FAST'] = '1'
    rc = 0
    for script, group in targets:
        with tempfile.TemporaryDirectory() as tmp:
            argv = [sys.executable, '-B', '-I', str(REAL / 'tests' / script), tmp + '/o.json', group]
            with open(tmp + '/out.txt', 'wb') as out:
                proc = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=out, stderr=out, env=env, cwd=str(under), start_new_session=True)
                try:
                    code = proc.wait(timeout=600)
                except subprocess.TimeoutExpired:
                    code = 'timeout'
                    os.killpg(proc.pid, 9)  # this run's own fixture, inside this private namespace
                    proc.wait()
            if code != 0:
                return code
    return rc


def main():
    out = Path(sys.argv[1])
    wanted = sys.argv[2:]
    results = []
    base = Path(tempfile.mkdtemp(dir='/tmp'))
    control = base / 'control'
    control.mkdir()
    for name in FILES:
        shutil.copy(REAL / name, control / name)
    t0 = time.time()
    env = dict(os.environ, CL98_WK_UNDER_TEST=str(control))
    control_rc = 0
    for script in (WK, RB):
        with tempfile.TemporaryDirectory() as tmp:
            with open(tmp + '/out.txt', 'wb') as o:
                code = subprocess.Popen([sys.executable, '-B', '-I', str(REAL / 'tests' / script), tmp + '/o.json'], stdin=subprocess.DEVNULL, stdout=o, stderr=o, env=env, cwd=str(control)).wait()
            control_rc = control_rc or code
    print('control', control_rc, round(time.time() - t0, 1), flush=True)
    for i, (name, fname, old, new, targets) in enumerate(MUTATIONS):
        if wanted and not any(w in name for w in wanted):
            continue
        under = base / ('m%03d' % i)
        under.mkdir()
        for f in FILES:
            shutil.copy(REAL / f, under / f)
        src = (under / fname).read_text(encoding='utf-8')
        if src.count(old) != 1:
            results.append({'name': name, 'file': fname, 'caught': False, 'state': 'did not apply: %d matches' % src.count(old)})
            print('NOT APPLIED', name, src.count(old), flush=True)
            continue
        (under / fname).write_text(src.replace(old, new), encoding='utf-8')
        t1 = time.time()
        rc = run_tests(under, targets)
        results.append({'name': name, 'file': fname, 'targets': targets, 'caught': rc != 0, 'exit': rc, 'seconds': round(time.time() - t1, 1)})
        print('caught' if rc != 0 else 'SURVIVED', name, rc, round(time.time() - t1, 1), flush=True)
        out.write_text(json.dumps({'control_exit': control_rc, 'total': len(results), 'not_caught': [r['name'] for r in results if not r['caught']], 'results': results}, ensure_ascii=False, indent=1), encoding='utf-8')
        shutil.rmtree(under, ignore_errors=True)
    out.write_text(json.dumps({'control_exit': control_rc, 'total': len(results), 'not_caught': [r['name'] for r in results if not r['caught']], 'seconds': round(time.time() - t0, 1), 'results': results}, ensure_ascii=False, indent=1), encoding='utf-8')
    print(json.dumps({'control_exit': control_rc, 'total': len(results), 'not_caught': [r['name'] for r in results if not r['caught']]}, ensure_ascii=False))
    return 0 if control_rc == 0 and all(r['caught'] for r in results) else 1


if __name__ == '__main__':
    raise SystemExit(main())
