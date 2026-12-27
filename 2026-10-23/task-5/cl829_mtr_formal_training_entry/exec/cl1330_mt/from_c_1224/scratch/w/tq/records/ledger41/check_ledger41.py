"""Tests of ledger41.py on the made-up fixture. Usage: check_ledger41.py <empty work folder>. Exit 0 only if every line agrees."""
import ast
import copy
import gc
import io
import json
import os
import sys
import weakref
from pathlib import Path
from types import SimpleNamespace as NS

import numpy as np

import fx41 as fx
import ledger41 as L
from fit29 import cl247_core, features, main, native
from primary_local import order_view
from primary_local.paired_feed import Pair
from store41 import Refused, sha, wire

root = Path(sys.argv[1])
root.mkdir()                                             # an old folder is refused
S6, S7 = 20261006, 20261007
bad = passed = refused = 0


def line(ok, what, observed, expected):
    global bad
    bad += not ok
    print('%s  %-58s observed %s | expected %s' % ('ok  ' if ok else 'FAIL', what, observed, expected))


def equal(what, observed, expected):
    global passed
    passed += 1
    line(observed == expected, what, observed, expected)


def refuse(what, category, f):
    global refused
    refused += 1
    try:
        f()
        got = 'accepted'
    except Refused as e:
        got = str(e)
    except Exception as e:
        got = 'foreign ' + type(e).__name__ + ' ' + str(e)[:80]
    line(got == category, what, got, category)


def source(d, rule='last_two_valid', counts=None):
    return L.Source(L.Files(), d['inputs'], d['ledgers'], counts or d['counts'], rule)


def ready(d, histories=True, **k):
    s = source(d, **k)
    s.roster()
    if histories:
        s.histories()
    return s


def same(a, b):
    return set(a) == set(b) and all(a[k].dtype == b[k].dtype and a[k].shape == b[k].shape and np.array_equal(a[k], b[k]) for k in a)


keep = {}
d = fx.build(root / 'base', keep=keep)
print('fixture: windows, actions, order rows', d['counts'])
equal('fixture counts', d['counts'], [4, 1 + 6 + 94 + 1055, 0 + 5 + 31 + 31])

# ---------------------------------------------------------------- roster
s = ready(d)
equal('ids in INPUT order', s.ids, tuple(fx.NAMES))
equal('origin', s.origin, (1, 2, 4, 5))
equal('scenes in the stage list', s.scenes, 7)
equal('lexical rank among a b c k m y z', s.lexical, (4, 1, 6, 0))
menus = [f.physical for f in s.fixed]
equal('actions per window', [len(m) for m in menus], [1, 6, 94, 1055])
stage = [json.loads(x) for x in Path(d['inputs']['stage']['path']).read_bytes().splitlines()]
want = np.quantile([o['history_valid_frames'] for r in stage for o in r['context'] + r['outside']], [1 / 3, 2 / 3])
equal('history cuts', s.cuts, tuple(map(float, want)))
meta = [w['meta'] for w in json.loads(Path(d['inputs']['input']['path']).read_bytes())['windows']]
equal('index', s.index, sha(wire([list(s.ids), [1, 2, 4, 5], [4, 1, 6, 0], [[m['slot_ids'], m['cand_ids']] for m in meta]])))
equal('fixed: names and tuple', (s.fixed[1].sid, s.fixed[1].ego, len(s.fixed[1]), len(s.fixed)), ('scene-b', 'scene-b-ego', 6, 4))
ok = all([o['track_id'] for o in f.stage['context']] == [x for x in f.slots[1:] if x] and [o['track_id'] for o in f.stage['outside']] == list(f.outs)
         for f in s.fixed)
raw_order = [o['track_id'] for o in stage[5]['context']] == [x for x in s.fixed[3].slots[1:]]
equal('stage objects in slot and candidate order (file order: no)', (ok, raw_order), (True, False))

