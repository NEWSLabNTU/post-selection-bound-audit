"""29Q checks the new in-memory loan only. No actual custodian, files of data, or dispatch."""
from pathlib import Path
from contextlib import redirect_stderr, redirect_stdout
from dataclasses import replace
from hashlib import sha256
from io import BytesIO
import importlib, json, sys, traceback

D = Path(__file__).resolve().parent
T = D.parents[3]
PROGRAMS = [
 [
  1630,
  "cl1329_keyan11/b2_1226/null_core.py",
  "0cdba311b797362a43d70110a53c72cf0468a1aaecf999078e4c6a4380b3ebe6"
 ],
 [
  1641,
  "cl1329_keyan11/aux_28i/aux_i.py",
  "b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d"
 ],
 [
  1714,
  "cl1329_keyan11/aux_28i_key/aux_i_key.py",
  "125b82840ba47b5e19b8c41662f1c2d5951db21c70798c82970428a7d61e6dfd"
 ],
 [
  1937,
  "cl1329_keyan11/aux_nd_28j/cells_j.py",
  "8a01bf3f1f27059ad9cd60c35b520d67763ab5daf7e9cd01727ed2ce356b4825"
 ],
 [
  1939,
  "cl1329_keyan11/aux_nd_28j/reuse_j.py",
  "1c9395538b0e3777ae27cdc7b37aeaa62680154b0364e581a4d453aa150853a0"
 ],
 [
  2441,
  "cl1329_keyan11/aux_nd_28k/cell_k.py",
  "3f559c49fd04d6a78706f9e90e926a779ba7b8c3fef506373038601ca86c0cea"
 ],
 [
  3988,
  "cl1329_keyan11/aux_29m_a24/a24_m.py",
  "ad0811a118e97030bc5a90d8bb6abd40abd9934eb6346adf2031dc7cf48e7702"
 ],
 [
  5123,
  "cl1329_keyan11/aux_nd_28k_pass/one_pass_k.py",
  "fe0e0479c1818d461e14b99e179bdf5ab442fc9530a947c8247959ef40364b0c"
 ],
 [
  5251,
  "cl1329_keyan11/aux_29l/entry29l.py",
  "fbbb897f5dd741dbe5716b3ae1bfd7f833d9787ec6a1371b3072a0c163bbc55a"
 ],
 [
  5411,
  "cl1329_keyan11/aux_29l_site/axis_nd.py",
  "3508efe3b18b1c30384c01a2570ffc3524cddb5a6d237052afe4a1461dc8cac4"
 ],
 [
  7410,
  "cl1328_wf_origin/aux_29l_envelope/step_p/wf_a24_p.py",
  "59704c03cc865d0843e5198dd8de0dadf03585d3d6a6ecca47b62127ce8462c5"
 ],
 [
  7509,
  "cl1328_wf_origin/aux_29l_envelope/step_p/step_q/join_wf_q.py",
  "db24cfe3cca1bb0c1e5f49a95d6988fe9b92150220e76a4601c446fe3486afe6"
 ]
]
ANCHOR = [7159,"cl1328_wf_origin/p12_29h/records/anchor.txt","59167382bf8c428256d2ca4fac1588419ee2eb1b6213c9a1b635e3a9da3065cc"]


def ck(name, observed, expected):
    print(name, 'observed', observed, 'expected', expected, flush=True)
    if observed != expected:
        raise AssertionError(name)


def digest(body):
    return sha256(body).hexdigest()


