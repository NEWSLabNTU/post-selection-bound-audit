"""CL1220 inventory of CL1201 stage 3. Uses stored measurements only."""
from pathlib import Path
import csv,hashlib,json
w=Path(__file__).resolve().parent
d=w.parent
t=d.parent
r=d/'n0_entry/records'
a='/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/'
b='/mnt/wd/thsxw/n0_ndp08_139/'
i=t/'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/post_checkpoint_executor/work/native_history_stream_v1.tar'
deps=r/'cl1201_deps133_15101705'
put=r/'cl1201_put133_01'
start=r/'cl1201_start133_15102117'
p=d/'cl1167_ndp_repeat243/code/expected.json'
def sha(f): return hashlib.sha256(f.read_bytes()).hexdigest()
staged={}
for line in put.read_text().splitlines():
    if line.startswith('DEPLOY '):
        fields=line.split()
        staged[fields[9]]=str(t/fields[1]),fields[8]
data={a+k:g for k,v,g in (l.split('\t') for l in (w/'base133.tsv').read_text().splitlines())}
for line in deps.read_text().splitlines():
    if line.endswith('  venv/bin/python'):data[a+'venv/bin/python']=line[:64]
header=['host','role','source','expected_sha256','target','before','at_use','result','record']
rows=[]
for l in (w/'sums133').read_text().splitlines():
    h,path=l.split('  ')
    sub=path[len(a):]
    if path in staged:
        src,got=staged[path];before='absent (new directory)';record=put
    else:
        record=deps
        src=str(i)+'!'+sub if sub.startswith('native_v1/') else str(deps)+' (installed interpreter)' if sub.startswith('venv/') else str(p)+'#'+sub
        before=got=data[path]
    rows.append([133,'CL1201 section 3',src,h,path,before,got,'MATCH' if h==got else 'CONFLICT',str(record)])
for host in [133,139]:
    with (w/f'CL1220_{host}.tsv').open('x',encoding='utf8',newline='') as f:
        out=csv.writer(f,delimiter='\t',lineterminator='\n');out.writerow(header)
        for row in rows:
            if host==133:out.writerow(row);continue
            _,role,src,h,path,*_=row
            sub=path[len(a):].removeprefix('n0_ndp08_133/')
            if sub in ['numerical133.sh','venv/bin/python']:src='host-specific replacement required';h='UNBOUND'
            out.writerow([139,role+' candidate only',src,h,b+sub,'new directory absent','not staged','UNVERIFIED',str(w/'env139_02.txt')])
    print(host,len(rows),sha(w/f'CL1220_{host}.tsv'))
print('133 matched',sum(x[7]=='MATCH' for x in rows),'staged',len(staged),'receipt',sha(start))
