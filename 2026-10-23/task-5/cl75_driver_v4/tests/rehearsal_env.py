"""Local rehearsal environment for expected_set.py (no server).  Real code: the bound UniTraj base_dataset.py
(c190bd89), autobot_dataset.py (620f04d3), common_utils.py, types.py; MetaDrive scenario_description.py (f4b440f4)
and type.py; ScenarioNet common_utils.py; the deployed dev_filter_confirm.py and the E package (W 74afc0e0 for
CONFIG); real ScenarioNet nuPlan scenes from an earlier local mini export.  Stand-ins (local only, not deployed):
h5py and omegaconf (not installed here; preprocess uses neither), metadrive.scenario.utils.read_scenario_data
(same pickle.load + ScenarioDescription(data) body without MetaDrive's simulator imports), metadrive.utils.math,
unitraj.utils.visualization, hydra (module-level decorator only), and corrected_target_gate.py replaced by a stand-in checker that verifies the
S inputs it is given, records whether expected_set.json already existed (it must not), and reports H = S unless
CL75_TEST_H_EXTRA / CL75_TEST_H_DROP inject a difference."""
import csv
import gzip
import hashlib
import io
import json
import os
import pickle
import shutil
import subprocess
import sys
from pathlib import Path

SRC = Path(r'D:\Codex\2026-10-23\task-5\task_D_v0_48_streaming_feasibility\sources')
E_SRC = Path(r'D:\Codex\2026-10-23\task-5\task_D_batch6_index_gate_native_v0_6\package\E')
V4 = Path(__file__).resolve().parents[1]
SCENES = sorted(Path(r'D:\Codex\2026-10-07\referenced-chatgpt-conversation-this-is-an-4\outputs\autobot_data_check_v1'
                     r'\item10\prod_export\sn').rglob('sd_nuplan_v1.1_*.pkl'))
A_FIELDS = ['vehicle_day', 'recording_id', 'anchor_id', 'nominal_grid_timestamp_us', 'actual_anchor_timestamp_us',
            'actual_anchor_token', 'member_path', 'eligible_vehicle_target_count', 'eligible_vehicle_track_ids_json',
            'cache_key', 'cache_namespace_sha256', 'model_timestamps_sha256']
BATCH = 'train-s02-batch-0099'


def sha_bytes(b): return hashlib.sha256(b).hexdigest()


def sha_file(p): return sha_bytes(Path(p).read_bytes())


def binding(path, data):
    Path(path).write_bytes(data)
    return {'path': str(path), 'sha256': sha_bytes(data)}


STUB_CHECKER = r'''
import argparse, csv, gzip, hashlib, json, os, sys
from pathlib import Path


def file_sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def read_bound(binding, label):
    path = Path(binding["path"])
    if file_sha256(path) != binding["sha256"]:
        raise ValueError(label + " SHA mismatch")
    return path


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--plan", type=Path, required=True)
    ap.add_argument("--plan-sha256", required=True)
    ap.add_argument("--batch-id", required=True)
    a = ap.parse_args()
    if file_sha256(a.plan) != a.plan_sha256:
        raise ValueError("checker plan hash mismatch")
    b = json.loads(a.plan.read_text(encoding="utf-8"))["batches"][0]
    sample = json.loads(read_bound(b["sample"], "sample").read_text(encoding="utf-8"))
    with gzip.open(read_bound(b["a_targets"], "A targets"), "rt", encoding="utf-8", newline="") as h:
        rows = list(csv.DictReader(h))
    expected = sorted((r["recording_id"], int(r["actual_anchor_timestamp_us"]), t)
                      for r in rows for t in json.loads(r["eligible_vehicle_track_ids_json"]))
    actual = list(expected)
    drop = os.environ.get("CL75_TEST_H_DROP")
    extra = os.environ.get("CL75_TEST_H_EXTRA")
    if drop:
        actual = [x for x in actual if x[2] != drop][:]
    if extra:
        actual.append((rows[0]["recording_id"], int(rows[0]["actual_anchor_timestamp_us"]), extra))
    exp_set, act_set = set(expected), set(actual)
    table = [{"identity": list(k), "expected": int(k in exp_set), "actual": int(k in act_set)} for k in sorted(exp_set | act_set)]
    out = os.environ.get("CL75_TEST_EXPECTED_OUTPUT")
    passed = exp_set == act_set
    result = {"status": "PASS" if passed else "FAIL", "targets_expected": len(expected), "targets_actual": len(actual),
              "missing_count": len(exp_set - act_set), "unexpected_count": len(act_set - exp_set),
              "duplicate_identity_count": 0, "unmapped_count": 0, "identity_count_table": table,
              "scene_sdc_status": "PASS", "scene_sdc_mappings_expected": len(sample["anchors"]),
              "scene_sdc_mappings_passed": len(sample["anchors"]),
              "scene_sdc_evidence": [{"identity": [r["recording_id"], r["actual_anchor_timestamp_us"]], "sdc_id": "ego", "pass": True}
                                     for r in sample["anchors"]],
              "sample_sha256": b["sample"]["sha256"], "a_sha256": b["a_targets"]["sha256"],
              "stand_in": {"expected_set_existed_at_checker_time": bool(out) and os.path.exists(out),
                           "inputs_bound_and_verified": True},
              "checker_execution": {"pid": os.getpid(), "code_sha256": file_sha256(Path(__file__)), "plan_sha256": a.plan_sha256}}
    print(json.dumps(result, sort_keys=True))
    raise SystemExit(0 if passed else 1)
'''

