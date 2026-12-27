"""PC review candidate. 241 evidence only, called by an independently authenticated original operator.
No product paths opened. No activation, private link, training, reference inputs, score or reader.
Separate externally verified decision and evidence IDs required. This module issues neither."""
import os,time
from registry_ab import I,B,prior,write_once,steps,folder
from binding14 import prefix,journal,closed
from profile13 import ident,pinned,need,SEEDS
from bridge.transfer import ACT,INDEX,B1,B2,WEIGHTS
from bridge.controller import KEYS
from bridge import downstream
RULING='07e49057beb1ba5c3d6370c167729af02d0a0ae565aa78b88657e63cfe4a8fe3'
EXTERNAL=('CL1205_preserved','reader_code','same_support_exclusions','independent_review',
          'positive_control_disposition','no_outcome_based_selection','owner_source_ruling')
def block(fd,r,plan,op,s):
    v=prior(fd,f'{s}-{op}')
    need((v['step'],v['seed'],v['stage'],v['plan'])==(op,s,r,plan))
    need(ident(v['body'])==v['hash'])
    return v['body']
def registered(fd,r,plan):
    key=journal(fd,r)
    j=os.open('DenseTNT-CL1312-'+r,os.O_RDONLY|os.O_NOFOLLOW|os.O_DIRECTORY,dir_fd=fd)
    try:
        need(folder(j)==key and prior(j,'begin')['plan']==plan)
        return {(op,s):block(j,r,plan,op,s) for op,s in steps(r)}
    finally:os.close(j)
class Evidence:
    def __init__(self,fd,proof,authorization):
        self.fd=fd
        self.auth=authorization
        self.proof=proof
        self.claimed=False
        self.written=False
        self.records={}
        self.acks={}
        self.checked=set()
    def verify_original_release(self,pin,role,attempt):
        return (pin,role,attempt)==(self.auth['decision'],'B5',self.auth['attempt']) and time.time()<self.auth['deadline']
    def consume_once(self,pin,role,attempt,action,s):
        need(self.verify_original_release(pin,role,attempt) and (action,s)==('verify',0) and not self.claimed)
        write_once(self.fd,'DenseTNT-CL1312-B5',dict(attempt=attempt,decision=pin,proof=ident(self.proof),when=time.time_ns()))
        self.claimed=True
        return True
    def verify_bound_evidence(self,k,h,p):
        need(self.claimed and not self.written and k not in self.checked)
        need(self.auth['proposal']==ident(p) and self.proof[k]==h==p[k])
        self.checked.add(k)
        return True
    def private_record(self,pin):
        need(self.claimed and not self.written and ident(self.records[pin])==pin)
        return self.records[pin]
    def accepted_pair(self,p,s):
        need(self.claimed and not self.written and ident(p)==self.proof['three_B4_rebinds'])
        return self.acks[s]
    def record_preconditions_only(self,pin):
        need(self.claimed and not self.written and self.checked==set(self.proof))
        need(self.auth['proposal']==pin and time.time()<self.auth['deadline'])
        result=dict(proposal=pin,decision=self.auth['decision'],attempt=self.auth['attempt'],
                    scope='evidence-only',activated=False,when=time.time_ns())
        write_once(self.fd,'B5-preconditions24',result)
        self.written=True
        need(prior(self.fd,'B5-preconditions24')==result)
        return ident(result)

