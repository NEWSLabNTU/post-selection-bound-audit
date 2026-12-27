"""What the process opens before the access record (every 'open' the interpreter makes, not only Files.get), and three states that end the read after it."""
from common_odd import *
OUT = Path(sys.argv[1]).resolve()
OUT.mkdir()
ds, route = T.native()
scenes = [T.scene(i, 6, True, np.float32) for i in range(6)]
with contextlib.redirect_stdout(io.StringIO()):
    inp, counts = T.inputs(OUT / 'inputs', ds, route, scenes)
src = T.reader(inp, counts)
entry, _ = T.labels(OUT / 'files', scenes)
seen, on = [], [True]
sys.addaudithook(lambda e, a: seen.append(str(a[0])) if on[0] and e == 'open' and isinstance(a[0], (str, bytes)) or on[0] and e == 'open' and isinstance(a[0], os.PathLike) else None)
import os
t = T.truth(OUT / 'run', src, entry)
seen.clear()
with contextlib.redirect_stdout(io.StringIO()):
    t.take()
on[0] = False
k = next(i for i, p in enumerate(seen) if 'ACCESS_' in p)
print('opened before the access record:', [Path(p).name for p in seen[:k]])
print('after it:', len([p for p in seen[k + 1:] if 'converted' in p]), 'scenes,', len([p for p in seen[k + 1:] if p.endswith('.tfrecord')]), 'annotation file')


def run(name, src, entry):
    sys.modules.pop('causal_labels_pb2', None)
    t = T.truth(OUT / name, src, entry)
    with contextlib.redirect_stdout(io.StringIO()):
        got = T.outcome(t.take)
    print('%-70s %s%s' % (name, got if isinstance(got, str) else 'given out', ' AFTER THE ACCESS RECORD, scan can not be repeated' if isinstance(got, str) and t.opened and t.scanned is None else ''))


# one passing error of the disk
get, left = ledger41.Files.get, [1]
def once(self, path, pin):
    if 'converted' in str(path) and left[0]:
        left[0] = 0
        raise Refused('file_unreadable')                     # what get() makes of an OSError
    return get(self, path, pin)
ledger41.Files.get = once
run('one_scene_unreadable_once', src, entry)
ledger41.Files.get = get

# an object of the model's input that neither the scene nor the counts in the bindings know
other = [pickle.loads(pickle.dumps(s)) for s in scenes]
s = other[2]
name = next(k for k in s['tracks'] if k != s['metadata']['sdc_id'])
s['tracks'] = {('777' if k == name else k): v for k, v in s['tracks'].items()}
entry2, _ = T.labels(OUT / 'renamed', other)
c = json.loads(Path(entry2['bindings']['path']).read_bytes())['annotations']['track_id_counts'][s['id']]
print('   the counts, read before the access record, name the object of the slot:', name in c)
run('a_slot_the_bindings_do_not_know', src, entry2)
