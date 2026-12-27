"""PC return shape. Do not accept uncontracted scalars, keys, directions or raw rows."""
import four as f
from four import need, count, band, optional


def keys(d, expected):
    need(type(d) is dict and set(d)==set(expected),'schema')


def exact(d, expected):
    keys(d,expected)
    return d.items()


def item(x, n=False):
    if type(x) is dict:
        need(x=={'suppressed':True} and x['suppressed'] is True,'suppression')
    elif x is not None:
        if n:
            count(x,'count')
        else:
            optional(x,'value')


def accepted(data):
    keys(data,['ratios','transfer','diagnostics','arms'])
    for s,g in exact(data['ratios'],f.GROUPS):
        for k,v in exact(g,f.PL+f.HE):
            if v is None:
                continue
            if s=='joint':
                if v=={'state':'incomplete'}:
                    continue
                keys(v,['point','band','undefined'])
                optional(v['point'],k)
                band(v['band'],k)
                count(v['undefined'],k,2000 if k in f.HE else 20000)
            elif k in f.HE:
                keys(v,['n'] if count(v['n'],k)<=4 else ['n','value','ci95'])
                if v['n']>4:
                    optional(v['value'],k)
                    band(v['ci95'],k)
            else:
                a=v['support']
                need(type(a) is list and len(a)==2 and count(a[0],k)<=count(a[1],k),k)
                count(v['empty_pool'],k)
                base=['state','support','empty_pool']
                if a[0]<=4:
                    keys(v,base)
                    need(v['state']=='suppressed',k)
                else:
                    keys(v,base+['point','interval','undefined_draws'])
                    need(v['state'] in ('defined','zero denominator'),k)
                    optional(v['point'],k)
                    band(v['interval'],k)
                    count(v['undefined_draws'],k,20000)
    t=data['transfer']
    d=data['diagnostics']
    keys(t,['directions','T','missing_pairs'])
    keys(d,['directions','shared'])
    missing=t['missing_pairs']
    need(missing==[a+'-'+b for a,b in f.PAIRS if a+'-'+b in missing],'missing_pairs')
    pairs=[(a,b) for a,b in f.PAIRS if a+'-'+b not in missing]
    dirs=[s+'>'+dst for a,b in pairs for s,dst in ((a,b),(b,a))]
    for _,v in exact(t['directions'],dirs):
        keys(v,f.DIRECT)
        for k in ('H','ratio'):
            item(v[k])
        x=v['mean']
        if x is None or 'suppressed' in x:
            item(x)
        else:
            keys(x,['value','P95','P9875'])
            optional(x['value'],'mean')
            band(x['P95'],'P95')
            band(x['P9875'],'P9875')
    for target,x in exact(t['T'],f.SEEDS):
        if x is not None:
            need(all(s+'>'+target in dirs for s in f.SEEDS if s!=target),'T')
            keys(x,['point','A98'])
            optional(x['point'],'T')
            band(x['A98'],'T')
    for _,v in exact(d['shared'],[a+'-'+b for a,b in pairs]):
        for k,x in exact(v,f.BOTH):
            item(x,k in ('excluded','same','both_abstain'))
    for _,v in exact(d['directions'],dirs):
        for k,x in exact(v,set(f.PARTS)|set(f.CLASSES)):
            item(x,k in f.CLASSES)
    for _,v in exact(data['arms'],f.GROUPS):
        for k,x in exact(v,f.ARMS):
            if x is not None:
                keys(x,['point','A95','undefined'])
                optional(x['point'],k)
                band(x['A95'],k)
                count(x['undefined'],k,20000)
    return True
