"""Stage and execute the authorized CPU identity join on 243."""

import base64
import hashlib
import importlib.util
import json
import sys

from run_step1_readonly import HERE, HOSTS, T5, WRAPPERS


ROOT = '/mnt/disk1/thsxw/mtr_formal_243'
PYTHON = '/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'


def main():
    record = HERE / 'records/nuplan_membership_243_r2'
    record.mkdir()
    config_log = HERE / 'records/supplement02_step1_142/ssh_log/0001_10.2.15.142/stdout.txt'
    prefix = 'FORMAL_ORDER_CONFIG '
    configs = [json.loads(line[len(prefix):]) for line in config_log.read_text().splitlines() if line.startswith(prefix)]
    bundle = {}
    for name in ('reference_order.py', 'build_membership.py', 'prepare_nuplan_membership_spec.py'):
        raw = (HERE / name).read_bytes()
        bundle[name] = {'base64': base64.b64encode(raw).decode(), 'sha256': hashlib.sha256(raw).hexdigest()}
    code = f'''import base64, hashlib, json, sys
from pathlib import Path
root = Path({ROOT!r})
if root.exists():
    raise ValueError('Fresh CL829 membership task root already exists')
root.mkdir(mode=0o700)
packet = json.loads({json.dumps(bundle)!r})
for name, facts in packet.items():
    raw = base64.b64decode(facts['base64'], validate=True)
    if hashlib.sha256(raw).hexdigest() != facts['sha256']:
        raise ValueError('Membership script transferred digest differs')
    with (root / name).open('xb') as handle:
        handle.write(raw)
sys.path.insert(0, str(root))
from prepare_nuplan_membership_spec import build
from build_membership import freeze, assert_cpu_priority
assert_cpu_priority()
spec = build(json.loads({json.dumps(configs)!r}))
bound = root / 'nuplan_membership_spec.json'
with bound.open('x') as handle:
    json.dump(spec, handle, sort_keys=True, indent=2)
    handle.write(chr(10))
print('MEMBERSHIP_SPEC_SHA256', hashlib.sha256(bound.read_bytes()).hexdigest(), flush=True)
freeze(spec, root / 'membership_v1')
'''
    compile(code, '<membership-bootstrap>', 'exec')
    request = record / 'request_source.sh'
    with request.open('x', encoding='utf-8', newline='\n') as handle:
        handle.write(f"nvidia-smi || exit $?\nenv CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 "
                     f"nice -n 19 ionice -c3 '{PYTHON}' -I -B - <<'CL829_MEMBERSHIP'\n" + code + '\nCL829_MEMBERSHIP\n')
    rel, expected = WRAPPERS['243']
    path = T5 / rel
    if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError('243 SSH wrapper digest differs')
    spec = importlib.util.spec_from_file_location('cl829_wrapper', path)
    wrapper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(wrapper)
    wrapper.LOG = record / 'ssh_log'
    print('REQUEST_SHA256', hashlib.sha256(request.read_bytes()).hexdigest(), flush=True)
    sys.argv = [str(path), HOSTS['243'], '--script', str(request), '--timeout', '3600']
    if wrapper.main():
        raise ValueError('Wrapper refused membership request')
    meta = wrapper.LOG / ('0001_' + HOSTS['243']) / 'meta.json'
    status = json.loads(meta.read_bytes())['rc']
    print(f'REMOTE_EXIT observed={status} expected=0', flush=True)
    return int(status != 0)


if __name__ == '__main__':
    raise SystemExit(main())

