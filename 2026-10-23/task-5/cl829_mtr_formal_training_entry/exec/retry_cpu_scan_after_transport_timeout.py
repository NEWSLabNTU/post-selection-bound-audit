"""Recover only a diagnosed SSH transport timeout, preserving the full identity scan."""

import argparse
import hashlib
import importlib.util
import json
import re
import sys

from run_step1_readonly import HERE, HOSTS, T5, WRAPPERS


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('host', choices=('241', '243'))
    args = parser.parse_args()
    old = 'womd_attribution_241' if args.host == '241' else 'nuplan_membership_243_r2'
    previous = HERE / 'records' / old / 'ssh_log' / ('0001_' + HOSTS[args.host])
    meta = json.loads((previous / 'meta.json').read_bytes())
    if meta['rc'] != 'timeout':
        raise ValueError('This recovery path is only for the original wrapper transport timeout')
    recorded = (previous / 'request.txt').read_text(encoding='utf-8').encode('utf-8')
    if hashlib.sha256(recorded).hexdigest() != meta['request_sha256']:
        raise ValueError('Retained original request digest differs')
    records = HERE / 'records' / ('cpu_timeout_retry_' + args.host)
    records.mkdir()
    if args.host == '241':
        original = recorded.decode('utf-8')
        first_code = original.index("env CUDA_VISIBLE_DEVICES=")
        original = original[first_code:]
        guard = '''import os
from pathlib import Path
if Path('/proc/2799073').exists():
    raise ValueError('Original attribution scan has not exited')
if os.path.lexists('/home/thsxw/cl722_supp06_20261129/training_identity_disclosure'):
    raise ValueError('Attribution output already exists; preserve disposition without reading or retrying')
'''
        # Keep the original, bound attribution bytes and all its scope checks.
        marker = "<<'CL829_ATTRIBUTION'\n"
        if original.count(marker) != 1:
            raise ValueError('Original attribution request envelope differs')
        command = original.replace(marker, marker + guard, 1)
        command = 'nvidia-smi || exit $?\ncd /home/thsxw/cl722_supp06_20261129 || exit $?\n' + command
    else:
        origin_stdout = (previous / 'stdout.txt').read_text(encoding='utf-8')
        signatures = re.findall(r'^MEMBERSHIP_SPEC_SHA256 ([0-9a-f]{64})$', origin_stdout, re.MULTILINE)
        if len(signatures) != 1:
            raise ValueError('The original nuPlan input spec digest is unavailable or ambiguous')
        command = '''nvidia-smi || exit $?
env CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 19 ionice -c3 /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - <<'CL829_RECOVERY'
import hashlib, json, sys
from pathlib import Path
root = Path('/mnt/disk1/thsxw/mtr_formal_243')
if Path('/proc/1827059').exists():
    raise ValueError('Original nuPlan identity scan has not exited')
if (root / 'membership_v1').exists():
    raise ValueError('Original scan produced an output directory; resolve that disposition first')
expected = {'reference_order.py': '6f9af198d47e779c835e5c9d24c0423ee4685836a9168d049e9d68c6c51f8eee',
            'build_membership.py': '05d7e7953f67e68d28e993f950fee272f5bfe1ddf2a839c69e827a45ef3ca665'}
for name, digest in expected.items():
    if hashlib.sha256((root / name).read_bytes()).hexdigest() != digest:
        raise ValueError('Membership source digest differs')
sys.path.insert(0, str(root))
from build_membership import freeze, assert_cpu_priority
assert_cpu_priority()
spec = root / 'nuplan_membership_spec.json'
print('MEMBERSHIP_SPEC_SHA256', hashlib.sha256(spec.read_bytes()).hexdigest(), flush=True)
freeze(json.loads(spec.read_bytes()), root / 'membership_transport_retry_v1')
CL829_RECOVERY
'''
        original_line = "spec = root / 'nuplan_membership_spec.json'\n"
        guard = f"if hashlib.sha256(spec.read_bytes()).hexdigest() != {signatures[0]!r}:\n    raise ValueError('Retained input spec digest differs')\n"
        command = command.replace(original_line, original_line + guard, 1)
    request = records / 'request_source.sh'
    with request.open('x', encoding='utf-8', newline='\n') as stream:
        stream.write(command)
    relative, expected = WRAPPERS[args.host]
    path = T5 / relative
    if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError('SSH wrapper digest differs')
    spec = importlib.util.spec_from_file_location('cl829_timeout_wrapper', path)
    wrapper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(wrapper)
    wrapper.LOG = records / 'ssh_log'
    print('REQUEST_SHA256', hashlib.sha256(request.read_bytes()).hexdigest(), flush=True)
    sys.argv = [str(path), HOSTS[args.host], '--script', str(request), '--timeout', '21600']
    if wrapper.main():
        raise ValueError('Wrapper refused timeout recovery')
    fresh_meta = wrapper.LOG / ('0001_' + HOSTS[args.host]) / 'meta.json'
    status = json.loads(fresh_meta.read_bytes())['rc']
    print(f'REMOTE_EXIT observed={status} expected=0', flush=True)
    return int(status != 0)


if __name__ == '__main__':
    raise SystemExit(main())
