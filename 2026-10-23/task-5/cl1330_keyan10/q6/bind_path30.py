"""Assemble only the reviewed, non-live references for the existing Q6 operator."""
from pathlib import Path
import json,hashlib,os,sys
d=Path(__file__).resolve().parent
t=d.parents[1]
def read(rel,h):
    b=(t/rel).read_bytes()
    if hashlib.sha256(b).hexdigest()!=h:raise ValueError(rel)
    return b
g=json.loads(read('cl1330_keyan10/q6/desk_material.json','2e7acc27139d995692af0ef050bb311b7654450094692e3f3317767a70546483'))
old=g['evidence']['review']
review=[old[0].replace('03.tsv','04.tsv'),sys.argv[1]]
v=read(*review)
paths={'cl1330_keyan10/q6/dispatch_pc30_r2.py':'60d95e1e1497b3f9ea38ab87f0a29c460da3dba1e5c7724afdd833856ea16795',
       'cl1330_keyan10/q6/verify_cold30_r2.py':'61492c48a56a09c74ae1d89733ac63bd52f107d37759ae8336d0dab6bf59974a',
       'cl1330_hp_origin/site30/path_delta30_r2/dispatch_path30.py':'174e69a3495724af7508a39a3e6001eb3d745f112ea921d85416ff93301550e9'}
for name,h in paths.items():
    if h.encode() not in v:raise ValueError(name)
read(*old)
g['evidence']['review']=review
g['desktop'].update(paths)
g['desktop'][old[0]]=old[1]
g['desktop']['cl131_post_seed2_tools/phase_b/ssh_log/10184_10.4.42.241/stdout.txt']='5328d5834388537b2f926b2f2d90a1e46ba24db8e6bfa76787a6aed9b9823d7a'
g['desktop']['cl1330_keyan10/q6/SCHEDULE_241.md']='78831913cf5ee70254984b871c750591190cb2ff87f437fc84bdb004fa9a68b1'
for key,h in g['desktop'].items():read(key,h)
for pair in g['evidence'].values():read(*pair)
raw=json.dumps(g,sort_keys=True,allow_nan=False,separators=(',',':')).encode()
with (d/'desk_material_r2.json').open('xb') as f:
    f.write(raw)
    f.flush()
    os.fsync(f.fileno())
print(hashlib.sha256(raw).hexdigest(),len(g['desktop']),'static references only')
