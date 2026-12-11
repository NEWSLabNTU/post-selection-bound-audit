"""Materialize the registered ordered training endpoints once for independent KMeans runs."""

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

from build_membership import COUNTS, assert_cpu_priority
from cluster_intention_points import vehicle_endpoints
from reference_order import file_sha256


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('spec', type=Path)
    parser.add_argument('spec_sha256')
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    assert_cpu_priority()
    if file_sha256(args.spec) != args.spec_sha256:
        raise ValueError('Cluster input spec differs')
    spec = json.loads(args.spec.read_bytes())
    order = Path(spec['order']['path'])
    if spec['order']['seed'] != 20261006 or file_sha256(order) != spec['order']['sha256']:
        raise ValueError('Endpoint extraction is not bound to the registered seed-20261006 order')
    originals = {Path(item['path']): item['sha256'] for item in spec['original_anchors']}
    if len(originals) != 2 or any(file_sha256(path) != digest for path, digest in originals.items()):
        raise ValueError('Native anchors differ from their prior binding')
    points = vehicle_endpoints(order, spec['training_h5_by_root'], COUNTS[spec['dataset']])
    args.output.mkdir()
    target = args.output / 'endpoints.npy'
    with target.open('xb') as handle:
        np.save(handle, points, allow_pickle=False)
    result = {'dataset': spec['dataset'], 'member_rows': COUNTS[spec['dataset']],
              'vehicle_endpoints': len(points), 'dtype': points.dtype.str, 'shape': list(points.shape),
              'array_sha256': hashlib.sha256(np.ascontiguousarray(points).tobytes()).hexdigest(),
              'points': {'path': str(target), 'sha256': file_sha256(target)},
              'spec_sha256': args.spec_sha256, 'order_sha256': spec['order']['sha256'],
              'numpy': np.__version__}
    if any(file_sha256(path) != digest for path, digest in originals.items()):
        raise ValueError('A native anchor changed during endpoint extraction')
    with (args.output / 'complete.json').open('x', encoding='utf-8') as handle:
        json.dump(result, handle, sort_keys=True, indent=2)
        handle.write('\n')
    print('CLUSTER_ENDPOINTS_COMPLETE', json.dumps(result, sort_keys=True), flush=True)


if __name__ == '__main__':
    main()