# ---------------------------------------------------------------- histories, constant velocity, second context
equal('histories equal the arrays written', all(np.array_equal(h, keep['history', i]['s0_obj_trajs']) and h.dtype == np.float32 and
      np.array_equal(m, keep['history', i]['s0_obj_trajs_mask']) and not h.flags.writeable for i, (h, m) in enumerate(s.history)), True)
text = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields/made35.py')
gate = NS(np=np)
for x in ast.parse(text.read_text('utf-8')).body:
    if isinstance(x, ast.FunctionDef) and x.name == 'gate_cv' or isinstance(x, ast.Assign) and x.targets[0].id == 'TIME':
        exec(compile(ast.Module([x], []), 'made35', 'exec'), gate.__dict__)
t = ready(d, rule='latest_consecutive_pair')
bits = lambda x: None if x is None else sha(np.ascontiguousarray(x).tobytes())
xy = [(np.asarray(h[0], float)[:, :2], m[0]) for h, m in s.history]
equal('cv under last_two_valid', [bits(x) for x in s.cv], [bits(cl247_core.cv_pred(*x)) for x in xy])
equal('cv under latest_consecutive_pair', [bits(x) for x in t.cv], [bits(gate.gate_cv(*x)) for x in xy])
equal('windows without a velocity; rules differ', ([x is None for x in s.cv], s.cv_rules_differ, t.cv_rules_differ), ([True, False, False, False], 1, 1))
rng, n, both = np.random.default_rng(5), 0, [0, 0, 0]
for _ in range(3000):
    seen = rng.random(21) < rng.choice([.1, .3, .6, .9])
    seen[20] = True
    p = rng.normal(size=(21, 2)).astype(np.float32).astype(float)
    a, b, g = L.RULES['last_two_valid'](p, seen), L.RULES['latest_consecutive_pair'](p, seen), gate.gate_cv(p, seen)
    n += bits(b) == bits(g) and bits(a) == bits(cl247_core.cv_pred(p, seen))
    both[0] += b is None
    both[1] += a is None
    both[2] += a is not None and b is not None and np.array_equal(a, b) == bool(seen[19])
equal('3,000 made-up masks: both rules bit for bit', n, 3000)
line(both[1] < both[0], '  of them without a velocity (gate, item 12b), agreeing', both, 'gate more often none')
worst, speeds, zeros = 0., [], 0
for i, f in enumerate(s.fixed):
    m = s.meta(i)
    common, ctx = features.history_columns(m.history, sum(x is not None for x in m.slots) - 1 + len(m.outs), len(m.outs))
    x, v = L.context(m)
    speeds.append(v == common[4])
    if ctx is None:
        zeros += bool((x == 0).all())
    else:
        worst = max(worst, float(np.abs(x - ctx).max()))
equal('context: speed exact, zeros where no candidate', (speeds, zeros), ([True] * 4, 2))
line(worst < 1e-9, 'context against history_columns, largest difference', worst, '< 1e-9')
m = s.meta(3)
h = m.history['s0_obj_trajs'].copy()
h[7, np.flatnonzero(m.history['s0_obj_trajs_mask'][7])[-1], 0] += .001
common, ctx = features.history_columns(dict(m.history, s0_obj_trajs=h), 64, 33)
line(np.abs(L.context(m)[0] - ctx).max() > 1e-6, 'context: one coordinate moved by 1 mm is seen', float(np.abs(L.context(m)[0] - ctx).max()), '> 1e-6')

# ---------------------------------------------------------------- generators
for seed in (S6, S7):
    for arm, beside, make in (('F', 'O', s.formal), ('C', 'O_CERT', s.certificate)):
        got = []
        for i, (m, raw, side, oside, oarr) in enumerate(make(seed)):
            a = native.decode('MTR', m.slots, m.outs, m.physical, raw)
            xy = order_view.project('F' if arm == 'F' else 'C', seed, m, side, oside, oarr)
            xy = xy if arm == 'F' else xy[2]
            o = keep[seed, beside, i]
            got.append(same(raw, keep[seed, arm, i]) and same(oarr, o) and side['window_id'] == oside['window_id'] == m.sid == s.ids[i] and
                       m.superset_index == s.origin[i] and m.lexical == s.lexical[i] and len(a.Y) == len(m.physical) and
                       np.array_equal(xy, o['traj'][np.arange(len(o['top1'])), o['top1']]) and raw['traj'].dtype == np.float32)
        equal('%s beside %s, %d: arrays, decode, project' % (arm, beside, seed), got, [True] * 4)
