"""Final candidate verification + local byte-copy test. No remote operations."""
import ast,json,sqlite3,sys,time
from pathlib import Path
from frozen_bindings import sha,copy_frozen,closure
from budget_inventory import collect,policy_gaps,InventoryRejected
H=Path(__file__).resolve().parent;root=H/'tests_final'
def load(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def write(p,d):
    with Path(p).open('x',encoding='utf-8') as f:json.dump(d,f,indent=2)
def bind(p):return {'path':str(p),'sha256':sha(p)}
def main():
    root.mkdir();started=time.time_ns()
    source=H/'tests_run/original.sqlite3';target=root/'copy.sqlite3'
    # A source's sidecars are never removed or connected. Synthetic sidecar
    # contents intentionally are NOT a usable SQLite WAL: raw main-copy only.
    src=root/'source.sqlite3'
    with src.open('xb') as f:f.write(source.read_bytes())
    for suffix in ('-wal','-shm'):
        with Path(str(src)+suffix).open('xb') as f:f.write(b'SYNTHETIC_UNTOUCHED_SIDECAR')
    original=bind(src);target_binding={'path':str(target),'sha256':sha(src)}
    receipt=root/'backup.json';success=root/'success.json'
    write(receipt,{'binding':original,'integrity_check':'ok','method':'sqlite3 backup from ?mode=ro production source; verification opened mode=ro&immutable=1; no sidecars'})
    write(success,{'pass':True,'scope':'SYNTHETIC_TEST_ONLY'})
    policy={'original':original,'target':target_binding,'backup_receipt':bind(receipt),'successful_receipt':bind(success)}
    before={p.name:sha(p) for p in (src,Path(str(src)+'-wal'),Path(str(src)+'-shm'))}
    result=copy_frozen(policy)
    after={p.name:sha(p) for p in (src,Path(str(src)+'-wal'),Path(str(src)+'-shm'))}
    assert before==after and sha(target)==sha(src)
    assert not any(Path(str(target)+s).exists() for s in ('-wal','-shm','-journal'))
    sys.path.insert(0,str(H/'package/C'))
    from published_revalidation import original_commit
    origin=load(H/'tests_run/actual_unchanged_C_original_commit_twice.json')['result']['source']
    e={'path':str(target),'kind':'SNAPSHOT','evidence':[bind(receipt)],'reason':'synthetic standalone copy',
      'frozen_binding':{'main_sha256':sha(target),'evidence':[bind(receipt)]}}
    old_names=sorted(p.name for p in root.iterdir())
    collect([e],[str(target)]);original_commit(result,origin);original_commit(result,origin)
    assert old_names==sorted(p.name for p in root.iterdir()) and sha(target)==result['sha256']
    files=load(H/'package/FILES.json')
    actual={p.relative_to(H/'package').as_posix():sha(p) for p in (H/'package').rglob('*') if p.is_file() and p.name!='FILES.json'}
    assert files==actual
    request=load(H/'package/inputs/c_request.json');snap=load(H/'package/inputs/SNAPSHOT_POLICY.json')['target']
    prefix=snap['path'].rsplit('/',1)[0]+'/package/'
    def resolve(p):
        assert p.startswith(prefix);return H/'package'/p[len(prefix):]
    edges=closure(request,resolve,snap)
    inventory=load(H/'package/inputs/BUDGET_INVENTORY_EFFECTIVE.json');gaps=policy_gaps(inventory['entries'])
    calls=[]
    def forbidden_reader(p):calls.append(p);raise AssertionError('must reject unresolved policies before reading')
    try:collect(inventory['entries'],[e['path'] for e in inventory['entries']],reader=forbidden_reader)
    except InventoryRejected as exc:rejection=str(exc)
    else:raise AssertionError('unresolved real bindings were accepted')
    assert len(gaps)==37 and not calls
    dep=(H/'deploy_once.py').read_text(encoding='utf-8');remote=(H/'package/remote_run.py').read_text(encoding='utf-8')
    assert 'BUDGET_INVENTORY_EFFECTIVE.json' in dep and 'BUDGET_INVENTORY_EFFECTIVE.json' in remote
    for p in [*H.glob('*.py'),*H.joinpath('package').glob('*.py')]:ast.parse(p.read_text(encoding='utf-8'))
    out={'status':'PASS_LOCAL_FINAL_BINDING_AND_SYNTHETIC_COPY_ONLY','start_ns':started,'finish_ns':time.time_ns(),
      'source_sidecars_before':before,'source_sidecars_after':after,'copied_binding':result,
      'actual_C_original_commit_calls':2,'C_original_commit_module_sha256':sha(H/'package/C/published_revalidation.py'),
      'package_files_verified':len(files),'package_manifest_sha256':sha(H/'package/FILES.json'),'closure':edges,
      'real_inventory_missing_count':len(gaps),'real_inventory_pre_read_rejection':rejection,'SQLite_reader_calls_on_unresolved_inventory':calls,
      'deployment_source_sha256':sha(H/'deploy_once.py'),'controller_source_sha256':sha(H/'package/remote_run.py'),
      'server_connections':0,'production_authorized':False}
    write(root/'RESULT.json',out);print(json.dumps({k:out[k] for k in ('status','package_files_verified','package_manifest_sha256','real_inventory_missing_count')}))
    return 0
if __name__=='__main__':raise SystemExit(main())
