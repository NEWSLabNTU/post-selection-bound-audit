import json, re, hashlib
from pathlib import Path
T5 = Path('D:/Codex/2026-10-23/task-5')
M = T5/'cl829_mtr_formal_training_entry/exec/cl1330_mt'
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
t = (M/'scratch_1224/cand/try/DELIVERY_try2.md').read_text('utf-8')
for l in t.split('```claims')[1].split('```')[0].strip().splitlines():
    f = [x.strip() for x in l.split(' | ')]
    if len(f) < 3: continue
    if f[1] == 'sha':
        p = T5/f[2][3:].replace('\\','/')
        print(f[0], 'sha', sha(p) == f[3])
    elif f[1] == 'line':
        p = T5/f[2][3:].replace('\\','/')
        L = p.read_text('utf-8').split('\n')
        want = re.search(r'contains "(.*)"$', l.replace('\\|','|')).group(1)
        print(f[0], 'line', want in L[int(f[3])-1])
def code(d):
    return {p.relative_to(d).as_posix(): sha(p) for p in Path(d).rglob('*') if p.is_file() and '__pycache__' not in p.parts}
new, old = code(M/'first_read_two_kept/code'), code(M/'first_read_s_donor/code')
print(len(new), len(old), 'added', sorted(set(new)-set(old)), 'gone', sorted(set(old)-set(new)))
ch = sorted(k for k in set(new)&set(old) if new[k]!=old[k]); print('changed', ch, 'same', len(set(new)&set(old))-len(ch))
for k in ch+['kept43.py']: print(k, old.get(k,'')[:16], new[k], new[k] in t, old.get(k,'none')[:16] in t)
P = M/'first_read_two_kept/PROGRAMS_MTR_WOMD_20261225_r2.json'; print('list', sha(P), type(json.loads(P.read_text())).__name__)
x = json.loads(P.read_text()); x = x.get('code', x) if isinstance(x, dict) else x
if isinstance(x, dict): print('list equals folder', {k:(v if isinstance(v,str) else v['sha256']) for k,v in x.items()} == new, len(x))
a = json.loads((M/'first_read_two_kept/RELEASE_CANDIDATE_MTR_WOMD_20261225_r2.json').read_text('utf-8'))
b = json.loads((M/'first_read_s_donor/RELEASE_CANDIDATE_MTR_WOMD_20261225.json').read_text('utf-8'))
def flat(x, at=''):
    if isinstance(x, dict):
        for k, v in x.items(): yield from flat(v, at+'/'+k)
    elif isinstance(x, list):
        for i, v in enumerate(x): yield from flat(v, at+'/%d'%i)
    else: yield at, x
A, B = dict(flat(a)), dict(flat(b))
print('candidates', len(A), len(B)); 
for k in sorted(set(A)|set(B)):
    if A.get(k)!=B.get(k): print(k, str(B.get(k))[:20], '->', str(A.get(k))[:20])
print([k for k,v in A.items() if v=='TO_BE_FILLED'], a['code_root'], a.get('status'), a.get('mode'))
print(sha(M/'first_read_s_donor/DELIVERY_S_DONOR_AND_STOPS_MTR_WOMD_20261225.md'))