before = s.files.files
rows = list(s.formal(S6, order=False))
equal('order=False: files opened, both None', (s.files.files - before, [r[3:] for r in rows]), (4, [(None, None)] * 4))
del rows
g = s.formal(S6)
x = next(g)
refs = [weakref.ref(x[1]['traj']), weakref.ref(x[4]['traj'])]
del x
gc.collect()
equal('a window given out is held by nobody inside', [r() is None for r in refs], [True, True])
g.close()
k = source(d)
k.roster()
g = k.formal(S6)
equal('nothing opened before next()', (k.files.files, k.arms), (3, {}))
A = d['ledgers'][str(S6)]
bind = NS(seed=S6, counts=tuple(d['counts']), index=s.index, F=A['F']['receipt'], C=A['C']['receipt'], O=A['O']['closed'], O_CERT=A['O_CERT']['closed'])
pair = Pair(bind, dict(main=dict(formal=bind.F, certificate=bind.C), order=dict(seed=S6, precision='highest', release=False, checkpoint=A['checkpoint_sha256'],
                                                                              O=A['O'], O_CERT=A['O_CERT'])))
f = main.prelabel('MTR', (r[:2] for r in pair.formal(((m, raw, None, s.cv[i]), a, b, c) for i, (m, raw, a, b, c) in enumerate(s.formal(S6)))), s.ids)
orders = pair.orders()
got = [next(orders)[0] == m.sid for m, raw in pair.certificate(((m, raw), a, b, c) for m, raw, a, b, c in s.certificate(S6))]
equal('paired_feed.Pair over both arms', (f['actions'], got, next(orders, None)), (d['counts'][1], [True] * 4, None))
s.open(S6)
one = s.files.files
s.open(S6)
equal('open() a second time reads nothing', s.files.files - one, 0)
equal('files and bytes counted (roster and histories of the third reader)', (k.files.files, k.files.bytes), (3, sum(os.path.getsize(d['inputs'][x]['path']) for x in ('input', 'selection', 'stage'))))


# ---------------------------------------------------------------- damage: files
def flip(path, new, at=-1):
    b = bytearray(Path(path).read_bytes())
    b[at] ^= 1
    fx.save(Path(new), bytes(b))
    return str(new)


F = L.Files()
one = d['inputs']['stage']
equal('Files.get returns the bytes', sha(F.get(one['path'], one['sha256'])), one['sha256'])
refuse('file: one flipped bit', 'file_digest', lambda: F.get(flip(one['path'], root / 'x/flip'), one['sha256']))
refuse('file: another digest', 'file_digest', lambda: F.get(one['path'], sha(b'other')))
refuse('file: no digest given', 'file_pin', lambda: F.get(one['path'], None))
refuse('file: digest of zeros', 'file_pin', lambda: F.get(one['path'], '0' * 64))
refuse('file: absent', 'file_unreadable', lambda: F.get(root / 'x/none', one['sha256']))
refuse('file: a folder', 'file_kind', lambda: F.get(root / 'x', one['sha256']))
refuse('file: relative path', 'file_link', lambda: F.get(Path(one['path']).name, one['sha256']))
refuse('file: path with ..', 'file_link', lambda: F.get(root / 'x/../base/stage.jsonl', one['sha256']))
if os.name == 'nt':
    import _winapi
    _winapi.CreateJunction(str(root / 'base'), str(root / 'x/junction'))
else:
    os.symlink(root / 'base', root / 'x/junction')
