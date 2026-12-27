"""CL1239 on-PC receipt check. Keep all cells, including nonidentical ones."""
from pathlib import Path
import hashlib,json
D=Path(__file__).resolve().parent
def log(n):
 return (D.parent/'cl131_post_seed2_tools/phase_b/ssh_log'/(str(n)+'_10.4.42.241')/'stdout.txt').read_bytes().decode('utf-8-sig').splitlines()
def emit(name,l):
 with (D/name).open('xb') as f:f.write(('\n'.join(l)+'\n').encode())
def h(b):return hashlib.sha256(b).hexdigest()
a=log(9115)
b=log(9118)
inv=a[a.index('OPEN39')+1:a.index('CLOSE39')]
assert h(('\n'.join(inv)+'\n').encode())==b[2].split()[0]
assert len([x for x in inv if x.endswith(' OK')])==300
assert h(('\n'.join(b[5:8])+'\n').encode())==b[1].split()[0]
dep=['CL1239 host 241 GPU1 | precheck 9115 | stage 9116 | readback 9118',b[2],'path expected observed verdict']
for r in b[5:8]:
 e,p=r.split()
 assert p in ('deps39.py','position39.py','run39.sh') and e==h((D/p).read_bytes())
 dep.append(p+' '+e+' '+e+' OK')
assert b[8].endswith(' rc 0')
s=b[9:next(i for i,x in enumerate(b) if x.startswith('SEED_END'))]
ev=[json.loads(x[7:]) for x in s if x.startswith('MECH39 ')]
st=[x for x in ev if x['event'] in ('READY','DONE')]
assert [(x['seed'],x['event']) for x in st]==[('08','READY'),('08','DONE'),('06','READY'),('06','DONE')]
assert all(x['flags']==st[0]['flags'] for x in st)
cells=[x for x in ev if x['event']=='CELL']
expected=[(s,k,g,j,l) for s,k in [('08',5660),('08',5304),('06',1162)] for g in ['P','L'] for j in ([0,1,31,63,127] if g=='P' else [0]) for l in ([128] if g=='P' else [1,6,7,19,43,58,93,125])]
assert [(x['seed'],x['k'],x['group'],x['j'],x['rows']) for x in cells]==expected
out=['CL1239 | same-device S0, coordinate maxima in mm | no scores',b[8],json.dumps(st[0]['flags'],sort_keys=True),'seed ordinal group j length native_n active_n max_six_mm bitwise top1_same traj probs kept_ids top1 max64_mm max_prob time_utc']
for x in cells:
 q=x['equal_by_key']
 assert x['bitwise']==all(q.values()) and x['top1_same']==q['top1']
 out.append(' '.join(map(str,[x['seed'],x['k'],x['group'],x['j'],x['rows'],x['native_prefix_agents'],x['agents'],1000*x['max_six_m'],int(x['bitwise']),int(x['top1_same']),*[int(q[n]) for n in ['traj','probs','kept_ids','top1']],1000*x['max64_m'],x['max_prob'],x['time']])))
emit('DEPLOYMENT_CL1239.txt',dep+inv)
emit('CELLS_CL1239.txt',out)
print('\n'.join(' '.join(x.split()[:5]+[str(round(float(x.split()[7]),6)),*x.split()[8:10]]) for x in out[4:]))
