"""Synthetic only (research 11, 2026-12-22). Status export statx.py / validate_stat.py / receive_stat.py.
Builds on synthetic_sum2.py (its fake DenseTNT files in the real producers' structures, its fake Linux and canary).
Adds the projection records in the structures of projected.seed() and projected.site() / projection_sign_joint.build()
(join30 tree). Every field the owner did not list carries the canary, which must never reach the output.
The exact here-document Python of the rendered request runs in memory against the fake Linux. No station, real
receipts, keys, locks, permissions or counters.
usage (from T5): python -I -B cl1329_keyan11/dense_t1_sum/synthetic_stat.py"""
import copy, hashlib, io, json, math, sys
from pathlib import Path
from unittest.mock import patch
from contextlib import ExitStack
from types import SimpleNamespace as NS

DIR=Path(__file__).resolve().parent
sys.path.insert(0,str(DIR))
import synthetic_sum2 as syn
import statx as f, receive_stat as pc, validate_stat as validate
CODE=(DIR/'statx.py').read_bytes()
CANARY=syn.CANARY
S=list(f.SEEDS)
J='restricted/joint.json'
STATIC=pc.static_fields(f)
REJECTS=0
HOLDS=set()
check=syn.check


def seed_projection(s,status='complete',fail=None,equal=True,draws=4000):
    seq=dict(item12_sha256=CANARY,hook_sha256=CANARY,equal=equal,draws=draws)
    x=dict(analysis=CANARY,status=status,seed=int(s),site_index=CANARY,donor_sequence=seq,bindings=CANARY)
    if status=='complete':
        x.update(point=CANARY,companion=CANARY,intervals=CANARY,replicates=CANARY,support=CANARY,suppressed=CANARY,
                 order_sha256=CANARY,bootstrap_order_sha256=CANARY,failure=None)
    else:
        x['failure']=fail
    return x


def joint_projection(statuses):
    failed=any(st!='complete' for st,_ in statuses.values())
    return dict(analysis=CANARY,status='failed' if failed else 'complete',gates=CANARY,passing=CANARY,
                n_passing=CANARY,analysis_status={s:{'status':st,'category':c} for s,(st,c) in statuses.items()},
                seeds=CANARY,site=CANARY,disclosure=CANARY,final_list_sha256=CANARY,bindings=CANARY,site_index=CANARY)


def build(seeds=None,joint=None):
    """seeds: {seed: projection record}; joint: extension.projection record. Receipts are recomputed."""
    blobs=dict(syn.BLOBS)
    j=json.loads(blobs[J])
    for s in S:
        key='restricted/'+s+'/seed.json'
        v=json.loads(blobs[key])
        v['projection']=(seeds or {}).get(s,seed_projection(s))
        blobs[key]=f.canon(v)
        j['receipts'][s]=f.sha(blobs[key])
    j['extension']['projection']=joint if joint is not None else joint_projection({s:('complete',None) for s in S})
    blobs[J]=f.canon(j)
    blobs['restricted/'+S[1]+'/components.npz']=CANARY.encode()
    return blobs


BLOBS=build()
with patch.object(pc,'FP',syn.FP):
    SCRIPT,BIND=pc.render(f,CODE,syn.RAW,syn.FP,syn.CFG,syn.RECEIPT)


def run(blobs,wrong=None,script=SCRIPT,host='newslab-server-241'):
    # Execute the exact here-document in memory. No interpreter subprocess or host call.
    code=script.split(b"<<'PY'\n",1)[1].rsplit(b'\nPY\n',1)[0]
    mock=syn.FakeLinux(blobs,wrong)
    stream=io.BytesIO()
    modules={'pwd':NS(getpwuid=lambda uid:NS(pw_name='thsxw')),
             'socket':NS(gethostname=lambda:host),
             'os':mock,'sys':NS(flags=sys.flags,dont_write_bytecode=sys.dont_write_bytecode,float_info=sys.float_info,
                                stdout=NS(buffer=stream))}
    import builtins
    def local(name,*args,**kw):
        if name in modules:return modules[name]
        return builtins.__import__(name,*args,**kw)
    env={'__builtins__':dict(vars(builtins),__import__=local)}
    try: exec(compile(code,'synthetic_only','exec'),env)
    except SystemExit as e:rc=e.code
    else:raise AssertionError
    so=stream.getvalue()
    check(CANARY.encode() not in so)
    if rc==0:
        check(mock.files==list(f.ALLOWED))
    for never in ('restricted/'+S[0]+'/actions.jsonl','restricted/'+S[1]+'/components.npz',
                  'restricted/restricted_summary.json'):
        check(never not in mock.files)
    return rc,so


