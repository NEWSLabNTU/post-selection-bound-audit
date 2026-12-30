from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)

import os,datetime,ast
doc=read(A/'RUN_WOMD_THREE_ORIGINAL_28G_r3.md','9356a023383a3d2b392ca0d15c7e33335fb79ef1be700d4b80e016d02f24a94c')
items={}
for s in doc:
    if ' | exec | ' in s:
        k,_,p,h=s.split(' | ')
        items[k]=(p,h)
ck('bindings',list(items),'C759 C795 C853 C854 C855 C863 C888 C889 C892'.split())
for k,(p,h) in items.items():
    ck(k+' local',p.startswith('T5\\'),True)
    read(T/p[3:],h)
job=(D/'request28g_wf.sh').read_bytes().split(b"<<'END_28G_PY'\n",1)[1].split(b'\nEND_28G_PY\n',1)[0]+b'\n'
ck('job SHA',hashlib.sha256(job).hexdigest(),'72f342384d57c0642ae959fd54efe2932ab729d48c162eaa5e67043c938ca2cc')
mods=ast.literal_eval(ast.parse(job).body[0].value)
ck('six parts',len(mods),6)
for (name,b,h),k in zip(mods,'C759 C795 C853 C854 C855 C888'.split()):
    ck(name+' embedded',b==(T/items[k][0][3:]).read_bytes() and h==items[k][1],True)
for n in ['claimed_g.json','admin_g.json']:ck(n+' occupied',os.path.lexists(R/n),False)
tz=datetime.timezone(datetime.timedelta(hours=8))
now=datetime.datetime.now(tz)
start=datetime.datetime(2026,12,28,15,32,tzinfo=tz)
end=start+datetime.timedelta(minutes=60)
print('Taipei observed',now.isoformat(),'expected',start.isoformat(),'to',end.isoformat())
ck('intake window',start<=now<end,True)
print('RESULT: PASS')
