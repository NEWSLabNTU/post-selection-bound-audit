import copy
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import numpy as np

root = Path(r'D:\Codex\2026-10-23\task-5\cl174_external_view_v11_and_additivity\response_codex\scratch\header_race')
root.mkdir(parents=True, exist_ok=True)
feat = root / 'features'
tab = root / 'table'
feat.mkdir(exist_ok=True)
tab.mkdir(exist_ok=True)
spec = importlib.util.spec_from_file_location('reviewed_labels', r'D:\Codex\2026-10-23\task-5\cl173_label_converter\v1_1\code\cl162\labels.py')
lb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lb)

def digest(b):
    return hashlib.sha256(b).hexdigest()
def encoded(obj):
    return json.dumps(obj, sort_keys=True).encode('utf-8')
def npbytes(a):
    b = io.BytesIO()
    np.save(b, np.ascontiguousarray(a), allow_pickle=False)
    return b.getvalue()

binding = {n: digest(n.encode()) for n in lb.BINDING_FILES}
(feat / 'MANIFEST.json').write_bytes(encoded({n: {'sha256': h} for n,h in binding.items()}))
approved = {'D': np.zeros((3,3,28)), 'Gdel': np.zeros((3,3,14)), 'JS0': np.ones((3,3,1))*100, 'switch': np.full((3,1),-1,dtype=np.int8)}
unapproved = {n: a.copy() for n,a in approved.items()}
unapproved['D'][0,0,0] = 999.0

def header(arrays):
    h = {'format': lb.FORMAT, 'synthetic': False, 'real_marker': lb.REAL_MARKER,
         'systems': list(lb.SYSTEMS), 'metrics': list(lb.METRICS), 'binding': binding,
         'arrays': {}, 'slices': []}
    for n,a in arrays.items():
        h['arrays'][n] = {'sha256': digest(npbytes(a)), 'shape': list(a.shape), 'dtype': str(a.dtype)}
    for s,system in enumerate(lb.SYSTEMS):
        h['slices'].append({'system': system, 'header_sha256': digest(('approved slice '+str(s)).encode()),
          'arrays': {n: digest(npbytes(a[s])) for n,a in arrays.items()},
          'sources': {n: {'sha256': digest((n+str(s)).encode())} for n in lb.REAL_SOURCE_KEYS}})
    return h

hb = header(approved)
ha = header(unapproved)
hp = tab / 'HEADER.json'
u = root / 'unlock.json'
u.write_bytes(encoded({'format': lb.REAL_UNLOCK_FORMAT, 'accept_real_labels': True,
    'label_header_sha256': digest(encoded(hb)), 'slice_header_sha256': [x['header_sha256'] for x in hb['slices']]}))
for n,a in unapproved.items():
    (tab / (n+'.npy')).write_bytes(npbytes(a))
hp.write_bytes(encoded(ha))
try:
    lb.open_label_table(str(tab), str(feat), real_unlock=str(u))
except lb.LabelRefused as e:
    print('Without replacement: REFUSED:', e)
else:
    raise AssertionError('Expected refusal')

original_hash = lb.sha256_file
swapped = False
def replace_before_header_hash(path):
    global swapped
    if Path(path) == hp and not swapped:
        hp.write_bytes(encoded(hb))
        swapped = True
    return original_hash(path)
lb.sha256_file = replace_before_header_hash
out = lb.open_label_table(str(tab), str(feat), real_unlock=str(u))
assert out['D'][0,0,0] == 999.0
assert digest(encoded(out['header'])) != json.loads(u.read_text())['label_header_sha256']
print('With replacement at header hash: ACCEPTED; returned D[0,0,0] =', out['D'][0,0,0], '; approved value =', approved['D'][0,0,0])
print('Returned header is not the header named by the unlock.')
lb.sha256_file = original_hash
extra = {n: np.concatenate([a, a[:1]], axis=0) for n,a in approved.items()}
extra['D'][3,0,0] = 777.0
hx = header(extra)
for n,a in extra.items():
    (tab / (n+'.npy')).write_bytes(npbytes(a))
hp.write_bytes(encoded(hx))
u.write_bytes(encoded({'format': lb.REAL_UNLOCK_FORMAT, 'accept_real_labels': True,
    'label_header_sha256': digest(encoded(hx)), 'slice_header_sha256': [x['header_sha256'] for x in hx['slices']]}))
out = lb.open_label_table(str(tab), str(feat), real_unlock=str(u))
assert out['D'].shape[0] == 4
print('Extra system axis: ACCEPTED;', len(out['header']['slices']), 'slice bindings, D shape', out['D'].shape, '; unbound D[3,0,0] =', out['D'][3,0,0])