OMEGACONF = '''
class DictConfig(dict):
    def __getattr__(self, name):
        try:
            return self[name]
        except KeyError:
            raise AttributeError(name)


def _wrap(value):
    if isinstance(value, dict):
        return DictConfig({k: _wrap(v) for k, v in value.items()})
    if isinstance(value, list):
        return [_wrap(v) for v in value]
    return value


class OmegaConf:
    @staticmethod
    def create(value):
        return _wrap(value)
'''

MD_UTILS = '''
import pickle
from metadrive.scenario.scenario_description import ScenarioDescription


def read_scenario_data(file_path, centralize=False):
    with open(file_path, "rb") as f:
        data = pickle.load(f)
    return ScenarioDescription(data)


def read_dataset_summary(*args, **kwargs):
    raise NotImplementedError("not used by the rehearsal")
'''

MD_MATH = '''
import math
import numpy as np


def norm(x, y):
    return math.sqrt(x * x + y * y)


def wrap_to_pi(x):
    return (x + np.pi) % (2 * np.pi) - np.pi
'''

LAUNCH = ('import runpy, sys; sys.path[:0] = [sys.argv[1]]; worker, plan = sys.argv[2], sys.argv[3]; '
          'sys.argv = [worker, plan]; runpy.run_path(worker, run_name="__main__")')


def build_stubs(root):
    st = Path(root)
    for d in ('h5py', 'omegaconf', 'hydra', 'metadrive/scenario', 'metadrive/utils', 'scenarionet'):
        (st / d).mkdir(parents=True, exist_ok=True)
    (st / 'h5py/__init__.py').write_text('File = None  # rehearsal stand-in; preprocess does not use h5py\n')
    (st / 'omegaconf/__init__.py').write_text(OMEGACONF)
    (st / 'hydra/__init__.py').write_text('def main(*a, **k):\n    return lambda f: f\n')
    (st / 'metadrive/__init__.py').write_text('')
    shutil.copy(SRC / 'metadrive/type.py', st / 'metadrive/type.py')
    (st / 'metadrive/utils/__init__.py').write_text('')
    (st / 'metadrive/utils/math.py').write_text(MD_MATH)
    shutil.copy(SRC / 'metadrive/scenario/scenario_description.py', st / 'metadrive/scenario/scenario_description.py')
    (st / 'metadrive/scenario/__init__.py').write_text(
        'from metadrive.scenario.scenario_description import ScenarioDescription\n')
    (st / 'metadrive/scenario/utils.py').write_text(MD_UTILS)
    (st / 'scenarionet/__init__.py').write_text('')
    shutil.copy(SRC / 'scenarionet/common_utils.py', st / 'scenarionet/common_utils.py')
    return st


def build_unitraj(root):
    u = Path(root)
    (u / 'unitraj/datasets').mkdir(parents=True)
    (u / 'unitraj/utils').mkdir(parents=True)
    for n in ('base_dataset.py', 'autobot_dataset.py', 'common_utils.py', 'types.py'):
        shutil.copy(SRC / 'unitraj/datasets' / n, u / 'unitraj/datasets' / n)
    (u / 'unitraj/utils/visualization.py').write_text('def check_loaded_data(*a, **k):\n    pass\n\n'
                                                     'def concatenate_varying(*a, **k):\n    raise NotImplementedError\n')
    return u


