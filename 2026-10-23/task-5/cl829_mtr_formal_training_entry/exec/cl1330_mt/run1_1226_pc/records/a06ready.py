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

import os,ast,datetime
say('Operator 01a2747b-2e5c-7e52-aacc-9b289c34a491; 241 returned by 01a278fd-4f4d-72d1-9018-7cd1f5bd5826; no new conflict or withdrawal in this session.')
say('time',datetime.datetime.now().astimezone().isoformat())
f=root/'cl_mainline_coord_resume_20261226/takeover/DISPATCH_MTR_WOMD_AFTER06_20261226.md'
c=f.with_name('CLAIMS_'+f.stem+'.txt')
ck('claims',sha(c.read_bytes()),'687bd470af65b1a5e9dd049fde1ac444151ca2f6daa6e341c87fb4828fa517a9')
ck('dispatch',sha(f.read_bytes()),'106d0ae25416dd3a3ce7a769106cc55a855f3882c206e983d05ace30594112ff')
ck('step0+bindings',sha((rec/'a06bind.txt').read_bytes()),'3f56df8f2d3ad4e5a24090d5708e6a832ebf747b8a0537c5577461d88aea381a')
selected=['C03','C04','C12','C16','C59','C67','C69','C92']+['C'+str(n) for n in range(110,116)]
refs={}
for row in f.read_text('utf8').splitlines():
    a=row.split(' | ')
    if a[0] in selected:
        p=root/a[2][3:]
        ck(a[0]+' '+p.name,sha(p.read_bytes()),a[3])
        refs[a[0]]=p
ck('readiness refs',sorted(refs),sorted(selected))
ck('local FIRST_READ_PACE','FIRST_READ_PACE' in os.environ,False)
for k,tag in [('C03','0003'),('C69','once')]+[('C'+str(k),'0001') for k in range(110,116)]:
    p=refs[k]
    ck('unused '+p.name+' '+tag,os.path.lexists(rec/('wire_'+p.name+'_'+tag+'.txt')),False)
x=refs['C12'].parent/'ssh_log'
a=[v.name for v in x.iterdir() if v.is_dir()]
n=len(a)+1
say('number inventory only',len(a),'next number if no further assignments',n)
ck('next number free',any(s.startswith('%04d_'%n) for s in a),False)
ck('after',sha(src.read_bytes()),sys.argv[1])
