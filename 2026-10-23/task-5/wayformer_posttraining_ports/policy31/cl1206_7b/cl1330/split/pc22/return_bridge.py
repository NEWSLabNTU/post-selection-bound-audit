"""Destination API. Expects verified external bindings and a bounded input stream.
No credentials, issued grants, probes, remote or model operations."""
from pathlib import Path
import split as s
import receive as rx
from receive import require as ok

def project_in(root,stream,*,pin,cap,link,manifest,manifest_pin,history,reconstruct):
    """reconstruct(root,index) must use local common + lock_controls and return refs."""
    local=[]
    def verify():
        sha=pin['cache_sha256']
        index=history.load_cache_index(root/'cache',sha)
        common,pre=reconstruct(root,index)
        for name,bound in [('common_windows',common),('inputs',pre)]:
            ok(bound==rx.ref(root/(name+'.json')),'nonlocal reference')
        local.append(s.projection142(index,sha,pin,common,pre))
        return s.cache_members(index,sha)
    ack=rx.accept(root,stream,'project',manifest,manifest_pin,cap,*link,verify)
    rx.accepted(root,'project',ack)
    return local[0],ack

def seed_in(root,stream,*,stage,inventory,authority_digest,done,prior_links,done_prefix,
            phase_rows,cache,project,project_pin,pins,remote,manifest,manifest_pin,
            expected_link,cap,device_id,expected_model,recheck):
    """Call only with receipt hashes verified by the custodian and original context.
    recheck(local_result) is mandatory before acknowledgement. Preserve remote bytes."""
    ok(stage in s.PHASES[3:6] and remote['seed']==int(stage[1:]),'seed stage')
    seed=int(stage[1:])
    s.stage_link(stage,142,inventory,phase_rows,done_prefix)
    ok(s.project_pin(project,cache)==project_pin,'wrong local project')
    ok(remote['model']==expected_model,'wrong model')
    ok(project['cache_sha256']==rx.ref(root/'cache'/'INDEX.json')['sha256'],'cache anchor')
    ok(project['common']==rx.ref(root/'common_windows.json') and
       project['preflight']==rx.ref(root/'inputs.json'),'original project refs')
    link=s.handoff_link(authority_digest,inventory,stage,done,project_pin,manifest,prior_links)
    local=[]
    def verify():
        derived=rx.ledger_map(root,seed,cache,project['cache_sha256'],pins)
        result=s.local_seed(seed,project,pins,remote,device_id,rx.seed_refs(root,seed))
        ok(recheck(result) is True,'recheck refused')
        local.append(result)
        return derived
    ack=rx.accept(root,stream,stage,manifest,manifest_pin,cap,link,expected_link,verify)
    rx.accepted(root,stage,ack)
    return local[0],ack
