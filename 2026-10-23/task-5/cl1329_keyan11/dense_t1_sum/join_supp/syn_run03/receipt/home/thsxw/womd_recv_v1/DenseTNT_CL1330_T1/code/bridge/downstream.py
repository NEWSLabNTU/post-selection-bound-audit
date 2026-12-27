"""B4, B5 and segregated private link. No provider, authorization, switch or formal entry."""
from .controller import Stage, ROOT, KEYS, ident, check_seed
from . import origin, reader
from .transfer import SEEDS, B2, B1, INDEX, WEIGHTS, need, pinned, sha
from .reader import DenseBinding
from pathlib import Path

def reconcile(reg, plan, s, g):
    """Bind 241 verification to the matching signed receipt returned to 118."""
    t = str(s)
    need(g['seed'] == s and g['root'] == ROOT and g['checkpoint'] == WEIGHTS[s])
    ack = reg.accepted_pair(plan, s)
    need(ack['seed'] == s and ack['payload'] == g['payload'] and ack['footer'] == g['footer_sha'])
    need(ack['index'] == g['index_sha'] and ack['manifest'] == g['manifest_sha'])
    need(ack['intake'] == ident(g) == plan['intakes'][t])
    need(ident(g['source_anchor']) == plan['anchors'][t])
    return True

class Rebind(Stage):
    def claim_unlabelled_b4_once(self,basis):
        need(self.role == 'B4' and self.p['basis'] == ident(basis))
        self.claim('three-unlabelled-scans',0)
        self.basis = basis
        self.grants = {}
        self.checked = {}
        for s in SEEDS:
            g = self.reg.private_record(self.p['intakes'][str(s)])
            need(reconcile(self.reg,self.p,s,g))
            self.grants[str(s)] = g
        return self.grants

    def confirm_accepted_intake(self,s,g):
        need(g is self.grants[str(s)] and g['root'] == ROOT)
        need(s == SEEDS[len(self.order)])
        self.claim('full-scan',s)
        self.order.append(s)
        return True

    def independent_unlabelled_match(self,s,g,h,order,folds):
        # DenseBinding already compared the independent ScanView over the same bytes.
        need(self.order[-1] == s and g is self.grants[str(s)])
        need(order == self.basis['order_sha'] and folds == self.basis['folds'])
        need(ident(g) == self.p['intakes'][str(s)] and s not in self.checked)
        pinned(h)
        self.checked[s] = dict(seed=s, intake=ident(g), S0_F0_sha=h, order=order,
                               folds=folds, reference=self.p['independent_code'])
        return True

    def accept_b4_once(self,s,g,h,order,folds):
        row = self.checked[s]
        need((row['intake'],row['S0_F0_sha'],row['order'],row['folds']) == (ident(g),h,order,folds))
        return self.record('rebound',s,row)

def b4(registry,plan,observed,adapter,basis):
    cap = Rebind(registry,'B4',plan,observed)
    need(basis['model']=='DenseTNT' and plan['root']==ROOT)
    need(sha(Path(reader.__file__).read_bytes())==plan['independent_code'])
    need(all(set(plan[k])==set(KEYS) for k in ('intakes','anchors')))
    try:
        ledgers = DenseBinding(cap,adapter).prepare_b4(basis)
        need(cap.order==list(SEEDS) and set(ledgers)==set(KEYS))
        return cap.record('B4-close',0,dict(ledgers=ledgers,basis=plan['basis'],plan=cap.pin,
                                             intakes=plan['intakes'],anchors=plan['anchors']))
    except BaseException:
        cap.record('hold',0,dict(stage='B4',state='unreconciled'))
        raise

