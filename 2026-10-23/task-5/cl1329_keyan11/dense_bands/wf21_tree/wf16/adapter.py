"""Bound, single-use source and archive views for ingress_r3. Private parent only."""
from .receipts import need, SEEDS, sha, wire
from .physical import census, stream, OUT
from .native_provider import NativeProvider
from . import native_link
import numpy as np

def roster_pin(r):
    # bridge.Parent hashes custody.wire, which has no final newline.
    return sha(wire([r.ids,r.source,r.lexical,r.store])[:-1])

def order_pin(orders):
    need(len(orders)==5858 and sum(map(len,orders))==148468)
    pins=[]
    for x in orders:
        need(x.shape==(len(x),30,2) and x.dtype==np.float64 and np.isfinite(x).all())
        x.setflags(write=False)
        pins.append((len(x),sha(x.tobytes())))
    return sha(wire(pins))

class Source:
    def __init__(self,site):
        self.site=site
        self.phase='new'
        self.validate_prediction=site.u.A.validate_prediction
        self.f_done=[]; self.o_done=[]; self.slim={}
    def census(self):
        need(self.phase=='new')
        self.phase='claimed'
        data=self.site.auth.claim_metadata_only_once()
        linked=native_link.bind(self.site.u.exceptions,**data)
        self.inputs,self.stages=census(self.site,**linked)
        self.phase='provisional'
        return self.inputs
    def f_streams(self,roster):
        need(self.phase=='provisional' and tuple(self.inputs['source_ids'][j] for j in roster.source)==roster.ids)
        self.roster=roster
        self.cuts=tuple(self.site.m.core.items18_k31.history_tertile_cuts(self.stages[s] for s in roster.ids))
        need(np.isfinite(self.cuts).all())
        self.phase='F'
        def read(s):
            need(self.phase=='F' and s not in self.slim and SEEDS[len(self.f_done)]==s)
            self.slim[s]=[None]*5858
            yield from stream(self.site,s,roster,self.stages,self.slim[s],self.finish)
        return {s:read(s) for s in SEEDS}
    def finish(self,s,h,counts):
        need(s==SEEDS[len(self.f_done)] and all(self.slim[s]))
        if not self.f_done:self.parity=(h,counts)
        need(self.parity==(h,counts))
        self.f_done.append(s)
        if tuple(self.f_done)==SEEDS:self.phase='O'
        return True
    def verified_f(self,s):
        need(self.phase=='O' and s==SEEDS[len(self.o_done)])
        self.phase='paired'
        return self.slim[s]

class Store:
    def __init__(self,src,s):
        self.src,self.s=src,s
        self.reader=None
        self.differences=[]
    def read_exact(self,i,key):
        src,s=self.src,self.s
        need(src.phase=='paired' and SEEDS[len(src.o_done)]==s)
        z=src.site.z[s]; u=src.site.u
        if self.reader is None:
            need(i==0)
            hdr=dict(seed=s,pins=u.binding.PINS[s],F=z.ref,O=z.order['producer'],cache=z.f['cache'],
                     F_index=z.f['header']['ledger/INDEX.json'],model=z.f['model'])
            self.reader=u.arc.Reader(OUT/str(s),z.order['index'],hdr)
            self.tally=self.reader.tally
            need(self.tally==z.reread['tally']==z.order['tally'])
        f=src.slim[s][i]
        need(key==f['window_id'])
        a=self.reader.read_exact(i,key)
        n=len(f['actions'])
        need(len(a.keys)==n)
        if n==0:
            need(a.reference is None and f['s0'] is None)
            return a
        u.A.validate_prediction(a.trajectory,a.probability,a.top,n)
        need(a.keys[-1]['input_sha256']==f['input_sha256'][0])
        d=u.order.delta(a.trajectory[-1],a.probability[-1],a.top[-1],*f['s0'])
        need(a.reference==dict(d,F_batch=f['batch'],F_row=0,O_batch=[0,n],O_row=n-1,
                               F_origin=z.ref,O_origin=z.order['producer']))
        self.differences.append((i,d))
        return a
    def exact_eof(self):
        src,s=self.src,self.s
        need(src.phase=='paired' and self.reader.exact_eof() and self.reader.n==148468)
        need(len(self.differences)==self.tally['references'])
        # Separate, private same-input diagnostic. Never substitute this for order effects.
        need(src.site.auth.keep_private_reference_deltas(s,self.tally,tuple(self.differences)) is True)
        src.o_done.append(s)
        del src.slim[s]
        src.phase='done' if tuple(src.o_done)==SEEDS else 'O'
        return True

def prepare(site):
    src=Source(site)
    return src,{s:Store(src,s) for s in SEEDS}

def identity_pin(r):
    return sha(wire([r.population,r.universe,r.cache,r.build,sorted(r.traces.items())]))

