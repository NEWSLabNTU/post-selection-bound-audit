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

import json,datetime
d=pair(A/'W28G_NET01_AND_LOCAL_RECOVERY.md','a8d5eaf2718857820e1c990ec2f4551cba847ea2e930c85b1fa7d24101352492','f26bb7174b3ced81d9bde9a8e155823be97d4d1b3f458b560421dd14faabefc8')
for i,line in enumerate(d,1):
    if line.startswith('```claims'):break
    print(i,line)
for f,h in [["cl131_post_seed2_tools/phase_b/ssh_log/12758_10.4.42.241/meta.json","370a907cf84e21b12ac8c57f5225f08daa6ca2a29c5ba6b439c660c35b9dea27"],["cl131_post_seed2_tools/phase_b/ssh_log/12758_10.4.42.241/request.txt","6f62a00953064ffa9feb3e610a2752019f66b2640620b4182f60009265073922"],["cl131_post_seed2_tools/phase_b/ssh_log/12758_10.4.42.241/stdout.txt","e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"],["cl131_post_seed2_tools/phase_b/ssh_log/12758_10.4.42.241/stderr.txt","bb0345f43f523ffc668f9895a4a7b01889896089719131337b4828be10c7a9f8"],["cl_mainline_coord_resume_20261226/takeover/check_w28g01_transport.py","71cc90301d7bd2d12945aa1f54995fd754e4d0e868a11fb2337e35bc59e1dda2"],["cl_mainline_coord_resume_20261226/takeover/records/check_w28g01_transport.txt","5295366c62413ae9873630cc11f47a80cdffd270be9b0bfe903f08a8b3ad5881"],["cl131_post_seed2_tools/phase_b/ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"]]:read(T/f,h)
base=T/'cl131_post_seed2_tools/phase_b/ssh_log/12758_10.4.42.241/'
m=json.loads((base/'meta.json').read_bytes())
req=(D/'request28g_wf.sh').read_bytes()
ck('order digest',hashlib.sha256(req).hexdigest(),'ed624d5a3ee9d2f41eeb8ca81381bb455e0c2779811f2c5d72648e955a71f13f')
ck('ID host rc',[m['n'],m['host'],m['rc']],[12758,'10.4.42.241',255])
ck('meta request',m['request_sha256'],hashlib.sha256(req).hexdigest())
ck('PC request CRLF',(base/'request.txt').read_bytes().replace(b'\r\n',b'\n')==req,True)
for k in ['stdout','stderr']:
    buf=(base/(k+'.txt')).read_bytes()
    ck(k,hashlib.sha256(buf).hexdigest(),m[k+'_sha256'])
    print(k,'lines',len(buf.splitlines()),'bytes',len(buf),'repr',repr(buf))
print('station wrapper',m['start'],m['end'])
print('Taipei now',datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat())
print('RESULT: PASS')
