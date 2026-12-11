"""Local pre-deployment test of the phase_b_s3 trio (CL250 supplement 04 section 1 item 3).

Runs the r3 and s3 scripts side by side on synthetic inputs with the real cl131 tools (tools_sha256 914a27ae) and a
deterministic fake model, and checks that only the allowed differences D1-D5 take effect:
  D1 seeds (20261008,)   D2 run identity / output dir   D3 B0 for 20261008   D4 identity comparison target
  D5 seed-20261008 config binding (CONFIG_BIND_20261008.json)
Nothing here touches 241.  usage: python -B test_s3_local.py <scratch_dir>
"""
import copy
import hashlib
import importlib.util
import json
import os
import shutil
import subprocess as real_subprocess
import sys
import types
import unittest
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
CL250 = HERE.parents[1]
TOOLS = Path(r'D:\Codex\2026-10-23\task-5\cl131_post_seed2_tools\tools')
sys.path.insert(0, str(TOOLS))
sys.path.insert(0, str(HERE/'stubs'))   # omegaconf stub (not installed locally)
from cl131.common import AGENT_FIELDS, canonical_json, tools_sha256  # noqa: E402

assert tools_sha256() == '914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26'
SCRATCH = Path(sys.argv.pop(1)) if len(sys.argv) > 1 else HERE/'_scratch'
OLD_STOP_SHA = 'f94525516c175b6bff0f1954f8217506256a3a8d8db7ca3c5ac41dc6ec88ae9a'


def sha_file(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write_json(path, item):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(item, sort_keys=True, indent=2) + '\n', encoding='utf-8')


def load_module(name, filename):
    spec = importlib.util.spec_from_file_location(name, CL250/filename)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class FakeShutil:
    @staticmethod
    def disk_usage(_):
        return types.SimpleNamespace(free=10**13, total=2*10**13, used=10**13)


W = np.random.RandomState(0).standard_normal(15*21*6)


class FakeAdapter:
    def __init__(self):
        self.torch = types.SimpleNamespace(set_num_threads=lambda n: None)
        self.identity = {'epoch_completed': 100}

    def forward(self, obj_trajs, obj_trajs_mask, mp, mm, ti):
        n = obj_trajs.shape[0]
        s = (obj_trajs.reshape(n, -1).astype(np.float64) * W).sum(1) + obj_trajs_mask.reshape(n, -1).sum(1) * 0.01
        s = s + mp.reshape(n, -1)[:, :10].sum(1) * 0.001 + np.asarray(ti, dtype=np.float64) * 0
        m, t, c = np.arange(6), np.arange(60), np.arange(5)
        pred = np.sin(s[:, None, None, None] + m[None, :, None, None] + 0.01*t[None, None, :, None] + 0.1*c[None, None, None, :])
        logits = s[:, None] * (m[None, :] + 1) * 0.1
        p = np.exp(logits - logits.max(1, keepdims=True))
        return pred.astype(np.float32), (p / p.sum(1, keepdims=True)).astype(np.float32)


LOADS = []


def fake_loader(uri, bound, ckpt_path, ckpt_sha, device, precision):
    assert device == 'cuda:0' and precision == 'highest'
    assert sha_file(ckpt_path) == ckpt_sha
    LOADS.append(dict(uri=uri, bound=dict(bound), ckpt=ckpt_path))
    return FakeAdapter()


# ------------------------------------------------------------------ synthetic data tree (DATA = formal_v1)
WINDOWS = [  # (number of valid slot ids incl. target, number of outside candidates)
    (15, 3), (5, 0), (1, 0), (15, 10), (9, 0)]