refuse('file: through a linked folder', 'file_link', lambda: F.get(root / 'x/junction/stage.jsonl', one['sha256']))
try:
    os.symlink(one['path'], root / 'x/link')
    refuse('file: a link', 'file_link', lambda: F.get(root / 'x/link', one['sha256']))
except OSError as e:
    print('NOT RUN  file: a link; this account may not make one (%s)' % type(e).__name__)


class Growing:
    """The file gets one more byte after it was read."""
    def __init__(self, f):
        self.f = f
    def __enter__(self):
        return self
    def __exit__(self, *a):
        self.f.close()
    def fileno(self):
        return self.f.fileno()
    def read(self):
        b = self.f.read()
        with open(grown, 'ab') as g:
            g.write(b'x')
        return b


grown = root / 'x/grown'
fx.save(grown, Path(one['path']).read_bytes())
L.open = lambda *a, **k: Growing(open(*a, **k))
refuse('file: changed while it was read', 'file_changed', lambda: F.get(grown, one['sha256']))
del L.open

# ---------------------------------------------------------------- damage: lists
for j, word in enumerate(('windows', 'actions', 'order rows')):
    c = list(d['counts'])
    c[j] += 1
    refuse('counts: %s off by one' % word, 'roster_totals', lambda: ready(d, histories=False, counts=c))
refuse('constant-velocity rule not named', 'cv_rule', lambda: source(d, rule='last'))


def lists(word, category, histories=False, **change):
    folder = root / 'lists' / word.replace(' ', '_').replace(':', '')
    refuse('lists: ' + word, category, lambda: ready(fx.varied_inputs(d, folder, **change), histories=histories))


def swap(z, i, j):
    z[i], z[j] = z[j], z[i]


def put(z, *where, to):
    for k in where[:-1]:
        z = z[k]
    z[where[-1]] = to(z[where[-1]])


v = fx.varied_inputs(d, root / 'lists/unchanged')
equal('lists: an unchanged copy passes', ready(v).index, s.index)
lists('two stage rows exchanged', 'stage_order', stage=lambda z: swap(z, 1, 2))
lists('a stage scene twice', 'stage_order', stage=lambda z: put(z, 0, 'scenario_id', to=lambda x: 'scene-c'))
lists('two selection rows exchanged', 'roster_windows', chosen=lambda z: swap(z, 1, 2))
lists('two windows exchanged in both', 'roster_superset_order', chosen=lambda z: swap(z, 1, 2), items=lambda z: swap(z, 1, 2))
lists('superset index of another scene', 'stage_join', chosen=lambda z: put(z, 1, 'superset_index', to=lambda x: 3))
lists('another ego in the stage row', 'roster_ego', stage=lambda z: put(z, 5, 'sdc_id', to=lambda x: 'other'))
lists('a rank off by one', 'stage_objects', stage=lambda z: put(z, 5, 'context', 3, 'rank', to=lambda x: x + 1))
lists('an object of the stage row missing', 'stage_objects', stage=lambda z: z[5]['outside'].pop())
lists('a stage field missing', 'roster_format', stage=lambda z: z[5]['outside'][0].pop('rank'))
lists('candidate count off by one', 'roster_counts', chosen=lambda z: put(z, 3, 'L_mtr', to=lambda x: x + 1))
lists('candidates beside an empty slot', 'roster_format', items=lambda z: put(z, 1, 'meta', 'cand_ids', to=lambda x: ['c']))
lists('name of a history file', 'roster_file', items=lambda z: put(z, 1, 'file', to=lambda x: 'w/x.npz'))
lists('digest differs between INPUT and SELECTION', 'roster_file', chosen=lambda z: put(z, 1, 'npz_sha256', to=lambda x: sha(b'')))

# ---------------------------------------------------------------- damage: histories
lists('history_valid_frames of a neighbour', 'history_flags', True, stage=lambda z: put(z, 2, 'context', 0, 'history_valid_frames', to=lambda x: x - 1))


