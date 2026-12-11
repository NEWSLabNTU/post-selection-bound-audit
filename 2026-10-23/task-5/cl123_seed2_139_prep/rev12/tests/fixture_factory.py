"""Fixtures for the CL v0.94 tests.  Every value here is SYNTHETIC, for tests only (approval note line 35).

Nothing in this file may reach RUN_CONFIG_TEMPLATE_v2.json, become a default, or enter a formal run.  The batch size, paths,
budgets, GPU id 0 and root names below were picked to exercise code paths and carry no meaning for the real training.  The GPU id
is labeled a test id: it picks nothing for a real application (approval note item 1)."""
import copy
import hashlib
import io
import json
import os
import pickle
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DELIVERY = os.path.dirname(HERE)
ROOT = os.path.join(DELIVERY, 'src')
STANDINS = os.path.join(HERE, 'standins')
SYNTHETIC_TEST_GPU_ID = 0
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


def route_sources(root=STANDINS):
    """Every file of the stand-in tree the route may load, by SHA, as a real config binds them."""
    out = {}
    for base, _dirs, names in os.walk(os.path.join(root, 'unitraj')):
        for name in names:
            if name.endswith('.py'):
                full = os.path.join(base, name)
                out[os.path.relpath(full, root).replace(os.sep, '/')] = sha_file(full)
    return out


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
        self.frozen_root_path = os.path.join(base, 'frozen_roots.json')
        basis = os.path.join(base, 'acceptance_basis.json')
        write_json(basis, {'synthetic': True})
        self.frozen_roots = [{'root_id': r['root_id'], 'artifact_sha256': r['artifact_sha256'], 'h5_name': '0.h5',
                              'file_list_sha256': sha_file(os.path.join(r['h5_dir'], 'file_list.pkl')),
                              'acceptance': {'state': 'COMMITTED', 'basis': binding(basis)}} for r in self.roots]
        write_json(self.frozen_root_path, {'schema': 'cl94-frozen-roots-v1', 'roots': self.frozen_roots})
        self.purelib = os.path.join(base, 'purelib')
        os.makedirs(self.purelib)
        self.pth = {}
        for name in entry_config.ACCEPTED_PTH:
            with open(os.path.join(self.purelib, name), 'w', encoding='utf-8', newline='\n') as handle:
                handle.write('# synthetic stand-in, never on a site path\n')
            self.pth[name] = sha_file(os.path.join(self.purelib, name))
        with open(os.path.join(self.purelib, 'key_module.py'), 'w', encoding='utf-8', newline='\n') as handle:
            handle.write('# synthetic key file\n')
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

    def application(self, runs, name='application.json'):
        """Synthetic list of test runs: {run_identity: output_name or reservation}.  Real ones are written by a test application."""
        path = write_json(os.path.join(self.base, name), {
            'schema': 'cl94-test-application-v1', 'stage_name': entry_config.STAGE_NAME,
            'stage_test_cap_bytes': entry_config.STAGE_TEST_CAP_BYTES, 'runs': runs})
        return binding(path)

    def synthetic_values(self, output_name='out'):
        output = os.path.join(self.base, output_name)
        return {
            'run_phase': 'formal', 'run_identity': 'syn-' + output_name, 'accumulate_grad_batches': 1,
            'ledger_endpoint': {'kind': 'tcp', 'host': '127.0.0.1', 'port': 9}, 'test_application': self.application(
                [{'run_identity': 'syn-' + output_name, 'output_dir': output, 'budget_reservation_bytes': 10_000_000_000}]),
            'interpreter_path': sys.executable, 'site_pth_bindings': {'purelib': self.purelib, 'files': dict(self.pth)},
            'entry_code_sha256': {'train_entry.py': sha_file(os.path.join(ROOT, 'train_entry.py'))},
            'bound_import_sha256': {'key_module.py': sha_file(os.path.join(self.purelib, 'key_module.py'))},
            'frozen_root_record': binding(self.frozen_root_path), 'budget_verification_reserve_bytes': 5_000_000,
            'fixture_root': self.base,
            'fixture_budget': {'free_bytes': 9_000_000_000_000},
            'seed': 20261006, 'first_seed_lineage_sha256': None, 'exp_name': 'synthetic', 'output_dir': output,
            'write_domain': output, 'debug': False, 'accelerator': 'cpu', 'devices': 1, 'strategy': 'auto',
            'train_shuffle': self.shuffle, 'drop_last': self.drop_last, 'use_cache': True, 'cache_path': self.cache,
            'train_roots': copy.deepcopy(self.roots), 'frozen_h_manifest': binding(self.frozen_path), 'load_num_workers': 0,
            'logger': 'none', 'profiler': 'none', 'precision': '32-true', 'float32_matmul_precision': 'highest',
            'multistep_lr_adapter': 'drop_verbose_keyword_v1', 'gpu_allocator_limit_mib': None, 'lr_scale_with_batch': False, 'learning_rate': 0.01,
            'train_batch_size': self.batch_size, 'required_process_env': {}, 'upstream_config_yaml': binding(self.config_yaml),
            'method_yaml': binding(self.method_yaml), 'unitraj_root': STANDINS,
            'bound_source_sha256': route_sources(),
            'preregistered_recovery_reasons': ['synthetic_node_failure'], 'budget_reservation_bytes': 10_000_000_000,
            'budget_save_hard_limit_bytes': 50_000_000, 'budget_log_reserve_bytes': 5_000_000,
            'budget_recovery_copy_reserve_bytes': 1000, 'budget_failure_retention_reserve_bytes': 5_000_000,
            'segment': {'max_epochs': 2, 'sample_indices_file': binding(self.indices_path), 'compare_checkpoint_epochs': [1, 2]},
            'coverage_declared': {'agent_mask_branches': ['synthetic-branch-a'], 'deterministic_op_paths': ['synthetic-path-a']},
            # rev11 (CL117): the four new fields at the values that keep the rev10 path; data_order_seed equals seed
            'data_order_seed': 20261006, 'h5_path_map': None, 'local_budget': None, 'gpu_bus_id': None,
            'cpu_numerics_env': None,  # rev12 (CL123): the value that keeps the rev11 path
        }

    def formal_values(self, output_name='out', control_name='control', workers=0, overrides=None):
        """CL v0.99 formal branch, synthetic: a formal run application file bound by SHA, a control path outside the output root,
        F7 word for word, a cap.  Every value is for tests only; the control directory is made empty and no request is written."""
        values = self.synthetic_values(output_name)
        control_dir = os.path.join(self.base, control_name)
        os.makedirs(control_dir, exist_ok=True)
        values.update(load_num_workers=workers, formal_stage_cap_bytes=entry_config.STAGE_TEST_CAP_BYTES,
                      controlled_stop={'control_path': os.path.join(control_dir, 'stop_request.json')},
                      preregistered_recovery_reasons=list(entry_config.F7_RECOVERY_REASONS))
        values.update(overrides or {})
        row = {k: values[k] for k in ('run_identity', 'output_dir', 'devices', 'budget_reservation_bytes', 'budget_save_hard_limit_bytes',
                                      'budget_log_reserve_bytes', 'budget_recovery_copy_reserve_bytes', 'budget_failure_retention_reserve_bytes',
                                      'budget_verification_reserve_bytes', 'controlled_stop', 'load_num_workers', 'gpu_allocator_limit_mib', 'seed')}
        path = write_json(os.path.join(self.base, 'formal_application_%s.json' % output_name), {
            'schema': 'cl99-formal-run-application-v1', 'stage_name': entry_config.STAGE_NAME,
            'formal_stage_cap_bytes': values['formal_stage_cap_bytes'], 'runs': [row]})
        values['formal_run_application'] = binding(path)
        return values

    def write_formal_branch_config(self, name='formal_branch.json', output_name='out', workers=0, overrides=None, drop=()):
        """Test mode, formal branch: the values arrive as synthetic values, the application binding among them."""
        doc = entry_config.template()
        synthetic = self.formal_values(output_name, control_name='control_' + output_name, workers=workers, overrides=overrides)  # one control path per run
        for key in drop:
            synthetic.pop(key, None)
        doc['synthetic_fixture'] = True
        doc['synthetic_test_values'] = synthetic
        path = write_json(os.path.join(self.base, name), doc)
        return path, sha_file(path), synthetic

    def resume_values(self, parents, records=()):
        """Synthetic parent bindings; `parents` is a list of (root_id, output path)."""
        return {'parent_roots': [{'root_id': r, 'path': p, 'lineage_sha256': sha_file(os.path.join(p, 'RUN_LINEAGE.jsonl'))} for r, p in parents],
                'verification_roots': [binding(x) for x in records], 'approved_verification_rule_version': 'cl94-crossroot-v1'}

    def write_config(self, name='config.json', output_name='out', overrides=None, drop=()):
        """Template fields stay pending; values arrive only through synthetic_test_values, as test mode requires."""
        doc = entry_config.template()
        synthetic = self.synthetic_values(output_name)
        synthetic.update(overrides or {})
        for key in drop:
            synthetic.pop(key, None)
        if 'approved_environment_exceptions' in synthetic:  # a real field with a real default: test mode takes no synthetic stand-in for it
            doc['fields']['approved_environment_exceptions']['value'] = synthetic.pop('approved_environment_exceptions')
        doc['synthetic_fixture'] = True
        doc['synthetic_test_values'] = synthetic
        path = write_json(os.path.join(self.base, name), doc)
        return path, sha_file(path)

    def write_formal_config(self, name='formal.json', overrides=None, output_name='out_formal', keep_pending=()):
        """Every field filled and no synthetic marker: a run that passes all config checks and must still be refused."""
        doc = entry_config.template()
        synthetic = self.synthetic_values(output_name)
        synthetic.update(overrides or {})
        for key, value in synthetic.items():
            if key in doc['fields'] and key not in keep_pending:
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
