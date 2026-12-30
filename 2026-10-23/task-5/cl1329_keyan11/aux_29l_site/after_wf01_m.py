from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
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
ref={
 "3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "3950": [
  "cl_mainline_coord_resume_20261226/takeover/EXECUTE_WF_AUX_29M.md",
  "9bc3b27d939df26a95d64a39c25e6908883661812c43549dbd9dfa40ebf9576e"
 ],
 "3951": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_EXECUTE_WF_AUX_29M.txt",
  "09f54f17445d4e225a55cc84a10d62f9af869a0914a5ec8e22d3b39071dffd9e"
 ],
 "3963": [
  "cl1329_keyan11/aux_29l_site/records/before_wf01_m.txt",
  "db63ea8b7d3da474b30da02fa5265ae80a335d8af67271f2101be4e6d27620dd"
 ],
 "3965": [
  "cl1329_keyan11/aux_29l_site/records/number_wf01_m.txt",
  "19b5d1cf39d04c348a5a0b6477d43b220b20a4612965d27653a1fda6ca880f29"
 ],
 "3966": [
  "cl1329_keyan11/aux_29l_site/records/console_wf01_m.txt",
  "ae4416a99fb707be4647a072840b3bd4e28b70a17c90a87bbdbfbd3d74f33c61"
 ],
 "5633": [
  "cl1328_wf_origin/aux_29l_envelope/request_wf01.sh",
  "0954f63a71109606cac19098c8b3f9c20b3fc0281039da54946d1c5c737f6542"
 ],
 "5634": [
  "cl1328_wf_origin/aux_29l_envelope/receive_wf01.py",
  "0b50904791d66ce759b35b7c12ab544ca7e9540582e1168fab328678636e99f8"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import datetime,json,stat
def h(b):return hashlib.sha256(b).hexdigest()
def content(p):
    st=p.lstat()
    ck('file '+p.name,(stat.S_ISREG(st.st_mode),st.st_nlink,p.resolve()==p),(True,1,True))
    b=p.read_bytes()
    print('range',p.name,('1-'+str(len(b.splitlines()))) if b else 'empty','bytes',len(b))
    return b
def record(p):
    b=content(p)
    print('administrative',p.name,h(b))
    return json.loads(b)
pair(T/ref['3950'][0],ref['3950'][1],ref['3951'][1])
for i in (3895,5633,5634,3966):raw(i)
n=12815
ck('predicted and accepted',('NEXT_NUMBER '+str(n) in raw(3963),'ACCEPTED_NUMBER '+str(n) in raw(3965)),(True,True))
order='AUX29L-WF01'
host='10.4.42.241'
E=(T/ref['5634'][0]).parent/'records'
pin=ref['5633'][1]
request=(T/ref['5633'][0]).read_bytes()
out=(T/ref['3895'][0]).parent/'ssh_log'/('%04d_%s'%(n,host))
ck('local number directory',out.is_dir() and out.resolve()==out,True)
claim=record(E/'claimed_wf01.json')
ck('one receiver premark',claim,dict(order=order,sha=pin))
admin=record(E/'admin_wf01.json')
meta=json.loads(content(out/'meta.json'))
req=content(out/'request.txt')
so=content(out/'stdout.txt')
se=content(out/'stderr.txt')
ck('request original or local text newline',req in (request,request.replace(b'\n',b'\r\n')),True)
ck('administrative stdout',so==b'AUX29L-WF01 STORED\n',True)
ck('stderr length',len(se),0)
ck('n host exit',(meta['n'],meta['host'],meta['rc']),(n,host,0))
ck('three hashes',(meta['request_sha256'],meta['stdout_sha256'],meta['stderr_sha256'])==(pin,h(so),h(se)),True)
ck('meta schema',set(meta)==set('n host start end rc request_sha256 stdout_sha256 stderr_sha256'.split()),True)
a,z=[datetime.datetime.fromisoformat(meta[k]) for k in ('start','end')]
tz=datetime.timezone(datetime.timedelta(hours=8))
print('observed start',a.isoformat(),'end',z.isoformat(),'expected ordered and in Taipei start window')
ck('time window',datetime.datetime(2026,12,29,12,37,tzinfo=tz)<=a<datetime.datetime(2026,12,29,13,12,tzinfo=tz),True)
ck('time ordered',z>=a,True)
print('elapsed logged seconds',int((z-a).total_seconds()))
ck('receipt',admin==dict(order=order,n=n,start=meta['start'],end=meta['end'],host=host,rc=0,request=pin,state='STORED'),True)
cap=record(R/'console_wf01_m.txt')
ck('command',cap['cmd'],'python -IB -X utf8 cl1328_wf_origin/aux_29l_envelope/receive_wf01.py AUX29L-WF01 0954f63a71109606cac19098c8b3f9c20b3fc0281039da54946d1c5c737f6542')
ck('receiver exit',cap['exit'],0)
ck('receiver console',cap['output'].replace('\r\n','\n'),order+' STORED '+str(n)+' '+meta['end']+'\n')
print('readback Taipei',datetime.datetime.now(tz).isoformat())
print('RESULT: PASS')