def current(z):
    """One object of the largest window, still valid by itself: a candidate, its distance taken away with its flag."""
    o = next(o for o in z[5]['context'] + z[5]['outside'] if '-c' in o['track_id'] and o['current_valid'])
    o.update(current_valid=False, current_distance=None)


lists('current_valid of a candidate', 'history_flags', True, stage=current)


def changed(**what):
    def f(b):
        a = fx.unpack(b)
        for k, g in what.items():
            a[k] = g(a[k])
        return fx.npz(**a)
    return f


def at(i, value):
    def f(x):
        x = x.copy()
        x[i] = value(x[i]) if callable(value) else value
        return x
    return f


lists('a mask bit of a neighbour', 'history_flags', True, npzs={3: changed(s0_obj_trajs_mask=at((4, 11), lambda x: ~x))})
lists('a mask bit of a candidate', 'history_flags', True, npzs={3: changed(cand_obj_trajs_mask=at((4, 11), lambda x: ~x))})
lists('two neighbours exchanged in the masks', 'history_flags', True, npzs={3: changed(s0_obj_trajs_mask=lambda x: x[[0, *range(2, 32), 1]])})
lists('ego not current', 'history_ego_not_current', True, npzs={1: changed(s0_obj_trajs_mask=at((0, 20), False))})
v = fx.varied_inputs(d, root / 'lists/no_candidate_array', npzs={1: changed(cand_obj_trajs_mask=lambda x: np.zeros(0))})
equal('histories: no candidate, whatever empty array is stored', len(ready(v).history), 4)
lists('candidate masks stored as float64', 'history_shape', True, npzs={3: changed(cand_obj_trajs_mask=lambda x: x.astype(float))})
lists('history stored as float64', 'history_shape', True, npzs={1: changed(s0_obj_trajs=lambda x: x.astype(float))})
lists('a history that is no number', 'history_cv', True, npzs={2: changed(s0_obj_trajs=at((0, 20, 0), np.nan))})
v = fx.varied_inputs(d, root / 'lists/flipped')
p = Path(v['inputs']['npz_root']) / fx.name('scene-b')
flip(p, p, 500)
refuse('history file: one flipped bit', 'file_digest', lambda: ready(v))
v = fx.varied_inputs(d, root / 'lists/exchanged')
a, b = (Path(v['inputs']['npz_root']) / fx.name(x) for x in ('scene-b', 'scene-z'))
x, y = a.read_bytes(), b.read_bytes()
a.write_bytes(y)
b.write_bytes(x)
refuse('two history files exchanged', 'file_digest', lambda: ready(v))
refuse('histories() before roster()', 'roster_first', lambda: source(d).histories())
refuse('open() before roster()', 'roster_first', lambda: source(d).open(S6))
refuse('meta() before histories()', 'histories_first', lambda: ready(d, histories=False).meta(0))


# ---------------------------------------------------------------- damage: ledgers
cases = 0


def ledger(word, category, seed=S6, arm='F', read=False, edit=None, **change):
    global cases
    cases += 1
    v = fx.varied_ledger(d, root / 'ledgers' / str(cases), seed, arm, **change)
    if edit:
        edit(v['ledgers'][str(seed)][arm])
    s.ledgers, s.arms = v['ledgers'], {}

    def f():
        s.open(seed)
        if read:
            g = (s.formal if arm in ('F', 'O') else s.certificate)(seed, order=arm[0] == 'O')
            next(g), next(g)
    if category is None:
        f()
        equal('%s: %s' % (arm, word), 'accepted', 'accepted')
    else:
        refuse('%s: %s' % (arm, word), category, f)
    s.ledgers, s.arms = d['ledgers'], {}


def model(k, value):
    return dict(head=lambda z: put(z, 'model', k, to=lambda x: value), run=lambda z: put(z, 'model', k, to=lambda x: value))


