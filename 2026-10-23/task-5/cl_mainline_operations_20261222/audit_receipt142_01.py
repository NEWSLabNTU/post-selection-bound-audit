from pathlib import Path
from hashlib import sha256
import json,re
from datetime import datetime
D=Path(__file__).resolve().parent
T=D.parent
I=T/'cl1330_keyan10/wf/approval22/preflight13/sw142_pc01/issue_WF142_SOFTWARE_ONLY'
P=T/'cl471_wayformer_training/remote/ssh142_log/3265_10.2.15.142'
W=T/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/mig142_pc_r1/install_pc01'
H=lambda b:sha256(b).hexdigest()
can=lambda x:json.dumps(x,ensure_ascii=True,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def get(p,h):
 b=p.read_bytes()
 assert H(b)==h and p.resolve()==p
 return b
def obj(p,h):
 b=get(p,h)
 x=json.loads(b)
 assert can(x)==b
 return x
ticket=get(I/'ticket.json','152408e3e1cae96e436d7f57452d40f332cd1e276fc7d317c759a17a28ba1126')
req=get(I/'request.sh','90fd1745b2a3eea48195b175787a69395ba2cff7dc904e160dfa55a17a438907')
assert (P/'request.txt').read_bytes().replace(b'\r\n',b'\n')==req
m=get(P/'meta.json','16ca3a3595eb32bf8c4411cdacfe1d55af49c30a4b73080be96ccd89ef57a96b')
meta=json.loads(m)
r=get(P/'stdout.txt','19d70bbc023952d88df947e6bf4f6ec77afd6873d031bedb751ee19857c8c7c1')
assert (P/'stderr.txt').read_bytes()==b''
assert meta==dict(n=3265,host='10.2.15.142',rc=0,request_sha256=H(req),stdout_sha256=H(r),stderr_sha256=H(b''),start=meta['start'],end=meta['end'])
a=obj(I/'accepted.json','c61598e95b26646e74994e90c25042a5dcbaa33a1fb3db9262a1e146fa9ec537')
lock=obj(I/'accept.reserved','00b8fc03a015e67a5a87950a2af83815996085ee144acc2d01d9beb04a815011')
x=json.loads(r);t=x['ticket']
assert r==can(x)+b'\n' and can(t)==ticket
assert a==dict(n=3265,start=meta['start'],end=meta['end'],exit_code=0,request_sha256=H(req),result=x,stdout_sha256=H(r),ssh_meta=H(m))
assert lock==dict(n=3265,stdout_sha256=H(r),meta_sha256=H(m),ticket_sha256=H(ticket))
assert x['reservation']==H(can(dict(ticket=t,started_ns=x['started_ns'])))
assert x['done']==H(can({k:v for k,v in x.items() if k!='done'}))
assert x['host']=='arm-a100' and x['root']=='/tmp3/thsxw_wf/wf1206' and x['status']=='SOFTWARE_ONLY'
assert t['scope']==t['number']=='WF142_SOFTWARE_ONLY'
grant=get(D/'WF142_SOFTWARE_ONLY_r2.md',t['grant'])
parts=[bytes.fromhex(v.decode('ascii')) for v in re.findall(rb"bytes.fromhex\('([0-9a-f]+)'\)",req)]
assert parts==[ticket,get(W/'r2/put142.py',t['program']),get(W/'CODE29.zip',t['archive']),get(W/'FILES29.tsv',t['manifest'])]
assert all(t[k].encode() in grant for k in ('program','archive','manifest','proposal'))
assert (x['files'],x['directories'],x['logical_bytes'])==(29,4,208174)
assert x['logical_bytes']==sum(int(row.split(b'\t')[1]) for row in parts[3].splitlines())
def ns(z):return int(datetime.fromisoformat(z).timestamp())*10**9
beg,end='2026-12-22T13:17:35+08:00','2026-12-22T15:17:35+08:00'
assert beg.encode() in grant and end.encode() in grant
assert ns(beg)<=ns(meta['start'])<=ns(meta['end'])<ns(end)
assert ns(beg)<=x['started_ns']<=x['completed_ns']<ns(end)
print('Verified',t['number'],meta['start'],meta['end'],'return code',meta['rc'])
print(x['host'],x['root'],'dev inode uid',x['dev'],x['ino'],x['uid'])
print('files directories logical allocated before completion',x['files'],x['directories'],x['logical_bytes'],x['allocated_bytes'])
print('reservation and done',x['reservation'],x['done'])
print('PC acceptance',H(can(a)),'software only, no model execution or transfer approval')
