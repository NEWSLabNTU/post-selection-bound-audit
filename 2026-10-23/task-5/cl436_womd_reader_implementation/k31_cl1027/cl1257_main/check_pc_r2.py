"""Reuse the archived CL1114 run03 fixtures. Stop at the exact scoring input."""
from pathlib import Path
from contextlib import ExitStack
import json,sys
import numpy as np
import main_candidate_r2 as h
import r9_input as a
from r9_input import eq,need,sha
HERE=Path(__file__).resolve().parent

def deny(call,expected):
    try:call()
    except ValueError as ex:observed=str(ex)
    else:observed='accepted'
    eq('negative',observed,expected)

def run(name):
    root=h.H/'records'/('run03_'+name)
    cfg=json.loads((root/(name+'.json')).read_bytes())
    need(cfg['model']==name and cfg['scope']=='synthetic','fixture')
    native,cache,history=[root/k for k in ('native.jsonl','cache.jsonl','features.jsonl')]
    for path,k in zip((native,cache,history),('roster','cache_sha','features_sha')):
        eq(k,a.r.digest(path),cfg[k])
    menu,ordered=a.roster(native,cache,history)
    eq('fold order',h.identity([[m['id'],h.common.fold_of(m['id'])] for m in ordered]),cfg['folds'])
    refs={}
    dbs={}
    dst=HERE/'records'/(name+'_r2')
    dst.mkdir()
    with ExitStack() as stack:
        for seed in a.SEEDS:
            b=cfg['ledgers'][str(seed)]
            sub=root/(name+str(seed))
            db,meta,n=h.l.open_db(sub/'predictions.sqlite',sub/'receipt.json',b['receipt_sha'],native,name.lower(),seed,True)
            stack.callback(db.close)
            refs[seed]=db,meta
            ck=b['checkpoint']
            a.verify_seed(seed,meta['seed'],meta['checkpoint_sha256'],ck)
            path=dst/(str(seed)+'.bin')
            index=[]
            start=0
            with path.open('xb') as f:
                for m in menu.values():
                    buf=bytearray()
                    for j,(key,xy,q,top) in enumerate(h.l.window(db,meta,m)):
                        buf+=int(start+j).to_bytes(4,'little')+bytes([top])+xy.tobytes()+q.tobytes()
                    index.append((m['id'],start,m['actions'],a.key_hash(m,seed,name,ck,start),sha(buf)))
                    f.write(buf)
                    start+=m['actions']
            stream=a.Stream(name,seed,path,ck,index)
            pin=a.r.digest(path)
            rows,count,_=stream.scan(menu,True,pin)
            eq('rows eligible', [rows,count],[n,20])
            dbs[seed]=stream,b
            if seed==20261007 and name=='NDPNet':
                m=next(iter(menu.values()))
                with path.open('rb') as f:raw=f.read(m['actions']*2933)
                deny(lambda:a.verify_pair(pin,('a' if pin[0]!='a' else 'b')+pin[1:]),'A1 manifest')
                deny(lambda:a.verify_size(path.stat().st_size-2933,n),'A2 span')
                deny(lambda:a.block(raw[2933:5866]+raw[:2933]+raw[5866:],m,0,name),'A3 ordinal')
                deny(lambda:a.block(raw[:4]+bytes([(raw[4]+1)%6])+raw[5:],m,0,name),'A4 first max')
                deny(lambda:a.verify_seed(seed,a.SEEDS[0],dbs[a.SEEDS[0]][0].checkpoint,ck),'A5 seed/checkpoint')
        def compare(seed,m,pack):
            db,meta=refs[seed]
            expected=h.r.prepare_scene(m,h.l.window(db,meta,m),h.r.MODELS[name])
            need(len(expected[0])==len(pack[0]),'rows')
            for (k,x,q,t),(l,y,s,u) in zip(expected[0],pack[0]):
                need(k==l and t==u and x.tobytes()==y.tobytes() and q.tobytes()==s.tobytes(),'raw paths')
            rows=pack[0]
            z=dict(xy=rows[0][1],scores=rows[0][2],top=rows[0][3])
            native0,X=a.inputs(m,z,name)
            need(pack[3].tobytes()==expected[3].tobytes()==native0.tobytes(),'S0')
            for v in expected[4]:
                need(expected[4][v].tobytes()==pack[4][v].tobytes()==X[v].tobytes(),'F0')
        eq('staged '+name,h.execute(cfg,h.identity(cfg),None,None,fixture=(dbs,compare)),7500)
        print('PASS',name,'CL1114 run03 bytes, F0, physical and folds, no provider')
for name in ('DenseTNT','NDPNet'):run(name)