for arm in L.ROLE:
    ledger('an unchanged copy, two windows read', None, arm=arm, read=True)
    ledger('precision medium', 'ledger_precision', arm=arm, **model('matmul_precision', 'medium'))
    ledger('precision medium in the header only', 'ledger_run_identity', arm=arm, head=model('matmul_precision', 'medium')['head'])
    ledger('another seed', 'ledger_checkpoint', arm=arm, **model('seed', S7))
    ledger('another checkpoint', 'ledger_checkpoint', arm=arm, **model('checkpoint_sha256', sha(b'other')))
    ledger('epoch 39', 'ledger_checkpoint', arm=arm, **model('epoch', 39))
    ledger('s4b not passed', 'ledger_s4b', arm=arm, run=lambda z: put(z, 's4b', 'verdict', to=lambda x: 'fail'))
    ledger('the other packing', 'ledger_role', arm=arm, head=lambda z: put(z, 'packing', to=lambda x: 'formal' if x[0] == 'c' else 'certificate'))
    ledger('batch size 64', 'ledger_role', arm=arm, head=lambda z: put(z, 'batch_size', to=lambda x: 64))
    ledger('launch code', 'ledger_run_identity', arm=arm, run=lambda z: put(z, 'launch_code', 'entry.py', to=lambda x: sha(b'')))
    ledger('another input list', 'ledger_inputs', arm=arm, run=lambda z: put(z, 'input_sha256', to=lambda x: sha(b'')))
    ledger('another selection', 'ledger_inputs', arm=arm, run=lambda z: put(z, 'selection_sha256', to=lambda x: sha(b'')))
    ledger('two rows exchanged', 'ledger_ordered_windows', arm=arm, rows=lambda z: swap(z, 0, 1))
    ledger('two rows and the window order exchanged', 'ledger_ordered_windows', arm=arm, rows=lambda z: swap(z, 0, 1), head=lambda z: swap(z['window_order'], 0, 1))
    ledger('a row missing', 'ledger_ordered_windows', arm=arm, rows=lambda z: z.__delitem__(-1))
    ledger('n_actions of a row off by one', 'ledger_totals', arm=arm, rows=lambda z: put(z, 3, 'n_actions', to=lambda x: x + 1))
    ledger('a shard under another name', 'ledger_file_names', arm=arm, rows=lambda z: put(z, 3, 'file', to=lambda x: z[2]['file']))
    ledger('no pin for LEDGER.jsonl', 'ledger_pins', arm=arm, edit=lambda z: z['pins'].pop('LEDGER.jsonl'))
    ledger('a wrong pin for HEADER.json', 'file_digest', arm=arm, edit=lambda z: put(z, 'pins', 'HEADER.json', to=lambda x: sha(b'')))
    ledger('a wrong pin for READBACK.json', 'file_digest', arm=arm, edit=lambda z: put(z, 'pins', 'READBACK.json', to=lambda x: sha(b'')))
for arm in ('O', 'O_CERT'):
    ledger('model of another run', 'ledger_order_model', arm=arm, **model('run_identity', 'other'))
    ledger('another frame', 'ledger_order_model', arm=arm, head=lambda z: put(z, 'frame', 'a', to=lambda x: 0))
    ledger('no READBACK.json pinned', None, arm=arm, edit=lambda z: z['pins'].pop('READBACK.json'))
ledger('no READBACK.json pinned', 'ledger_readback_pin', edit=lambda z: z['pins'].pop('READBACK.json'))
ledger('READBACK.json pinned', 'ledger_readback_pin', seed=S7, arm='C', edit=lambda z: put(z, 'pins', to=lambda x: dict(x, **{'READBACK.json': sha(b'x')})))


def merged(other=None):
    def f(z):
        a, b = dict(copy.deepcopy(z), part='A'), dict(copy.deepcopy(z), part='B')
        b['model']['checkpoint'] = '/y'
        if other:
            b[other] = sha(b'')
        return dict(merged_parts=2, part_A=a, part_B=b)
    return f


ledger('merged run identity', None, arm='C', read=True, run=merged())
ledger('merged run identity', 'ledger_merged_parts', arm='F', run=merged())
ledger('merged parts with two selections', 'ledger_merged_parts', arm='C', run=merged('selection_sha256'))


