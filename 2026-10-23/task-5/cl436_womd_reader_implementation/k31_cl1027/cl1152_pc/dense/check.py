"""PC synthetic only. Reference path uses the source enumerator and CL1084 SQLite decoder."""
import os
os.environ['CUDA_VISIBLE_DEVICES']=''
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[k]='1'
from pathlib import Path
import ast, hashlib, json, sqlite3, struct
from dataclasses import replace
import numpy as np
import derived as d
import ledger

HERE=Path(__file__).resolve().parent
OUT=HERE/'records'/'synthetic01'
P=HERE.parents[3]/'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/post_checkpoint_executor/work'
native,cache,hist=(OUT/x for x in ['windows.jsonl','cache.jsonl','k31_a.jsonl'])
seeds=(20261006,20261007,20261008)
sha=lambda b: hashlib.sha256(b).hexdigest()
# Independent synthetic sidecar convention. Real encoding to be taken from CL1153.
def key_digest(m,actions):
    return sha(b''.join(json.dumps([m['id'],m['slots'][0],20,label,used,outgoing,incoming],
                                   separators=(',',':')).encode()+b'\n'
                        for key,label,used,outgoing,incoming in actions))

def show(name,observed,expected):
    print(name,'observed',observed,'expected',expected,flush=True)
    assert observed==expected,name

def reject(reason, fn):
    try:fn()
    except ValueError as exc:show('negative',str(exc),reason)
    else:raise AssertionError('accepted '+reason)

def dump(path,rows):
    with path.open('x',encoding='utf8') as f:
        for r in rows:print(json.dumps(r),file=f)

def sources():
    actions=P/'shared_actions.py'
    code=P/'predict_ledger_r4.py'
    show('action generator',ledger.digest(actions),'36419fc0410243d129e1d4e4256e21ac088d70d78f62f9b28cf83f298ec7ab1a')
    show('DDL source',ledger.digest(code),'0142140e6022829f5380ae07eb05b68a8ed59d0b1685902bd6cab186d9c270b8')
    env={}
    exec(compile(actions.read_bytes(),str(actions),'exec'),env)
    ddl=tuple(n.value for n in ast.walk(ast.parse(code.read_text('utf-8-sig'))) if isinstance(n,ast.Constant)
              and isinstance(n.value,str) and n.value.startswith("CREATE TABLE"))
    show('schema matches',ddl==ledger.SCHEMA,True)
    return env['actions'],ddl,ledger.digest(actions),ledger.digest(code)

def fixture():
    a,c,h=[],[],[]
    for j,(w,n,l) in enumerate([('z',31,2),('b',2,0),('p',0,0),('a',31,1)]):
        slots=[100]+list(range(500,500-n,-1))
        outside=[990,740][:l]
        a.append(dict(window_id=w,scenario_id=w,anchor=20,sdc_id=100,pose=[-8.1+j,1.0,0.38],
                      roster=slots,outside=outside,actions=1+2*n+n*l))
        c.append(dict(window_id=w,scenario_id=w,status='cached',superset_index=20-j))
        fold=int(sha(('womd-fold-v1|'+w).encode()),16)%5
        h.append(dict(id=w,speed=j+1.,fold=fold,context=list(range(18)) if l else [0.]*18,
                      N=n+l,L=l,eligible_context=bool(l),history=dict(slot_ids=slots,cand_ids=outside)))
    dump(native,a);dump(cache,c[::-1]);dump(hist,h[2:]+h[:2])
    return a,h

def write_seed(seed,windows,spec):
    actions,ddl,act_sha,adapter=spec
    dbfile=OUT/(str(seed)+'.sqlite')
    payload=OUT/(str(seed)+'.bin')
    receipt=OUT/(str(seed)+'.json')
    ck=sha(str(seed).encode())
    meta=dict(ledger.FIXED,model='densetnt',seed=seed,checkpoint='fake',checkpoint_sha256=ck,
              action_table_sha256=ledger.digest(native),action_code_sha256=act_sha,
              adapter_sha256=adapter,rehearsal=True)
    con=sqlite3.connect(dbfile)
    for statement in ddl:con.execute(statement)
    con.executemany('INSERT INTO metadata VALUES (?,?)',[(k,json.dumps(v)) for k,v in meta.items()])
    idx=[];cursor=0
    with payload.open('xb') as f:
        for w in windows:
            first=cursor
            keys=hashlib.sha256()
            block=hashlib.sha256()
            for name,used,outgoing,incoming in actions(w):
                key=[w['window_id'],100,20,name,used,outgoing,incoming]
                keys.update((json.dumps(key,separators=(',',':'))+'\n').encode())
                vals=(np.arange(720,dtype='<f8')/70.1+cursor+0.1*(seed-20261006)).reshape(6,60,2)
                vals[:,30:]+=10000
                vals[3]=vals[2]
                s=np.array([-20.,-19.,-4.,-4.,-7.,-13.],dtype='<f8')
                top=2
                con.execute('INSERT INTO predictions VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)',
                    ('densetnt',seed,ck,key[0],100,20,name,json.dumps(used),outgoing,incoming,top,
                     vals.tobytes(),s.tobytes()))
                data=struct.pack('<IB',cursor,top)+b''.join(mode.tobytes()[:480] for mode in vals)+s.tobytes()
                f.write(data);block.update(data);cursor+=1
            idx.append(d.Window(key[0],first,cursor-first,keys.hexdigest(),block.hexdigest()))
    con.commit();con.close()
    dbsha=ledger.digest(dbfile)
    receipt.write_text(json.dumps(dict(meta,predictions=cursor,sqlite_bytes=dbfile.stat().st_size,
                                       prediction_sha256=dbsha)))
    return payload,receipt,d.Binding(seed,ck,adapter,act_sha,dbsha,dbfile.stat().st_size,ledger.digest(receipt),
                                    ledger.digest(payload),tuple(idx))

