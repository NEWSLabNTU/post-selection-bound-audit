"""check_records34: altered seed folders that should be refused. Prints exit code and names."""
from common2 import *
import shutil, check_records34 as K
from staged_r6 import wire
base = HERE / 't5'; base.mkdir()
def variant(name, src, edits):
    f = base / str(len(list(base.iterdir()))); shutil.copytree(SEALED / src, f)
    for arm, change in edits.items():
        (f / arm).write_bytes(change((f / arm).read_bytes()) if callable(change) else change)
    code, bad = K.verdict(f)
    print('%-9s %s %s' % ('ACCEPTED' if code == 0 else 'refused', name, bad))
def doc(change):
    def inner(b):
        x = json.loads(b); change(x['document']); return wire(x)
    return inner
def head(change):
    def inner(b):
        line, _, rest = b.partition(b'\n'); h = json.loads(line); change(h); return wire(h) + rest
    return inner
def arrays(change):
    def inner(b):
        h, v = K.record(b); v = {k: x.copy() for k, x in v.items()}; change(v)
        return wire(dict(h, arrays=[[k, list(x.shape)] for k, x in v.items()])) + b''.join(x.astype('<f8').tobytes() for x in v.values())
    return inner
other = lambda src, arm: (SEALED / src / arm).read_bytes()
print('--- sealed seeds of the driver whose analysis FAILED')
for s in ('paths_stream','paths_compute','paths_call','big_D','other_donor','drop_outside','donor_digest','bias_stream','bias_compute','bias_call','cert_stream','cert_call','ends_stream','ends_compute','ends_call','C_breaks','write_twice','write_once'):
    code, bad = K.verdict(SEALED / ('s06_' + s)); print('  %-9s %s %s' % ('ACCEPTED' if code == 0 else 'refused', s, bad))
print('--- a list with one value per window under another name')
fde = [float(k) for k in range(d.n)]
for arm in ('F_endpoint', 'F_projection', 'F_profile', 'C_profile'):
    variant('list per window in the document of ' + arm, 's06', {arm: doc(lambda x: x.update(end_error_mm=fde))})
variant('list per window under the registered name E_FDE in F_profile', 's06', {'F_profile': doc(lambda x: x.update(E_FDE=fde))})
variant('list per window under E_FDE inside native27 of F_product', 's06', {'F_product': head(lambda h: h['native27'].update(E_FDE=fde))})
variant('list per window in the header of F_statistics', 's06', {'F_statistics': head(lambda h: h.update(end_error_mm=fde))})
variant('list per window in the header of C_product', 's06', {'C_product': head(lambda h: h.update(end_error_mm=fde))})
variant('list per action (nested) in F_endpoint', 's06', {'F_endpoint': doc(lambda x: x.update(rows=[[1., 2., 3.]] * d.n))})
print('--- records of another seed')
for arm in ('F_projection', 'F_profile', 'C_profile', 'F_endpoint', 'F_statistics', 'C_product'):
    variant(arm + ' of seed 07 in the folder of seed 06', 's06', {arm: other('s07', arm)})
variant('F_endpoint of refused seed 08 in the folder of refused seed 07', 's07_refused', {'F_endpoint': other('s08_refused', 'F_endpoint')})
variant('F_endpoint replicates of seed 07, cells of 06', 's06', {'F_endpoint': doc(lambda x: x.update(replicates=json.loads(other('s07', 'F_endpoint'))['document']['replicates']))})
variant('F_projection replicates of seed 07', 's06', {'F_projection': doc(lambda x: x.update(replicates=json.loads(other('s07', 'F_projection'))['document']['replicates']))})
print('--- values blank or absent')
variant('F_projection: point blank', 's06', {'F_projection': doc(lambda x: x.update(point=None, intervals=None))})
variant('F_projection: replicates all null', 's06', {'F_projection': doc(lambda x: x.update(replicates=[[None] * 5] * 1000))})
variant('F_profile: cells empty', 's06', {'F_profile': doc(lambda x: x.update(cells={}))})
variant('C_profile: cells empty', 's06', {'C_profile': doc(lambda x: x.update(cells={}))})
variant('F_statistics: table blank', 's06', {'F_statistics': head(lambda h: h.update(table=None))})
variant('F_statistics: choices absent', 's06', {'F_statistics': head(lambda h: h.pop('choices'))})
variant('F_product: W1 not a number', 's06', {'F_product': arrays(lambda v: v['W1'].fill(np.nan))})
variant('F_product: item_12a absent', 's06', {'F_product': head(lambda h: h.pop('item_12a'))})
variant('F_product: errors of seed 07', 's06', {'F_product': arrays(lambda v: v.update(errors=K.record(other('s07', 'F_product'))[1]['errors']))})
variant('F_endpoint: one replicate null', 's06', {'F_endpoint': doc(lambda x: x['replicates'][0].__setitem__(0, None))})
variant('F_endpoint: W2 cells and replicates of seed 07', 's06', {'F_endpoint': doc(lambda x: (lambda y: (x['cells'].update(W2_FDE=y['cells']['W2_FDE']), [a.__setitem__(4, b[4]) for a, b in zip(x['replicates'], y['replicates'])]))(json.loads(other('s07', 'F_endpoint'))['document']))})