# ---------------------------------------------------------------- damage: shards (window 1, six actions, five order rows)
def shardwise(side=None, resave=True, **what):
    def f(b):
        a = fx.unpack(b)
        z = json.loads(bytes(a.pop('side_json')))
        if side:
            z = side(z) or z
        for k, g in what.items():
            a[k] = g(a[k])
        return fx.npz(side_json=fx.text(z), **a)
    return {1: f}


def other_window(seed, arm):
    def f(b):
        z = Path(d['ledgers'][str(seed)][arm]['root'])
        return (z / fx.name(fx.NAMES[0])).read_bytes()
    return {1: f}


def other_seed(arm):
    return {1: lambda b: (Path(d['ledgers'][str(S7)][arm]['root']) / fx.name(fx.NAMES[1])).read_bytes()}


order = [0, 2, 1, 3, 4, 5]
for arm in ('F', 'C'):
    ledger('two rows of trajectories exchanged', 'shard_returned_six', arm=arm, read=True, shards=shardwise(traj=lambda x: x[order]))
    ledger('two actions exchanged in every array', 'shard_action_o_slot', arm=arm, read=True,
           shards=shardwise(**{k: (lambda x: x[order]) for k in ('traj', 'probs', 'kept_ids', 'kept_traj', 'top1', 'a_type', 'o_slot', 'i_index')}))
    ledger('two actions exchanged in the note', 'shard_post', arm=arm, read=True, shards=shardwise(side=lambda z: put(z, 'post_ids', to=lambda x: [x[k] for k in order])))
    ledger('note of another seed', 'shard_window_identity', arm=arm, read=True, shards=shardwise(side=lambda z: put(z, 'seed', to=lambda x: S7)))
    ledger('shard of another seed', 'shard_window_identity', arm=arm, read=True, shards=other_seed(arm))
    ledger('shard of another window', 'shard_window_identity', arm=arm, read=True, shards=other_window(S6, arm))
    ledger('winner not the most probable', 'shard_winner', arm=arm, read=True, shards=shardwise(top1=lambda x: ((x + 1) % 64).astype(x.dtype)))
    ledger('one probability changed', 'shard_prediction', arm=arm, read=True, shards=shardwise(probs=at((2, 3), lambda x: x + .01)))
    ledger('a forecast that is no number', 'shard_prediction', arm=arm, read=True, shards=shardwise(traj=at((2, 3, 4, 0), np.inf)))
    ledger('one action too many', 'shard_counts', arm=arm, read=True, shards=shardwise(side=lambda z: put(z, 'n_actions', to=lambda x: x + 1)))
    ledger('no note', 'shard_format', arm=arm, read=True, shards={1: lambda b: fx.npz(**{k: v for k, v in fx.unpack(b).items() if k != 'side_json'})})
for arm in ('O', 'O_CERT'):
    ledger('shard of another window', 'order_window_identity', arm=arm, read=True, shards=other_window(S6, arm))
    ledger('shard of another seed', 'order_model_identity', arm=arm, read=True, shards=other_seed(arm))
    ledger('note of another seed', 'order_model_identity', arm=arm, read=True, shards=shardwise(side=lambda z: put(z, 'seed', to=lambda x: S7)))
    ledger('one row too many', 'order_window_identity', arm=arm, read=True, shards=shardwise(side=lambda z: put(z, 'n_actions', to=lambda x: x + 1)))
    ledger('the other packing in the note', 'order_window_identity', arm=arm, read=True, shards=shardwise(side=lambda z: put(z, 'packing', to=lambda x: 'x')))
