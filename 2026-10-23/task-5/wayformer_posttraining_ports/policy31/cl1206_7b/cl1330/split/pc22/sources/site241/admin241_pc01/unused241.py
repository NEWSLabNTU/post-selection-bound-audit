"""PC draft. Only a trusted, read-only namespace lookup can establish non-use."""
ROOT='/home/thsxw/wf_nuplan_7b_241_a01'
BATCH='wf-nuplan-7b-241-a01'
INDEX='383a1e872d3d0aa5c5cb60f206d934bd9754723b835e3414ca52342dab294af4'
def inspect_only(authenticated_registry):
    # Lookup across ALL prior permits for this root/attempt, including aborted and pending.
    # Do not infer absence from a missing backend, changed digest, empty local tree or a fresh ticket.
    identity=dict(scope='Wayformer-nuPlan-7b',host='newslab-server-241',root=ROOT,batch_id=BATCH,attempt=1)
    record=authenticated_registry.lookup_attempt_readonly(**identity)
    if (record.identity!=identity or record.complete_history is not True or
        record.any_prior_record is not False or record.any_outstanding is not False or
        type(record.asof_ns) is not int or record.asof_ns<=0):
        raise ValueError('HOLD')
    h=record.evidence_sha256
    if type(h) is not str or len(h)!=64 or not all(k in '0123456789abcdef' for k in h) or not int(h,16):
        raise ValueError('HOLD')
    return dict(identity=identity,index=INDEX,asof_ns=record.asof_ns,registry_proof=h,
                observed_unused=True,stage_authority=False)
