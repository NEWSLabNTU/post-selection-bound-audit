"""Bind a cluster input and stage its saved code after a complete physical membership join."""

import argparse
import base64
import hashlib
import json
import re

from run_durable_cpu_job import HERE, ROOTS, run


SOURCES = {'reference_order.py': '6f9af198d47e779c835e5c9d24c0423ee4685836a9168d049e9d68c6c51f8eee',
           'build_membership.py': '05d7e7953f67e68d28e993f950fee272f5bfe1ddf2a839c69e827a45ef3ca665',
           'cluster_intention_points.py': '643c93f5f9dd6b2e88ea318face47b9a01b5c992ecd9f41e6ed2e526a5f7cb72',
           'extract_cluster_endpoints.py': '7a51b19ab8225ec051e94aebaf7d44e9653ebd2a36e544f90675c24764eff861',
           'fit_cluster_from_endpoints.py': '8f585a5aebff7a3e443974596faf5f5170e486e74a9d8da996018f4c75713def',
           'compare_cluster_outputs.py': 'b25b980e9c018ccc00ce18e9d14eda856357843161a2687c0bb5e86dff89f7a3'}


def locations(host):
    root = ROOTS[host]
    if host == '241':
        return 'womd', root + '/membership_build_v1/womd_membership_spec.json', root + '/membership_v1'
    return 'nuplan', root + '/nuplan_membership_spec.json', root + '/membership_transport_retry_v1'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('host', choices=('241', '243'))
    parser.add_argument('membership_spec_sha256')
    parser.add_argument('membership_complete_sha256')
    args = parser.parse_args()
    if any(not re.fullmatch('[0-9a-f]{64}', value) for value in (args.membership_spec_sha256, args.membership_complete_sha256)):
        raise ValueError('The completed mapping spec and receipt digests are required')
    context_root = HERE / 'records' / ('cluster_context_' + args.host + '_first') / 'ssh_log' / ('0001_10.4.42.' + args.host)
    observations = [json.loads(row) for row in (context_root / 'stdout.txt').read_text(encoding='utf-8').splitlines() if row.startswith('{')]
    if len(observations) != 1:
        raise ValueError('The prior cluster environment binding is ambiguous')
    context = observations[0]
    payload = {}
    for name, digest in SOURCES.items():
        raw = (HERE / name).read_bytes()
        if hashlib.sha256(raw).hexdigest() != digest:
            raise ValueError('The saved cluster code changed: ' + name)
        payload[name] = base64.b64encode(raw).decode()
    plan_sha = '2b86172c0491a4aa5c5c352872ad73984478a2b43756928c8675da8fd6915e0f'
    if hashlib.sha256((HERE / 'CLUSTER_CACHE_PLAN_CL829.md').read_bytes()).hexdigest() != plan_sha:
        raise ValueError('The cluster execution plan changed')
    dataset, spec_path, membership = locations(args.host)
    count = 486484 if dataset == 'womd' else 705832
    program = f'''import base64, hashlib, json
from pathlib import Path
membership_spec = Path({spec_path!r})
complete = Path({membership + '/complete.json'!r})
if hashlib.sha256(membership_spec.read_bytes()).hexdigest() != {args.membership_spec_sha256!r} or hashlib.sha256(complete.read_bytes()).hexdigest() != {args.membership_complete_sha256!r}:
    raise ValueError('Completed membership inputs changed')
source = json.loads(membership_spec.read_bytes())
receipt = json.loads(complete.read_bytes())
if receipt['dataset'] != {dataset!r} or receipt['membership']['rows'] != {count} or set(receipt['orders']) != {{'20261006', '20261007', '20261008'}}:
    raise ValueError('Cluster input is not the full governed physical membership')
for row in receipt['orders'].values():
    if row['rows'] != {count}:
        raise ValueError('A seed-specific member order is incomplete')
stage = Path({ROOTS[args.host] + '/cluster_v1'!r})
stage.mkdir()
encoded = {payload!r}
expected = {SOURCES!r}
for name, payload in encoded.items():
    raw = base64.b64decode(payload, validate=True)
    if hashlib.sha256(raw).hexdigest() != expected[name]:
        raise ValueError('Cluster code transfer digest differs')
    with (stage / name).open('xb') as handle:
        handle.write(raw)
row = receipt['orders']['20261006']
anchors = {context['native_anchors']!r}
defaults = [item['path'] for item in anchors if item['path'].endswith('_6s.pkl')]
if len(defaults) != 1:
    raise ValueError('Native 6-second comparison anchor is ambiguous')
spec = {{'dataset': {dataset!r}, 'order': {{'path': row['path'], 'sha256': row['sha256'], 'seed': 20261006}},
        'training_h5_by_root': {{item['reference']['root_id']: item['mtr']['h5_path'] for item in source['roots']}},
        'sklearn_version': {context['sklearn']!r}, 'original_anchors': anchors,
        'default_anchor_for_ratio': defaults[0], 'membership_spec_sha256': {args.membership_spec_sha256!r},
        'membership_complete_sha256': {args.membership_complete_sha256!r}, 'cache_plan_sha256': {plan_sha!r}}}
raw = (json.dumps(spec, sort_keys=True, indent=2) + chr(10)).encode()
target = stage / 'cluster_input_spec.json'
with target.open('xb') as handle:
    handle.write(raw)
print('CLUSTER_INPUT_SPEC', json.dumps({{'path': str(target), 'sha256': hashlib.sha256(raw).hexdigest(),
      'dataset': {dataset!r}, 'base64': base64.b64encode(raw).decode()}}, sort_keys=True), flush=True)
'''
    records = run(args.host, 'cluster_prepare_v1', program, timeout=180)
    stdout = records / 'ssh_log' / ('0001_10.4.42.' + args.host) / 'stdout.txt'
    rows = [json.loads(row[len('CLUSTER_INPUT_SPEC '):]) for row in stdout.read_text(encoding='utf-8').splitlines() if row.startswith('CLUSTER_INPUT_SPEC ')]
    if len(rows) != 1:
        raise ValueError('The prepared clustering spec receipt is ambiguous')
    result = rows[0]
    raw = base64.b64decode(result.pop('base64'), validate=True)
    if hashlib.sha256(raw).hexdigest() != result['sha256']:
        raise ValueError('Received cluster spec bytes differ')
    with (records / 'cluster_input_spec.json').open('xb') as handle:
        handle.write(raw)
    print('CLUSTER_INPUT_SPEC_READY', json.dumps(result, sort_keys=True))


if __name__ == '__main__':
    main()
