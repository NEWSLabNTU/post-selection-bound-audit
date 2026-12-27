"""PC-only control adapter test. No real channels, keys, files in transit or SSH."""
import ast,copy,hashlib,io,json,sys,time
from types import SimpleNamespace as NS
from pathlib import Path
P=Path(__file__).resolve().parent
S=P.parents[2]
C=S.parents[5]/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_wf_channel'
def ok(condition):
    if not condition: raise ValueError('fixture')
def raw(name,h):
    b=name.read_bytes()
    ok(hashlib.sha256(b).hexdigest()==h)
    return b
raw(P/'bind241_r4.py','c38d711f5d775dafbabe69bf4f2e966e807ae2de2002b06b976508723f685f2f')
raw(C/'relay30.py','59c01fe848eea63cc17f7cb8e002cf8316e0019a8a2e84a98131c71ebb2d11f1')
node=ast.parse(raw(C/'channel30.py','e518337a519d60bf74a26d4899869eae9ea76bcba1f99ff636f50b7f32b538a8'))
sig={f.name:[a.arg for a in f.args.args+f.args.kwonlyargs] for f in ast.walk(node) if isinstance(f,ast.FunctionDef)}
ok(sig['open_once']==['self','peer_public','pair_sha256','rx','tx','prior','prior_links','authenticated_rows','project_pin'])
ok(sig['finish']==['self','ack'])
sys.path[:0]=list(map(str,[P,S,S.parent,C,S/'run01/modules']))
import bind241_r4 as b
from bind241_r4 import r,rx,split
from wfledger.history import load_cache_index
# Execute only the unmodified shared context manager, under an artificial Offer.
from contextlib import contextmanager
env=dict(contextmanager=contextmanager,r=r,token=r.token,need=r.need)
part=[f for f in node.body if isinstance(f,ast.FunctionDef) and f.name=='verified_channel']
ok(len(part)==1)
exec(compile(ast.Module(body=part,type_ignores=[]),'channel30.py','exec'),env)
def h(s):return r.sha(s.encode())
def public(host,spec):
    return dict(host=host,spec_sha256=r.sha(r.wire(spec)),keys=h('dummy'+str(host))+h('fake'+str(host)))
root=S/'check01/home'
meta=rx.checked(S/'run01/project.json','85e10768a780ff7894901816683f2ec0977f73b16d7db828208dd3c831c254f3')
p=meta['a']
pin=split.project_pin(p,load_cache_index(root/'cache',p['cache_sha256']))
class Context:
    def read(self,obj):
        if obj==dict(path=str(root/'project.done.json'),sha256=h('project')):
            return dict(phase='project',status='PASS',inventory=h('inv'),item13=h('item'),private=p)
        item=self.stored[obj['name']]
        if obj['name'].endswith('.transport') and self.fault=='broken_commit':return {}
        return item
    def save(self,k,v):
        ok(k not in self.stored)
        if self.fault=='refuse_ack' and k.endswith('.ack'):raise ValueError('ack unavailable')
        self.stored[k]=v
        d=r.sha(rx.encode(v))
        if self.fault=='changed_lf' and k.endswith('.ack'):d=r.sha(r.wire(v))
        return dict(name=k,sha256=d)