def evidence(fd,auth,decision,grant,authenticated_pin,review):
    """Trusted caller verifies signed site, roster, prior claims and outside pins before this call."""
    from bridge.anchors22 import validate_family,verify_anchor
    need(ident(grant)==authenticated_pin==decision['original_grant'])
    need(decision['review']==review and auth['decision']==ident(decision))
    need(all(auth[k]==v for k,v in grant.items()))
    need(auth['close']==prior(fd,'B4-accepted24')['close'])
    need(auth['journal']==folder(fd) and auth['attempt']==decision['attempt'])
    need(auth['proposal']==decision['proposal'] and decision['scope']=='evidence-only')
    need(auth['deadline']>time.time() and auth['prior']=='unspent')
    need(not set(os.listdir(fd)).intersection(('DenseTNT-CL1312-B5','B5-preconditions24')))
    proof=dict(auth['external'])
    need(set(proof)==set(EXTERNAL) and proof['owner_source_ruling']==RULING)
    for h in proof.values():pinned(h)
    need(auth['private_chain_ready'] is True and auth['activated'] is False)
    a=prior(fd,'DenseTNT-LAB-A-accepted')
    b=prior(fd,'B4-accepted24')
    need(ident(a)==auth['accepted']==b['accepted'] and ident(b)==auth['B4_accepted'])
    need(ident(prior(fd,'resolution24-once'))==auth['resolution'])
    need(a['summary']['no_hold'] is True and a['summary']['source_exit']==a['summary']['intake_exit']==0)
    d=prior(fd,prefix(B)+'dossier')
    need(ident(d)==decision['dossier']==prior(fd,prefix(B)+'parent')['pin'] and d['accept_pin']==ident(a))
    z=closed(fd,B,None,prior(fd,prefix(B)+'outer20'))
    need(ident(z)==b['exit'] and z['result']==b['close'])
    p=d['plan'];e=d['evidence']
    need(ident(p)==e['plan'] and e['A_close']==a['summary'])
    need(e['originals_retained'] is e['CL1205_retained'] is True)
    need(p['scope']=='unlabelled-inputs-only' and p['basis']==ident(d['basis']))
    old=registered(fd,I,a['summary']['intake_plan'])
    need(ident(old['role-closed',0])==a['summary']['intake_close'])
    need(old['role-closed',0]['seeds']==list(SEEDS))
    new=registered(fd,B,ident(p))
    close=new['B4-close',0]
    need(ident(close)==b['close'] and close['plan']==ident(p) and close['basis']==p['basis'])
    need(close['intakes']==p['intakes'] and close['anchors']==p['anchors'])
    reg=Evidence(fd,proof,auth)
    reg.records[b['close']]=close
    for s in SEEDS:
        k=str(s)
        g=old['intake-verified',s];ack=old['ack-sent',s];rb=new['rebound',s]
        need(ident(g)==p['intakes'][k] and ident(ack)==a['summary']['acks'][k])
        need(ident(rb)==close['ledgers'][k]['readback_sha'] and rb['reference']==p['independent_code'])
        need(rb['order']==d['basis']['order_sha'] and rb['folds']==d['basis']['folds'])
        c=e['closes'][k];anchor=g['source_anchor']
        need(ident(anchor)==c['anchor']==p['anchors'][k] and anchor['checkpoint_sha256']==WEIGHTS[s])
        need(c['family']==p['B1_closes'] and c['B1_build']==c['B2_build']==anchor['build'])
        need(c['B1_readback'] is c['B2_independent'] is True and c['B1_rc']==c['B2_rc']==0)
        need(c['outer_rc']==int(s==SEEDS[0]))
        need(validate_family(anchor['lineage'],c['family'])==c['family'])
        verify_anchor(anchor,s,c['family'])
        seed_record=anchor['lineage']['seeds'][k]
        need(c['B1_receipt']==seed_record['close_result'] and c['outer_exit']==seed_record['outer_exit'])
        need(seed_record['B2_build']==c['B2_build'] and seed_record['exits']==[0,0,0])
        need(ack['intake']==ident(g) and ack['seed']==s and ack['payload']==g['payload'])
        need(ack['footer']==g['footer_sha'] and ack['index']==g['index_sha'] and ack['manifest']==g['manifest_sha'])
        need(rb['seed']==s and rb['intake']==ident(g) and rb['S0_F0_sha']==close['ledgers'][k]['S0_F0_sha'])
        reg.acks[s]=ack
        for item in (g,rb):reg.records[ident(item)]=item
    need(p['B2_close_admin']==ident([e['closes'][k]['B2_admin'] for k in KEYS]))
    need(p['same_build']==ident([e['closes'][k]['B1_build'] for k in KEYS]))
    proof.update(original_retention=p['original_retained'],three_B1_closes=p['B1_closes'],
                 three_B2_private_closes=p['B2_close_admin'],three_B3_intakes=ident(p['intakes']),
                 three_B4_rebinds=b['close'],same_environment=p['same_build'])
    need(auth['evidence']==ident(proof))
    proposal=dict(proof,model='DenseTNT',seeds=list(SEEDS),B1=B1,B2=B2,actions=ACT,index=INDEX)
    need(ident(proposal)==auth['proposal'])
    return downstream.b5(reg,proposal,decision)
