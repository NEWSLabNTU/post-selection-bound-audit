"""Supersedes dress42.py (kept): F_gain and F_pick (2026-12-25) are in its list of names. The whole entry on made-up WOMD scenes, with the label source of the real read. Test only.
The scenes are made first, as converted pickles. The inputs come from them by the native route of MTR (labels_try42.py, route A), and the forecasts
are made around the truth the native route of Wayformer gives (route B), close enough in 06 and 07 that their gate passes and C is read, not in 08. The set is then read twice through parent41.py, step by step as on the site:
once from the converted scenes and the annotation file, once from plain tables of the same truth. All records must have the same bytes.
Usage: dress49.py <base folder> <windows> scenes | set <processes> | read converted|tables | same      in this order; read ... may run side by side
  with the environment DRESS_PROTO=<path of the generated causal_labels_pb2.py> before scenes the annotations are real messages of that program"""
import contextlib
import io
import json
import os
import pickle
import subprocess
import sys
import time
from hashlib import sha256
from pathlib import Path
from types import ModuleType

import numpy as np

HERE = Path(__file__).resolve().parent
Q = HERE.parent
sys.path[:0] = [str(HERE), str(Q / 'code')]
import generated41
from generated41 import NS, Npz, SEEDS, sha, struct, wire

ONE = {k: '1' for k in ('OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'OMP_NUM_THREADS')}
AGENT = ('obj_trajs', 'obj_trajs_mask', 'obj_trajs_pos', 'obj_trajs_last_pos')
J = lambda p: json.loads(Path(p).read_bytes())


class Generated(generated41.Generated):
    """generated41's set with the windows of the scenes: names, histories, stage rows, truth, annotations and the centre come from native/<i>.npz."""

    def _scene(self, i):
        z = super()._scene(i)
        if i >= self.n:
            return z
        with np.load(self.root / 'native' / ('%d.npz' % i), allow_pickle=False) as f:
            x = {k: f[k] for k in f.files}
        about = json.loads(str(x.pop('about')))
        z.native = x
        z.slots, z.outs, z.stage, z.chosen = about['slots'], about['outs'], about['stage'], about['chosen']
        z.meta = dict(z.meta, target_id=z.slots[0], slot_ids=z.slots, cand_ids=z.outs)
        z.y, z.world, z.centre, z.number = x['y'], x['w_center_objects_world'], x['w_map_center'], 0
        z.fixed = sha(z.world.tobytes() + z.centre.tobytes() + struct.pack('<q', z.number))
        return z

    def _paths(self, seed, i):
        p, y = super()._paths(seed, i), self.scene(i).y
        if i < self.n and seed != SEEDS[-1]:
            p.base = (y + .1 * (p.base - y)).astype(np.float32)
        return p

    def get(self, path, pin):
        """The label files come through the reader of the real run."""
        if not Path(path).is_relative_to(self.root / 'labels'):
            return super().get(path, pin)
        import ledger41
        return ledger41.Files().get(path, pin)

    def history(self, i, known=()):
        z, r = self.scene(i), np.random.default_rng([5, i, 4])
        x = z.native
        out = Npz([(s + k, x[s + k].dtype.str, x[s + k].shape) for s in ('s0_', 'cand_') for k in AGENT] + [
            ('w_map_polylines', '<f4', (768, 20, 29)), ('w_map_polylines_mask', '|b1', (768, 20)), ('w_map_polylines_center', '<f4', (768, 3)),
            ('w_track_index_to_predict', '<i8', ()), ('w_center_objects_world', '<f4', (10,)), ('w_map_center', '<f4', (3,))])
        for s in ('s0_', 'cand_'):
            for k in AGENT:
                out.view[s + k][...] = x[s + k]
        np.multiply(self.map, np.float32(r.uniform(.5, 2)), out=out.view['w_map_polylines'])
        out.view['w_map_polylines_mask'][:] = np.arange(768)[:, None] < r.integers(200, 768)
        out.view['w_map_polylines_center'][:] = self.map[:, 0, :3]
        self.world(z, out.view)
        return out.close(known)


def scenes(root, n):
    import labels_try42 as L
    ds, route = L.native()
    g = Generated(root, n=n)
    (root / 'native').mkdir(parents=True)
    whole = []
    for i in range(n):
        m, k = g.m[i], g.L[i]
        s = L.scene(i, m + k, i % 3 > 0, (np.float32, np.float64)[i % 5 == 2], (None, (1, 4), (6, 17))[i % 3])      # a third in each speed group, or some training set lacks one
        ego = s['metadata']['sdc_id']
        s['id'] = s['metadata']['scenario_id'] = g.ids[i]
        w = np.random.default_rng([42, i])
        for j, (name, t) in enumerate(s['tracks'].items()):      # some objects are not seen at the anchor
            if name != ego and t['state']['valid'][:20].any() and w.random() < .05:
                t['state']['valid'][20] = False
        fed = pickle.loads(pickle.dumps(s))
        with contextlib.redirect_stdout(io.StringIO()):
            route['history_only'](fed)
            every, full = L.named(ds, fed, None, len(s['tracks']))
            ids, _ = L.named(ds, fed, None, 32)
            sample = route['unique_prediction'](ds, fed, s['id'], ego)
            o, = ds.process(ds.preprocess(pickle.loads(pickle.dumps(s))))
        assert ids == every[:32] and len(ids) == m + 1 and len(every) == m + k + 1, (i, m, k, len(ids), len(every))
        slots, outs, at = ids + [None] * (31 - m), sorted(every[32:], key=str.encode), {name: j for j, name in enumerate(every)}
        rows = []
        for j, name in enumerate(every[1:], 1):
            seen = full['obj_trajs_mask'][j]
            rows.append(dict(track_id=name, rank=j, history_valid_frames=int(seen.sum()), current_valid=bool(seen[20]), object_type=s['tracks'][name]['type'],
                             current_distance=round(float(np.linalg.norm(full['obj_trajs'][j, 20, :2])), 3) if seen[20] else None))
        chosen = sorted({x['track_id'] for x in rows if w.random() < .35}) if w.random() < .95 else None
        gt, valid = np.asarray(o['center_gt_trajs']), np.asarray(o['center_gt_trajs_mask'])
        assert valid[:30].all()
        about = dict(slots=slots, outs=outs, chosen=chosen, stage=dict(superset_index=g.origin[i], scenario_id=s['id'], sdc_id=ego, N=len(rows), context=rows[:14], outside=rows[14:]))
        np.savez(root / 'native' / ('%d.npz' % i), about=np.array(json.dumps(about)), y=np.array(gt[:30, :2], np.float64), w_map_center=np.asarray(sample['map_center'], np.float32),
                 w_center_objects_world=sample['center_objects_world'], **{'s0_' + f: sample[f] for f in AGENT},
                 **{'cand_' + f: full[f][[at[x] for x in outs]] if outs else np.zeros((0,) + full[f].shape[1:], full[f].dtype) for f in AGENT})
        whole.append((s, chosen))
    folder, proto = root / 'labels', os.environ.get('DRESS_PROTO')
    program = Path(proto).read_bytes() if proto else L.PROTO
    module = ModuleType('causal_labels_pb2')
    sys.modules['causal_labels_pb2'] = module
    exec(compile(program, 'causal_labels_pb2', 'exec'), vars(module))

    def message(sid, labelers):
        if not proto:
            return json.dumps(dict(id=sid, labelers=labelers)).encode()
        m = module.CausalLabels(scenario_id=sid)
        for x in labelers:
            m.labeler_results.add().causal_agent_ids.extend(x)
        return m.SerializeToString()
    loc, count, said = {}, {}, [message('elsewhere', [['1']])]
    for i, (s, chosen) in enumerate(whole):
        x = L.put(folder / 'converted' / ('%05d' % (i % 3)) / ('sd_%s.pkl' % s['id']), pickle.dumps(s, protocol=pickle.HIGHEST_PROTOCOL))
        loc[s['id']] = dict(x, scenario_id=s['id'], sdc_id=s['metadata']['sdc_id'])
        count[s['id']] = {k: 1 for k in s['tracks']}
        if chosen is not None:
            said.append(message(s['id'], [chosen[::2], [' 0%s ' % x for x in chosen[1::2]] + ['x-1'] * (i % 97 == 5)]))
    tf, p = L.put(folder / 'made_causal_labels.tfrecord', L.framed(said)), L.put(folder / 'proto' / 'causal_labels_pb2.py', program)
    b = L.put(folder / 'BINDINGS.json', wire(dict(locators=loc, annotations=dict(tf, proto_dir=str(folder / 'proto'), track_id_counts=count))))
    (root / 'converted.json').write_text(json.dumps(dict(kind='womd-converted', converted_root=str(folder / 'converted'), bindings=b, annotations=tf, proto=p)), 'utf-8')
    print('%d scenes, %d to %d tracks, messages of %s' % (n, min(len(s['tracks']) for s, _ in whole), max(len(s['tracks']) for s, _ in whole), proto or 'the stand-in'))


def prepared(root, n, many):
    env = dict(os.environ, PYTHONPATH=os.pathsep.join([str(Q / 'code'), os.environ.get('PYTHONPATH', '')]), **ONE)
    me = lambda *a: subprocess.Popen([sys.executable, '-B', str(HERE / 'dress49.py'), str(root.parent), str(n), 'part', *map(str, a)], env=env)
    for what in (['shared'], list(map(str, SEEDS))):
        ps = [me('prepare', w, k, many) for w in what for k in range(many)]
        assert [p.wait() for p in ps] == [0] * len(ps)
        ps = [me('seal', w, many) for w in what]
        assert [p.wait() for p in ps] == [0] * len(ps)


def read(base, n, kind):
    import issue41
    root, here = base / 'set', base / ('read_' + kind)
    here.mkdir(mode=0o700)
    parts = Generated(root, n=n).entries()
    if kind == 'converted':
        parts['labels'] = J(root / 'converted.json')
    hooks = HERE / 'hooks41.py'
    path, pin = issue41.issue(here / 'issue', Q / 'code', parts, root=str(here / 'root'), run='dress', science=dict(tolerance=[1e-7, 1e-10], cv_rule='latest_consecutive_pair', annotation_absent='no_label_rows'),
                              rehearsal=dict(root=str(base), files='generated', module=dict(path=str(hooks), sha256=sha256(hooks.read_bytes()).hexdigest()),
                                             args=dict(faults={}, maker='dress49', generated=dict(root=str(root), n=n), note=str(here / 'opened_labels.txt'))))
    (here / 'which.json').write_text(json.dumps([str(path), pin]), 'utf-8')
    env = {k: os.environ[k] for k in ('PATH', 'HOME', 'SYSTEMROOT', 'TEMP', 'TMP', 'PYTHONPATH') if k in os.environ}
    for step in ('check', 'prelabel', '20261006', 'all'):
        t = time.time()
        rc = subprocess.run([sys.executable, '-B', '-s', str(Q / 'code/parent41.py'), str(path), pin, step], env=env).returncode
        print('step', step, 'rc', rc, 'seconds %.0f' % (time.time() - t), flush=True)
        if step == 'prelabel':
            assert not (here / 'opened_labels.txt').exists(), 'a label file was opened by the label-free pass'
        if rc:
            sys.exit(rc)


def same(base, n):
    bad = 0

    def say(name, got, want):
        nonlocal bad
        bad += got != want
        print('ok  ' if got == want else 'FAIL', name, '\n       observed', str(got)[:400], '\n       expected', str(want)[:400])

    def files(kind):
        admin, out = base / ('read_' + kind) / 'root/admin', {}
        for s in SEEDS:
            for f in J(admin / ('HANDED_%d.json' % s))['folders']:
                out.update({'%d/%s' % (s, p.name): p.read_bytes() for p in Path(f).iterdir()})
        joint = Path(J(sorted(admin.glob('JOINT_step_*'))[-1])['folder'])
        return dict(out, **{'joint/' + p.name: p.read_bytes() for p in joint.iterdir()})
    a, b = files('converted'), files('tables')
    arms = ['F', *('F_' + k for k in ('acted', 'decision', 'endpoint', 'gain', 'pick', 'product', 'profile', 'projection', 'statistics'))]
    both = ['C', 'C_product', 'C_profile', *arms]
    say('the same names of records, each seed with these', (sorted(a) == sorted(b), [sorted(k[9:] for k in a if k.startswith(str(s))) for s in SEEDS]), (True, [both, both, arms]))
    say('records and joint files that differ', [k for k in a if a[k] != b.get(k)], ['joint/MTR_F_EXIT.json'])
    x, y = (json.loads(f['joint/MTR_F_EXIT.json']) for f in (a, b))
    print('       the exit records differ in', [k for k in x if x[k] != y.get(k)])
    note = [q.rsplit(' ', 1) for q in (base / 'read_converted/opened_labels.txt').read_text().splitlines()]
    say('label files opened: every scene and the annotations once per seed, after the access record', (len(note), len({p for p, _ in note}), {w for _, w in note}), (3 * (n + 1), n + 1, {'recorded'}))
    for s in SEEDS:
        out = (base / 'read_converted/root/admin').glob('*%d*' % s)
        said = [json.loads(q) for p in out if p.suffix in ('.out', '.log', '.jsonl') for q in p.read_text('utf-8').splitlines() if 'labels scanned' in q]
        say('%d: histories of the scenes and of the inputs, to the last bit' % s, [(q['windows'], q['to_the_bit'], q['largest']) for q in said][:1], [(n, n, 0)])
    print('files=%d failed=%d' % (len(a), bad))
    return bad


if __name__ == '__main__':
    base, n, step, more = Path(sys.argv[1]).resolve(), int(sys.argv[2]), sys.argv[3], sys.argv[4:]
    base.mkdir(mode=0o700, exist_ok=True)
    if step == 'scenes':
        scenes(base / 'set', n)
    elif step == 'set':
        prepared(base / 'set', n, int(more[0]))
    elif step == 'part':
        g = Generated(base / 'set', n=n)
        g.prepare(more[1], *map(int, more[2:])) if more[0] == 'prepare' else g.seal(more[1], *map(int, more[2:]))
    elif step == 'read':
        read(base, n, more[0])
    else:
        sys.exit(same(base, n) > 0)
