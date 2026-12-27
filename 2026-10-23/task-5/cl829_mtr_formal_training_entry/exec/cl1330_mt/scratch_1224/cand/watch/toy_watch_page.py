"""Made-up data only; everything is written below the new folder given. Sentences of the watch page against look41, labels41, seed41, common41, mtr_sink40 and
release41 as they are.
Usage: toy_watch_page.py <new folder>"""
import importlib.util
import json
import os
import sys
from pathlib import Path
from types import SimpleNamespace as NS

sys.dont_write_bytecode = True
BASE = Path(__file__).resolve().parents[3] / 'first_read_final'
sys.path[:0] = [str(BASE / 'code')]
import common41 as c
import labels41
import mtr_sink40 as sink
import seed41
import staged_r11 as staged
import store41
from store41 import Refused, wire

W, S = Path(sys.argv[1]).resolve(), 20261006
W.mkdir()


def tool(name):
    spec = importlib.util.spec_from_file_location(name, BASE / 'watch' / (name + '.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


look41 = tool('look41')
ARGV = ('python', '-B', '-s', '/x/seed41.py', '/x/RELEASE.json', 'ab' * 32, str(S))
look41.processes = lambda: {ARGV}                        # the process of the seed is there


def lines(*x):
    return b''.join(wire(a) for a in x)


def world(name, access, out=(), store=(), spare_store=(), hold=None):
    root, spare = W / name / 'root', W / name / 'spare'
    for p in (W / name, root, root / 'admin', root / 'orders', spare, spare / 'run'):
        p.mkdir()
    a = root / 'admin'
    (a / 'RELEASE.json').write_bytes(wire(dict(spare_root=str(spare), run='run')))
    (a / ('START_%d_01.json' % S)).write_bytes(wire(dict(argv=list(ARGV), at='t0', parent=1)))
    (a / ('%d_01.out' % S)).write_bytes(lines(*out))
    (a / ('ACCESS_%d.jsonl' % S)).write_bytes(lines(*access))
    (a / ('STORE_%d.jsonl' % S)).write_bytes(lines(*[dict(event='sealed', arm=x) for x in store]))
    (spare / 'run' / ('STORE_%d.jsonl' % S)).write_bytes(lines(*[dict(event='sealed', arm=x) for x in spare_store]))
    if hold:
        (a / ('HOLD_%d_01.json' % S)).write_bytes(wire(hold))
    return root


def show(title, root):
    text, codes, _ = look41.look(root)
    print('--', title, '| codes', codes)
    for x in text:
        print('    ', x)


print('== line 79 of the page: what the look prints of the label files')
first = dict(at='t1', seed=S)
scanned = dict(step='seed', seed=S, state='labels scanned', windows=5858, future_off_the_grid=3)
short = dict(at='t2', seed=S, state='label files not read to the end', read_again=0)
show('the scenes are being read', world('a', [first]))
show('all scenes read, the annotation file broke off: the state that stands behind ACCESS', world('b', [first, short], [scanned], hold=dict(
    seed=S, state='stage_failed', allowed=['stage', 'end'], windows={}, fault=dict(kind='Refused', category='file_unreadable', where=[['labels41.py', 296, 'annotations'], ['ledger41.py', 84, 'get']]))))

print('== line 79: a scene file with another digest: is the scan over at once')
seen = []


class One(labels41.Converted):
    def __init__(self):
        self.files, self.entry, self.used, self.fit, self.wrong, self.pauses = None, {}, [], dict(read_again=0), {}, 60
        self.asks, self.told, self.asked = 0, lambda: None, [dict(scenario_id='s%d' % i) for i in range(6)]

    def window(self, r):
        seen.append(r['scenario_id'])
        if r['scenario_id'] == 's1':
            raise Refused('file_digest')
        return [True] * 30, [[0., 0.]] * 30


one, given = One(), []
try:
    for sid, *_ in one.scan(one.asked):
        given.append(sid)
except Refused as e:
    print('   refused', e, '| windows looked at', len(seen), 'of 6, asked for again', one.fit['read_again'], '| given out', given, '| wrong', one.wrong)

print('== lines 51 and 55: the disk of the run refuses to write but is not full (read-only, quota): F_product lies on the spare disk, the question cannot be put down')
print('   free here, GB:', round(c.free_gb(W)))
show('no HOLD, no STATE', world('c', [first, dict(short, state='label files read')], [scanned], ['F'], ['F_product_3', 'F_statistics_3', 'F_acted_3']))

print('== line 125: a sealed record that cannot be read at the moment, against the same bytes')
folders = []
for k in (1, 2):
    f = W / 'same' / ('stage_%02d' % k)
    f.mkdir(parents=True)
    (f / 'F_product').write_bytes(wire(dict(arm='F_product', seed=S)) + b'x' * 50)
    folders.append(f)
print('   both readable:', seed41.unlike(seed41.sealed(folders[:1]), seed41.sealed(folders[1:])))
right = seed41.opened


def sick(p):
    if Path(p).parent.name == 'stage_01':
        raise Refused('file')
    return right(p)


seed41.opened = sick
print('   the first not readable once:', seed41.unlike(seed41.sealed(folders[:1]), seed41.sealed(folders[1:])))
seed41.opened = right

print('== line 142: which ledgers one stage opens, and how often')
count = []


class Src:
    ids, origin, cuts, index = ('s0',), (0,), (0, 0), 'ab' * 32

    def formal(self, seed, order=True):
        count.extend(['F'] + ['O'] * order)
        return iter(())

    def certificate(self, seed, order=True):
        count.extend(['C'] + ['O_CERT'] * order)
        return iter(())


c.paired = lambda *a: NS(formal=lambda rows: iter(list(rows)), certificate=lambda rows: iter(list(rows)), orders=lambda: iter(()))
c.binding = lambda *a: None
c.second_view.__globals__['again'] = c.again
staged.seed_stage = lambda seed, ids, origin, view, draws, cert, orders, sink_, binding: [list(view.stream), list(view.independent), list(cert.stream)]
c.stage(Src(), {}, S, None, None, lambda: ([], None, None), None, (0, 0))
print('  ', {k: count.count(k) for k in ('F', 'C', 'O', 'O_CERT')})

print('== line 103: the joint step, the main table cannot be written once')
folder = W / 'joint'
folder.mkdir()


class Store(store41.Aggregate):
    def __init__(self, f):
        self.root, self.bound = Path(f), []

    def verified_private_aggregate_root(self):
        return self.root

    def put(self, path, data):
        if Path(path).name == 'MTR_F_MAIN_PRIVATE.tsv':
            raise OSError(28, 'made up: no room')
        return super().put(path, data)


import mtr_parent29
cols = tuple('c%d' % i for i in range(8))
per = {k: (0., 0., 0.) for k in cols}
res = NS(internal=dict(passers=(S,), decomposition=dict(per={S: per}, joint=None), endpoint={}, Delta=None, m=None), frozen_C={}, certificate_failed={}, projection={}, profile={}, endpoint={})
out = Store(folder)
print('  ', sink.finish(res, cols, None, mtr_parent29, out, out, lambda: 1, offered=(S,))[:2], '| files', sorted(p.name for p in folder.iterdir()))
