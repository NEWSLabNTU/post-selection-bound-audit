"""Invoke the exact bound WOMD attribution script and retrieve its new outputs."""

import base64
import hashlib
import importlib.util
import json
import sys

from run_step1_readonly import HERE, HOSTS, T5, WRAPPERS


SOURCE = T5 / 'cl722_mtr_trial_dispatch/supp06_womd_train_extra_keys_241.py'
SOURCE_SHA = 'd62cdc9a86c55a10b5af327587859481f41dc0f1baf5585065663a7384f643b3'
PYTHON = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
ROOT = '/home/thsxw/cl722_supp06_20261129'


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def wrapper_at(path):
    rel, expected = WRAPPERS['241']
    path_to_wrapper = T5 / rel
    if sha(path_to_wrapper.read_bytes()) != expected:
        raise ValueError('241 SSH wrapper digest mismatch')
    spec = importlib.util.spec_from_file_location('cl829_bound_wrapper', path_to_wrapper)
    wrapper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(wrapper)
    wrapper.LOG = path
    return wrapper


def invoke(records, name, code, timeout):
    path = records / (name + '.sh')
    header = (f"nvidia-smi || exit $?\ncd '{ROOT}' || exit $?\n"
              f"env CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 19 ionice -c3 "
              f"'{PYTHON}' -I -B - <<'CL829_ATTRIBUTION'\n")
    with path.open('x', encoding='utf-8', newline='\n') as stream:
        stream.write(header + code + '\nCL829_ATTRIBUTION\n')
    print('REQUEST_SHA256', sha(path.read_bytes()), path, flush=True)
    wrapper = wrapper_at(records / 'ssh_log')
    sys.argv = [str(wrapper.__file__), HOSTS['241'], '--script', str(path), '--timeout', str(timeout)]
    if wrapper.main():
        raise RuntimeError('The approved wrapper refused the request')
    index = len(list(wrapper.LOG.glob('????_' + HOSTS['241'])))
    receipt = wrapper.LOG / ('%04d_%s' % (index, HOSTS['241']))
    if json.loads((receipt / 'meta.json').read_bytes())['rc'] != 0:
        raise RuntimeError(f'241 request failed; retained first raw output under {receipt}')
    return (receipt / 'stdout.txt').read_bytes()


def main():
    records = HERE / 'records/womd_attribution_241'
    records.mkdir()
    raw = SOURCE.read_bytes()
    if sha(raw) != SOURCE_SHA:
        raise ValueError('Bound WOMD attribution source digest differs')
    target = 'training_identity_disclosure'
    code = f'''import base64, hashlib, os
if os.path.lexists({target!r}):
    raise ValueError('Attribution output already exists')
raw = base64.b64decode({base64.b64encode(raw).decode()!r}, validate=True)
if hashlib.sha256(raw).hexdigest() != {SOURCE_SHA!r}:
    raise ValueError('Attribution script transfer digest differs')
exec(compile(raw, {SOURCE.name!r}, 'exec'), {{'__name__': '__main__', '__file__': {SOURCE.name!r}}})
'''
    invoke(records, 'attribution', code, 3600)
    fetch = f'''import base64, hashlib, json
from pathlib import Path
root = Path({target!r})
payload = {{}}
for name in ('womd_extra_mtr_training_keys.tsv', 'summary.json'):
    raw = (root / name).read_bytes()
    payload[name] = {{'sha256': hashlib.sha256(raw).hexdigest(), 'base64': base64.b64encode(raw).decode()}}
print('CL829_ATTRIBUTION_OUTPUTS', json.dumps(payload, sort_keys=True))
'''
    result = invoke(records, 'fetch', fetch, 60)
    marker = b'CL829_ATTRIBUTION_OUTPUTS '
    payload = json.loads(next(row[len(marker):] for row in result.splitlines() if row.startswith(marker)))
    for name, fact in payload.items():
        if name not in ('womd_extra_mtr_training_keys.tsv', 'summary.json'):
            raise ValueError('Unexpected WOMD attribution output name')
        raw = base64.b64decode(fact['base64'], validate=True)
        if sha(raw) != fact['sha256']:
            raise ValueError('Received attribution bytes differ from server digest')
        with (records / name).open('xb') as handle:
            handle.write(raw)
    summary = json.loads((records / 'summary.json').read_bytes())
    missing = sum(row['cl211_only_keys'] for row in summary['shards'])
    if missing or len(summary['shards']) != 100:
        raise RuntimeError('Attribution reports a missing CL211 identity or incomplete shard coverage')
    print(json.dumps({'cl211_only_keys': missing, 'extra_rows': summary['records'], 'table_sha256': summary['table_sha256']}))


if __name__ == '__main__':
    main()
