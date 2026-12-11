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
M = (
    ('gate: skipped for the gpu runs', RM, "    if run['accelerator'] == 'gpu':  # before its config", "    if False:  # before its config", 'full'),
    ('gate: also on the cpu runs', RM, "    if run['accelerator'] == 'gpu':  # before its config", "    if True:  # before its config", 'stops'),
    ('gate: a stop is ignored', RM, "        if check['state'] != 'free':\n", "        if False:\n", 'stops'),
    ('gate: unknown passes', RM, "        if check['state'] != 'free':\n", "        if check['state'] not in ('free', 'unknown'):\n", 'stops'),
    ('gate: another account passes', RM, "        if check['state'] != 'free':\n", "        if check['state'] not in ('free', 'occupied_other'):\n", 'stops'),
    ('gate: this account passes', RM, "        if check['state'] != 'free':\n", "        if check['state'] not in ('free', 'occupied_own'):\n", 'stops'),
    ('gate: the run still starts after a stop', RM, "not_started=True, gpu_state=check['state'])\n            return False\n", "not_started=True, gpu_state=check['state'])\n", 'stops'),
    ('gate: queried twice', RM, "        check = target_gpu_check(run)\n", "        check = target_gpu_check(run)\n        check = target_gpu_check(run)\n", 'stops'),
    ('gate: only the first of each group', RM, "    if run['accelerator'] == 'gpu':  # before its config", "    if run['id'] in ('t4-a', 't5-part', 't6-whole'):  # before its config", 'stops'),
    ('gate: other cards count', RM, "            elif uuid == card['uuid']:\n", "            else:\n", 'full'),
    ('gate: mapping not compared', RM, "    if env.get('CUDA_VISIBLE_DEVICES') != target['visible'] or env.get('CUDA_DEVICE_ORDER') != target['order'] or run['devices'] != [target['logical']]:\n", "    if False:\n", 'stops'),
    ('gate: visible device not compared', RM, "env.get('CUDA_VISIBLE_DEVICES') != target['visible'] or ", "", 'stops'),
    ('gate: bus order not compared', RM, "env.get('CUDA_DEVICE_ORDER') != target['order'] or ", "", 'stops'),
    ('gate: logical device not compared', RM, " or run['devices'] != [target['logical']]:\n", ":\n", 'stops'),
    ('gate: a failed query passes', RM, "    if result['returncode'] != 0 or not result['complete']:\n        raise ValueError('%s returned", "    if False:\n        raise ValueError('%s returned", 'stops'),
    ('gate: bus and name not compared', RM, "        if card['bus_id'].lower() != target['bus_id'] or card['name'] != target['name']:\n", "        if False:\n", 'stops'),
    ('gate: name not compared', RM, " or card['name'] != target['name']:\n", ":\n", 'stops'),
    ('gate: bus order of the list not compared', RM, "        if sorted(f[2].lower() for f in cards)[int(target['visible'])] != target['bus_id']:\n", "        if False:\n", 'stops'),
    ('gate: card not in the list ignored', RM, "            if uuid not in known:\n", "            if False:\n", 'stops'),
    ('gate: an unreadable owner passes', RM, "                    unknown.append('owner of process %s not known: %r' % (pid, exc))\n", "                    pass\n", 'stops'),
    ('gate: hidden memory passes', RM, "        if not processes and used > target['unattributed_mib']:\n", "        if False:\n", 'stops'),
    ('gate: only the real uid read', RM, "    return sorted({int(x) for x in found[0]})\n", "    return [int(found[0][0])]\n", 'stops'),
    ('gate: a stop leaves no reason in done', RM, "gpu_stop=ctx.get('gpu_stop'), ", "", 'stops'),
    ('gate: no after-reading on a stop', RM, "        if not ok:\n            s_gpu('nvidia_smi_after')\n", "        if not ok:\n", 'stops'),
    ('gate: result not emitted', RM, "        emit('gpu_gate', check)\n", "", 'full'),
    ('runner: no bus order in the gpu environment', RN, "'CUDA_DEVICE_ORDER': 'PCI_BUS_ID', 'CUBLAS", "'CUBLAS", 'local'),
    ('runner: another target card', RN, "'bus_id': '00000000:01:00.0'", "'bus_id': '00000000:02:00.0'", 'local'),
    ('runner: higher memory limit', RN, "'unattributed_mib': 1024", "'unattributed_mib': 4096", 'local'),
    ('runner: environment and target not compared', RN, "    if (GPU_ENV['CUDA_VISIBLE_DEVICES'], GPU_ENV['CUDA_DEVICE_ORDER'], GPU_DEVICES) != (GPU_TARGET['visible'], GPU_TARGET['order'], [GPU_TARGET['logical']]):\n", "    if False:\n", 'local'),
    ('runner: stop not in the verdict', RN, "'wait_limit_passed', 'not_started', 'gpu_state', ", "'wait_limit_passed', ", 'stops'),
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
    for name in (RM, RN):
        shutil.copy2(REAL / name, work / name)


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
