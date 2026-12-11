"""Finite CL51b relocation checks; does not revalidate history or grant production."""
import hashlib,json,shutil
from pathlib import Path

class BindingRejected(RuntimeError): pass

def sha(p):
    h=hashlib.sha256()
    with Path(p).open('rb') as f:
        for b in iter(lambda:f.read(1048576),b''): h.update(b)
    return h.hexdigest()

def verify(binding, resolver=lambda p:Path(p)):
    p=resolver(binding['path'])
    if not p.is_file() or p.is_symlink() or sha(p)!=binding['sha256']:
        raise BindingRejected('content binding mismatch: '+str(p))
    return p

def snapshot_proof(policy, resolver=lambda p:Path(p)):
    receipt=json.loads(verify(policy['backup_receipt'],resolver).read_text(encoding='utf-8'))
    success=json.loads(verify(policy['successful_receipt'],resolver).read_text(encoding='utf-8'))
    if receipt['binding']!=policy['original'] or receipt.get('integrity_check')!='ok':
        raise BindingRejected('backup binding/integrity evidence mismatch')
    # Exact captured text, not inferred from the current sidecar state.
    if receipt.get('method')!='sqlite3 backup from ?mode=ro production source; verification opened mode=ro&immutable=1; no sidecars':
        raise BindingRejected('standalone backup evidence not established')
    if policy['target']['sha256']!=policy['original']['sha256']:
        raise BindingRejected('copy must preserve exact original main-file SHA')
    if success.get('pass') is not True:
        raise BindingRejected('captured index-only success evidence missing')
    return {'backup_receipt':receipt,'successful_receipt':success}

def copy_frozen(policy):
    snapshot_proof(policy)
    src=verify(policy['original']);dst=Path(policy['target']['path'])
    if dst.exists() or dst.is_symlink() or any(Path(str(dst)+s).exists() for s in ('-wal','-shm','-journal')):
        raise BindingRejected('fresh snapshot target required')
    # Do not open SQLite or touch original sidecars. Source main is bound before/after.
    with src.open('rb') as f,dst.open('xb') as out: shutil.copyfileobj(f,out)
    verify(policy['original']);verify(policy['target'])
    return policy['target']

def closure(request, resolver=lambda p:Path(p), expected_snapshot=None):
    return closure_documents(request, lambda b:json.loads(verify(b,resolver).read_text(encoding='utf-8')), expected_snapshot)

def closure_documents(request, load_bound, expected_snapshot=None):
    snapshot=request['source']['ledger_snapshot']
    if expected_snapshot is not None and snapshot!=expected_snapshot:
        raise BindingRejected('outer snapshot binding changed')
    plan=load_bound(request['plan'])
    registry_binding=request['source']['revalidation_registry']
    if plan['historical_revalidation_registry']!=registry_binding:
        raise BindingRejected('plan/outer registry binding mismatch')
    if request['admission']['plan_sha256']!=request['plan']['sha256']:
        raise BindingRejected('admission plan mismatch')
    registry=load_bound(registry_binding)
    if registry.get('scope')!='ISOLATION' or registry.get('production_authorized') is not False or registry.get('approved') is not True:
        raise BindingRejected('isolation-only registry required')
    if [e['batch_ordinal'] for e in registry['entries']]!=list(range(2,7)):
        raise BindingRejected('exact ordered registry 2--6 required')
    edges=[]
    for entry in registry['entries']:
        record=load_bound(entry['record'])
        req=load_bound(record['request'])
        if req['ledger_snapshot']!=snapshot:
            raise BindingRejected('stale/mismatched inner snapshot: '+str(entry['batch_ordinal']))
        if req['batch_ordinal']!=entry['batch_ordinal'] or req['source']!=entry['source']:
            raise BindingRejected('registry identity/source mismatch')
        edges.append({'batch':entry['batch_ordinal'],'record':entry['record'],'request':record['request'],'snapshot':req['ledger_snapshot']})
    return {'outer':snapshot,'registry':registry_binding,'plan':request['plan'],'edges':edges}
