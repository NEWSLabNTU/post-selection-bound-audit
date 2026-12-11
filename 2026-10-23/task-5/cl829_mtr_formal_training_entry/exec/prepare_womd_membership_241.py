"""Prepare the full WOMD mapping spec after the exact attribution's successful completion."""

import argparse
import base64
import hashlib
import json
import re

from run_durable_cpu_job import HERE, run
from run_step1_readonly import T5
from run_womd_reference_confirmation import BOUND


SOURCES = {'reference_order.py': '6f9af198d47e779c835e5c9d24c0423ee4685836a9168d049e9d68c6c51f8eee',
           'build_membership.py': '05d7e7953f67e68d28e993f950fee272f5bfe1ddf2a839c69e827a45ef3ca665',
           'prepare_womd_membership_spec.py': '29701a4927fd84803fd268ab4228ed21088329d1f67a235b2813a4e6e16a566a'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('attribution_summary_sha256')
    args = parser.parse_args()
    if not re.fullmatch('[0-9a-f]{64}', args.attribution_summary_sha256):
        raise ValueError('The completed attribution needs its received summary digest')
    configurations = []
    for name, expected in BOUND.items():
        path = T5 / 'cl213_womd_training/restart_v2' / name
        if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError('A bound CL213 v2 config changed')
        values = {key: value['value'] for key, value in json.loads(path.read_bytes())['fields'].items()}
        configurations.append({**{key: values[key] for key in ('seed', 'run_identity', 'data_order_seed',
                                  'train_shuffle', 'train_roots', 'frozen_root_record')}, 'config_sha256': expected})
    published = dict(re.findall(r'新 (2026100[67]) 运行顺序清单 SHA：([\da-f]{64})',
                               (T5 / 'cl213_womd_training/REPORT_CL213_RESTART.md').read_text(encoding='utf-8')))
    if len(published) != 2:
        raise ValueError('Published reference-order bindings are unavailable')
    encoded = {}
    for name, expected in SOURCES.items():
        raw = (HERE / name).read_bytes()
        if hashlib.sha256(raw).hexdigest() != expected:
            raise ValueError('Mapping source changed: ' + name)
        encoded[name] = base64.b64encode(raw).decode()
    program = f'''import base64, hashlib, json, sys
from pathlib import Path
summary = Path('/home/thsxw/cl722_supp06_20261129/training_identity_disclosure/summary.json')
if hashlib.sha256(summary.read_bytes()).hexdigest() != {args.attribution_summary_sha256!r}:
    raise ValueError('Completed attribution summary changed')
stage = Path('/home/thsxw/mtr_formal_241/membership_build_v1')
stage.mkdir()
sources = {encoded!r}
expected = {SOURCES!r}
for name, payload in sources.items():
    raw = base64.b64decode(payload, validate=True)
    if hashlib.sha256(raw).hexdigest() != expected[name]:
        raise ValueError('Transferred mapping source differs')
    with (stage / name).open('xb') as handle:
        handle.write(raw)
sys.path.insert(0, str(stage))
from prepare_womd_membership_spec import build
spec = build(json.loads({json.dumps(configurations)!r}), {published!r})
raw = (json.dumps(spec, sort_keys=True, indent=2) + chr(10)).encode()
path = stage / 'womd_membership_spec.json'
with path.open('xb') as handle:
    handle.write(raw)
print('WOMD_MEMBERSHIP_SPEC', json.dumps({{'path': str(path), 'sha256': hashlib.sha256(raw).hexdigest(),
      'roots': len(spec['roots']), 'base64': base64.b64encode(raw).decode()}}, sort_keys=True), flush=True)
'''
    records = run('241', 'womd_membership_prepare_v1', program, timeout=180)
    stdout = records / 'ssh_log/0001_10.4.42.241/stdout.txt'
    rows = [json.loads(row[len('WOMD_MEMBERSHIP_SPEC '):]) for row in stdout.read_text(encoding='utf-8').splitlines()
            if row.startswith('WOMD_MEMBERSHIP_SPEC ')]
    if len(rows) != 1:
        raise ValueError('The prepared WOMD spec receipt is ambiguous')
    result = rows[0]
    raw = base64.b64decode(result.pop('base64'), validate=True)
    if hashlib.sha256(raw).hexdigest() != result['sha256']:
        raise ValueError('The received WOMD spec bytes differ')
    with (records / 'womd_membership_spec.json').open('xb') as handle:
        handle.write(raw)
    print('WOMD_MEMBERSHIP_SPEC_READY', json.dumps(result, sort_keys=True))


if __name__ == '__main__':
    main()
