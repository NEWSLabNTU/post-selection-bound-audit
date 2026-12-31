import sys,hashlib,datetime
from pathlib import Path
d=Path(__file__).resolve().parent
a=Path.cwd()/'cl_mainline_coord_resume_20261226/takeover'
def ck(k,x,y):
 print(k,repr(x),'expected',repr(y))
 if not x==y: raise ValueError(k)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
ck("own",sha(Path(__file__)),sys.argv[1])

import json
q=d/'records/control.json'
ck('control',sha(q),'8eea3681aa8c749f382936ecb9af62096f881f46e4d996173a997a71b1d26268')
idx=json.loads(q.read_bytes())
ck('model',idx['attempt'],'P12_DT_31B01')
ck('instance',idx['audit'],'P12_DT_31B_AUDIT01')
ck('files',len(idx['files']),32)
ck('roles',len(idx['roles']),25)
for tag,(f,h) in idx['files'].items():ck(tag,sha(d/'work'/f),h)
for i,(f,h) in enumerate(idx['roles']):ck('role '+str(i+1),sha(Path.cwd()/f),h)
ck('book',sha(a/'records/dt_book_31b.py'),'33f5b05bbaba93453ce206f01819470a5ec749f05cd50a963bbcb7438fb8549b')
print('local references checked only. no invocation')