def verify(blobs):
    rc,so=run(blobs)
    check(rc==0)
    return json.loads(pc.verify(f,validate,so,BIND))['groups']


def denied(blobs,field,wrong=None,host='newslab-server-241'):
    global REJECTS
    rc,so=run(blobs,wrong,host=host)
    check(rc==1 and so==('HOLD '+field+'\n').encode() and field in STATIC)
    HOLDS.add(field)
    REJECTS+=1


def reject(fn,*args):
    global REJECTS
    try:fn(*args)
    except Exception:REJECTS+=1
    else:raise AssertionError('accepted')


def mutate(key,fn,blobs=None):
    blobs=dict(BLOBS if blobs is None else blobs)
    v=json.loads(blobs[key])
    fn(v)
    blobs[key]=f.canon(v)
    return blobs


def checks():
    ok={'status':'complete','failure':None,'donor_sequence':{'equal':True,'draws':4000}}
    a=verify(BLOBS)
    check(a=={'joint':{'status':'complete','failure':None,
                       'analysis_status':{s:{'status':'complete','category':None} for s in S}},
              'seeds':{s:ok for s in S}})
    # one seed failed before the donor check (as projected.seed): status, stage, category, flag, no draws
    fail=dict(stage='prepare',category='projection_binding')
    seeds={S[1]:seed_projection(S[1],'failed',fail,False,None)}
    b=verify(build(seeds,joint_projection({S[0]:('complete',None),S[1]:('failed','projection_binding'),
                                           S[2]:('complete',None)})))
    check(b['joint']['status']=='failed' and b['joint']['analysis_status'][S[1]]=={'status':'failed',
          'category':'projection_binding'} and b['joint']['failure'] is None)
    check(b['seeds'][S[1]]=={'status':'failed','failure':fail,'donor_sequence':{'equal':False,'draws':None}})
    # donor sequence mismatch after the draws were counted (as projected.seed with C.Stop)
    seeds={s:seed_projection(s,'failed',dict(stage='compute',category='donor_sequence_mismatch'),False,3999)
           for s in S}
    c=verify(build(seeds,joint_projection({s:('failed','donor_sequence_mismatch') for s in S})))
    check(all(c['seeds'][s]['donor_sequence']=={'equal':False,'draws':3999} for s in S))
    # unexpected exception in the joint reading (as projected.site): no analysis_status, failure kept
    site=dict(analysis=CANARY,site_index=CANARY,status='failed',failure=dict(stage='reading',
              category='unexpected_KeyError'))
    d=verify(build(None,site))
    check(d['joint']=={'status':'failed','analysis_status':None,'failure':{'stage':'reading',
                                                                          'category':'unexpected_KeyError'}})
    # holds: anything outside the bounded vocabulary is refused by field name, never passed on
    P=lambda fn:mutate(J,lambda x:fn(x['extension']['projection']))
    denied(P(lambda p:p.update(status='Failed: secret text')),'projection.status')
    denied(P(lambda p:p.update(status=1)),'projection.status')
    denied(P(lambda p:p['analysis_status'][S[0]].update(category='value 1.234 mm')),'projection.analysis_status.'+S[0])
    denied(P(lambda p:p['analysis_status'][S[2]].update(status='interpreted')),'projection.analysis_status.'+S[2])
    denied(P(lambda p:p['analysis_status'][S[2]].update(point=0.5)),'projection.analysis_status.'+S[2])
    denied(P(lambda p:p['analysis_status'].pop(S[1])),'projection.analysis_status')
    denied(P(lambda p:p.update(analysis_status=[1,2,3])),'projection.analysis_status')
    denied(P(lambda p:p.update(failure=dict(stage='reading',category='Traceback: x=1'))),'projection.failure')
    denied(P(lambda p:p.update(failure=dict(stage='reading',category='ok',message=CANARY))),'projection.failure')
    denied(P(lambda p:p.update(failure=dict(stage='Reading x',category='ok'))),'projection.failure')
    denied(mutate(J,lambda x:x['extension'].pop('projection')),'projection')
    denied(mutate(J,lambda x:x.pop('extension')),'extension')
    for i,s in enumerate(S):
        key='restricted/'+s+'/seed.json'
        def seal(blobs,s=s):
            return mutate(J,lambda x:x['receipts'].update({s:f.sha(blobs['restricted/'+s+'/seed.json'])}),blobs)
        Q=lambda fn,key=key,seal=seal:seal(mutate(key,lambda x:fn(x['projection'])))
        denied(seal(mutate(key,lambda x:x.pop('projection'))),s+'.projection')
        denied(Q(lambda p:p.update(status='ok')),s+'.projection.status')
        denied(Q(lambda p:p.update(status='failed',failure=dict(stage='compute',category='nan at 0.25'))),
               s+'.projection.failure')
        denied(Q(lambda p:p.update(status='failed',failure=dict(stage='Compute',category='donors'))),
               s+'.projection.failure')
        denied(Q(lambda p:p.update(failure='text')),s+'.projection.failure')
        for bad in ('yes',1,None):
            denied(Q(lambda p,bad=bad:p['donor_sequence'].update(equal=bad)),s+'.projection.donor_sequence')
        for bad in (1.5,-1,True,'4000',10**8):
            denied(Q(lambda p,bad=bad:p['donor_sequence'].update(draws=bad)),s+'.projection.donor_sequence')
        denied(Q(lambda p:p['donor_sequence'].pop('draws')),s+'.projection.donor_sequence')
        # authentication of the four files (unchanged from sumx2): receipts, identity, gates
        denied(mutate(J,lambda x:x['receipts'].update({s:'1'*64})),s+'.seed_sha256')
        denied(mutate(key,lambda x:x.update(model='other')),s+'.seed_sha256')
        for change in (lambda x:x.update(binding='2'*64),lambda x:x.update(scope='E9'),lambda x:x.update(seed=1),
                       lambda x:x['gate'].update(**{'pass':False})):
            denied(seal(mutate(key,change)),s+'.identity')
        denied(seal(mutate(key,lambda x:x['gate'].update(point=0.25))),'gates.'+s)
    # joint.json authenticated by the 24 F0-29 fingerprints of the accepted main table, adjacent float fails
    for s in f.GROUPS:
        for k in f.FIELDS:
            def bump(x,s=s,k=k):
                c=(x if s=='joint' else x['per_seed'][s])['views']['F0-29'][k]
                c.update(point=math.nextafter(c['point'],math.inf))
            denied(mutate(J,bump),s+'.'+k)
    denied(mutate(J,lambda x:x.update(scope='E9')),'identity')
    denied(mutate(J,lambda x:x.update(passing=[20261006,20261008])),'passing')
    denied(mutate(J,lambda x:x.pop('receipts')),'receipts')
    bad=dict(BLOBS)
    bad[J]=b'{"model":"DenseTNT",'+bad[J][1:]
    denied(bad,'joint')
    for error,field in [('owner','file'),('type','file'),('mode','directory'),('missing','schema'),('link','file')]:
        denied(BLOBS,field,error)
    denied(BLOBS,'host',host='other-host')
    # the PC return check refuses keys, numbers and text outside the contract
    for path,value in ((('joint','status'),'interpreted'),(('joint','failure'),{'stage':'x','category':'a b'}),
                       (('joint','point'),0.5),(('seeds',S[0],'donor_sequence','hook_sha256'),'0'*64),
                       (('seeds',S[1],'donor_sequence','draws'),2.5),(('seeds',S[2],'failure'),'text'),
                       (('joint','analysis_status',S[0],'category'),'value 1.2')):
        other=copy.deepcopy(a)
        node=other
        for k in path[:-1]:node=node[k]
        node[path[-1]]=value
        reject(validate.accepted,other)
    reject(pc.verify,f,validate,run(BLOBS)[1],syn.CFG)
    reject(pc.verify,f,validate,b'STAT '+b'{}'+b'\n',BIND)
    reject(pc.verify,f,validate,b'SUMX '+run(BLOBS)[1][5:],BIND)


