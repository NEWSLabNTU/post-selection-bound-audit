"""Detached invented metadata only. No file reader for reference or custody."""
from pathlib import Path
from hashlib import sha256
from itertools import combinations
from binding import compare
from allowlist import CANDIDATE,classify

S=(20261006,20261007,20261008)
R='WF-MAIN-CL1313-a01'
PURPOSE='ADMIN_BINDING_ONLY'
STEPS=[('prelabel',None),('seed',S[0]),('seed',S[1]),('seed',S[2]),('pool',None)]
W=('supervisor','parent','operator_main','output','reduced','receipt','item7','readers39/items18_k31')

def token(*xs):
    return sha256(('detached-test-only/'+repr(xs)).encode()).hexdigest()

def retired_members(k,s):
    if k=='prelabel':return ()
    if k=='pool':return ('CORE_PRIVATE.json','SUPPLEMENT_PRIVATE.json')
    return ('ADMIN_PRIVATE.json','NATIVE_PRIVATE.json','REDUCED.bin')

def reference():
    history={'run':R,'host':'newslab-server-241','op':'01a27483-73bf-7a93-9cc9-e91ebdeb2a23',
             'attempt':1,'downstream_release':False,'origin':token('ref')}
    history.update({n:token(n) for n in
                    'archive manifest prepared tree handler receiver plan internal envelope'.split()})
    history['meta']={str(n):token(n) for n in (9763,9767,9771,9772)}
    history['writers']={w:token('writer',w) for w in W}
    history['member_evidence']={str(seed) if seed else k:
        {n:token('member',seed,n) for n in retired_members(k,seed)} for k,seed in STEPS if k!='prelabel'}
    return history

def custody():
    def rec(n,**rest):
        return dict(n=n,rc=0,meta=token(n),**rest)
    msg=dict(run=R,host='newslab-server-241',op='01a27483-73bf-7a93-9cc9-e91ebdeb2a23',
             attempt=1,downstream_release=False)
    package=dict(tree=token('tree'),prepared=token('prepared'),manifest=token('manifest'))
    programs=dict(handler=token('handler'),receiver=token('receiver'))
    c=dict(msg,origin=token('source'))
    c['9763']=rec(9763,tree=token('tree'),issued=False)
    c['9767']=rec(9767,archive=token('archive'),issued=False,**package)
    c['9771']=rec(9771,scope='WF_SUMMARY_ONLY',seeds=list(S),envelope=token('envelope'),
                   reviewed_manifest=token('manifest'),scope_programs=programs.copy(),
                   **msg,**programs,**package)
    c['9772']=rec(9772,envelope=token('envelope'),pid=100)
    c['runtime']=dict(callback_pid=100,plan=token('plan'),envelope=token('envelope'),
                      writers={w:token('writer',w) for w in W},**programs,**package)
    chain=c['chain']=dict(plan=token('plan'),internal=token('internal'),downstream_release=False,
                          parent=101,exits=[],records=[])
    prev=token('plan')
    for i,(kind,seed) in enumerate(STEPS):
        pid=i+200
        st=dict(digest=token('start',i),index=i,previous=prev,at=10*i+1,parent=101,plan=token('plan'))
        cm=dict(digest=token('commit',i),start=st['digest'],previous=prev,parent=101,pid=pid,
                role=kind,seed=seed,plan=token('plan'),at=10*i+2,
                files={k:token('member',seed,k) for k in retired_members(kind,seed)})
        w=dict(digest=token('wait',i),parent=101,pid=pid,at=10*i+3,start=st['digest'],rc=0)
        ex=dict(digest=token('exit',i),pid=pid,rc=0,wait=w['digest'],commit=cm['digest'])
        chain['records'].append(dict(start=st,commit=cm,wait=w,exit=ex))
        prev=ex['digest']
        chain['exits'].append(prev)
    return c

class Ref:
    def authenticated_reference(self,run,purpose,handle):
        if (run,purpose)==(R,PURPOSE):return handle
class Src:
    def authenticated_custody(self,run,purpose,handle):
        if (run,purpose)==(R,PURPOSE):return handle

