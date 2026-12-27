set -eu
umask 077
A=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203
export CUDA_VISIBLE_DEVICES=GPU-504f0769-b94e-4232-054b-4e32ae1ebbbb
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
export N0_MAIN_ENTRY="$A/entry" N0_SOURCES="$A/sources"
date -Is
nice -n 19 "$A/venv/bin/python" -B -u - "$A" <<'PY'
import sys,os,time,json,hashlib,sqlite3,subprocess,struct,math,gzip
from pathlib import Path as P
start=time.monotonic()
A=P(sys.argv[1]); J=P('/mnt/disk1/thsxw/cl1167_ndpnet_repeat243')
work=P('/mnt/disk1/thsxw/cl1279_version_s0')
cases=[["20261006","/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/ledger_ndpnet_20261006/predictions.sqlite","/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/ledger_ndpnet_20261006/receipt.json","c40360c86bda6c5d31efcc179f14af00b241176af9c2725c90bd0362ec265dd9","acf535295ab8535c826174e8bffb4393de57e02eaf60b7c045c273d4f0ef534b"],["20261007","/home/thsxw/ndpnet_densetnt_evalprep_20261203_s07_20261210/ledger_ndpnet_20261007/predictions.sqlite","/home/thsxw/ndpnet_densetnt_evalprep_20261203_s07_20261210/ledger_ndpnet_20261007/receipt.json","2d76c56ab7caee4bb34e91ec1c8f1c464432f41df9c0a7f830d398cbc4140f96","6bfadb0329ab2de0f7bb7417088b9bb65935e6c862760f9ae531cf6b12e33f8e"],["20261008","/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211/ledger_ndpnet_20261008/predictions.sqlite","/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211/ledger_ndpnet_20261008/receipt.json","3a19ff0f93e96840f3e074bbba69da40d1b88de57adfc728c8cfe50dca4d1dfb","91260117e385fa9890dec66427989df4972b29407c3b026cec5db7ed03477d17"]]
live={"/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/venv/bin/python":"badbe6a9bedb0a7c3ac0effa50119a7b55c20437fb921c67f871052f5d6467b9","/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/venv/pyvenv.cfg":"53467b25c279c8b93877e01077a0fd75b9b7144ce68fb7aaa8e806f28e8c2a40","/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/venv/lib/python3.10/site-packages/torch-2.8.0+cu128.dist-info/METADATA":"aad6db3dd1aeb1e9a59ab1143a372adba214646e6e8eb91c9e594d25b34c858c","/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/venv/lib/python3.10/site-packages/torch-2.8.0+cu128.dist-info/RECORD":"89acb00241d90df97269175d0ea3cea2f07c557e4ad5c95fb37beb55255df425","/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/venv/lib/python3.10/site-packages/torch-2.8.0+cu128.dist-info/INSTALLER":"ceebae7b8927a3227e5303cf5e0f1f7b34bb542ad7250ac03fbcde36ec2f1508","/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/venv/lib/python3.10/site-packages/torch/__init__.py":"2f0deb66d5dff6b9c02a62832c3bf3824c2ee031c462a3afeb9ca170466da5bf","/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/venv/lib/python3.10/site-packages/torch/version.py":"ba23e699ea8931779f14ccfcb3ed6dc67a14452d5e49ebd91875d418dba2a7f1","/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/venv/lib/python3.10/site-packages/torch/_C.cpython-310-x86_64-linux-gnu.so":"7ebf704b024577720e8ace3c37bfff24fc333c8796d8655911c2af74984a0169","/usr/lib/python3/dist-packages/torch-1.8.0a0+unknown.egg-info/PKG-INFO":"49d382122675ee65eed8b3b011366d4e26b3f3b5e48ead2eabc7b3d1632b60d8","/usr/lib/python3/dist-packages/torch/__init__.py":"023583ca72c5f04e37f035a2cd9500d70cd5c0c9ca4d6d8aec099f6fbd10ce16","/usr/lib/python3/dist-packages/torch/version.py":"908968c10f8f94251c4d9b79f380e1c714301c5324d2ae53cae8f174fb1bb7a5","/usr/lib/python3/dist-packages/torch/_C.cpython-310-x86_64-linux-gnu.so":"e1016c13ac20a55923d5344fe9358f6b07e385dada1f4b99a3515091ab9a0056","/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/venv/lib/python3.10/site-packages/torch_geometric/__init__.py":"e95da18598daad0ff7dbbf7687142b53f23d679dbadc174dfd9f1a0fcb440880","/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/venv/lib/python3.10/site-packages/torch_cluster/__init__.py":"da9818d671fe94521c408834e3706610453f61ed13533915ab29c485e161ecc0","/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/venv/lib/python3.10/site-packages/torch_scatter/__init__.py":"4851877b083c36d8d3ed66fb698f3377939a63ee260b90930bfca396a6f3dbd3","/usr/lib/python3/dist-packages/numpy/__init__.py":"02e54b39a5825a5eb95c74639b22593a8af816212f9bb1fdcb78f17112a5d27f"}
def mem():
 z=subprocess.check_output(['nvidia-smi','-i',os.environ['CUDA_VISIBLE_DEVICES'],'--query-gpu=memory.free','--format=csv,noheader,nounits'],text=True)
 print('free_mib',int(z))
 if int(z)<8000:raise SystemExit('occupied')
