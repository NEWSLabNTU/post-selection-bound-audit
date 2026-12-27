"""CL1271 PC capture and manifest. No remote requests."""
import json,csv,io,hashlib
from pathlib import Path as P
Z=P(__file__).resolve().parent
D=Z.parents[3]/'cl1271_wayformer_b_issuance'
def need(b,k):
 if not b:raise ValueError(k)
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p,h):
 b=p.read_bytes()
 need(sha(b)==h,p)
 return b
def keep(n,b):
 with (Z/n).open('xb') as f:f.write(b)
 print(n,sha(read(Z/n,sha(b))))
def tab(n,items):
 f=io.StringIO(newline='')
 w=csv.DictWriter(f,fieldnames=list(items[0]),delimiter='\t',lineterminator='\n')
 w.writeheader();w.writerows(items)
 b=f.getvalue().encode()
 keep(n,b)
 return sha(b)
index=D/'ISSUED_CL1271.tsv'
pin='e44a582e750e143326a35a4993e187db98f83ad30faae24d3599e047c0373f0f'
issued=list(csv.DictReader(read(index,pin).decode().splitlines(),delimiter='\t'))
pc=json.loads(read(Z/'PC_EVIDENCE.json','7c365a0c823cabc136f907183e0797aa4b73ed2522070572b16ac9c0bb710753'))
rp='498a893f65db938fde510f82ba58d314ec4ea84cc8c333fac8a9071edbd35483'
route=Z/'route.txt'
lines=read(route,rp).decode().splitlines()
need(lines[-2:]==['','[ssh_log] #9399 host=10.4.42.241 rc=0'] and (Z/'stderr.txt').read_bytes()==b'','capture')
ev=[dict(json.loads(l),line=i+1) for i,l in enumerate(lines[:-2])]
need([r['event'] for r in ev]==['root','absent','absent']+['dependency']*7+['capacity','parent','parent']+['absent']*9+['immediate']*9+['final']*9+['complete'],'event order')
root=ev[0]
need(root['host']=='newslab-server-241' and root['identity']==pc['prior_root']['identity'] and root['mode']=='0700','root')
need(len(issued)==9 and len(pc['files'])==16,'input counts')
common=dict(CL='CL1271',host=root['host'],route=9399,receipt=str(route),receipt_sha256=rp)
for i,name in enumerate(('authority','runs')):
 a,d=ev[1+i],ev[11+i]
 need(a['path']==d['path']==root['path']+'/'+name and d['mode']=='0700' and d['empty'],name)
deps=[];rows=[]
for p,d in zip(pc['files'][9:],ev[3:10]):
 need(p['target']==d['path'] and p['sha256']==d['planned']==d['observed'] and d['size']==p['bytes'] and d['mode']=='0600',p['target'])
 deps.append(dict(**common,**p,before=d['observed'],mode=d['mode'],at=d['at'],line=d['line'],status='MATCH_NO_WRITE'))
for i,v in enumerate(issued):
 p=pc['files'][i]
 absent,first,last=[ev[13+i+9*j] for j in range(3)]
 t=v['target']
 need(t==p['target']==absent['path']==first['path']==last['path'],t)
 need(first['planned']==first['observed']==last['planned']==last['observed']==p['sha256']==v['sha256'],t)
 need(first['size']==last['size']==p['bytes']==int(v['bytes']) and first['mode']==last['mode']=='0600' and first['identity']==last['identity'],t)
 rows.append(dict(**common,**p,index_line=i+2,before='ABSENT',before_at=absent['at'],immediate_sha=first['observed'],immediate_bytes=first['size'],immediate_mode=first['mode'],immediate_at=first['at'],final_sha=last['observed'],final_bytes=last['size'],final_mode=last['mode'],final_at=last['at'],device=last['identity'][0],inode=last['identity'][1],lines=','.join(str(x['line']) for x in [absent,first,last]),status='MATCH'))
end=ev[-1]
need(len({r['target'] for r in rows})==len({r['inode'] for r in rows})==end['authority_files']==9 and end['dependencies']==len(deps)==7 and end['activation'] is False and end['runs_entries']==0,'completion')
dp=tab('DEPENDENCIES.tsv',deps)
mp=tab('PLACEMENT_9.tsv',rows)
out=dict(**common,operator='Wayformer nuPlan executor',exec_rc=0,log_reference='cl131_post_seed2_tools/phase_b/ssh_log/9399_10.4.42.241',issued_index=str(index),issued_index_sha256=pin,manifest=str(Z/'PLACEMENT_9.tsv'),manifest_sha256=mp,dependencies_sha256=dp,root=root,absence=ev[1:3],capacity=ev[10],parents=ev[11:13],completed=end,absent_files_before=9,immediate_match=9,final_match=9,bytes=sum(x['bytes'] for x in rows),final_missing=0,conflicts=0,unchecked=0,launch_authorized=False)
keep('RECEIPT.json',json.dumps(out,indent=2).encode())
print(out['bytes'],end)