def extend_to_81(data, SD):
    """The local mini-export scenes are 51 frames (5 s).  Rehearsal-only: append 30 constant-velocity frames to every
    track (valid flag of the last frame carried on), so frame 20 is a real frame and the 81-frame window matches the
    production scenes; then recompute metadata.object_summary with the bound get_object_summary, as the converter's
    SD.update_summaries does after conversion (adapter L100).  Map features and agents stay the real ones."""
    import numpy as np
    n0 = int(data['length'])
    add = 81 - n0
    for track in data['tracks'].values():
        st = track['state']
        for key, value in list(st.items()):
            arr = np.asarray(value)
            last = arr[-1:]
            if key == 'position':
                step = arr[-1] - arr[-2] if len(arr) > 1 else np.zeros_like(arr[-1])
                ext = arr[-1] + step * np.arange(1, add + 1).reshape(-1, *([1] * (arr.ndim - 1)))
            else:
                ext = np.repeat(last, add, axis=0)
            st[key] = np.concatenate([arr, ext.astype(arr.dtype)], axis=0)
        track.setdefault('metadata', {})['track_length'] = 81
    data['length'] = 81
    data['metadata']['ts'] = np.arange(81) * 0.1
    data['metadata']['object_summary'] = {k: SD.get_object_summary(t, k) for k, t in data['tracks'].items()}
    return data


def deterministic_gzip_csv(rows):
    buf = io.BytesIO()
    with gzip.GzipFile(filename='', mode='wb', fileobj=buf, mtime=0) as gz:
        text = io.TextIOWrapper(gz, encoding='utf-8', newline='')
        w = csv.DictWriter(text, fieldnames=A_FIELDS)
        w.writeheader()
        w.writerows(rows)
        text.flush()
        text.detach()
    return buf.getvalue()