def sha(b):return hashlib.sha256(b).hexdigest()
def check(p,h):
 got=sha(p.read_bytes())
 print('MATCH' if h==got else 'STOP',p,h,got)
 if got!=h:raise SystemExit('sha')
def db(p):
 return sqlite3.connect('file:'+str(p)+'?mode=ro&immutable=1',uri=True)
def weights(k):return J/'weights'/k if k!='20261008' else P(str(A)+'_s08_20261211')/'weights'
if os.path.lexists(work):raise SystemExit('existing')
mem()
for p,h in live.items():check(P(p),h)
ep=J/'code/expected.json'; main=J/'code/n0_ledger_r4.py'
check(ep,'bbda643a361d19fb05ab9c121482e3995a2e2ad520ef547957454842499ae260')
e=json.loads(ep.read_bytes());check(main,e['entry_r4'])
d='/home/thsxw/ndp_hours118_20261211/'
sources={A/p[len(d):]:h for p,h in e['absolute'].items() if p.startswith(d)}
assert len(sources)==56 and not (A/'sources/deps').exists()
for p,h in sources.items():check(p,h)
inp=A/'native_v1';tab=inp/'windows.jsonl';check(tab,e['table_sha256'])
rows=[json.loads(line) for line in tab.read_text().splitlines()[:8]]
assert len({r['window_id'] for r in rows})==8
for i,r in enumerate(rows):
 got=sha(gzip.decompress((inp/r['payload']).read_bytes()))
 assert got==r['payload_sha256']
 print('HISTORY',i,got)
for k,ref,rp,rh,wh in cases:
 check(P(rp),rh);check(weights(k)/'epoch32.ckpt',wh)
 assert wh==e['ndpnet'][k]['sha256']
 ck=P(e['ndpnet'][k]['path'])
 check(weights(k)/'training_config.json',e['absolute'][str(ck.parent/'training_config.json')])
 q=db(ref)
 m={a:json.loads(b) for a,b in q.execute('SELECT key,value FROM metadata')}
 assert m['seed']==int(k) and m['model']=='ndpnet' and m['rehearsal']==False and m['checkpoint_sha256']==wh and m['action_table_sha256']==e['table_sha256']
 q.close()
work.mkdir(mode=0o700)
for n in ['TMPDIR','XDG_CACHE_HOME','XDG_CONFIG_HOME','MPLCONFIGDIR','TORCH_HOME','CUDA_CACHE_PATH']: os.environ[n]=str(work)
lst=work/'eight.txt'
with lst.open('x') as f:
 for r in rows:print(r['window_id'],file=f)
print('FIRST8',sha(lst.read_bytes()))
run="""import sys,runpy
sys.argv=sys.argv[1:]
runpy.run_path(sys.argv[0],run_name='__main__')
import torch,numpy
print('RUNTIME',torch.__file__,torch.__version__,torch.version.cuda,torch.backends.cudnn.version(),numpy.__version__,torch.get_float32_matmul_precision(),torch.backends.cudnn.deterministic,torch.are_deterministic_algorithms_enabled(),torch.backends.cudnn.benchmark)
"""
for k,ref,rp,rh,wh in cases:
 mem(); out=work/k; t=time.monotonic()
 subprocess.run([sys.executable,'-B','-c',run,str(main),'--model','ndpnet','--seed',k,'--checkpoint',str(weights(k)/'epoch32.ckpt'),'--inputs',str(inp),'--output',str(out),'--arms','S0:0','--windows',str(lst),'--device','cuda:0'],check=True)
 q=db(ref); u=db(out/'S0_0.sqlite')
 assert u.execute('select count(*) from rows').fetchone()[0]==8
 for i,r in enumerate(rows):
  w=r['window_id']
  (a,)=q.execute("SELECT top_index,xy60,scores FROM predictions WHERE window_id=? AND action='S0'",(w,)).fetchall()
  (b,)=u.execute("SELECT top_index,xy30,scores FROM rows WHERE window_id=? AND key='S0'",(w,)).fetchall()
  x=b''.join(a[1][j*960:j*960+480] for j in range(6))
  def unpack(v,n):return struct.unpack('<%dd'%n,v)
  def diff(v,y,n):return max(abs(i-j) for i,j in zip(unpack(v,n),unpack(y,n)))
  dx=diff(x,b[1],360); ds=diff(a[2],b[2],6); assert math.isfinite(dx+ds)
  top=int(a[0])
  def avg(x):
   v=unpack(x,360)[60*top:60*(top+1)]
   return v
  shift=sum(math.hypot(z,h) for z,h in zip(*[iter([p-g for p,g in zip(avg(x),avg(b[1]))])]*2))/30 if a[0]==b[0] else None
  print('S0',k,i,int(x==b[1]),int(a[2]==b[2]),int(a[0]!=b[0]),dx,ds,shift)
 q.close();u.close();print('DONE',k,time.monotonic()-t)
print('END',time.monotonic()-start)
PY
