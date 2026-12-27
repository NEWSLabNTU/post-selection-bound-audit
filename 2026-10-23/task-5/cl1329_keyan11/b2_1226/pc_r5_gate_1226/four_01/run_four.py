"""T5 PC only. Entrypoint uses the fixed tiny ledger, no data arguments."""
import hashlib
import sys
from collections import Counter
from pathlib import Path
from math import inf,isfinite

ROOT=Path(__file__).resolve().parent
PINS={
    "cases.py": "2f9537d153072017e6c5529ebf98d3b53909807089d1a07bee202b941bda049c",
    "answers.py": "80f4381c4e1c532d9af6b456637330fd55c7048534946fb375269105af7367c2",
    "mini.py": "bbfd5a121aa367275d5bf308076459609843c8cff5e9d83fec49f276a80faa40",
    "checks/p02.py": "58930c9e36194647e5dd71ff6a456cf480942999f76ccc7e5138d2c9f1d22966",
    "checks/p03.py": "adae550110df93056a190d28d2cced798d46bfd5143e3a4cf9af034792f59d86",
    "checks/p04.py": "8d34ae0044e85dade87cd61b885d947626ce06c9b51a3db679368a52bcd384ba",
    "checks/p15.py": "c661a6ee267d02f66c6242aecf4d56717f39f831a45a4fd68919d7e536886427"
}

def identity(when):
    for rel,sha in PINS.items():
        got=hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()
        print(when,rel,'observed',got,'expected',sha)
        if got!=sha:
            raise SystemExit('pin '+rel)

class Difference(Exception):
    pass

def equal(x,y):
    if isinstance(y,bool) or isinstance(x,bool):
        return x is y
    if type(y)==tuple and type(x)==tuple:
        return len(x)==len(y) and all(equal(a,b) for a,b in zip(x,y))
    return x==y

totals=Counter()
def trial(prop,name,fn,at=None):
    def eq(field,observed,expected):
        print(prop,name,field,'observed',repr(observed),'expected',repr(expected),flush=True)
        if not equal(observed,expected):
            raise Difference(field)
    outcome='pass'
    try:
        fn(eq)
    except Difference as e:
        outcome='reject:'+str(e)
    expected='reject:'+at if at else 'pass'
    print('VERDICT',prop,name,'observed',outcome,'expected',expected,flush=True)
    if outcome!=expected:
        raise SystemExit('unexpected '+prop+' '+name)
    totals[prop, 'reject' if at else 'pass']+=1

