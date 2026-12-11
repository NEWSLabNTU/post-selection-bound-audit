"""CL v0.98 T8 mutation check: each mutation is one defect put into a private copy of the tool; the fixture tests must catch it.  The control copy, unchanged, must pass.  Inside the private tmpfs: tests/run_wsl.sh mutation_check_t8.py <out-json> [name part ...]
A test run's output goes to a file: a run that stops early can leave a process holding a pipe open, and nothing here waits on a pipe.  The read-back step needs real numpy and torch: mutation_readback_t8.py covers it on the Windows side."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

REAL = Path(__file__).resolve().parent.parent
FILES = ('job_t8.py', 'remote_t8_start.py', 'run_t8.py', 'run_t8_status.py', 't8_readback.py', 'RUN_CONFIG_TEMPLATE_T8.json')
J, S, R, T = 'job_t8.py', 'remote_t8_start.py', 'run_t8.py', 'run_t8_status.py'
MUTATIONS = [
    # the acceptance of the epoch
    ('step order not read', J, "if [(r.get('epoch'), r.get('batch_idx')) for r in steps] != [(1, b) for b in range(per_epoch)]:", "if False:", ['stop']),
    ('loss not checked finite', J, "        if not math.isfinite(value):\n            problems.append('batch %r: loss is %r' % (r.get('batch_idx'), value))\n            break\n", "", ['stop']),
    ('loss width fixed to 4', J, "struct.unpack({4: '<f', 8: '<d'}[len(raw)], raw)", "struct.unpack('<f', raw)", ['full']),
    ('tail not compared', J, "if [r.get('indices_count') for r in steps] != [batch] * (per_epoch - 1) + [tail or batch]:", "if False:", ['stop']),
    ('exposure rows not read', J, "if [(r.get('epoch'), r.get('batch_idx'), r.get('global_step'), r.get('rank')) for r in rows] != [(1, b, b, 0) for b in range(per_epoch)]:", "if False:", ['stop']),
    ('exposure count not compared', J, "    if len(seen) != n:\n", "    if False:\n", ['stop']),
    ('exposure order not compared', J, "    if seen != list(range(n)):\n", "    if False:\n", ['stop']),
    ('exposure compared as a set', J, "    if seen != list(range(n)):\n", "    if set(seen) != set(range(n)):\n", ['stop']),
    ('manifest not against the frozen one', J, "    if sorted(lines) != sorted(frozen):\n", "    if False:\n", ['stop']),
    ('manifest length not read', J, "    if len(lines) != PAYLOAD['samples'] or len(frozen) != PAYLOAD['samples']:\n", "    if False:\n", ['stop']),
    ('root order not read', J, "    if order != [r['root_id'] for r in ROOTS]:\n", "    if False:\n", ['stop']),
    ('sampler not read', J, "if not str(sampler.get('sampler_class')).endswith('SequentialSampler') or sampler.get('batch_size') != batch or sampler.get('loader_drop_last') is not False or sampler.get('num_workers') != PAYLOAD['common']['load_num_workers']:", "if False:", ['stop']),
    ('drop_last not read', J, " or sampler.get('loader_drop_last') is not False", "", ['stop']),
    ('trace not read', J, "if trace.get('problems') != [] or [c.get('length') for c in calls] != [r['h_count'] for r in ROOTS]:", "if False:", ['stop']),
    ('seed gap not read', J, "if not calls or seeded.get('seed') != PAYLOAD['common']['seed'] or seeded.get('numpy_state_sha256') != trace.get('numpy_state_before_build') or calls[0].get('state_before') != trace.get('numpy_state_before_build'):", "if False:", ['stop']),
    ('dataset size not read', J, "    if built.get('samples') != PAYLOAD['samples']:\n", "    if False:\n", ['stop']),
    ('epochs not read', J, "    if end.get('completed_epochs') != 1 or end.get('saved_epochs') != [1]:\n", "    if False:\n", ['stop']),
    ('trainer not read', J, "    if (by.get('trainer_resolved') or [{}])[0].get('problems') != []:\n", "    if False:\n", ['stop']),
    ('allocator limit allowed', J, "    if limits:\n", "    if False:\n", ['stop']),
    ('peaks not required', J, "if len(peaks) != 1 or type(peaks[0].get('max_memory_allocated')) is not int or type(peaks[0].get('max_memory_reserved')) is not int:", "if False:", ['stop']),
    ('lineage start not read', J, "if len(starts) != 1 or starts[0].get('manifest_sha256') != manifest_sha or starts[0].get('resume_origin') is not None:", "if False:", ['stop']),
    ('lineage completion not read', J, "if len(done) != 1 or done[0].get('epoch') != 1 or done[0].get('global_step') != math.ceil(PAYLOAD['samples'] / PAYLOAD['batch']) or done[0].get('prev_same_branch') is not None:", "if not done:", ['stop']),
    ('checkpoint SHA not read', J, "    if hash_file(row['checkpoint_path']) != row['checkpoint_sha256']:\n", "    if False:\n", ['stop']),
    ('budget rows not read', J, "if [r for r in rows if r.get('event') in ('after_save', 'post_complete') and r.get('passed') is not True]:", "if False:", ['stop']),
    ('no post-complete not read', J, "if not [r for r in rows if r.get('event') == 'post_complete' and r.get('epoch') == 1]:", "if False:", ['stop']),
    ('reservation not compared', J, "    if used and max(used) > run['reservation']:\n", "    if False:\n", ['stop']),
    ('settlement not read', J, "if not settlement.get('artifact_id') or type(settlement.get('committed_bytes')) is not int or settlement['committed_bytes'] > run['reservation']:", "if False:", ['stop']),
    ('manifest SHA in events not compared', J, "        if built != (record['identity']['facts'] or {}).get('manifest_sha256'):\n", "        if False:\n", ['stop']),
    ('coverage tail not compared', J, "        if tail != want_tail:\n", "        if False:\n", ['stop']),
    ('environment table not read', J, "    if len(matched) != wanted or unmatched or unused:\n", "    if False:\n", ['stop']),
    # the run and its stops
    ('acceptance not applied', J, "        more, record, origin, start = acceptance(run, report)\n        why.extend(more)\n", "        more, record, origin, start = acceptance(run, report)\n", ['stop']),
    ('disturbed ignored', J, "    if disturbed:\n        ctx['end']", "    if False:\n        ctx['end']", ['card']),
    ('others in a sample not seen', J, "disturbed = bool(sampler.others) or ", "disturbed = ", ['card']),
    ('someone after the run not seen', J, " or bool(after['processes'] and after['state'] == 'occupied_wait')", "", ['card']),
    ('oom not told apart', J, "'state': 'stopped_oom' if oom else 'stopped_step'", "'state': 'stopped_step'", ['stop']),
    ('rc ignored', J, "    elif rc != step['expect']:\n", "    elif False:\n", ['stop']),
    ('no report accepted', J, "    if rc == 0 and report is None:\n", "    if False:\n", ['stop']),
    ('a wait that passes goes on', J, "    if rc is None:\n        why.append('wait limit passed; the process is left as it is and may still be running')\n", "", ['stop']),
    ('path B: busy with room starts', J, "START_STATES = {'idle': 'A'}", "START_STATES = {'idle': 'A', 'occupied_wait': 'B'}", ['card']),
    ('memory unknown stops', J, "    return True\n\n\ndef do_readback", "    if memory['memory'] == 'unknown':\n        return False\n    return True\n\n\ndef do_readback", ['card']),
    ('timing made a pass condition', J, "    measured = measure(report, listing, clock) if rc == 0 and report else None\n", "    measured = measure(report, listing, clock) if rc == 0 and report else None\n    if measured and measured.get('timing_problems'):\n        why.append('timing')\n", ['stop']),
    ('figures from a broken record', J, "    if problems:\n        return dict(out, timing='not usable', timing_problems=problems[:20])\n", "", ['stop']),
    ('clocks not lined up', J, "if not clock['started_perf_s'] <= first <= last or clock['seen_ended_perf_s'] is None or last > clock['seen_ended_perf_s']:", "if False:", ['stop']),
    ('read-back skipped', J, "'run': do_run, 'readback': do_readback}[step['kind']](step, ctx)", "'run': do_run, 'readback': lambda s, c: True}[step['kind']](step, ctx)", ['full', 'stop']),
    ('read-back problems ignored', J, "    elif report['problems']:\n        why.extend(report['problems'][:20])\n", "", ['stop']),
    ('read-back exit ignored', J, "    if rc != 0:\n        why.append('returned %r' % (rc,))\n    if report is None or 'problems' not in report:", "    if report is None or 'problems' not in report:", ['stop']),
    ('read-back silence accepted', J, "    if report is None or 'problems' not in report:\n        why.append('no result')\n    elif", "    if report is None or 'problems' not in report:\n        pass\n    elif", ['stop']),
    ('no ledger reading after', J, "    ledger_after(run)\n", "", ['full']),
    ('ledger not read before', J, "        problems = ledger_problems(run)\n", "        problems = []\n", ['card']),
    # the config rule
    ('two epochs', R, "RUNS = (('t8-full', 'T8', RESERVATION, 1),)", "RUNS = (('t8-full', 'T8', RESERVATION, 2),)", ['full']),
    ('a second run', R, "RUNS = (('t8-full', 'T8', RESERVATION, 1),)", "RUNS = (('t8-full', 'T8', RESERVATION, 1), ('t8-b', 'T8', RESERVATION, 1))", ['local']),
    ('the T7 log reserve', R, "'budget_log_reserve_bytes': 320 * MIB", "'budget_log_reserve_bytes': 64 * MIB", ['full']),
    ('a filled F field', J, "    for name, value in values.items():\n        doc['fields'][name]['value'] = value\n", "    values['first_seed_lineage_sha256'] = None\n    for name, value in values.items():\n        doc['fields'][name]['value'] = value\n", ['full']),
    ('an allocator limit', R, "'gpu_allocator_limit_mib': None", "'gpu_allocator_limit_mib': 4096", ['full']),
    ('high precision', R, "'float32_matmul_precision': 'medium'", "'float32_matmul_precision': 'highest'", ['full']),
    ('shuffle on', R, "'train_shuffle': False", "'train_shuffle': True", ['full']),
    ('drop last on', R, "'drop_last': False", "'drop_last': True", ['full']),
    ('a root truncated', J, "'max_data_num': None, 'starting_frame': 0} for r in ROOTS]", "'max_data_num': r['h_count'] - 1, 'starting_frame': 0} for r in ROOTS]", ['full']),
    ('the last root left out', J, "'max_data_num': None, 'starting_frame': 0} for r in ROOTS],", "'max_data_num': None, 'starting_frame': 0} for r in ROOTS[:-1]],", ['full']),
    ('index list not whole', R, "    return json_bytes(list(range(n)))\n", "    return json_bytes(list(range(n - 1)))\n", ['full']),
    ('index list out of order', R, "    return json_bytes(list(range(n)))\n", "    return json_bytes(list(reversed(range(n))))\n", ['full']),
    # the start
    ('start: a root unchecked in the ledger', S, "if len(found) != 1 or found[0].get('state') != root['ledger_state'] or found[0].get('output_root') != root['h5_dir']:", "if False:", ['refuse']),
    ('start: ledger path unchecked', S, " or found[0].get('output_root') != root['h5_dir']:", ":", ['refuse']),
    ('start: floor ignored', S, "if type(free) is not int or free - status.get('inflight_unwritten_bytes', 0) - total - LEDGER['deploy_ceiling_bytes'] < LEDGER['floor_bytes']:", "if False:", ['refuse']),
    ('start: count unchecked', S, "if len(keys) != root['h_count'] or len(set(keys)) != len(keys):", "if False:", ['refuse']),
    ('start: key form unchecked', S, "        if bad:\n", "        if False:\n", ['refuse']),
    ('start: keys in two roots unchecked', S, "        if shared:\n", "        if False:\n", ['refuse']),
    ('start: h5 path unchecked', S, "if opens != {root['h5_dir'] + '/0.h5'}:", "if False:", ['refuse']),
    ('start: file list SHA unchecked', S, "if meta['sha256'] != root['file_list_sha256']:", "if False:", ['refuse']),
    ('start: N unchecked', S, "    if len(lines) != PAYLOAD['samples']:\n", "    if False:\n", ['refuse']),
    ('start: index SHA unchecked', S, "    if sha(data) != spec['sha256']:\n        raise Refused('the index list made from the rule differs from its bound SHA')\n", "", ['refuse']),
    ('start: index list not written', S, "    frozen_sha['segment_indices.json'] = write_read_back(DDIR + '/frozen/segment_indices.json', segment_indices())\n", "", ['full']),
    ('start: frozen record one root', S, "for r in ROOTS]}\n    record_bytes", "for r in ROOTS[:1]]}\n    record_bytes", ['full']),
    ('start: not its own session', S, "start_new_session=True", "start_new_session=False", ['card']),
    # the local table and judgement
    ('table: freeze not required', R, "    if not freeze.get('path') or not SHA_RE.match(str(freeze.get('sha256'))):\n", "    if False:\n", ['local']),
    ('table: pending fields pass', R, "        if missing:\n", "        if False:\n", ['local']),
    ('table: N not compared', R, "    if total != N_SAMPLES:\n", "    if False:\n", ['local']),
    ('table: r2 not compared', R, "if roots and not any(str(r.get('root_id')).endswith('-0003-autobot-full-r2') for r in roots):", "if False:", ['local']),
    ('table: residual state passes', R, "if (r['ledger_state'], r['acceptance_state']) not in (('COMMITTED', 'COMMITTED'), ('CLOSED_RESIDUAL', 'ACCEPTED')):", "if False:", ['local']),
    ('runner: stdin made with no final table', R, "    if not final.is_file():\n        raise ValueError(", "    if False:\n        raise ValueError(", ['local']),
    ('status: another file set', T, "RECORD_NAMES = ('reservation.json', 'RUN_LINEAGE.jsonl', 'run_record.json', 'run_events.jsonl', 'step_log_rank0.jsonl', 'exposure_rank0.jsonl',", "RECORD_NAMES = ('reservation.json', 'RUN_LINEAGE.jsonl', 'run_record.json', 'run_events.jsonl', 'step_log_rank0.jsonl',", ['full']),
    ('status: logs not listed', T, "'log_ids': [s['id'] for s in R.STEPS]", "'log_ids': []", ['full']),
]


def run_tests(under, groups):
    env = dict(os.environ)
    env['CL98_T8_UNDER_TEST'] = str(under)
    rc = 0
    for group in groups:
        with tempfile.TemporaryDirectory() as tmp:
            argv = [sys.executable, '-B', '-I', str(REAL / 'tests' / 'test_remote_t8.py'), tmp + '/o.json', group]
            with open(tmp + '/out.txt', 'wb') as out:
                proc = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=out, stderr=out, env=env, cwd=str(under), start_new_session=True)
                try:
                    code = proc.wait(timeout=300)
                except subprocess.TimeoutExpired:
                    code = 'timeout'
                    os.killpg(proc.pid, 9)  # this run's own fixture, inside this private namespace
                    proc.wait()
            if code != 0:
                rc = code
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
    control_rc = run_tests(control, ['full', 'stop', 'card', 'refuse', 'local'])
    print('control', control_rc, round(time.time() - t0, 1), flush=True)
    for i, (name, fname, old, new, groups) in enumerate(MUTATIONS):
        if wanted and not any(w in name for w in wanted):
            continue
        under = base / ('m%03d' % i)
        under.mkdir()
        for f in FILES:
            shutil.copy(REAL / f, under / f)
        src = (under / fname).read_text(encoding='utf-8')
        if src.count(old) < 1:
            results.append({'name': name, 'file': fname, 'caught': False, 'state': 'did not apply'})
            print('NOT APPLIED', name, flush=True)
            continue
        (under / fname).write_text(src.replace(old, new), encoding='utf-8')
        t1 = time.time()
        rc = run_tests(under, groups)
        results.append({'name': name, 'file': fname, 'groups': groups, 'caught': rc != 0, 'exit': rc, 'seconds': round(time.time() - t1, 1)})
        print('caught' if rc != 0 else 'SURVIVED', name, rc, round(time.time() - t1, 1), flush=True)
        out.write_text(json.dumps({'control_exit': control_rc, 'total': len(results), 'not_caught': [r['name'] for r in results if not r['caught']], 'results': results}, ensure_ascii=False, indent=1), encoding='utf-8')
        shutil.rmtree(under, ignore_errors=True)
    out.write_text(json.dumps({'control_exit': control_rc, 'total': len(results), 'not_caught': [r['name'] for r in results if not r['caught']], 'seconds': round(time.time() - t0, 1), 'results': results}, ensure_ascii=False, indent=1), encoding='utf-8')
    print(json.dumps({'control_exit': control_rc, 'total': len(results), 'not_caught': [r['name'] for r in results if not r['caught']]}, ensure_ascii=False))
    return 0 if control_rc == 0 and all(r['caught'] for r in results) else 1


if __name__ == '__main__':
    raise SystemExit(main())