def test(o):
    n=0
    def chk(label,x,y):
        nonlocal n
        print(label,'expected',x,'observed',y,file=o,flush=True)
        if x!=y or type(x)!=type(y):raise SystemExit('unexpected result: '+label)
        n+=1
    def exercise(r,c):
        result=compare(Ref(),Src(),r,c)
        if result['downstream_release'] is not False:raise SystemExit('release')
        return result
    a=exercise(reference(),custody())
    chk('same identities','MATCH',a['overall'])
    chk('no release',False,a['downstream_release'])
    chk('no external source','UNPROVEN',compare(None,None,None,None)['overall'])
    chk('missing reference','UNPROVEN',exercise(None,custody())['overall'])
    chk('same provider rejected','UNPROVEN',compare(a,a,reference(),custody())['overall'])
    for k,path,bad in [
        ('same origin',('origin',),token('ref')),
        ('wrong host',('host',),'other'),
        ('wrong receipt',('9763','meta'),token('wrong')),
        ('wrong install',('9767','manifest'),token('wrong')),
        ('wrong scope',('9771','scope'),'other'),
        ('wrong attempt',('9771','attempt'),True),
        ('wrong envelope',('9772','envelope'),token('wrong')),
        ('wrong callback',('runtime','callback_pid'),99),
        ('handler swap',('runtime','handler'),token('receiver')),
        ('receiver swap',('runtime','receiver'),token('handler')),
        ('wrong origin writer',('runtime','writers','output'),token('x')),
        ('wrong role',('chain','records',2,'commit','role'),'pool'),
        ('wrong predecessor',('chain','records',2,'start','previous'),token('x')),
        ('wrong wait',('chain','records',4,'wait','rc'),3),
        ('wrong commit',('chain','records',0,'exit','commit'),token('x')),
        ('wrong pool member',('chain','records',4,'commit','files','CORE_PRIVATE.json'),token('x')),
        ('downstream',('chain','downstream_release'),True)]:
        c=custody()
        target=c
        for key in path[:-1]:target=target[key]
        target[path[-1]]=bad
        chk(k,'CONFLICT',exercise(reference(),c)['overall'])
    for i,s in enumerate(S,1):
        c=custody()
        c['chain']['records'][i]['commit']['seed']=S[i%3]
        chk(str(s)+' wrong seed','CONFLICT',exercise(reference(),c)['steps'][str(s)]['commit_link'])
        c=custody()
        c['chain']['records'][i]['commit']['files']['REDUCED.bin']=token('member',S[i%3],'REDUCED.bin')
        chk(str(s)+' wrong member','CONFLICT',exercise(reference(),c)['overall'])
        r=reference()
        r['member_evidence'][str(s)].pop('REDUCED.bin')
        missing=exercise(r,custody())
        chk(str(s)+' historical member pin absent','UNPROVEN',missing['overall'])
        chk(str(s)+' recorded member remains separate','MATCH',
            missing['steps'][str(s)]['recorded_members']['REDUCED.bin'])
    c=custody()
    c['runtime'].pop('receiver')
    partial=exercise(reference(),c)
    chk('bound receiver distinct','MATCH',partial['source']['receiver.bound'])
    chk('missing actual receiver','UNPROVEN',partial['source']['receiver.loaded'])
    chk('no individual pin echoed',False,any(token(k) in repr(a) for k in ['tree','handler','plan','internal']))
    def classified(path,passed=S):return classify(path,passed=passed)
    chk('all selector leaves review only',True,all(classified(p)=='REVIEW_ONLY' for p in CANDIDATE))
    chk('only expected core metrics',True,{'E','H','Hdel','W','Hcomb'}=={p[3] for p in CANDIDATE if p[0]=='CORE'})
    for s in S:
        chk(str(s)+' stored band','REVIEW_ONLY',classified(('CORE',2,s,'H','ci95',1)))
        chk(str(s)+' no derived median band','BLOCKED',classified(('CORE',2,s,'Hcomb','median_ci95',1)))
        chk(str(s)+' nonpassing','INELIGIBLE',classified(('CORE',2,s,'H','n'),()))
    for pair in combinations(S,2):
        root=('SIDE','pairs',pair)
        chk(str(pair)+' only six families',True,{p[3:5] for p in CANDIDATE if p[:3]==root}==
            {(0,'T1'),(0,'T2'),(0,'T4'),(1,'T1'),(1,'T2'),(1,'T3')})
        chk(str(pair)+' block old T3','BLOCKED',classified(root+(0,'T3',pair,'ratio')))
        chk(str(pair)+' allow other T3','REVIEW_ONLY',classified(root+(1,'T3','same')))
        chk(str(pair)+' lost support','INELIGIBLE',classified(root+(1,'T3','same'),(pair[0],)))
        chk(str(pair)+' other pair','BLOCKED',classified(root+(0,'T4',(pair[0],pair[0]),'exact')))
    for k,bad in enumerate([('CORE',2,S[0],'H','ci95'),('CORE',2,S[0],'H','ci95',True),
                            ('SIDE','pairs',S[:2],0,'T2','five',5),('SIDE','arms'),('CORE',0),
                            ('CORE',2,S[0],'unlisted','mean'),('CORE',2,S[0],'H','prefix'),
                            ('SIDE','pairs',S[:2],1,'T2',S[:2],'terms',5,'point')]):
        chk('blocked leaf '+str(k),'BLOCKED',classified(bad))
    chk('unverified gate','UNPROVEN',classified(('CORE',2,S[0],'H','n'),None))
    print('Synthetic checks',n,'only. No real observation or authority.',file=o)
if __name__=='__main__':
    with (Path(__file__).resolve().parent/'records/detached.txt').open('x',encoding='utf8',newline='\n') as o:
        test(o)
