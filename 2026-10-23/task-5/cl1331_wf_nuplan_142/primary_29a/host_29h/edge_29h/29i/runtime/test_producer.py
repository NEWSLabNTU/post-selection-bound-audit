"""Control-only tests with artificial objects. No run of a production host, service or scorer."""
import csv
from hashlib import sha256
import inspect
import io
from pathlib import Path
from types import ModuleType, SimpleNamespace as NS
import traceback

D=Path(__file__).resolve().parent
T=D.parents[5]
R=D/'records'
SEEDS=(20261006,20261007,20261008)


def test(name,seen,expected):
    print(name,'observed',seen,'expected',expected,file=out,flush=True)
    if seen != expected:
        raise AssertionError(name)


def sha(raw):
    return sha256(raw).hexdigest()


def module(name, raw):
    m=ModuleType(name)
    exec(compile(raw,name,'exec',dont_inherit=True),vars(m))
    return m


def evidence():
    data=(D/'origins.tsv').read_bytes()
    test('origins',sha(data),'e221c49b9171bec54b2c8609aa4faf174500bacdf4ae1c7c0c10ef961d0c0429')
    rows={}
    for line in data.decode().splitlines():
        k,p,d=line.split('\t')
        body=(T/p).read_bytes()
        test(k,sha(body),d)
        rows[int(k[1:])]=(p,d,body)
    test('items',len(rows),52)
    for k in (1301,1307,1309):
        lines=rows[k+1][2].decode('utf-8-sig').splitlines()
        test('receipt '+str(k),('draft sha256 after fill: '+rows[k][1] in lines,lines[-1]),(True,'RESULT: PASS'))
    for row in rows[1306][2].decode('utf-8-sig').splitlines()[:2]:
        name,digest=row.split()
        test(name,sha((Path.home()/'.codex'/'skills'/name/'SKILL.md').read_bytes()),digest)
    tree=list(csv.DictReader(io.StringIO(rows[1347][2].decode('utf-8-sig')),delimiter='\t'))
    for k,mod in ((1351,'wfledger/ledger.py'),(1352,'control04.py'),(1353,'wfledger/adapter.py')):
        matched=[(Path(r['candidate_on_PC'])==T/rows[k][0],r['sha256'])
                 for r in tree if r['relative_to_code']==mod]
        test('source '+mod,matched,[(True,rows[k][1])])
    for k in (1347,1348,1349,1350):
        test('ref22 anchor '+str(k),rows[k][1].encode() in rows[1337][2],True)
    # Load only the two tested standard-library interfaces, not the cold package.
    link=module('producer_control',rows[1354][2])
    writer=module('writer_control',rows[1315][2])
    kw=lambda f:tuple(inspect.signature(f).parameters)
    test('unchanged writer signature',kw(link.Run.run_once),
         tuple('acquire' if k=='producer' else k for k in kw(writer._Session.run_once)))
    return link,writer


class Limit(Exception):
    pass


def reject(name, fn, error, reason):
    try:
        fn()
    except error as e:
        test(name,str(e),reason)
        return
    raise AssertionError('missing rejection: '+name)


def projection(link):
    systems=tuple((s,sha(str(s).encode())) for s in SEEDS)
    data=b'hand-only'
    binding=NS(generation=5,systems=systems,day=sha(data))
    parts=[]
    for seed,index in systems:
        pack=dict(system=seed,ledger_sha=index,
                  metadata={'rows':[dict(key='a'),dict(key='b')]},
                  windows=[dict(window_id='z'),dict(window_id='y')],
                  private={'window_id':('z','y')})
        parts.append(((seed,index),pack,sha(('written'+str(seed)).encode())))
    parts=tuple(parts)
    pins=tuple((*k,d) for k,p,d in parts)
    sealed=(pins,data,sha(data))
    packs,day=link.from_staging(binding,parts,sealed)
    test('borrow same members',(day is data,tuple(packs)==SEEDS,
         all(packs[k[0]] is p for k,p,d in parts)),(True,True,True))
    def bad(label, src, seal, why):
        reject(label,lambda:link.from_staging(binding,src,seal),link.Stop,why)
    bad('day',parts,(pins,data+b'!',sealed[2]),'day binding')
    bad('staging order',parts[::-1],sealed,'staging order')
    bad('group count',parts[:2],sealed,'staging count')
    bad('member pin',parts,(((*pins[0][:2],'0'*64),*pins[1:]),data,sealed[2]),'member commitment')
    k,p,d=parts[0]
    bad('index',((k,dict(p,ledger_sha='other'),d),*parts[1:]),sealed,'staging identity')
    return binding,packs,day