class Private(Stage):
    """Only the restricted producer and consumer possess this channel."""
    def header(self,s):
        return dict(seed=s, refs=self.p['refs'], manifest=B2, checkpoint=WEIGHTS[s],
                    close=self.p['closes'][str(s)], table=self.p['tables'][str(s)],
                    build=self.p['builds'][str(s)])

    def restricted_handoff_once(self,s,weight,build,close,table,raw):
        need(self.role=='B2-private-link' and self.current==s)
        need(self.header(s)==dict(seed=s,refs=self.p['refs'],manifest=B2,checkpoint=weight,
                                  close=close,table=table,build=build))
        need(sha(raw)==table and 0<len(raw)<=self.p['max_table_bytes'])
        self.claim('private-delivery',s)
        self.ch.send('restricted',dict(self.header(s),data=raw.hex()),end=True)
        ack=self.ch.receive('private-ack',end=True)
        need(ack==dict(seed=s,accepted=ident(self.header(s))))
        self.record('restricted-ack',s,ack)
        self.ch.state='complete'
        return True

    def receive_restricted_once(self,refs,s,m):
        need(self.role=='table-consumer' and s==self.current and m==B2 and refs==self.p['refs'])
        self.claim('private-consumption',s)
        self.ch.send('table-ready',self.header(s))
        data=self.ch.receive('restricted',end=True)
        payload=data.pop('data')
        need(data==self.header(s) and 0<len(payload)<=2*self.p['max_table_bytes'])
        raw=bytes.fromhex(payload)
        need(payload==raw.hex() and sha(raw)==data['table'])
        verified=self.reg.verify_bound_evidence('independent_private_close',data['close'],self.p)
        need(verified is True)
        g=dict(data,model='DenseTNT',main_build=self.p['main_builds'][str(s)],independent=verified)
        return g,raw

    def crosscheck_b2_close_and_runtime(self,s,g):
        need(s==self.current and g['build']==g['main_build'])
        need(g['close']==self.p['closes'][str(s)] and g['independent'] is True)
        return self.reg.verify_bound_evidence('matched_runtime',g['build'],self.p) is True

def private_cap(registry,role,p,observed):
    cap=Private(registry,role,p,observed)
    need(type(p['max_table_bytes']) is int and 0<p['max_table_bytes']<4_000_000)
    pinned(p['refs'])
    for k in ('builds','main_builds','tables','closes','pair'):
        need(set(p[k])==set(KEYS))
        for h in p[k].values():
            pinned(h)
    need(p['builds']==p['main_builds'] and len(set(p['pair'].values()))==3)
    need(registry.verify_bound_evidence('restricted_refs',p['refs'],p) is True)
    return cap

def provide_tables(registry,plan,observed,endpoints):
    cap=private_cap(registry,'B2-private-link',plan,observed)
    check_seed(plan['origin'])
    for s in SEEDS:
        with cap.one(s,endpoints) as pipe:
            need(pipe.receive('table-ready')==cap.header(s))
            cap.claim('private-source-read',s)
            need(origin.private_table_envelope(cap,s) is True)
    return cap.record('private-close',0,dict(plan=cap.pin,seeds=cap.order))

