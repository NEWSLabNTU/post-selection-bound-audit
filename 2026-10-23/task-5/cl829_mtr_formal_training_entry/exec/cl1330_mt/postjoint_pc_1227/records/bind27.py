from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
rec.mkdir(exist_ok=True)
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])

order='RECEIPT_JOINT_AND_POSTJOINT_PC_20261227'
doc=root/'cl_mainline_coord_resume_20261226/takeover'/(order+'.md')
claims=doc.with_name('CLAIMS_'+order+'.txt')
d='fe3b7816571baf38fc2182ac7e97d0f029c31c419bb4d96e44c9f07f94466f67'
cl='17c0b6781a864465edfe36cfa929b9ae9dfc764bba7737fac06d02d171279287'
ck('adjacent',claims.is_file(),True)
cb=claims.read_bytes()
ck(claims,sha(cb),cl)
lines=cb.decode('utf-8-sig').splitlines()
ck('last',lines[-1],'RESULT: PASS')
ck('filled',[l for l in lines if l.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+d])
bb=doc.read_bytes()
ck(doc,sha(bb),d)
cit={k:(p,h) for k,p,h in re.findall(r'(?m)^(C\d+) \| sha \| T5\\([^|\r\n]+?) \| ([a-f0-9]{64})\s*$',bb.decode('utf-8-sig'))}
keys='C01 C11 C14 C15 C16 C17 C18 C19 C28 C31 C69 C74 C116 C130 C201 C206 C216 C225 C315 C319 C325 C326 C329 C331 C332 C335 C336 C337 C340 C342'.split()
for k in keys:
    p,h=cit[k]
    ck(k+' '+p,sha((root/p).read_bytes()),h)
    say('REF',k,p,h)
code=mt/'first_read_two_kept/code'
files=('mtr_parent29 fields31 paper29 ledger41 projection39 endpoint40 profile39 decision42 kept43 fit29/features fit29/cache_build fit29/main fit29/three_r3 fit29/common fit29/joint fit29/analysis_core fit29/cl243_core fit29/independent fit29/items18_k31 fit29/native fit29/statistics_core fit29/executed29 fit29/cl259_core fit29/cl240_core projection_sign/womdr/common projection_sign/womdr/projection_sign_joint projection_sign/womdr/projection_sign').split()
for i,stem in enumerate(files,400):
    p=code/(stem+'.py')
    v=p.read_bytes()
    ck('local source '+stem,len(v)>0,True)
    say('REF','C'+str(i),p.relative_to(root),sha(v))
for name,h in [('commit_gate','784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb'),
               ('review_rules','1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505'),
               ('gate_all','9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6')]:
    p=root/'cl958_reviewer_tools_v6/r3'/(name+'.py')
    ck(p,sha(p.read_bytes()),h)
import numpy as np
say('Interpreter',sys.version,'NumPy',np.__version__)
say('Not examined: research data, live files or holdings, historical outputs, transport logs, release file or gate replays.')
ck('after',sha(src.read_bytes()),sys.argv[1])
