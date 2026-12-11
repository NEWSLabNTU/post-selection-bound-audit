"""Inventory current CPU requests and exact training inputs disclosed by their specs."""

import argparse
import hashlib
import json
import re
from pathlib import Path

from scan_cl829_scope_records import PATTERNS


HERE = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('output')
args = parser.parse_args()
if not re.fullmatch(r'cpu_recovery_[a-z0-9_]+\.json', args.output):
    raise ValueError('Index output must be a fresh PC task filename')
records = HERE / 'records'
host_stage = {
    host: [path for path in sorted(records.glob('cpu_job_' + host + '_*'))
           if path.name.startswith(('cpu_job_' + host + '_womd_membership_', 'cpu_job_' + host + '_cluster_'))]
    for host in ('241', '243')
}
entries, candidates = [], []
paths = {
    records / 'cpu_recovery_preflight_241/request_source.sh',
    records / 'cpu_recovery_preflight_243/request_source.sh',
}
for host, stages in host_stage.items():
    for stage in stages:
        for name in ('request_source.sh', 'program.py'):
            path = stage / name
            if path.is_file():
                paths.add(path)
    for directory in sorted(records.glob('cpu_job_status_' + host + '_*_recovery*')):
        paths.add(directory / 'request_source.sh')
for path in sorted(paths):
    raw = path.read_bytes()
    rows = raw.decode('utf-8').splitlines()
    entries.append({'path': str(path.relative_to(HERE)), 'sha256': hashlib.sha256(raw).hexdigest(), 'lines': len(rows)})
    for number, line in enumerate(rows, 1):
        matches = [name for name, pattern in PATTERNS.items() if pattern.search(line)]
        if matches:
            candidates.append({'path': str(path.relative_to(HERE)), 'line': number, 'kinds': matches, 'source': line[:1000]})

womd_path = records / 'cpu_job_241_womd_membership_prepare_v1/womd_membership_spec.json'
womd = json.loads(womd_path.read_bytes())
for row in womd['roots']:
    root_id = row['reference']['root_id']
    if not re.fullmatch(r'training-\d{5}', root_id):
        raise ValueError('Unknown WOMD training root: ' + root_id)
    label = root_id.split('-')[-1]
    ref = '/home/thsxw/cl417_evo_relocated/womd_train/cache_v2/' + root_id
    build = '/home/thsxw/cl722_supp06_20261129/products/' + label + '/lzf'
    for role, expected in [('reference', ref), ('mtr', build)]:
        if (row[role]['h5_path'] != expected + '/0.h5' or
                row[role]['file_list_path'] != expected + '/file_list.pkl'):
            raise ValueError('WOMD training input differs from the exact path rule')

datasets = {}
for host, stages in host_stage.items():
    path = records / ('cpu_job_' + host + '_cluster_prepare_v1') / 'cluster_input_spec.json'
    if not path.is_file():
        continue
    spec = json.loads(path.read_bytes())
    roots = spec['training_h5_by_root']
    if host == '241':
        trained = {row['reference']['root_id']: row['mtr']['h5_path'] for row in womd['roots']}
        if roots != trained:
            raise ValueError('WOMD cluster inputs are not the exact bound training files')
    else:
        seen = set()
        for key, actual in roots.items():
            match = re.fullmatch(r'train-s02-batch-(\d{4})-wayformer-full(?:-a\d+)?', key)
            if match is None:
                raise ValueError('Unexpected nuPlan root name')
            label = match[1]
            seen.add(label)
            expected = ('/mnt/disk1/thsxw/cl722_supp04_20261129/lzf768/0.h5' if label == '0001' else
                        f'/mnt/disk1/thsxw/cl722_supp06_20261129/products/train-s02-batch-{label}/lzf/0.h5')
            if actual != expected:
                raise ValueError('Unexpected nuPlan H5 path: ' + actual)
        if len(roots) != 20 or seen != {f'{n:04d}' for n in range(1, 21)}:
            raise ValueError('nuPlan training root population differs')
    datasets[host] = {'training_inputs': roots, 'order': spec['order'], 'anchors': spec['original_anchors'],
                      'spec_sha256': hashlib.sha256(path.read_bytes()).hexdigest()}
target = records / args.output
result = {'request_and_programs': entries, 'lexical_candidates': candidates,
          'womd_membership_roots': len(womd['roots']), 'cluster_inputs': datasets,
          'limits': ['Saved request and decoded program text only, not a kernel trace.',
                     'Opaque libraries and local tool calls are not covered by the lexical scan.',
                     'Nightly GPU candidate bytes are local and outside the CPU request scan.']}
with target.open('x', encoding='utf-8') as handle:
    json.dump(result, handle, indent=2, sort_keys=True)
    handle.write('\n')
print('CPU_RECOVERY_SCOPE_INDEX', json.dumps({'file': str(target), 'sha256': hashlib.sha256(target.read_bytes()).hexdigest(),
      'sources': len(entries), 'lexical_candidates': len(candidates), 'datasets': sorted(datasets)}, sort_keys=True))
