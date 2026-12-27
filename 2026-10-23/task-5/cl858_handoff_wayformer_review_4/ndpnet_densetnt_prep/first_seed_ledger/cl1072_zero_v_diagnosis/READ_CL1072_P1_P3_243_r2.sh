nvidia-smi --query-gpu=index,uuid,name,memory.free --format=csv,noheader
set -eu
date -Is
N=/home/thsxw/ndpnet_noise_CL1017_33_a01
W=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203
export CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1
echo '=== P3 bound original entry and new entry ==='
sha256sum "$W/entry/predict_ledger_243_ndpnet.py" "$N/n0_ledger_r3.py"
echo '=== original receipt ==='
stat -c '%n %y' "$W/ledger_ndpnet_20261006/receipt.json"
grep -E '"(model|seed|adapter_sha256|action_code_sha256|checkpoint_sha256|finished_at)"' "$W/ledger_ndpnet_20261006/receipt.json" || :
echo '=== current library package metadata (no model import) ==='
"$W/venv/bin/python" -B -c 'import sys,importlib.metadata as m; print("python",sys.version); print(sorted((x.metadata.get("Name"),x.version) for x in m.distributions() if (x.metadata.get("Name") or "").lower().startswith(("torch","numpy","scipy","matplotlib","nvidia"))))'
nvidia-smi --query-gpu=index,driver_version --format=csv,noheader
"$W/venv/bin/python" -B - p1 <<'PY_CL1072_ANALYSIS'
import argparse, collections, hashlib, json, math, sqlite3, struct, sys, tempfile
from pathlib import Path
ROOT=Path('/home/thsxw/ndpnet_noise_CL1017_33_a01')
BASE=Path('/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203')
INPUT=Path('/home/thsxw/ndpnet_densetnt_evalprep_20261203_s07_20261210/native_v1/windows.jsonl')
OLD=BASE/'ledger_ndpnet_20261006/predictions.sqlite'
FAILED=ROOT/'s06/zero/0001'
ARMS=['N2_0','N1_0','N1b_0']
CK='acf535295ab8535c826174e8bffb4393de57e02eaf60b7c045c273d4f0ef534b'
ENTRY='2104c2ad220ba3a43d172c8810939c160b9cb9f7125742f9b56b46f4b1ae15c1'
def show(k,v): print(k,json.dumps(v,sort_keys=True,allow_nan=False),flush=True)
def ro(p):
 c=sqlite3.connect(p.as_uri()+'?mode=ro',uri=True,timeout=4)
 c.execute('PRAGMA query_only=ON')
 return c
def metadata(c):return {k:json.loads(v) for k,v in c.execute('SELECT key,value FROM metadata')}
def max_diff(a,b):
 if len(a)!=len(b) or len(a)%8: raise ValueError('blob length or dtype shape')
 if a==b:return 0.
 f=[abs(x[0]-y[0]) for x,y in zip(struct.iter_unpack('<d',a),struct.iter_unpack('<d',b))]
 return max(f,default=0.) if all(map(math.isfinite,f)) else None
def compare(a,b,order,keymap=None):
 stats={}; errors=[]; first=[]
 keymap=keymap or (lambda k:k)
 ka,kb=set(a),set(b)
 if ka!={keymap(k) for k in kb}: errors.append({'left_only':sorted(ka-{keymap(k) for k in kb})[:5],'right_only':sorted({keymap(k) for k in kb}-ka)[:5]})
 ranks={w:i for i,w in enumerate(order)}
 for k in sorted(kb,key=lambda z:(ranks[z[0]],z[1])):
  l=keymap(k)
  if l not in a:continue
  x,y=a[l],b[k];f=[i for i,p in zip(('top','xy','score'),zip(x,y)) if p[0]!=p[1]]
  kind=k[1].split(':')[0]
  g=stats.setdefault(kind,dict(rows=0,all_equal=0,top_diff=0,xy_diff=0,score_diff=0,max_abs_xy_m=0.,max_abs_score=0.,nonfinite_xy_diff=0,nonfinite_score_diff=0))
  g['rows']+=1;g['all_equal']+=not f
  for z in f:g[z+'_diff']+=1
  dx=max_diff(x[1],y[1]);ds=max_diff(x[2],y[2])
  for v,field in [(dx,'xy'),(ds,'score')]:
   if v is None:g['nonfinite_'+field+'_diff']+=1
   else:
    name='max_abs_xy_m' if field=='xy' else 'max_abs_score'
    g[name]=max(g[name],v)
  if f and len(first)<5:first.append(dict(window=k[0],action=k[1],different=f,xy_m=dx,score=ds))
 return dict(counts=stats,first5=first,key_issues=errors)
def orig_rows(c,order):
 data={}
 for w in order:
  for k,top,xy,score in c.execute('SELECT action,top_index,xy60,scores FROM predictions WHERE window_id=?',(w,)):
   assert len(xy)==5760 and len(score)==48
   data[w,k]=(top,b''.join(xy[i:i+480] for i in range(0,5760,960)),score)
 return data
