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

import os
from difflib import unified_diff
SESSION='01a2747b-2e5c-7e52-aacc-9b289c34a491'
ck('session',os.environ.get('CODEX_THREAD_ID'),SESSION)
# Exact current session path only, no directory walk. If unavailable the visible calls are transcribed.
for hour in ('20','12'):
    file=Path.home()/'.codex/sessions/2026/12/14'/('rollout-2026-12-14T'+hour+'-15-59-'+SESSION+'.jsonl')
    say('session source candidate',file,'present',file.is_file())
r=rec/'check27.txt'
data=r.read_bytes()
l=data.decode('utf-8').splitlines()
ck('last',l[-1],'RESULT: PASS')
say('test lines',len(l),'comparison lines',sum(' observed ' in line and ' expected ' in line for line in l),
    'negative cases',sum(line.startswith('negative ') for line in l))
for i,v in enumerate(l,1):
    if (v.startswith(('negative ','C216 ','P10 paired','near_stationary paired','PRE06','one-record','matched S','all hand','own hand','last','result','after','original','registered','label-free','joint three','P10 R hand','near_stationary R hand','wrong','swap','RESULT:','missing reference','conditional denominator','split point','roster ','empty draw'))):
        say(i,v)
say('M int16 bytes for 5858 x 20000',5858*20000*2)
say('C216 float64 500-row array',5858*500*8)
say('3 seeds essential projected arrays (8+6+3) B',5858*3*(8+6+3)*8)
say('documents and checks before final write')
old=(home/'PLAN_PC27.md').read_text(encoding='utf8').splitlines(True)
new=(home/'PLAN_PC27_r2.md').read_text(encoding='utf8').splitlines(True)
ck('diff after commit',[i for i,(a,b) in enumerate(zip(old,new),1) if a!=b],[5,13])
ck('after header identical',old[13:]==new[13:],True)
ck('header',old[12],new[12].replace(' [C95]',''))
say(''.join(unified_diff(old,new,fromfile='PLAN_PC27.md',tofile='PLAN_PC27_r2.md')))
pairs={'PLAN_PC27_r2.md':'c114ecba2a38a8cb2af856e291ba2fe51132f3b461dda58d41b79afc1b33c347',
'CLAIMS_PLAN_PC27_r2.txt':'957e9bc490508c51ff50241f1e1d804eabc4ea9e4686a79eb97a9aae9d3de867',
'records/check27.py':'d085a9da84b23f3fbd4bbd3719a7a98a0ecd589aaf4de430a3a50d05a80383b6',
'records/revise_header27.py':'81392c587d2dd9037474517c7f0725db050241099ded0666cc4eb37862185959',
'records/header0.py':'7fe2a3408b07457be371a2a203a21de9fc47f907d606237cd5aa885f5e0574d5'}
for name,val in pairs.items():
    ck(name,sha((home/name).read_bytes()),val)
for i,name in enumerate(['PLAN_PC27.md','CLAIMS_PLAN_PC27.txt','records/docs27_PLAN_PC27.txt',
    'records/header0.py','records/header0.txt','records/revise_header27.py','records/revise_header27.txt',
    'PLAN_PC27_r2.md','CLAIMS_PLAN_PC27_r2.txt','records/docs27_PLAN_PC27_r2.txt','records/docs27.py',
    'records/check27.txt','../run1_1226_pc/records/post27step0.py','../run1_1226_pc/records/post27step0.txt'],501):
    item=(home/name).resolve()
    say('REF','C'+str(i),item.relative_to(root),sha(item.read_bytes()))
for name in ('held27.py','post27.py','records/check27.py'):
    for i,line in enumerate((home/name).read_text(encoding='utf8').splitlines(),1):
        if line.startswith(('def ','class ','    def ','    # ')):
            say('map',name,i,line.strip())
ck('after',sha(src.read_bytes()),sys.argv[1])
