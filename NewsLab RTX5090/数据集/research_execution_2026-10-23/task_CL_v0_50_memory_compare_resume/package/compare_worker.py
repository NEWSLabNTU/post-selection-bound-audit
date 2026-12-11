"""Finite CPU-only worker. Existing C runtime lifecycle, no production RPC."""
import contextlib, hashlib, json, os, resource, sys, time, traceback
from pathlib import Path
PKG=Path(__file__).resolve().parent
sys.path.insert(0,str(PKG/'C'))
import child_policy  # captures the real fork_exec before C's boundary replaces it.
from ledger_client import LedgerClient
from runtime_contract import RuntimeGuard,install_no_detach_boundary,proc_identity,tree_snapshot
from native_h5_ledger_adapter import tree_allocated_bytes

def sha(p):
    h=hashlib.sha256()
    with Path(p).open('rb') as f:
        for b in iter(lambda:f.read(1024**2),b''):h.update(b)
    return h.hexdigest()

def main():
    req=json.loads(sys.stdin.buffer.readline());start=time.time_ns()
    who=proc_identity(os.getpid());assert who==req['worker']
    plan=json.loads((PKG/'plan.json').read_text());assert sha(PKG/'plan.json')==req['plan_sha256']
    for name,h in json.loads((PKG/'FILES.json').read_text()).items():assert sha(PKG/name)==h,name
    for src in plan['external_sources']:assert sha(src['path'])==src['sha256'],src['path']
    # Bounded virtual address space, not a claim of peak resident memory.
    resource.setrlimit(resource.RLIMIT_AS,(16*1024**3,16*1024**3))
    # All persistent worker files have an 8 MiB per-file unit. HDF5 fileobj has no fd.
    resource.setrlimit(resource.RLIMIT_FSIZE,(8*1024**2,8*1024**2))
    client=LedgerClient(req['endpoint']);pub=req['publish'];run=req['runtime']
    root=Path(pub['output_root']);runtime=Path(run['output_root'])
    assert not root.exists() and not runtime.exists()
    client.authorize_write(token=pub['token'],actual_written_bytes=0,next_write_bytes=pub['reserved_bytes'])
    client.authorize_write(token=run['token'],actual_written_bytes=0,next_write_bytes=run['reserved_bytes'])
    root.mkdir();runtime.mkdir()
    guard=RuntimeGuard(client,run,runtime,root)
    names={'checks.json','events.jsonl','native.log','result.json'}
    limits=plan['per_phase']
    def shape_check():
        files=[p for p in runtime.rglob('*') if p.is_file()]
        dirs=[runtime]+[p for p in runtime.rglob('*') if p.is_dir()]
        if len(files)>8 or len(dirs)>17 or sum(p.stat().st_size for p in files)>64*1024**2:
            raise RuntimeError('runtime file/count/aggregate cap')
        if any(p.stat().st_size>8*1024**2 for p in files):raise RuntimeError('runtime per-file cap')
        if tree_allocated_bytes(runtime)>run['reserved_bytes']:raise RuntimeError('runtime allocated cap')
        if any(p.name not in names or not p.is_file() for p in root.iterdir()):raise RuntimeError('publication shape cap')
        if tree_allocated_bytes(root)>pub['reserved_bytes']:raise RuntimeError('publication allocated cap')
    def unit_guard(event,args):
        if event=='open' and not isinstance(args[0],int):
            path=Path(os.fsdecode(args[0])).absolute();mode=args[1];flags=args[2]
            writing=(isinstance(mode,str) and any(c in mode for c in 'wax+')) or (isinstance(flags,int) and flags&(os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC))
            if writing and path!=Path(os.devnull):
                if root==path.parent:
                    if path.name not in names:raise RuntimeError('unplanned publication file')
                elif runtime==path or runtime in path.parents:
                    if not path.exists() and len([p for p in runtime.rglob('*') if p.is_file()])>=8:
                        raise RuntimeError('runtime new-file unit limit')
                else:raise RuntimeError('unplanned write path')
        if event=='os.mkdir':
            p=Path(os.fsdecode(args[0])).absolute()
            if not p.exists() and (runtime==p or runtime in p.parents) and len([runtime]+[x for x in runtime.rglob('*') if x.is_dir()])>=17:
                raise RuntimeError('runtime directory unit limit')
    sys.addaudithook(guard.audit);sys.addaudithook(unit_guard)
    boundary=child_policy.install_comparison_boundary(plan['font_policy'],plan['platform_policy'],guard)
    for key,name in [('TMPDIR','tmp'),('TMP','tmp'),('TEMP','tmp'),('MPLCONFIGDIR','mpl'),('XDG_CACHE_HOME','cache'),('NUMBA_CACHE_DIR','numba')]:
        path=runtime/name;path.mkdir(exist_ok=True);os.environ[key]=str(path)
    os.chdir(runtime)
    sys.path.insert(0,plan['unitraj_root'])
    result={'phase':req['phase'],'worker':who,'started_ns':start,'plan_sha256':req['plan_sha256'],
            'map_sdk_calls':'NOT_ENTERED: materialized SceneDescription input; no NuPlan or GPKG loader',
            'captures':['native __getitem__ full record','native collate_fn([record]) full result'],
            'batch_size':1,'model_forward_executed':False,'persistent_h5_written':False,'retry':False}
    checks={};exitcode=0;report=None
    native_log=(root/'native.log').open('x',encoding='utf-8')
    events=(root/'events.jsonl').open('x',encoding='utf-8')
    try:
        with contextlib.redirect_stdout(native_log),contextlib.redirect_stderr(native_log):
            if req['phase']=='compatibility':
                # Guard probes: every one must be rejected before any SDK import.
                import subprocess
                runner=guard.sync_font_discovery;probes=[];runner.probing=True
                try:
                    for name,call in [('P1',lambda:subprocess.check_output(['true'])),('P2',lambda:subprocess.Popen(['true'])),
                                      ('P3',lambda:os.system('true')),
                                      ('P4',lambda:subprocess.check_output(['uname','-p'],stderr=subprocess.DEVNULL,text=True))]:
                        try:call();row={'name':name,'raised':None,'passed':False}
                        except RuntimeError as exc:row={'name':name,'raised':'RuntimeError','message':str(exc),'passed':True}
                        except BaseException as exc:row={'name':name,'raised':type(exc).__name__,'message':str(exc),'passed':False}
                        probes.append(row);result['child_policy_probes']=probes
                        if not row['passed']:
                            checks['child_policy_probes']=probes;raise RuntimeError('child policy probe not rejected: '+name)
                finally:
                    runner.probing=False
                checks['child_policy_probes']=probes
            import torch
            torch.set_num_threads(1);torch.set_num_interop_threads(1)
            from exact_inputs import compare,selftest
            from native_memory import compatibility,SceneView,REAL_H5,BoundedBuffer
            checks['exact_comparator']=selftest();checks['native_hdf5']=compatibility()
            import numpy as np
            from unitraj.datasets.base_dataset import BaseDataset
            # Native __getitem__ and collate on a real memory HDF5, not an emulated group.
            buf=BoundedBuffer()
            with REAL_H5(buf,'w',driver='fileobj') as h:
                g=h.create_group('g');g.create_dataset('scenario_id',data=np.bytes_('synthetic'))
                g.create_dataset('center_objects_id',data=np.bytes_('target'))
                g.create_dataset('center_objects_type',data=np.int64(1))
                g.create_dataset('mask',data=np.array([True,False]))
                g.create_dataset('values',data=np.array([1.,-0.,np.nan],dtype='<f4'))
            buf.seek(0)
            with REAL_H5(buf,'r',driver='fileobj') as h:
                ds=BaseDataset.__new__(BaseDataset);ds.file_cache={'memory':h};ds.data_loaded={'g':{'h5_path':'memory'}};ds.data_loaded_keys=['g']
                rec=ds[0];batch=ds.collate_fn([rec])
                assert rec['scenario_id']=='synthetic' and batch['batch_size']==1
                assert batch['input_dict']['values'].shape==(1,3)
                assert not compare(rec,ds[0]) and not compare(batch,ds.collate_fn([ds[0]]))
                changed=dict(batch);changed['batch_size']=2;assert compare(batch,changed)
                checks['native_getitem_collate']={'status':'PASS','keys':list(rec),'collated_keys':list(batch),'synthetic_only':True}
            buf.close()
            with (root/'checks.json').open('x') as f:json.dump(checks,f,indent=2)
            if req['phase']=='compatibility':
                result.update(status='COMPATIBILITY_PASS',real_scene_pairs_compared=0)
            else:
                pairs=json.loads((PKG/'pairs.json').read_text());counts={m:0 for m in ('autobot','wayformer')}
                summary=[];bufferpeak=0;pairedpeak=0;different=False
                for pair in pairs:
                    if time.monotonic()-req['worker_monotonic_origin']>3600:raise RuntimeError('internal deadline reached between scenes')
                    # Fail if trusted source bytes changed since the structure diagnosis.
                    for side in ('old','new'):assert sha(pair[side]['path'])==pair[side]['sha256']
                    scene_diff=False
                    for model in ('autobot','wayformer'):
                        config=json.loads((PKG/(model+'_read_config.json')).read_text())
                        assert config['load_data_workers']==1 and not config['remove_outliers']
                        views=[];t0=time.monotonic();batch_seconds=0
                        try:
                            for side in ('old','new'):
                                view=SceneView(model,config,pair[side]['path'],pair['scenario_id']);views.append(view)
                                if set(view.index)!=set(pair['targets']) or len(view.index)!=len(pair['targets']):raise RuntimeError('A target identity closure failure')
                            left,right=views;bufferpeak=max(bufferpeak,left.buffer.peak,right.buffer.peak)
                            pairedpeak=max(pairedpeak,left.buffer.peak+right.buffer.peak)
                            assert pairedpeak<=1024**3
                            row={'kind':'scene','identity':pair['identity'],'scenario_id':pair['scenario_id'],'model':model,
                                 'expected_targets':len(pair['targets']),'native_target_order':[v.native_order for v in views],
                                 'filter_calls':[v.filter_calls for v in views],'warnings':[v.warnings for v in views],
                                 'memory_h5_bytes':[v.buffer.peak for v in views],'preprocess_seconds':[v.seconds for v in views]}
                            events.write(json.dumps(row)+'\n');events.flush()
                            # Frozen A identity order defines identical batches of one, not tensor-slot alignment.
                            for tid in pair['targets']:
                                bt=time.monotonic();lr,lb=left.get(tid);rr,rb=right.get(tid)
                                dr=compare(lr,rr);db=compare(lb,rb);batch_seconds+=time.monotonic()-bt
                                diff=bool(dr or db);scene_diff|=diff;counts[model]+=1
                                events.write(json.dumps({'kind':'target','model':model,'identity':pair['identity']+[tid],
                                    'scenario_id':pair['scenario_id'],'batch_size':1,'old_batch_position':0,'new_batch_position':0,
                                    'old_native_target_index':left.index[tid],'new_native_target_index':right.index[tid],
                                    'hdf5_keys':[left.key_orders[tid],right.key_orders[tid]],'getitem_differences':dr,
                                    'collate_differences':db,'equal':not diff},default=lambda x:int(x) if isinstance(x,np.integer) else str(x))+'\n')
                            events.flush();summary.append({'model':model,'identity':pair['identity'],'targets':len(pair['targets']),
                                'preprocess_seconds':[v.seconds for v in views],'getitem_collate_compare_seconds':batch_seconds,'total_seconds':time.monotonic()-t0})
                        finally:
                            for view in views:view.close()
                        shape_check()
                    if scene_diff:
                        different=True;break  # complete both configurations for this scene; branch 3, no recovery.
                result.update(status='DIFFERENCES_BRANCH_3' if different else 'EXACT_MATCH_ALL',target_pairs=counts,
                    expected_target_pairs_per_model=1463,expected_scene_pairs=151,scene_pairs_completed=len(summary)//2,
                    h5_buffer_peak_per_side=bufferpeak,h5_buffer_peak_paired=pairedpeak,timing=summary,
                    acceptance_released=False if different else True,
                    scope='151 pairs only if fully reached; native getitem/collate batch=1, no load_data/Pool/model internal/forward')
                if not different:assert counts=={'autobot':1463,'wayformer':1463} and len(summary)==302
    except BaseException as exc:
        exitcode=1;result.update(status='FAILED_STOPPED',error=str(exc),traceback=traceback.format_exc())
    finally:
        native_log.flush();native_log.close();events.flush();events.close()
    result.update(finished_ns=time.time_ns(),peak_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                  process_boundary=boundary,address_space_limit_bytes=16*1024**3)
    with (root/'result.json').open('x') as f:json.dump(result,f,indent=2)
    shape_check()
    # No persistent report modifications after these terminal preparation measurements.
    if exitcode:
        pubheld=client.hold(token=pub['token'],actual_written_bytes=tree_allocated_bytes(root),reason='comparison worker failed; no retry/automatic residual close')
    hold=guard.hold_actual()
    report={'status':'PREPARED_RUNTIME_HELD' if not exitcode else 'FAILED_HELD','worker':who,
            'runtime_hold':hold,'publish_snapshot':tree_snapshot(root),'result':result,'process_boundary':boundary}
    sys.__stdout__.write('D49_RESULT '+json.dumps(report)+'\n');sys.__stdout__.flush()
    return exitcode

if __name__=='__main__':raise SystemExit(main())
