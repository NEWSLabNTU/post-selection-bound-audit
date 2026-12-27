"""CL1258 receipt reconciliation on PC. Never contact a host."""
import json,hashlib,csv,io
from pathlib import Path as P,PurePosixPath as U
Z=P(__file__).resolve().parent
R=Z.parent/'cl1251_review'
def need(b,name):
    if not b:raise ValueError(name)
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p,h):
    b=p.read_bytes()
    need(sha(b)==h,str(p))
    return b.decode('utf8')
def tab(n,h):return list(csv.DictReader(io.StringIO(read(R/n,h)),delimiter='\t'))
def save(n,b):
    with (Z/n).open('xb') as f:f.write(b)
    print(n,sha(b))
pin='cb6c5a94284dad9d7406d41fa4171b1e71ae2c9f3d97508f8a415c867b56a64f'
a=read(Z/'route_hex.txt',pin).splitlines()
need(not (Z/'route_hex_stderr.txt').read_bytes() and a[-2:]==['','[ssh_log] #9361 host=10.4.42.241 rc=0'],'route')
ev=[dict(json.loads(v),line=i+1) for i,v in enumerate(a[:-2])]
src=json.loads(read(Z/'sources.json','d750b389f135731fbda55fa6b2fa8b1a2a9ecc030e6469a61b2622168809f528'))
plan=tab('placement_49.tsv','c6bb2505dd406066e6e1266a5e18ae25b251e39467e887f3bafd10a2e7c79d09')
code=tab('manifest_43.tsv','078a4af6609ffb8b1563b156db08f9ee1aca7e2d5f3b2c8092fe1b1616e724c5')
host,pre=ev[:2];end=ev[-1]
base=U('/home/thsxw/cl788/wf1206')
need(host['host']=='newslab-server-241' and host['payload_sha']=='9c3e40668981a44714e50180b985817821a358a4496991da886496f66b7ea0c3','host')
need(pre['root_state']=='ABSENT' and pre['path']==str(base) and pre['free_bytes']>=pre['required_bytes'] and pre['free_nodes']>=pre['required_nodes'],'preflight')
need(len(plan)==len(src)==end['files']==host['total']==49 and end['activation'] is False,'count')
paths=[r['target'] for r in plan]
dirs={str(q) for p in paths for q in U(p).parents if q==base or base in q.parents}
n=len(dirs)
need(n==end['directories'] and {v['path'] for v in ev[2:2+n] if v['mode']=='0700'}==dirs,'directory set')
need([v['event'] for v in ev]==['identity','preflight']+['private_directory']*n+['missing']*49+['exclusive_readback']*49+['final_readback']*49+['complete'],'events')
records=[];observed={}
for i,(p,s) in enumerate(zip(plan,src)):
    m,x,y=[ev[2+n+i+j*49] for j in range(3)]
    t=p['target']
    need(t==s['target']==m['path']==x['path']==y['path'] and p['row']==s['row'],t)
    need(s['planned']==s['source_sha']==p['proposed_pin']==x['sha']==y['sha'],t)
    need(s['size']==x['size']==y['size'] and x['identity']==y['identity'] and x['mode']==y['mode']=='0600',t)
    observed[t]=y['sha']
    records.append(dict(CL='CL1258',host=host['host'],role='project',**s,before='MISSING',before_at=m['at'],after=x['sha'],after_at=x['at'],final=y['sha'],final_at=y['at'],device=y['identity'][0],inode=y['identity'][1],mode=y['mode'],receipt=str(Z/'route_hex.txt'),receipt_sha=pin,route=9361,lines=','.join(str(v['line']) for v in [m,x,y]),status='MATCH',activation='NO'))
need(len(observed)==len(set((r['device'],r['inode']) for r in records))==49,'unique')
manifest=sha(''.join(observed[c['target']]+'  '+c['relative']+'\n' for c in code).encode())
need(len(code)==43 and manifest=='1cd6216bf2c49869356bc9cf9d58959bb90515139afc64943c1aeb37445a2fe8','ordered manifest')
b=io.StringIO(newline='')
w=csv.DictWriter(b,fieldnames=list(records[0]),delimiter='\t',lineterminator='\n')
w.writeheader();w.writerows(records)
data=b.getvalue().encode('utf8')
save('PLACEMENT_49.tsv',data)
summary=dict(CL='CL1258 r2',role='Wayformer nuPlan B executor, project placement',index=str(Z/'PLACEMENT_49.tsv'),index_sha=sha(data),receipt=str(Z/'route_hex.txt'),receipt_sha=pin,route=9361,route_rc=0,identity=host,preflight=pre,complete=end,manifest_from_final=manifest,total_bytes=sum(s['size'] for s in src),requested=len(plan),before_missing=49,created=49,immediate_match=49,final_match=49,final_missing=0,conflicts=0,unverified_project=0,activation=False)
save('RECEIPT.json',json.dumps(summary,indent=1).encode())
print(json.dumps(summary))
