"""The changed package with the made-up source it already had: release check, label-free pass of the three seeds one after the other, one seed read.
And release41 alone with the entry of the new source: form, folder, and that a real release still ends there.
Usage: reg01.py <new folder>"""
import copy
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE / 'rehearsal'), str(HERE / 'code')]
import makeup41
import issue41
import common41 as c
import labels41
import parent41
import prelabel41
import release41
import seed41
from store41 import Refused, read_json, sha

base = Path(sys.argv[1]).resolve()
base.mkdir()
t0, bad = time.time(), 0


def say(ok, name, got):
    global bad
    bad += not ok
    print('%-6s %-58s %s   %d s, %d MB' % ('ok' if ok else 'WRONG', name, got, time.time() - t0, c.peak_mb()), flush=True)


def outcome(f):
    try:
        return f()
    except Refused as e:
        return str(e)


parts = makeup41.build(base / 'set')
path, pin = issue41.issue(base / 'runs', HERE / 'code', parts)
rel = c.release(path, pin)
say(rel.mode == 'made-up' and rel.doc['labels']['kind'] == 'made-up', 'release with the made-up source', 'accepted')

folder = base / 'set' / 'labels'
pair = lambda k, name: dict(path=str(folder / name), sha256=release41.FIRST_READ[k])
new = dict(kind='womd-converted', converted_root=str(folder / 'converted'), **{k: pair(k, k) for k in release41.FIRST_READ})
got = outcome(lambda: c.release(*issue41.issue(base / 'runs', HERE / 'code', parts, labels=new)))
say(not isinstance(got, str), 'made-up release with the entry of the new source', 'accepted' if not isinstance(got, str) else got)
for name, change, want in (('a missing field', lambda x: x.pop('proto'), 'labels'), ('a field too many', lambda x: x.update(seeds=1), 'labels'),
                           ('a path outside the rehearsal', lambda x: x.update(converted_root='D:\\elsewhere'), 'outside_rehearsal'),
                           ('no digest', lambda x: x['annotations'].update(sha256='0' * 63), 'no_digest'), ('another kind', lambda x: x.update(kind='other'), 'labels')):
    x = copy.deepcopy(new)
    change(x)
    got = outcome(lambda: c.release(*issue41.issue(base / 'runs', HERE / 'code', parts, labels=x)))
    say(got == want, 'entry with ' + name, got)
say(release41.ATTACHED == {}, 'nothing is attached for a real release', release41.ATTACHED)

run = parent41.prepare(rel, path)
r = c.Run(rel)
for s in c.SEEDS:
    prelabel41.run(rel, s)
    say(read_json(r.path('PRELABEL', s))['seed'] == s, 'label-free pass %d' % s, 'accepted')
one = seed41.Seed(rel, c.SEEDS[0])
say(one.run() == 0, 'seed %d, made-up truth' % c.SEEDS[0], 'handed over')
print('wrong:', bad)
sys.exit(bad > 0)
