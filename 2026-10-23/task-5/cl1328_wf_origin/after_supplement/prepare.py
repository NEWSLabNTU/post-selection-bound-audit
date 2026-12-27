# Offline, public administrative inputs only. No authority to open a set.
import ast,csv,hashlib,io,json,zipfile
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
G='cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/'
W='cl1328_keyan10/wf/cpu28/wf24/'
GEN=[G+s for s in ('handover/make_p7g_release.py','cl1058/make_later_release.py','cl1162_home/make_later_release.py')]
A='cl1304_keyan10_execution/wayformer/ADMIN39.tsv'
Z=W+'WF21_tree.zip'
S=W+'WF21_static.json'
PINS={A:'43e386983d1903321143ff33bb1ec913ab37adec7745a00c7fde7a5f3584409c',
Z:'eb3acc7df12c3aecb36641156a791922e5615cbbaa0489c70e029b717cd60871',
S:'e6cca625793a10950f5b59f6fc5f538a59d3fbdec756b6b63d1332fda10be988',
GEN[0]:'bd671a830b8a0c3ebff3dd61477b0579d4b5a8619879a8f860ee6c7b43072217',
GEN[1]:'0c81a4133bc560e6925c3df2d79e24f3af521b66ebc55422f0419c4895ff8cb2',
GEN[2]:'ae5bf8bb7f59dc3d9dbeecee3ccb17f606af4dee99ad9a3ce8c371ab5ab19a4a',
G+'p7g/noise_wf.py':'65b7112a6727a4b94e31713c45d11fe128e5d452547c161c1b808fff046b1b01',
G+'p7g/cl807_wayformer_noise_production/code/cl807_forward.py':'2bcc7ed73f4bfa4d6159f85c401b1c73db6e2b42607bf84df89f4ede2ca51d5d',
'cl1308_keyan10/wf/MODULE_WOMD_v0_6_CL1308.txt':'b1b5bb208f0feebc1deaf5f7c111f4674e847975bbb191195b93c988abd968ca'}
def need(ok):
    if not ok: raise ValueError('unverified administrative binding')
def read(p):
    b=(ROOT/p).read_bytes()
    need(hashlib.sha256(b).hexdigest()==PINS[p])
    return b
def check_ranks(lexical,store):
    # Aligned columns from wf16.same_pass.wf_roster, in source order.
    # Never sort independently, never translate the RNG ordinal after production.
    for v,n in ((lexical,5867),(store,5858)):
        need(len(v)==5858 and all(type(i) is int and 0<=i<n for i in v) and len(set(v))==5858)
    need(tuple(lexical)==tuple(store))
    return 'RANK_EQUAL_ONLY'
def route(rows,pins,orders):
    seals=[r['seal_printed_sha256'] for r in rows]
    need(len(rows)==len(set(seals))==39 and seals==pins)
    result=[]
    for s in (6,7,8):
        seg={}
        for r in rows:
            if r['seed']!=str(s): continue
            k=(r['segment'],int(r['phase_number']))
            need(k not in seg and r['rc']=='0' and r['sealed']=='True')
            seg[k]=r['seal_printed_sha256']
        z=int(s==6)
        need(len(seg)==13)
        order=orders[s]
        need(order==[('N1',0),('N1b',0),('N2',0),('N2',1)]+[(m,i) for i in (1,2,3) for m in ('N1','N1b')])
        def pin(k,i):
            need((k,i) in seg)
            return seg[k,i]
        for j,(m,i) in enumerate(order):
            phase=z+1+j
            result.append(dict(seed=20261000+s,read=2 if j<4 else 3,phase=phase,method=m,
                experiment={'N1':1,'N1b':3,'N2':2}[m],amplitude_index=i,
                amplitude_m=((.01,.1) if m=='N2' else (.1,.3,1.,3.))[i],
                positive=pin('positive',phase),zero=pin('zero_gates',z),
                reference=pin('reference',0),actions=pin('actions',0)))
    return result
def sources():
    b={p:read(p) for p in PINS}
    with zipfile.ZipFile(io.BytesIO(b[Z])) as z: need(z.read('admin/ADMIN39.tsv')==b[A])
    orders={}
    for s,p in enumerate(GEN,6):
        node,=[n for n in ast.parse(b[p]).body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None)=='ORDER']
        orders[s]=ast.literal_eval(node.value)
    return list(csv.DictReader(io.StringIO(b[A].decode()),delimiter=chr(9))),json.loads(b[S])['p7'],orders
if __name__=='__main__':
    out=dict(status='HOLD',downstream_release=False,inputs=PINS,printed_seals_only=route(*sources()),
        pending=['rank equivalence and scope','resolved paths and verified roots','P/T/U/K and R/V investigations',
                 'independent review and purpose-specific grants','read 3 joins approved read 2 digest only'])
    with (HERE/'routes.json').open('x',encoding='ascii') as f:json.dump(out,f,indent=2)
