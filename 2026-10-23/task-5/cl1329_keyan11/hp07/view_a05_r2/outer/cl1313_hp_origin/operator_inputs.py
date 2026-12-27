"""Original operator's pre-P input adapter. Pure values, no input discovery,
registration, issuance, transport, or permission. Existing trusted original
operator must authenticate each projection against the actual source records.
A bare dictionary received from the guest cannot establish these facts.
"""
import json, re
from hashlib import sha256

PINS='e0345ba2ac4bb6cf365f025bd08060d1d24ec31debf6885cda812ee9d5c6dca2'
PLAN='04e5b98f580ca72dbf0d1cf43039f24a1b28e7655e71a497acd17fec9c130c03'
GPU='GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f'
BINARY={'python':'181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8',
        'bwrap':'bf6cf3d4456665f5d80c14eb79a76e0ce87b39a0883e614a161658b4ec33492c',
        'nvidia-smi':'145cc0ce04286ca2cddc7f39eb63b2cfc1431609125604d3aafdf37631e8c0be'}
BASIS=('quota_basis','runtime_basis','domain_basis')
PRIOR=('technical_review','origin_admission','mtr_accept_release','bytes_decision','lifetime_decision','original_domain')
SEEDS=('6','7','8')

def need(x):
    if not x: raise ValueError('HP07 HOLD')

def digest(x):
    need(type(x) is str and re.fullmatch('[a-f0-9]{64}',x) and int(x,16)>0)
    return x

def pos(n):
    need(type(n) is int and n>0)
    return n

def exact_flags(row,fields):
    for k in fields.split():
        need(row[k] is True)

def source_policy(o,pc,plan,record):
    # Authenticated administrative count of actual reported conflicts.
    # Host-wide writer absence is neither requested nor inferred.
    need(record.authenticated is True and record.run==o.RUN=='HP07-a05')
    need(type(record.source_conflicts) is int and record.source_conflicts==0)
    need(record.evidence['lifetime_decision']==o.LIFETIME_DECISION)
    need(record.evidence['bytes_decision']==o.BYTES_DECISION)
    need(sha256(plan).hexdigest()==PLAN==pc.PLAN)
    rows=pc.obligations(plan)
    need(len(rows)==18 and sum(r[3] for r in rows[:15])==24104)
    need([r[0] for r in rows[15:]]==['weight_2026100'+s for s in SEEDS])
    # No future outcome is presumed. The original reader and ticket must
    # independently verify and close each member before any decoding.

def effective_limits(limits):
    # Explicitly confirmed nonbinding controls may be represented as
    # 'unlimited'. ESRCH, an absent executable or missing input is not that.
    def finite(row,primary,required):
        out={primary:pos(row[primary])}
        for k in required:
            v=row[k]
            if v!='unlimited': out[k]=pos(v)
        for k in row.keys()-out.keys()-set(required):
            out[k]=pos(row[k])
        return out
    need(set(limits)=={'ram','disk','gpu','process'} and set(limits['process'])==set(SEEDS))
    return dict(ram=finite(limits['ram'],'available',('ancestor_residual',)),
                disk=finite(limits['disk'],'available',('effective_quota',)),
                gpu=finite(limits['gpu'],'free',()),
                process={s:finite(limits['process'][s],'available',('address_space','data_limit'))
                         for s in SEEDS})

