from pathlib import Path
from hashlib import sha256
import collections, re, itertools
d=Path(r'cl1329_keyan11\b2_1226')
log=d/'look_item4b_02_done.txt'
program=d/'b2_item4b_01.py'
old=log.read_bytes()
print('stored read-back observed and cited',sha256(old).hexdigest(),'ae4b29480ec46af141fa3a8c0179d3d61c23d87440cb7292b2d8a93fbf63f42b')
assert sha256(old).hexdigest()=='ae4b29480ec46af141fa3a8c0179d3d61c23d87440cb7292b2d8a93fbf63f42b'
lines=old.decode("utf-8-sig").splitlines()
for i,r in enumerate(lines,1):
    if r.startswith("PROGRAM "):print('program fingerprint in run',i,sha256(program.read_bytes()).hexdigest() in r,'expect same local program')
    if r.startswith("LOADED_PROGRAMS "): print('key reader in run',i,'e441bec0d7a96128c22b547147cb01e51491ba190ac3eb5081b2a6ecaf29d5e0' in r,'expect same key reader')
    if r.startswith("OPEN_FORMAL_V1 "):print(i,'menu identity filenames',r.count('/ACTION_IDENTITIES.jsonl'),'expect three')
    if r.startswith("OPEN_CHECK "):print(i,r,'expect no protected-path hits')
models=('AutoBot','NDPNet','Wayformer')
B=('E','B','H','nR','extra','sact')
E=('rm1','rm3','rm7','rm15','r1m','r1f')
H=('H','W4','W2','W1')
def designated(s):
    w=s.split()
    if len(w)<4 or w[1] not in models: return
    mode,m,sup=w[:3]
    if mode not in ('I4_Q','I4_RAND','I4_ABSPLIT','I4_TERCILE'):return
    labels=[token.partition('=')[0] for token in w[3:]]
    k={'I4_Q':'B','I4_RAND':'E','I4_ABSPLIT':'Hsplit','I4_TERCILE':'Hter'}[mode]
    for col in {'B':B,'E':E,'Hsplit':H,'Hter':H}[k]:
        if col in labels:
            return (k,m,sup,col)
got=collections.defaultdict(list)
for i,r in enumerate(lines,1):
    key=designated(r)
    if key is not None:got[key].append(i)
for k,ms,sub,cols in [('B',models,('all','own'),B),('E',models,('all','own'),E),('Hsplit',('AutoBot',),('common','other'),H),('Hter',models,('0','1','2'),H)]:
    rows=[(key,got.get(key,[])) for key in itertools.product([k],ms,sub,cols)]
    print(k,'expected distinct rows',len(rows),'observed once',sum(len(v)==1 for _,v in rows),'missing or duplicate identifiers',[key for key,v in rows if len(v)!=1])
    for m in ms:print('source line numbers only',k,m,' '.join(str(i) for key,v in rows if key[1]==m for i in v))
print('selected original lines',sum(map(len,got.values())),'expected printed B/E/H only (exclude auxiliary r1fl and tercile sact)')
print('Scope = record indices, no new values. No site inputs and no comparison against any new run.')