for arm in L.ROLE:
    cases += 1
    v = fx.varied_ledger(d, root / 'ledgers' / str(cases), S6, arm)
    p = Path(v['ledgers'][str(S6)][arm]['root']) / fx.name(fx.NAMES[1])
    flip(p, p, 30000)
    s.ledgers, s.arms = v['ledgers'], {}
    g = (s.formal if arm in ('F', 'O') else s.certificate)(S6)
    next(g)
    refuse('%s: one flipped bit in a shard' % arm, 'file_digest', lambda: next(g))
    cases += 1
    v = fx.varied_ledger(d, root / 'ledgers' / str(cases), S6, arm, rows=lambda z: put(z, 1, 'sha256', to=lambda x: sha(b'')))
    s.ledgers, s.arms = v['ledgers'], {}
    g = (s.formal if arm in ('F', 'O') else s.certificate)(S6)
    next(g)
    refuse('%s: a wrong digest in LEDGER.jsonl' % arm, 'file_digest', lambda: next(g))
s.ledgers, s.arms = d['ledgers'], {}


# ---------------------------------------------------------------- correction table
def fit(**change):
    z = dict(cuts=[k * .5 for k in range(1, 10)], values=np.full((10, 30, 2), .01).tolist(), support=[3000] * 10, eligibility=dict(all=36854, eligible=30000))
    z.update(change)
    return z


def chain(k, z, rec=None, closed=None, named=None, raw=None):
    """origins -> closing -> files -> fit, made up"""
    p = root / 'table' / str(k)
    a = fx.save(p / 'fit.private', raw or wire(z))
    n = {'fit.private': a['sha256'], 'residuals.private': sha(b'residuals')}
    n.update(named or {})
    f = fx.save(p / 'files.json', wire(n))
    c = fx.save(p / 'CLOSED.json', wire(dict(dict(exit_sha256=sha(b'exit'), artifact=f['sha256']), **(closed or {}))))
    o = fx.save(p / 'ORIGINS.json', wire({'c06': dict(dict(rows=36854, closed=c['sha256'], exit_sha=sha(b'exit')), **(rec or {}))}))
    return dict(origins=o, closed=dict(path=c['path']), files=dict(path=f['path']), fit=dict(path=a['path']))


made = lambda k, z: dict(kind='made-up', fit=fx.save(root / 'table' / str(k) / 'fit.json', wire(z)))
a, b = L.table(F, chain(0, fit()), S6)
equal('table: the digest chain', (a.tolist(), b.shape, float(b[3, 4, 1]), a.flags.writeable), ([k * .5 for k in range(1, 10)], (10, 30, 2), .01, False))
a, b = L.table(F, made(1, dict(cuts=[1.] * 9, values=np.zeros((10, 30, 2)).tolist())), S6)
equal('table: made-up', (a.shape, b.shape), ((9,), (10, 30, 2)))
for k, (word, category, f) in enumerate((
        ('cuts not in order', 'table_shape', lambda: made('a', fit(cuts=[2.] + [1.] * 8))),
        ('nine bands', 'table_shape', lambda: made('b', fit(values=np.zeros((9, 30, 2)).tolist()))),
        ('an unknown kind', 'table_spec', lambda: dict(made('c', fit()), kind='real')),
        ('origins of another seed', 'table_format', lambda: chain('d', fit())),
        ('closing with another digest', 'file_digest', lambda: chain('e', fit(), rec=dict(closed=sha(b'')))),
        ('exit of another run', 'table_closing', lambda: chain('f', fit(), closed=dict(exit_sha256=sha(b'')))),
        ('files not those of the closing', 'file_digest', lambda: chain('g', fit(), closed=dict(artifact=sha(b'')))),
        ('fit with another digest', 'file_digest', lambda: chain('h', fit(), named={'fit.private': sha(b'')})),
        ('fit not canonical', 'table_canonical', lambda: chain('i', fit(), raw=json.dumps(fit()).encode())),
        ('support of four', 'table_support', lambda: chain('j', fit(support=[3000] * 9 + [4]))),
        ('eligible above the rows', 'table_support', lambda: chain('k', fit(eligibility=dict(all=36854, eligible=36855)))))):
    refuse('table: ' + word, category, lambda: L.table(F, f(), S7 if 'seed' in word else S6))

print('SUMMARY pass cases %d, refusal cases %d, lines that do not agree %d' % (passed, refused, bad))
sys.exit(bool(bad))
