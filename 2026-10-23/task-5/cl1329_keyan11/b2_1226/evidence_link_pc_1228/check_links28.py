"""Two self-contained archive doubles. Only bound verifier and old API source are read."""
import json, sys, hashlib, types
from pathlib import Path
from dataclasses import replace

D=Path(__file__).resolve().parent
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def H(b):
    return hashlib.sha256(b).hexdigest()
def tag(x):
    return H(('invented/'+str(x)).encode())
def load(name,path,pin):
    code=path.read_bytes()
    ck(name+' version',H(code),pin)
    m=types.ModuleType(name)
    sys.modules[name]=m
    m.__file__=str(path)
    exec(compile(code,str(path),'exec'),m.__dict__)
    return m

L=load('link28',D/'link28.py','70b829e3adb3e2cd43f79063810e7dd93027a2c04e30064f2d06a07f05d085ac')
A=load('bind_first',D.parent/'pc_ndp_first_binding_1227'/'bind_first.py','a4b21e4be3baf5da7cf6de9cc6f429d89649d498b08190eccd8005db58c4627a')
def packed(obj):
    return (json.dumps(obj,sort_keys=True,separators=(',',':'))+'\n').encode()
def journal(obj):
    return json.dumps(obj,sort_keys=True,ensure_ascii=False).encode()
def ident(obj):
    return H(b'fixture-identity'+packed(obj))
def ids(keys):
    return H(b'fixture-ids'+packed(keys))
seeds=(20261006,20261007,20261008)
keys=['r','b','s','a','p']
fold_map=dict(zip(keys,[2,3,4,0,1]))
def folds(k):
    return fold_map[k]

def make_ndp():
    code={'cl436_womd_reader_implementation/k31_cl1027/cl1257_main/main.py':tag('main'),
          'mock/tables29.py':tag('tables')}
    v=L.Release(tag('pkg'),tag('kit'),H(packed(code)),tag('main'),{'entry37.py':tag('entry')},5,2)
    ex={k:tag(k) for k in ('source','clearance','positive_control','fixed_decision_sha256','inventory_review_sha256')}
    s=dict(attempt='NDPNet-CL1330-T1-a01',mode='formal',kit_sha256=tag('kit'),package_sha256=tag('pkg'),
        absent=[],fake=[],cpus=list(range(8,16)),external=ex,release_sha256=tag('release'),
        numeric_inventory_sha256=tag('inventory'))
    ses=H(packed(s))
    order=[[k,10+i,k] for i,k in enumerate(keys)]
    pairs=[['r',2],['b',3],['s',4],['a',0],['p',1]]
    cfg=dict(ex,model='NDPNet',scope='T1',review_only=False,training_status={str(x):'available' for x in seeds},
         numeric_inventory_sha256=tag('inventory'),order_sha=ident(order),folds=ident(pairs),code=code)
    cp=ident(cfg)
    tables=dict(pid=33,module_id=44,file_sha256=tag('tables'))
    chain={}
    acc={}
    prev=ses
    def put(k,b):
        nonlocal prev
        buf=journal({'body':b,'stage':k,'session':ses,'attempt':s['attempt'],'previous':prev})
        chain[k]=L.Journal(buf,(0o100600,22,1),(0o40700,22))
        prev=H(buf)
    put('begin',dict(pin=cp,mode='formal',package=tag('pkg'),kit=tag('kit'),
                     cpus=s['cpus'],tables29=tables,inventory=tag('inventory')))
    expected=[]
    for n in seeds:
        put('reserve-%d'%n,dict(seed=n,pid=33,truth='formal'))
        put('accepted-%d'%n,dict(seed=n,private=tag(n)))
        acc[n]=prev
        put('closed-%d'%n,dict(seed=n))
        expected.append((n,acc[n],tag(n),prev))
    hand=dict(primary='accepted',supplement='mock-side')
    bridge={'session':ses,'from':prev,'to':tag('tail'),'through':('primary','supplement'),'handoff':hand}
    prev=tag('tail')
    put('complete',dict(handoff=hand,stages=[*chain,'primary','supplement']))
    exit_buf=packed(dict(pid=33,rc=0))
    binding=A.Binding('NDPNet','T1',20261006,A.FIRST,acc[20261006],cp,tag('main'),tag(20261006),
             H(packed(order)),ids(keys),tag('fold'),tag('rows'),H(packed(pairs)))
    ref=dict(session=ses,release=tag('release'),tables29=tables,config_pin=cp,uid=22,accepted=acc,
             bridge=bridge,complete=prev,exit=H(exit_buf),order_source=H(packed(order)),order_decoder=tag('ord'),
             ids_codec=tag('ids'),fold_source=tag('fold'),ids=ids(keys),pair=H(packed(pairs)),rows=tag('rows'),
             expected=binding)
    d=dict(session=ses,release=tag('release'),package=tag('pkg'),kit=tag('kit'),members=dict(v.members),
           reader=H(packed(code)),writer=tag('main'))
    a=dict(session=packed(s),deployment=d,config=cfg,journal=chain,root_stat=(0o40700,22),exit=exit_buf,order=packed(order))
    t=dict(writer_sha=tag('main'),binder_sha=L.BINDER,identity=ident,ids_sha=tag('ids'),ids_digest=ids,
           fold_sha=tag('fold'),fold_of=folds,order_decoder_sha=tag('ord'),decode_order=json.loads)
    return ref,a,t,v,tuple(expected)