def before_prefix(o,resources,activation,adapter,pc,plan,record,now_ns):
    """Return an internal comparison snapshot, never an active site or ticket.
    record is an externally authenticated joined projection of the existing
    operator evidence. Values for memory/process/disk are NET remaining bytes,
    including deductions for other commitments, placement and inherited space.
    Leave the real PC prelog and later admission digest entirely out.
    """
    need(record.authenticated is True and record.target=='241')
    need((record.run,record.grant,record.manifest,record.objects_sha256)==
         (o.RUN,o.GRANT,o.MANIFEST,o.OBJECTS))
    need(record.pins_sha==PINS and record.plan_sha==PLAN==pc.PLAN==sha256(plan).hexdigest())
    need(record.reviews==o.REVIEWS+[adapter.FINAL] and record.binaries==BINARY)
    need(pc.MANIFEST==o.MANIFEST and pc.RUN==o.RUN and pc.GRANT==o.GRANT)
    need(pos(record.valid_from_ns)<=pos(now_ns)<pos(record.valid_until_ns))
    need(all(type(v) is str and v.strip() for v in (record.host,record.boot,record.executor)))
    need(record.host=='newslab-server-241' and pos(record.uid)==1000090)
    need(set(record.evidence)==set(PRIOR))
    refs={k:digest(record.evidence[k]) for k in PRIOR}
    basis={k:digest(getattr(record,k)) for k in BASIS}
    need(record.gpu_uuid==GPU and record.gpu_index==0 and type(record.gpu_index) is int)
    need(record.compute_pids in ([],()))  # usable RAM must exclude swap
    exact_flags(record.controls,'mtr06_resource_clear gpu0_released complete_lifetime available_inodes '
        'descriptor_capacity private_output original_identity trusted_imports '
        'isolation_ready readonly_sharing weights_deferred external_custody effective_limits '
        'peak_bounds_supported no_unresolved_attempt')
    source_policy(o,pc,plan,record)
    limits=effective_limits(record.limits)
    budget,quota,margins=resources.compute(o,activation,record.planned,record.cpu,
                                         record.allowance,record.gpu,limits)
    # Snapshot copies avoid mutable aliases and never set ACTIVE_ONCE.
    snapshot=dict(run=o.RUN,grant=o.GRANT,manifest=o.MANIFEST,executor=record.executor,
                  host=record.host,uid=record.uid,boot=record.boot,target=record.target,
                  valid_from_ns=record.valid_from_ns,valid_until_ns=record.valid_until_ns,
                  python_sha256=BINARY['python'],reviews=record.reviews,evidence=refs,
                  budget=budget,quota=quota,**basis)
    return json.loads(o.wire(snapshot)),margins

def compare_before_entry(o,snapshot,initial,verified,now_ns):
    """After an authentic P only, compare to the original operator evidence.
    The reviewed observer.origin still performs its own binding and checks.
    Any mismatch after P locks the same attempt. Never retry or issue P here.
    """
    need(initial.authenticated is True and verified.authenticated is True)
    need(verified.state=='ACTIVE_ONCE' and initial.admission_sha256 is None)
    need((initial.run,initial.grant,initial.manifest,initial.original_holder)==
         (o.RUN,o.GRANT,o.MANIFEST,verified.executor))
    need(initial.plan_sha==PLAN==sha256(initial.plan).hexdigest())
    need(snapshot['manifest']==initial.manifest)
    need(pos(initial.activation)<=pos(now_ns))
    need(pos(verified.valid_from_ns)<=initial.activation and now_ns<pos(verified.valid_until_ns))
    need(type(verified.uid) is int)
    need(set(snapshot['evidence'])==set(PRIOR))
    need(type(verified.source_conflicts) is int and verified.source_conflicts==0)
    need(verified.evidence['lifetime_decision']==o.LIFETIME_DECISION)
    need(verified.evidence['bytes_decision']==o.BYTES_DECISION)
    need(verified.evidence==dict(snapshot['evidence'],pc_prelog=digest(initial.pc_prelog)))
    need(set(snapshot)==set('run grant manifest executor host uid boot target valid_from_ns valid_until_ns python_sha256 reviews evidence budget quota'.split())|set(BASIS))
    for k,v in snapshot.items():
        # The manifest belongs to Pre. adapter.bind adds it to site.
        if k not in ('manifest','evidence'): need(getattr(verified,k)==v)
    o.budget(verified.budget,verified.quota)
