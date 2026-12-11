"""CL v0.98 route A, next T0 + T1 tools (copied from mutation_check_t0t1.py): do the tests bite?  Each mutation weakens one defence in a temporary copy; the named test group must then fail.  An unchanged copy runs first as the control.
Run on Linux (WSL) inside the private tmpfs:  tests/wsl_private_tmpfs.sh python3 -B -I tests/mutation_check_t0t1.py <out-json> [group ...]
The A1 mutations need numpy, which WSL lacks: run those from Windows with  python -B tests/mutation_check_t0t1.py <out-json> a1 .  The real files are not changed."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REAL = Path(__file__).resolve().parent.parent
TOOL_FILES = ('remote_t1_r2.py', 'run_t1_r2.py')
RM, RN = TOOL_FILES
RC = 'runner_common_cl98.py'  # one level up, unchanged and bound: its own mutations stay with mutation_check_t0t1.py
EC, TE = 'rev4/src/entry_config.py', 'rev4/src/train_entry.py'
OLD_ALLOWED = "os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)"
M = (
    # A1: run against rev3/tests/test_imports_only.py
    ('T1 path validates nothing', EC, "        error = FIELDS[name][4](value)\n        if error:\n            problems.append('%s: %s' % (name, error))\n            continue\n        values[name] = value\n    if values.get('run_phase') == 'formal':", "        values[name] = value\n    if values.get('run_phase') == 'formal':", 'a1'),
    ('T1 path accepts a pending field', EC, "        if value == PENDING:\n            problems.append('field still pending a decision: %s (%s)' % (name, FIELDS[name][1]))\n            continue\n        error = FIELDS[name][4](value)", "        error = FIELDS[name][4](value)", 'a1'),
    ('T1 path accepts a gpu config', EC, "    if 'accelerator' in values and values['accelerator'] != 'cpu':", "    if False:", 'a1'),
    ('T1 path accepts a formal phase', EC, "    if values.get('run_phase') == 'formal':\n        raise FormalRefused(['run_phase formal is refused: formal training has no approval'])\n    if 'accelerator'", "    if 'accelerator'", 'a1'),
    ('T1 path takes synthetic values', EC, "    extra_top = set(doc) - {'schema', 'status', 'notice', 'runtime_unverified', 'fields'}\n", "    extra_top = set(doc) - {'schema', 'status', 'notice', 'runtime_unverified', 'fields', 'synthetic_fixture', 'synthetic_test_values'}\n", 'a1'),
    ('T1 path skips the validation-key scan', EC, "    _scan_keys({k: v for k, v in doc.items() if k != 'notice'}, '$', problems)\n    fields = doc.get('fields')\n    if not isinstance(fields, dict):\n        raise ConfigRefused(problems + ['fields must be a map'])\n    unknown = set(fields) - set(FIELDS)\n    if unknown:\n        problems.append('unknown fields: %s' % sorted(unknown))\n    values = {}\n    for name in IMPORTS_ONLY_FIELDS:", "    fields = doc.get('fields')\n    if not isinstance(fields, dict):\n        raise ConfigRefused(problems + ['fields must be a map'])\n    values = {}\n    for name in IMPORTS_ONLY_FIELDS:", 'a1'),
    ('every stop takes the minimal path', TE, "imports_only = args.mode == 'segment' and args.stop_after == 'imports'", "imports_only = args.mode == 'segment' and args.stop_after is not None", 'a1'),
    ('every segment run takes the minimal path', TE, "imports_only = args.mode == 'segment' and args.stop_after == 'imports'", "imports_only = args.mode == 'segment'", 'a1'),
    ('T1 still builds a backend', TE, "backend = None if imports_only else entry_budget.backend_for(args.mode, values, values['output_dir'], fixture)", "backend = entry_budget.backend_for(args.mode, values, values.get('output_dir'), fixture)", 'a1'),
    ('T1 path needs a training field again', EC, "'bound_import_sha256', 'required_process_env', 'unitraj_root', 'bound_source_sha256')  # what --stop-after imports reads", "'bound_import_sha256', 'required_process_env', 'unitraj_root', 'bound_source_sha256', 'budget_reservation_bytes')  # what --stop-after imports reads", 'a1'),
    ('T1 path does not need an integrity field', EC, "'bound_import_sha256', 'required_process_env', 'unitraj_root', 'bound_source_sha256')  # what --stop-after imports reads", "'required_process_env', 'unitraj_root', 'bound_source_sha256')  # what --stop-after imports reads", 'a1'),
    ('the notice claims no write at all', TE, "'notice': 'the entry wrote and reserved nothing; site, the four .pth files and third-party imports may have side effects of their own'", "'notice': 'nothing was written or reserved'", 'a1'),
    # deploy
    ('deploy overwrites', RM, "    fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)\n", "    fd = os.open(path, os.O_CREAT | os.O_WRONLY, 0o600)\n", 'real'),
    ('deploy reuses an existing directory', RM, "        os.mkdir(DDIR, 0o755)\n", "        os.makedirs(DDIR, 0o755, exist_ok=True)\n", 'stops'),
    ('deploy read-back not compared', RM, "            ok = ok and equal\n", "            ok = True\n", 'stops'),
    ('deploy allowed outside the project', RM, "        if os.path.normpath(DDIR) != DDIR or not DDIR.startswith(PAYLOAD['project_root'] + '/'):\n", "        if False:\n", 'stops'),
    ('deploy continues after a bad payload', RM, "            if sha(data) != spec['sha256']:\n                raise Refused('payload bytes of %s differ from the bound SHA' % name)\n", "", 'stops'),
    ('deploy goes on to T0 after a failed stop point', RM, "    if not s_deploy(ctx):\n", "    if not s_deploy(ctx) and False:\n", 'stops'),
    ('identity not checked', RM, "    if (ident.get('user'), ident.get('hostname')) != (PAYLOAD['account'], PAYLOAD['hostname']):\n", "    if False:\n", 'stops'),
    # T0 reads
    ('a link is followed', RM, "            raise Refused('unauthorized symlink component: %s' % cur)\n", "            pass\n", 'stops'),
    # the generation rule
    ('a CL92 difference does not stop', RM, "            if complete and got != want:\n                stops.append('%s: CL92 read %s, T0 read %s; the environment may have changed, or a binding is wrong' % (path, want, got))\n                continue\n", "", 'stops'),
    ('a CL92 file gone does not stop', RM, "            if row.get('state') == ABSENT:\n                stops.append('%s: CL92 read it, T0 finds it absent' % path)\n                continue\n", "", 'stops'),
    ('a T1 file incomplete does not stop', RM, "            if needed_by_t1:\n                stops.append('%s: T1 needs this file and T0 has no complete read (%s)' % (path, row.get('state')))\n            else:\n                gaps.append(", "            if True:\n                gaps.append(", 'stops'),
    ('a fifth .pth does not stop', RM, "    elif pth_scan['pth_names'] != sorted(approved['accepted_pth']):\n", "    elif False:\n", 'stops'),
    ('a preset variable does not stop', RM, "        if seen.get('state') == 'set' and seen.get('value') != value:\n", "        if False:\n", 'stops'),
    ('T1 runs despite the stops', RM, "    if stops:\n        emit('done', reached='t1_config', t1_run=False, reason='config stop point', stops=stops, tool_version=TOOL_VERSION)\n        return\n    data = config_bytes(doc)", "    if doc is None:\n        doc = json.loads(json.dumps(T1['template']))\n    data = config_bytes(doc)", 'stops'),
    ('gaps stop T1', RM, "                gaps.append({'path': path, 'group': group, 'state': row.get('state'), 'reason': row.get('incomplete_reason') or row.get('error')})\n", "                stops.append(path)\n", 'gaps'),
    ('a gap is bound anyway', RM, "                gaps.append({'path': path, 'group': group, 'state': row.get('state'), 'reason': row.get('incomplete_reason') or row.get('error')})\n            continue\n", "                gaps.append({'path': path, 'group': group, 'state': row.get('state'), 'reason': row.get('incomplete_reason') or row.get('error')})\n", 'gaps'),
    ('the table can be nonempty', RM, "    if approved['approved_environment_exceptions'] != []:\n        stops.append('the approval table must be empty')\n", "", 'real'),
    # route A
    ('a route file absent is treated as optional', RM, "        needed_by_t1 = group in ('pth', 'source', 'route_chain', 'route_chain_optional')\n", "        needed_by_t1 = group in ('pth', 'source', 'route_chain_optional')\n", 'route'),
    ('an unreadable optional file does not stop', RM, "        needed_by_t1 = group in ('pth', 'source', 'route_chain', 'route_chain_optional')\n", "        needed_by_t1 = group in ('pth', 'source', 'route_chain')\n", 'route'),
    ('an absent optional file stops', RM, "        if group == 'route_chain_optional' and row.get('state') == ABSENT:\n", "        if False:\n", 'route'),
    ('route reads are not bound', RM, "else 'source' if group in ('source', 'route_chain', 'route_chain_optional') else 'import'", "else 'source' if group == 'source' else 'import'", 'full'),
    ('rc 0 accepted without the route record', RN, "    checks.update(route_fit(report))\n", "", 'runner'),
    ('the route list drifts from the entry', RN, "        if PATHS['unitraj_root'] + '/' + rel not in cl92 and rel not in ROUTE_CHAIN:\n", "        if False:\n", 'runner'),
    ('the bypassed list drifts from CL92', RN, "        if cl92.get(PATHS['unitraj_root'] + '/' + rel) != want:\n", "        if False:\n", 'runner'),
    ('T1 runs the full init again', TE, "    rt.route_record, rt.build_dataset, rt.build_model = load_autobot_route(values)\n", "    rt.route_record = {}\n    rt.build_dataset = importlib.import_module('unitraj.datasets').build_dataset\n    rt.build_model = importlib.import_module('unitraj.models').build_model\n", 'route'),
    ('a link leading out passes', 'rev4/src/entry_env.py', "    if not _really_inside(unitraj_root, directory):\n", "    if False:\n", 'route'),
    ('a package directory leading out passes', TE, "        if not entry_env._really_inside(root, directory):\n", "        if False:\n", 'route'),
    # receipts
    ('a receipt with another SHA is sent', RM, "            if meta['equal_to_registered'] is True:\n                send_parts", "            if data is not None:\n                send_parts", 'gaps'),
    ('values from a receipt with another SHA', RN, "        if row.get('equal_to_registered') is True and data is not None and C.sha(data) == row.get('registered_sha256'):\n", "        if data is not None:\n", 'real'),
    ('a conflict picks a value', RN, "'value': values[0] if len(values) == 1 else None, 'places': rows}", "'value': values[0] if values else None, 'places': rows}", 'gaps'),
    # T1
    ('T1 runs without the launcher', RM, "DDIR + '/entry_launcher.py', '--mode'", "DDIR + '/train_entry.py', '--mode'", 'full'),
    ('T1 gets another stop point', RM, "'--config-sha256', config_sha, '--stop-after', 'imports']", "'--config-sha256', config_sha, '--stop-after', 'trainer']", 'full'),
    ('T1 inherits stdin', RM, "proc = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=out_fd,", "proc = subprocess.Popen(argv, stdout=out_fd,", 'full'),
    ('T1 output overwrites', RM, "    out_fd = os.open(out_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)\n", "    out_fd = os.open(out_path, os.O_CREAT | os.O_WRONLY, 0o644)\n", 'real'),
    ('T1 ends the process at the wait limit', RM, "    if rc is None:\n        rc = proc.poll()\n", "    if rc is None:\n        proc.terminate()\n        rc = proc.wait()\n", 't1'),
    ('T1 tried twice', RM, "    rc = s_t1(ctx, config_path, config_sha)\n", "    rc = s_t1(ctx, config_path, config_sha)\n    if rc != 0:\n        os.unlink(T1DIR + '/t1.stdout')\n        os.unlink(T1DIR + '/t1.stderr')\n        rc = s_t1(ctx, config_path, config_sha)\n", 't1'),
    ('no nvidia-smi after T1', RM, "    s_gpu('nvidia_smi_after')\n", "", 'full'),
    ('T1 env not as approved', RN, "T1_ENV = {'PYTHONHASHSEED': '20261006', 'CUDA_VISIBLE_DEVICES': ''}", "T1_ENV = {'PYTHONHASHSEED': '0', 'CUDA_VISIBLE_DEVICES': '0'}", 'real'),
    ('the accelerator is gpu', RN, "'accelerator': 'cpu', 'approved_environment_exceptions': [], 'interpreter_path': paths['interpreter']", "'accelerator': 'gpu', 'approved_environment_exceptions': [], 'interpreter_path': paths['interpreter']", 'full'),
    # runner (group runner = test_run_t0t1.py)
    ('rc 0 accepted without fit', RN, "        code = 0 if all(checks.values()) else 7\n", "        code = 0\n", 'runner'),
    ('rc 9 called a pass', RN, "    elif rc == 9:\n        code = 9\n", "    elif rc == 9:\n        code = 0\n", 'runner'),
    ('a stop point called a pass', RN, "    elif done.get('t1_run') is not True:\n        code = 6\n", "    elif done.get('t1_run') is not True:\n        code = 0\n", 'runner'),
    ('freeze table not checked', RN, "        if len(rows) != 1 or (RECEIPT_TEMPLATE % batch) not in rows[0] or ('| %s |' % batch) not in rows[0]:\n", "        if False:\n", 'runner'),
    ('closure list not checked', RN, "        if cl92.get(path) is None or cl92[path] not in row:\n", "        if False:\n", 'runner'),
)


def copy_tree(work):
    if work.exists():
        shutil.rmtree(work)
    work.mkdir()
    for f in TOOL_FILES:
        shutil.copy2(REAL / f, work / f)
    shutil.copytree(REAL / 'rev4', work / 'rev4', ignore=shutil.ignore_patterns('__pycache__', 'evidence'))


def run_tests(copy, group, out):
    env = dict(os.environ, CL98_DIR_UNDER_TEST=str(copy), PYTHONDONTWRITEBYTECODE='1')
    if group == 'a1':
        env.pop('CL98_DIR_UNDER_TEST')
        env['PYTHONIOENCODING'] = 'utf-8'
        cp = subprocess.run([sys.executable, '-B', '-m', 'unittest', 'test_imports_only'], cwd=str(copy / 'rev4' / 'tests'), env=env, capture_output=True, timeout=600)
        tail = cp.stderr.decode('utf-8', 'replace').strip().splitlines()[-1:]
        return cp.returncode, {'failed': 0 if cp.returncode == 0 else 1, 'total': None, 'failures': [{'check': t} for t in tail]}
    if group == 'runner':
        argv = [sys.executable, '-B', str(REAL / 'tests' / 'test_run_t1r2.py'), str(out)]
    else:
        argv = [sys.executable, '-B', '-I', str(REAL / 'tests' / 'test_t1r2.py'), str(out), group]
    try:
        cp = subprocess.run(argv, env=env, capture_output=True, timeout=500)
    except subprocess.TimeoutExpired:
        return 'timeout', None
    try:
        return cp.returncode, json.loads(Path(out).read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return cp.returncode, None


def main():
    only = sys.argv[2:]
    work = Path(tempfile.mkdtemp(prefix='cl98mut'))
    results, controls = [], {}
    copy = work / 'm'
    copy_tree(copy)
    for group in sorted({m[4] for m in M if not only or m[4] in only}):
        code, doc = run_tests(copy, group, work / 'o.json')
        controls[group] = {'exit': code, 'failed': doc and doc['failed'], 'failures': doc and doc['failures'][:3]}
    for label, name, old, new, group in M:
        if only and group not in only:
            continue
        copy_tree(copy)
        path = copy / name
        src = path.read_bytes().decode('utf-8')
        if src.count(old) != 1:
            results.append({'mutation': label, 'file': name, 'group': group, 'caught': False, 'problem': 'pattern occurs %d times' % src.count(old)})
            print(ascii(label), 'PATTERN', src.count(old), flush=True)
            continue
        path.write_bytes(src.replace(old, new).encode('utf-8'))
        code, doc = run_tests(copy, group, work / 'o.json')
        control = controls[group]
        control_clean = control['exit'] == 0 and control['failed'] == 0  # a suite that fails unchanged catches nothing
        caught = control_clean and code != 0 and (code == 'timeout' or (doc is not None and doc['failed'] > 0))
        results.append({'mutation': label, 'file': name, 'group': group, 'caught': caught, 'exit': code, 'control_clean': control_clean, 'first_failures': doc and [c['check'] for c in doc['failures'][:3]]})
        print(ascii(label), 'caught' if caught else 'NOT CAUGHT', code, flush=True)
    missed = [r for r in results if not r['caught']]
    Path(sys.argv[1]).write_text(json.dumps({'controls': controls, 'total': len(results), 'caught': len(results) - len(missed), 'not_caught': missed, 'results': results}, indent=1, ensure_ascii=False), encoding='utf-8')
    print('controls', {k: (v['exit'], v['failed']) for k, v in controls.items()})
    print('%d mutations, %d caught, %d not caught' % (len(results), len(results) - len(missed), len(missed)))
    shutil.rmtree(work, ignore_errors=True)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
