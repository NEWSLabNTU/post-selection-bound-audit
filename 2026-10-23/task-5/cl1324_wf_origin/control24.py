"""Original authenticated 241 dispatcher hook. No executable CLI."""
import json,os,time,resource
from .issuer24 import (Booking,Release,COMMON,confirm,publication,duration,
    t,s,c,e,STATE,CODE,HOME,BASE,LOCK,need,wire,sha,put,pinned,exact,digest)

class First(Booking):
    def authenticate_original_decisions(self,op,main,m,b):
        need((op,main,m,b)==(s.OP,c.MAIN,c.MAP,c.BOOT))
        return self.pins['grant'],self.a['receipt'],self.a['numbers']
    def check_evidence_and_site(self,packet,received,numbers,m,b):
        a=self.a
        need((m,b)==(c.MAP,c.BOOT) and sha(packet)==self.pins['grant'] and sha(received)==a['receipt'])
        g=json.loads(packet)
        p=g['plan']
        ev=p['evidence']
        need(g['host']==t.HOST and g['uid']==os.getuid())
        need(g['units']==['WF-MAIN-CL1313-%02d-a01'%i for i in (6,7,8)])
        need(ev==a['adjudicated_evidence'] and ev['O_readback']==a['receipt'])
        need(ev['final_freeze']==self.pins['freeze'] and ev['owner_main']==self.pins['first_read'])
        need(ev['owner_use']==self.pins['table_use'] and ev['root39']==self.m_admin)
        need(g['verified']==dict(evidence=ev,priority=p['o_priority'],p7=p['p7'],
             wait=p['o_wait'],o_pins=p['o_pins'],code=c.CODE))
        confirm(g['checks'],'owner_text freeze_effective positive originals eligibility_scope independent resources isolation sole_unused private_custody timing'.split())
        need(a['numbers']==numbers and a['timestamp']==self.pins['timestamp'])
        need(wire(a['freeze_terms'])==wire(json.loads(pinned(CODE/'WF_AB_DRAFT.json',t.DRAFT))['A']))
        need(numbers==a['freeze_terms']['numbers'])
        need(self.hand['at']<=a['freeze_ns']<=a['timestamp_ns']<=a['effective_ns']<=time.time_ns())
        need(g['expires_ns']>time.time_ns()+self.limits['seconds']*10**9)
        need(g['valid_from_ns']>=a['effective_ns'])
        return True
    def exclusive_main_slot(self,op,main,h):
        need((op,main,h)==(s.OP,c.MAIN,self.pins['grant']))
        self.valid()
        pinned(c.GRANT,h)
        pinned(STATE/'O.handover.json',self.a['handover'])
        t.vacant([c.RECORD,c.ROOT,STATE/'CPU.claim'])
        put(STATE/'CPU.claim',dict(grant=h,authority=self.authority,at=time.time_ns()))
        return True
    def execute(self):
        need(set(self.pins)==COMMON|{'freeze','timestamp','first_read','table_use','grant'})
        confirm(self.a['accepted'],('A','timestamp','B','all18','independent','isolation','unused','limits','restricted_output'))
        s.held(s.BOX)
        t.vacant([s.BOX/'HOLD.json',STATE/'O.HOLD'])
        self.hand=json.loads(pinned(STATE/'O.handover.json',self.a['handover']))
        need(self.hand['received']==self.a['receipt'] and self.hand['downstream_release'] is False)
        pinned(LOCK,self.hand['lock'])
        receipt=pinned(s.BOX/'received.json',self.hand['received'])
        self.m_admin=t.layout()['admin/ADMIN39.tsv']
        packet=self.proofs['grant']
        c.check_packet(self,packet,receipt,self.a['numbers'])
        self.valid()
        t.cpu_unused()
        t.save(c.GRANT,packet)
        return c.first_once(self,CODE/'bootstrap.py')

def accept(role,manifest_sha,prepared_sha,raw,proofs,commit):
    """Invoke from the existing original server authority, never a candidate.
    Only called by the registered issuer after authenticating the originals.
    raw, proofs and commit are the adjudication, originals and independent pin.
    Caller holds the cross-project slot until genuine successful return."""
    need(role in ('O','CPU'))
    os.umask(0o077)
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    t.runtime()
    if role=='O':
        need(os.environ['TMUX'].split(',')[0]=='/tmp/tmux-1000090/WFO1307a01')
        need(t.run('/usr/bin/tmux','-L','WFO1307a01','display-message','-p','-t',
             os.environ['TMUX_PANE'],'#{session_name}')==s.RUN)
    run=s.RUN if role=='O' else c.MAIN
    t.vacant([STATE/(role+'.event'),STATE/(role+'.HOLD')])
    try:
        cls=Release if role=='O' else First
        owner=cls(role,manifest_sha,prepared_sha,raw,proofs,commit)
        owner.retain()
        if role=='O':
            receipt=e.on_release(BASE,owner)
            return dict(handover=owner.result,received=receipt)
        return dict(internal_wait=owner.execute(),downstream_release=False)
    except BaseException:
        put(STATE/(role+'.HOLD'),dict(run=run,at=time.time_ns(),owner=t.OWNER))
        raise
