"""Materialize the two independent synthetic inputs and exercise one digest-bound join."""

import hashlib
import json
import sys
from pathlib import Path

from day_bands import SYSTEMS
from postlabel_analysis import analyze, DELTA
from rehearse_analysis import fixture, load


def write_bytes(path, obj):
    raw = (json.dumps(obj, ensure_ascii=False, sort_keys=True, allow_nan=False) + '\n').encode('utf-8')
    with path.open('xb') as out:
        out.write(raw)
    return hashlib.sha256(raw).hexdigest()


def joined(path, binding):
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != binding:
        raise ValueError('synthetic handoff digest mismatch')
    parsed = json.loads(raw)
    if parsed['scope'] != 'synthetic':
        raise ValueError('this test accepts synthetic data only')
    return {int(system): value for system, value in parsed['systems'].items()}


def main(workspace, out):
    packages, labels = fixture()
    sealed = out / 'prelabel.json'
    targets = out / 'synthetic_labels.json'
    binding = {sealed.name: write_bytes(sealed, {'scope': 'synthetic', 'systems': packages}),
               targets.name: write_bytes(targets, {'scope': 'synthetic', 'systems': labels})}
    manifest = out / 'binding.json'
    write_bytes(manifest, binding)
    storage = json.loads(manifest.read_bytes())
    prelabel = joined(sealed, storage[sealed.name])
    synthetic_truth = joined(targets, storage[targets.name])
    for system in SYSTEMS:
        keys = [window['key'] for window in prelabel[system]['windows']]
        if len(keys) != len(set(keys)) or set(keys) != set(synthetic_truth[system]):
            raise ValueError('synthetic join identity differs')
    stat = load('frozen_stat', workspace / 'cl162_policy_pipeline_code/code/inputs/stat_inference.py',
                'f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df')
    refs = {'theta1': (0., DELTA), 'theta2': (0.,), 'theta3': (0.,), 'theta4': (0.,)}
    result = analyze(prelabel, synthetic_truth, stat, refs)
    previous = json.loads((out.parent / 'synthetic_tables.json').read_bytes())
    normalized = json.loads(json.dumps(result, allow_nan=False))
    if normalized != previous:
        raise ValueError('synthetic package path and prior dict-driven result differ')
    print(json.dumps({'scope': 'synthetic', 'joined_label_files': 1, 'tables_matching': len(result['tables']),
                      'expected_tables': len(previous['tables']), 'input_sha256': storage}, sort_keys=True))


if __name__ == '__main__':
    main(*(Path(arg).resolve() for arg in sys.argv[1:]))