def handoff(scenario):
    # As synthetic_sum2.handoff, for receive_stat: memory file system, mock ACL, mock transport.
    fs={'LOG':'root','LOG/index.jsonl':''}
    calls=[]
    class Owner:
        def identity(self):pass
        def hold(self,path):check(path.name=='LOG')
        def existing(self,path,folder):check(path.name=='LOG/index.jsonl')
        def protect(self,path,fresh):
            check(fresh and path.name not in fs)
            fs[path.name]='owner'
        def private(self,path,folder):
            check(path.name in fs)
            if scenario=='wrong_acl' and path.name=='EVENT/request.sh':
                raise RuntimeError('synthetic acl')
    def fake_ssh(cmd,input,capture_output,timeout):
        check(cmd[-2]=='thsxw@10.4.42.241' and input==SCRIPT and capture_output and timeout==160)
        check(fs['EVENT/sent']==f.sha(input).encode())
        calls.append(1)
        if scenario=='timeout':raise pc.subprocess.TimeoutExpired('sim',1)
        if scenario=='io':raise OSError()
        blobs=mutate(J,lambda v:v['extension']['projection'].update(status='bad text')) if scenario=='hold' else BLOBS
        rc,so=run(blobs,script=input)
        if scenario=='extra':so+=b'extra\n'
        return NS(returncode=rc,stdout=so,stderr=b'bad' if scenario=='stderr' else b'')
    with ExitStack() as stack:
        def fake_checked(path,h):
            if path==pc.HERE/'statx.py':
                check(h==f.sha(CODE))
                return CODE
            if path.name=='DENSE_FOUR_POINTS24_01.json':
                check(h==syn.FP)
                return syn.RAW
            check(path.name in ('ORDER_OWNER_DENSE_T1_STAT_20261222.md','exit_log.py','ssh_log.py'))
            return b'unused synthetic stub'
        def fake_load(path,name,h):
            check(h=={'statx':pc.CODE,'statx_validate':pc.CHECK,'statx_acl':pc.ACL}[name])
            return {'statx':f,'statx_validate':validate,'statx_acl':Owner()}[name]
        for key,val in dict(EVENT=syn.MemPath(fs,'EVENT'),LOG=syn.MemPath(fs,'LOG'),checked=fake_checked,
                            load=fake_load,FP=syn.FP,CODE=f.sha(CODE),configuration=lambda _:syn.CFG,
                            RECEIPT=syn.RECEIPT,os=NS(fsync=lambda _:None,path=NS(lexists=lambda x:x.name in fs)),
                            subprocess=NS(run=fake_ssh,TimeoutExpired=pc.subprocess.TimeoutExpired)).items():
            stack.enter_context(patch.object(pc,key,val))
        def call():return pc.custody(f,validate,Owner(),SCRIPT,BIND)
        if scenario=='entry':
            flags=dict.fromkeys(pc.FLAGS,True)
            def enter(g,digest=f.sha(SCRIPT)):
                return pc.receive_once(request_sha256=digest,preconditions=g)
            for missing in flags:
                check(enter(dict(flags,**{missing:False}))=={'hold':'custody'})
            check(enter(dict(flags,extra=True))=={'hold':'custody'})
            check(enter(flags,f.sha(b'other request'))=={'hold':'custody'})
            check('EVENT' not in fs and not calls)
            check(pc.offline()['request_sha256']==f.sha(SCRIPT))
            check(enter(flags)['accepted']==f.sha(fs['EVENT/statx.json']))
            check(enter(flags)=={'hold':'custody'} and len(calls)==1)
            check(pc.offline()=={'hold':'offline'})
            return
        if scenario=='ok':
            info=call()
            check(info['accepted']==f.sha(fs['EVENT/statx.json']) and info['binding']==BIND)
            check(fs['LOG/0001_10.4.42.241/stdout.txt']==b'STAT '+fs['EVENT/statx.json']+b'\n')
        elif scenario=='hold':
            check(call()['hold']=='projection.status')
        else:reject(call)
        reject(call)
    check(('EVENT/statx.json' in fs)==(scenario=='ok'))
    check(len(calls)==int(scenario!='wrong_acl'))


if __name__=='__main__':
    checks()
    for case in ('ok','extra','hold','timeout','io','stderr','wrong_acl','entry'):
        handoff(case)
    print('SYNTHETIC ONLY | status export statx %s | validator %s | receive %s'%(f.sha(CODE),pc.CHECK,
          hashlib.sha256((DIR/'receive_stat.py').read_bytes()).hexdigest()))
    print('rejected=%d distinct hold fields=%d (all in the receive static list)'%(REJECTS,len(HOLDS)))
    print('4 virtual files read in the allowed order; restricted_summary.json, actions.jsonl and components.npz '
          'present but never opened; no canary in any output')
    print('accepted shapes: all complete; one seed failed at prepare; donor mismatch after draws; joint reading failed')
    print('mock custody ok/extra/hold/timeout/io/stderr/wrong_acl and the duplicate stop after each PASS')
    print('mock receive_once: %d precondition failures and a wrong request digest held before the lock, '
          '1 acceptance, duplicate blocked'%len(pc.FLAGS))
    print('RESULT: PASS')
