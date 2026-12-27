"""241 only. Called synchronously inside the authenticated original server
operator's persistent process. No CLI, file trigger, signer or PC fallback."""
import os,time,json,sys,resource
from pathlib import Path
from . import site24 as t
from .site24 import s,c,e,BASE,CODE,STATE,LOCK,HOME,GPU,need,pinned,exact,wire,sha,put,digest

MTR=('F_readback','C_readback','F_exit','C_exit','full_accept','accept32','release')
COMMON={'review','pc_off','slot','custody','peaks','runtime','operator','isolation'}
ORDER={'order','code','independent','restricted_output','site'}
FACTS={'both_original_readbacks':MTR[:2],'both_true_exits':MTR[2:4],
       'full_and_32_accepted':MTR[4:6],'actual_release':('release',),
       'continuous_interval':('slot',),'HP07_order':('order',),
       'resources_and_limits':('peaks',),'site_and_runtime':('runtime','site'),
       'unused_scope':('pc_off','slot'),'technical_pass':('review',),
       'private_outputs':('custody','isolation','restricted_output'),
       'operator_and_review_bindings':('operator','review')}
def integrity(pin):
    s.held(BASE)
    t.held_nested(CODE)
    t.held_nested(STATE)
    m=json.loads(pinned(BASE/'MANIFEST.json',pin))
    need(set(BASE.iterdir())=={STATE,CODE,BASE/'MANIFEST.json'}|{BASE/k for k in m if '/' not in k})
    need(set(CODE.iterdir())=={BASE/k for k in m if '/' in k})
    for k,h in m.items():pinned(BASE/k,h)
    return m
def duration(d,x):
    now=time.time_ns()
    need(type(d['from_ns']) is int and type(d['until_ns']) is int)
    need(0<d['from_ns']<=now and now+x*10**9<d['until_ns'])
def confirm(d,keys):
    need(set(d)==set(keys) and all(v is True for v in d.values()))
def publication(folder,name,record):
    # Consumers require the digest returned by the trusted dispatcher.
    h=put(folder/name,record)
    pinned(folder/name,h)
    return h

class Booking:
    def __init__(self,role,manifest,prepared,adjudicated,proofs,authenticated_sha):
        self.role=role
        need(role=='CPU')
        self.run=s.RUN if role=='O' else c.MAIN
        self.manifest=manifest
        self.m=integrity(manifest)
        self.prepared=prepared
        self.prep=json.loads(pinned(STATE/'prepared.json',prepared))
        need(self.prep['manifest']==manifest and self.prep['site']['tree']==c.CODE)
        need(type(adjudicated) is bytes and digest(authenticated_sha) and sha(adjudicated)==authenticated_sha)
        a=self.a=json.loads(adjudicated)
        need(wire(a)==adjudicated)
        self.authority=authenticated_sha
        need((a['host'],a['op'],a['run'],a['manifest'],a['prepared'],a['owner'])==
             (t.HOST,s.OP,self.run,manifest,prepared,t.OWNER))
        need(a['issuer']=='server-241' and a['pc_disabled'] is True and a['exclusive'] is True)
        need(a['decision']=='APPROVED_ONCE' and a['downstream_release'] is False)
        need(a['reviewed_manifest']==manifest and a['review']=='PASS')
        self.proofs=dict(proofs)
        self.pins=a['proofs']
        need(all(type(v) is bytes and v for v in self.proofs.values()))
        need({k:sha(v) for k,v in self.proofs.items()}==self.pins)
        self.limits=a['budget']
        self.site=t.snapshot(role,self.limits)
        need(self.site['runtime']==self.prep['site']['runtime'])
        duration(a,self.limits['seconds'])
        self.folder=STATE/(role+'.event')
        t.vacant([self.folder])
    def retain(self):
        t.fresh(self.folder)
        t.save(self.folder/'authority.json',wire(self.a))
        t.save(self.folder/'site.json',wire(self.site))
        for k,b in self.proofs.items():
            need(k.isidentifier() and k.isascii())
            t.save(self.folder/(k+'.original'),b)
    def valid(self):
        duration(self.a,self.limits['seconds'])
        pinned(self.folder/'authority.json',self.authority)
        need(integrity(self.manifest)==self.m and t.verify_tree()==c.CODE)
        need(t.runtime()==self.site['runtime'])
        t.budget(t.resources(),self.limits,self.role)