def build_data(data):
    rng = np.random.RandomState(1)
    rows, stage0 = [], []
    for k, (nv, nc) in enumerate(WINDOWS):
        sid = 'scn%03d' % k
        ids = [1000*k + j for j in range(nv)]
        cands = [1000*k + 500 + j for j in range(nc)]
        arrays = {}
        for prefix, n_rows, valid in (('s0_', 15, nv), ('cand_', nc, nc)):
            traj = np.zeros((n_rows, 21, 6), np.float32)
            traj[:valid] = rng.standard_normal((valid, 21, 6)).astype(np.float32)
            mask = np.zeros((n_rows, 21), bool)
            mask[:valid] = True
            pos = np.zeros((n_rows, 21, 3), np.float32)
            pos[:valid] = rng.standard_normal((valid, 21, 3)).astype(np.float32)
            arrays[prefix + 'obj_trajs'], arrays[prefix + 'obj_trajs_mask'] = traj, mask
            arrays[prefix + 'obj_trajs_pos'], arrays[prefix + 'obj_trajs_last_pos'] = pos, pos[:, -1].copy()
        arrays['w_map_polylines'] = rng.standard_normal((8, 20, 7)).astype(np.float32)
        arrays['w_map_polylines_mask'] = np.ones((8, 20), bool)
        arrays['w_track_index_to_predict'] = np.array(0, dtype=np.int64)
        assert set(f for f in AGENT_FIELDS) == {'obj_trajs', 'obj_trajs_mask', 'obj_trajs_pos', 'obj_trajs_last_pos'}
        meta = dict(scenario_id=sid, superset_index=k, window_id=sid, status='cached', future_zero=True,
                    t1={f: True for f in AGENT_FIELDS}, slot_ids=ids + [None]*(15-nv), cand_ids=cands, n_occ=nv-1)
        mpath, npath = data/'cache/m'/(sid + '.json'), data/'cache/w'/(sid + '.npz')
        mpath.parent.mkdir(parents=True, exist_ok=True)
        npath.parent.mkdir(parents=True, exist_ok=True)
        mpath.write_text(canonical_json(meta), encoding='utf-8')
        import io
        buf = io.BytesIO()
        np.savez(buf, **arrays)
        npath.write_bytes(buf.getvalue())
        rows.append(dict(scenario_id=sid, superset_index=k, meta_file='m/%s.json' % sid, meta_sha256=sha_file(mpath),
                         npz_file='w/%s.npz' % sid, npz_sha256=sha_file(npath), native=1, deletion=nv-1,
                         replacement=(nv-1)*nc, order=nv-1))
        stage0.append(dict(scenario_id=sid, superset_index=k, sdc_id=ids[0], context=[{'track_id': x} for x in ids[1:]]))
    (data/'cache/WINDOWS.jsonl').write_text(''.join(json.dumps(r, sort_keys=True) + '\n' for r in rows), encoding='utf-8')
    (data/'stage0').mkdir(parents=True, exist_ok=True)
    (data/'stage0/windows.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in stage0), encoding='utf-8')
    actions = sum(r['native'] + r['deletion'] + r['replacement'] + r['order'] for r in rows)
    write_json(data/'INPUT_SUMMARY.json', dict(windows_after=len(rows), actions_per_seed=actions, store='xy30',
                                                cache_index_sha256=sha_file(data/'cache/WINDOWS.jsonl')))
    write_json(data/'STORAGE_POLICY.json', dict(store='xy30', reserved_seeds=3, ledger_bytes_per_seed={'xy30': 10**6},
                                                 margin_bytes=10**6))
    write_json(data/'DONE_inputs_shared', dict(artifacts={'INPUT_SUMMARY.json': sha_file(data/'INPUT_SUMMARY.json'),
                                                          'cache/WINDOWS.jsonl': sha_file(data/'cache/WINDOWS.jsonl')}))
    (data/'STOP_phase_b').write_text('old stop marker stand-in\n')
    uri = data.parent/'unitraj'
    (uri/'unitraj/models/autobot').mkdir(parents=True, exist_ok=True)
    (uri/'unitraj/models/autobot/autobot.py').write_text('# autobot stand-in\n')
    (uri/'unitraj/configs').mkdir(parents=True, exist_ok=True)
    (uri/'unitraj/configs/config.yaml').write_text('a: 1\n')
    return rows, uri


def ckpt(train, seed):
    path = train/f'womd-s{seed}-v2/runtime/womd-s{seed}-v2/checkpoints/epoch=100-x{seed}.ckpt'
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(b'checkpoint %d' % seed)
    return path


def bind_doc(path, uri, marker):
    return dict(path=str(path), sha256=sha_file(path),
                bound_source_sha256={rel: sha_file(uri/rel) for rel in ('unitraj/models/autobot/autobot.py', 'unitraj/configs/config.yaml')},
                bound_import_sha256={'marker.py': marker})


def forward_tree(base):
    """DATA tree with a r3 run root ready for the forward stages, and the inputs for s3."""
    data = base/'formal_v1'
    rows, uri = build_data(data)
    train = base/'train'
    cfgs = {}
    for seed in (20261006, 20261007, 20261008):
        cfg = train/f'womd-s{seed}-v2/configs/womd-s{seed}-v2.json'
        cfg.parent.mkdir(parents=True, exist_ok=True)
        cfg.write_text(json.dumps({'fields': {'seed': {'value': seed}}}))
        cfgs[seed] = cfg
    write_json(data/'CONFIG_DIFF_CL250.json', dict(binds={str(s): bind_doc(cfgs[s], uri, 'stage-A') for s in (20261006, 20261007)}))
    for run, seeds in (('phase_b_r3', (20261006, 20261007)), ('phase_b_s3', (20261008,))):
        root = data/run
        root.mkdir(parents=True)
        write_json(root/'B0_READY.json', dict(gpu=0, uuid='GPU-fake', yaml_shas={'unitraj/configs/config.yaml': sha_file(uri/'unitraj/configs/config.yaml')},
                                               checkpoints={str(s): dict(path=str(ckpt(train, s)), sha256=sha_file(ckpt(train, s))) for s in seeds}))
    write_json(data/'phase_b_s3/CONFIG_BIND_20261008.json', dict(binds={'20261008': bind_doc(cfgs[20261008], uri, 'seed3-own')}))
    return data, uri, rows


def run_forward(mod, data, uri, stage, seed):
    mod.DATA, mod.ROOT, mod.URI = data, data/('phase_b_r3' if mod.SEEDS[0] == 20261006 else 'phase_b_s3'), str(uri)
    mod.shutil = FakeShutil
    mod.load_checkpoint_model = fake_loader
    old = sys.argv
    sys.argv = ['forward', stage, str(seed)]
    try:
        mod.main()
    finally:
        sys.argv = old


class T1ForwardTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base = SCRATCH/'forward_main'
        if cls.base.exists():
            shutil.rmtree(cls.base)
        cls.data, cls.uri, cls.rows = forward_tree(cls.base)
        cls.r3 = load_module('fwd_r3', 'forward_cl250_r3.py')
        cls.s3 = load_module('fwd_s3', 'forward_cl250_s3.py')
        LOADS.clear()
        for stage in ('gate', 'ledger'):
            for seed in (20261006, 20261007):
                run_forward(cls.r3, cls.data, cls.uri, stage, seed)
        cls.r3_loads = list(LOADS)
        LOADS.clear()
        for stage in ('gate', 'ledger'):
            run_forward(cls.s3, cls.data, cls.uri, stage, 20261008)
        cls.s3_loads = list(LOADS)

    def test_constants(self):
        self.assertEqual(self.s3.SEEDS, (20261008,))
        self.assertEqual(self.r3.SEEDS, (20261006, 20261007))
        for name in ('BATCH', 'FLOOR', 'TOOLS'):
            self.assertEqual(getattr(self.s3, name), getattr(self.r3, name), name)

    def test_outputs_identical_to_r3(self):
        r3, s3 = self.data/'phase_b_r3', self.data/'phase_b_s3'
        for r in self.rows:
            name = Path(r['npz_file']).name
            self.assertEqual((s3/'gate_20261008'/name).read_bytes(), (r3/'gate_20261006'/name).read_bytes())
            self.assertEqual((s3/'ledger_20261008'/r['npz_file']).read_bytes(), (r3/'ledger_20261006'/r['npz_file']).read_bytes())
        for name in ('INDEX.json', 'ACTION_IDENTITIES.jsonl'):
            self.assertEqual((s3/'ledger_20261008'/name).read_bytes(), (r3/'ledger_20261006'/name).read_bytes(), name)

    def test_header_and_done_differ_only_by_seed(self):
        r3, s3 = self.data/'phase_b_r3', self.data/'phase_b_s3'
        load = lambda p: json.loads(p.read_text())
        h3, hs = load(r3/'ledger_20261006/HEADER.json'), load(s3/'ledger_20261008/HEADER.json')
        self.assertEqual({k for k in h3 if h3[k] != hs[k]}, {'seed', 'checkpoint'})
        g3, gs = load(r3/'DONE_gate_20261006'), load(s3/'DONE_gate_20261008')
        changed = {k for k in g3 if g3[k] != gs[k]}
        self.assertTrue({'seed'} <= changed <= {'seed', 'elapsed_seconds'}, changed)
        d3, ds = load(r3/'DONE_ledger_20261006'), load(s3/'DONE_ledger_20261008')
        changed = {k for k in d3 if d3[k] != ds[k]}   # elapsed_seconds may coincide on a fast local run
        self.assertTrue({'seed', 'artifacts'} <= changed <= {'seed', 'elapsed_seconds', 'artifacts'}, changed)
        self.assertEqual({k for k in d3['artifacts'] if d3['artifacts'][k] != ds['artifacts'][k]}, {'HEADER.json'})
        self.assertEqual(ds['actions'], json.loads((self.data/'INPUT_SUMMARY.json').read_text())['actions_per_seed'])

    def test_bind_source(self):
        # D5: s3 takes its config binding from phase_b_s3/CONFIG_BIND_20261008.json, r3 from CONFIG_DIFF_CL250.json
        self.assertTrue(all(load['bound']['marker.py'] == 'stage-A' for load in self.r3_loads))
        self.assertTrue(all(load['bound']['marker.py'] == 'seed3-own' for load in self.s3_loads))
        self.assertEqual(len(self.s3_loads), 2)
        self.assertTrue(all(load['ckpt'].endswith('epoch=100-x20261008.ckpt') for load in self.s3_loads))

    def test_seed_choices(self):
        for mod, wrong in ((self.s3, 20261006), (self.s3, 20261007), (self.r3, 20261008)):
            with self.assertRaises(SystemExit):
                run_forward(mod, self.data, self.uri, 'gate', wrong)


def fresh_forward_copy(tag):
    base = SCRATCH/('forward_' + tag)
    if base.exists():
        shutil.rmtree(base)
    shutil.copytree(SCRATCH/'forward_main', base)
    data = base/'formal_v1'
    # point the copied B0_READY / binding documents at the copied files
    for p in list(data.rglob('*.json')) + [data/'phase_b_s3/B0_READY.json']:
        if p.is_file():
            text = p.read_text(encoding='utf-8')
            p.write_text(text.replace(str(SCRATCH/'forward_main').replace('\\', '\\\\'), str(base).replace('\\', '\\\\')), encoding='utf-8')
    s3 = data/'phase_b_s3'
    for name in ('DONE_ledger_20261008',):
        (s3/name).unlink()
    for name in ('ACTION_IDENTITIES.jsonl', 'INDEX.json'):
        (s3/'ledger_20261008'/name).unlink()
    return data, base/'unitraj'


class T2ForwardNegativeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.s3 = load_module('fwd_s3_neg', 'forward_cl250_s3.py')

    def test_identity_mismatch_stops(self):
        data, uri = fresh_forward_copy('ident')
        target = data/'phase_b_r3/ledger_20261006/ACTION_IDENTITIES.jsonl'
        target.write_bytes(target.read_bytes() + b'\n')
        with self.assertRaises(AssertionError):
            run_forward(self.s3, data, uri, 'ledger', 20261008)
        self.assertFalse((data/'phase_b_s3/DONE_ledger_20261008').exists())

    def test_identity_resume_matches(self):
        # resumed run over the existing shards reproduces the identity table and passes against r3 20261006
        data, uri = fresh_forward_copy('resume')
        run_forward(self.s3, data, uri, 'ledger', 20261008)
        done = json.loads((data/'phase_b_s3/DONE_ledger_20261008').read_text())
        self.assertEqual(done['resumed_windows'], len(WINDOWS))

    def test_source_sha_mismatch_stops(self):
        data, uri = fresh_forward_copy('srcsha')
        bind = json.loads((data/'phase_b_s3/CONFIG_BIND_20261008.json').read_text())
        bind['binds']['20261008']['bound_source_sha256']['unitraj/models/autobot/autobot.py'] = '0'*64
        (data/'phase_b_s3/CONFIG_BIND_20261008.json').write_text(json.dumps(bind))
        with self.assertRaises(AssertionError) as ctx:
            run_forward(self.s3, data, uri, 'ledger', 20261008)
        self.assertIn('training UniTraj source SHA mismatch', str(ctx.exception))

    def test_stop_marker_blocks(self):
        data, uri = fresh_forward_copy('stop')
        (data/'phase_b_s3/STOP_phase_b_s3').write_text('{}')
        with self.assertRaises(AssertionError):
            run_forward(self.s3, data, uri, 'ledger', 20261008)


# ------------------------------------------------------------------ controller (run_b) with stubbed subprocess / nvidia-smi
class Sleep(Exception):
    pass


class FakeSub:
    STDOUT = real_subprocess.STDOUT

    def __init__(self, root, native, entry_alive=False, third_entry=None, gpus=((0, 'GPU-0', 9446), (1, 'GPU-1', 30000)),
                 apps=(('GPU-0', 1923480, 15290),)):
        self.root, self.native, self.entry_alive, self.third_entry = root, native, entry_alive, third_entry
        self.gpus, self.apps, self.calls = gpus, apps, []

    def run(self, args, capture_output=False, text=False, check=False, stdout=None, stderr=None, env=None):
        args = list(args)
        out = ''
        if args[:1] == ['nvidia-smi']:
            pass
        elif args[:2] == ['ps', '-p']:
            out = '%s\n' % args[2] if (self.entry_alive and args[2] == '588710') else ''
        elif args[:2] == ['ps', '--ppid']:
            out = self.third_entry or ''
        elif args[:1] == [self.native]:
            stage, seed = args[3], args[4]
            self.calls.append(dict(script=Path(args[2]).name, stage=stage, seed=seed, env=dict(env)))
            write_json(Path(args[2]).parent/f'DONE_{stage}_{seed}', dict(stage=stage, seed=int(seed)))
        else:
            raise AssertionError('unexpected command %r' % args)
        return types.SimpleNamespace(returncode=0, stdout=out, stderr='')

    def check_output(self, args, text=False):
        args = list(args)
        if args == ['nvidia-smi']:
            return 'FAKE NVIDIA-SMI SNAPSHOT\n'
        if args[1].startswith('--query-gpu=index,uuid,memory.free'):
            return ''.join('%d, %s, %d\n' % g for g in self.gpus)
        if args[1].startswith('--query-compute-apps'):
            return ''.join('%s, %d, %d\n' % a for a in self.apps)
        if args[1].startswith('--query-gpu=uuid,memory.free'):
            return ''.join('%s, %d\n' % (g[1], g[2]) for g in self.gpus)
        raise AssertionError('unexpected check_output %r' % args)


def fake_time():
    import time as real_time

    def sleep(_):
        raise Sleep()
    return types.SimpleNamespace(monotonic=real_time.monotonic, sleep=sleep)


def training_tree(train, seed, state='completed_finished', events=100, console='epoch 100 done\n', bad_sha=False):
    run = train/f'womd-s{seed}-v2'
    runtime = run/'runtime'/f'womd-s{seed}-v2'
    (run/'job').mkdir(parents=True, exist_ok=True)
    runtime.mkdir(parents=True, exist_ok=True)
    if state is not None:
        write_json(run/'job/terminal.json', dict(state=state))
    (run/'job/console.log').write_text(console)
    write_json(run/'launch.json', dict(directory=str(run), run_identity=run.name, job_pid=4242))
    path = ckpt(train, seed)
    rows = [dict(kind='checkpoint_complete', epoch=e, checkpoint_path=str(path),
                 checkpoint_sha256=('0'*64 if bad_sha else sha_file(path))) for e in range(1, events + 1)]
    (runtime/'RUN_LINEAGE.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in rows))


ENTRY_SRC = 'def check_route_sources(values):\n    assert "bound_source_sha256" in values\n\n\ndef resolve_model_config(rt, values):\n    return rt.OmegaConf.create(values["resolved"])\n'
RESOLVED = dict(max_num_agents=15, past_len=21, future_len=60, remove_outliers=False, seed=0, exp_name='', devices=[0],
                train_data_path=['/t'], max_data_num=[10], starting_frame=[0], cache_path='/c', train_batch_size=128,
                only_train_on_ego=False, method={'model_name': 'autobot'})
UNITRAJ = '/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch'


def config_tree(data, train, third_resolved=None, third_root=UNITRAJ, eval_overrides=None, tamper=False):
    code = train/'code'
    code.mkdir(parents=True, exist_ok=True)
    (code/'train_entry.py').write_text(ENTRY_SRC)
    resolved = {}
    for seed in (20261006, 20261007, 20261008):
        cfg = dict(RESOLVED, seed=seed, exp_name=f'womd-s{seed}-v2')
        if seed == 20261008 and third_resolved:
            cfg.update(third_resolved)
        resolved[seed] = cfg
        fields = dict(unitraj_root=third_root if seed == 20261008 else UNITRAJ,
                      entry_code_sha256={'train_entry.py': sha_file(code/'train_entry.py')},
                      bound_source_sha256={'unitraj/models/autobot/autobot.py': 'a'*64},
                      bound_import_sha256={'torch/serialization.py': 'b'*64}, resolved=cfg)
        path = train/f'womd-s{seed}-v2/configs/womd-s{seed}-v2.json'
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps({'fields': {k: {'value': v} for k, v in fields.items()}}), encoding='utf-8')
    eval_cfg = dict(copy.deepcopy(resolved[20261006]), train_data_path=['/e'], val_data_path=['/e'], max_data_num=[3],
                    only_train_on_ego=True, cache_path='/ec', exp_name='cl250_formal_v1_superset')
    eval_cfg.update(eval_overrides or {})
    write_json(data/'eval_config.json', eval_cfg)

    def differences(left, right):
        return {k: dict(training=left.get(k), evaluation=right.get(k))
                for k in sorted(left.keys() | right.keys()) if left.get(k) != right.get(k)}
    binds = {}
    for seed in (20261006, 20261007):
        path = train/f'womd-s{seed}-v2/configs/womd-s{seed}-v2.json'
        binds[str(seed)] = dict(path=str(path), sha256=sha_file(path), bound_source_sha256={'unitraj/models/autobot/autobot.py': 'a'*64},
                                bound_import_sha256={'torch/serialization.py': 'b'*64})
    train_to_eval = {str(s): differences(resolved[s], eval_cfg) for s in (20261006, 20261007)}
    if tamper:
        train_to_eval['20261006']['exp_name']['evaluation'] = 'not-the-recorded-value'
    write_json(data/'CONFIG_DIFF_CL250.json', dict(binds=binds, train_to_eval=train_to_eval,
                                                    training_cross_seed=differences(resolved[20261006], resolved[20261007])))


ENTRY_ARGS = b'python\0-B\0/r/womd-s20261008-v2/train_entry.py\0--mode\0train\0--config\0/r/womd-s20261008-v2/configs/womd-s20261008-v2.json\0'


def controller(tag, version, entry_alive=False, third_entry=None, trees=None, third_resolved=None, third_root=UNITRAJ,
               gpus=None, pin_real=False, eval_overrides=None, tamper=False, reused_pid=False):
    base = SCRATCH/('ctl_' + tag)
    if base.exists():
        shutil.rmtree(base)
    data, train = base/'formal_v1', base/'train'
    build_data(data)
    config_tree(data, train, third_resolved, third_root, eval_overrides, tamper)
    for args in (trees or []):
        training_tree(train, **args)
    mod = load_module('runb_%s_%s' % (version, tag), 'run_b_cl250_%s.py' % version)
    root = data/('phase_b_' + version)
    root.mkdir()
    for folder in ('tmp', 'mplconfig', 'xdg_cache', 'torch_cache'):
        (root/folder).mkdir()
    (root/'RUN_STATE.md').write_text('# test\n')
    sub = FakeSub(root, 'fake-native-python', entry_alive=entry_alive, third_entry=third_entry, **({'gpus': gpus} if gpus else {}))
    mod.DATA, mod.ROOT, mod.TRAIN, mod.NATIVE = data, root, train, 'fake-native-python'
    mod.subprocess, mod.shutil, mod.time = sub, FakeShutil, fake_time()
    if version == 's3':
        proc = base/'proc'
        if entry_alive or reused_pid:
            (proc/'588710').mkdir(parents=True)
            (proc/'588710/cmdline').write_bytes(ENTRY_ARGS if entry_alive else b'/usr/bin/some-other-task\0--x\0')
        mod.PROC = proc
    real_sha = mod.sha
    mod.sha = lambda path: OLD_STOP_SHA if Path(path) == data/'STOP_phase_b' else real_sha(path)
    if version == 's3' and not pin_real:
        mod.CONFIG_SHA = sha_file(train/'womd-s20261008-v2/configs/womd-s20261008-v2.json')
    os.chdir(root)
    return mod, sub, root


def run_main(mod, root):
    try:
        mod.main()
        return None
    except BaseException as exc:  # mirror the __main__ wrapper
        mod.save('STOP_phase_b_' + root.name.split('_')[-1], dict(reason=str(exc), type=type(exc).__name__, time=mod.time_text()))
        return exc


class T3ControllerTests(unittest.TestCase):
    def tearDown(self):
        os.chdir(HERE)
        sys.modules.pop('train_entry', None)
        sys.path[:] = [p for p in sys.path if not p.endswith(os.sep + 'code')]

    def test_s3_normal_flow_and_env_equal_to_r3(self):
        s3, sub3, root3 = controller('s3_ok', 's3', trees=[dict(seed=20261008)])
        self.assertIsNone(run_main(s3, root3))
        self.assertEqual([(c['script'], c['stage'], c['seed']) for c in sub3.calls],
                         [('forward_cl250_s3.py', 'gate', '20261008'), ('forward_cl250_s3.py', 'ledger', '20261008')])
        ready = json.loads((root3/'B0_READY.json').read_text())
        self.assertEqual(set(ready['checkpoints']), {'20261008'})
        self.assertEqual(ready['entry_pid'], 588710)
        self.assertFalse(ready['entry_pid_alive'])
        self.assertEqual(ready['gpu'], 1)   # the card with the most free memory and no WOMD training
        self.assertEqual(ready['config_bind_sha256'], sha_file(root3/'CONFIG_BIND_20261008.json'))
        bind = json.loads((root3/'CONFIG_BIND_20261008.json').read_text())
        self.assertEqual(set(bind['binds']), {'20261008'})
        self.assertEqual(sorted(bind['training_cross_seed']['20261006']), ['exp_name', 'seed'])
        self.assertEqual(bind['training_cross_seed']['20261006']['seed'], {'20261006': 20261006, '20261008': 20261008})
        self.assertEqual(sorted(bind['train_to_eval']['20261008']),
                         ['cache_path', 'exp_name', 'max_data_num', 'only_train_on_ego', 'seed', 'train_data_path', 'val_data_path'])
        self.assertFalse(ready['pid_588710_exists'])
        self.assertTrue((root3/'DONE_phase_b_s3').is_file())
        sys.modules.pop('train_entry', None)
        r3, sub_r3, root_r3 = controller('r3_ok', 'r3', third_entry='5151 python train_entry.py womd-s20261008-v2\n',
                                         trees=[dict(seed=20261006), dict(seed=20261007), dict(seed=20261008, state=None)])
        self.assertIsNone(run_main(r3, root_r3))
        self.assertEqual([(c['stage'], c['seed']) for c in sub_r3.calls],
                         [('gate', '20261006'), ('gate', '20261007'), ('ledger', '20261006'), ('ledger', '20261007')])
        norm = lambda env, root: {k: v.replace(str(root), 'ROOT') for k, v in env.items()}
        self.assertEqual(norm(sub3.calls[0]['env'], root3), norm(sub_r3.calls[0]['env'], root_r3))
        self.assertEqual(set(json.loads((root_r3/'B0_READY.json').read_text())) ^ set(ready),
                         {'third_seed_entry_pid', 'third_seed_launch_path', 'entry_pid', 'entry_pid_alive', 'pid_588710_exists',
                          'config_bind_sha256'})

    def b0(self, tag, expect, **kw):
        mod, sub, root = controller(tag, 's3', **kw)
        exc = run_main(mod, root)
        self.assertIsInstance(exc, expect, tag)
        self.assertTrue((root/'STOP_phase_b_s3').is_file(), tag)
        self.assertEqual(sub.calls, [], tag)
        self.assertFalse((root/'B0_READY.json').exists(), tag)
        return exc, root

    def test_b0_entry_alive_waits(self):
        exc, root = self.b0('alive', Sleep, entry_alive=True, trees=[dict(seed=20261008)])
        self.assertIn('entry PID 588710 alive=True', (root/'RUN_STATE.md').read_text())

    def test_b0_pid_reused_by_other_task_counts_as_gone(self):
        mod, sub, root = controller('reused', 's3', reused_pid=True, trees=[dict(seed=20261008)])
        self.assertIsNone(run_main(mod, root))
        ready = json.loads((root/'B0_READY.json').read_text())
        self.assertTrue(ready['pid_588710_exists'])
        self.assertFalse(ready['entry_pid_alive'])
        self.assertTrue((root/'DONE_phase_b_s3').is_file())

    def test_bind_train_to_eval_key(self):
        exc, _ = self.b0('toeval', AssertionError, trees=[dict(seed=20261008)], eval_overrides=dict(train_batch_size=64))
        self.assertIn('train to eval difference 20261008', str(exc))

    def test_bind_eval_side_preprocessing_key(self):
        exc, _ = self.b0('evalprep', AssertionError, trees=[dict(seed=20261008)], eval_overrides=dict(past_len=20))
        self.assertIn('preprocessing key past_len differs', str(exc))

    def test_bind_stage_a_replay(self):
        exc, _ = self.b0('replay', AssertionError, trees=[dict(seed=20261008)], tamper=True)
        self.assertIn('stage A train_to_eval replay differs 20261006', str(exc))

    def test_b0_no_terminal_no_entry(self):
        exc, _ = self.b0('noterm', RuntimeError, trees=[dict(seed=20261008, state=None)])
        self.assertIn('neither terminal.json nor a running entry', str(exc))

    def test_b0_bad_state(self):
        self.b0('state', AssertionError, trees=[dict(seed=20261008, state='failed_hold')])

    def test_b0_lineage_99(self):
        self.b0('lineage', AssertionError, trees=[dict(seed=20261008, events=99)])

    def test_b0_console(self):
        for i, text in enumerate(('Traceback (most recent call last)\n', 'loss nan\n', 'CUDA out of memory\n', 'worker Killed\n')):
            self.b0('console%d' % i, AssertionError, trees=[dict(seed=20261008, console=text)])

    def test_b0_ckpt_sha(self):
        self.b0('ckptsha', AssertionError, trees=[dict(seed=20261008, bad_sha=True)])

    def test_b0_no_gpu(self):
        self.b0('nogpu', AssertionError, trees=[dict(seed=20261008)], gpus=((0, 'GPU-0', 8000), (1, 'GPU-1', 4000)))

    def test_bind_pinned_sha_mismatch(self):
        exc, _ = self.b0('pin', AssertionError, trees=[dict(seed=20261008)], pin_real=True)
        self.assertIn('actual training config SHA mismatch 20261008', str(exc))

    def test_bind_preprocessing_key(self):
        exc, _ = self.b0('prep', AssertionError, trees=[dict(seed=20261008)], third_resolved=dict(past_len=20))
        self.assertIn('CL197 preprocessing mismatch 20261008', str(exc))

    def test_bind_cross_seed_key(self):
        exc, _ = self.b0('cross', AssertionError, trees=[dict(seed=20261008)], third_resolved=dict(train_batch_size=64))
        self.assertIn('cross-seed difference', str(exc))

    def test_bind_unitraj_root(self):
        exc, _ = self.b0('root', AssertionError, trees=[dict(seed=20261008)], third_root='/elsewhere')
        self.assertIn('unitraj_root differs 20261008', str(exc))


if __name__ == '__main__':
    SCRATCH.mkdir(parents=True, exist_ok=True)
    unittest.main(verbosity=2)
