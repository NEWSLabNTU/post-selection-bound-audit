"""CG development handoff only. Run each entry in its separately authenticated domain."""
import json
import os
from threading import Lock

import child_o
import holder_o
import order2
from transfer_o import plan_bytes, stamp, target

s = order2.s
need = s.need


def _checked(plan, prepared, prior):
    # No Batch, snapshots, endpoint or original authorization bodies on this side.
    canonical = plan_bytes(plan)
    need(type(prepared) is tuple and type(prior) is tuple and
         len(prepared)==len(prior)==3, 'three rows')
    anchors = set()
    payload = []
    for seed,t,row,claim in zip(s.SEEDS,plan.tickets,prepared,prior):
        need(type(row) is tuple and len(row)==3 and type(row[0]) is int and
             type(row[1]) is str and (row[0],row[1])==(seed,t.issue),'ordered member')
        need(type(claim) is tuple and len(claim)==4 and type(claim[0]) is int and
             type(claim[1]) is str and claim[:2]==row[:2],'prior identity')
        auth,slot = claim[2:]
        need(stamp(auth) and stamp(slot) and auth!=slot and
             anchors.isdisjoint((auth,slot)),'prior uniqueness')
        anchors.update((auth,slot))
        raw = row[2]
        need(type(raw) is bytes and s.digest(raw)==t.expected_sha256,'ticket bytes')
        b = json.loads(raw)
        need(type(b) is dict and s.wire(b)==raw and type(b['seed']) is int
             and b['seed']==seed and b['profile']==plan.profile and b['arm']==s.ARM
             and b['common']['runtime']==plan.runtime,'binding scope')
        need(b['system']['authorization']==auth and b['system']['reservation']==slot,
             'prior mismatch')
        payload.append(raw)
    need(anchors.isdisjoint(t.expected_sha256 for t in plan.tickets),'circular prior')
    return canonical,tuple(payload)


def review(plan,*,prepared,prior):
    """Supervisor pre-acceptance check. Only canonical plan bytes go back to original custody."""
    return _checked(plan,prepared,prior)[0]


def accept_at_source(batch,plan,*,reviewed):
    """Source process ONLY, once per batch. The independent witness records acceptance."""
    from source_batch import Batch
    need(type(batch) is Batch and type(reviewed) is bytes and reviewed==plan_bytes(plan),
         'reviewed plan')
    need(batch.accept(plan) is True,'source acceptance')
    return True


def supervise(plan,seed,*,prepared,prior,accepted,original_code,review_bytes,channels,launch):
    """One released seed. accepted reads the original witness, never calls Batch.accept."""
    canonical,bindings = _checked(plan,prepared,prior)
    need(type(seed) is int and seed in s.SEEDS,'active seed')
    record = accepted(plan.batch)
    need(type(record) is dict and stamp(record.get('event')) and s.wire(record)==s.wire(
        dict(batch=plan.batch,plan=s.digest(canonical),accepted=True,event=record['event'])),
        'unconfirmed batch')
    return order2.supervise(plan,seed,bindings=bindings,original_code=original_code,
                            review_bytes=review_bytes,channels=channels,launch=launch)


def worker(plan,seed,*,binding_bytes,proof,channels,engine,original_code,review_bytes,
           endpoint,authority,dev,journal):
    """Fresh protected child only. endpoint grants only the current peer's one-way receiver."""
    lock = Lock()
    pid = os.getpid()

    def receive_one(member,entry):
        # Deliberately never release this latch, including after a failed receive.
        need(lock.acquire(blocking=False),'spent transfer')
        need(pid==os.getpid() and type(member) is int and member==seed and stamp(entry),
             'transfer identity')
        address = target(plan,member,pid,binding_bytes)
        receiver,attestor = endpoint(address,entry)
        snap = child_o.receive_one(plan,member,binding_bytes=binding_bytes,receiver=receiver,
                                   attestor=attestor,original_code=original_code,
                                   review_bytes=review_bytes)
        need(snap.seed==member and snap.generation==proof['generation'] and
             snap.source_id==proof['basis'] and s.wire(snap.pins)==s.wire(proof['pins'])
             and s.digest(s.wire(snap.keys))==proof['keys'],'snapshot commitment')
        t = plan.tickets[s.SEEDS.index(member)]
        return holder_o.bind(snapshot=snap,original_code=original_code,review_bytes=review_bytes,
                             expected_sha256=t.expected_sha256,binding_bytes=binding_bytes,
                             authority=authority,dev=dev,proof=journal)

    return order2.worker(plan,seed,binding_bytes=binding_bytes,proof=proof,channels=channels,
                         engine=engine,original_code=original_code,review_bytes=review_bytes,
                         receive_one=receive_one)
