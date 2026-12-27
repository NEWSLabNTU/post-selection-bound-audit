"""Offline review from T5. python -I -B cl_mainline_review_k6_20261219/verify.py | ... . No raw research inputs."""
from pathlib import Path
import hashlib, math, sys, json, csv, datetime as dt
def read(f):return Path(f).read_text('utf-8-sig')
def sha(f):return hashlib.sha256(Path(f).read_bytes()).hexdigest()
def tab(f):return list(csv.DictReader(read(f).splitlines(),delimiter='\t'))
def js(f):return [json.loads(l) for l in read(f).splitlines() if l.startswith('{')]
def group(f):
 rows=[json.loads(l) for l in read(f).splitlines() if l.startswith('{') and '"G_seconds"' in l]
 assert len(rows)==1
 return rows[0]
print(sys.version, 'stdlib only, no random draws')
D=Path('cl_mainline_review_k6_20261219')
reports=["cl1329_keyan11/REPORT_E_REVIEW_SUCCESSION_KEYAN11_20261219.md","cl1329_keyan11/REPORT_SUPP01_K6_ENTRY_CORE_DIGEST_KEYAN11_20261219.md","cl1329_keyan11/status/STATUS_LOCAL_CHECK_KEYAN11_20261219_0507.md","cl1329_keyan11/REPORT_SUPP02_K6_TREE_A_OPTION_B_KEYAN11_20261219.md","cl1329_keyan11/REPORT_SUPP03_K6_107_MTR_SEAM_KEYAN11_20261219.md"]
digests='96757966a029ab9c185d8d1f8afa63c6faf8f18aa6aa97f4e2b10f0f1de041ae f58ed42cd25901ddc4dd8b70c693f1f615008c358e51106d704093a73ae3a880 4535106d1e002e7a8df12def34e499d9977d7cee7ed873632b79cb01c2d2adda c55f21ebaee06c7ab0ea51de0e30ac07e4bb4c6ecb4247baffdc258562dfd669 080945591fafa451076285b967d41a896a06d37528d6c27a1218b86b339b2c33'.split()
seen=set()
for f,exp in zip(reports,digests):
 assert sha(f)==exp
 rows=[l.split(' | ') for l in read(f).splitlines() if ' | sha | T5' in l]
 for _,_,path,h in rows:
  assert sha(path[3:])==h,(path,h)
  seen.add(path)
 print(f,exp,len(rows),'sources matched')
print(len(seen),'distinct sources')
plan='cl1324_keyan10/dense/numeric_a02_r2/k6r3/GROUPS_CL1318.tsv'
assert sha(plan) in read('cl1327_keyan10/dense/k6r3/series19.py')
ks=[]
for l in read(plan).splitlines()[1:]:
 label,stream,j,a,k,b,z,_=l.split('\t')
 ks.append((int(j),a,int(k),int(b)))
ks.sort(key=lambda x:(x[0] or 20,x[3],x[1],x[2]))
assert len(ks)==len(set(ks))==107
runs={}
for l in read(D/'live118.txt').splitlines():
 if l.startswith('SERIES '):
  name=l.split()[1]
  data=runs[name]={}
 if l.startswith('{'):
  x=json.loads(l)
  if x.get('event')=='group':
   i=x['index'];assert ks[i]==tuple(x['key']) and i not in data
   data[i]=x['digest']
   if i==103:
    v=x['coverage']
    assert v['faults'] and v['cv_both'] and len(v['detected'])==10 and not v['missing']
def chain(a):
 return hashlib.sha256(''.join('%d %s %s\n'%(k,json.dumps(ks[k]),a[k]) for k in sorted(a)).encode()).hexdigest()
full=runs['eq4_E_01']
assert set(full)==set(range(107)) and chain(full) in read(D/'live118.txt')
for n in 'ABE':
 x,y=runs['eq_'+n+'_01'],runs['eq3_'+n+'_01']
 assert set(x)==set(range(103)) and set(y)==set(range(100,107))
 assert all(y[i]==x[i] for i in set(x)&set(y)) and {**x,**y}==full
 print(n,'overlap',len(set(x)&set(y)),'identical to E continuous',len(full),chain(full))
