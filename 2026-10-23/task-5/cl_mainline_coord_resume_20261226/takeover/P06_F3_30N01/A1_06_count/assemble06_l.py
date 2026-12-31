"""First dev decision, original trusted PC process only. No CLI or transport.

Call once(T5, fetch, locked, observation, batch, exchange) once per authorized
attempt. Alternatively step the same stages() generator if the holder already
has a receive loop. Stop on any exception. Responses come from the existing
independent authorities at their own events. No grant, signature, self-receipt,
sample collection, launcher invocation or ledger update is made here.
"""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
from types import ModuleType

ENTRY = "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/issue06_k.py"
ENTRY_SHA = 'a6b2a23bd2730dc9961054c28a808461e122bda42c053f449db4b745635eac7e'
WRITER_SHA = 'bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb'
SCOPE = dict(step='01_s06_f3',seed=20261006,purpose='minimum_usability_gate')
# P06_VOLUME_ORDER_29J.md, lines 6-8. Only the approved f3 estimate.
F3 = dict(primary=268435456,backup=268435456,control=67108864)
HISTORY = ('path','size','mtime_s')


def need(value,why):
    if not value:
        raise ValueError(why)


def source(root):
    p=Path(root)/ENTRY
    raw=p.read_bytes()
    need(sha256(raw).hexdigest()==ENTRY_SHA,'version')
    k=ModuleType('issue06_k')
    k.__file__=str(p)
    exec(compile(raw,str(p),'exec',dont_inherit=True),vars(k))
    need(k.BASE==SCOPE,'first only')
    return k


def head(locked):
    """Only the coordinator's authenticated projection, never the log itself."""
    if type(locked) is bytes:
        locked=json.loads(locked)
    need(locked['scope']==SCOPE['step'] and locked['reservation'] is False
         and locked['source']==WRITER_SHA,'lock source')
    return deepcopy(locked['pc_head'])


def estimate(desk,scope,basis):
    # Independent receipt and admin.pin of THIS estimate are checked by
    # volume29j._state at both events. No unmeasured obligation is set to zero.
    cost=desk.budget('f3')
    need(cost==F3,'f3 terms')
    return dict(scope=dict(scope),origin=basis['origin'],
                duration_ns=basis.get('duration_ns',desk.MIN_SECONDS*10**9),
                cost=deepcopy(basis.get('cost',cost)))


def packet(receiver,kind,origin,body):
    return dict(scope=dict(SCOPE),recipient=receiver,kind=kind,origin=origin,body=deepcopy(body))


def intake(f,locked,batch):
    """The coordinator's earlier station metadata never come from observation."""
    authority=batch['authority']
    body=dict(custodian=authority['custodian'],pc_log_id=authority['pc_log_id'],
              pc_head=head(locked),station_head=deepcopy(batch['station_head']),
              station_log=deepcopy(batch['station_log']))
    bill=batch['costs']
    costs=dict(charges_complete=bill['charges_complete'],charges=deepcopy(bill['charges']))
    receiver=f.vol.receiver.RECEIVER
    return dict(initial=packet(receiver,'initial',authority['origin'],body),
                costs=packet(receiver,'costs',bill['origin'],costs),
                expected=packet(receiver,'runtime_expected',batch['runtime_origin'],f.runtime),
                independent=batch['independent'],authority=authority,
                estimate=estimate(f.vol.desk,SCOPE,batch['estimate']),
                proof=batch['proof'],now_ns=batch['now_ns'])


def historical(raw):
    # Only registered historical fields. The current stat remains independent.
    fixed=json.loads(raw)['fixed']['h5']
    return {k:fixed[k] for k in HISTORY}


def receipt_bytes(readback,roles):
    """Exactly the independently received originals. No lookup in issued data."""
    need(set(readback)==set(roles),'readback roles')
    need(all(type(readback[k]) is bytes for k in roles),'readback bytes')
    return {k:readback[k] for k in roles}


def final_arguments(f,pre,admitted,last):
    """Assemble authenticated projections without signing any of them."""
    proof=last['proof']
    scope=f.scope
    need(proof['group']==pre['proof']['group'],'different batch')
    # The same capture remains in f.obs. Only independently pinned references
    # for the final scope are accepted. Both decisions use their own time.
    keeper=last['keeper']
    expected=pre['expected']
    env=dict(scope=dict(scope),origin=expected['origin'],runtime=expected['body'])
    previous=dict(scope=dict(scope),sha256=last['initial_sha256'],
                  head=f.initial['pc_head'],custodian=f.initial['custodian'],
                  pc_log_id=f.initial['pc_log_id'])
    reviewed=dict(scope=dict(scope),row_pin=last['row_pin'],env_pin=last['env_pin'],
                  keeper_pin=proof['refs']['keeper']['projection'],
                  request=admitted['reviewed_request_pin'],owner_pin=json.loads(f.admission)['owner_pin'],
                  previous=f.vol.row['previous'],previous_pin=last['previous_pin'],
                  fresh_at_handoff=proof['fresh_at_handoff'],host=f.runtime['host'],
                  python=f.runtime['python']['path'],parents=f.vol.desk.PARENTS,
                  log=f.initial['station_log']['real'])
    return dict(readback=receipt_bytes(last['readback'],f.vol.entry.ROLES),
                received=last['received'],reviewed=reviewed,environment=env,keeper=keeper,
                initial=previous,checks=last['checks'],historical=historical(f.s.raw(1216)),
                current=last['current'],estimate=estimate(f.vol.desk,scope,last.get('estimate',pre['estimate'])),
                proof=proof,now_ns=last['now_ns'])


def stages(root,fetch,locked,observation,batch):
    """Each yield is an existing external handoff, not a new permission.

    The holder supplies exactly one authenticated receive_join_j.receive
    result. No replay, polling, or substitute sample on expiry.
    """
    k=source(root)
    f=k.First06(root,fetch)
    pre=intake(f,locked,batch)
    choice=f.layout(observation,**pre)
    group=pre['proof']['group']
    pre=dict(expected=pre['expected'],proof=dict(group=group),estimate=pre['estimate'])
    del observation,locked,batch
    use=yield 'use',choice
    # Original body and verified buffers never enter the outgoing selection.
    proposal=f.request(verified_buffers=use['verified_buffers'],
                       approved_gate_ref=use['approved_gate_ref'],issue_pin=use['issue_pin'],
                       reviewed_site_body=use['reviewed_site_body'],
                       reviewed_site_pin=use['reviewed_site_pin'])
    del use
    admitted=yield 'admit',proposal
    review=f.compile(scope=admitted['scope'],desk_pin=admitted['desk_pin'],
                     reviewed_request_pin=admitted['reviewed_request_pin'],
                     reviewed_site_file_pin=admitted['reviewed_site_file_pin'],
                     admission=admitted['admission'],admission_pin=admitted['admission_pin'])
    admitted=dict(reviewed_request_pin=admitted['reviewed_request_pin'])
    approved=yield 'approve',review
    issued=f.issue(approved)
    last=yield 'readback',issued
    args=final_arguments(f,pre,admitted,last)
    launch=f.handoff(**args)
    # Keep the bound method private to this same custodian. Never invoke it
    # here or serialize the flow. The authorized issuer controls launch.
    return launch,f.close


def once(root,fetch,locked,observation,batch,exchange):
    """Run a single issue. Only the four original private exchanges may supply events."""
    g=stages(root,fetch,locked,observation,batch)
    try:
        kind,payload=next(g)
        while True:
            answer=exchange(kind,payload)
            try:
                kind,payload=g.send(answer)
                del answer
            except StopIteration as done:
                return done.value
    finally:
        g.close()
