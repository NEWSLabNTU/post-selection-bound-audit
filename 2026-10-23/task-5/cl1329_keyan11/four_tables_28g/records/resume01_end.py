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

import json,datetime,os,stat
req='ed624d5a3ee9d2f41eeb8ca81381bb455e0c2779811f2c5d72648e955a71f13f'
read(D/'receive_g_resume.py','4b87472ca75ec011312514c447cc05a7270909b10f9f9574d8b8d590a6443d01')
read(D/'request28g_wf.sh',req)
read(T/'cl131_post_seed2_tools/phase_b/ssh_log.py','a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
a=json.loads((R/'resume01_call.json').read_bytes())
ck('exact invocation',a['cmd'],'python -IB -X utf8 cl1329_keyan11/four_tables_28g/receive_g_resume.py W28G-01 '+req)
events=[a['initial']]+a['waits']
ck('one local session',all(x.get('session_id')==a['initial']['session_id'] for x in events[:-1]),True)
ck('terminal session',events[-1].get('session_id'),None)
ck('process exit',events[-1]['exit_code'],0)
r=''.join(x['output'] for x in events)
ck('one line',len(r.splitlines()),1)
value=json.loads(r)
ck('outer administrative fields',sorted(value),sorted('order n host request start end rc overall additional'.split()))
ck('fresh audit id',type(value['n']) is int and value['n']>12761,True)
ck('order host rc request and readback',[value[k] for k in ('order','host','rc','request','overall')],['W28G-01','10.4.42.241',0,req,'IN_DOMAIN_READBACK'])
ck('additional',value['additional'] in {'STORED','MISSING'},True)
s,e=[datetime.datetime.fromisoformat(value[k]) for k in ('start','end')]
tz=datetime.timezone(datetime.timedelta(hours=8))
start=datetime.datetime(2026,12,28,15,53,tzinfo=tz)
ck('window',start<=s<start+datetime.timedelta(minutes=60) and s<=e<=datetime.datetime.now(tz),True)
for n,record in [('claimed_g_resume.json',dict(order='W28G-01',sha=req)),('admin_g_resume.json',value)]:
    p=R/n
    m=p.lstat()
    ck('regular single link '+n,stat.S_ISREG(m.st_mode) and m.st_nlink==1 and not p.is_symlink(),True)
    b=p.read_bytes()
    ck('exact local receipt '+n,b,json.dumps(record,sort_keys=True,separators=(',',':')).encode()+b'\n')
    print(n,'sha256',hashlib.sha256(b).hexdigest())
print('Authenticated by receive_g_resume.py accept()/write_new(), no further SSH or log opening.')
print('audit',value['n'],s.isoformat(),e.isoformat(),'additional',value['additional'])
print('RESULT: PASS')
