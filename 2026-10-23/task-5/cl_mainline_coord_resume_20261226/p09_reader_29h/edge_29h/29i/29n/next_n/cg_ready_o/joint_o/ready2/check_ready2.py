"""PC evidence. No IPC, permission changes, launch, fit, or genuine materials."""
import json
import os
from pathlib import Path
import sys
from copy import deepcopy

HERE = Path(__file__).resolve().parent
WF = HERE.parents[8]/'cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o'
sys.path[:0] = [str(HERE),str(HERE.parent),str(HERE.parents[1]),str(WF)]
import custody2 as m
s = m.s
W,H = s.wire,s.digest
seed = s.SEEDS[0]


def check(label,seen,expected):
    print(label,'observed',seen,'expected',expected,flush=True)
    if seen!=expected:
        raise AssertionError(label)


def tag(v):
    return H(v.encode())


def root(case,name):
    p = HERE/'records'/case/name
    p.mkdir(parents=True)
    a = p.lstat()
    return s.Root(str(p),a.st_dev,a.st_ino)


class Fixture:
    def exchange(self,role,raw):
        req = json.loads(raw)
        op = req['op']
        body = req['body']
        self.ops.append((role,op))
        if op=='projection':
            result = dict(commitment=H(W(self.proof)),no_labels=self.case!='labels')
        elif op=='reserve':
            result = dict(exclusive=self.case!='busy',current=True,prior_closed=True)
        elif op=='one_write_readback':
            result = dict(exclusive=True,empty=self.case!='occupied',bounded=True)
        elif op=='withdraw_first':
            result = dict(first=self.case!='later',durable=True,revoked=self.case!='access',
                          handles_closed=self.case!='open',object=H(W(self.file)),receipt=H(W(self.r)))
        elif op=='check_withdrawal':
            result = dict(first=tag('vaultwithdraw_first'),revoked=self.case!='witness',
                          exit=0,unchanged=True)
        elif op=='account':
            check(self.case+' '+role+' query',sorted(body),['entry'])
            result = dict(receipt=deepcopy(self.accounts[role]),complete=True)
        elif op=='archive_once':
            result = dict(sha256=H(W(self.accounts['control'])),first=True,durable=True,
                          readback=self.case!='writeonly')
        elif op=='check_archive':
            result = dict(sha256=H(W(self.accounts['control'])),durable=True,
                          immutable=self.case!='mutable')
        else:
            result = dict(exclusive=True,current=not (self.case=='revoked' and op=='commit'))
        result['event'] = tag(role+op)
        return W(dict(result=result,accepted=True,
                      request=tag('stale') if self.case=='stale' else H(raw)))


def exercise(case):
    f = Fixture()
    f.case,f.ops = case,[]
    c = {k:tag(k) for k in s.COMMON}
    c.update(scope=m.origin.ORDER,registration=m.origin.PLAN,program=s.PROGRAM)
    y = {k:tag(k) for k in s.SYSTEM}
    raw = W(dict(arm=s.ARM,seed=seed,profile='BOUND_DEV',common=c,system=y,days=40,windows=2915))
    t = s.Ticket(seed,'fiction',H(raw))
    p = s.Plan('invented','PC_SYNTHETIC',c['runtime'],(t,),root(case,'admin'),root(case,'private'))
    f.proof = dict(receipt=tag('paper'),generation=tag('snapshot'),basis=tag('basis'),
                   keys=tag('order'),pins=dict(columns=c['columns'],projection=y['projection'],
                                               roster=c['roster']))
    if case=='pins':
        f.proof['pins']['projection'] = tag('other')
    audit = dict(seed=seed,binding_sha256=H(raw),activations=1,h5_checks=1,
                 fetches=2915,unique=2915,closed=True,keys_sha256=tag('order'))
    f.r = dict(scope=s._scope(p,t),pid=os.getpid(),days=40,common=c,system=y,
               audit=audit,output_sha256=H(b'invented'))
    f.accounts = {role:deepcopy(dict(f.r,exit=0)) for role in ('control','observer')}
    if case in f.accounts:
        f.accounts[case]['audit']['unique'] = 2914
    result = 'ok'
    try:
        peers = {k:m.Peer(i,i+100,i+200) for i,k in enumerate(m.ROLES,1)}
        m.check_roles(100 if case!='shared' else 102,200,peers)
        b = m._projection(seed,raw,t,c['runtime'],f.proof)
        parent,child = [m._Link(p,t,b,f.proof,f) for i in range(2)]
        def permit(link,stage):
            link.permit(seed,H(raw),stage)
        permit(parent,'reserve')
        permit(child,'fit')
        permit(child,'open')
        # State at the boundary before last fetch. No data operations or budget loop.
        child.fetches = 2913 if case=='short' else 2914
        permit(child,'fetch')
        permit(child,'audit')
        s._mark(p,seed,'access',dict(audit,unique=2914) if case=='count' else audit)
        permit(child,'put')
        stub = p.private.checked()/(str(seed)+'.cg-dev')
        with stub.open('xb') as stream:
            stream.write(b'invented')
        a = stub.lstat()
        f.file = [a.st_dev,a.st_ino,a.st_size,a.st_mtime_ns,a.st_ctime_ns]
        permit(child,'seal')
        child.seal(f.r)
        permit(parent,'close')
        r = dict(f.r,exit=1 if case=='exit' else 0)
        parent.confirm(r)
        parent.reconcile(r)
        h = parent.archive(r)
        check(case+' receipt match',h==H(W(r)),True)
        permit(parent,'commit')
    except s.Hold as err:
        result = str(err)
    return result, (p.admin.checked()/(str(seed)+'.custody2-commit')).exists(), f.ops


fail = dict(shared='independent custody',pins='pre-attested projection',labels='projection',
            busy='reserve',stale='reply binding',short='attempts',count='independent totals',
            occupied='one_write_readback',later='withdraw_first',access='withdraw_first',
            open='withdraw_first',exit='exit',witness='check_withdrawal',control='original account',
            observer='original account',writeonly='archive_once',mutable='check_archive',revoked='commit')
for name,reason in dict(good='ok',**fail).items():
    status,commit,ops = exercise(name)
    check(name+' stage',status,reason)
    check(name+' commit',commit,name=='good')
    if name=='good':
        check('route',ops,[('observer','projection'),('control','reserve'),('control','fit'),
            ('control','open'),('control','fetch'),('control','audit'),('control','put'),
            ('vault','one_write_readback'),('control','seal'),('vault','withdraw_first'),
            ('control','close'),('observer','check_withdrawal'),('control','account'),
            ('observer','account'),('vault','archive_once'),('observer','check_archive'),
            ('control','commit')])
print('RESULT: PASS')