class Release(Booking):
    # O issuers prohibited in this revision by Booking, hook and control.
    def authenticate(self,op,run,owner,pins,entry,ev):
        a=self.a
        need((op,run,owner,pins)==(s.OP,self.run,s.OWNER23,s.PINS))
        need(a['prior']==pins and a['owner23']==owner and a['entry']==s.MH)
        need(entry==self.m['wf24/server23.py'] and ev==self.m['wf24/event23.py'])
        need(a['gpu']==GPU and a['release_host']==t.HOST)
        mode=a['priority']
        expected=COMMON|set(MTR)|ORDER
        if mode=='AFTER_HP07':expected|={'hp_finished','hp_release'}
        need(set(self.pins)==expected)
        confirm(a['accepted'],MTR+tuple(ORDER)+('private','limits','operator','runtime','unused'))
        need(wire(a['rc'])==wire({'F':0,'C':0}) and a['windows']==32)
        need(a['arm_receipts']=={k:self.pins[k] for k in MTR})
        sec=a['seconds']
        need(set(sec)=={'forward','load','readback','io','handover','gap'})
        need(all(type(v) is int and v>0 for v in sec.values()))
        need(sum(sec.values())-sec['gap']<=self.limits['seconds']<=sec['gap'])
        need(type(a['release_ns']) is int and 0<a['release_ns']<=self.site['at'])
        return True
    def exclusive_source(self,run,host,legacy_pc_disabled):
        return run==self.run and host=='241' and legacy_pc_disabled is True and self.a['pc_disabled'] is True
    def originals(self,run,keys):
        need(run==self.run and keys==s.PRIORITY[:4])
        a=self.a
        mode=a['priority']
        q=dict(run=run,gpu=GPU,rule=s.PINS['rule'],priority=mode,
               site_receipt=sha(wire(self.site)),mtr06_release=self.pins['release'],
               mtr06_readback=a['accepted']['F_readback'] and a['accepted']['C_readback'],
               mtr06_accepted=a['accepted']['full_accept'] and a['accepted']['accept32'],
               gpu0_released=a['accepted']['release'],wf_o_ready=a['accepted']['site'])
        hp=a['hp']
        if mode=='AFTER_HP07':
            confirm(hp,('finished','released'))
            q.update(hp07_finished=hp['finished'],hp07_released=hp['released'])
        else:
            need(mode in ('WF_O_FIRST','CLEARED_GAP') and hp['ready'] is (mode=='WF_O_FIRST'))
            need(hp['before_H'] is True and hp['handover'] is True)
            q.update(before_H=hp['before_H'],hp07_ready=hp['ready'],handover_after_O=hp['handover'])
            if mode=='WF_O_FIRST':
                need(hp['only_O_missing'] is True)
                q.update(only_O_missing=hp['only_O_missing'],
                         non_O_complete={k:a['accepted'][k] for k in ('code','independent','restricted_output','site')})
            else:
                need(hp['no_delay'] is True)
                q['seconds']=a['seconds']
        self.raw=dict(review=self.proofs['review'],site_receipt=wire(self.site),
                      mtr06_release=self.proofs['release'],priority_confirmation=wire(q))
        return self.raw
    def verify_approved_revision(self,run,packet,pre):
        g=json.loads(packet)
        need(run==g['run']==self.run and g['manifest']==s.MH and g['gpu']==GPU)
        need(g['priority']==self.a['priority'] and g['pc_prerecord']==sha(pre))
        need(all(g[k]==sha(v) for k,v in self.raw.items()))
        need(json.loads(pre)['inputs']=={k:g[k] for k in self.raw})
        self.packet=packet
        self.pre=pre
        return True
    def verify_fact(self,key,packet,records):
        need(packet==self.packet and records==self.raw)
        for k in FACTS[key]:pinned(self.folder/(k+'.original'),self.pins[k])
        return True
    def claim_exclusive_once(self,run,gpu,gh,pre):
        need((run,gpu,gh,pre)==(self.run,GPU,sha(self.packet),sha(self.pre)))
        self.valid()
        t.o_unused()
        t.gpu(True)
        t.save(self.folder/'priority.json',self.raw['priority_confirmation'])
        self.lock=put(LOCK,dict(operator=s.OP,authority=self.authority,grant=gh,pre=pre,
            gpu=gpu,slot=self.pins['slot'],until=self.a['until_ns'],at=time.time_ns()))
        return True
    def exclusive_live(self,run,gpu,gh):
        need((run,gpu,gh)==(self.run,GPU,sha(self.packet)))
        pinned(LOCK,self.lock)
        self.valid()
        t.gpu(True)
        return True
    def finish_and_release(self,run,gpu,gh,pin):
        need((run,gpu,gh)==(self.run,GPU,sha(self.packet)))
        pinned(LOCK,self.lock)
        r=json.loads(pinned(s.BOX/'received.json',pin))
        w=r['o_wait']
        need(len(r['o_pins'])==39 and w['grant']==gh and w['shell_rc']==w['outer_rc']==0)
        pinned(s.BOX/'shell.json',w['shell_wait'])
        pinned(s.BOX/'raw.log',w['outer_wait'])
        status=t.gpu(True)
        duration(self.a,0)
        self.result=publication(STATE,'O.handover.json',dict(received=pin,authority=self.authority,
             lock=self.lock,order=self.pins['order'],gpu=status,priority=self.a['priority'],
             at=time.time_ns(),downstream_release=False))
        return True
