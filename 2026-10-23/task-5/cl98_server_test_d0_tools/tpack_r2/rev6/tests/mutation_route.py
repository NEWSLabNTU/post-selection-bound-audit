#!/usr/bin/env python3
"""Route A: do the route tests bite?  Each mutation weakens one defence in a temporary copy; the named tests must then report a failure.  An unchanged copy runs first as the control: if it does not pass
cleanly, nothing is counted.  A crash that reports no test result does not count as caught.
run: python -B tests/mutation_route.py OUT.json"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
DELIVERY = os.path.dirname(HERE)
TE, EV = 'train_entry.py', 'entry_env.py'
T = 'test_autobot_route'
M = (
    ('the full init runs instead of the route', TE, "    install_route_packages(root)\n", "    importlib.import_module('unitraj.datasets')\n", T + '.FullInitNotExecuted'),
    ('load_runtime back on the full package', TE, "    rt.route_record, rt.build_dataset, rt.build_model = load_autobot_route(values)\n",
     "    rt.route_record = {}\n    rt.build_dataset = importlib.import_module('unitraj.datasets').build_dataset\n    rt.build_model = importlib.import_module('unitraj.models').build_model\n", T + '.Dispatch.test_one_route_for_every_flow'),
    ('another model name accepted', TE, "    if name != AUTOBOT_MODEL_NAME:\n", "    if False:\n", T + '.Dispatch'),
    ('dataset built without the upstream keywords', TE, "dataset_class(config=config, is_validation=val)", "dataset_class(config, val)", T + '.Dispatch'),
    ('model built without the upstream keyword', TE, "model_class(config=config)", "model_class(config)", T + '.Dispatch'),
    ('validation flag not passed on', TE, "dataset_class(config=config, is_validation=val)", "dataset_class(config=config)", T + '.Dispatch'),
    ('bypassed init SHA not compared', TE, "        if got != want:\n            raise Refused(EXIT_CONFIG, 'bypassed", "        if False:\n            raise Refused(EXIT_CONFIG, 'bypassed", T + '.PathsAndShas'),
    ('chain SHA not compared before import', TE, "        if rel not in bound or got != bound[rel]:\n", "        if False:\n", T + '.PathsAndShas'),
    ('post-import check dropped', TE, "    loaded = check_route_modules(root, bound)\n", "    loaded = {}\n", T + '.PathsAndShas'),
    ('post-import SHA not compared', TE, "        if bound.get(rel) != got:\n", "        if False:\n", T + '.PathsAndShas'),
    ('root init not looked for before import', TE, "    if os.path.lexists(os.path.join(root, 'unitraj', '__init__.py')):  # looked for first: importing would run it\n", "    if False:\n", T + '.PathsAndShas.test_root_init_appearing_stops'),
    ('namespace not checked in the route', TE, "    problem = entry_env.unitraj_package_problem(unitraj, root)\n", "    problem = None\n", T + '.PathsAndShas'),
    ('package shell not checked', TE, "        problem = entry_env.package_path_problem(module, directory)\n", "        problem = None\n", T + '.PathsAndShas'),
    ('a missing dependency is swallowed', TE, "    model_class = importlib.import_module('unitraj.models.autobot.autobot').AutoBotEgo\n",
     "    try:\n        model_class = importlib.import_module('unitraj.models.autobot.autobot').AutoBotEgo\n    except ImportError:\n        model_class = object\n", T + '.RealDependency'),
    ('route record left out of the report', TE, "    imports['autobot_route'] = rt.route_record\n", "    pass\n", T + '.ThroughTheLauncher'),
    ('the report judges by __file__ again', EV, "    problem = unitraj_package_problem(unitraj, unitraj_root) if unitraj is not None and unitraj_root else None\n",
     "    problem = 'outside' if unitraj is not None and unitraj_root and not _really_inside(unitraj_root, str(getattr(unitraj, '__file__', ''))) else None\n", T + '.ImportReportNamespace'),
    ('a root init passes the report', EV, "    if os.path.lexists(os.path.join(directory, '__init__.py')):\n", "    if False:\n", T + '.ImportReportNamespace'),
    ('a file on the package passes', EV, "    if getattr(module, '__file__', None):\n        return 'has the file", "    if False:\n        return 'has the file", T + '.FullInitNotExecuted.test_a_full_init_loaded_beforehand_stops'),
    ('empty search path passes', EV, "    if not entries:\n        return 'has an empty search path'\n", "    if not entries:\n        return None\n", T + '.PathsAndShas'),
    ('several search paths pass', EV, "    if len(entries) != 1:\n        return 'has several search paths: %s' % entries\n", "", T + '.PathsAndShas'),
    ('a path outside the root passes', EV, "    if not _same_directory(entries[0], directory):\n", "    if False:\n", T + '.PathsAndShas'),
)


def run(copy, tests):
    env = dict(os.environ, PYTHONIOENCODING='utf-8')
    done = subprocess.run([sys.executable, '-B', '-W', 'ignore', '-m', 'unittest'] + tests.split(), cwd=os.path.join(copy, 'tests'), capture_output=True, encoding='utf-8', errors='replace', env=env, timeout=900)
    ran = re.search(r'^Ran (\d+) tests?', done.stderr, re.M)
    failed = re.search(r'^FAILED \((.*)\)$', done.stderr, re.M)
    counts = {k: int(v) for k, v in re.findall(r'(failures|errors)=(\d+)', failed.group(1))} if failed else {}
    names = [line.split()[1] for line in done.stderr.splitlines() if line.startswith(('FAIL:', 'ERROR:'))]
    return {'rc': done.returncode, 'ran': int(ran.group(1)) if ran else 0, 'counts': counts, 'failing': names[:6]}


def make_copy(work, name):
    copy = os.path.join(work, name)
    os.makedirs(copy)
    for part in ('src', 'tests'):
        shutil.copytree(os.path.join(DELIVERY, part), os.path.join(copy, part), ignore=shutil.ignore_patterns('__pycache__'))
    shutil.copy(os.path.join(DELIVERY, 'RUN_CONFIG_TEMPLATE_v2.json'), copy)
    return copy


def main(out_path):
    results = []
    with tempfile.TemporaryDirectory(prefix='cl98rm') as work:
        control = run(make_copy(work, 'control'), T)
        clean = control['rc'] == 0 and control['ran'] > 0 and not control['counts']
        summary = {'control': control, 'control_clean': clean}
        if clean:
            for number, (label, name, old, new, tests) in enumerate(M):
                copy = make_copy(work, 'm%02d' % number)
                path = os.path.join(copy, 'src', name)
                with open(path, encoding='utf-8', newline='') as handle:
                    text = handle.read()
                if text.count(old) != 1:
                    results.append({'label': label, 'status': 'NOT_APPLIED', 'occurrences': text.count(old)})
                    continue
                with open(path, 'w', encoding='utf-8', newline='') as handle:
                    handle.write(text.replace(old, new))
                got = run(copy, tests)
                caught = got['ran'] > 0 and sum(got['counts'].values()) > 0
                results.append(dict(got, label=label, tests=tests, status='CAUGHT' if caught else 'NOT_CAUGHT'))
                shutil.rmtree(copy, ignore_errors=True)
    summary.update(total=len(M), caught=sum(r['status'] == 'CAUGHT' for r in results), not_caught=[r['label'] for r in results if r['status'] != 'CAUGHT'], results=results)
    with open(out_path, 'w', encoding='utf-8', newline='\n') as handle:
        json.dump(summary, handle, ensure_ascii=False, indent=1)
    print(json.dumps({k: summary[k] for k in ('control_clean', 'total', 'caught', 'not_caught')}, ensure_ascii=False))
    return 0 if clean and not summary['not_caught'] else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