class Consumer:
    """Pre-approved reader only. Reconcile signed inputs before granting any stream."""
    def __init__(self,reg,plan,cfg):
        self.reg,self.p,self.cfg=reg,plan,cfg
        self.closed=False
        self.taken=set()
        self.grants={}
        self.pin=ident(plan)
        self.config=ident(cfg)
        need(plan['configuration']==self.config and plan['scope']==cfg['scope'])
        need(reg.verify_original_release(self.pin,'reader-input',plan['attempt']) is True)
        need(reg.verify_bound_evidence('owner_source_ruling',plan['ruling'],plan) is True)
        need(reg.verify_bound_evidence('active_release',plan['activation'],plan) is True)
        need(reg.verify_bound_evidence('B5',plan['B5'],plan) is True)
        close=reg.private_record(plan['B4'])
        need(ident(close)==plan['B4'] and close['ledgers']==cfg['ledgers'])
        need(close['intakes']==plan['intakes'] and close['anchors']==plan['anchors'])

    def verify_consumer_before_inputs(self,pin,scope,index,seeds):
        need(not self.closed and self.pin==ident(self.p))
        need(pin==self.config==ident(self.cfg) and scope==self.p['scope'] and index==INDEX and seeds==SEEDS)
        self.closed=True
        return self.reg.consume_once(self.pin,'reader-input',self.p['attempt'],'open',0) is True

    def verified_consumer_grant(self,pin,s,scope):
        need(self.closed and pin==self.config and s not in self.taken and scope==self.p['scope'])
        self.taken.add(s)
        need(self.reg.consume_once(self.pin,'reader-input',self.p['attempt'],'full-scan',s) is True)
        g=self.reg.private_record(self.p['intakes'][str(s)])
        need(reconcile(self.reg,self.p,s,g))
        ent=self.cfg['ledgers'][str(s)]
        self.grants[s]=dict(g,S0_F0_sha=ent['S0_F0_sha'],bound_entry=ent)
        return self.grants[s]

    def confirm_accepted_intake(self,s,g):
        return g is self.grants[s]

class ReaderLink(DenseBinding):
    """Attach to the already approved runtime as dense_binding. No scoring here."""
    def __init__(self,reg,plan,cfg,adapter,table_plan,observed,endpoints):
        super().__init__(Consumer(reg,plan,cfg),adapter)
        need(plan['table_plan']==ident(table_plan) and table_plan['refs']==cfg['train_sha'])
        need(table_plan['configuration']==ident(cfg) and plan['scope']==table_plan['reader_scope'])
        self.private=private_cap(reg,'table-consumer',table_plan,observed)
        self.endpoints=endpoints

    def inputs(self,cfg):
        need(self.cap.closed and self.cap.config==ident(cfg))
        if not hasattr(self,'input_rows'):
            self.input_rows=super().inputs(cfg)
        return self.input_rows

    def bound_table(self,r,refs,model,s,ck):
        need(self.used==set(SEEDS) and self.cap.config==ident(self.cap.cfg))
        with self.private.one(s,self.endpoints) as pipe:
            # Invoke the original table validator on this single received buffer.
            table=self._private_view().bound_table(r,refs,model,s,ck)
            ack=dict(seed=s,accepted=ident(self.private.header(s)))
            self.private.record('table-validated',s,ack)
            pipe.send('private-ack',ack,end=True)
            pipe.state='complete'
            return table

    def _private_view(self):
        obj=DenseBinding(self.private,self.r9)
        obj.tables=self.tables
        return obj

def b5(registry,proposal,decision):
    """Record stage evidence only. Neither source activation nor access is performed."""
    pin=ident(decision)
    need(decision['scope']=='evidence-only' and decision['proposal']==ident(proposal))
    need(registry.verify_original_release(pin,'B5',decision['attempt']) is True)
    need(registry.consume_once(pin,'B5',decision['attempt'],'verify',0) is True)
    need(proposal['B1']==B1 and proposal['B2']==B2)
    close=registry.private_record(proposal['three_B4_rebinds'])
    need(ident(close)==proposal['three_B4_rebinds'] and set(close['ledgers'])==set(KEYS))
    for s in SEEDS:
        k=str(s)
        ent=close['ledgers'][k]
        g=registry.private_record(close['intakes'][k])
        need(reconcile(registry,close,s,g))
        need(all(ent[x]==g[x] for x in ('payload','file','manifest','manifest_sha','checkpoint','index_sha','footer_sha')))
        need(ent['accepted']==ident(['DenseTNT',s,g['payload'],WEIGHTS[s],ent['readback_sha']]))
        rb=registry.private_record(ent['readback_sha'])
        need(ident(rb)==ent['readback_sha'] and rb['seed']==s and rb['intake']==ident(g))
        need(rb['S0_F0_sha']==ent['S0_F0_sha'])
    return reader.b5_preconditions(registry,proposal)
