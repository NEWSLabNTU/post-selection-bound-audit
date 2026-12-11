"""Local rehearsal of worker_v073 (no network, no server): a temp tree with a synthetic 81-frame scene, a fake code dir
whose dev_filter_confirm keeps the real confirm_scene but builds the instance from the real c190bd89 `preprocess` and
`trajectory_filter` source (extracted with ast), and a fake metadrive module carrying the real get_object_summary
source.  Checks: the worker exits 0, its branch reconstruction matches the frozen filter's return, a float32 ego with
moving distance just above 2 m is kept and a 1.5 m vehicle is dropped, the dev crosscheck agrees, the tree is
unchanged.  Run with the local python (needs numpy)."""
import ast
import hashlib
import json
import os
import pickle
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SRC = Path(r'D:\Codex\2026-10-23\task-5\task_D_v0_48_streaming_feasibility\sources')
BASE = SRC / 'unitraj/datasets/base_dataset.py'
SDF = SRC / 'metadrive/scenario/scenario_description.py'
CU = SRC / 'unitraj/datasets/common_utils.py'


def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def func_source(path, cls, name):
    tree = ast.parse(Path(path).read_text(encoding='utf-8'))
    for node in ast.walk(tree):
        if isinstance(node, ast.ClassDef) and (cls is None or node.name == cls):
            for item in node.body:
                if isinstance(item, ast.FunctionDef) and item.name == name:
                    return ast.get_source_segment(Path(path).read_text(encoding='utf-8'), item)
        if cls is None and isinstance(node, ast.FunctionDef) and node.name == name:
            return ast.get_source_segment(Path(path).read_text(encoding='utf-8'), node)
    raise KeyError(name)


def indent(src):
    return '\n'.join('    ' + l for l in src.splitlines())