def private_binding(src,s,orders):
    # Called by seal_order_binding before private custody. Never a public record.
    need(src.o_done[-1]==s and src.phase in ('O','done'))
    r=src.roster
    return dict(identity=identity_pin(r),roster=roster_pin(r),order=order_pin(orders),parity=src.parity,cuts=src.cuts,
                universe=sha(wire(src.inputs['source_ids'])),
                stage=sha(wire([src.stages[k] for k in r.ids])),index=src.site.z[s].order['index'],
                F_index=src.site.z[s].f['header']['ledger/INDEX.json'],seed=s)

class Unopened:
    """Only this object enters first_seed. No source or target handle at construction."""
    def __init__(self,site,s,roster,orders,model_identity,cuts):
        need(s in SEEDS)
        self.site,self.seed,self.r,self.orders=site,s,roster,orders
        self.model,self.cuts=model_identity,tuple(cuts)
        self.state='new'
        self.proof=None
    def __iter__(self):
        need(self.state=='new')
        self.state='claimed'
        return self._once()
    def _once(self):
        s,r,site=self.seed,self.r,self.site
        z=site.z[s]; a=site.auth
        # The parent checks first-read authorization, three seals and actual match_seed_context,
        # then consumes this seed once. The signature alone can never authorize an open.
        b,stages=a.take_verified_prelabel_once(s,self)
        need(b['seed']==s and b['index']==z.order['index'] and b['F_index']==z.f['header']['ledger/INDEX.json'])
        need(b['roster']==roster_pin(r) and b['order']==order_pin(self.orders) and tuple(b['cuts'])==self.cuts)
        need(b['stage']==sha(wire([stages[k] for k in r.ids])))
        need(self.model['seed']==s and self.model['dataset']=='WOMD')
        need(self.model['manifest_sha256']==site.u.facts.ORIGINS[s]['sha'])
        for k in ('model','epoch','config_sha256','source_sha256','checkpoint_sha256'):
            need(self.model[k]==z.f['model'][k])
        need(identity_pin(r)==b['identity'] and r.eligibility is None)
        need(a.confirm_first_read_context(s,self,b) is True)
        receipt=a.require_seed_prelog(s,self,b)
        need(type(receipt) is str and len(receipt)==64 and bytes.fromhex(receipt).hex()==receipt)
        self.state='opening'
        # Authenticated provider contract as in provider.scan / annotations. One scan, no disk spill.
        provider=NativeProvider(a,s,self)
        prenative=[]
        keep=dict(zip(r.source,r.ids))
        for i,x in enumerate(r.population):
            sid=x['sid']
            need(r.universe[i]==sid and (i in keep)==(x['native_exception'] is None))
            row=dict(scenario_id=sid,sdc_id=x['source_sdc'],superset_index=i,cached=i in keep)
            if i in keep:
                need(keep[i]==sid and stages[sid]['sdc_id']==row['sdc_id'])
                row['anchor_us']=stages[sid]['anchor_us']
            prenative.append(row)
        need(sha(wire([x['scenario_id'] for x in prenative]))==b['universe'])
        need(a.check_original_eligibility_order(s,prenative,b) is True)
        ys={}; masks=[]
        for i,(sid,valid,y) in enumerate(provider.scan(s,prenative)):
            need(i<5867 and sid==r.universe[i] and valid.dtype==np.bool_ and valid.shape==(30,))
            masks.append(valid.copy())
            if i in keep:
                need(sid==keep[i] and y is not None)
                ys[sid]=site.m.core.native.finite(y,(30,2)).copy()
            else:need(y is None)
        need(len(ys)==5858 and list(ys)==list(r.ids))
        result=site.m.r2.qualify(site.m.core,site.u.exceptions,r,masks)
        need(result==(r.ids,9) and identity_pin(r)==b['identity'] and roster_pin(r)==b['roster'])
        proof=dict(seed=s,prelog=receipt,identity=b['identity'],roster=b['roster'],
                   validity=sha(b''.join(v.tobytes() for v in masks)),counts=(len(masks),9,len(ys)))
        del masks
        need(a.confirm_qualification(s,dict(proof)) is True)
        self.proof=proof
        ann=provider.annotations(r.ids)
        need(set(ann)<=set(r.ids) and a.confirm_annotation_coverage(s,ann,r) is True)
        def finish(seed,h,n):
            need(seed==s and h==b['parity'][0] and tuple(b['parity'][1])==n and not ys)
            return True
        for meta,raw in stream(site,s,r,stages,None,finish):
            sid=meta.sid
            meta.has_annotation=sid in ann
            meta.selected_ids=None
            if meta.has_annotation:
                item=ann[sid]
                need(type(item['unresolved']) is int and item['unresolved']>=0)
                need(isinstance(item['selected'],set) and all(isinstance(x,str) for x in item['selected']))
                meta.selected_ids=frozenset(item['selected'])
            h=meta.history
            cv=site.m.c247.cv_pred(np.asarray(h['s0_obj_trajs'][0],float)[:,:2],h['s0_obj_trajs_mask'][0])
            yield meta,raw,ys.pop(sid),cv
        self.state='exhausted'
