"""Original issuer and one transaction per approved WF seed. No command line."""
import os,sys,json,time,itertools,math
from types import SimpleNamespace as NS
from pathlib import Path
from . import bound as b, custody as ct
from .receipts import need,sha,wire,SEEDS,MH,RUN,RULE,PY,digest
from .adapter import identity_pin,roster_pin,order_pin
from .caller import Issuer
from .origin import ScanOrigin
from .pair_store import put,sync,checked,private,fresh

def record(root,name,x):
    private(root)
    data=wire(x)
    pin=put(root/name,data)
    sync(root)
    checked(root/name,pin)
    return pin

def unit(s):
    need(s in SEEDS)
    return 'WF-MAIN-CL1313-%02d-a01'%(s%100)

def attach(root,files,name,pin):
    private(root)
    need(Path(name).name==name and name not in files and digest(pin))
    checked(root/name,pin)
    files[name]=pin
    return True

class Authority(Issuer):
    def original_cpu_runtime(self,exe,pid,m,modules,mh):
        a=self.original
        return exe==sys.executable==PY and pid==os.getpid()==a.pid and m is a.m and modules is a.modules and mh==MH

    def original_o_receipts(self,run,receipts,mh,rule):
        a=self.original
        need((run,mh,rule)==(RUN,MH,RULE) and receipts is a.receipts)
        return {k:sha(v) for k,v in receipts.items()}==a.plan['o_pins']

    def verify_original_release_and_priority(self,g):
        a=self.original
        u=a.modules.guard
        need((g['owner'],g['request'],g['claims'])==(u.OWNER,u.REQUEST,u.CLAIMS))
        need(g['operator']=='01a27483-73bf-7a93-9cc9-e91ebdeb2a23')
        u.verify_sequence(g,need)
        keys=('review','site_receipt','mtr06_release','priority_confirmation','pc_prerecord')
        return all(digest(g[k]) for k in keys) and {k:g[k] for k in keys}==a.plan['o_priority']

    def waited_shell_and_outer(self,run,pid,gh,outer,shell):
        w=self.original.plan['o_wait']
        need((run,pid,gh)==(w['run'],w['pid'],w['grant']))
        need(all(digest(w[k]) for k in ('outer_wait','shell_wait')) and w['outer_wait']!=w['shell_wait'])
        need(type(w['outer_rc']) is type(w['shell_rc']) is int)
        return outer==w['outer_rc']==shell==w['shell_rc']==0

    def allow_prelabel_only(self,src,stores):
        a=self.original
        need(a.role=='prelabel' and not hasattr(a,'src') and src.site.auth is self)
        need(all(stores[s].src is src and stores[s].s==s for s in SEEDS))
        a.src=src
        return True

    def keep_private_reference_deltas(self,s,tally,deltas):
        a=self.original
        need(s==SEEDS[len(a.members)] and tally==a.src.site.z[s].reread['tally'])
        need(len(deltas)==tally['references'] and len(set(i for i,_ in deltas))==len(deltas))
        name=str(s)+'.reference.json'
        a.files[name]=record(a.root,name,[tally,deltas])
        return True

    def seal_prelabel_once(self,r,result):
        a=self.original
        need(a.src.phase=='done' and a.src.roster is r and tuple(a.members)==SEEDS and not hasattr(a,'sealed'))
        need(all(result[s]['actions']==3150786 and result[s]['outside']==0 for s in SEEDS))
        a.sealed=a.transport.finish(r,a.members,result,a.src.stages)
        a.files['seals.json']=record(a.root,'seals.json',dict(members=a.members,streams=a.sealed,pre=result))
        return True

    def authenticate_originals(self,scope,keys):
        a=self.original
        need(keys==ct.COMMON|ct.MAIN and a.role=='seed' and not hasattr(a,'scope'))
        s=a.seed
        z=ct.bindings()
        expected=dict(run=ct.RUN,model='Wayformer',dataset='WOMD',role='main',seed=s,unit='main_'+str(s),
            purpose='first_read_W3_12b',host=ct.HOST['main'],src=str(ct.SRC),dst=str(ct.DST),
            binding=ct.PIN,complete=z['complete'],disposition=z['disposition'],module=z['module'],
            addendum=z['addendum'],pid=a.pid,attempt=1)
        need(scope==ct.wire(expected) and a.roster is self._source[2])
        need(self._source[1].state=='new' and self._views and self._seals is a.seals)
        a.scope=scope
        a.intent=dict(unit=unit(s),pid=a.pid,scope=sha(scope),plan=a.plan_pin,
            previous=a.previous,prelabel=a.pre,identity=identity_pin(a.roster),roster=roster_pin(a.roster),
            order=a.seals[s]['order'],started=time.time_ns())
        a.ev=dict(a.plan['evidence'],all_three_prelabel=a.pre,census=a.intent['identity'],
                  seed_access=record(a.root,'intent.json',a.intent))
        need(set(a.ev)==keys and all(digest(h) for h in a.ev.values()))
        return a.ev.copy()

    def authenticated_pair(self,exit_pin,owner):
        a=self.original
        need(not hasattr(a,'pair') and (exit_pin,owner)==(a.ev['transfer_exit'],a.ev['owner_transfer']))
        a.pair=b.pair(a.plan,exit_pin,owner)
        return a.pair

    def claim_annotations_once(self,s,obj,ids):
        a=self.original
        t=self._reservation
        a._live(t)
        need(a._wf_scan_state=='confirmed' and a.qualification and self.proof['seed']==s==t.seed)
        need(t.unopened is obj and tuple(ids)==obj.r.ids and not hasattr(a,'annotation'))
        a.annotation=True
        return b.annotations(a.job.scan_metadata[2],ids)

