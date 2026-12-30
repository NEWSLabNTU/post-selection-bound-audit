from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent.parent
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

import os,datetime,ast,json
doc=pair(A/'RESUME_WOMD_THREE_ORIGINAL_28G_r2.md','fec0de2f079b415c2fc307a1f44f5ff7cf5676330499eaa21a62ca2504c890c0','d14a004b466cdcbe9a7e1cb59a093113720730a408457ade4addb910ae68766c')
prev=pair(A/'RUN_WOMD_THREE_ORIGINAL_28G_r3.md','9356a023383a3d2b392ca0d15c7e33335fb79ef1be700d4b80e016d02f24a94c','8ec235829a69233cd5dcb844dec01ee3397200b55b3b017622fa096e3cefc8e4')
pair(A/'DEFAULT_PERMISSION_W28G_01.md','024996ca118b17039dec51bc6855ffb7982081a48c795ba84985557a7cee00db','79df2a0dac8de16b1a5e505a249b2399dcf480a3b03d14157b021bc376616fc7')
ck('owner order',doc[16],'python -IB -X utf8 cl1329_keyan11/four_tables_28g/receive_g_resume.py W28G-01 REQUEST_SHA')
ck('unchanged eight', [x for x in doc if ' | exec | ' in x and not x.startswith('C951 ')],[x for x in prev if ' | exec | ' in x and not x.startswith('C892 ')])
items={}
for s in doc:
    if ' | exec | ' in s:
        k,_,p,h=s.split(' | ')
        items[k]=(p,h)
ck('bindings',list(items),'C759 C795 C853 C854 C855 C863 C888 C889 C951'.split())
for k,(p,h) in items.items():
    ck(k+' local',p.startswith('T5\\'),True)
    read(T/p[3:],h)
job=(D/'request28g_wf.sh').read_bytes().split(b"<<'END_28G_PY'\n",1)[1].split(b'\nEND_28G_PY\n',1)[0]+b'\n'
ck('job SHA',hashlib.sha256(job).hexdigest(),'72f342384d57c0642ae959fd54efe2932ab729d48c162eaa5e67043c938ca2cc')
mods=ast.literal_eval(ast.parse(job).body[0].value)
ck('six parts',len(mods),6)
for (name,b,h),k in zip(mods,'C759 C795 C853 C854 C855 C888'.split()):
    ck(name+' embedded',b==(T/items[k][0][3:]).read_bytes() and h==items[k][1],True)

ck('old claim retained',os.path.lexists(R/'claimed_g.json'),True)
for n in ['admin_g.json','claimed_g_resume.json','admin_g_resume.json','resume01_call.json']:ck(n+' occupied',os.path.lexists(R/n),False)
prior=read(R/'net_zero_g.txt','e3962d932faac0e367410c016b90adba108c81de44485d989b0b9ae919479797')
ck('old transport',any('Connection timed out' in x for x in prior),True)
ck('last transport',read(R/'net_both_vpn_after.txt','c22251a690d6fa4275f504babeea9d32d8c8aa20aa02dae23382d2aebe351ccb')[-3],'RESULT: PASS')
ck('old process returned',json.loads((R/'ordinary_once_g.json').read_bytes())['final']['exit_code'],1)
print('scope follows actual named order, no other probe or command')
tz=datetime.timezone(datetime.timedelta(hours=8))
now=datetime.datetime.now(tz)
start=datetime.datetime(2026,12,28,15,53,tzinfo=tz)
end=start+datetime.timedelta(minutes=60)
print('Taipei observed',now.isoformat(),'expected',start.isoformat(),'to',end.isoformat())
ck('intake window',start<=now<end,True)
print('RESULT: PASS')
