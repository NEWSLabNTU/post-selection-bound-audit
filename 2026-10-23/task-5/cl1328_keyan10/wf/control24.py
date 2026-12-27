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
        pinned(HOME/'WF_CL1324'/'state'/'O.handover.json',self.a['handover'])
        t.vacant([c.RECORD,c.ROOT,STATE/'CPU.claim'])
        put(STATE/'CPU.claim',dict(grant=h,authority=self.authority,at=time.time_ns()))
        return True
    def settled(self):
        from pathlib import Path
        old=HOME/'WF_CL1324'/'state'
        link=HOME/'WF_O_LINK24'/'state'
        t.held_nested(link)
        t.held_nested(old)
        t.vacant([old/'O.HOLD',s.BOX/'HOLD.json']+[link/k for k in ('WF_HOLD','COORD_HOLD','BRIDGE25_HOLD')])
        p=self.a['settled']
        routes={'4de6718b484deb0579b22f6aa2b05002d1ef049d30a4e264b76fcf1e583c634d':('-coord26c','WF_COORD26C'),
                'b300ee98766fd336c94d2c76bf71330e62f71759e6dc982ddf8b60defe6aab55':('-coord27','WF_COORD27R')}
        suffix,folder=routes[p['layout']]
        need(type(p['operator_exit']) is int and p['operator_exit']==0)
        pinned(HOME/folder/'LAYOUT.json',p['layout'])
        need(p['verified_final']==self.pins['final_admin'])
        def get(k):return json.loads(pinned(link/k,p[k]))
        sig,ret,final=get('COORD_SIGNED'),get('RETURN25'),get('COORD_SETTLED')
        b=sig['body']
        lines=self.proofs['final_admin'].decode('utf8').splitlines()
        def sole(key):
            row,=[json.loads(x.split(' ',1)[1]) for x in lines if x.startswith(key+' ')]
            return row
        obs=sole('OBSERVED')
        need(obs['final'] is True and obs['boot']==b['leader']['boot'] and obs['run']==s.RUN)
        pane=sole('PANES')['coordinator']
        need(pane['session']==s.RUN+suffix and pane['pid']==b['leader']['pid'])
        need(pane['server']=='503573')
        reg=json.loads(exact(link/'REGISTRAR25'))
        need(reg['mode']=='SHARED_O' and reg['layout']==p['layout']==b['layout'])
        need(reg['authority']==b['decision']==self.hand['authority'] and reg['parent']==pane['pid'])
        need(reg['registration']==b['registration'] and reg['ready']==b['ready'])
        ev=json.loads(pinned(HOME/folder/'event26.json',reg['order']))
        need(ev['layout']==p['layout'] and sha(wire(ev['decision']))==reg['authority'])
        need(ev['decision']['proofs']['order']==self.hand['order']==b['order'])
        if suffix=='-coord26c':
            need(pane['pane']=='%3' and pane['pid']==3289404 and b['leader']['tick']==16066735)
            need(reg['order']=='24b1c2cd41f3004003ef15553f788e7b6903a36a797cd0a3a94e80dd8096ff6c')
        else:
            need(pane['pane'] not in ('%0','%1','%2','%3'))
            need(sole('PREDECESSOR')['pid']==3289404 and sole('PREDECESSOR')['dead']==1)
        need(pane['dead']==1)
        if pane['status'] is None:
            need(suffix=='-coord26c' and pane['literal_blank'] is True and sole('PREDECESSOR')==pane)
            need(sole('ADMIN_FAULT')=={'normalized':[]})
            ruling=self.a['C2_ruling']
            need(digest(ruling) and ruling==self.pins['first_read'])
            need(sole('C2_EXCEPTION')==dict(ruling=ruling,order=reg['order'],status=None,
                body=sha(wire(b)),returned=p['RETURN25']))
            need(sha(wire(b))=='ff98a90b61fcd5e278bd0c6c101d82cb2582c7b2cb894f5531e58e64c804a2d1')
            need(p['RETURN25']=='d533914c7f69458bc861357400290e6c270c0343ed4c9636b4bba01c40a9e1b0')
            v=t.run('/usr/bin/tmux','-N','-L','WFO1307a01','display-message','-p','-t','%3',
                '#{session_name}|#{pid}|#{pane_id}|#{pane_pid}|#{pane_dead}|#{pane_dead_status}|#{pane_dead_signal}|x')
            need(v in (s.RUN+'-coord26c|503573|%3|3289404|1|||x',s.RUN+'-coord26c|503573|%3|3289404|1|0||x'))
        else:need(type(pane['status']) is int and pane['status']==0)
        need(sole('LOCKS')['failures']==[] and sole('OBSERVATION_END')['observation_rc']==0)
        seen=sole('RECONCILED')
        need(seen['body']==sha(wire(b)) and seen['signed']==p['COORD_SIGNED'] and seen['settled']==p['COORD_SETTLED'])
        need(seen['wait_count']==6 and seen['pins']==39 and seen['downstream_release'] is False)
        need(b['layout']==p['layout'] and b['owner']==t.OWNER and b['operator']==s.OP and b['run']==s.RUN)
        need(b['status']=='O_RECEIVED_ONLY' and b['downstream_release'] is False and ret['downstream_release'] is False)
        need(ret['parent']==b['leader'] and sig['endorsement']==p['COORD_ENDORSED'])
        need(get('COORD_ENDORSED')['body']==sha(wire(b))==final['body'])
        need(final['returned']==p['COORD_SIGNED'] and ret['result']==dict(signed=p['COORD_SIGNED'],
             settled=p['COORD_SETTLED'],body=final['body'],endorsement=p['COORD_ENDORSED']))
        need(b['verified']==dict(handover=self.a['handover'],received=self.a['receipt']))
        r=json.loads(pinned(s.BOX/'received.json',self.a['receipt']))
        need(len(r['o_pins'])==39 and b['pins']==sha(wire(r['o_pins'])) and b['waits']==r['o_wait'])
        need(b['exits']==[r['o_pins']['%02d_exit'%i] for i in range(6)] and len(set(b['exits']))==6)
        need(b['shared']==t.OWNER and b['lock']==self.hand['lock'] and self.hand['priority']=='SHARED_O')
    def execute(self):
        need(set(self.pins)==COMMON|{'freeze','timestamp','first_read','table_use','grant','final_admin'})
        confirm(self.a['accepted'],('A','timestamp','B','all18','independent','isolation','unused','limits','restricted_output'))
        s.held(s.BOX)
        t.vacant([s.BOX/'HOLD.json',STATE/'O.HOLD'])
        self.hand=json.loads(pinned(HOME/'WF_CL1324'/'state'/'O.handover.json',self.a['handover']))
        need(self.hand['received']==self.a['receipt'] and self.hand['downstream_release'] is False)
        self.settled()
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
    need(role=='CPU')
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
