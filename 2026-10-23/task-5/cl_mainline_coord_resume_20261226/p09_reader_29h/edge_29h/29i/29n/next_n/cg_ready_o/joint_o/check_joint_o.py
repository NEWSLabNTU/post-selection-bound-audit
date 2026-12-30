"""Synthetic boundary checks only. Real in-process projection, cursor and fit engine."""
from multiprocessing import get_context
from pathlib import Path
import json
import sys
from types import ModuleType

HERE=Path(__file__).resolve().parent
OUT=HERE/'records'
WF=HERE.parents[7]/'cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n'
sys.path[:0]=[str(HERE),str(HERE.parent),str(WF/'cg_ready_o')]
import cg_supervisor_o as sup

raw=(WF/'step_o/cg_single.py').read_bytes()
sup.need(sup.digest(raw)==sup.PROGRAM,'engine')
cg=ModuleType('cg_single')
sys.modules['cg_single']=cg
exec(compile(raw,'cg_single.py','exec'),vars(cg))
import fixture_joint as test
import joint_o as j
from launch_ready import _prepare, run_one
from reader_ready import DevelopmentCursor

A,B,C=cg.SEEDS
N=test.N
H,W=sup.digest,sup.wire


def check(label,seen,expected):
    print(label,'observed',seen,'expected',expected,flush=True)
    if seen!=expected:
        raise AssertionError(label)


def make(case):
    def root(name):
        p=OUT/case/name
        p.mkdir(parents=True)
        info=p.stat()
        return sup.Root(str(p),info.st_dev,info.st_ino)
    tickets=tuple(sup.Ticket(seed,'pc-'+case+str(seed),H(test.Fiction(seed).raw)) for seed in cg.SEEDS)
    plan=sup.Plan(case,'PC_SYNTHETIC',H(b'pc'),tickets,root('admin'),root('private'))
    sup._once(plan.admin,'synthetic.stream',test.STORE)
    return plan


def child(plan,seed):
    fixture=test.Fiction(seed)
    operator=test.Port(plan,fixture)
    prepared=[]
    trace=[]
    audits=[]
    def prepare(**kw):
        p=_prepare(**kw,profile='PC_SYNTHETIC',src=fixture.src)
        prepared.append(p)
        return p
    def watch(frame,event,result):
        if event!='call' or not prepared:
            return
        code=frame.f_code
        p=prepared[0]
        if code is run_one.__code__:
            trace.append('run' if frame.f_locals['prepared'] is p else 'wrong')
        if code is cg.Cohort.fit_one.__code__:
            v=frame.f_locals
            trace.append('fit' if v['rows'] is p.rows and v['source'] is p.source else 'wrong')
        if code is DevelopmentCursor.abort.__code__:
            trace.append('abort' if frame.f_locals['self'] is p.source else 'wrong')
        if code is cg._fit.__code__:
            trace.append('numeric')
        if code is sup._exact.__code__ and frame.f_locals['name'].endswith('.cg-dev'):
            trace.append('readback')
        if code is cg.validate_output.__code__:
            trace.append('validate')
    def permit(s,d,stage):
        return s==seed and d==H(fixture.raw) and stage in ('fit','open','fetch','audit','put','seal')
    def audit(s,d):
        audits.append('checked')
        return operator.audit(s,d)
    def seal(receipt):
        trace.append('seal')
        sup.need(operator.phases[-1]=='RETURN' and operator.file.closed and
                 trace[-3:]==['readback','validate','seal'],'seal order')
        sup._mark(plan,seed,'fake-lock',dict(identity=H(W(receipt))))
        return operator.reader.closed
    failed=''
    sys.setprofile(watch)
    try:
        j._member(plan,seed,engine=cg,binding_bytes=fixture.raw,port=operator,authorize=permit,
                  audit_source=audit,seal=seal,prepare=prepare)
    except Exception as exc:
        failed=str(exc)
    finally:
        sys.setprofile(None)
    outcome=dict(trace=trace,stages=operator.phases,opening=operator.log.count('open'),
        hash_count=operator.log.count('whole'),attempts=len(operator.calls),returns=len(operator.returned),
        ordered=(operator.calls==list(test.KEYS[:len(operator.calls)])),
        descriptor_closed=operator.file is None or operator.file.closed,
        closed=operator.closed,s0=operator.s0closed and tuple(operator.names)==test.KEYS,
        audited=len(audits),error=failed)
    sup._mark(plan,seed,'pc-trace',outcome)
    if failed:
        raise SystemExit(1)


