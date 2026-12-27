"""Administrative admission logic. The original trusted registry must verify signatures, pin files and
attest site facts. No registry implementation, credentials or fallback to unsigned configuration."""
from .transfer import B1,B2,START_B1,START_B2,COMPLETE_B2,INDEX,ACT,WEIGHTS,SIZE,SEEDS,need,pinned
from .reader import ident,R9,PRIMITIVES,READER,CACHE_SHA,FEATURES_SHA
from pathlib import PurePosixPath
ROLE={'B3-source':'118','B3-intake':'241','B4':'241','B2-private-link':'118','table-consumer':'241'}
from .anchors22 import MANIFEST
from .lineage22 import OWNER, REQUEST
from .origin23 import KIT,REVIEW,PROFILES
PINS={'kit23':KIT,'review23':REVIEW,'sealed23':PROFILES['sealed'],'compact23':PROFILES['compact'],'linked':MANIFEST,'linked_owner':OWNER,'linked_request':REQUEST,'B1_start':START_B1,'B2_start':START_B2,'B2_complete':COMPLETE_B2,
      'B1':B1,'B2':B2,'native':INDEX,'actions':ACT,'r9':R9,'primitives':PRIMITIVES,
      'reader':READER,'cache':CACHE_SHA,'features':FEATURES_SHA}
def admission(registry,role,p,observed):
    need(role in ROLE and p['stage']==role and p['host']==ROLE[role]==observed['host'])
    need(p['model']=='DenseTNT' and p['seeds']==list(SEEDS))
    need(p['weights']=={str(s):WEIGHTS[s] for s in SEEDS} and p['pins']==PINS)
    need(observed['user']=='thsxw' and observed['host_identity']==p['host_identity'])
    for field in ('host_identity','scope','attempt','authority','review','entry','environment','evidence','code'):
        need(p[field]==observed[field])
    for field in ('authority','review','entry','environment','evidence','code','chain'):
        pinned(p[field])
    need(registry.verify_original_release(ident(p),role,p['attempt']) is True)
    need(registry.confirm_unspent_and_no_prior_output(p,observed) is True)
    need(registry.reconcile_runtime_and_imports(p,observed) is True)
    if role in ('B3-source','B3-intake','B4'):
        for field in ('B1_closes','B2_close_admin','same_build','original_retained','route'):
            pinned(p[field])
            need(registry.verify_bound_evidence(field,p[field],p) is True)
        root=PurePosixPath(p['root'])
        import re
        need(str(root)==p['root'] and root.parent==PurePosixPath('/home/thsxw/womd_recv_v1'))
        need(re.fullmatch('densetnt_b_[a-z0-9_]+',root.name))
    if role.startswith('B3-'):
        need(p['route_from']=='118' and p['route_to']=='241' and p['per_seed']==SIZE)
        need(p['encoding']=='uncompressed' and p['payload_only']=='R9' and p['total']==3*SIZE)
        need(registry.verify_channel_and_both_roles(p,observed) is True)
        if role=='B3-intake':
            need(observed['exclusive_empty_private_root']==p['root'])
            free,quota,block,files=(observed[k] for k in ('available','remaining_quota','block','free_inodes'))
            reserve,extra,spare=(p[k] for k in ('leave','index_and_peak','reserved_inodes'))
            need(all(type(v) is int and v>0 for v in (free,quota,block,files,reserve,extra,spare)))
            need(min(free,quota)>=3*((SIZE+block-1)//block)*block+reserve+extra)
            need(files>=9+spare)
    if role=='B4':
        need(p['scope']=='unlabelled-inputs-only' and observed['provider_absent'] is True)
        need(registry.verify_three_intake_receipts(p) is True)
        need(registry.verify_reader_and_independent_reference(p,observed) is True)
    if role in ('B2-private-link','table-consumer'):
        need(p['payload_only']=='restricted-calibration' and p['through_B3'] is False)
        need(registry.verify_restricted_domain_pair(p,observed) is True)
    # This return value is just a fingerprint. A controller must still claim the exact operation once.
    return ident(p)