def ndp(case):
    r,a,t,v,expected=make_ndp()
    j=a['journal']
    lab='accepted-20261006'
    if case=='writer': a['deployment']['writer']=tag('unrelated')
    if case=='kit': a['deployment']['members']['entry37.py']=tag('other-file')
    if case=='reader': a['deployment']['reader']=tag('unrelated')
    if case=='config': r['config_pin']=tag('old-config')
    if case=='session': a['session']+=b' '
    if case=='wrong-seed': j[lab]=j['accepted-20261007']
    if case=='close-only': del j[lab]
    if case=='newline': j[lab]=replace(j[lab],raw=j[lab].raw+b'\n')
    if case=='receipt': r['accepted'][20261008]=tag(20261008)
    if case=='done': j['closed-20261007']=replace(j['closed-20261007'],done_stat=(0o100700,22))
    if case=='tail': r['bridge']['to']=tag('other-tail')
    if case=='bridge': del r['bridge']
    if case=='complete': r['complete']=tag('other-terminal')
    if case=='exit': a['exit']=packed(dict(pid=33,rc=1))
    if case=='keys': a['order']=packed(list(reversed(json.loads(a['order']))))
    if case=='ids': r['ids']=r['pair']
    if case=='fold': t['fold_sha']=tag('other-function')
    if case=='fold-value': t['fold_of']=lambda k:(folds(k)+1)%5
    if case=='pair': r['pair']=a['config']['folds']
    if case=='prior': r['expected']=replace(r['expected'],seed_sha=tag(20261007))
    result,resolve=L._ndp(r,a,t,A,v)
    o=resolve()
    return result==expected and type(o) is A.Origin and o.binding==r['expected'] and o.keys==tuple(keys)

names=('SEED_AGGREGATES.json','ARM_GAINS.csv','window_quantities.csv')
def decode(buf):
    d=json.loads(buf)
    return packed(d['all']),tuple(map(tuple,d['all'])),d['context']
def ab(case):
    index,prior,archives,codecs,expected={},{},{},{},[]
    for i,n in enumerate(seeds):
        ctx=dict(model='AutoBot',seed=n,entry='demo-entry',environment='demo-env',entry_sha256=tag('ab'),
            environment_sha256=tag('env'),issuer=tag('issuer'),deployment=tag(('use',n)),
            writer=tag('write'),day_order=tag(('days',n)),codec=tag('demo-codec'))
        inventory=tuple((k,tag((n,k))) for k in ('other',*reversed(names)))
        buf=packed(dict(all=inventory,context=ctx))
        prod=H(packed(inventory))
        index[str(n)]=dict(ctx,products_sha256=prod,cited_at=[112+2*i,122+5*i,123+5*i,124+5*i])
        prior[n]=dict(ctx,inventory=inventory,receipt=H(buf))
        archives[n]=dict(ctx,product=prod,receipt=buf)
        codecs[n]=dict(sha=tag('demo-codec'),decode=decode)
        expected.append((n,tuple((k,tag((n,k))) for k in names)))
    a,b,c=seeds
    if case=='writer': archives[a]['writer']=tag('other')
    if case=='entry': archives[b]['entry_sha256']=tag('other')
    if case=='environment': archives[c]['environment_sha256']=tag('other')
    if case=='seed': archives[b]['seed']=a
    if case=='product': archives[c]['product']=archives[a]['product']
    if case=='receipt': archives[a]['receipt']=archives[b]['receipt']
    if case=='codec': codecs[b]['sha']=tag('wrong')
    if case=='opaque': del codecs[a]['decode']
    if case=='partial': prior[c]['inventory']=prior[c]['inventory'][1:]
    if case=='order': archives[c]['day_order']=archives[b]['day_order']
    if case=='deployment': archives[a]['deployment']=tag('other')
    if case=='preimage': codecs[c]['decode']=lambda x:(decode(x)[0]+b' ',*decode(x)[1:])
    if case=='context': codecs[b]['decode']=lambda x:(*decode(x)[:2],dict(decode(x)[2],seed=a))
    return L._ab(index,prior,archives,codecs)==tuple(expected)

N={'writer':'deployed-main','kit':'kit-member','reader':'deployed-reader','config':'config-pin',
   'session':'session','wrong-seed':'wire','close-only':'stage-list','newline':'wire','receipt':'receipt',
   'done':'commit-mode','tail':'wire','bridge':'incomplete','complete':'complete','exit':'exit-pin',
   'keys':'order-source','ids':'ids','fold':'fold-codec','fold-value':'fold-identity','pair':'pair','prior':'prior-binding'}
B={'writer':'ab-writer','entry':'historical-code','environment':'historical-code','seed':'ab-seed',
   'product':'product-token','receipt':'product-receipt','codec':'loaded-codec','opaque':'incomplete',
   'partial':'member-proof','order':'ab-day_order','deployment':'ab-deployment','preimage':'product-codec',
   'context':'product-context'}
def test(f,cases):
    ck(f.__name__+' positive',f('full'),True)
    for bad,expect in cases.items():
        try:
            f(bad)
            observed='unexpected acceptance'
        except L.Gap as e:
            observed=str(e)
        except KeyError as e:
            observed='incomplete' if e.args[0]=={'bridge':'bridge','opaque':'decode'}.get(bad) else 'unexpected key'
        ck(f.__name__+' '+bad,observed,expect)
test(ndp,N)
test(ab,B)
ck('cases by source',[len(N),len(B)],[20,13])
print('Synthetic only. No archive, deployment, payload, or holder verified.')
