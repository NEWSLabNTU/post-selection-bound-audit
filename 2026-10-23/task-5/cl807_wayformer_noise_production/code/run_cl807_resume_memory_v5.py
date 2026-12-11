"""New execution lineage over the unchanged r4 prediction identity and resume consumers."""
import argparse
from datetime import datetime
from hashlib import sha256
import json,os,runpy,sys
from pathlib import Path

def verified(path,want):
    raw=Path(path).read_bytes()
    if sha256(raw).hexdigest()!=want:raise ValueError('continuation binding differs: '+str(path))
    return raw

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('continuation',type=Path);parser.add_argument('continuation_sha')
    parser.add_argument('op',choices=('share','manifest'));parser.add_argument('share',nargs='*')
    args=parser.parse_args();cfg=json.loads(verified(args.continuation,args.continuation_sha))
    own=sha256(Path(__file__).read_bytes()).hexdigest()
    if (cfg['schema'],cfg['seed'],cfg['wrapper_sha256'],cfg['status'])!=('cl807-continuation-v5',20261006,own,'owner_authorized'):
        raise ValueError('continuation execution identity differs')
    oldrelease=Path(cfg['prediction_release']);raw=verified(oldrelease,cfg['prediction_release_sha256']);doc=json.loads(raw)
    target=Path(doc['destination'])
    if (target/'PRODUCTION_RELEASE.json').read_bytes()!=raw:raise ValueError('original production identity differs')
    verified(target/'records/MTR_BASELINE.json',cfg['fixed_baseline_sha256'])
    entry=Path(cfg['prediction_entry']);verified(entry,cfg['prediction_entry_sha256'])
    policy=Path(__file__).with_name('cl807_mig_memory_admission_v5.py');verified(policy,cfg['admission_sha256'])
    if cfg['minimum_free_bytes']<=0:raise ValueError('missing measured memory budget')
    if args.op=='share':
        if len(args.share)!=3:raise ValueError('share arguments differ')
        ident=[args.share[0],int(args.share[1]),args.share[2]]
        if ident not in cfg['remaining_shares']:raise ValueError('completed or out-of-scope share requested')
        phase=ident[0]+'_a'+str(ident[1])+'_'+ident[2]
    else:
        if args.share:raise ValueError('manifest arguments differ')
        phase='manifest'
    attempt=Path(cfg['attempt_directory'])
    if attempt.parent!=Path('/tmp3/thsxw_wf/cl807/s06_resume_memory_v5'):raise ValueError('attempt path outside continuation staging')
    operation=attempt/phase;operation.mkdir()
    source=Path('/tmp3/thsxw_wf/cl807/r4_scopefix_a03')
    manifest=verified(source/'BUNDLE_SHA256.txt',doc['source_manifest_sha256'])
    for row in manifest.decode().splitlines():
        want,name=row.split('  ',1);verified(source/'bundle'/name,want)
    sys.path[:0]=[str(entry.parent),str(source/'bundle/cl807_wayformer_noise_production/code'),
        str(source/'bundle/cl471_wayformer_training/cl787_stage_a'),str(source/'bundle/cl788_wayformer_ledger_stage_b/code')]
    import gpu_rehearsal_r4 as gpu
    # Explicit new admission code; the archived source and the old data header are unchanged.
    import cl807_mig_memory_admission_v5 as admission
    admission.install(gpu,cfg['minimum_free_bytes'],operation/'MIG_MEMORY_ADMISSION.json',args.continuation_sha)
    lineage=dict(schema='cl807-execution-lineage-v5',at=datetime.now().astimezone().isoformat(timespec='milliseconds'),pid=os.getpid(),
        operation=args.op,phase=phase,execution_version='memory-admission-v5',wrapper_sha256=own,
        admission_sha256=cfg['admission_sha256'],continuation_sha256=args.continuation_sha,
        prediction_entry_sha256=cfg['prediction_entry_sha256'],prediction_release_sha256=cfg['prediction_release_sha256'],
        fixed_baseline_sha256=cfg['fixed_baseline_sha256'],destination=str(target),
        data_header_identity='original_r4_prediction_identity; execution_override_explicitly_bound_here')
    with (operation/'EXECUTION_STARTED.json').open('xb') as f:f.write((json.dumps(lineage,sort_keys=True,indent=2)+'\n').encode())
    print('CL807_CONTINUATION_ENTRY',json.dumps(lineage,sort_keys=True),flush=True)
    sys.argv=[str(entry),str(oldrelease),cfg['prediction_release_sha256'],args.op,*args.share]
    runpy.run_path(str(entry),run_name='__main__')
    with (operation/'EXECUTION_COMPLETED.json').open('xb') as f:
        f.write((json.dumps(dict(**lineage,completed_at=datetime.now().astimezone().isoformat(timespec='milliseconds')),sort_keys=True)+'\n').encode())

if __name__=='__main__':main()