def case(stage,bad=None):
    pref=split.PHASES[:split.PHASES.index(stage)]
    prior={k:h(k) for k in pref+(stage,)}
    rows=tuple((k,split.PHASE_HOST[k],h('inv'),prior[k]) for k in pref)
    links={k:h(k+'L') for k in pref[2:]+(stage,)}
    files=102 if stage=='project' else 206
    spec=r.spec(stage,pair=h('mock'+stage),item13_sha256=h('item'),inventory_sha256=h('inv'),
                link=links[stage],limit_bytes=20000,files=files,expires_ns=time.time_ns()+60000000000)
    phase='send_history' if stage=='project' else 'receive_'+stage
    a=dict(scope='Wayformer-nuPlan-7b',phase=phase,prior=prior,transfer_links=links,transfer_limit_bytes={stage:20000},
           inventory_sha256=h('inv'),item13_sha256=h('item'),accepted_comparison=pin['comparison_sha256'],
           truth_join=False,attempt=1)
    ctx=Context()
    ctx.root=root
    ctx.permit=a
    ctx.stored={}
    ctx.fault=bad
    peer=public(142,spec)
    tag=r.pair_sha(spec,public(241,spec),peer)
    grant=NS(phase=phase,inventory=h('inv'),permit=h('permit'),authenticated_rows=rows,
             permit_pins={'241':h('permit'),'142':h('peerpermit')},peer_public=peer,pair_sha256=tag,rx=io.BytesIO(),tx=io.BytesIO())
    ack=dict(stage=stage,files=files,bytes=990,link=spec['link'],manifest=h('mockMap'))
    summary=dict(stage=stage,files=files,bytes=990,link=spec['link'],session=tag,
             ack_sha256=r.sha(rx.encode(ack)),wire_bytes=[800,400],wire_sha256=[h('a'),h('b')],frames=[9,8])
    class Stub:
        def __init__(self,host,s):
            ok(host==241 and s==spec)
            self.spec=s;self.host=host;self.public=public(host,s)
        def open_once(self,peer_public,pair_sha256,rx,tx,*,prior,prior_links,authenticated_rows,project_pin):
            ok(peer_public==peer and pair_sha256==tag and rx is grant.rx and tx is grant.tx)
            ok(prior=={k:h(k) for k in pref+(stage,)} and authenticated_rows==rows and project_pin==pin)
            ok(prior_links==[h(k+'L') for k in pref[2:]])
            ch=NS(state='ack',pipe=NS(left=lambda:1))
            def finish(x):
                ok(ch.state=='ack')
                ch.receipt=dict(summary)
                ch.ack=x
                ch.state='closed'
                return dict(summary)
            ch.finish=finish
            return ch
    sys.modules['channel30']=NS(Offer=Stub,verified_channel=env["verified_channel"])
    station=b.Station241(NS(verified_transfer_for_this_process=lambda:grant),spec)
    ok(station.public==public(241,spec))
    if bad=='perms':grant.permit_pins['142']=grant.permit
    if bad=='pair':grant.pair_sha256=h('wrong')
    if bad=='prior':a['prior']=dict(list(prior.items())[:-1])
    if bad=='rows':grant.authenticated_rows=rows[::-1]
    if bad=='underbudget':a['transfer_limit_bytes'][stage]-=1
    if bad=='wronglink':a['transfer_links'][stage]=h('wrong')
    if bad=='foreign':a['item13_sha256']=h('wrong')
    if bad=='lf':summary['ack_sha256']=r.sha(r.wire(ack))
    if bad=='receipt':summary['session']=h('other')
    station.verified_transfer_for_this_process()
    try:
        with station.verified_channel(ctx,h('inv'),h('permit')) as ch:
            if bad!='no_final':ch.finish(ack)
            if bad=='repeat_final':ch.finish(ack)
    finally:
        if not (grant.rx.closed and grant.tx.closed): raise RuntimeError('unclosed')
    ok(list(ctx.stored)==[phase+'.ack',phase+'.transport'])
    ok(ctx.stored[phase+'.ack']==ack and ctx.stored[phase+'.transport']==summary)
    if bad=='replay':station.verified_transfer_for_this_process()
    pc=dict(session=tag,exit_codes=[0,0],eof=True,**{k:summary[k] for k in ('wire_bytes','frames','wire_sha256')})
    ok(r.reconcile(spec,station.public,peer,tag,pc,summary,copy.deepcopy(summary)))
reject=[]
for stage in ('project','s20261008'):
    case(stage)
    for bad in ('refuse_ack','changed_lf','broken_commit'):
        try:case(stage,bad)
        except ValueError:reject.append([stage,bad])
        else:raise RuntimeError(bad)
out=dict(scope='PC mock endpoint, actual verified_channel function, no keys, network or data',
         stages=['project','s20261008'],double_readback=True,closed=True,rejected=reject,passed=True)
rx.write_once(P/'status.json',rx.encode(out))
print(json.dumps(out))
