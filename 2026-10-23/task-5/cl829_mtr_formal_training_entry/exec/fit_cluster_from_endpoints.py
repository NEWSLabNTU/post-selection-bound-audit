"""Run one independent, seed-bound KMeans fit on the exact frozen endpoint bytes."""

import argparse
import hashlib
import json
import pickle
from pathlib import Path

import numpy as np
import sklearn
from sklearn.cluster import KMeans

from build_membership import COUNTS, assert_cpu_priority, checked_file
from cluster_intention_points import CLUSTERS, SEED, nearest_summary
from reference_order import file_sha256


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('spec', type=Path)
    parser.add_argument('spec_sha256')
    parser.add_argument('endpoints', type=Path)
    parser.add_argument('endpoints_sha256')
    parser.add_argument('output', type=Path)
    parser.add_argument('--explicit-random-state', action='store_true')
    args = parser.parse_args()
    assert_cpu_priority()
    if file_sha256(args.spec) != args.spec_sha256 or file_sha256(args.endpoints) != args.endpoints_sha256:
        raise ValueError('Clustering spec or endpoint receipt changed')
    spec = json.loads(args.spec.read_bytes())
    receipt = json.loads(args.endpoints.read_bytes())
    if (receipt['spec_sha256'] != args.spec_sha256 or receipt['dataset'] != spec['dataset']
            or receipt['member_rows'] != COUNTS[spec['dataset']] or spec['order']['seed'] != 20261006
            or receipt['order_sha256'] != spec['order']['sha256']
            or file_sha256(spec['order']['path']) != spec['order']['sha256']):
        raise ValueError('Endpoint provenance differs from the complete training membership and order')
    if sklearn.__version__ != spec['sklearn_version'] or np.__version__ != receipt['numpy']:
        raise ValueError('Bound clustering library version differs')
    point_path = checked_file(receipt['points']['path'])
    if file_sha256(point_path) != receipt['points']['sha256']:
        raise ValueError('Endpoint cache bytes differ')
    points = np.load(point_path, allow_pickle=False)
    if (list(points.shape) != receipt['shape'] or points.dtype.str != receipt['dtype']
            or len(points) != receipt['vehicle_endpoints'] or points.ndim != 2 or points.shape[1] != 2
            or not np.isfinite(points).all()
            or hashlib.sha256(np.ascontiguousarray(points).tobytes()).hexdigest() != receipt['array_sha256']):
        raise ValueError('Endpoint array identity differs')
    originals = {Path(item['path']): item['sha256'] for item in spec['original_anchors']}
    default = Path(spec['default_anchor_for_ratio'])
    if (len(originals) != 2 or default not in originals or args.output.resolve() in originals
            or any(file_sha256(path) != digest for path, digest in originals.items())):
        raise ValueError('Original anchor bindings differ')
    np.random.seed(SEED)
    options = {'random_state': SEED} if args.explicit_random_state else {}
    centers = KMeans(n_clusters=CLUSTERS, **options).fit(points).cluster_centers_
    with default.open('rb') as handle:
        native = pickle.load(handle)['VEHICLE']
    native_summary = nearest_summary(points, native)
    fitted_summary = nearest_summary(points, centers)
    if native_summary['mean_nearest_distance_m'] <= 0:
        raise ValueError('Native anchor mean distance is not positive')
    with args.output.open('xb') as handle:
        pickle.dump({'VEHICLE': centers}, handle, protocol=pickle.HIGHEST_PROTOCOL)
    if any(file_sha256(path) != digest for path, digest in originals.items()):
        raise ValueError('A native anchor changed during fitting')
    print('CLUSTER_FIT_COMPLETE', json.dumps({'dataset': spec['dataset'], 'seed': SEED,
          'random_state_explicit': args.explicit_random_state, 'sklearn': sklearn.__version__,
          'samples': len(points), 'points_sha256': receipt['points']['sha256'],
          'order_sha256': spec['order']['sha256'], 'anchors_sha256': file_sha256(args.output),
          'fitted_over_original_mean_distance': fitted_summary['mean_nearest_distance_m'] / native_summary['mean_nearest_distance_m'],
          'original': native_summary, 'fitted': fitted_summary}, sort_keys=True), flush=True)


if __name__ == '__main__':
    main()
