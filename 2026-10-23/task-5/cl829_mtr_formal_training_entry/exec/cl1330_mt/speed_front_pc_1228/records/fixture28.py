"""Administrative fixtures only. Neither a station nor a data backend."""
import os
import hmac
from front28 import (H, parse, wire, j, s, SEEDS, ROLES, PORT, CODE, PAIR,
                     CHANNELS, Channels, Desk)

request = b'pc-fixture\n'
def pin(name):
    return H(('pc-fixture/' + name).encode())

ticket = pin('slot')
parent = dict(manifest=pin('manifest'), order=pin('order'), index=pin('index'),
              root_binding=pin('authority'), n=1)
roles = list(ROLES)
seed = SEEDS[0]
source = '/fictional/manifest'
base = '/fictional/base'
release = pin('planted')
folder = s.ROOTS[0] + '/records_%s/stage_01' % seed
check = dict(folders=[folder], rc=0, err='',
             out='seed %d, 1 windows, gate passed\nF ACCEPTED, C accepted\n' % seed)
arms = ['F_statistics','F_acted','F_product']
receipts = {n:pin(n) for n in arms+['F']}
state = dict(seed=seed, index=parent['index'], receipts=receipts)
hand = dict(seed=seed, release=release, handed=state, open=[], differs=[],
            closed='by the process of the read', acceptance=0, judged='none', folders=[folder])
objects = {PAIR[0]:wire(check), PAIR[1]:wire(hand)}
exit_obj = dict(at='fixture', seconds=0, rc=0, out=pin('out'), err=H(b''))
for n in SEEDS:
    objects['PRELABEL_%d.json'%n] = wire(dict(seed=n, release=release, index=parent['index']))
    objects['EXIT_prelabel_%d_01.json'%n] = wire(exit_obj)
objects['EXIT_%d_01.json'%seed] = wire(exit_obj)
order = list(objects)
pins = {key:H(raw) for key,raw in objects.items()}
body0 = dict(role='planted', root=s.ROOTS[0], release=release, parent=parent,
             input=source, npz_root=base, counts=[1], latest_closed=True, hold=[],
             release_verified=True, design_proof=pin('design'), programs=s.MADE_CODE,
             joint=None, made_design_and_release_match=True, admin=pins)
# Assemble the expected projection directly from fixture definitions. No call to
# the candidate projection, routing, fingerprint or old test generator.
head = 'gate passed'
tail = 'F ACCEPTED, C accepted'
entry = dict(seed=seed,exit_rc=0,check_rc=0,exited=True,open=[],judged='none',
             acceptance=0,head=head,tail=tail,latest_complete=True,past_label_opens=None,
             evidence=pins[PAIR[1]],folders=[folder],handed=state,
             final={n:dict(name=n,folder=folder,sha256=pin(n),copies=1) for n in arms})
common = dict(role='planted',root=s.ROOTS[0],release=release,parent=parent,
              administrative=H(wire(body0)),programs=s.MADE_CODE,design_proof=pin('design'),
              prelabel_codes=[0,0,0])
admin = dict(**common,entries=[entry],exited=True,unresolved_HOLD=[],proof_complete=True,joint=None)
case = dict(**common,hold_count=0,entries=[
    dict(seed=seed,exit_rc=0,check_rc=0,head=head,tail=tail,acceptance=0,judged='none',
         open_count=0,evidence=pins[PAIR[1]],f=pin('F'),acted_name='F_acted',acted=pin('F_acted'))])
# Blank and formal are opaque Office messages only. There are no records or values.
bodies = [body0] + [dict(role=r,root=s.ROOTS[k],release=pin(r),parent=parent,
             admin={'HANDED_%d.json'%n:pin(r+str(n)) for n in (SEEDS if k==2 else SEEDS[:1])})
             for k,r in enumerate(roles) if k]