def main():
    assert sha(BASE).startswith('c190bd89') and sha(SDF).startswith('f4b440f4')
    tmp = Path(tempfile.mkdtemp(prefix='cl73_worker_'))
    try:
        code = tmp / 'code'
        (code / 'unitraj/datasets').mkdir(parents=True)
        (tmp / 'md/metadrive/scenario').mkdir(parents=True)
        for d in ('md/metadrive', 'md/metadrive/scenario'):
            (tmp / d / '__init__.py').write_text('', encoding='utf-8')
        gos = func_source(SDF, 'ScenarioDescription', 'get_object_summary')
        (tmp / 'md/metadrive/scenario/scenario_description.py').write_text(
            'import numpy as np\nclass ScenarioDescription(dict):\n    class SUMMARY:\n        TYPE = "type"\n'
            '        OBJECT_ID = "object_id"\n        TRACK_LENGTH = "track_length"\n        MOVING_DIST = "moving_distance"\n'
            '        VALID_LENGTH = "valid_length"\n        CONTINUOUS_VALID_LENGTH = "continuous_valid_length"\n\n'
            '    @staticmethod\n' + indent(gos.split('\n', 1)[1] if gos.startswith('@') else gos) + '\n', encoding='utf-8')
        pre = func_source(BASE, 'BaseDataset', 'preprocess')
        flt = func_source(BASE, 'BaseDataset', 'trajectory_filter')
        gm = func_source(CU, None, 'generate_mask')
        (code / 'unitraj/datasets/base_dataset.py').write_text(
            'import numpy as np\nfrom collections import defaultdict\nobject_type = defaultdict(lambda: 4, {"VEHICLE": 1})\n'
            'polyline_type = {}\nclass MetaDriveType:\n    VEHICLE = "VEHICLE"\n' + gm + '\n'
            'def read_scenario(root, mapping, name):\n    import pickle, os\n'
            '    return pickle.load(open(os.path.join(root, mapping[name], name), "rb"))\n'
            'class BaseDataset:\n' + indent(pre) + '\n\n' + indent(flt) + '\n', encoding='utf-8')
        real_df = (ROOT / 'dev_filter_confirm.py').read_text(encoding='utf-8')
        cs = func_source(ROOT / 'dev_filter_confirm.py', None, 'confirm_scene')
        df = ('import hashlib, json, os, sys, types\nfrom pathlib import Path\n' + func_source(ROOT / 'dev_filter_confirm.py', None, 'sha_file')
              + '\n' + func_source(ROOT / 'dev_filter_confirm.py', None, '_num') + '\n' + cs + '\n'
              'def native_instance(plan):\n    sys.path.insert(0, %r)\n    sys.path.insert(0, %r)\n'
              '    import importlib.util\n    spec = importlib.util.spec_from_file_location("unitraj.datasets.base_dataset", %r)\n'
              '    m = importlib.util.module_from_spec(spec); sys.modules["unitraj.datasets.base_dataset"] = m; spec.loader.exec_module(m)\n'
              '    class AutoBotDataset(m.BaseDataset):\n        pass\n'
              '    ds = AutoBotDataset.__new__(AutoBotDataset)\n'
              '    ds.config = {"past_len": 21, "future_len": 60, "trajectory_sample_interval": 1, "only_train_on_ego": False,'
              ' "object_type": ["VEHICLE"]}\n    ds.is_validation, ds.starting_frame = False, 0\n    return ds, m.read_scenario\n'
              % (str(tmp / 'md'), str(code), str(code / 'unitraj/datasets/base_dataset.py')))
        assert 'def confirm_scene' in real_df
        (code / 'dev_filter_confirm.py').write_text(df, encoding='utf-8')
        sys.path.insert(0, str(tmp / 'md'))
        import numpy as np
        from metadrive.scenario.scenario_description import ScenarioDescription as SD
        n = 81
        t = np.arange(n, dtype=np.float64)
        ego_pos = np.stack([t * (2.0004 / 80), np.zeros(n), np.zeros(n)], 1).astype(np.float32)
        slow = np.stack([t * (1.5 / 80), np.ones(n), np.zeros(n)], 1).astype(np.float32)

        def track(pos, typ, valid=None):
            return {'type': typ, 'state': {'position': pos, 'length': np.full(n, 4.0, np.float32), 'width': np.full(n, 2.0, np.float32),
                                           'height': np.full(n, 1.5, np.float32), 'heading': np.zeros(n, np.float32),
                                           'velocity': np.zeros((n, 2), np.float32),
                                           'valid': np.ones(n, bool) if valid is None else valid}, 'metadata': {'track_length': n}}
        half = np.zeros(n, bool)
        half[:30] = True
        tracks = {'ego': track(ego_pos, 'VEHICLE'), 'slow': track(slow, 'VEHICLE'), 'cone': track(slow.copy(), 'TRAFFIC_CONE'),
                  'gone': track(ego_pos.copy() * 3, 'VEHICLE', half)}
        scen = {'tracks': tracks, 'map_features': {}, 'dynamic_map_states': {}, 'length': n,
                'metadata': {'sdc_id': 'ego', 'scenario_id': 'rehearsal01', 'ts': list(t / 10), 'dataset': 'x',
                             'object_summary': {k: SD.get_object_summary(v, k) for k, v in tracks.items()}}}
        sroot = tmp / 'scenes/index'
        (tmp / 'scenes/recordings/000001/scenarios').mkdir(parents=True)
        sroot.mkdir(parents=True)
        name = 'sd_nuplan_v1.1_rehearsal01.pkl'
        scene_path = tmp / 'scenes/recordings/000001/scenarios' / name
        scene_path.write_bytes(pickle.dumps(scen))
        rel = os.path.join('..', 'recordings', '000001', 'scenarios')
        (sroot / 'dataset_mapping.pkl').write_bytes(pickle.dumps({name: rel}))
        files = [{'label': 'dev_filter_confirm.py', 'path': str(code / 'dev_filter_confirm.py'), 'sha256': sha(code / 'dev_filter_confirm.py')},
                 {'label': 'scene', 'path': str(scene_path), 'sha256': sha(scene_path)}]
        params = {'files': files, 'code_dir': str(code), 'native': {}, 'mapping_path': str(sroot / 'dataset_mapping.pkl'),
                  'export_name': name, 'scenario_root': str(sroot), 'scene_path': os.path.normpath(str(scene_path)),
                  'scene_sha256': sha(scene_path), 'scenario_id': 'rehearsal01', 'metadrive_sha256': 'f4b440f4-not-on-this-host'}
        before = sorted((str(p), p.stat().st_mtime_ns) for p in tmp.rglob('*') if p.is_file())
        env = {**os.environ, 'CL73_PARAMS': json.dumps(params)}
        src = (HERE / 'worker_v073.py').read_text(encoding='utf-8')
        cp = subprocess.run([sys.executable, '-B', '-I', '-c', src, '/dev/stdin'], capture_output=True, env=env, timeout=300)
        after = sorted((str(p), p.stat().st_mtime_ns) for p in tmp.rglob('*') if p.is_file() and '__pycache__' not in str(p))
        out = json.loads(cp.stdout.decode().strip().splitlines()[-1])
        assert cp.returncode == 0 and not out['errors'], (cp.returncode, out['errors'], cp.stderr.decode()[-2000:])
        flt_out = out['filter']
        assert flt_out['filter_invoked'] and flt_out['branch_prediction_matches_return']
        assert flt_out['ego_selected'] and flt_out['filter_returned_ids'] == ['ego']
        first = {r['track_id']: r['first_exclusion_branch'] for r in flt_out['captured']['rows']}
        assert first == {'ego': None, 'slow': 'moving_distance_lt_2_0_and_VEHICLE', 'cone': 'type_not_in_VEHICLE_PEDESTRIAN_CYCLIST',
                         'gone': 'valid_ratio_lt_0_5'}, first
        assert out['dev_filter_confirm_crosscheck']['verdict'] == 'EGO_KEPT'
        assert out['scene']['ego']['state_arrays']['position'] == {'dtype': 'float32', 'shape': [81, 3]}
        assert out['object_summary']['stored_vs_recomputed_all_tracks']['tracks_with_any_difference'] == 0
        assert before == after
        print(json.dumps({'status': 'PASS', 'returncode': cp.returncode, 'stdout_bytes': len(cp.stdout),
                          'ego_moving_distance': out['object_summary']['ego_recomputed']['moving_distance'],
                          'ego_moving_distance_float64_copy': out['object_summary']['ego_recomputed_on_float64_copy_supplementary']['moving_distance'],
                          'first_exclusion_branch': first, 'filter_source': flt_out['filter_source'],
                          'tree_unchanged': True}, indent=1, sort_keys=True))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == '__main__':
    main()
