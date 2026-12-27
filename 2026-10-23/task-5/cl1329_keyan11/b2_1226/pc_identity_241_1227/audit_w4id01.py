from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.relative_to(T)),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)

from datetime import datetime
import json
log=T/'cl131_post_seed2_tools/phase_b/ssh_log/12750_10.4.42.241'
def blob(p):
    b=p.read_bytes()
    print('raw',p.relative_to(T),hashlib.sha256(b).hexdigest(),'lines',len(b.splitlines()))
    return b
h=lambda b:hashlib.sha256(b).hexdigest()
wrapper=blob(T/'cl131_post_seed2_tools/phase_b/ssh_log.py')
ck('wrapper post',h(wrapper),'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
req=blob(D/'request_w4id01.sh')
ck('request post',h(req),'23bd27d3c2e0020f1d3aea6e822c2b60ebc4b26c858ed7a2e59fed258b47d39e')
meta=json.loads(blob(log/'meta.json'))
disk=blob(log/'request.txt')
stdout=blob(log/'stdout.txt')
stderr=blob(log/'stderr.txt')
ck('n',meta['n'],12750)
ck('host',meta['host'],'10.4.42.241')
ck('receipt real rc type',type(meta['rc']) is int,True)
ck('receipt real rc',meta['rc'],0)
ck('start',meta['start'],'2026-12-27T21:52:20+08:00')
ck('end',meta['end'],'2026-12-27T21:52:37+08:00')
ck('chronology',datetime.fromisoformat(meta['end'])>=datetime.fromisoformat(meta['start']),True)
ck('request field',meta['request_sha256'],h(req))
ck('request audit text in original or Windows newline representation',disk in (req,req.replace(b'\n',b'\r\n')),True)
ck('request with LF',h(disk.replace(b'\r\n',b'\n')),h(req))
print('disk representation','original' if disk==req else 'CRLF')
for name,data in [('stdout',stdout),('stderr',stderr)]:
    ck(name+' field',h(data),meta[name+'_sha256'])
ck('stderr bytes',len(stderr),0)
lines=stdout.decode('ascii').splitlines()
ck('stdout lines',len(lines),10)
ck('LF only and closed',stdout==('\n'.join(lines)+'\n').encode('ascii'),True)
order='W4ID241_1227_01'
for j,tag in enumerate(['A1','A2','A3','A4','A5','AC','N1','N2','N3']):
    s=lines[j]
    expected=[order+' '+tag+' '+state for state in ['MATCH','MISSING']]
    print('row',j+1,tag,'observed',s.split(' ')[-1],'expected position, exact order tag and one of MATCH or MISSING')
    if s not in expected: raise SystemExit(1)
ck('closing',lines[-1],order+' END')
print('Accepted administrative frame only. No inference of per-seed runtime beyond original credentials.')