def product(path,order,expected,base_meta):
 data={}; findings=[]
 rec=json.loads((path/'receipt.json').read_text())
 for k,v in dict(model='ndpnet',seed=20261006,predictor='model',n0_sha256=ENTRY,windows=len(order)).items():
  if rec.get(k)!=v:findings.append(('receipt',k,rec.get(k),v))
 if set(rec['arms'])!=set(ARMS):findings.append(('arm_names',sorted(rec['arms']),ARMS))
 for arm in ARMS:
  with ro(path/(arm+'.sqlite')) as c:
   m=metadata(c); rows={(w,k):(top,xy,score) for w,k,top,xy,score in c.execute('SELECT window_id,key,top_index,xy30,scores FROM rows')}
   for k,v in dict(model='ndpnet',seed=20261006,checkpoint_sha256=CK,n0_sha256=ENTRY,amplitude=0,product=arm[:-2],xy_shape=[6,30,2],action_table_sha256=base_meta['action_table_sha256'],action_code_sha256=base_meta['action_code_sha256']).items():
    if m.get(k)!=v:findings.append((arm,k,m.get(k),v))
   if set(rows)!=expected[arm]:findings.append((arm,'key_set','expected',len(expected[arm]),'observed',len(rows),'missing',sorted(expected[arm]-set(rows))[:5],'extra',sorted(set(rows)-expected[arm])[:5]))
   landed=c.execute('SELECT COUNT(*) FROM landed').fetchone()[0]
   if landed!=0 or len(rows)!=rec.get('arms',{}).get(arm,{}).get('rows'):findings.append((arm,'count',len(rows),landed))
   data[arm]={k:v for k,v in rows.items() if k[0] in order}
 return data,findings
def run(which):
 ids=(ROOT/'runtime/seed20261006_zero_0001.txt').read_text().splitlines()
 assert ids and len(ids)==len(set(ids))
 iv={x['window_id']:x for x in (json.loads(l) for l in INPUT.read_text().splitlines()) if x['window_id'] in ids}
 assert set(iv)==set(ids)
 exp={name:set() for name in ARMS}
 for w in ids:
  n,l=len(iv[w]['roster'])-1,len(iv[w]['outside'])
  exp['N2_0'].update((w,k) for k in ({'S0'}|{f'D:{i}' for i in range(1,n+1)}|{f'O:{i}' for i in range(1,n+1)}|{f'R:{i}:{j}' for i in range(1,n+1) for j in range(l)}))
  exp['N1_0'].update((w,f'N1:{i}:{j}') for i in range(1,n+1) for j in range(l))
  exp['N1b_0'].update((w,f'N1b:{j}') for j in range(n*l))
 with ro(OLD) as c:
  m=metadata(c)
  checks={k:[m.get(k),v] for k,v in dict(model='ndpnet',seed=20261006,checkpoint_sha256=CK,xy_shape=[6,60,2]).items()}
  show('ORIG_META',m);show('ORIG_BINDING',checks)
  a=orig_rows(c,ids)
 show('ORIG_KEYS',dict(observed=len(a),expected=len(exp['N2_0']),match=set(a)==exp['N2_0']))
 f,issues=product(FAILED,ids,exp,m);show('FAILED_STRUCTURE',issues)
 def against(ref,prod,label):
  show(label+'_V',compare(ref,prod['N2_0'],ids))
  for arm in ARMS[1:]:show(label+'_'+arm+'_VS_S0',compare({k:v for k,v in ref.items() if k[1]=='S0'},prod[arm],ids,lambda k:(k[0],'S0')))
 against(a,f,'failed_vs_original')
 if which=='p2':
  p,x=product(ROOT/'diag_cl1072/run1',ids,exp,m);q,y=product(ROOT/'diag_cl1072/run2',ids,exp,m);show('RUN1_STRUCTURE',x);show('RUN2_STRUCTURE',y)
  for aa,bb,label in [(p,q,'run1_vs_run2'),(f,p,'run1_vs_failed'),(f,q,'run2_vs_failed')]:
   for z in ARMS:show(label+'_'+z,compare(aa[z],bb[z],ids))
  against(a,p,'run1_vs_original');against(a,q,'run2_vs_original')
def fixture():
 from contextlib import closing
 with tempfile.TemporaryDirectory(prefix='cl1072_fixture_') as z:
  root=Path(z);xyz=struct.pack('<360d',*([0.]*360)); score=struct.pack('<6d',0.5,0.1,0.1,0.1,0.1,0.1)
  full=b''.join(xyz[i:i+480]+b'\0'*480 for i in range(0,2880,480))
  def make(file,orig,mut):
   with closing(sqlite3.connect(str(file))) as c:
    tn,ky,xy=('predictions','action','xy60') if orig else ('rows','key','xy30')
    c.execute(f'CREATE TABLE {tn}(window_id TEXT,{ky} TEXT,top_index INTEGER,{xy} BLOB,scores BLOB)')
    for k in ['S0','D:1','O:1','R:1:0']:
     sc=(bytes([score[0]^1])+score[1:]) if mut and k=='D:1' else score
     c.execute(f'INSERT INTO {tn} VALUES(?,?,?,?,?)',('w',k,0,full if orig else xyz,sc))
    c.commit()
  p=root/'original.sqlite';q=root/'other.sqlite'
  make(p,True,False);make(q,False,True)
  with closing(ro(p)) as c:a=orig_rows(c,['w'])
  with closing(ro(q)) as c:b={(w,k):(top,xy,sc) for w,k,top,xy,sc in c.execute('SELECT * FROM rows')}
  same=compare(a,a,['w']);x=compare(a,b,['w'])
  show('FIXTURE_BASELINE_EXPECT_0',sum(g['score_diff'] for g in same['counts'].values()))
  show('FIXTURE_ONE_SCORE_BYTE_EXPECT_1',x)
  assert sum(g['score_diff'] for g in same['counts'].values())==0
  assert sum(g['score_diff'] for g in x['counts'].values())==1 and x['counts']['D']['score_diff']==1
  assert x['first5'][0]['different']==['score'] and not x['key_issues']
  assert sum(g['top_diff']+g['xy_diff'] for g in x['counts'].values())==0
  print('CL1072_FIXTURE_PASS')
if __name__=='__main__':
 command=sys.argv[1]
 if command=='fixture':fixture()
 else:run(command)
PY_CL1072_ANALYSIS
