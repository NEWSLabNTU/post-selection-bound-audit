"""Fixed, isolated hand examples only. Only files in this new directory are used."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F
from copy import deepcopy
import json

D = Path(__file__).resolve().parent
ROOT = D / 'records' / 'toy_only'
PINS = {'cases_eleven.json': '3594d4416b81c5d62c44ee0619372ef0e7788533db8f7875ce127974aa1bbb3d',
        'oracle_eleven.json': 'fa7967b582664244442555034a4f9937b64ba677d9a7075253d84f14dd1af1bd'}
n = 0
def check(label, actual, expected):
    global n
    n += 1
    print(label,'observed',actual,'expected',expected,flush=True)
    if actual != expected:
        raise SystemExit('unexpected: '+label)

def read_local(name):
    b = (D/name).read_bytes()
    check(name,sha256(b).hexdigest(),PINS[name])
    return json.loads(b)

X = read_local('cases_eleven.json')
REF = read_local('oracle_eleven.json')
check('new mock directory',ROOT.exists(),False)
ROOT.mkdir()
def norm(x):
    if isinstance(x,F):
        return int(x) if x.denominator == 1 else str(x)
    if isinstance(x,(tuple,list)):
        return [norm(y) for y in x]
    if isinstance(x,dict):
        return {k:norm(y) for k,y in x.items()}
    return x

def changes(x,y,path=''):
    if type(x)!=type(y):
        return [path]
    if isinstance(x,dict):
        diff=[]
        for k in sorted(set(x)|set(y)):
            child=(path+'.'+k).lstrip('.')
            diff += [child] if k not in x or k not in y else changes(x[k],y[k],child)
        return diff
    if isinstance(x,list):
        if len(x)!=len(y): return [path]
        return sum((changes(a,b,path+'.'+str(i)) for i,(a,b) in enumerate(zip(x,y))),[])
    return [] if x==y else [path]

def changed(original,path,replacement):
    out=deepcopy(original)
    v=out
    keys=[int(s) if s.isdigit() else s for s in path.split('.')]
    for k in keys[:-1]: v=v[k]
    k=keys[-1]
    if replacement=='OMIT':
        v.pop(k)  # in-memory copy of the synthetic menu
    else:
        v[k]=replacement
    return out

verdicts={}
def assess(p,data):
    k=str(p)
    got=norm(data)
    check('P'+k+' positive',got,REF[k])
    check('P'+k+' exact typed comparison',changes(got,REF[k]),[])
    for path,new in REF['faults'][k]:
        alt=changed(got,path,new)
        check('P'+k+' single edit '+path+' -> '+str(new),changes(alt,got),[path])
        # For the deliberately corrupted utility, also check the independent winner.
        if p==13:
            alt=roundtrip('fault_'+path+'.json',alt)
            check('P13 after '+path+' reselected',winner(alt),'N6' if path=='CG.2' else 'CG')
            check('P13 cross-stage mismatch',alt['winner']!=REF[k]['winner'],path=='CG.2')
            check('P13 reject arm record',changes({a:alt[a] for a in ORDER},{a:REF[k][a] for a in ORDER}),[path])
            continue
        if p==14 and path=='A.0':
            h,s,c=alt['A'][:3]
            check('P14 two bounds alone still pass',[h>=s,c-h<=c-s],[True,True])
        check('P'+k+' reject only at',changes(alt,REF[k]),[path])
    verdicts[k]=len(REF['faults'][k])

def mean(xs):
    a=list(xs)
    return sum(a,F(0))/len(a)

def loss(u,x):
    return mean(abs(u-x) for i in range(30))

def gain(u,x):
    return loss(u,0)-loss(u,x)

def prewinner(p,menu):
    scores=[loss(p,0)-loss(p,v) for v in menu]
    return scores,scores.index(max(scores))

def p01():
    rows=[]
    counts={}
    for model,seed,scene,fold,arm,u,d,active,ev in X['p01']:
        key=(model,seed,fold,arm)
        observed=active if arm!='C' else 1
        if 'bit' in ev:
            check('P1 stored '+arm,observed,ev['bit'])
            status,value='stored',observed
        elif 'score' in ev:
            value=int(ev['score']>ev['gate'])
            check('P1 reconstruct '+arm,observed,value)
            status='rebuild'
        elif 'count' in ev:
            counts[key]=counts.get(key,0)+observed
            status,value='count',counts[key]
            check('P1 count only '+arm,value,ev['count'])
        else:
            status,value='unknown',None
        rows.append([model,seed,scene,fold,arm,gain(u,observed*d),status,value])
    assess(1,dict(rows=rows))

def p05():
    t=X['p05']
    g,s,u=t['G'],t['S'],t['u']
    v=gain(u,g['scale']*g['field'])
    scores,idx=prewinner(s['p'],s['menu'])
    check('P5 closed execution token',s['execution'],-1)
    w=gain(u,s['menu'][idx])
    assess(5,dict(cg=[g['alpha'],g['scale'],v,g['open']*v],
                  s=[scores,idx,w,s['open']*w]))

def p06():
    t=X['p06']
    masks,parts,diff,totals=[],[],[],[]
    for m,h,d,p in t['rows']:
        a,b=gain(t['u'],d),gain(t['u'],p)
        mask=[m*h,m*(1-h),(1-m)*h]
        col=[mask[0]*(a-b),mask[1]*a,-mask[2]*b]
        masks.append(mask)
        parts.append(col)
        diff.append(m*a-h*b)
        check('P6 closure '+str((m,h)),sum(col),diff[-1])
    for sample in t['samples']:
        sums=[sum(parts[i][j] for i in sample) for j in range(3)]
        direct=sum(diff[i] for i in sample)
        check('P6 paired '+str(sample),sum(sums),direct)
        totals.append(sums+[direct])
    assess(6,dict(masks=masks,parts=parts,difference=diff,totals=totals))

def shift(t,o):
    return t['CG'] if o=='CG' else -t['N6_raw']

def cross(o):
    t=X['cross']
    u=t['u']
    d=t['menu'][prewinner(t['p'],t['menu'])[1]]
    for m,h in zip(t['m'],t[o]):
        x=h*(t['CG_field'] if o=='CG' else -t['N6_raw'])
        e=loss(u,x)
        after=loss(u,x+m*d)
        hi=max(e-loss(u,x+y) for y in [0]+t['menu'])
        yield e,after,e-after,h*(e-after),hi

def p07():
    t=X['p07']
    cont=mean([gain(t['u'],t['p'])])
    check('P7 continuous only',cont>0,True)
    obj=dict(continuous=[cont,max(gain(t['u'],x) for x in t['negative'])],
             errors=[loss(t['u'],shift(t,o)+t['chosen']) for o in ('CG','N6')])
    for o in ('CG','N6'):
        obj[o]=[row[:2] for row in cross(o)]
    assess(7,obj)

def exhaustive(t,scene):
    # Independent scalar loop on the input ledger; neither calls gain() nor uses its menu.
    result={}
    for name,kind,end in t['rows'][scene]:
        if kind=='delete': continue
        if name in result: raise ValueError('repeated key')
        displacement=end-t['first'] if kind=='replace' else 0
        result[name]=abs(t['u'])-abs(t['u']-displacement)
    return result

def menu(t,scene):
    raw=[(k,v) for k,kind,v in t['rows'][scene] if kind in ('noop','replace')]
    check('P8/14 physical keys '+scene,len({k for k,v in raw}),len(raw))
    return {k:gain(t['u'],v-t['first']) for k,v in raw}

def p08():
    t=X['p08_14']
    obj={}
    for scene in t['rows']:
        for seed in (1,2,3):
            values=menu(t,scene)
            full=exhaustive(t,scene)
            check('P8 '+str((scene,seed))+' full membership and gains',values,full)
            check('P8 '+str((scene,seed))+' H',max(values.values()),max(full.values()))
            obj[scene]=values
    obj['max']=[max(obj[s].values()) for s in ('A','B')]
    assess(8,obj)

def p09():
    t=X['p09']
    obj={}
    for o in ('CG','N6'):
        rows=[]
        for h,m in t['pairs']:
            x=h*shift(t,o)
            delta=m*(gain(t['u'],x+t['selected'])-gain(t['u'],x))
            top=max(gain(t['u'],x+d)-gain(t['u'],x) for d in [0]+t['menu'])
            check('P9 '+str((o,h,m))+' ceiling',delta<=top,True)
            rows.append([delta,top])
        obj[o]=rows
        obj['cross'+o]=[[a,b] for _,_,a,_,b in cross(o)]
        check('P9 '+o+' cross bounds',all(a<=b for a,b in obj['cross'+o]),True)
    assess(9,obj)

def p10():
    bins,delta=[],[]
    for e,q in X['p10']:
        bins.append(1 if 2*q<=e else 2 if q<=e else 3 if q<=2*e else 4)
        d=gain(e,q)
        check('P10 bound '+str((e,q)),-q<=d<=min(q,2*e-q),True)
        delta.append(d)
    obj=dict(bins=bins,delta=delta)
    for key in ('both','eligible'):
        groups=[[g for b,g in zip(bins,delta) if b==j] for j in range(1,5)]
        counts=list(map(len,groups))
        check('P10 '+key+' total',sum(counts),6)
        obj[key]=[counts,list(map(mean,groups))]
        if key=='both':
            parts=[sum(a)/len(delta) for a in groups]
            check('P10 both identity',sum(parts),mean(delta))
            obj[key].extend([parts,mean(delta)])
    assess(10,obj)

def p11():
    t=X['p11']
    obj={}
    for o in ('CG','N6'):
        obs=list(cross(o))
        a=[row[2] for row in obs]
        stack=[row[3] for row in obs]
        obj[o]=[a,stack,mean(a),mean(stack)]
    averaged={}
    for scene,(x,menus,selections) in t['scenes'].items():
        rows=[]
        for options,pick in zip(menus,selections):
            m=int(pick is not None)
            h=int(scene=='A')
            chosen=options[pick] if m else 0
            before=loss(t['u'],x)
            after=loss(t['u'],x+chosen)
            a=m*(before-after)
            hi=max([gain(t['u'],v) for v in options]+[F(0)])
            rows.append([a,h*a,m*gain(t['u'],chosen),hi,int(bool(options)),before,after])
        if scene=='B': obj['B']=[r[0] for r in rows]
        if scene=='E': obj['E']=[r[3] for r in rows]
        averaged[scene]=[mean(col) for col in zip(*rows)]
    for order in t['orders']:
        data=[averaged[s] for s in order]
        a,b,s,h,count,base,after=map(sum,zip(*data))
        n=len(order)
        layer=[]
        for keys in t['strata']:
            sub=[averaged[i] for i in order if i in keys]
            layer.append([len(sub),mean(r[0] for r in sub),mean(r[1] for r in sub)])
        check('P11 paired error direction '+order,a/n,base/n-after/n)
        obj[order]=[n,count,a/n,b/n,a/count,b/count,s/h if h else None,*layer,base/n,after/n]
    # No research draw table or quantile method. Both fixed repeated order examples
    # have equal multiplicity. Adjacent ranks around each tail lie in one plateau.
    bands=[]
    for j in (2,3,4,5,6):
        low,high=sorted(obj[o][j] for o in t['orders'][1:])
        def plateau(i): return low if i<=10000 else high
        for center in (500,19500):
            check('P11 adjacent ranks '+str((j,center)),plateau(center-1),plateau(center+1))
        bands.append([plateau(500),plateau(19500)])
    obj['paired']=bands
    assess(11,obj)

def p12():
    t=X['p12']
    old=ROOT/'old'
    new=ROOT/'new'
    old.mkdir()
    new.mkdir()
    target=old/'registered.txt'
    with target.open('x',encoding='utf8') as f: f.write(t['original'])
    snapshot=lambda: [(p.name,sha256(p.read_bytes()).hexdigest()) for p in old.iterdir()]
    before=snapshot()
    # These rights are tokens for the toy writer only, not OS permissions.
    rights={old.resolve():t['acl'][0]}
    versions=[]
    fresh=[]
    folders=[]
    version=sha256(Path(__file__).read_bytes()).hexdigest()
    for k,name in enumerate(t['cells'],1):
        sub=new/name
        sub.mkdir()
        folders.append(sub.resolve())
        rights[sub.resolve()]=t['acl'][k]
        check('P12 permitted only in mock destination '+name,rights[sub.resolve()] in ('protected','restricted') and sub.resolve().parent==new.resolve(),True)
        for item in ('toy-window','toy-params'):
            with (sub/item).open('x',encoding='utf8') as stream: stream.write('dummy')
        fresh.append(sorted(p.name for p in sub.iterdir())==['toy-params','toy-window'])
        versions.append(sha256(Path(__file__).read_bytes()).hexdigest()==version)
    check('P12 registry snapshot',snapshot(),before)
    assess(12,dict(old=before==snapshot(),separate=not old.samefile(new) and len(set(folders))==4,
                   debug=t['debug'],mode=list(rights.values()),same=versions,fresh=fresh))

ORDER=('C','CG','N1','N2','N3','N4','N5','N6')
def winner(rows):
    return max(ORDER,key=lambda arm:rows[arm][2])

def roundtrip(name,rows):
    path=ROOT/name
    raw={}
    for arm in ORDER:
        idx,scale,u=rows[arm]
        raw[arm]={'id':idx,'parameter':scale,'inner_U' if arm=='C' else 'U':u}
    raw['outside']=rows['outside']
    with path.open('x',encoding='utf8') as stream:
        json.dump(raw,stream,sort_keys=True)
    read=json.loads(path.read_text(encoding='utf8'))
    items={k:[read[k]['id'],read[k]['parameter'],read[k]['inner_U' if k=='C' else 'U']] for k in ORDER}
    items.update(outside=read['outside'],winner=winner(items))
    return items

def p13():
    t=X['p13']
    for seed in t['seeds']:
        for fold in t['folds']:
            token=str(seed)+'_'+str(fold)
            # Independent finite reference: full C tie in original order, singletons elsewhere.
            original=t['candidates']
            check('P13 '+token+' scale tie',original['C'],[[0,2,1],[1,1,1]])
            prior={'C':min(original['C'],key=lambda v:v[1])}
            for arm in ORDER[1:]:
                check('P13 '+token+' singleton '+arm,len(original[arm]),1)
                prior[arm]=original[arm][0]
            best=None
            for arm in ('C','CG','N1','N2','N3','N4','N5','N6'):
                if best is None or prior[arm][2]>prior[best][2]:
                    best=arm
            check('P13 '+token+' independent pre-write',best,'CG')
            chosen={}
            for key,items in original.items():
                if key=='C':
                    chosen[key]=max(items,key=lambda r:(r[2],-r[1]))
                else:
                    chosen[key]=items[0]
            check('P13 '+token+' selected before write',chosen,prior)
            check('P13 '+token+' mock first AutoBot',chosen,t['first'])
            chosen['outside']=t['outside']
            back=roundtrip('selected_'+token+'.json',chosen)
            check('P13 '+token+' compare all before winner',{k:back[k] for k in ORDER},prior)
            check('P13 '+token+' disk vs independent',winner(back),best)
            check('P13 '+token+' hand reference',back,REF['13'])
    assess(13,back)

def p14():
    t=X['p08_14']
    obj={}
    for scene in t['rows']:
        samples=[]
        for seed in (1,2,3):
            row=menu(t,scene)
            truth=exhaustive(t,scene)
            s=0 if t['S'][scene] is None else row[t['S'][scene]]
            c=gain(t['u'],t['CG'][scene])
            h=max(row.values())
            check('P14 '+str((scene,seed))+' keys and H',[row,h],[truth,max(truth.values())])
            check('P14 '+str((scene,seed))+' inequalities',[h>=s,c-h<=c-s],[True,True])
            samples.append([h,s,c,c-h,c-s])
        obj[scene]=list(map(mean,zip(*samples)))
    for order in t['samples']:
        values=list(map(mean,zip(*(obj[s] for s in order))))
        h,s,c,left,right=values
        check('P14 '+order+' inequalities',[h>=s,left<=right],[True,True])
        obj[order]=values
    assess(14,obj)

for test in (p01,p05,p06,p07,p08,p09,p10,p11,p12,p13,p14):
    test()
check('property list',list(verdicts),['1','5','6','7','8','9','10','11','12','13','14'])
for name in PINS: read_local(name)
print('hand examples only',verdicts,'positive',len(verdicts),'single faults rejected',sum(verdicts.values()),'checks',n)
print('RESULT: PASS')
