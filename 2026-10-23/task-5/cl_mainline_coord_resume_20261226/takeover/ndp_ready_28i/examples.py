"""Fictional hand-built fixtures and independent one-field expectations."""
from copy import deepcopy
from ready import assess

A, B, C = '06', '07', '08'
M = 'NDPNet'
seeds = (A, B, C)
small = (('N1','0.1'), ('N1b','0.1'), ('N2','0.01'), ('N2','0.1'))
large = (('N1','0.3'), ('N1','1.0'), ('N1','3.0'),
         ('N1b','0.3'), ('N1b','1.0'), ('N1b','3.0'))
arms = small + large
indices = {arm: 'fiction-' + str(i) for i,arm in enumerate(arms)}


def stock(s, arm):
    return dict(identity=(M,s,*arm,indices[arm]), ref='mock-' + s + '-'.join(arm),
                sealed=True, inventoried=True, digest_bound=True)


def event(s, stage, named, state='completed'):
    binding = (M,s,stage,tuple((*k,indices[k],stock(s,k)['ref']) for k in named))
    rec = dict(state=state,release=binding)
    if state == 'completed':
        rec.update(entry=binding,success=True)
    elif state == 'pending':
        rec.update(entry_plan=binding)
    return rec


def fixture():
    shared = dict(signed_disposition=True, strict_ten_windows=True, exact_version=True,
                  main_card_released=True, integrity_clear=True, original_indices=indices.copy())
    rows = {}
    for s in seeds:
        z = {'original_zero':True}
        for m in ('N2','N1b'):
            z[m] = dict(R_path=True,V=True,configuration=True,receipt=(M,s,m))
        rows[s] = dict(zero=z,model_pass=(M,s,'pass'), t1='completed', usable=True,
                       small={k:stock(s,k) for k in small}, curve={k:stock(s,k) for k in large},
                       scope=dict(arms=large,before_release=True,independent=True),
                       T3=event(s,'T3',small),T4=event(s,'T4',large),
                       saved={k:dict(permitted_keys=True,permitted_scalars=True,defined=True)
                              for k in arms})
        for name in ('W17','W19'):
            rows[s][name] = dict(state='completed',permission=True,capacity=True,
                                 completion=(M,s,name))
    return {'global':shared,'rows':rows}


def ask(case):
    return assess(case['global'],case['rows'])


def val(x, path):
    for k in path:
        x=x[k]
    return x


count=0
def check(label, observed, expected):
    global count
    count+=1
    print(count,label,'expected=',expected,'observed=',observed,flush=True)
    if observed != expected:
        raise AssertionError(label)


def change(case,path,value):
    other=deepcopy(case)
    val(other,path[:-1])[path[-1]]=value
    return other


def pair(group, case, path, value, query, before, after, required=None):
    a=val(ask(case),query)
    b=val(ask(change(case,path,value)),query)
    tag=group+' '+str(path)+' '+str(query)
    check(tag,(a.state,b.state),(before,after))
    if required:
        check(group+' cause '+required, required in b.gaps, True)


def field(s,stage):
    return ('seeds',s,stage)


def row(s,*parts):
    return ('rows',s,*parts)