def main():
    if sys.argv[1:]!=['--fixture-only']:
        raise SystemExit('requires --fixture-only')
    print('PYTHON',sys.version)
    identity('before')
    sys.path[:0]=[str(ROOT),str(ROOT/'checks')]
    import answers as hand, cases, mini, p02,p03,p04,p15
    source={w['key'][2]:w for w in cases.ARMS}
    rows={tag:mini.row(w) for tag,w in source.items()}
    for prop,checker in (('02',p02.check),('03',p03.check)):
        def inspect(tag,change=None,at=None):
            record=rows[tag] if change is None else dict(rows[tag],**change)
            label=tag if change is None else tag+'_'+next(iter(change))
            trial(prop,label,lambda eq:checker(source[tag],record,hand.ARMS[tag],eq),at)
        for tag in source:
            inspect(tag)
        if prop=='02':
            a,_,t,f=rows['11']['G']
            inspect('11',{'G':(a,rows['11']['S'][1],t,f)},'G.fit')
            _,s,t,f=rows['11']['S']
            inspect('11',{'S':(rows['11']['G'][0],s,t,f)},'S.fit')
            inspect('11',{'s':1},'S.max')
            inspect('01',{'h':False},'G.product')
            inspect('closedG',{'xg':2},'G.x')
        else:
            inspect('index',{'executed':-1},'executed')
            inspect('index',{'phys':0},'physical')
            inspect('01',{'m':True},'S.product')
            inspect('closedG',{'ho':False},'N6.product')
            inspect('closedG',{'xn':-2},'N6.x')
            inspect('01',{'xn':2},'N6.x')

    group=[source[k] for k in cases.GROUP_KEYS]
    active=[rows[k] for k in cases.GROUP_KEYS]
    used=mini.consume(active)
    def groups(label,view,at=None):
        trial('04',label,lambda eq:p04.check(group,active,view,hand.BITS,eq),at)
    groups('group',used)
    second=source['10']['key']
    last=source['00']['key']
    for i,component in enumerate(('model','seed','scene','fold','ledger')):
        view=used.copy()
        bad=list(second)
        bad[i]='wrong'
        view[tuple(bad)]=view.pop(second)
        groups('wrong_'+component,view,'consumer.keys')
    groups('wrong_group',{**used,second:(True,False,'00')},'10.group')
    groups('lost_zero',{**used,second:(False,False,'10')},'10.actual')
    # One incorrect lookup (a permutation of two consumer keys). No source value is edited.
    permuted={**used,second:used[last],last:used[second]}
    def same_margins(eq):
        for name,view in [('normal',used),('swapped',permuted)]:
            eq(name+'.sizes',Counter(v[2] for v in view.values()),Counter(hand.BITS.keys()))
            eq(name+'.S',sum(view[r['key']][0]*r['g_s'] for r in active),3)
            eq(name+'.G',sum(view[r['key']][1]*r['g_g'] for r in active),3)
    trial('04','control_totals',same_margins)
    groups('wrong_lookup',permuted,'10.actual')
    for arm in ('S','G'):
        bits=tuple(mini.gate(arm,s,t) for s,t in cases.BOUNDARY)
        trial('04',arm+'_boundary',lambda eq:p04.boundary(arm,bits,hand.BOUNDARY,eq))
        for i,label,test in [(1,'inclusive',lambda s,t:isfinite(s) and s>=t),
                              (2,'missing',lambda s,t:t!=-inf and isfinite(s) and s>t),
                              (3,'no_finite',lambda s,t:s>t)]:
            changed=list(bits)
            changed[i]=test(*cases.BOUNDARY[i])
            trial('04',arm+'_'+label,lambda eq:p04.boundary(arm,changed,hand.BOUNDARY,eq),
                  arm+'.gate.'+str(i))

    details={}
    for w in cases.DIST:
        tag=w['key'][2]
        r=mini.row(w)
        data=mini.distance(w,r)
        details[tag]=data
        def audit(label,record,at=None):
            trial('15',tag+'_'+label,lambda eq:p15.check(w,r,record,hand.DIST[tag],eq),at)
        audit('full',data)
        if tag=='old':
            for label,bad in [('winner',4),('S_field',0),('idle',1),('delete',0)]:
                audit(label,dict(data,low=bad),'low')
        if tag=='甲':
            audit('winner',dict(data,low=6),'low')
            audit('no_intersection',dict(data,hits=(True,True,False)),'hits')
        if tag=='乙':
            audit('inclusive_gap',dict(data,hits=(True,True,True)),'hits')
        if tag=='丁':
            audit('inclusive_min',dict(data,hits=(True,False,False)),'hits')
    four=[details[k] for k in ('甲','乙','丙','丁')]
    result={k:mini.summary(four,k) for k in ('both','eligible')}
    trial('15','table',lambda eq:p15.table(result,hand.TABLE,eq))
    trial('15','wrong_support',lambda eq:p15.table(dict(result,both=result['eligible']),hand.TABLE,eq),'both.N')
    for i,label,bad in [(4,'strict_e',0),(6,'wrong_tags',tuple(reversed(result['eligible'][6])))]:
        changed=list(result['eligible'])
        changed[i]=bad
        trial('15',label,lambda eq:p15.table(dict(result,eligible=tuple(changed)),hand.TABLE,eq),
              'eligible.'+('coverage' if i==4 else 'percentiles'))
    identity('after')
    for prop in ('02','03','04','15'):
        print('TOTAL',prop,'pass',totals[prop,'pass'],'rejected_as_planned',totals[prop,'reject'])
    print('NONCONSTANT QUANTILES: pending; no interpolation computed')
    print('PASS synthetic fixtures only')

if __name__=='__main__':
    main()
