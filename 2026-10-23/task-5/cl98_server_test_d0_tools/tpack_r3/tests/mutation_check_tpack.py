"""CL v0.98 T-pack: do the tests bite?  Each mutation weakens one defence in a temporary copy; the named group must then report a failed check, with an unchanged copy clean first.  A crash that reports no check does not count as caught.
Groups full and stops run on Linux (WSL) inside the private tmpfs:  tests/wsl_private_tmpfs.sh python3 -B -I tests/mutation_check_tpack.py <out-json> full stops
Group local runs on Windows:  python -B tests/mutation_check_tpack.py <out-json> local"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REAL = Path(__file__).resolve().parent.parent
RM, RN = 'remote_tpack.py', 'run_tpack.py'
ME, TC, EC, TE = 'make_entries.py', 'rev7/src/tpack_compare.py', 'rev7/src/entry_config.py', 'rev7/src/train_entry.py'
M = (
    ('D0 not required', RM, "    if not stage:\n        problems.append('stage %s is not in the ledger: D0 has not been done' % LEDGER['stage'])\n    elif", "    if not stage:\n        pass\n    elif", 'stops'),
    ('stage cap not compared', RM, "    elif stage.get('cap_bytes') != LEDGER['cap_bytes'] or stage.get('fixed_overhead_bytes') != LEDGER['fixed_overhead_bytes']:\n", "    elif False:\n", 'stops'),
    ('ACTIVE allowed', RM, "    if [r for r in rows if r.get('state') == 'ACTIVE']:\n", "    if False:\n", 'stops'),
    ('input batch state not read', RM, "    if (known.get(ROOT['acceptance_task_id']) or {}).get('state') != ROOT['acceptance_state']:\n", "    if False:\n", 'stops'),
    ('a used identity allowed', RM, "        if '%s:%s' % (LEDGER['stage'], run['id']) in known:\n", "        if False:\n", 'stops'),
    ('fewer matches allowed at T2', RM, "    if len(matched) != wanted or unmatched or unused:\n", "    if unmatched or unused:\n", 'stops'),
    ('unused entries allowed at T2', RM, "    if len(matched) != wanted or unmatched or unused:\n", "    if len(matched) != wanted or unmatched:\n", 'stops'),
    ('a record without the result allowed', RM, "        return 'the run record does not show the table result: %r' % (exc,)\n", "        return None\n", 'stops'),
    ('no room allowed', RM, "    if stage and stage.get('committed_bytes', 0) + stage.get('reserved_bytes', 0) + total > LEDGER['cap_bytes']:\n", "    if False:\n", 'stops'),
    ('cpu source problem not judged', RM, "        if problem:\n            problems.append('%s: %s' % (path, problem))\n", "", 'stops'),
    ('cpu guard not read', RM, "    if not int_guard(body[-2], arg):\n", "    if False:\n", 'stops'),
    ('cpu rebinding not read', RM, "    for node in body[:-2]:\n", "    for node in []:\n", 'stops'),
    ('accelerator parser not read', RM, "    if len(body) != 1 or not isinstance(body[0], ast.Return) or not isinstance(body[0].value, ast.Call) or not is_name(body[0].value.func, '_parse_cpu_cores') or len(body[0].value.args) != 1 or not is_name(body[0].value.args[0], arg):\n", "    if False:\n", 'stops'),
    ('parser import not read', RM, "    if not imported:\n", "    if False:\n", 'stops'),
    ('a syntax error passes', RM, "                problem = 'does not parse: %r' % (exc,)\n", "                problem = None\n", 'stops'),
    ('T3 order count not judged', RM, "        if problem:\n            why.append(problem)\n    if rc == 0 and report:\n", "    if rc == 0 and report:\n", 'stops'),
    ('float32 not highest', RN, "'float32_matmul_precision': 'highest', ", "'float32_matmul_precision': 'medium', ", 'full'),
    ('the cuBLAS value not asked for', RN, "GPU_ENV = {'PYTHONHASHSEED': '20261006', 'CUDA_VISIBLE_DEVICES': '0', 'CUBLAS_WORKSPACE_CONFIG': ':4096:8'}", "GPU_ENV = {'PYTHONHASHSEED': '20261006', 'CUDA_VISIBLE_DEVICES': '0'}", 'full'),
    ('the milestone check dropped', RN, "    {'kind': 'compare', 'id': 'cmp-t6-milestone', 'mode': 'milestone', 'left': 't6-whole', 'milestone': 10, 'steps_per_epoch': SAMPLES, 'gamma': 0.5, 'saved_state_epochs': [9, 10], 'final_epoch': 12},\n", "", 'full'),
    ('milestone: rate not compared', TC, "        if rate != want:\n", "        if False:\n", 'local'),
    ('milestone: steps not compared', TC, "    if [(r['epoch'], r.get('batch_idx')) for r in rows] != [(e, b) for e in range(1, spec['final_epoch'] + 1) for b in range(per_epoch)]:\n", "    if False:\n", 'local'),
    ('milestone: step count not compared', TC, "    if [r.get('global_step') for r in rows] != list(range(rows[0].get('global_step', 0), rows[0].get('global_step', 0) + len(rows))) if rows else True:\n", "    if False:\n", 'local'),
    ('milestone: scheduler state not compared', TC, "        if states[0].get('last_epoch') != want_state:\n", "        if False:\n", 'local'),
    ('milestone: batches not in order', TC, "    if [(r['epoch'], r.get('batch_idx')) for r in rows] != [(e, b) for e in range(1, spec['final_epoch'] + 1) for b in range(per_epoch)]:\n", "    if [r['epoch'] for r in rows] != [e for e in range(1, spec['final_epoch'] + 1) for _ in range(per_epoch)]:\n", 'local'),
    ('milestone: the r2 reading, last row of the epoch as a training row', TC, "        after_step = row.get('batch_idx') == per_epoch - 1\n", "        after_step = False\n", 'local'),
    ('milestone: last row state read as the epoch before', TC, "        want_state = row['epoch'] if after_step else row['epoch'] - 1\n", "        want_state = row['epoch'] - 1\n", 'local'),
    ('milestone: last row rate read as this epoch', TC, "        want = rate_of(row['epoch'] + 1 if after_step else row['epoch'])\n", "        want = rate_of(row['epoch'])\n", 'local'),
    ('milestone: saved epochs not read', TC, "    for epoch in spec['saved_state_epochs']:\n", "    for epoch in []:\n", 'local'),
    ('milestone: saved state not compared', TC, "        if row['last_epoch'] != [epoch] or row['lr_schedulers_last_epoch'] != [epoch]:\n", "        if False:\n", 'local'),
    ('milestone: saved scheduler state ignored, meta only', TC, "        if row['last_epoch'] != [epoch] or row['lr_schedulers_last_epoch'] != [epoch]:\n", "        if row['last_epoch'] != [epoch]:\n", 'local'),
    ('milestone: saved rate not compared', TC, "        if row['lr_after_step'] != [want.hex()] or row['lr_schedulers_last_lr'] != [[want]]:\n", "        if False:\n", 'local'),
    ('milestone: saved rate read as this epoch', TC, "        want = rate_of(epoch + 1)\n", "        want = rate_of(epoch)\n", 'local'),
    ('milestone: a missing saved epoch passes', TC, "        if len(found) != 1 or base is None:\n            differences.append({'path': 'saved_state', 'what': 'epoch %d: %d checkpoints' % (epoch, len(found))})\n            continue\n", "        if len(found) != 1 or base is None:\n            continue\n", 'local'),
    ('adapter value left at none', RN, "'multistep_lr_adapter': 'drop_verbose_keyword_v1'", "'multistep_lr_adapter': 'none'", 'local'),
    ('T2 not judged on the optimizer check', RN, ", 'check_optimizer': True}", "}", 'local'),
    ('the saved epochs not asked for', RN, "'saved_state_epochs': [9, 10], ", "'saved_state_epochs': [], ", 'local'),
    ('optimizer check not judged', RM, "    if step.get('check_optimizer') and rc == 0 and report:\n", "    if False:\n", 'stops'),
    ('a problem in the optimizer check passes', RM, "record.get('problems') != [] or ", "", 'stops'),
    ('another scheduler passes', RM, "record.get('scheduler_type') != PAYLOAD['scheduler_type'] or ", "", 'stops'),
    ('a scheduler on another optimizer passes', RM, "record.get('scheduler_bound_to_optimizer') is not True or ", "", 'stops'),
    ('a used optimizer passes', RM, " or record.get('optimizer_state_entries') != 0:\n", ":\n", 'stops'),
    ('no optimizer check passes', RM, "    if len(found) != 1:\n        return None, '%d optimizer checks in the run events' % len(found)\n", "    if len(found) != 1:\n        return None, None\n", 'stops'),
    ('milestone spec loses the lineage', RM, "        spec.update(lineage_a=left['lineage'], saved_state_epochs=step['saved_state_epochs'])\n", "        spec.update(saved_state_epochs=step['saved_state_epochs'])\n", 'full'),
    ('key count not judged', RM, "    if len(keys) != root['h_count'] or len(set(keys)) != len(keys):\n", "    if False:\n", 'stops'),
    ('key form not judged', RM, "    if bad:\n        problems.append('%d keys have another form", "    if False:\n        problems.append('%d keys have another form", 'stops'),
    ('an existing path allowed', RM, "            if exists_at_all(path):\n", "            if False:\n", 'stops'),
    ('identity not checked', RM, "    if (ident.get('user'), ident.get('hostname')) != (PAYLOAD['account'], PAYLOAD['hostname']):\n", "    if False:\n", 'stops'),
    ('deploy bytes not compared', RM, "            if sha(data) != spec['sha256']:\n                raise Refused('payload bytes of %s differ from the bound SHA' % name)\n", "", 'stops'),
    ('another return code accepted', RM, "    elif rc != step['expect']:\n        why.append('returned %r, expected %r' % (rc, step['expect']))\n    if rc == 0 and report is None:", "    if rc == 0 and report is None:", 'stops'),
    ('no report accepted', RM, "    if rc == 0 and report is None:\n        why.append('no report')\n", "", 'stops'),
    ('table result not judged at T2', RM, "        problem = environment_problem(report)\n        if problem:\n            why.append(problem)\n", "        problem = environment_problem(report)\n", 'stops'),
    ('parent change not judged', RM, "        if not unchanged:\n            why.append('the parent root changed')\n", "", 'stops'),
    ('a refused run may leave a root', RM, "    if exists_at_all(PAYLOAD['write_domain'] + '/' + run['id']):\n", "    if False:\n", 'stops'),
    ('a refusal may pass', RM, "    if rc != step['expect']:\n        why.append('returned %r, expected %r' % (rc, step['expect']))\n    if exists_at_all", "    if exists_at_all", 'stops'),
    ('compare difference ignored', RM, "    elif differences:\n        why.append('%d differences' % len(differences))\n", "", 'stops'),
    ('the group goes on after a failure', RM, "        if not ok:\n            s_gpu('nvidia_smi_after')\n", "        if False:\n            s_gpu('nvidia_smi_after')\n", 'stops'),
    ('the wait limit ends the process', RM, "    if rc is None:\n        rc = proc.poll()\n", "    if rc is None:\n        proc.terminate()\n        rc = proc.wait()\n", 'stops'),
    ('stdin inherited', RM, "        proc = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=out_fd,", "        proc = subprocess.Popen(argv, stdout=out_fd,", 'full'),
    ('the table left out of the configs', RN, "'approved_environment_exceptions': entries, ", "'approved_environment_exceptions': [], ", 'full'),
    ('gpu form on cpu', RN, "'devices': 1 if r[2] == 'cpu' else list(GPU_DEVICES), 'env'", "'devices': list(GPU_DEVICES), 'env'", 'full'),
    ('the parent lineage SHA left out', RM, "values.update(parent_roots=[{'root_id': step['parent'], 'path': parent['output_dir'], 'lineage_sha256': hash_file(parent['lineage'])}]", "values.update(parent_roots=[{'root_id': step['parent'], 'path': parent['output_dir'], 'lineage_sha256': ''}]", 'full'),
    ('checkpoints sent whole', RM, "            if name in RECORD_NAMES:\n", "            if True:\n", 'full'),
    ('rc 9 called a stop before runs', RN, "    elif any(r.get('returncode') == 9 and r.get('expected') != 9 for r in steps):\n        code = 9\n", "", 'stops'),
    ('long names again', RN, "    return '%s_%s' % (C.sha(remote_path.encode('utf-8'))[:16], base)\n", "    return remote_path.lstrip('/').replace('/', '__')\n", 'local'),
    ('a save failure crashes', RN, "        except OSError as exc:\n            row['error'] = repr(exc)\n", "        except ZeroDivisionError as exc:\n            row['error'] = repr(exc)\n", 'local'),
    ('read-back not compared', RN, "            row['saved'] = C.sha((files_dir / name).read_bytes()) == row['sha256']\n", "            row['saved'] = True\n", 'skip'),
    ('stated SHA not compared', RN, "        if stated is not None and stated != row['sha256']:\n", "        if False:\n", 'local'),
    ('a lost file not listed', RN, "problems + ['%s: content did not come back whole' % m for m in missing]", "problems", 'local'),
    ('an empty file lost', RN, "    entries.update({r['path']: (b'', r.get('sha256')) for r in rows if r.get('section') == 'retrieved_meta' and r.get('size') == 0})  # an empty file has no parts to join\n", "", 'local'),
    ('over the cap allowed', RN, "    if total > STAGE_CAP:\n        problems.append('reservations %d over the shared cap' % total)\n", "", 'skip'),
    ('entries: SHA not compared with the note', ME, "    if not issue['real_path'].endswith(path_end) or issue['sha256'] != digest:\n", "    if False:\n", 'local'),
    ('entries: versions not compared', ME, "            if (issue['version_attribute'], issue['metadata_version']) != (attribute, metadata):\n", "            if False:\n", 'local'),
    ('entries: version fields on outside_purelib', ME, "        if kind in entry_env.VERSION_KINDS:\n", "        if True:\n", 'local'),
    ('compare: learning rate not compared', TC, "    differences.extend(cr.compare_lr_scheduler_by_step(steps_a, steps_b, from_epoch=start))\n    if [r for r in lines(a, 'exposure_rank0.jsonl')", "    if [r for r in lines(a, 'exposure_rank0.jsonl')", 'skip'),
    ('compare: steps not compared', TC, "    if [r for r in steps_a if r['epoch'] >= start] != [r for r in steps_b if r['epoch'] >= start]:\n", "    if False:\n", 'skip'),
    ('compare: sequence not compared', TC, "    if [r for r in lines(a, 'exposure_rank0.jsonl') if r['epoch'] >= start] != [r for r in lines(b, 'exposure_rank0.jsonl') if r['epoch'] >= start]:\n", "    if False:\n", 'local'),
    ('compare: chain not compared', TC, "    if [r['epoch'] for r in chain] != list(range(1, final + 1)):\n", "    if False:\n", 'local'),
    ('compare: final state not compared', TC, "    differences.extend(cr.deep_compare(load(theirs[0]), load(finals[0]['checkpoint_path'])))\n", "", 'local'),
    ('compare: empty range passes', TC, "    if not any(r['epoch'] >= start for r in steps_b):\n", "    if False:\n", 'local'),
    ('config: gpu integer accepted', EC, "        elif not (isinstance(devices, list) and len(devices) == 1):\n", "        elif False:\n", 'local'),
    ('config: cpu list accepted', EC, "            if not (type(devices) is int and devices == 1):\n", "            if False:\n", 'local'),
)


def run_tests(copy, group, out):
    env = dict(os.environ, CL98_TPACK_UNDER_TEST=str(copy), PYTHONDONTWRITEBYTECODE='1', PYTHONIOENCODING='utf-8')
    if group == 'local':
        argv = [sys.executable, '-B', '-W', 'ignore', str(REAL / 'tests' / 'test_run_tpack.py'), str(out)]
    else:
        argv = [sys.executable, '-B', '-I', str(REAL / 'tests' / 'test_remote_tpack.py'), str(out), group]
    try:
        cp = subprocess.run(argv, env=env, capture_output=True, timeout=590)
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
    for name in (RM, RN, ME, 'APPROVED_ENVIRONMENT_EXCEPTIONS.json', 'OFFLINE_RECLASSIFICATION.json', 't1_config_with_entries.json'):
        shutil.copy2(REAL / name, work / name)
    (work / 'rev7').mkdir()
    shutil.copytree(REAL / 'rev7' / 'src', work / 'rev7' / 'src', ignore=shutil.ignore_patterns('__pycache__'))
    shutil.copy2(REAL / 'rev7' / 'RUN_CONFIG_TEMPLATE_v2.json', work / 'rev7' / 'RUN_CONFIG_TEMPLATE_v2.json')


def main():
    only = sys.argv[2:]
    base = Path(tempfile.mkdtemp(prefix='tpmut'))
    copy = base / 'm'
    make_copy(copy)
    controls = {}
    groups = sorted({m[4] for m in M if m[4] != 'skip' and (not only or m[4] in only)})
    for group in groups:
        code, doc = run_tests(copy, group, base / 'o.json')
        controls[group] = {'exit': code, 'failed': doc and doc['failed'], 'failures': doc and doc['failures'][:3]}
    results = []
    for label, name, old, new, group in M:
        if group not in groups:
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
