from pathlib import Path
import tarfile, hashlib,re
p=Path(__file__).resolve().parent
w=p.parent;d=w.parent;r=p/'records';a=p/'archives'
J='/mnt/wd/thsxw/n0_ndp08_139/'
P='/mnt/wd/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/'
V='/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/venv/lib/python3.10/site-packages/'
def sha(f): return hashlib.sha256(f.read_bytes()).hexdigest()
def hashes(f):return {l[66:]:l[:64] for l in f.read_text().splitlines() if re.match('^[0-9a-f]{64}  ',l)}
common=hashes(r/'common139.txt')
assert len(common)==3864 and common==hashes(d/'n0_entry/records/cl1201_common133_15103634')
env=hashes(r/'env133.sha256')
assert len(env)==12173
local=hashes(r/'localdeps.txt')
assert local['/mnt/wd/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python']=='181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'
rows={}
def insert(k,h,src,prev='ABSENT'):
 assert k not in rows and '\\' not in k and '\n' not in k
 rows[k]=(h,str(src),prev)
srcs={k:s for k,h,s in (l.split('\t') for l in (r/'pc_sources.tsv').read_text().splitlines())}
for line in (w/'base133.tsv').read_text().splitlines():
 k,h,m=line.split('\t');assert h==m
 insert(J+k,h,Path(srcs[k]).resolve() if k in srcs else str(Path('cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/post_checkpoint_executor/work/native_history_stream_v1.tar').resolve())+'#'+k)
assert len(rows)==5916
for k,h in env.items():insert(J+k,h,'133:'+V+k[5:])
for k,h in common.items():insert(P+k,h,'133:'+V+k,h)
for k,h in local.items():
 path=k if k.startswith('/') else P+k
 insert(path,h,'139:'+path,h)
pins={Path(k).name:h for k,h in hashes(w/'sums133').items()}
pins.update({'numerical139.sh':'8a69feb64681542390d2d711251e63c2b6a5934abf03b62c2e7e5c269c812f6c','read139.py':'96c70c38b4d775f547781a5237a7e3417bbc30e1786e72d54aae39de62076d62'})
jobs=[w/k for k in ['epoch32.ckpt','training_config.json','formal_s0_20261008.npz','formal_s0_20261008.json']]+[d/'ndp_n1zero118/code'/k for k in ['check_ndp.py','n0_ledger_r5.py']]+[d/'cl1180_n1zero243/lists/card_two.txt',p/'src/read139.py',p/'src/numerical139.sh']
for f in jobs:
 assert sha(f)==pins[f.name],f
 insert(J+'job/'+f.name,sha(f),f)
assert sha(a/'sources139.tar')=='dd7aeaeee1d71e6ff96376089a2703d203c110796229d07989fea4c40c5b7392'
with (r/'sums139').open('x',newline='\n') as out,(r/'origin139.tsv').open('x',newline='\n') as origin:
 for k,(h,s,b) in rows.items():
  print(h+'  '+k,file=out);print(k,h,s,b,sep='\t',file=origin)
with tarfile.open(a/'bundle139.tar','x') as t:
 t.add(r/'sums139','sums139');t.add(a/'sources139.tar','sources139.tar')
 for f in jobs:t.add(f,'job/'+f.name)
print(len(rows),sha(r/'sums139'),sha(a/'bundle139.tar'),(a/'bundle139.tar').stat().st_size)
