from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent.parent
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
 "3772": [
  "cl_mainline_coord_resume_20261226/takeover/EXECUTE_NDP_A25_A27_29L_r5.md",
  "3135757a1a085c55cac9e0648fe4323d72f668ca224db0af8980ee9cf70d7a51"
 ],
 "3773": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_EXECUTE_NDP_A25_A27_29L_r5.txt",
  "1677e628243dc046f7d04c97f75def9542f4e61f28f250e40a4ee6500fc7cbb6"
 ],
 "3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "5413": [
  "cl1329_keyan11/aux_29l_site/request_nd_v2.sh",
  "5b86eeabe19f6351034086ee6e213b78485c9d42d2dadefd8bd780d35750bee5"
 ],
 "5414": [
  "cl1329_keyan11/aux_29l_site/receive_nd_v2.py",
  "e8cde34c0a8de18dcbd673e94df9c2d25dc57bb8e2b52e60dc5a3f6576bcab66"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import json,datetime,re,os,stat
def get(p):
    a=p.lstat()
    ck('one regular '+p.name,stat.S_ISREG(a.st_mode) and a.st_nlink==1 and not p.is_symlink(),True)
    z=p.read_bytes()
    print('range',p.name,'1-'+str(len(z.splitlines())) if z else 'empty','bytes',len(z))
    return z
def h(b):return hashlib.sha256(b).hexdigest()
def parse(p):return json.loads(get(p))
pair(T/ref['3772'][0],ref['3772'][1],ref['3773'][1])
for i in (5413,5414,3895):raw(i)
order='AUX29L-ND01'
host='10.4.42.241'
n=12808
path=T/ref['5413'][0]
pin=ref['5413'][1]
out=(T/ref['3895'][0]).parent/'ssh_log'/('%04d_%s'%(n,host))
ck('bound number folder',out.is_dir() and out.resolve()==out,True)
claim=parse(R/'claimed_nd_site.json')
ck('claim',claim==dict(order=order,sha=pin),True)
admin=parse(R/'admin_nd_site.json')
meta=parse(out/'meta.json')
req=get(out/'request.txt')
so=get(out/'stdout.txt')
se=get(out/'stderr.txt')
ck('request bytes',req in (path.read_bytes(),path.read_bytes().replace(b'\n',b'\r\n')),True)
ck('fixed status',so==b'AUX29L-ND01 STORED\n',True)
ck('stderr empty',len(se),0)
ck('n host rc',(meta['n'],meta['host'],meta['rc']),(n,host,0))
ck('three hashes',(meta['request_sha256'],meta['stdout_sha256'],meta['stderr_sha256'])==(pin,h(so),h(se)),True)
ck('metadata schema',set(meta)==set('n host start end rc request_sha256 stdout_sha256 stderr_sha256'.split()),True)
a,z=[datetime.datetime.fromisoformat(meta[w]) for w in ('start','end')]
tz=datetime.timezone(datetime.timedelta(hours=8))
print('observed start',a.isoformat(),'end',z.isoformat(),'expected ordered and in Taipei start window')
ck('start window',datetime.datetime(2026,12,29,12,19,tzinfo=tz)<=a<datetime.datetime(2026,12,29,12,42,tzinfo=tz),True)
ck('end',z>=a,True)
print('elapsed logged seconds',int((z-a).total_seconds()))
ck('independent local receipt',admin==dict(order=order,n=n,start=meta['start'],end=meta['end'],host=host,rc=0,request=pin,state='STORED'),True)
captured=parse(R/'console_nd01.txt')
ck('invocation',captured['cmd'],'python -IB -X utf8 cl1329_keyan11/aux_29l_site/receive_nd_v2.py AUX29L-ND01 5b86eeabe19f6351034086ee6e213b78485c9d42d2dadefd8bd780d35750bee5')
ck('receiver exit',captured['exit'],0)
ck('receiver line',captured['output'].replace('\r\n','\n'),order+' STORED '+str(n)+' '+meta['end']+'\n')
for p in (R/'claimed_nd_site.json',R/'admin_nd_site.json',R/'console_nd01.txt',out/'meta.json',out/'request.txt',out/'stdout.txt',out/'stderr.txt'):
    print('administrative',p.name,h(p.read_bytes()))
print('readback Taipei',datetime.datetime.now(tz).isoformat())
print('RESULT: PASS')
