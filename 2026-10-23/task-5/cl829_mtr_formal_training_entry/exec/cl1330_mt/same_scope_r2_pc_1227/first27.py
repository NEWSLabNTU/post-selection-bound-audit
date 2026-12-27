"""MTR-F, PC review only. No transports or data paths. Caller authenticates the
existing roster, HANDed receipts, allowed columns and held exclusions separately.
Only aggregate() below may cross the in-process, private boundary."""
import ast,csv,io,math,re,json
from types import SimpleNamespace
from hashlib import sha256
from pathlib import Path
import numpy as np
PINS={"19":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\common41.py","afab1e9e5a995001cfb6a81224ee7d52bb3c773e1ad1a5ce4e766ef8522b6c38"],"21":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\mtr_parent29.py","d3b6f1c37ef4b74a9b8a5236f5b22a8d4c991f140a220a1c1ed90861738bd2e4"],"335":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\fit29\\dual.py","0f6c503067c2e9e82c1621e43816efcfaa1ca060cd946bc8a8b0ca697304a66e"],"505":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\postjoint_pc_1227\\post27.py","527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af"],"1252":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\fit29\\joint.py","88ae5337070ce4e95147db974fd5c5c947de61fc07ac90ff0e9bb9be89f83d14"],"13004":["cl1329_keyan11\\b2_1226\\b2_item4_03.py","890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30"],"13043":["cl1329_keyan11\\deep_1225\\deep_02.py","72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2"]}
def check(ok,code):
    if not ok:raise ValueError(code)
def original(num,names):
    rel,pin=PINS[str(num)]
    path=Path(__file__).resolve().parents[4]/rel
    raw=path.read_bytes()
    check(sha256(raw).hexdigest()==pin,'code-pin')
    env=dict(np=np,math=math,re=re,json=json,sha256=sha256,csv=csv,StringIO=io.StringIO)
    use=[]
    for v in ast.parse(raw).body:
        if isinstance(v,(ast.ClassDef,ast.FunctionDef)) and v.name in names:
            use.append(v)
        if isinstance(v,ast.Assign) and len(v.targets)==1 and isinstance(v.targets[0],ast.Name):
            name=v.targets[0].id
            if name in names:env[name]=ast.literal_eval(v.value)
    exec(compile(ast.Module(body=use,type_ignores=[]),str(path),'exec'),env)
    return SimpleNamespace(**{name:env[name] for name in names})
P=original(505,'Stop need digest pin array bit matrix_proof unique latest decode'.split())
C=original(19,['registered'])
J=original(1252,['need','band'])
D=original(13043,['CHUNK_ROWS','draw_means','strict_band','ding'])
TEN=original(13004,['TEN']).TEN
COLS=original(335,['COLUMNS']).COLUMNS
GRADED=original(21,['GRADED']).GRADED
SEEDS=(20261006,20261007,20261008)
MAIN='c40f857ffad0db9efbd6a69c892c5db57cca52cb8bf70e8156d227a3d713573b'
S,N,G='S|F0','N6|F0','CG|F0'
FAMILY=(S,*TEN)
ST,AC,PR='F_statistics','F_acted','F_product'
def read_w2(primary):
    head=['line','member','unit']+[k+x for k in COLS for x in ('_mm','_lower_mm','_upper_mm')]
    head+=['state_'+k for k in GRADED]+['Delta_mm','m_mm']
    a=list(csv.reader(io.StringIO(primary.decode('utf8')),delimiter='\t',strict=True))
    check(len(a)==5 and a[0]==head,'eight-columns')
    rows=[]
    start=head.index('W2_mm')
    for member,row in zip((*map(str,SEEDS),'joint'),a[1:]):
        check(row[:3]==['MTR-F',member,'mm'] and len(row)==len(head),'primary-member')
        parts=row[start:start+3]
        check(all(math.isfinite(float(v)) and v==repr(float(v)) for v in parts),'raw-cell')
        rows.append(tuple(float(v).hex() for v in parts))
    return tuple(rows)