point = dict(reference='fixture-only')
lease = dict(ticket=ticket,scope=j.SCOPE,code=list(CODE),request_pin=H(request),wrapper=PORT,
             lab_only=True,host='PC-only',exclusive=True,receiver='custodian-summary-only',
             new_label_access=False,input_authority=parent['root_binding'],parent=parent,
             input=source,npz_root=base,location_pins={r:{} for r in roles},
             body_pins=[H(wire(b)) for b in bodies],
             admin_pins=[H(wire(admin)),pin('blank-a'),pin('formal-a')],
             case_pins=[H(wire(case)),pin('blank-c'),pin('formal-c')],
             review_pins=[pin('review-'+r) for r in roles],primary_pin=H(wire(point)))
capacity = dict(free=1000000,promised=10000,budget=50000,peak=50000)
diffs = ['minus_CG','minus_donor_fill','minus_N6_fill','minus_S','same_windows_S_minus_C_F0']

def expected(k):
    # The contrasts here are opaque structural tokens. No old tests or data.
    x = dict(stationary={'P10':{},'near_stationary':{}},middle_high={'token':[1,2,3][k]})
    if k == 2:
        x['fallback'] = {q:{v:None for v in diffs} for q in ('all','own')}
        x['folds'] = {str(n):{} for n in SEEDS}
    return x

def mock_summary(k):
    seeds = list(SEEDS if k == 2 else SEEDS[:1])
    f = None
    if k == 2:
        tab = dict(model='MTR',unit='mm',passers=seeds,seeds={str(i):dict(fold_totals={}) for i in seeds},
                   all=dict.fromkeys(diffs),own=dict.fromkeys(diffs))
        f = dict(scope='joint',table=tab)
    return wire(dict(scope='joint' if k==2 else 'single_only',passers=seeds,unit='mm',
             fallback=f,fold_counts_checked={},stationary=dict(P10={},near_stationary={}),
             middle_high=dict(token=k+1)))

class Fiction:
    lab_only = True

    def __init__(self, path, variant):
        self.variant, self.log, self.ops = variant, [], []
        self.keys = {name:os.urandom(32) for name in CHANNELS}
        self.desk = Desk(path, Channels(self.keys, self.sign), ticket, H(request),
                         test_check=pins[PAIR[0]])
        self.identity = []

    def take(self,t,key,path,h):
        self.consume(t,key,path,h)
        name=key[-1]
        self.log.append(name)
        return objects[name] + b' ' if self.variant=='check' and name==PAIR[0] else objects[name]

    def observe(self,frame,event,arg):
        if event=='call' and frame.f_code.co_name=='project' and frame.f_globals.get('__name__')=='admin27':
            self.identity.append([frame.f_locals[q] is objects[name]
                                  for q,name in zip(('check','hand'),PAIR)])

    def sign(self,who,query):
        prefix, signer, t, op, args, nonce = parse(query)
        if (prefix, signer, t) != ('front-v1',who,ticket):
            raise RuntimeError('fixture query')
        self.ops.append((who,op))
        if op=='assignment':
            data=lease
        elif op=='status':
            data=dict(ticket=t,revoked=self.variant=='revoke' and self.log==[PAIR[0]],
                      sole=True,begin=0,end=4102444800,memory=capacity,disk=capacity)
        elif op=='joint-S':
            data=point
        elif op=='completion':
            data=self.completion
        else:
            k=roles.index(args[1])
            r=roles[k]
            if op=='batch':
                data=bodies[k]
            elif op=='members':
                hands=({str(seed):H(wire(hand))} if k==0 else
                       {str(n):pin(r+str(n)) for n in (SEEDS if k==2 else SEEDS[:1])})
                if self.variant=='owner':
                    hands[str(seed)]=pin('unrelated')
                data=dict(identity=[r,s.ROOTS[k],pin(r),parent['index'],hands],members={},locations={})
            elif op=='contrast':
                if len(args)!=3:
                    raise RuntimeError('leaked summary')
                data=dict(ticket=t,role=r,case=lease['case_pins'][k],
                          authority=lease['review_pins'][k],expected=expected(k))
                if self.variant=='review' and k==1:
                    data['expected']['middle_high']['token']=9
            else:
                raise RuntimeError('fixture op')
        key='ledger' if self.variant=='channel' and who=='ownership' else who
        raw=wire(data)
        return raw,hmac.digest(self.keys[key],query+b'\0'+raw,'sha256')
