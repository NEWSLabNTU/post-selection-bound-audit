'''Authorized seed worker only. Never send a table, profile or private return to the PC.'''
import json, math, os
from pathlib import Path
from .custody import SEEDS, DST, sha, need, directory, read_one, begin, finish, wire

def check_sources(z,r2,three,core,consumer):
    def check(mod,digest):need(sha(Path(mod.__file__).read_bytes())==digest)
    need(z['r2']=='ca6a1f34fb8b3013810d8f97f00fc6869f155dfa15fc606d237bd7f9b920cf21')
    check(r2,'1199a72318da33c320eed41b9e497df0d5d7f3b73b6fd6bdfbbb49b0135b6de6')
    for k,mod in [('main',core),('three',three),('native',core.native),
                  ('independent',core.independent),('items18_k31',core.items18_k31)]:
        # WF-only proposed reader revision. Retain original custody identity.
        reviewed = {'items18_k31': ('45c0a5914deb4b07ae51ce650e2bfc9fb3de3d5cac198e694effeda62d3fe1e3', '1a881f3f1117854b082de130fec5ac4460bfb60b8da18a5f060f2ddaa2e17767'), 'main': ('1e46a339d368a2b110f86ea6c623a6445bf757c69281c82e4b37aec737a8e796', '5fdabb7bb3e884e54814bedd02541a13a48ba9e2e914a2771a4ae0d95920da5a')}
        if k in reviewed:
            original, current = reviewed[k]
            need(z['reader'][k]==original)
            check(mod,current)
        else:check(mod,z['reader'][k])
    check(consumer,z['consumer']['consumer.py'])
    folder=Path(consumer.__file__).resolve().parent
    for n,h in z['consumer'].items():need(sha((folder/n).read_bytes())==h)
    need(consumer.MODULE==z['module'] and consumer.ADDENDUM==z['addendum'])
    need(tuple(consumer.SEEDS)==SEEDS==tuple(r2.SEEDS)==tuple(three.SEEDS))

def check_roster(r):
    need(len(r.ids)==len(r.source)==len(r.store)==len(r.lexical)==5858)
    need(len(set(r.ids))==5858 and r.eligibility is None and len(r.traces)==9 and len(r.population)==5867)
    need(tuple(sorted(set(r.source)))==r.source and len(set(r.lexical))==5858)
    need(set(r.store)==set(range(5858)))
    need(all(type(i) is int and 0<=i<5867 for v in (r.source,r.store,r.lexical) for i in v))
    # Holes must survive in the full UTF-8 rank. Original exclusion traces must be
    # validated upstream by r2.wf_roster with the pinned native exception matcher.
    need([r.ids[i] for i in sorted(range(5858),key=r.lexical.__getitem__)]==sorted(r.ids,key=str.encode))

def check_profile(raw,z):
    profile=json.loads(raw)['profile']
    need(set(profile)=={'cells','a0_unavailable'})
    cells=profile['cells']
    need(set(cells)=={'P3_'+str(k)+suffix for k in range(3) for suffix in ('','_a0','_a1','_a2')})
    total_gap=0
    for key,v in cells.items():
        n=v['n']
        need(type(n) is int and n>=0)
        if n<=4:
            need(set(v)=={'n'})
            continue
        need(set(v)=={'n','top1','mix','cv','u'})
        for tag in ('top1','mix','cv','u'):
            need(set(v[tag])=={'1','2','3'})
            for row in v[tag].values():
                need(set(row)==({'mean','median','hsm'} if tag=='u' else {'mean','median'}))
                need(all(type(x) in (int,float) and math.isfinite(x) for x in row.values()))
    for k in range(3):
        key='P3_'+str(k)
        need(cells[key]['n']==z['p3'][k])
        gap=cells[key]['n']-sum(cells[key+'_a'+str(j)]['n'] for j in range(3))
        need(gap>=0)
        total_gap+=gap
    need(type(profile['a0_unavailable']) is int and profile['a0_unavailable']==total_gap)
    return profile

class GateTable:
    '''three.one and main only ask len before the gate. fit_seed unpacks after PASS.
    independent.check_train then indexes those identical two read-only arrays.'''
    def __init__(self,load):
        self.load=load
        self.pair=None
        self.indices=[]
    def __len__(self):return 2
    def __iter__(self):
        need(self.load is not None and self.pair is None)
        load,self.load=self.load,None
        self.pair=load()
        return iter(self.pair)
    def __getitem__(self,i):
        need(self.pair is not None and i in (0,1))
        self.indices.append(i)
        return self.pair[i]

def one(parent,*,seed,r2,three,core,consumer,roster,model_identity,orders,primary,cuts,
        draws,independent,tolerance):
    '''Replace the per-seed call to three.one in the isolated first-read worker.
    primary is the unopened one-pass iterator. orders is from the accepted r2.wf_orders.
    No new read of O or labels here. private_seed must finish in this same PID.
    '''
    ctx=begin(parent,'main',seed)
    z=ctx[0]
    check_sources(z,r2,three,core,consumer)
    check_roster(roster)
    model=z['models'][str(seed)]
    need(model_identity==model and model['epoch']==150 and model['model']=='Wayformer')
    need(len(orders)==5858 and sum(len(v) for v in orders)==148468)
    need(parent.match_seed_context(seed,roster,model,orders,primary,draws,independent,ctx[3]) is True)
    kwargs=dict(seed=seed,checkpoint_sha=model['checkpoint_sha256'],
                terminal_sha=z['terminal'],records_sha=z['records'])
    used=[]
    def take(name):
        need(name in z['files'] and name not in used)
        used.append(name)
        d=directory(DST)
        try:return read_one(d,name,z['files'][name])
        finally:os.close(d)
    table_name=f'C_TRAIN_{seed}.npz'
    profile_name=f'TRAIN_12B_{seed}.json'
    def load():
        return consumer.bound_table(take(table_name),table_sha=z['files'][table_name],
                                    eligible_fast_n=z['fast'],**kwargs)
    table=GateTable(load)
    stream=r2.wf_stream(roster,primary,orders)
    result,loss=three.one(core,'WF',seed,roster.ids,roster.source,cuts,table,draws,
                          stream,independent,tolerance)
    gate=result.gate
    need(type(gate['pass']) is bool)
    direction=profile=None
    if gate['pass']:
        need(math.isfinite(gate['high']) and gate['high']<0)
        need(used==[table_name] and set(table.indices)=={0,1} and 'W3' in result.independent)
        raw=take(profile_name)
        direction=consumer.direction_input(raw,profile_sha=z['files'][profile_name],passed=True,**kwargs)
        profile=check_profile(raw,z)
        del raw
        need(direction['n']==z['p3'][2] and set(direction)==({'n'} if direction['n']<=4 else {'n','T_m'}))
        need(parent.private_profile(seed,profile) is True)
    else:
        need(not used and not hasattr(result,'W3'))
    table.pair=None
    # Parent owns the matching E cell and the cross-seed rule. No profile in that path.
    need(parent.private_seed(seed,result,loss,direction) is True)
    finish(parent,ctx,used)
