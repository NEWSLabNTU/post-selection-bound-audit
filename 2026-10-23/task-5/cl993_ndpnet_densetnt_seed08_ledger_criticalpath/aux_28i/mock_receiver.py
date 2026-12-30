"""Only toy builders (28H check10.py lines 25-69) and a fresh independent receiver."""
import hashlib
import json
import time
import route10 as r
a,x=r.ad,r.ix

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


def digest(item):
    b=json.dumps(item,sort_keys=True,ensure_ascii=True,separators=(',',':'),
                 allow_nan=False).encode('ascii')
    return hashlib.sha256(b).hexdigest()


def deliver(request,route,emit,*,mode):
    replies=[]
    for n,(arm,amp) in enumerate(roles):
        acks=[]
        for position,key,streams in route.full:
            prod,values=streams[n]
            if (prod.seed,prod.method,prod.index)!=(route.seed,arm,amp):
                raise AssertionError('bad fixture stream')
            acks.append([position,key,len(values),digest(values)])
        matched=[]
        if arm in ('N1','N1b'):
            for match,original,local,joint in route.heads:
                matched.append([match.original_window,match.u32_position,digest(original),
                                digest(local if arm=='N1' else joint)])
        report={'seed':prod.seed,'model':prod.model,'access':route.access,
                'release':request['release'],'phase':'T3','method':arm,'index':amp,
                'members':prod.members,'menu':prod.menu,'seal':prod.seal,
                'source':prod.source,'rows':acks,'heads':matched}
        if mode=='cross_seed' and n==0:
            report['seed']='toy:gamma'
        if mode=='wrong_head' and n==1:
            matched[0][-1]=digest(route.heads[0][2])
        if mode=='cross_arm' and n==2:
            report['index']='1'
        if mode=='members' and n==3:
            report['members']=()
        if not (mode=='missing' and n==2):
            emit(n,report)
        replies.append((arm,amp,prod.seal))
    if mode=='exit7':
        raise SystemExit(7)
    if mode=='late':
        time.sleep(1.5)
    if mode=='summary':
        replies.reverse()
    return ('toy:T3:received',route.seed,route.access,tuple(replies))