def run():
    full=fixture()
    control=deepcopy(full)
    out=ask(full)
    check('functional: input unchanged',full==control,True)
    for s in seeds:
        check('complete '+s,[out['seeds'][s][n].state for n in ('W16','W17','W18','W19','W20')],
              ['covered','completed','completed','completed','completed'])
    for key in ('signed_disposition','strict_ten_windows'):
        pair('Z',full,('global',key),None,field(A,'W16'),'covered','missing','W15.'+key)
    pair('Z',full,row(B,'zero','original_zero'),False,field(B,'W16'),'covered','missing')
    for m,other in [('N1b','N2'),('N2','N1b')]:
        for k in ('R_path','V','configuration','receipt'):
            p=row(A,'zero',m,k)
            pair('Z',full,p,None,field(A,'W16.'+m),'covered','missing',A+'.'+m+'.'+k)
            pair('Z isolated',full,p,None,field(A,'W16.'+other),'covered','covered')
    prep=fixture()
    prep['rows'][A].update(t1=None,usable=None,T3=None,T4=None)
    prep['rows'][A]['W19']=dict(state='pending',permission=True,capacity=True)
    for stage in ('W19','W17'):
        prod=deepcopy(prep)
        prod['rows'][A][stage]=dict(state='pending',permission=True,capacity=True)
        for flag in ('capacity','permission'):
            pair('P',prod,row(A,stage,flag),False,field(A,stage),'covered','missing')
        pair('P',prod,('global','main_card_released'),None,field(A,stage),'covered','missing')
    pair('P',prep,row(A,'W17','completion'),None,field(A,'W19'),'covered','missing')
    pair('P own',prep,row(B,'W17','completion'),None,field(A,'W19'),'covered','covered')
    pair('P',prep,row(A,'W17','state'),'interrupted',field(A,'W17'),'completed','stop')
    pair('P',prep,row(A,'zero','N2','V'),False,field(A,'W19'),'covered','missing')
    r=fixture()
    r['rows'][A].update(T3=event(A,'T3',small,'pending'),T4=None,curve={},scope=None,W19=None)
    r['rows'][C].update(usable=False,T3=None,T4=None)
    t=fixture()
    t['rows'][A]['T4']=event(A,'T4',large,'pending')
    for s in seeds:
        pair('M',r,row(s,'model_pass'),None,field(A,'W18'),'covered','missing',s+'.model_pass')
        pair('M',t,row(s,'model_pass'),None,field(A,'W20'),'covered','missing')
        for arm in small:
            pair('I',r,row(s,'small',arm),None,field(A,'W18'),'covered','missing',
                 s+'.small.'+arm[0]+'@'+arm[1]+'.absent')
    for k in ('exact_version','integrity_clear'):
        pair('M',r,('global',k),None,field(A,'W18'),'covered','missing')
    for k,v in [('identity',(M,B,*small[0],'other')),('ref',''),('inventoried',False),
                ('digest_bound',False),('sealed',False),('ref',stock(C,small[1])['ref'])]:
        pair('I',r,row(C,'small',small[0],k),v,field(A,'W18'),'covered','missing')
    pair('I',r,('global','original_indices',small[0]),'fake',field(A,'W18'),'covered','missing')
    extra=dict(r['rows'][A]['small'])
    extra[('N2+O','0.1')]=stock(A,small[1])
    pair('I',r,row(A,'small'),extra,field(A,'W18'),'covered','missing')
    pair('I',r,row(C,'small'),{},field(A,'W18'),'covered','missing')
    for k in ('release','entry_plan'):
        pair('R',r,row(A,'T3',k),None,field(A,'W18'),'covered','missing',A+'.T3.'+k)
        pair('C',t,row(A,'T4',k),None,field(A,'W20'),'covered','missing',A+'.T4.'+k)
    pair('R',r,row(A,'T3','release'),event(B,'T3',small)['release'],field(A,'W18'),'covered','missing')
    pair('R',r,row(B,'T3','entry'),None,field(A,'W18'),'covered','covered')
    pair('R',r,row(A,'t1'),None,field(A,'W18'),'covered','missing')
    pair('S',r,row(A,'usable'),False,field(A,'W18'),'covered','skip')
    pair('S',r,row(A,'t1'),'interrupted',field(A,'W18'),'covered','stop')
    skip=change(t,row(A,'T3'),dict(state='skipped',reason='fiction'))
    pair('S',skip,row(A,'T3','state'),'interrupted',field(A,'W20'),'skip','stop')
    pair('S',skip,row(A,'T3','entry'),'unexpected',field(A,'W18'),'skip','stop')
    pair('S',t,row(A,'T3','success'),False,field(A,'W20'),'covered','stop')
    pair('S',t,row(A,'T3','state'),'interrupted',field(A,'W20'),'covered','stop')
    pair('S',full,row(A,'T4','state'),'interrupted',field(A,'W20'),'completed','stop')
    pair('S',t,row(A,'T4','entry'),'unexpected',field(A,'W20'),'covered','stop')
    for k,v in [('arms',()),('arms',(small[0],)),('arms',(large[0],)*2),
                ('independent',False),('before_release',False)]:
        pair('C',t,row(A,'scope',k),v,field(A,'W20'),'covered','missing')
    for k,v in [('sealed',False),('ref',''),('digest_bound',None),('identity',None)]:
        pair('C',t,row(A,'curve',large[0],k),v,field(A,'W20'),'covered','missing')
    for k,v in [('release',None),('entry',None)]:
        pair('C',t,row(A,'T3',k),v,field(A,'W20'),'covered','missing')
    pair('C',t,row(A,'T3'),event(A,'T3',small,'pending'),field(A,'W20'),'covered','missing')
    pair('C',t,row(A,'T4','release'),event(A,'T3',small)['release'],field(A,'W20'),'covered','missing')
    partial=fixture()
    named=large[:1]
    arm=named[0]
    ref=stock(A,arm)['ref']
    partial['rows'][A]['scope']['arms']=named
    partial['rows'][A]['T4']=event(A,'T4',named)
    partial['rows'][A]['W19'].update(state='partial',completion=None,
            completed_blocks={arm:(M,A,'W19',*arm,indices[arm],ref)})
    pair('L',partial,row(A,'curve',arm,'ref'),'new',field(A,'W20'),'completed','unverified_completion')
    pair('L',partial,row(A,'W19','completed_blocks'),{},field(A,'W20'),'completed','unverified_completion')
    pair('L',partial,row(A,'scope','arms'),large,field(A,'W20'),'completed','unverified_completion')
    pair('L',partial,row(A,'curve',large[1]),None,field(A,'W20'),'completed','completed')
    check('L late no mean',ask(partial)['merge']['display_only'][large[1]].state,'missing')
    for key,batch in [('interpretation',small),('display_only',large)]:
        for arm in batch:
            q=('merge',key,arm)
            for f in ('permitted_keys','permitted_scalars','defined'):
                pair('J',full,row(B,'saved',arm,f),False,q,'covered','missing')
            pair('J',full,row(C,'usable'),False,q,'covered','missing')
            pair('J isolated',full,row(B,'saved',arm,'defined'),False,
                 ('merge',key,batch[1] if arm==batch[0] else batch[0]),'covered','covered')
    pair('J',full,row(C,'curve'),{},('merge','interpretation',small[0]),'covered','covered')
    pair('U',r,row(A,'usable'),1,field(A,'W18'),'covered','missing')
    pair('U',r,row(B,'model_pass'),(M,A,'pass'),field(A,'W18'),'covered','missing')
    pair('U',r,row(A,'T3','state'),'unknown',field(A,'W18'),'covered','unknown')
    check('U empty',ask({'global':{},'rows':{}})['seeds'][A]['W16'].state,'missing')
    print('FINISHED checks',count)


if __name__=='__main__':
    run()
