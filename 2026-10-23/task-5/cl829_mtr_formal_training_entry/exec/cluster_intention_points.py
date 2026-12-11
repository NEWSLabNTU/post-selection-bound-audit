"""Cluster the final valid vehicle positions in the registered 20261006 order."""

import argparse
import json
import pickle
from pathlib import Path

import h5py
import numpy as np
import sklearn
from sklearn.cluster import KMeans

from build_membership import COUNTS, assert_cpu_priority, checked_file, id_field
from reference_order import file_sha256


SEED = 20261201
CLUSTERS = 64


def vehicle_endpoints(manifest, input_paths, expected_rows):
    positions = []
    identities = set()
    current_root = None
    handle = None
    try:
        with manifest.open(encoding='utf-8') as order:
            for line in order:
                row = json.loads(line)
                if row['root_id'] != current_root:
                    if handle is not None:
                        handle.close()
                    current_root = row['root_id']
                    handle = h5py.File(checked_file(input_paths[current_root]), 'r')
                sample = handle[row['record_key']]
                identity = id_field(sample['scenario_id']), id_field(sample['center_objects_id'])
                if identity != (row['scenario_id'], row['center_objects_id']) or identity in identities:
                    raise ValueError('Clustering input disagrees with the frozen physical identities')
                identities.add(identity)
                if int(np.asarray(sample['center_objects_type'][()]).item()) != 1:
                    continue
                final_idx = int(np.asarray(sample['center_gt_final_valid_idx'][()]).item())
                trajectory = sample['center_gt_trajs']
                if not 0 <= final_idx < trajectory.shape[0] or trajectory.shape[-1] < 2:
                    raise ValueError('Invalid centre future position index')
                endpoint = trajectory[final_idx, :2]
                if not np.isfinite(endpoint).all():
                    raise ValueError('Nonfinite final centre position')
                positions.append(endpoint)
    finally:
        if handle is not None:
            handle.close()
    if len(identities) != expected_rows or len(positions) < CLUSTERS:
        raise ValueError('Clustering input population differs or has insufficient vehicles')
    return np.stack(positions)


def nearest_summary(points, cluster_centers):
    if cluster_centers.shape != (CLUSTERS, 2) or not np.isfinite(cluster_centers).all():
        raise ValueError('Expected 64 finite two-dimensional vehicle anchors')
    distances = []
    counts = np.zeros(CLUSTERS, dtype=np.int64)
    for start in range(0, len(points), 8192):
        rows = points[start:start + 8192].astype(np.float64, copy=False)
        squared = ((rows[:, None] - cluster_centers.astype(np.float64, copy=False)[None]) ** 2).sum(axis=2)
        nearest = squared.argmin(axis=1)
        distances.append(np.sqrt(squared[np.arange(len(rows)), nearest]))
        counts += np.bincount(nearest, minlength=CLUSTERS)
    distances = np.concatenate(distances)
    return {'mean_nearest_distance_m': float(distances.mean()), 'median_nearest_distance_m': float(np.median(distances)),
            'selected_by_at_least_one_per_thousand': int((counts * 1000 >= len(points)).sum()),
            'counts': counts.tolist()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('spec', type=Path)
    parser.add_argument('spec_sha256')
    parser.add_argument('output', type=Path)
    parser.add_argument('--explicit-random-state', action='store_true')
    args = parser.parse_args()
    assert_cpu_priority()
    if file_sha256(args.spec) != args.spec_sha256:
        raise ValueError('Clustering spec digest differs')
    spec = json.loads(args.spec.read_bytes())
    order = Path(spec['order']['path'])
    if spec['order']['seed'] != 20261006 or file_sha256(order) != spec['order']['sha256']:
        raise ValueError('Clustering order differs from the registered seed-20261006 manifest')
    if sklearn.__version__ != spec['sklearn_version']:
        raise ValueError('Clustering library version differs')
    default_paths = {Path(item['path']): item['sha256'] for item in spec['original_anchors']}
    if len(default_paths) != 2 or any(file_sha256(path) != digest for path, digest in default_paths.items()):
        raise ValueError('Original anchors differ from their binding')
    default_path = Path(spec['default_anchor_for_ratio'])
    if default_path not in default_paths or args.output.resolve() in default_paths:
        raise ValueError('Anchor paths differ from the input and output bindings')
    points = vehicle_endpoints(order, spec['training_h5_by_root'], COUNTS[spec['dataset']])
    np.random.seed(SEED)
    options = {'random_state': SEED} if args.explicit_random_state else {}
    fitted = KMeans(n_clusters=CLUSTERS, **options).fit(points)
    centers = fitted.cluster_centers_
    with default_path.open('rb') as handle:
        default = pickle.load(handle)['VEHICLE']
    original, fitted_summary = nearest_summary(points, default), nearest_summary(points, centers)
    default_mean = original['mean_nearest_distance_m']
    if default_mean <= 0:
        raise ValueError('Original anchor mean distance is not positive')
    with args.output.open('xb') as handle:
        pickle.dump({'VEHICLE': centers}, handle, protocol=pickle.HIGHEST_PROTOCOL)
    if any(file_sha256(path) != digest for path, digest in default_paths.items()):
        raise ValueError('Original anchors changed during clustering')
    print(json.dumps({'samples': len(points), 'dataset': spec['dataset'], 'seed': SEED,
                      'random_state_explicit': args.explicit_random_state, 'sklearn': sklearn.__version__,
                      'order_sha256': spec['order']['sha256'], 'anchors_sha256': file_sha256(args.output),
                      'fitted_over_original_mean_distance': fitted_summary['mean_nearest_distance_m'] / default_mean,
                      'original': original, 'fitted': fitted_summary}, sort_keys=True))


if __name__ == '__main__':
    main()
