nvidia-smi --query-gpu=index,name,memory.free --format=csv,noheader
set -eu
W=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203
PY="$W/venv/bin/python"
CUDA_VISIBLE_DEVICES= "$PY" -B - <<'PY_CL1072_RUN'
import ast, hashlib, importlib.util, json, os, subprocess, time
from pathlib import Path
from datetime import datetime
root=Path('/home/thsxw/ndpnet_noise_CL1017_33_a01')
cfgpath=root/'CONFIG_NDP_NOISE_CL1031_WAIT172800.json'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(cfgpath)=='5e5ea03aa26c669f6d341e49e8ee7ce3d2dc8ee3aa3c9dcb8e006e0419f0f242'
c=json.loads(cfgpath.read_bytes())
seed=c['seeds'][0]
entry=Path(c['entry'])
assert seed['seed']==20261006 and sha(entry)==c['sha256'][str(entry)]
idx=Path(c['input_index'])
wf=Path(c['runtime'])/'seed20261006_zero_0001.txt'
assert wf.read_text().splitlines()==['637f20cafde22ff8']
assert sha(idx)==c['sha256'][str(idx)]
env=dict(os.environ,**c['env'])
d=root/'diag_cl1072'
def print_json(k,obj):print(k,json.dumps(obj,sort_keys=True),flush=True)
mopt=['nvidia-smi','-i',c['gpu_uuid']]
def used():
 raw=subprocess.check_output(mopt+['--query-compute-apps=pid,used_memory','--format=csv,noheader,nounits'],text=True)
 rows={}
 for line in raw.splitlines():
  x,y=line.split(',',1)
  rows[int(x.strip())]=y.strip()
 return rows
def ready():
 while True:
  free=int(subprocess.check_output(mopt+['--query-gpu=memory.free','--format=csv,noheader,nounits'],text=True))
  table=used();own=[]
  for pid in table:
   p=Path('/proc')/str(pid)
   try:
    if p.stat().st_uid!=os.getuid():continue
    argv=(p/'cmdline').read_bytes().split(b'\0')
    if all(i.encode() in argv for i in c['worker08_exact_argv_tokens']):own.append(pid)
   except FileNotFoundError: continue
  s=c['main08']; ex=Path(s['exit']);done=False
  if ex.is_file():
   assert ex.read_text().strip()==s['exit_ok']
   with open(s['log'],'rb') as f:
    f.seek(max(0,f.seek(0,2)-262144))
    assert s['marker'].encode() in f.read()
   ref=json.loads(Path(s['receipt']).read_bytes())
   assert all(ref.get(k)==v for k,v in s['receipt_fields'].items())
   done=True
  assert own or done, '08 absent, no accepted terminal receipt'
  print_json('CL1072_CARD_PRE',dict(at=now(),free_mib=free,processes=table,own08=own,terminal08=done))
  if free>=6380:return
  time.sleep(60)
def now():return datetime.now().astimezone().isoformat(timespec='seconds')
# Validate the existing font cache without importing matplotlib: the failed production attempt logged that it had to build it.
# No cache settings are changed, and this check never regenerates or writes the shared cache.
spec=importlib.util.find_spec('matplotlib')
fm=Path(spec.origin).parent/'font_manager.py'
tree=ast.parse(fm.read_text(encoding='utf-8'))
klass=next(z for z in tree.body if isinstance(z,ast.ClassDef) and z.name=='FontManager')
v=next(ast.literal_eval(z.value) for z in klass.body if isinstance(z,ast.Assign) and any(isinstance(x,ast.Name) and x.id=='__version__' for x in z.targets))
if env.get('MPLCONFIGDIR'):
 cache=Path(env['MPLCONFIGDIR'])/('fontlist-v%s.json'%v)
else:
 cache=Path(env['XDG_CACHE_HOME'])/'matplotlib'/('fontlist-v%s.json'%v)
assert cache.is_relative_to(root), 'existing matplotlib cache path outside approved reading scope'
assert cache.is_file() and json.loads(cache.read_bytes()).get('_version')==v, 'shared font cache absent or stale; do not run without ruling on write scope'
print_json('CL1072_WARM_CACHE',dict(path=str(cache),version=v))
ts=importlib.util.find_spec('torch')
ver=Path(ts.origin).parent/'version.py'
print_json('CL1072_TORCH_IMPORT_TARGET',dict(module=ts.origin,version_lines=[x for x in ver.read_text(encoding='utf-8').splitlines() if x.startswith(('__version__','cuda'))]))
assert not d.exists(), 'diag_cl1072 already exists; no rerun'
ready()
d.mkdir()
for i in (1,2):
 if i==2:ready()
 out=d/('run%d'%i)
 assert not out.exists(),str(out)
 argv=[c['python'],'-B',c['entry'],'--model','ndpnet','--seed',str(seed['seed']),'--checkpoint',seed['checkpoint'],
       '--inputs',str(idx.parent),'--output',str(out),'--arms',c['arms']['zero'],'--windows',str(wf),'--device','cuda:0']
 log=d/('run%d.log'%i)
 with log.open('xb') as f:
  t0=now()
  p=subprocess.Popen(argv,cwd=root,env=env,stdout=f,stderr=subprocess.STDOUT)
  print_json('CL1072_RUN_BEGIN',dict(run=i,began=t0,pid=p.pid,argv=argv))
  vals=[];failed_sample=0
  while p.poll() is None:
   try:
    m=used().get(p.pid)
    if m is not None and m.isdigit():vals.append(int(m))
   except (ValueError,subprocess.SubprocessError):failed_sample+=1
   try:p.wait(timeout=2)
   except subprocess.TimeoutExpired:pass
 print_json('CL1072_RUN_END',dict(run=i,end=now(),rc=p.returncode,peak_mib=max(vals,default=None),sample_count=len(vals),failed_sample=failed_sample))
 if p.returncode:
  print_json('CL1072_EXIT_GPU_TABLE',used())
  print('CL1072_FAILED_LOG_TAIL',flush=True)
  with log.open('rb') as h:
   h.seek(max(0,h.seek(0,2)-8192))
   print('\n'.join(h.read().decode('utf-8','replace').splitlines()[-24:]),flush=True)
  raise SystemExit(p.returncode or 1)
 print_json('CL1072_RUN_PRODUCT',dict(run=i,receipt_sha256=sha(out/'receipt.json')))
PY_CL1072_RUN
CUDA_VISIBLE_DEVICES= "$PY" -B - p2 <<'PY_CL1072_COMP'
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
PY_CL1072_COMP