class Rehearsal:
    """tmp: a fresh directory.  scene_specs: list of (source_pkl, modifier or None); link=True hard-links the
    unmodified sources (same volume) instead of copying."""

    def __init__(self, tmp, scene_specs, a_ids=None, link=False):
        self.tmp = Path(tmp).resolve()
        self.stubs = build_stubs(self.tmp / 'stubs')
        sys.path.insert(0, str(self.stubs))
        from metadrive.scenario.scenario_description import ScenarioDescription as SD
        self.SD = SD
        self.unitraj = build_unitraj(self.tmp / 'unitraj')
        self.e_dir = self.tmp / 'E'
        shutil.copytree(E_SRC, self.e_dir)
        (self.e_dir / 'corrected_target_gate.py').write_text(STUB_CHECKER)
        self.code = self.tmp / 'code'
        self.code.mkdir()
        for n in ('dev_filter_confirm.py', 'v4_rules.py', 'expected_set.py'):
            shutil.copy(V4 / n, self.code / n)
        self.product = self.tmp / 'product'
        self.product.mkdir()
        self.work = self.tmp / 'work'
        self.work.mkdir()
        sroot = self.tmp / 'scenes/index'
        sroot.mkdir(parents=True)
        scenes, mapping, a_rows, cb_rows = [], {}, [], []
        self.keys = []
        cache = {}
        for k, (src, modify) in enumerate(scene_specs):
            sdir = self.tmp / 'scenes/recordings' / ('%06d' % k) / 'scenarios'
            sdir.mkdir(parents=True)
            if link and src in cache:
                sid, digest = cache[src]
            else:
                with open(src, 'rb') as h:
                    data = pickle.load(h)
                if not link:  # the scene as written: extended, then the case's modifier (which may set the ids)
                    if int(data['length']) < 81:
                        extend_to_81(data, self.SD)
                    if modify is not None:
                        modify(data)
                sid, digest = str(data['metadata']['scenario_id']), None
            name = 'sd_nuplan_v1.1_%s.pkl' % sid
            dst = sdir / name
            if link:  # src is an already prepared 81-frame scene on the same volume
                os.link(src, dst)
                cache[src] = (sid, digest or sha_file(src))
            else:
                dst.write_bytes(pickle.dumps(data, protocol=pickle.HIGHEST_PROTOCOL))
            key = ('2021.01.01.00.00.00_veh-%02d' % (k % 100), 1600000000000000 + k * 2000000)
            self.keys.append(key)
            path = os.path.normpath(str(dst))
            scenes.append({'recording_id': key[0], 'actual_anchor_timestamp_us': key[1], 'scenario_id': sid,
                           'export_name': name, 'path': path, 'sha256': cache[src][1] if link else sha_file(dst)})
            mapping[name] = os.path.relpath(str(sdir), str(sroot))
            ts_sha = sha_bytes(('ts%d' % k).encode())
            ids = (a_ids or {}).get(k, [])
            a_rows.append({'vehicle_day': 'd', 'recording_id': key[0], 'anchor_id': 'a%d' % k,
                           'nominal_grid_timestamp_us': key[1], 'actual_anchor_timestamp_us': key[1],
                           'actual_anchor_token': 'tok%d' % k, 'member_path': 'm',
                           'eligible_vehicle_target_count': len(ids),
                           'eligible_vehicle_track_ids_json': json.dumps(sorted(ids), separators=(',', ':')),
                           'cache_key': 'c', 'cache_namespace_sha256': 'n', 'model_timestamps_sha256': ts_sha})
            cb_rows.append({'recording_id': key[0], 'actual_anchor_timestamp_us': key[1], 'start_token': sid,
                            'expected_timestamps_sha256': ts_sha, 'actual_anchor_token': 'tok%d' % k})
        inputs = self.tmp / 'inputs'
        inputs.mkdir()
        self.manifest = binding(sroot / 'scene_manifest.json', json.dumps({'batch_id': BATCH, 'scenes': scenes}).encode())
        self.mapping = binding(sroot / 'dataset_mapping.pkl', pickle.dumps(mapping))
        self.a_targets = binding(inputs / 'A.csv.gz', deterministic_gzip_csv(a_rows))
        self.identity = binding(inputs / 'cb.json', json.dumps({'batch_id': BATCH, 'schema': 'task-d-train-c-bound-v0.1',
                                                                'rows': cb_rows}).encode())
        ident = binding(self.product / 'identities.json', json.dumps([list(k) for k in self.keys]).encode())
        h5 = binding(self.product / '0.h5', b'rehearsal stand-in, the stand-in checker does not open it')
        (self.product / 'checker_plan.json').write_text(json.dumps(
            {'mode': 'READ_ONLY_PRODUCTION', 'batches': [{'identities': ident, 'target_artifact': {**h5, 'format': 'native_h5'}}]}))
        self.scenario_root = str(sroot)
        self.n = len(scenes)

    def code_sha(self):
        return {n: sha_file(self.code / n) for n in ('dev_filter_confirm.py', 'v4_rules.py', 'expected_set.py')}

    def plan(self, output):
        unitraj_sha = {rel: sha_file(self.unitraj / rel) for rel in ('unitraj/datasets/autobot_dataset.py',
                                                                     'unitraj/datasets/base_dataset.py')}
        return {'schema': 'cl75-expect-plan-v1', 'batch_id': BATCH, 'role': 'EXPECT', 'shell': {},
                'expect': {'batch_id': BATCH, 'python': sys.executable, 'code_dir': str(self.code),
                           'code_sha256': self.code_sha(), 'unitraj_root': str(self.unitraj),
                           'unitraj_source_sha256': unitraj_sha, 'e_dir': str(self.e_dir),
                           'writer_sha256': sha_file(self.e_dir / 'run_dynamic_autobot_sample.py'),
                           'metadrive_sha256': sha_file(self.stubs / 'metadrive/scenario/scenario_description.py'),
                           'checker_sha256': sha_file(self.e_dir / 'corrected_target_gate.py'),
                           'checker_timeout_seconds': 600, 'scene_manifest': self.manifest,
                           'dataset_mapping': self.mapping, 'a_targets': self.a_targets,
                           'identity_binding': self.identity, 'scenario_root': self.scenario_root,
                           'product_dir': str(self.product), 'output': str(output)}}

    def run(self, output, env_extra=None, timeout=7200, popen=False):
        plan_path = self.tmp / ('plan_%d.json' % len(list(self.tmp.glob('plan_*.json'))))
        raw = json.dumps(self.plan(output), sort_keys=True).encode()
        plan_path.write_bytes(raw)
        env = {**os.environ, 'CL61_PLAN_SHA256': sha_bytes(raw), 'CL61_WORK': str(self.work / plan_path.stem),
               'CL75_TEST_EXPECTED_OUTPUT': str(output), 'OMP_NUM_THREADS': '1', 'MKL_NUM_THREADS': '1',
               'OPENBLAS_NUM_THREADS': '1', 'CUDA_VISIBLE_DEVICES': '', **(env_extra or {})}
        argv = [sys.executable, '-B', '-c', LAUNCH, str(self.stubs), str(self.code / 'expected_set.py'), str(plan_path)]
        if popen:
            return subprocess.Popen(argv, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE), sha_bytes(raw)
        cp = subprocess.run(argv, env=env, capture_output=True, text=True, timeout=timeout)
        return cp, sha_bytes(raw)

    def bcfg(self, ego_exclusions_binding):
        return {'batch_id': BATCH, 'expected_scene_count': self.n, 'scene_manifest': self.manifest,
                'a_targets': self.a_targets, 'identity_binding': self.identity,
                'metadrive_sha256': sha_file(self.stubs / 'metadrive/scenario/scenario_description.py'),
                'code_sha256': self.code_sha(), 'a_ego_exclusions': ego_exclusions_binding}