def attempt(plan,seed):
    events=[]
    def start(s):
        p=get_context('spawn').Process(target=child,args=(plan,s))
        p.start()
        return p
    def seal(r):
        events.append('verified')
        before=dict(r)
        del before['exit']
        return (r['exit']==0 and sup._record(plan,seed,'fake-lock')==dict(identity=H(W(before))))
    def reconcile(r):
        events.append('accounted')
        return (sup._record(plan,seed,'exit')['exit']==r['exit']==0 and
                sup._record(plan,seed,'access')==r['audit'])
    def archive(r):
        events.append('archived')
        sup._mark(plan,seed,'fake-archive',r)
        return 'missing' if plan.batch=='archive' else H(sup._read(plan.admin,str(seed)+'.fake-archive'))
    def auth(s,d,stage):
        return (s==seed and d==plan.tickets[cg.SEEDS.index(seed)].expected_sha256
                and stage in ('reserve','close','commit'))
    answer=j.supervise(plan,seed,authorize=auth,launch=start,confirm_seal=seal,
                       reconcile=reconcile,archive=archive)
    return answer,events


def main():
    good=make('ok')
    sequence=['RESERVED_BEFORE_INPUTS','PROJECTION_VERIFIED','START','RESERVED_BEFORE_DEV',
              'OPEN_ONCE']+['FETCH']*N+['CLOSED','BEFORE_PRIVATE_WRITE','RETURN']
    for s in (A,B,C):
        check('external admin',attempt(good,s),(dict(seed=s,status='ACCOUNTED'),
                                               ['verified','accounted','archived']))
        r=sup._record(good,s,'pc-trace')
        check('identity and order',r['trace'],['run','fit','numeric','readback','validate','seal'])
        check('stages',r['stages'],sequence)
        check('one source',[r[k] for k in ('s0','opening','hash_count','attempts','returns',
              'ordered','descriptor_closed','audited','closed')],[True,1,1,N,N,True,True,1,[[True,True,N]]])
        check('exit',sup._record(good,s,'exit')['exit'],0)
    for case,why,attempts,success in (
        ('START','administrative START',0,0),('FETCH','administrative FETCH',0,0),
        ('get','third get',3,2),('get_no_proof','close proof',3,2),
        ('CLOSED','administrative CLOSED',N,N),('audit','independent access',N,N),
        ('BEFORE_PRIVATE_WRITE','administrative BEFORE_PRIVATE_WRITE',N,N),
        ('RETURN','administrative RETURN',N,N),('archive','',N,N)):
        plan=make(case)
        try:
            attempt(plan,A)
        except sup.Hold as exc:
            check(case+' parent',str(exc),'archive' if case=='archive' else 'child exit')
        else:
            raise AssertionError(case)
        r=sup._record(plan,A,'pc-trace')
        check(case+' cause',r['error'],why)
        check(case+' exit',sup._record(plan,A,'exit')['exit'],0 if case=='archive' else 1)
        check(case+' attempts',(r['attempts'],r['returns'],r['ordered']),(attempts,success,True))
        actual=r['trace']
        expected=['run']
        if case!='START':
            expected.append('fit')
        if case in ('BEFORE_PRIVATE_WRITE','RETURN','archive'):
            expected.append('numeric')
        if case in ('RETURN','archive'):
            expected+=['readback','validate']
        expected.append('seal' if case=='archive' else 'abort')
        check(case+' same cursor',actual,expected)
        check(case+' closed',(r['closed'],r['descriptor_closed']),
              ([] if case=='START' else [[True,attempts==N,attempts]],True))
        check(case+' no acceptance',(plan.admin.checked()/(str(A)+'.closed')).exists(),False)
        try:
            attempt(plan,B)
        except FileNotFoundError:
            check(case+' no next slot',(plan.admin.checked()/(str(B)+'.slot')).exists(),False)
        else:
            raise AssertionError('advanced')
    print('RESULT: PASS')


if __name__=='__main__':
    main()