class Origin(ScanOrigin):
    def verify_bound_job_once(self,job,m):
        need(self.pid==os.getpid() and self.job is job and self.m is m and not hasattr(self,'entered'))
        need(self.auth.original is self and self.role==job.role)
        self.entered=True
        return self.role

    def preserve_original_failure(self,job,kind):
        need(job is self.job)
        record(self.root,'HOLD.json',dict(pid=self.pid,at=time.time_ns(),kind=kind))

    def original_metadata_once(self):
        need(self.entered and self.role=='prelabel' and self.src.phase=='claimed')
        need(not hasattr(self,'projection'))
        self.projection=True
        return b.projection(self.plan)

    def commit_nonlabel_member(self,s,seal,r,orders,stages):
        need(self.role=='prelabel' and r is self.src.roster and stages is self.src.stages)
        need(s==SEEDS[len(self.members)] and str(s)+'.reference.json' in self.files)
        need(r.eligibility is None and seal['order']==order_pin(orders))
        if self.members:
            for k in ('identity','roster','parity','stage','universe','cuts'):
                need(seal[k]==self.members[SEEDS[0]][k])
        self.transport.send(s,orders)
        self.members[s]=seal
        return True

    def authenticated_nonlabel_snapshot(self,s,r,idx,tol):
        need(self.role=='seed' and s==self.seed and self.roster is r and idx is self.idx)
        need(tuple(tol)==tuple(self.plan['tolerance']) and self.pre and self.previous)
        return self.seals

    def authenticated_progress(self,scope,ev):
        need(scope==self.scope and ev==self.ev and self.pair and not hasattr(self,'transaction'))
        need(self.auth._source[1].state=='new' and self._wf_scan_state=='metadata')
        for tail in ('claim','done'):
            need(not os.path.lexists(ct.BASE/('main_%s.%s'%(self.seed,tail))))
        order={}
        for i,s in enumerate(SEEDS):
            z=self.auth._source[1].site.z[s]
            order[s]=dict(z.reread['tally'],reread=z.reread['index']==self.seals[s]['index'],
                producer_rc=json.loads(self.receipts['%02d_raw'%(2*i)])['rc'],
                reread_rc=json.loads(self.receipts['%02d_raw'%(2*i+1)])['rc'])
        need(len(self.plan['p7'])==len(set(self.plan['p7']))==39 and all(digest(h) for h in self.plan['p7']))
        return dict(seed=self.seed,purpose='first_read_W3_12b',run=ct.RUN,pid=self.pid,model='Wayformer',
            dataset='WOMD',prior_source_accesses=0,private_outputs_closed=not self.files,P7_count=len(self.plan['p7']),
            roster_digest=roster_pin(self.roster),model_binding=ct.bindings()['models'][str(self.seed)],
            prelabel=self.seals,order=order,final_code_bound=self.entered,
            positive_verified=self.plan['positive_pass'] is True,label_stream_unconsumed=True,
            all_prelabel_before_access=tuple(self.seals)==SEEDS)

    def reserve_or_join_exact_unit(self,scope,ev):
        need(scope==self.scope and ev==self.ev and not hasattr(self,'transaction'))
        checked(self.root/'intent.json',ev['seed_access'])
        self.transaction=record(self.root,'transaction.json',dict(intent=self.intent,evidence=ev,
            pid=self.pid,scope=sha(scope),unit=unit(self.seed),at=time.time_ns()))
        return self.transaction

    def verify_claim_context(self,ev,s,claim,txn,obj,seals):
        need(not hasattr(self,'ticket') and ev==self.ev and self.transaction==txn and s==self.seed)
        need(obj.state=='new' and obj is self.auth._source[1] and obj.site.auth is self.auth)
        need(seals is self.seals and obj.r is self.roster and self._wf_scan_state=='metadata')
        raw=ct.wire(dict(scope=json.loads(self.scope),ticket=dict(scope_sha=sha(self.scope),evidence=ev,transaction=txn)))
        need(sha(raw)==claim and b.read(ct.BASE/('main_%d.claim'%s),claim,True)==raw)
        sync(ct.BASE)
        checked(self.root/'transaction.json',txn)
        v=dict(unit=unit(s),pid=self.pid,seed=s,claim=claim,transaction=txn,purpose='first_read_W3_12b',
            prior_source_accesses=0,committed=True,all_prelabel_before_access=True,seals=seals,
            roster=roster_pin(obj.r),identity=identity_pin(obj.r),order=order_pin(obj.orders),at=time.time_ns())
        h=record(self.root,'prelog.json',v)
        self.ticket=NS(**v,unopened=obj,digest=h,raw=wire(v))
        return True

    def recover_stages_from_seal(self,s,claim):
        need(s==self.ticket.seed and self.ticket.claim==claim and self.ticket.unopened.state=='claimed')
        return self.stages

    def authenticated_reservation(self,s,obj):
        t=self.ticket
        need(t.unopened is obj and obj.state=='claimed' and t.seed==s and t.pid==os.getpid())
        checked(self.root/'prelog.json',t.digest)
        return t

    def record_private_qualification(self,t,p):
        self._live(t)
        need(self._wf_scan_state=='confirmed' and not hasattr(self,'qualification'))
        self.qualification=record(self.root,'qualification.json',p)
        return True

    def private_stage(self,t):
        need(t is self.ticket and self.qualification and self.annotation and t.unopened.state=='exhausted')
        private(self.stage)
        return self.stage

    def bind_private_exit_member(self,t,name,pin):
        return attach(self.private_stage(t),self.files,name,pin)

    def verified_stage_exit(self,s,r):
        need(self.role=='pool' and s in SEEDS and r is self.roster)
        cert=self.exits[s]
        need(cert.rc==0 and cert.verified and cert.seed==s and cert.draw==list(self.auth.draw16))
        return cert

    def verified_private_aggregate_root(self):
        need(self.role=='pool' and self.auth.taken16 and set(self.exits)==set(SEEDS))
        private(self.stage)
        return self.stage

    def bind_aggregate_member(self,name,pin):
        return attach(self.verified_private_aggregate_root(),self.files,name,pin)

    def bind_threshold(self,roster,threshold,gates,means_ref):
        need(not hasattr(self,'threshold') and roster.ids==self.roster.ids and roster.eligibility==(roster.ids,9))
        ok,delta,ref,mm=threshold
        need(set(gates)==set(SEEDS) and ok==tuple(s for s in SEEDS if gates[s]['pass']))
        need(ref==(20261007 if not ok or 20261007 in ok else min(ok)) and means_ref*.01==mm and math.isfinite(mm))
        need((delta is not None)==(len(ok)>=2))
        checked(self.stage/'THRESHOLD_PRIVATE.json',self.files['THRESHOLD_PRIVATE.json'])
        self.threshold=threshold
        self.pairs=fresh(self.root,'pairs')
        self.pending=list(itertools.combinations(ok,2))
        return True

    def verified_pair_threshold(self,seeds,mm,ids):
        need(self.role=='pool' and ids==self.roster.ids and self.pending and seeds==self.pending.pop(0))
        need(self.threshold[-1]==mm and self.auth.threshold16==self.threshold)
        for k in ('THRESHOLD_PRIVATE.json','CORE_PRIVATE.json'):
            checked(self.stage/k,self.files[k])
        return NS(root=self.pairs,seeds=seeds,mm=mm,ids=ids,verified=True)