part=runs['eq4_A_01']
assert all(full[k]==v for k,v in part.items())
print('A continuous prefix matches',len(part))
st=js('cl131_post_seed2_tools/phase_b/ssh_log/9820_10.4.42.241/stdout.txt')[0]
dec=st['decision'];ini=dec['init_seconds']
def quote(g):return math.ceil(ini+133.5*g)+7200
assert st['released'] and st['exit']['rc']==0 and quote(dec['group_seconds'])==dec['estimate_seconds']
print('241 a02 actual',ini,dec['group_seconds'],st['budget'],st['status'])
base='cl1329_keyan11/k6sim/records/'
by={k:group(base+f) for k,f in zip('ABCE',['wait118_A01.out','wait118_B02_r2.out','wait118_C01.out','launch118_E01.out'])}
for k in 'ABE':
 g=by[k]['G_seconds']
 print('118 synthetic',k,'G',g,'quoted hours',quote(g)/3600,'refit',by[k]['nested_total']['refit'])
for k in 'CA':
 g=by['E']['G_seconds']-by['E']['nested_total']['refit']+by[k]['nested_total']['refit']
 print('hypothetical E with '+k+' refit time',g,quote(g)/3600)
print('G cap at 64h for old I',(64*3600-7200-ini)/133.5)
m=read(D/'live241.txt').splitlines()
obj=json.loads(next(l.split(' ',1)[1] for l in m if l.startswith('FULL_COMPARISON ')))
assert not obj['windows_changed'] and obj['sample_then']==obj['sample_now']
assert sha('cl1286_mtr06_highest_certificate/produce86.py') in '\n'.join(m)
assert sha('cl1310_keyan10/run86_share.sh') in '\n'.join(m)
x=obj['all_windows']
print('MTR sample unchanged',obj['sample_now']['windows'],'full',x['windows'],x['actions'])
print('over 1mm lower bounds: same-winner, same-order, ordered-not-shared',x['winner'][3]-x['winner_changes'],x['ordered'][3]-x['order_changes'],x['ordered'][3]-x['shared'][3])
print('host available GiB',int(next(l.split()[1] for l in m if l.startswith('MemAvailable:')))/2**20)
n,t,_,a=next(l for l in read('cl829_mtr_formal_training_entry/exec/cl1312_139/k11c005_139.out').splitlines() if l.startswith('C_COUNT ')).split()[:4]
ll=read(D/'live139.txt').splitlines()
i=next(i for i,s in enumerate(ll) if s.startswith('C_COUNT '))
cur=int(ll[i].split()[2]); rate=(cur-int(a))*1e9/(int(ll[i+1])-int(t))
eta=dt.datetime.fromisoformat("2026-12-19T10:54:40+08:00")+dt.timedelta(seconds=(3150786-cur)/rate)
print('139 speed and conditional 07,08 computation only',rate,eta,eta+dt.timedelta(seconds=3150786/rate,hours=6.605))
r=js('cl1329_keyan11/arm_toff/RECEIPT_TOFF_9813.json')[0]
T=r['T_off_mm']
assert all(all(ls) for ls in r['reproduced'].values()) and math.isclose(sum(T[:3])/3,T[3])
assert r['remote_exit']==0 and len(r['administrative']['reads'])==3 and all(l['read']['matches'] for l in r['administrative']['reads'])
print('AutoBot WOMD (mm) member W2 D_A Doff Toff u v a_A b_A R_A gross activeGrossShare offCancelShare')
for z,b,t in zip(tab('cl1323_keyan10/AUTOBOT_WOMD.tsv'),tab('cl1329_keyan11/supp_w2/r2/DA_EXISTING.tsv'),T):
 assert z['member']==('mean' if b['member']=='pool' else b['member']) and b['cell']=='AutoBot WOMD'
 assert abs(float(z['W2_mm'])-float(b['W2'])) < 1e-10
 w,a,c,p,q,R=(float(z[u+'_mm']) for u in ['W2','net_improve','net_avoid','p','q','R'])
 on=float(b['D_A']);off=w-on;u=(t-off)/2;v=(t+off)/2
 assert min(u,v)>=0 and abs((a+u)+(c-v)-on)<1e-10
 gross=2*(p+q)-w
 print(z['member'],*(round(j,9) for j in [w,on,off,t,u,v,a+u,c-v,R+u,gross,1-t/gross,1-abs(off)/t]))
print('all checks passed')
