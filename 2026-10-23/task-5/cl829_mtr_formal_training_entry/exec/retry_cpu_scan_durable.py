"""Retry one diagnosed SSH timeout with identical scientific inputs and durable logs."""

import argparse
import base64
import hashlib
import importlib.util
import json
import re
import sys
import textwrap

from run_step1_readonly import HERE, HOSTS, T5, WRAPPERS


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('host', choices=('241', '243'))
    args = parser.parse_args()
    host = args.host
    old_name = 'womd_attribution_241' if host == '241' else 'nuplan_membership_243_r2'
    old = HERE / 'records' / old_name / 'ssh_log' / ('0001_' + HOSTS[host])
    metadata = json.loads((old / 'meta.json').read_bytes())
    request = (old / 'request.txt').read_text(encoding='utf-8').encode()
    if metadata['rc'] != 'timeout' or hashlib.sha256(request).hexdigest() != metadata['request_sha256']:
        raise ValueError('This path requires the retained original transport-timeout receipt')
    if host == '241':
        source = T5 / 'cl722_mtr_trial_dispatch/supp06_womd_train_extra_keys_241.py'
        source_sha = 'd62cdc9a86c55a10b5af327587859481f41dc0f1baf5585065663a7384f643b3'
        raw = source.read_bytes()
        if hashlib.sha256(raw).hexdigest() != source_sha:
            raise ValueError('Bound attribution bytes changed')
        interpreter = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
        cwd = '/home/thsxw/cl722_supp06_20261129'
        task = '/home/thsxw/mtr_formal_241'
        setup = f'''if Path('/proc/2799073').exists():
    raise ValueError('Original WOMD scan is still present')
if os.path.lexists('/home/thsxw/cl722_supp06_20261129/training_identity_disclosure'):
    raise ValueError('Original output directory exists; preserve it without reading or retrying')
source = base64.b64decode({base64.b64encode(raw).decode()!r}, validate=True)
if hashlib.sha256(source).hexdigest() != {source_sha!r}:
    raise ValueError('Transferred bound attribution bytes differ')
def execute():
    exec(compile(source, 'supp06_womd_train_extra_keys_241.py', 'exec'), {{'__name__': '__main__', '__file__': 'supp06_womd_train_extra_keys_241.py'}})
'''
        identity = {'source_sha256': source_sha}
    else:
        signatures = re.findall(r'^MEMBERSHIP_SPEC_SHA256 ([0-9a-f]{64})$',
                                (old / 'stdout.txt').read_text(encoding='utf-8'), re.MULTILINE)
        if len(signatures) != 1:
            raise ValueError('Original nuPlan spec digest is ambiguous')
        interpreter = '/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
        cwd = '/mnt/disk1/thsxw/mtr_formal_243'
        task = cwd
        identity = {'spec_sha256': signatures[0], 'source_sha256': '05d7e7953f67e68d28e993f950fee272f5bfe1ddf2a839c69e827a45ef3ca665'}
        setup = f'''root = Path({task!r})
if Path('/proc/1827059').exists():
    raise ValueError('Original nuPlan scan is still present')
if (root / 'membership_v1').exists():
    raise ValueError('Original nuPlan output directory exists; preserve its disposition')
expected = {{'reference_order.py': '6f9af198d47e779c835e5c9d24c0423ee4685836a9168d049e9d68c6c51f8eee',
            'build_membership.py': '05d7e7953f67e68d28e993f950fee272f5bfe1ddf2a839c69e827a45ef3ca665'}}
for name, digest in expected.items():
    if hashlib.sha256((root / name).read_bytes()).hexdigest() != digest:
        raise ValueError('Staged membership source bytes changed')
spec = root / 'nuplan_membership_spec.json'
if hashlib.sha256(spec.read_bytes()).hexdigest() != {signatures[0]!r}:
    raise ValueError('Original nuPlan input spec changed')
sys.path.insert(0, str(root))
from build_membership import assert_cpu_priority, freeze
assert_cpu_priority()
def execute():
    print('MEMBERSHIP_SPEC_SHA256', {signatures[0]!r}, flush=True)
    freeze(json.loads(spec.read_bytes()), root / 'membership_transport_retry_v1')
'''
    common = f'''task = Path({task!r})
task.mkdir(exist_ok=True)
if task.resolve(strict=True) != task:
    raise ValueError('Task output root is not canonical')
control = task / 'cpu_transport_retry_control_v1'
control.mkdir()
started = datetime.now(timezone.utc).isoformat()
with (control / 'stdout.txt').open('x', encoding='utf-8', buffering=1) as out, (control / 'stderr.txt').open('x', encoding='utf-8', buffering=1) as err:
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        status = 0
        try:
            execute()
        except BaseException:
            status = 1
            traceback.print_exc()
receipt = {{'host': {host!r}, 'pid': os.getpid(), 'started_utc': started,
            'finished_utc': datetime.now(timezone.utc).isoformat(), 'exit_code': status,
            'bindings': {identity!r}}}
for name in ('stdout.txt', 'stderr.txt'):
    receipt[name] = hashlib.sha256((control / name).read_bytes()).hexdigest()
with (control / 'exit.json').open('x', encoding='utf-8') as handle:
    json.dump(receipt, handle, sort_keys=True, indent=2)
    handle.write(chr(10))
print((control / 'stdout.txt').read_text(encoding='utf-8'), end='')
print((control / 'stderr.txt').read_text(encoding='utf-8'), end='', file=sys.stderr)
print('DURABLE_CPU_SCAN_EXIT', json.dumps(receipt, sort_keys=True), flush=True)
raise SystemExit(status)
'''
    body = 'import base64, contextlib, hashlib, json, os, sys, traceback\nfrom pathlib import Path\nfrom datetime import datetime, timezone\n' + setup + common
    compile(body, 'cl829_cpu_timeout_retry.py', 'exec')
    records = HERE / 'records' / ('cpu_timeout_retry_durable_' + host)
    records.mkdir()
    command = (f'nvidia-smi || exit $?\ncd {cwd} || exit $?\n'
               f'env CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 19 ionice -c3 {interpreter} -I -B - ' + "<<'CL829_RETRY'\n" + body + 'CL829_RETRY\n')
    request_path = records / 'request_source.sh'
    with request_path.open('x', encoding='utf-8', newline='\n') as handle:
        handle.write(command)
    relative, expected = WRAPPERS[host]
    path = T5 / relative
    if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError('Bound wrapper changed')
    spec = importlib.util.spec_from_file_location('cl829_retry_wrapper', path)
    wrapper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(wrapper)
    wrapper.LOG = records / 'ssh_log'
    print('RETRY_BINDINGS', json.dumps({'host': host, 'request_sha256': hashlib.sha256(request_path.read_bytes()).hexdigest(),
                                       'prior_request_sha256': metadata['request_sha256'], 'scientific_inputs': identity}, sort_keys=True), flush=True)
    sys.argv = [str(path), HOSTS[host], '--script', str(request_path), '--timeout', '21600']
    status = wrapper.main()
    receipt_path = wrapper.LOG / ('0001_' + HOSTS[host]) / 'meta.json'
    receipt = json.loads(receipt_path.read_bytes())
    print('REMOTE_EXIT', json.dumps(receipt, sort_keys=True), flush=True)
    return int(status != 0 or receipt['rc'] != 0)


if __name__ == '__main__':
    raise SystemExit(main())
