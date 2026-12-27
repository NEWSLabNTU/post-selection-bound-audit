"""HP07-a01 one synchronous handoff, review source only.

Called on the original holder's release event, never on a clock. No command
entry, authority, signing, registry storage, transport, poll or retry here.
The coordinator controls the unique original registry and the exclusive P
commit. Its server-side agent must be the actual authorised custodian of that
record. Do not introduce a second issuer. No raw observations leave the holder.
"""
from hashlib import sha256
import json
import os

PROJECTION = '7027b09da82563bf7246594b09eb65698fadefdc3830e5f143e7bf1250dcb968'
REVIEW = '5b3ad61e5e20a34ad6e096e5641a62a6bd5c2a0ecc88bf5dd937b3de20dc8668'
PINS = 'e62935181eaba5c1e9b4b06685645e1c6c5beb44ae26f90c4f47b4a2b5378652'
RUN = 'HP07-a01'


def need(ok):
    if not ok:
        raise ValueError('HP07 HOLD before P, otherwise LOCK')


def digest(raw):
    need(type(raw) is bytes and len(raw) > 0)
    return sha256(raw).hexdigest()


def handoff(bound, registry, holder, plan, archive, record, assessment,
            projection_bytes, pin_bytes, review_bytes):
    """Inject already authenticated original channels and original code bytes.

    bound.loaded(logical_path, sha256) resolves the operator's pinned, already
    loaded module, not a path search. registry is the coordinator's sole
    authoritative endpoint with the original Desk authentication methods.
    holder is the original in-domain endpoint. All calls are synchronous.
    """
    need(digest(projection_bytes) == PROJECTION and digest(review_bytes) == REVIEW)
    spec = json.loads(projection_bytes)
    need(digest(pin_bytes) == PINS == spec['pins'])
    need(digest(plan) == spec['plan'] and digest(archive) == spec['projected']['BUNDLE'])
    pins = {}
    for row in pin_bytes.decode('utf-8-sig').splitlines():
        h, path = row.split('\t')
        path = path.replace('\\', '/')
        need(path not in pins)
        pins[path] = h
    need(len(pins) == 11)
    modules = {}
    for role, ref in spec['modules'].items():
        name, h = ref['path'], ref['sha256']
        if name in pins:
            need(pins[name] == h)
        modules[role] = bound.loaded(name, h)

    def extra(name):
        return bound.loaded(name, pins[name])

    desktop = extra('cl1312_keyan10/hp/desktop.py')
    reconcile = extra('cl1312_keyan10/hp/pc_reconcile.py')
    combo = extra('cl1312_hp_combo/projection.py')
    o, pc = modules['o'], modules['pc']
    need(o.RUN == pc.RUN == RUN)
    need(o.MANIFEST == pc.MANIFEST == spec['projected']['MANIFEST'])
    need(o.BUNDLE == digest(archive) and o.GRANT == spec['grant'])
    need(o.LIFETIME_DECISION == spec['lifetime_decision'] and
         o.BYTES_DECISION == spec['bytes_decision'])
    need(record.executor == holder.identity)
    parent = os.getpid()
    # No P until actual original admission and all endpoints are available.
    # The release handler checks the real schedule and WF-O handback if due.
    desk = desktop.Desk(pc, modules['activation'], reconcile, combo, registry, plan)
    endpoints = (registry.commit_prefix, registry.commit_continuation,
                 registry.receipts, registry.finish, registry.authenticate_original,
                 registry.same_original_exchange, holder.activated, holder.attest)
    need(all(callable(f) for f in endpoints))
    need(registry.ready_for_original(RUN, PROJECTION, REVIEW, holder.identity) is True)
    order = ('limits18','phase','inputs','o','resources','activation','adapter','pc','observer')
    _, _, _, after_p = modules['holder_call'].before_p(
        *(modules[k] for k in order), plan, record, assessment)
    need(os.getpid() == parent)
    # commit_prefix must durably consume the original number before returning
    # the committed bytes. Failure, uncertainty or process death stays locked.
    raw = registry.commit_prefix(RUN, pc.GRANT, pc.MANIFEST, pc.PLAN, desk.items)
    initial = desk.prefix(raw)
    need(initial.original_holder == holder.identity)
    verified = holder.activated(initial)
    used = False

    def exchange(p, a):
        nonlocal used
        need(not used and os.getpid() == parent and p == initial.pc_prelog)
        used = True
        pa = registry.commit_continuation(RUN, p, a)
        return desk.continuation(p, a, pa)

    # The approved after_p performs the only compose / bind / stage / invoke
    # and consumes the bounded original administrative records after exit.
    origin, outer = after_p(initial, verified, archive, exchange)
    need(used and os.getpid() == parent and desk.phase == 'linked')
    need(outer.status == 'PENDING_PC' and outer.exit == 0)
    need(origin.pending_sha == outer.proof and origin.run == outer.run == RUN)
    p, a = initial.pc_prelog, desk.pa.admission_sha256
    # Separate attestations. No creation of CL253 or durable evidence here.
    signed_origin, signed_outer = holder.attest(p, a, origin, outer)
    independent_combo, durable = registry.receipts(RUN, p, a)
    result = desk.close(signed_origin, independent_combo, signed_outer, durable)
    need(result['pending'] == outer.proof and result['state'] == 'ACCOUNTED_ONLY')
    need(registry.finish(RUN, p, a, result) is True)
    return result
