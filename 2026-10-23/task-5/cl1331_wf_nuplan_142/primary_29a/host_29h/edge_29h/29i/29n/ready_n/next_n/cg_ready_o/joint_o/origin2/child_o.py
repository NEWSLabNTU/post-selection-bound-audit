"""Fresh authenticated child only. One dedicated receive endpoint. No parent-side launch."""
import json
import os
import holder_o
import joint_o
from origin_ready import references,need,canon
from transfer_o import target,decode,binding

def receive_one(plan,seed,*,binding_bytes,receiver,attestor,original_code,review_bytes):
    try:
        address=target(plan,seed,os.getpid(),binding_bytes)
        src=references(original_code,review_bytes)[seed]
        # Out-of-band authenticated manifest pin and generation. Never trust an in-band offer.
        summary=attestor.consume(address,receiver)
        need(type(summary) is bytes,'child grant')
        b=json.loads(binding_bytes)
        sy=b['system']
        need(binding(seed,src,summary,plan.runtime,sy['authorization'],sy['reservation'])
             ==binding_bytes,'child binding')
        snap=decode(receiver,summary,src,seed)
    finally:
        receiver.close()
    need(attestor.received(address,summary) is True,'child receipt')
    return snap

def child_exit(plan,seed,*,binding_bytes,receiver,attestor,engine,original_code,review_bytes,
               authority,dev,proof,authorize,seal):
    try:
        snap=receive_one(plan,seed,binding_bytes=binding_bytes,receiver=receiver,
                         attestor=attestor,original_code=original_code,review_bytes=review_bytes)
        t=plan.tickets[next(i for i,t in enumerate(plan.tickets) if t.seed==seed)]
        port=holder_o.bind(snapshot=snap,original_code=original_code,review_bytes=review_bytes,
                           expected_sha256=t.expected_sha256,binding_bytes=binding_bytes,
                           authority=authority,dev=dev,proof=proof)
        joint_o.worker_exit(plan,seed,engine=engine,binding_bytes=binding_bytes,
                            original_code=original_code,review_bytes=review_bytes,port=port,
                            authorize=authorize,audit_source=port.audit_source,seal=seal)
    except BaseException:
        raise SystemExit(1) from None
