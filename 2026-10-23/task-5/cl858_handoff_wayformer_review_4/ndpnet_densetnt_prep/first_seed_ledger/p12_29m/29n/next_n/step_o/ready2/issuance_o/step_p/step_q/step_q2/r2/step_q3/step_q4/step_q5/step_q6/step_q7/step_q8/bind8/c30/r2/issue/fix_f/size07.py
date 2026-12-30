from pathlib import Path,PurePosixPath
from hashlib import sha256
import json
D=Path(__file__).resolve().parent
W=D.parents[3]
T=W.parents[19]
def pinned(p,d):
    b=p.read_bytes()
    assert sha256(b).hexdigest()==d
    return b
m=json.loads(pinned(W/'ordinary30a.json','33ae51c3342e463395cd58f09188e155e08026135a3f29a9c1c7f3fe0a163672'))
name,d=m['bill']
files,dirs={},set()
for row in pinned(T/name,d).decode().splitlines():
    lane,stage,key,pin=row.split('\t')
    if lane!='software':continue
    dirs.update(PurePosixPath(key).parents)
    files[key]=len(pinned(T/key,pin))
assert len(files)==55
print('software observed',len(files),'expected 55. directories including root',len(dirs))
print('unit 4096 exact logical',sum(files.values()),'rounded file bytes',sum((n+4095)//4096*4096 for n in files.values()),'extra directory allowance one block each',4096*len(dirs),'nodes',len(files)+len(dirs))
print('new tree only. Independent admin charges include five slots and new attempt artifacts.')
