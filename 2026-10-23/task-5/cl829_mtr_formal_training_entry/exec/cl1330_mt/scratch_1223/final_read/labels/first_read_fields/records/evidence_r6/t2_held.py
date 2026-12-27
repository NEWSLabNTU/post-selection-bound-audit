"""What is left on out.held after each kind of fault, and can the analysis be finished from it?"""
from common2 import *
real = dict(ends_window=endpoint34.window, summary=endpoint34.EP.scene_summary, proj_window=projection33.window, identity=projection33.identity,
            seed_e=endpoint34.seed)
good = json.loads((SEALED/'s06'/'F_endpoint').read_bytes().split(b'\n', 1)[0])['document']
def tenth(f):
    c = []
    def inner(*a):
        c.append(1)
        if len(c) == 10: raise MemoryError('made-up')
        return f(*a)
    return inner
def stop(*_): raise MemoryError('made-up')
def size(h): return {k: (len(v.rows), v.failure) if hasattr(v, 'rows') else type(v).__name__ for k, v in (h or {}).items()}

endpoint34.EP.scene_summary = stop
z, box, _ = run('t2_ends_compute')
endpoint34.EP.scene_summary = real['summary']
print('  held:', size(z.held))
again = endpoint34.seed(z.seed, d.n, z.held['ends'], d.draws, z.held['fit'])
print('  finished later from held: same document as the good seed:', again == good)
# the parent finishes it and hands it to keep(), first in the same folder, then compare what the joint step takes
z.endpoint = again
staged.keep(z, box, 'F_endpoint', lambda: staged.supplement_record(z, z.endpoint))
print('  keep() into the same folder: receipts', sorted(k for k in z.receipts if 'endpoint' in k), 'unrecorded', z.unrecorded, '| unfinished', staged.unfinished(z))
f = HERE / 't2_ends_compute'
back = staged.restore(json.loads(json.dumps(staged.handed(z))), lambda arm: (f / arm).read_bytes(), d.index)
print('  restore() takes:', staged.kept(z.receipts, 'F_endpoint'), '->', back.endpoint['status'])
import check_records34
print('  check_records34 on the same folder reads F_endpoint_2 first and says:', check_records34.verdict(f))

endpoint34.window = tenth(real['ends_window'])
z, box, _ = run('t2_ends_stream')
endpoint34.window = real['ends_window']
print('  held:', size(z.held))
print('  finished later from held:', endpoint34.seed(z.seed, d.n, z.held['ends'], d.draws, z.held['fit'])['failure'])

projection33.window = tenth(real['proj_window'])
z, box, _ = run('t2_paths_stream')
projection33.window = real['proj_window']
print('  held:', size(z.held))

projection33.identity = stop
z, box, _ = run('t2_paths_compute')
projection33.identity = real['identity']
print('  held:', size(z.held), '| donors of item 12a on the returned object:', any(isinstance(x, list) for x in vars(z).values()), '| product.placebo has', len(z.product.placebo), 'part (cells), draws dropped')
import inspect
print('  projection33.seed needs', inspect.signature(projection33.seed))