def unpack(auth,buffers,prefix):
    n=auth['n']
    check(tuple(auth['passers'])==SEEDS and tuple(auth['handed'])==SEEDS and tuple(buffers)==SEEDS,'roster')
    check(P.pin(auth['index']) and P.pin(auth['order_sha256']),'roster-pins')
    rows=[]
    for seed in SEEDS:
        state=auth['handed'][seed]
        receipts=state['receipts']
        check(state['seed']==seed and state['index']==auth['index'] and P.pin(receipts['F']),'seed')
        names=[P.latest(receipts,key) for key in (ST,AC,PR)]
        check(set(buffers[seed])==set(names),'final-members')
        # External whitelist is independent of the observed vector values.
        allowed=tuple(auth['available'][seed])
        check(allowed==tuple(k for k in FAMILY if k in allowed) and {S,N}<=set(allowed),'anchor-columns')
        parts=[]
        for name,cols in zip(names,(('baseline',*allowed),('replaceable',*allowed),('W2',))):
            h,x=P.decode(buffers[seed][name],name,receipts[name],seed,cols,n)
            check(h['source']==receipts['F'] and h['index']==auth['index'] and h['gate']['pass'] is True,'origin')
            parts.append((h,x))
        (h,t),(j,v),(p,w)=parts
        check(h['gate']==j['gate']==p['gate'] and h['unit']=='mm' and
              j['order_sha256']==auth['order_sha256'],'order-gate')
        r=h['table']['resampling']
        check(r['replicates']==2000 and r['indices_sha256']==prefix and r['scenarios']==n,'prefix')
        own=P.bit(v['replaceable'],n)
        check(not rows or np.array_equal(own,rows[0].own),'support-order')
        acted={k:P.bit(v[k],n) for k in allowed}
        for k,on in acted.items():
            check(not np.any(on&~own) and np.array_equal(t[k][~on],t['baseline'][~on]),'closed')
            check(j['counts'][k]==dict(acted=int(on.sum()),abstained=int((own&~on).sum()),
                                       not_replaceable=int((~own).sum())),'counts')
        if 'C|F0' in acted:check(np.array_equal(acted['C|F0'],own),'plain')
        if 'M1' in acted:check(np.array_equal(acted['M1'],acted[N]),'m1')
        check(np.array_equal(w['W2'],t[S]-t[N]),'W2-columns')
        rows.append(SimpleNamespace(seed=seed,own=own,acted=acted,t=t,w=w['W2'],h=h))
    return rows

def anchor(rows,M,primary):
    want=read_w2(primary)
    per=[r.w for r in rows]
    # joint.summarize L43-51, dual L70-74, never mean of per-seed intervals.
    got=tuple(tuple(float(v).hex() for v in J.band(x,M))
              for x in [*per,np.mean(per,axis=0)])
    check(got==want,'W2-bits')
    return got

def pair_vectors(rows,M,arms):
    total={k:np.mean(np.stack([r.t[k] for r in rows]),axis=0) for k in (S,*arms)}
    d={k:total[S]-total[k] for k in arms}
    check(all(np.isfinite(x).all() for x in d.values()),'pair-finite')
    masks={'all':np.ones(M.shape[1],bool),'own':rows[0].own}
    keys=[(sup,k) for sup,u in masks.items() if u.sum()>4 for k in arms]
    cells={}
    if keys:
        xs=[np.where(masks[sup],d[k],np.nan) for sup,k in keys]
        bs=D.draw_means(M,np.column_stack(xs))
        for i,key in enumerate(keys):
            draws=bs[:,i]
            cells[key]=(float(np.nanmean(xs[i])),D.strict_band(draws),draws)
    return masks,cells

def _prepare(auth,buffers,primary,M):
    n=auth['n']
    check(type(n) is int and 4<n<=32768,'n')
    prefix=P.matrix_proof(M,n)
    rows=unpack(auth,buffers,prefix)
    arms=tuple(k for k in TEN if all(k in r.acted for r in rows))
    gap={k:[r.seed for r in rows if k not in r.acted] for k in TEN if k not in arms}
    bits=anchor(rows,M,primary)
    masks,cells=pair_vectors(rows,M,arms)
    first=dict(support='all',contrast='S|F0-CG|F0',unit='mm',n=n,point=None,ordinary95=None)
    if G in arms:
        p,b,_=cells['all',G]
        check(b is not None,'all-CG-undefined')
        first.update(point=p,ordinary95=b)
    else:first.update(missing_at=gap[G])
    return SimpleNamespace(first=first,rows=rows,masks=masks,arms=arms,missing=gap,
                           bits=bits,cells=cells)

def aggregate(auth,buffers,primary,extend=None):
    """Only for a subsequent approved, authenticated call. Never accepts a path."""
    check(auth['n']==5858 and type(primary) is bytes and P.digest(primary)==MAIN,'prior-primary')
    check(auth['all_held_excluded'] is True and auth['missing_verified'] is True,'prior-review')
    q=_prepare(auth,buffers,primary,C.registered(auth['n']))
    result=dict(first=q.first,W2_bitwise=True,available=q.arms,missing=q.missing)
    if extend is not None:result['tables']=extend(q)
    return result
