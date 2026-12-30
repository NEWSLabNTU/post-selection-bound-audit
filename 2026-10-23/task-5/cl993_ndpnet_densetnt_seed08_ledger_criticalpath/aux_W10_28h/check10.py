"""28H W10. Closed in-memory wiring. Expectations live outside the implementation."""
import sys
from pathlib import Path
from hashlib import sha256
import json
here = Path(__file__).resolve().parent
root = here.parent
def eq(name, got, want):
    print(name, 'observed=',got,'expected=',want, flush=True)
    if type(got) is not type(want) or got != want:
        raise SystemExit(1)

pre = [(root/'aux_ad2_pc28/ad2_join.py','739ae52ed738d84f5a3231ec5b1ee8feac35796f721293b6f3c3a1b1af0b464a'),
       (root/'aux_w10_index28/index10.py','242f0ecd16412a5dd5e3ae18aba413283dbb495d6913cb93b6f610b6ba4432a6')]
def binding(phase):
    for path,pin in pre:
        eq(phase+path.name,sha256(path.read_bytes()).hexdigest(),pin)
binding('in.')
sys.path[:0]=[str(here)]+[str(p.parent) for p,_ in pre]
import route10 as r
a,x=r.ad,r.ix
for mod,(p,_) in zip((a,x),pre):
    eq('module', Path(mod.__file__).resolve()==p,True)

seeds=('toy:alpha','toy:beta','toy:gamma')
roles=(('N1','0'),('N1b','0'),('N2','0'),('N2','1'))
def branch(s):
    return ('toy:formal-B','toy:anchor:'+s,'toy:weight:'+s)
def products(s):
    out=[]
    for (method,ix),kind in zip(roles,('slot-draws','joint-draws','S0+D+R','S0+D+R')):
        t=s+':'+method+':'+ix
        out.append(a.Product('toy:DenseTNT',s,method,ix,'toy:sealed:'+t,
                             ('toy:piece:'+t,),branch(s),'toy:'+kind))
    return tuple(out)

def fixture(s):
    letters=tuple('toy:u:'+c for c in 'abcdefghijklmnopqrstuvwxyzABCDEF')
    short=(a.Common('toy:west','toy:order-w',('toy:S0','toy:D:x','toy:R:x:z'),
                    letters,'toy:original-interval'),
           a.Common('toy:east','toy:order-e',('toy:S0','toy:D:y'),(),'toy:na'))
    gates=tuple(a.Gate('toy:DenseTNT',q,'toy:model-pass:'+q,True) for q in seeds)
    e=a.Example('toy:AD2',s,gates,tuple(p for q in seeds for p in products(q))[::-1],
                (a.Main(s,branch(s),True,True,short),),a.Comparison(s,branch(s),short),False)
    loc=x.U32('toy:west','toy:RowW','toy:SpanW')
    windows=[]; menus=[]; vectors=[[],[],[],[]]
    for name,final,first,width in [('skip',False,'s',32),('west',True,'x',33),('east',True,'y',0)]:
        k='toy:'+name
        roster=('toy:'+first,)+tuple('toy:slot%d'%j for j in range(1,31))
        outside=tuple('toy:out%d'%j if j else 'toy:z' for j in range(width))
        keys=[('S0',)]
        keys.extend(('D',v) for v in roster)
        local=[]
        for v in roster:
            for j,o in enumerate(outside):
                keys.append(('R',v,o))
                local.append(('N1',v,j))
        windows.append(x.Window(k,final,width,roster,outside,tuple(keys),loc if name=='west' else None))
        total=tuple(('N1b',j) for j in range(len(local)))
        menu=x.Menu(k,tuple(local),total,tuple(keys),tuple(keys))
        menus.append(menu)
        for j,(p,actions) in enumerate(zip(products(s),menu[1:])):
            vectors[j].append(tuple((p.members[0],k,key,
                              ((key[1],) if not j else roster if j==1 else roster+outside))
                              for key in actions))
    streams=tuple(r.Stream(p,tuple(v)) for p,v in zip(products(s),vectors))
    original=r.Original(loc,letters,'toy:original-interval')
    return (r.Scope(s,'toy:T3:release:'+s,'toy:T3:access:'+s,tuple(windows),(loc,)),
            r.Packet(e,tuple(menus),(original,),streams))


