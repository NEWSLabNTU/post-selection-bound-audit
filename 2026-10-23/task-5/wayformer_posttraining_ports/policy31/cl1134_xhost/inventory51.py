from pathlib import Path
import os,hashlib,re,json,tarfile,zipfile,collections
q=Path(__file__).resolve().parent
t=q.parents[2]
prod=t/'cl788_wayformer_ledger_stage_b'
a=prod/'PRODUCTION_BINDINGS_CL788.json'
v=json.loads(a.read_bytes())
def sha(b):return hashlib.sha256(b).hexdigest()
print('CL788',sha(a.read_bytes()),'expected d23bf8779ba17abb78f5b03f2d280d9eeec6dbdd9c1568ad01e7324566fd09ac')
for n in ['probe_142_launch_bindings_r2.sh','make_bindings.py','probe_142_sources.sh']:
 p=prod/n
 print(n,sha(p.read_bytes()))
 for i,line in enumerate(p.read_text('utf8').splitlines(),1):
  if re.search('RECORD|DISTRIBUTION |record_sha256',line):print(i,line)
print('package fields expected version and record_sha256 observed',collections.Counter(tuple(sorted(e)) for e in v['distributions'].values()))
for s,o in v['launch'].items():print(s,len(o['bound_import_sha256']),collections.Counter(k.split('/')[0] for k in o['bound_import_sha256']))
pin={x['record_sha256']:k for k,x in v['distributions'].items()}
exclude=re.compile(r'(?i)ssh.*log|__pycache__|\.git|truth|labels?|held.?out|holdout|sealed|score|formal_read|d2b|postfit|cl1019|synthetic|fit_results|predictions?|cache[0-9]|transfer41|wait41|cl1134_xhost|targets|\.ckpt|\.h5|\.np[yz]|\.parquet|\.pkl|\.pickle|\.bin$')
env=re.compile(r'(?i)env|dist.info|package|production_bind|launch_bind|version|install|requirements|pip[_-]|freeze|source|wheel|cuda|site.pack|import|record\b|\.whl$|metadata|runtime|manifest|bindings|\.tar(\.gz)?$')
token=re.compile(rb'(?i),sha256=[a-z0-9_-]{43},|nvidia[-_](?:cudnn|cuda|cublas|nccl|cusparse|cufft|curand|cusolver|nvjitlink)[-_]|(?:torch|numpy)/__init__\.py|(?:libtorch_cpu|libtorch_cuda)\.so|record_sha256')
counts=collections.Counter()
def examine(name,b):
 counts['read']+=1
 ha=sha(b)
 key=pin.get(sha(b.replace(b'\r\n',b'\n')))
 tags=sorted({x.decode() if not x.startswith(b',') else 'RECORD_ROW' for x in token.findall(b)})
 print('P1' if tags or key else 'background',name,ha,key or '-',tags,sep='\t',file=f)
 if tags or key:
  counts.update(tags)
  if key or set(tags)-{'record_sha256'}:print('candidate',name,key,tags)
def chosen(s):
 return not exclude.search(s) and (env.search(Path(s).name) or Path(s).suffix.lower() in ('.json','.txt','.tsv','.yaml','.yml','.csv','.toml','.log','.lock'))
with (q/'records/evidence51.tsv').open('x',encoding='utf8') as f:
 for root in [prod,t/'cl471_wayformer_training',t/'wayformer_posttraining_ports']:
  for path,dirs,names in os.walk(root):
   dirs[:]=[d for d in dirs if not exclude.search(d) and not (Path(path)/d).is_symlink()]
   for n in names:
    p=Path(path)/n
    s=p.relative_to(t).as_posix()
    if not chosen(s) or p.is_symlink():continue
    if p.stat().st_size>64*1024**2:
     print('size_skip',s);continue
    if n.endswith(('.tar','.tar.gz','.whl')):
     print('archive',s,sha(p.read_bytes()),file=f)
     counts['archive']+=1
     if n.endswith('.whl'):
      with zipfile.ZipFile(p) as z:
       for x in z.namelist():
        if x.endswith('/RECORD'):examine(s+'!'+x,z.read(x))
     else:
      with tarfile.open(p) as z:
       for x in z:
        if x.isfile() and chosen(x.name) and x.size<64*1024**2:examine(s+'!'+x.name,z.extractfile(x).read())
    elif p.is_file():examine(s,p.read_bytes())
print('expected production RECORD bytes for 12 distinct packages. Scope counts',counts)