def artificial(link,writer,inputs,case,why,takes,pushes):
    b,packs,day=inputs
    scope=NS(roster=(('a','z'),('b','y')))
    order=NS(binding=b,shape=NS(windows=2))
    events=[]
    targets=[object(),None]
    masks=[object(),object()]
    values=[[(object(),object(),object()) for s in SEEDS],[None,None,None]]
    def current(a,stage,bill):
        test('current ref '+stage,a is order,True)
        events.append(stage)
        return True

    class Fence:
        i=0
        binding=NS(generation=6,systems=b.systems,day=b.day) if case=='wrong' else b
        def valid(self,a):
            return a is order and not (case=='lost' and self.i==1)
        def position(self,a):
            return False if case=='bool' else self.i
        def install(self,a):
            events.append('install_source')
            if case=='early':
                self.i+=1
            return None if case=='port' else self.take
        def take(self):
            i=self.i
            events.append('take'+str(i))
            if case=='raise':
                raise Limit('source interrupted')
            if case!='stalled':
                self.i+=1
            key,wid=scope.roster[i]
            members=[(s,idx,packs[s]['windows'][i],values[i][j])
                     for j,(s,idx) in enumerate(b.systems)]
            seed,index,row,val=members[0]
            if case=='row':
                members[0]=(seed,index,dict(row),val)
            if case=='index':
                members[0]=(seed,'other',row,val)
            if case=='triple':
                members[0]=(seed,index,row,val[:2])
            if case=='order':
                members.reverse()
            if case=='short':
                members.pop()
            return (key,'other' if case=='window' else wid,tuple(members),
                    targets[i],i==0,masks[i],None if not i else 'mask')
        def release(self):
            events.append('return_source')
            return case!='uncertain'

    def acquire(a):
        events.append('lock')
        return None if case=='empty' else Fence()

    def sink(key,pred,xy,ok,*,mask30,reason):
        i=len([e for e in events if e.startswith('push')])
        test('forward references '+str(i),(key,tuple(pred),ok,reason,
             xy is targets[i],mask30 is masks[i],all(pred[s] is values[i][j] for j,s in enumerate(SEEDS))),
             (scope.roster[i][0],SEEDS,i==0,None if not i else 'mask',True,True,True))
        events.append('push'+str(i))
        if case=='writer':
            raise Limit('stop before processing')

    def never(*args,**kwargs):
        raise AssertionError('unreachable service')

    # A control-only driver for the new producer. No declarations, claims, receipts or scores.
    answer=object()
    class Driver:
        def run_once(self,**kw):
            a=kw['order']
            p=kw['producer']
            for stage in ('before_attempt','enter','install'):
                test('current '+stage,kw['current'](a,stage,{}),True)
                test('at zero '+stage,p.position(a),0)
            events.append('host_installed')
            try:
                p.emit(sink)
            finally:
                events.append('return_host')
            return answer
        def status(self):
            return dict(state='RETURNED',lease='RELEASED',stream='DRAINED')

    class Host:
        # Exercise writer29i._Session itself through the first artificial delivery only.
        def use(self,lib,sc,pk,d,v,obs,site,emit,*,order,current,installed,reader,host_budget,read_budget):
            current(order,'before_attempt',{})
            current(order,'enter',{})
            lease=site.enter(sc)
            try:
                current(order,'install',{})
                test('lease install',lease.valid(obs,'install'),True)
                events.append('host_installed')
                emit(sink)
                never()
            finally:
                lease.release()

    session=Driver()
    services=NS()
    if case=='writer':
        api=NS(Host241=Host,service=NS(Binding=NS),Assignment=NS,resource29g=NS(old=NS(Shape=NS)))
        session=writer._Session(api,NS(parent=NS(Scope=NS)),None,{},
                                {'host':(None,None),'p7':(None,None)})
        services=NS(inputs=NS(comparison=None,actual=None,roster=None,exposure_bytes=None,exposure_sha=None),
            enter=lambda sc:NS(binding=b,valid=lambda a,s:a is b and s=='install',
                               release=lambda:events.append('return_host')),
            identity=None,encode=never,ret=NS(save=never),means=NS(save=never),check_saved=never,
            predictions=NS(check=never),open_new=never,open_means=never,scale=None)
    run=link.Run(session)
    def use():
        return run.run_once(order=order,observed=b,scope=scope,packs=packs,day=day,
             services=services,acquire=acquire,current=current,reader=None,host_budget=None,read_budget=None)
    print('CASE',case,file=out,flush=True)
    if why:
        reject(case,use,Limit if case in ('writer','raise') else link.Stop,why)
    else:
        test('unchanged return',use() is answer,True)
    launched=case not in ('empty','wrong','bool')
    expected=['before_attempt','lock']
    if launched:
        expected+=['enter','install','host_installed','install_source']
        for n in range(takes):
            expected+=['take'+str(n)]
            if n<pushes:
                expected+=['push'+str(n)]
        expected+=['return_host']
    if case!='empty':
        expected+=['return_source']
    test('causal order '+case,events,expected)
    ownership={'uncertain':'RELEASE_UNKNOWN','empty':'ACQUIRE_UNKNOWN'}.get(case,'RELEASED')
    test('return state '+case,(run.state,run.ownership),('HOLD' if why else 'RETURNED',ownership))
    reject('spent '+case,use,link.Stop,'used run')
    test('no repeat '+case,events,expected)


def main():
    link,writer=evidence()
    inputs=projection(link)
    for args in (('clean',None,2,2),('empty','no source lock',0,0),
                 ('wrong','source ownership',0,0),('bool','source position',0,0),
                 ('early','source position',0,0),('port','source callback',0,0),
                 ('stalled','source position',1,0),('lost','source ownership',1,0),
                 ('window','source window',1,0),('short','source count',1,0),
                 ('order','source member',1,0),('index','source member',1,0),
                 ('row','source row',1,0),('triple','prediction triple',1,0),
                 ('raise','source interrupted',1,0),('uncertain','source release',2,2),
                 ('writer','stop before processing',1,1)):
        artificial(link,writer,inputs,*args)
    print('RESULT: PASS',file=out)


if __name__=='__main__':
    with (R/'first.txt').open('x',encoding='utf-8') as out:
        try:
            main()
        except BaseException:
            traceback.print_exc(file=out)
            raise
