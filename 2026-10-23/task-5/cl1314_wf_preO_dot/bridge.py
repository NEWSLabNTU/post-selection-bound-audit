'''Called only inside the reviewed supervisor. No signature trust is established by a hash.'''
import json, os, math
from .custody import SEEDS, NAMES, COMMON, MAIN, PIN, SRC, DST, RUN, sha, need, valid, wire, bindings

def check_pair(receipts):
    '''Administrative evidence only. Parent authenticates each original before this call.'''
    need(set(receipts)=={'export','receive'})
    for role,row in receipts.items():
        scope=json.loads(row['scope'])
        claim=json.loads(row['claim'])
        done=json.loads(row['done'])
        ticket=claim['ticket']
        need(scope==claim['scope'] and ticket['scope_sha']==sha(wire(scope)))
        need(scope['role']==scope['unit']==role and scope['purpose']=='custody_only')
        need(scope['run']==RUN and scope['binding']==PIN and scope['seed'] is None)
        need(scope['src']==str(SRC) and scope['dst']==str(DST))
        need(done==dict(unit=role,claim=sha(row['claim']),bindings=PIN,files=bindings()['files']))
        need(row['pid']==scope['pid'] and row['exit_observed'] is True)
        for key in ('process_rc','shell_rc','transport_rc'):
            need(type(row[key]) is int and row[key]==0)
        need(row['done_sha256']==sha(row['done']) and row['complete'] is True)
        need(ticket['evidence']['owner_transfer']==row['owner_transfer'])
    a,b=receipts['export'],receipts['receive']
    need(a['owner_transfer']==b['owner_transfer'] and a['channel']==b['channel'] and valid(a['channel']))

class Parent:
    '''authority is supplied by the real issuer, never by a reader request or a CLI.'''
    def __init__(self,authority):
        self.a=authority
        self.scope=None
        self.closed=False
        self.profile_seen=False
        self.seed_seen=False
    def authenticated_duplex(self,role,rx,tx,pin):
        return self.a.verify_channel(role,rx,tx,pin)
    def consume_verified_once(self,scope_bytes):
        need(self.scope is None)
        self.scope=s=json.loads(scope_bytes)
        need(s['pid']==os.getpid() and s['binding']==PIN and s['attempt']==1)
        main=s['role']=='main'
        keys=COMMON|MAIN if main else COMMON
        # Original identities, signatures, site, purpose, command, module and deadlines
        # are verified at the authority boundary. No self-issued JSON grants.
        ev=self.a.authenticate_originals(scope_bytes,keys)
        need(set(ev)==keys and all(valid(d) for d in ev.values()))
        if main:
            check_pair(self.a.authenticated_pair(ev['transfer_exit'],ev['owner_transfer']))
            state=self.a.authenticated_progress(scope_bytes,ev)
            need(state['seed']==s['seed'] and state['purpose']=='first_read_W3_12b')
            need(state['run']==RUN and state['pid']==os.getpid())
            need(state['model']=='Wayformer' and state['dataset']=='WOMD')
            need(state['prior_source_accesses']==0 and state['private_outputs_closed'] is True)
            need(state['provisional_census']==(5867,9,5858) and state['P7_count']==39)
            need('census' not in state) # no assertion of observed future validity at prelabel
            need(state['roster_digest'] and valid(state['roster_digest']))
            self.roster=state['roster_digest']
            need(state['model_binding']==bindings()['models'][str(s['seed'])])
            need(set(state['prelabel'])==set(SEEDS) and set(state['order'])==set(SEEDS))
            for seed in SEEDS:
                pre=state['prelabel'][seed]
                need(pre['actions']==3150786 and pre['outside']==0 and pre['verified'] is True)
                order=state['order'][seed]
                need(order['windows']==5858 and order['actions']==148468 and order['reread'] is True)
                need(order['producer_rc']==order['reread_rc']==0)
            need(state['final_code_bound'] is True and state['positive_verified'] is True)
            need(state['label_stream_unconsumed'] is True and state['all_prelabel_before_access'] is True)
        self.ev=ev
        transaction=self.a.reserve_or_join_exact_unit(scope_bytes,ev)
        need(valid(transaction))
        return dict(scope_sha=sha(scope_bytes),evidence=ev,transaction=transaction)
    def match_seed_context(self,seed,roster,model,orders,primary,draws,independent,claim):
        need(self.scope['seed']==seed)
        digest=sha(wire([roster.ids,roster.source,roster.lexical,roster.store]))
        need(digest==self.roster)
        return self.a.confirm_in_memory_sources(self.ev,seed,model,orders,primary,draws,independent,claim)
    def private_profile(self,seed,profile):
        need(not self.profile_seen and not self.closed and self.scope['seed']==seed)
        self.profile_seen=True
        return self.a.in_seed_profile_only(seed,profile)
    def private_seed(self,seed,result,loss,direction):
        need(self.scope['seed']==seed and not self.seed_seen and not self.closed)
        self.seed_seen=True
        need(result.gate['pass'] is self.profile_seen)
        if not self.profile_seen:need(direction is None)
        else:
            n=direction['n']
            need(type(n) is int and n>=0)
            need(set(direction)==({'n'} if n<=4 else {'n','T_m'}))
            if n>4:need(math.isfinite(direction['T_m']))
        return self.a.finish_in_seed_only(seed,result,loss,direction)
    def restricted_receipt(self,b):
        need(not self.closed and self.seed_seen==(self.scope['role']=='main'))
        self.closed=True
        return self.a.retain_admin(b)