def inspect_route(v, s, p):
    eq('seed',(v.seed,v.access,v.main is p.example.main[0]),(s,'toy:T3:access:'+s,True))
    eq('final',tuple((i,n,tuple(len(k) for _,k in g)) for i,n,g in v.full),
       ((1,'toy:west',(1023,1023,1055,1055)),(2,'toy:east',(0,0,32,32))))
    eq('stream identity',all(pr==products(s)[j] and vec is p.streams[j].vectors[i]
       for i,n,g in v.full for j,(pr,vec) in enumerate(g)),True)
    eq('head count',len(v.heads),1)
    h,u,aa,bb=v.heads[0]
    eq('origin',(h.name,h.original_window,h.u32_position,u is p.originals[0],
                 u.interval,len(u.row)),('toy:west',1,0,True,'toy:original-interval',32))
    eq('sizes',(len(aa),len(bb)),(992,992))
    eq('positions',tuple((h.n1.positions[j],h.n1b.positions[j]) for j in (0,31,32,991)),
       ((0,0),(31,31),(33,32),(1021,991)))
    # Independent inverse check: the omitted local draw has remainder 32.
    vec=v.full[0][2]
    eq('all local',all(t is vec[0][1][i+i//32] and t[2][2]==i%32
                       for i,t in enumerate(aa)),True)
    eq('all joint',all(t is vec[1][1][i] and t[2]==('N1b',i)
                       and len(t[3])==31 for i,t in enumerate(bb)),True)
    eq('N2',tuple((group[j][1][0][2],group[j][1][-1][2])
                   for _,_,group in v.full for j in (2,3)),
       ((('S0',),('R','toy:slot30','toy:out32')),)*2+
       ((('S0',),('D','toy:slot30')),)*2)

def swap(t):
    return (t[1],t[0])+t[2:]
def item(t,i,v):
    return t[:i]+(v,)+t[i+1:]

session=r.ToyT3()
def exercise(name,scope,packet,port=None,bad_ack=False):
    calls=[]
    def take(view):
        calls.append(view)
        if bad_ack:
            return None
        return ('toy:T3:received',scope.target,scope.access,
                tuple((p.method,p.index,p.seal) for p in products(scope.target)))
    try:
        outcome=(port if port is not None else r.ToyT3()).once(scope,packet,take)
    except r.Stop as e:
        outcome=str(e)
    eq(name,(outcome,len(calls)),tuple(expected.pop(name)))
    if outcome=='TOY_ROUTE_ONLY':
        inspect_route(calls[0],scope.target,packet)

expected=json.loads((here/'manual10.json').read_text('utf8'))
for seed in seeds:
    scope,packet=fixture(seed)
    exercise(seed,scope,packet,session)
s,p=fixture(seeds[0])
exercise('repeat',s,p,session)
broken=r.ToyT3()
exercise('ack',s,p,broken,True)
exercise('ack_locked',s,p,broken)
exercise('t1',s._replace(access='toy:T1:access:'+seeds[0]),p)
exercise('release',s._replace(release='toy:T3:release:'+seeds[1]),p)
exercise('seed',s,fixture(seeds[2])[1])
e=p.example
def example(name,**fields):
    exercise(name,s,p._replace(example=e._replace(**fields)))
example('gate',gates=e.gates[:-1])
example('piece',products=e.products[1:])
example('source',products=(e.products[0]._replace(source=branch(seeds[0])),)+e.products[1:])
example('usable',main=(e.main[0]._replace(usable=False),))
example('pending',main=(e.main[0]._replace(complete=False),))
example('curve',requires_curve=True)
w=s.windows[1]
for label,changed in [('support',w._replace(final=False)),('roster',w._replace(slots=swap(w.slots))),
                      ('witness',w._replace(common=swap(w.common)))]:
    exercise(label,s._replace(windows=item(s.windows,1,changed)),p)
u=p.originals[0]
for label,changed in [('locator',u._replace(locator=u.locator._replace(row='toy:Other'))),
                      ('row',u._replace(row=swap(u.row))),('span',u._replace(interval='toy:other'))]:
    exercise(label,s,p._replace(originals=(changed,)))
exercise('order',s,p._replace(menus=swap(p.menus)))
for field in ('n1','n1b','n2_0','n2_1'):
    k=1 if field!='n2_1' else 2
    m=p.menus[k]
    old=getattr(m,field)
    bad=swap(old) if not field.startswith('n2') else old[:-1]+(('O','toy:x'),)
    exercise(field,s,p._replace(menus=item(p.menus,k,m._replace(**{field:bad}))))
exercise('group',s,p._replace(streams=p.streams[:2]+p.streams[2:][::-1]))
for j,label in [(0,'values'),(1,'slots'),(3,'amp')]:
    st=p.streams[j]
    v=st.vectors[1]
    changed=(swap(v) if j==0 else (v[0][:3]+(swap(v[0][3]),),)+v[1:] if j==1
             else p.streams[2].vectors[1])
    alt=st._replace(vectors=item(st.vectors,1,changed))
    exercise(label,s,p._replace(streams=item(p.streams,j,alt)))
eq('unvisited',len(expected),0)
binding('out.')
print('ROUTE10_COMPLETE')
