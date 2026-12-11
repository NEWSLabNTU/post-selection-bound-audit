"""Fixtures for the CL v0.89 tests.  Every value here is SYNTHETIC, for tests only (approval note line 35).

Nothing in this file may reach RUN_CONFIG_TEMPLATE.json, become a default, or enter a formal run.  The batch size, paths,
budgets and root names below were picked to exercise code paths and carry no meaning for the real training."""
import copy
import hashlib
import io
import json
import os
import pickle
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
STANDINS = os.path.join(HERE, 'standins')
for path in (ROOT, HERE):
    if path not in sys.path:
        sys.path.insert(0, path)

import entry_config  # noqa: E402
import entry_samples  # noqa: E402


def sha_bytes(data):
    return hashlib.sha256(data).hexdigest()


def sha_file(path):
    with open(path, 'rb') as handle:
        return sha_bytes(handle.read())


def binding(path):
    return {'path': path, 'sha256': sha_file(path)}


def write_json(path, value):
    with open(path, 'w', encoding='utf-8', newline='\n') as handle:
        json.dump(value, handle, ensure_ascii=False, sort_keys=True)
    return path


class Fixture:
    def __init__(self, base, roots=2, samples=6, batch_size=4, shuffle=True, drop_last=False, extra_root_keys=0,
                 max_data_num=None, method_overrides=None):
        self.base = base
        self.cache = os.path.join(base, 'cache')
        self.roots, self.frozen = [], []
        rng = np.random.RandomState(7)
        for r in range(roots):
            phase = 'syn-root-%d' % r
            h5_dir = os.path.join(self.cache, 'h5', phase)
            os.makedirs(h5_dir)
            h5_path = os.path.join(h5_dir, '0.h5')
            groups, file_list = {}, {}
            count = samples + (extra_root_keys if r == 0 else 0)
            for i in range(count):
                key = '%s_sample-0-%d-0' % (phase, i)
                groups[key] = {'x': rng.rand(4).astype(np.float32), 'y': rng.rand(2).astype(np.float32),
                               'center_objects_type': np.int64(1), 'scenario_id': np.bytes_(b'syn')}
                file_list[key] = {'h5_path': h5_path, 'kalman_difficulty': np.zeros(1)}
            with open(h5_path, 'wb') as handle:
                pickle.dump(groups, handle)
            with open(os.path.join(h5_dir, 'file_list.pkl'), 'wb') as handle:
                pickle.dump(file_list, handle)
            artifact = sha_file(h5_path)
            self.roots.append({'root_id': phase, 'artifact_sha256': artifact, 'train_data_path': 'synthetic/%s/h5' % phase,
                               'h5_dir': h5_dir, 'h_count': samples, 'max_data_num': max_data_num, 'starting_frame': 0})
            for i in range(samples):
                self.frozen.append({'root_id': phase, 'artifact_sha256': artifact, 'h5_name': '0.h5',
                                    'record_key': '%s_sample-0-%d-0' % (phase, i)})
        self.frozen_path = os.path.join(base, 'frozen_h.jsonl')
        with open(self.frozen_path, 'wb') as handle:
            handle.write(entry_samples.manifest_bytes(self.frozen))
        method = {'model_name': 'autobot', 'max_epochs': 100, 'learning_rate': 0.01, 'learning_rate_sched': [2, 3],
                  'train_batch_size': 128, 'grad_clip_norm': 5}
        method.update(method_overrides or {})
        self.config_yaml = write_json(os.path.join(base, 'config_fixture.yaml'),
                                      {'exp_name': 'test', 'val_data_path': ['synthetic/val'], 'store_data_in_memory': False,
                                       'use_cache': False, 'overwrite_cache': False, 'seed': 42})
        self.method_yaml = write_json(os.path.join(base, 'method_fixture.yaml'), method)
        self.indices_path = write_json(os.path.join(base, 'segment_indices.json'), list(range(0, min(8, roots * samples))))
        self.batch_size, self.shuffle, self.drop_last = batch_size, shuffle, drop_last

    def synthetic_values(self, output_name='out'):
        output = os.path.join(self.base, output_name)
        return {
            'fixture_root': self.base,
            'fixture_budget': {'free_bytes': 9_000_000_000_000},
            'seed': 20261006, 'first_seed_lineage_sha256': None, 'exp_name': 'synthetic', 'output_dir': output,
            'write_domain': output, 'debug': False, 'accelerator': 'cpu', 'devices': [0], 'strategy': 'auto',
            'train_shuffle': self.shuffle, 'drop_last': self.drop_last, 'use_cache': True, 'cache_path': self.cache,
            'train_roots': copy.deepcopy(self.roots), 'frozen_h_manifest': binding(self.frozen_path), 'load_num_workers': 0,
            'logger': 'none', 'profiler': 'none', 'precision': '32-true', 'float32_matmul_precision': 'highest',
            'multistep_lr_adapter': 'none', 'lr_scale_with_batch': False, 'learning_rate': 0.01,
            'train_batch_size': self.batch_size, 'required_process_env': {}, 'upstream_config_yaml': binding(self.config_yaml),
            'method_yaml': binding(self.method_yaml), 'unitraj_root': STANDINS,
            'bound_source_sha256': {'unitraj/models/__init__.py': sha_file(os.path.join(STANDINS, 'unitraj', 'models', '__init__.py'))},
            'preregistered_recovery_reasons': ['synthetic_node_failure'], 'budget_reservation_bytes': 10_000_000_000,
            'budget_save_hard_limit_bytes': 50_000_000, 'budget_log_reserve_bytes': 1000,
            'budget_recovery_copy_reserve_bytes': 1000, 'budget_failure_retention_reserve_bytes': 1000,
            'segment': {'max_epochs': 2, 'sample_indices_file': binding(self.indices_path), 'compare_checkpoint_epochs': [1, 2]},
            'coverage_declared': {'agent_mask_branches': ['synthetic-branch-a'], 'deterministic_op_paths': ['synthetic-path-a']},
        }

    def write_config(self, name='config.json', output_name='out', overrides=None, drop=()):
        """Template fields stay pending; values arrive only through synthetic_test_values, as test mode requires."""
        doc = entry_config.template()
        synthetic = self.synthetic_values(output_name)
        synthetic.update(overrides or {})
        for key in drop:
            synthetic.pop(key, None)
        doc['synthetic_fixture'] = True
        doc['synthetic_test_values'] = synthetic
        path = write_json(os.path.join(self.base, name), doc)
        return path, sha_file(path)

    def write_formal_config(self, name='formal.json', overrides=None):
        """Every field filled and no synthetic marker: a run that passes all config checks and must still be refused."""
        doc = entry_config.template()
        synthetic = self.synthetic_values('out_formal')
        synthetic.update(overrides or {})
        for key, value in synthetic.items():
            if key in doc['fields']:
                doc['fields'][key]['value'] = value
        path = write_json(os.path.join(self.base, name), doc)
        return path, sha_file(path)


def capture(function, *args):
    """Call a printing entry point; return (result, the last JSON line it printed)."""
    buffer = io.StringIO()
    stdout = sys.stdout
    sys.stdout = buffer
    try:
        result = function(*args)
    finally:
        sys.stdout = stdout
    lines = [line for line in buffer.getvalue().splitlines() if line.startswith('{')]
    return result, (json.loads(lines[-1]) if lines else None)
