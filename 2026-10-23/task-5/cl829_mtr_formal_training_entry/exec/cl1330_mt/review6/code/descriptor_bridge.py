"""Pure transformation in the original domain. No opener or metadata collector.
The caller has verified the linked origin EXIT, CLOSED and PARENT. The input state
must be supplied under separate authority. A scalar commitment is never a state.
"""
import csv,io,stat
from pathlib import Path
from cpu_origin import pack,sha,spec,need
from metadata_only import SCOPE,PHYSICAL,source,fingerprint

PACKAGE='28a68fd2cfcbf6855a1fee674bbb5073cf59235edc0b2c0fd13d1ad5e892ce86'
RELEASE='f00cc746f58cbd00e48259875e5d3d5de84b41ee94346cfa34712dde1996b15c'
START='c8cb28e252711c7d0fbda3fe01f34c220f32df001b68e07fe6a3d54d76c5239c'
TABLES=('9bcc1d57cc7d5b704651687eb2eae8ba33bf601d972384db406d50621ed57600',
        'de1128a8f41fe98db3270e5487892eb228cf72044d51369217d21c99a02bcac2',
        '11a159e8ff7cfb1be64f942639c29f665acc766398bf5871e010b2f39ad7dada')

def project(start,closure,origin,tables,state):
    need(sha(pack(start))==START and start['metadata'] and start['role']=='origin')
    need(start['package']==closure['package']==PACKAGE and start['release']==RELEASE)
    need(start['run']==closure['run']=='MT-CL1308-a02' and start['host']=='newslab-server-241')
    need(sha(pack(closure))==origin and closure['exit']==0 and closure['inputs']==407)
    need(type(tables) is tuple and tuple(map(sha,tables))==TABLES)
    pins,rows,ids=(list(csv.DictReader(io.StringIO(b.decode('utf-8-sig')),delimiter='\t')) for b in tables)
    _,inputs=spec(pins,rows,ids)
    need(sha(pack({str(p):h for p,h in inputs.items()}))==start['scope']==SCOPE)
    need(sha(pack({str(source(p)):h for p,h in inputs.items()}))==start['physical']==PHYSICAL)
    need(type(state) is dict and len(state)==407 and set(state)==set(inputs))
    frozen={}
    nodes=set()
    for p in sorted(inputs):
        v=state[p]
        need(type(v) in (tuple,list) and len(v)==7 and all(type(i) is int for i in v))
        v=tuple(v)
        need(stat.S_ISREG(v[5]) and v[2]>0 and v[6]>0 and v[:2] not in nodes)
        nodes.add(v[:2])
        frozen[p]=v
    need(fingerprint(frozen)==start['metadata'])
    proofs={}
    for row in rows:
        rid=row['root_id']
        p=Path(row['train_mtr_241'])
        need(rid not in proofs and source(p)==p and p.name=='0.h5')
        need(inputs[p]==row['artifact'] and inputs[p.parent/'file_list.pkl']==row['file_list_sha'])
        need(inputs[p.parent.parent/'complete.json']==row['complete_sha'])
        proofs[rid]=dict(path=str(p),artifact=row['artifact'],complete=row['complete_sha'],
            file_list=row['file_list_sha'],origin=origin,descriptor=frozen[p][:5])
    need(len(proofs)==100)
    return proofs