def compare(seed,book,binding):
    payload,receipt,pin=binding
    con,meta,total=ledger.open_db(OUT/(str(seed)+'.sqlite'),receipt,pin.receipt,native,'densetnt',seed,True)
    counts=dict.fromkeys(('S0','D','R','O'),0)
    try:
        for wid in ('p','a','b','z'):
            m=book.menu[wid]
            original=d.reader.prepare_scene(m,ledger.window(con,meta,m),d.DENSE)
            candidate=book.prepare(wid)
            assert len(candidate[0])==len(original[0])==m['actions']
            for i,(x,y) in enumerate(zip(original[0],candidate[0])):
                assert x[0]==y[0] and x[3]==y[3]==2 and all(x[j].tobytes()==y[j].tobytes() for j in [1,2])
                counts[x[0][0]]+=1
            for j in (1,2,3):assert np.array_equal(original[j],candidate[j])
            for k in ('geometry','log'):assert np.array_equal(original[4][k],candidate[4][k])
            if m['outside']:
                full=book.geometry[wid]
                assert full['geometry'].shape==(29,) and full['log'].shape==(36,)
                assert np.allclose(full['log'][21:27],np.exp(original[0][0][2])/np.exp(original[0][0][2]).sum(),
                                   rtol=1e-14,atol=0) and full['log'][27]==0
            ref=np.array([(x-original[1])@original[2] for k,x,s,t in original[0] if k[0]=='R']).reshape(-1,6,30,2)
            assert np.array_equal(ref,book.replacement6(wid))
    finally:con.close()
    show(str(seed)+' aligned SQLite/R9',counts,dict(S0=4,D=64,R=93,O=64))
    show(str(seed)+' eligible designs',sorted(book.geometry),['a','z'])
    show(str(seed)+' source and derived counts',(total,payload.stat().st_size),(225,225*2933))
    return book.geometry['a']['geometry'].tobytes()

def main():
    OUT.mkdir()
    spec=sources()
    windows,h=fixture()
    native_sha,cache_sha,hist_sha=map(ledger.digest,[native,cache,hist])
    menu=d.menus(native,cache,hist,native_sha,cache_sha,hist_sha,synthetic=True)
    inputs={s:write_seed(s,windows,spec) for s in seeds}
    def bind(x):return d.bind_three(menu,x,native_sha,key_digest,synthetic=True)
    books=bind(inputs)
    show('seed-specific S0 geometry',len({compare(s,books[s],inputs[s]) for s in seeds}),3)
    show('Dense log scores outside probability simplex accepted, first tie index',books[seeds[0]].window('z')[0][-1],2)
    path,rc,pin=inputs[seeds[0]]
    reject('three seeds',lambda:bind({seeds[0]:inputs[seeds[0]]}))
    reject('seed identity',lambda:bind(inputs|{seeds[0]:inputs[seeds[1]]}))
    def one(q=pin,f=path):return d.Derived(menu,f,rc,q,native_sha,key_digest,synthetic=True)
    reject('source receipt',lambda:one(replace(pin,receipt='0'*64)))
    reject('source identity',lambda:one(replace(pin,source_db='0'*64)))
    reject('payload hash',lambda:one(replace(pin,payload='0'*64)))
    reject('window order',lambda:one(replace(pin,windows=pin.windows[::-1])))
    reject('physical keys',lambda:one(replace(pin,windows=(replace(pin.windows[0],key_sha='0'*64),)+pin.windows[1:])))
    bits=path.read_bytes()
    short=OUT/'short.bin';short.write_bytes(bits[:-2933])
    reject('payload length',lambda:one(f=short))
    row=pin.windows[0]
    part=bits[:2933*row.count]
    def check(b):return d.decode_window(b,row,menu['z'],key_digest)
    reject('ordinal',lambda:check(part[2933:5866]+part[:2933]+part[5866:]))
    reject('first maximum',lambda:check(part[:4]+b'\x03'+part[5:]))
    reject('finite',lambda:check(part[:5]+struct.pack('<d',float('inf'))+part[13:]))
    reject('finite',lambda:check(part[:2885]+struct.pack('<d',float('nan'))+part[2893:]))
    sql=sqlite3.connect((OUT/(str(seeds[0])+'.sqlite')).resolve().as_uri()+'?mode=ro&immutable=1',uri=True)
    raw=sql.execute("SELECT xy60 FROM predictions WHERE window_id='z' AND action='S0'").fetchone()[0]
    sql.close()
    reject('source window bytes',lambda:check(part[:5]+raw[:2880]+part[2885:]))
    x=struct.unpack_from('<d',part,21)[0]
    reject('source window bytes',lambda:check(part[:21]+struct.pack('<d',np.float32(x))+part[29:]))
    h[0]['history']['slot_ids'][1:3]=reversed(h[0]['history']['slot_ids'][1:3])
    wrong=OUT/'wrong.jsonl';dump(wrong,h)
    reject('slot order',lambda:d.menus(native,cache,wrong,native_sha,cache_sha,ledger.digest(wrong),synthetic=True))
    show('home hypothetical exact gate',d.receive_budget(d.DEST,460_000_000_000),401_939_728_108)
    reject('home free',lambda:d.receive_budget(d.DEST,459_999_999_999))
    reject('destination',lambda:d.receive_budget('/mnt/evo',500_000_000_000))
    print('PASS PC SYNTHETIC ONLY. No server or label. Key encoding and receipt normalization await CL1153.')
if __name__=='__main__':main()