def main():
    import numpy as np
    lock=(D/'LOCK_Q24.tsv').read_text(encoding='utf-8').splitlines()
    ck('software map',lock[1:],['C%d\t%s\t%s'%tuple(rec) for rec in PROGRAMS])
    for _,rel,pin in PROGRAMS:
        f=T/rel
        ck('before '+f.name,digest(f.read_bytes()),pin)
        sys.path.insert(0,str(f.parent))
    for _,rel,_ in PROGRAMS:
        f=T/rel
        mod=importlib.import_module(f.stem)
        ck('import '+f.name,Path(mod.__file__).resolve()==f.resolve(),True)
    import join_wf_q as q
    m=q.m
    a=(T/ANCHOR[1]).read_bytes()
    ck('static software source',digest(a),ANCHOR[2])
    line=a.decode('utf-8-sig').splitlines()[30]
    ck('software composition only',line.split()[-1]==q.NOMINATION,True)

    keys=('u','b','a')
    order=m.axis_nd.ordered_sha(keys)
    axis={'scheme':'nd-key-rank-v1','ordered_sha':order,'rank':[2,1,0]}
    draws=np.tile(np.array([[0,1,1],[2,0,0]],dtype='<i8'),(10000,1))
    draws.flags.writeable=False
    full=digest(draws.tobytes())
    prefix=digest(draws[:2000].tobytes())
    pins={seed+'wf':(17,digest(seed.encode()),(1,int(seed),17,2,3)) for seed in q.SEEDS}
    version=digest(json.dumps(pins,sort_keys=True,separators=(',',':')).encode()+b'\n')
    expected=m.entry29l.Header('synthetic-Q','Wayformer',version,order,full,
                 q.SEEDS,(True,)*3,tuple(range(20000)),draws,keys)
    f_order=('a','u','b')
    menus={}
    refs={k:digest(k.encode()) for k in ('a','b')}
    pos=((0,'S0',-1,-1),)+tuple((32+i,'R',i+1,0) for i in range(31))
    packed={}
    for key in keys:
        active=key!='u'
        w=m.Window(key,m.cell_k.fold_of(key),active,31 if active else 5,
                   int(active),63 if active else 6,'menu-'+key)
        j=None
        if active:
            j=np.full(63,10.,dtype='<f8')
            j[62]-={'a':3.,'b':1.}[key]
            j.flags.writeable=False
        menus[key]=w,j
    cache=digest(b'toy-cache')
    layout=('cl787-ledger-v1','formal',128,'full',31,32,'Wayformer',150)
    pieces=[]
    for index,seed in enumerate(q.SEEDS):
        f_commit=tuple(digest((s+seed).encode()) for s in ('h','i','c'))+(cache,)
        f_rows=[]
        for ordinal,key in enumerate(f_order):
            if key=='u':
                continue
            xyz=np.zeros((63,6,60,5),dtype='<f4')
            xyz[62,0,:30,0]=1+index+int(key=='a')
            prob=np.zeros((63,6),dtype='<f4')
            prob[:,0]=1.
            buf=BytesIO()
            np.savez(buf,trajectory=xyz,probability=prob,top1=np.zeros(63,dtype='<i2'))
            raw=buf.getvalue()
            packed[seed,refs[key]+'.npz']=raw
            f_rows.append((ordinal,key,refs[key],'menu-'+key,63,digest(raw)))
        j_order=keys[index:]+keys[:index]
        pieces.append(q.Seed(int(seed),int(seed),True,(full,prefix),pins[seed+'wf'],
               'fiction-'+seed,f_commit,f_commit+(f_commit[0],),layout,
               tuple(menus[k] for k in j_order),tuple(f_rows)))
    calls=[]
    def physical(seed,i):
        k=f_order[i]
        calls.append(('pos',seed,i))
        return k,refs.get(k,''),'menu-'+k,pos
    def take(seed,member):
        calls.append(('take',seed,member))
        return packed[seed,member]
    held=q.Held(expected.batch,digest(b'fiction'),cache,axis,draws,2,tuple(pieces),physical,take)

    # A small case cannot authenticate a production cohort or the software nomination.
    # Only the unscaled join and the original statistics are under test here.
    link=q._Holder(expected,held)
    out=q.p._join(expected,link.source,link.scope,link)
    link.finish()
    trace=[event for s in q.SEEDS for i,k in ((2,'b'),(0,'a'))
           for event in (('pos',s,i),('take',s,refs[k]+'.npz'))]
    ck('original ordinals and exact six transfers',calls==trace,True)
    ck('transfers',len(calls)//2,6)
    ck('retained denominator',out['n'],2)
    ck('point',out['greedy']['point'],2.)
    ck('axis-weighted endpoints',out['greedy']['A95'],(1.,3.))

    def refused(label,change,why,route=False):
        calls.clear()
        try:
            loan=q._Holder(expected,replace(held,seeds=change))
            if route:
                loan.bind_once(expected,loan.source,loan.scope)
                loan.route(q.SEEDS[0],'b')
        except ValueError as e:
            result=str(e)
        else:
            result='accepted'
        ck(label,result,why)
        ck(label+' F payloads',sum(t[0]=='take' for t in calls),0)
    x,y,z=pieces
    refused('F number',(replace(x,f_number=y.number),y,z),'seed-gate')
    a,b=y.members
    wrong=a[:2]+(digest(b'different'),)+a[3:]
    refused('second seed member',(x,replace(y,members=(wrong,b)),z),'seed-member')
    a,b=x.members
    refused('original ordinal',(replace(x,members=(a,(1,)+b[1:])),y,z),'ordinal',True)
    refused('commitment',(replace(x,observed=(digest(b'other'),)+x.observed[1:]),y,z),'F-commit')
    try:
        q._check_origin(held)
    except ValueError as exc:
        reason=str(exc)
    else:
        reason='accepted'
    ck('fictional nomination cannot authenticate',reason,'F-nomination')
    for _,rel,pin in PROGRAMS:
        ck('after '+Path(rel).name,digest((T/rel).read_bytes()),pin)
    print('PASS QUANTITIES ARE FICTIONAL. NO PRODUCTION OR PERMISSION TEST.')


if __name__=='__main__':
    with (D/'records'/'check_q24.txt').open('x',encoding='utf-8',newline='\n') as stream:
        with redirect_stdout(stream),redirect_stderr(stream):
            try:
                main()
            except BaseException:
                traceback.print_exc()
                sys.exit(1)
