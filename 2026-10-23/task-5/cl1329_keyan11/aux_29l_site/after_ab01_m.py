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
 "3924": [
  "cl_mainline_coord_resume_20261226/takeover/EXECUTE_AB_AUX_29M_r3.md",
  "690404ba7e54af3d63ca1e6a7b62c07944dab4c2e4e0fe87f59c344fed741232"
 ],
 "3925": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_EXECUTE_AB_AUX_29M_r3.txt",
  "16f27ffedaa39e6a0bf7b3f9127f2b6e333bffb995944c36171272f22a06b713"
 ],
 "3929": [
  "cl1329_keyan11/aux_29l_site/records/before_ab01_m.txt",
  "3e38a82c24cebd2db4acc62d46776525953746201a33c79d63921d8d7e9e9ef2"
 ],
 "3931": [
  "cl1329_keyan11/aux_29l_site/records/number_ab01_m.txt",
  "506936e2bcc165154f43de58e81cac358c766e01cfd8eb6123292167e9b65df5"
 ],
 "3932": [
  "cl1329_keyan11/aux_29l_site/records/console_ab01_m.txt",
  "42cc05737a88a8c0a4b00e87d6d3e7a36a5b4ab49944de8191a0879b4da9391a"
 ],
 "5603": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/request_ab_once.sh",
  "00015020b3acb09f0a1227e2a737bbbc389ae704594c07c067e6709e6eb6727d"
 ],
 "5604": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/receive_ab_once.py",
  "cdcaa64e11fee14a03a446af2f2ab6243496a230e1b67bdf61cf1be0e55791e0"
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
pair(T/ref['3924'][0],ref['3924'][1],ref['3925'][1])
for i in (3895,5603,5604,3932):raw(i)
n=12814
ck('predicted and accepted',('NEXT_NUMBER '+str(n) in raw(3929),'ACCEPTED_NUMBER '+str(n) in raw(3931)),(True,True))
order='AUX29L-AB01'
host='10.4.42.241'
E=(T/ref['5604'][0]).parent/'records'
pin=ref['5603'][1]
request=(T/ref['5603'][0]).read_bytes()
out=(T/ref['3895'][0]).parent/'ssh_log'/('%04d_%s'%(n,host))
ck('local number directory',out.is_dir() and out.resolve()==out,True)
claim=record(E/'claimed_ab_site.json')
ck('one receiver premark',claim,dict(order=order,sha=pin))
admin=record(E/'admin_ab_site.json')
meta=json.loads(content(out/'meta.json'))
req=content(out/'request.txt')
so=content(out/'stdout.txt')
se=content(out/'stderr.txt')
ck('request original or local text newline',req in (request,request.replace(b'\n',b'\r\n')),True)
ck('administrative stdout',so==b'AUX29L-AB01 STORED\n',True)
ck('stderr length',len(se),0)
ck('n host exit',(meta['n'],meta['host'],meta['rc']),(n,host,0))
ck('three hashes',(meta['request_sha256'],meta['stdout_sha256'],meta['stderr_sha256'])==(pin,h(so),h(se)),True)
ck('meta schema',set(meta)==set('n host start end rc request_sha256 stdout_sha256 stderr_sha256'.split()),True)
a,z=[datetime.datetime.fromisoformat(meta[k]) for k in ('start','end')]
tz=datetime.timezone(datetime.timedelta(hours=8))
print('observed start',a.isoformat(),'end',z.isoformat(),'expected ordered and in Taipei start window')
ck('time window',datetime.datetime(2026,12,29,12,36,tzinfo=tz)<=a<datetime.datetime(2026,12,29,13,5,tzinfo=tz),True)
ck('time ordered',z>=a,True)
print('elapsed logged seconds',int((z-a).total_seconds()))
ck('receipt',admin==dict(order=order,n=n,start=meta['start'],end=meta['end'],host=host,rc=0,request=pin,state='STORED'),True)
cap=record(R/'console_ab01_m.txt')
ck('command',cap['cmd'],'python -IB -X utf8 cl436_womd_reader_implementation/s12/records/aux_29l_envelope/receive_ab_once.py AUX29L-AB01 00015020b3acb09f0a1227e2a737bbbc389ae704594c07c067e6709e6eb6727d')
ck('receiver exit',cap['exit'],0)
ck('receiver console',cap['output'].replace('\r\n','\n'),order+' STORED\n')
print('readback Taipei',datetime.datetime.now(tz).isoformat())
print('RESULT: PASS')
