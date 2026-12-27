"""Original SSH custody adapter. Public offers and hashes here. Encrypted frames use the same session.
No input data, private records, secrets, signatures or application bytes are relayed."""
import json,os,time
from bridge.reader import ident
from bridge.transfer import need,pinned,SEEDS
from registry_ab import A,I,B,prior
from profile13 import PROFILE,ROUTE,spec,valid
from entry_ab import operate

class Operator:
    def __init__(self,role,release_pin,approval,registry_parent_fd,admin):
        need(role in (A,I,B))
        pinned(release_pin)
        need(ident(approval)==release_pin and approval['role']==role)
        need(approval['expiry']>time.time())
        self.release=approval
        self.registry_parent_fd=registry_parent_fd
        self.admin=admin
        self.role=role
        self.order=[]
        self.transport={}
        self.context=None

    def admin_pin(self,role):
        need(role==self.role)
        return self.release['local_evidence']

    def host_attestation(self):return self.release['verified_host']

    def verify_original_register(self,h,role,pin):
        pinned(h)
        return (self.role==role and self.release['original_records'][h]==pin
                and self.release['expiry']>time.time())

    def confirm_admin_pair(self,plans,route,pairs,profile):
        actual=dict(plans=plans,route=route,pairs=pairs,profile=profile)
        return profile==PROFILE and self.release['two_sided']==ident(actual)

    def confirm_outer_receipts(self,a):
        need(self.role==B and self.release['reconciled']==ident(a) and a['route']==ROUTE)
        need(set(a['transport'])==set(a['acks']))
        for k,v in a['transport'].items():
            need(v['ack']==a['acks'][k] and len(v['ciphertext'])==2)
            for h in (v['channel'],*v['ciphertext']):pinned(h)
        for end in ('source','intake'):
            v=self.release[end]
            need(v['role']==(A if end=='source' else I) and v['rc']==0 and v['hold'] is False)
            need(v['result']==a[end+'_close'] and v['plan']==a[end+'_plan'] and v['acks']==a['acks'])
            need(v['transport']==a['transport'] and v['outer_receipt']==a[end+'_outer'])
            pinned(v['outer_receipt'])
        return True

    def unlabelled_only(self):
        return self.role==B and self.release['provider_absent'] is True

    def remaining_commitment_limit(self,path,pin):
        need(pin==self.release['commitment_digest'] and time.time()<=self.release['expiry'])
        allocation=self.release['commitments']
        need(ident(allocation)==pin)
        limit=allocation[path]
        need(type(limit) is int and limit>0)
        if self.role==I:
            # Charge landed payloads conservatively against a fixed user budget.
            limit-=len(self.order)*self.release['rounded_per_seed']
        return limit

    def exchange(self,kind,seed,body):
        msg=dict(profile=PROFILE,role=self.role,seed=seed,kind=kind,body=body,
                 plan=self.release['plan'],pair=self.release['pairs'][str(seed)])
        need(len(json.dumps(msg))<8192 and self.role in (A,I))
        # Existing operator supplies a bounded request/reply over the two pinned SSH
        # management sessions. The deadline applies even if one parent is lost.
        answer=self.admin.exchange(msg,self.release['expiry'])
        need(set(answer)=={'request','reply'} and answer['request']==ident(msg))
        return answer['reply']

    def exchange_public_offer(self,pin,role,s,public):
        need(pin==self.release['plan'] and role==self.role and s==SEEDS[len(self.order)])
        expected=spec(self.release['pairs'][str(s)],s,self.release['timeout'])
        valid(public,role,expected)
        peer=self.exchange('offer',s,public)
        valid(peer,I if role==A else A,expected)
        need(peer['keys']!=public['keys'])
        self.context=(pin,role,s)
        return peer

    def confirm_channel(self,pin,role,s,channel):
        pinned(channel)
        need(self.context==(pin,role,s))
        return self.exchange('channel',s,channel)==channel

    def confirm_closed(self,pin,role,s,channel,ciphertext):
        need(self.context==(pin,role,s))
        pinned(channel)
        fd=os.open('DenseTNT-CL1312-'+role,os.O_RDONLY|os.O_NOFOLLOW|os.O_DIRECTORY,
                   dir_fd=self.registry_parent_fd)
        action='acknowledged' if role==A else 'ack-sent'
        try:rec=prior(fd,f'{s}-{action}')
        finally:os.close(fd)
        need((rec['step'],rec['seed'],rec['stage'],rec['plan'])==(action,s,role,pin))
        need(rec['hash']==ident(rec['body']))
        short=dict(channel=channel,ack=rec['hash'],ciphertext=ciphertext)
        need(self.exchange('closed',s,short)==short)
        self.transport[str(s)]=short
        self.order.append(s)
        self.context=None
        return True

def entry(role,release_pin,release,registry_parent_fd,plan,evidence,*,admin=None,basis=None,adapter=None):
    """The original supervisor supplies the pin separately from site-private records."""
    ctx=Operator(role,release_pin,release,registry_parent_fd,admin)
    need(ident(plan)==release['plan'] and ident(evidence)==ctx.admin_pin(role))
    if role==I:
        block=evidence['granule']
        need(type(block) is int and block>0)
        need(release['rounded_per_seed']==((plan['per_seed']+block-1)//block)*block)
    if role==B:
        need(admin is None and adapter is not None and basis is not None)
    else:
        need(admin is not None and adapter is None and basis is None)
    result=operate(ctx,role,plan,evidence,secure=ctx if role!=B else None,basis=basis,adapter=adapter)
    if role==B:return result
    need(ctx.order==list(SEEDS))
    return dict(role=role,result=result,plan=release['plan'],transport=ctx.transport,
                acks={k:v['ack'] for k,v in ctx.transport.items()})
