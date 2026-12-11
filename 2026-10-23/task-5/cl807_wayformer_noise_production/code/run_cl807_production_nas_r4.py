"""CL807 seed-06 production candidate. Preparation only until a separate release."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys
from types import SimpleNamespace

SOURCE = Path('/tmp3/thsxw_wf/cl807/r4_scopefix_a03')
WAVE_SHA = '46b3ad57e28ae9006cc328195465a5c5ebeda946e75d6938bf5c65d23afa3f7c'
MANIFEST_SHA = 'cf19c196b68c41521d037c19abaa5f71982ff756860e10215fe757761ec1c8bf'
def validate_release(doc, executable_sha, execute=False):
    if doc['schema']!='cl807-production-release-v1' or doc['seed']!=20261006 or doc['scope']!='production':
        raise ValueError('unsupported production identity')
    if doc['entry_sha256']!=executable_sha or doc['source_wave_sha256']!=WAVE_SHA or doc['source_manifest_sha256']!=MANIFEST_SHA:
        raise ValueError('entry or completed source binding differs')
    if doc.get('mtr_excess_action')!='record_only':raise ValueError('06 MTR record-only ruling is not bound')
    target=Path(doc['destination'])
    if target.parent!=SOURCE.parent or target==SOURCE or target.name!=doc['run_name']:
        raise ValueError('production destination differs')
    expected=[(m,a,v) for m,n in (('N1',4),('N1b',4),('N2',2)) for a in range(n) for v in ('R','S')]
    if doc['shares']!=[list(r) for r in expected]:
        raise ValueError('production shares differ')
    if execute and (doc['status']!='approved' or not doc.get('approval_record') or not doc.get('approval_record_sha256')):
        raise ValueError('separate production approval is required')
    return target

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('release',type=Path)
    p.add_argument('release_sha')
    p.add_argument('op',choices=('template-check','plan','parent','share','manifest'),default='template-check',nargs='?')
    p.add_argument('share',nargs='*')
    args=p.parse_args()
    raw=args.release.read_bytes()
    if sha256(raw).hexdigest()!=args.release_sha:raise ValueError('release SHA differs')
    doc=json.loads(raw)
    executable_sha=sha256(Path(__file__).read_bytes()).hexdigest()
    execute=args.op in ('parent','share','manifest')
    target=validate_release(doc,executable_sha,execute)
    if args.op=='template-check':
        print('CL807_PRODUCTION_TEMPLATE_OK',json.dumps(dict(status=doc['status'],shares=len(doc['shares']),execution=False)))
        return
    control_path=Path(__file__).with_name('cl807_mtr_record_r4.py')
    control_spec=doc['training_control']
    if sha256(control_path.read_bytes()).hexdigest()!=control_spec['module_sha256']:raise ValueError('training control module SHA differs')
    import cl807_mtr_record_r4 as control
    protected=control.load_control(control_spec)
    parent_baseline=control.capture(protected) if args.op=='parent' else None
    nas_spec=doc['nas_input']
    nas_path=Path(__file__).with_name('cl807_nas_input_r1.py')
    if sha256(nas_path.read_bytes()).hexdigest()!=nas_spec['module_sha256']:raise ValueError('NAS input module SHA differs')
    import cl807_nas_input_r1 as nas
    nas_binding,nas_receipt=nas.load_binding(nas_spec)
    # Import the already-verified numerical bundle only on the target host.
    manifest=SOURCE/'BUNDLE_SHA256.txt'
    if sha256(manifest.read_bytes()).hexdigest()!=MANIFEST_SHA:raise ValueError('source manifest changed')
    for row in manifest.read_text().splitlines():
        want,name=row.split('  ',1)
        if sha256((SOURCE/'bundle'/name).read_bytes()).hexdigest()!=want:raise ValueError('source member changed')
    code=SOURCE/'bundle/cl807_wayformer_noise_production/code'
    sys.path[:0]=[str(code),str(SOURCE/'bundle/cl471_wayformer_training/cl787_stage_a'),str(SOURCE/'bundle/cl788_wayformer_ledger_stage_b/code')]
    import run_cl807_r2 as base
    from cl807_artifacts import Share, disk_guard, prediction_manifest, require_remote_root, share_identity
    from cl807_forward import Draws, Prepared
    from wfledger.storage import canonical, file_sha, json_new, json_read
    from cl807_gates import need
    import time
    event,share_plan,admit,name_share=base.event,base.share_plan,base.admit,base.name_share

    class Production(base.Run):
        def __init__(self,args):
            nas.initialize(self,args,base,nas_binding,nas_receipt)

        def window(self,wid):
            return nas.window(self,wid,base)

        def gpu_context(self,purpose):
            return control.gpu_context(self,purpose)

        def share_worker(self, ident):
            declared = share_plan('production')
            need(ident in declared, 'worker input is not inside production release')
            # Independent child rechecks the same bound gate bytes, not only the parent arguments.
            admit(self.positive_receipts('rehearsal'), self.binding, self.rehearsal_sha, 'rehearsal', share_plan('rehearsal'))
            admit(self.positive_receipts('production'), self.binding, self.all_sha, 'production', share_plan('production'))
            phase = name_share(ident)
            method, a, version = ident
            dest = self.root / 'data_production' / phase
            header = share_identity(self.binding, method, a, version, scope='production', windows_sha=self.all_sha)
            header = {**header, **self.control_identity}
            share = Share(dest, header)
            windows, rows, resumed = [], 0, 0
            started = time.monotonic()
            with self.gpu_context(phase) as (adapter, measured):
                forward = measured(adapter)
                for wid in self.wids:
                    disk_guard(self.root)
                    result, was_saved = share.produce(Prepared(Draws(self.window(wid), method, a, self.wids[wid])), forward)
                    if result is not None:
                        windows.append(wid)
                        rows += len(result['meta']['keys'])
                        resumed += int(was_saved)
            files = share.finish(windows)
            elapsed = time.monotonic() - started
            event('CL807_SHARE', dict(share=phase, windows=len(windows), rows=rows, resumed_windows=resumed,
                  bytes=sum((dest/f).stat().st_size for f in files), seconds=elapsed, actions_per_second=rows/elapsed))
    run=Production(SimpleNamespace(work=SOURCE,wave_sha=WAVE_SHA))
    run.control_identity=dict(production_entry_sha256=executable_sha,production_release_sha256=args.release_sha)
    run.root=target
    run.training_control=protected
    run.control_identity.update(production_control_sha256=control_spec['module_sha256'],
        protected_training_binding_sha256=control_spec['binding_sha256'])
    run.control_identity.update(nas_input_binding_sha256=nas_spec['binding_sha256'],
        nas_input_module_sha256=nas_spec['module_sha256'],history_cache_path=str(run.cache_path))
    # Gate receipts remain in the immutable completed source; new GPU receipts go to target/records.
    admit(run.positive_receipts('rehearsal'),run.binding,run.rehearsal_sha,'rehearsal',share_plan('rehearsal'))
    admit(run.positive_receipts('production'),run.binding,run.all_sha,'production',share_plan('production'))
    if args.op=='plan':
        event('CL807_PRODUCTION_PLAN',dict(seed=20261006,windows=len(run.wids),shares=doc['shares'],destination=str(target),execution=False,protected_training_admission='NOT_RETRIED',history_cache_path=str(run.cache_path),index_path=str(run.cache_path/'INDEX.json'),index_sha256=run.cache_sha,nas_reads=nas.plan_reads(run)))
        return
    approval=Path(doc['approval_record'])
    need(SOURCE.parent in approval.resolve().parents,'approval record outside task root')
    need(file_sha(approval)==doc['approval_record_sha256'],'approval record bytes differ')
    need(target.resolve()==target and target.parent.stat().st_dev==Path('/tmp3').stat().st_dev,'production volume differs')
    disk_guard(target.parent)
    event('CL807_PRODUCTION_ENTRY',dict(operation=args.op,pid=os.getpid(),entry_sha256=executable_sha,
        release_sha256=args.release_sha,training_control_sha256=control_spec['module_sha256'],
        protected_training_binding_sha256=control_spec['binding_sha256'],mtr_excess_action=doc['mtr_excess_action'],
        history_cache_path=str(run.cache_path),destination=str(target),seed=20261006))
    if args.op=='parent':
        if not target.exists():target.mkdir()
        else:need((target/'PRODUCTION_RELEASE.json').is_file(),'existing destination lacks production identity')
        require_remote_root(target)
        for name in ('records','tmp','cache','data_production'):(target/name).mkdir(exist_ok=True)
        identity=target/'PRODUCTION_RELEASE.json'
        if identity.exists():need(identity.read_bytes()==raw,'resume release bytes differ')
        else:
            with identity.open('xb') as f:f.write(raw)
        baseline_path=target/'records/MTR_BASELINE.json'
        if baseline_path.exists():
            fixed=json_read(baseline_path)
            control.validate_sample(protected,fixed)
        else:json_new(baseline_path,parent_baseline)
        command=[sys.executable,'-B',str(Path(__file__).resolve()),str(args.release.resolve()),args.release_sha]
        for row in doc['shares']:subprocess.run(command+['share',*map(str,row)],check=True)
        subprocess.run(command+['manifest'],check=True)
    else:
        require_remote_root(target)
        need((target/'PRODUCTION_RELEASE.json').read_bytes()==raw,'parent release identity missing or different')
        os.environ.update(TMPDIR=str(target/'tmp'),TEMP=str(target/'tmp'),TMP=str(target/'tmp'),
            XDG_CACHE_HOME=str(target/'cache'),TORCH_HOME=str(target/'cache/torch'),
            MPLCONFIGDIR=str(target/'cache/matplotlib'),CUDA_CACHE_PATH=str(target/'cache/cuda'))
        if args.op=='share':
            need(len(args.share)==3,'share CLI differs')
            run.share_worker((args.share[0],int(args.share[1]),args.share[2]))
        else:
            planned=[]
            for method,a,version in share_plan('production'):
                header={**share_identity(run.binding,method,a,version,scope='production',windows_sha=run.all_sha),**run.control_identity}
                dest=target/'data_production'/name_share((method,a,version))
                need((dest/'INDEX.json').is_file(),'share is not committed')
                obj=Share(dest,header)
                keys=[wid for wid in run.wids if method=='N2' or run.meta[wid]['candidate_ids']]
                planned.append((obj,keys))
            result=prediction_manifest(target/'data_production',planned)
            path=target/'records/PRODUCTION_PREDICTION_MANIFEST.json'
            disk_guard(path.parent,len(canonical(result))+1)
            if path.exists():need(json_read(path)==result,'existing manifest differs')
            else:json_new(path,result)
            event('CL807_PRODUCTION_MANIFEST',dict(files=len(result),sha256=file_sha(path)))

if __name__=='__main__':main()
