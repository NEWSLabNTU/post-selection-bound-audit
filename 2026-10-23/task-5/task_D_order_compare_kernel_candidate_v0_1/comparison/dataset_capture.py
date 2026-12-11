"""Prepared native DATASET boundary, not yet a model.forward input endpoint.

Scientific loop ported from CL50 compare_worker.py lines120-166. No SDK imports
occur on import of this file. Public real_comparison_entry remains blocked.
"""
import hashlib
import json
from pathlib import Path
import time


def sha(path):
    h=hashlib.sha256()
    with Path(path).open('rb') as f:
        for block in iter(lambda:f.read(1024**2),b''):h.update(block)
    return h.hexdigest()


def capture_dataset_boundary(pkg,events,worker_monotonic_origin):
    # Read-only byte bindings precede all scientific imports. Old plan is source
    # metadata only: its C guard/ledger/font policies are NOT executed here.
    if sha(pkg/'plan.json')!='c9247777267e35152667be13237d31ed1959e697e28197e18902ce22150c5cfe':
        raise RuntimeError('original CL50 source plan SHA mismatch')
    source_plan=json.loads((pkg/'plan.json').read_text())
    for item in source_plan['external_sources']:
        if sha(item['path'])!=item['sha256']:raise RuntimeError('native source SHA mismatch '+item['path'])
    if sha(pkg/'pairs.json')!=source_plan['source_pairs_sha256']:raise RuntimeError('pair list SHA mismatch')
    for model,expected in source_plan['read_configs'].items():
        if sha(pkg/(model+'_read_config.json'))!=expected:raise RuntimeError('read config SHA mismatch')
    import sys
    sys.path.insert(0,source_plan['unitraj_root'])
    import torch
    torch.set_num_threads(1);torch.set_num_interop_threads(1)
    from exact_inputs import compare,selftest
    from native_memory import compatibility,SceneView
    import numpy as np
    # These are actual existing native selfchecks, not run in local stdlib tests.
    checks={'exact_comparator':selftest(),'native_hdf5':compatibility()}
    pairs=json.loads((pkg/'pairs.json').read_text());counts={m:0 for m in ('autobot','wayformer')}
    summary=[];bufferpeak=0;pairedpeak=0;different=False
    for pair in pairs:
        if time.monotonic()-worker_monotonic_origin>3600:raise RuntimeError('internal deadline reached between scenes')
        for side in ('old','new'):
            if sha(pair[side]['path'])!=pair[side]['sha256']:raise RuntimeError('source scene SHA changed')
        scene_diff=False
        for model in ('autobot','wayformer'):
            config=json.loads((pkg/(model+'_read_config.json')).read_text())
            if config['load_data_workers']!=1 or config['remove_outliers']:raise RuntimeError('frozen read config mismatch')
            views=[];t0=time.monotonic();batch_seconds=0
            try:
                for side in ('old','new'):
                    view=SceneView(model,config,pair[side]['path'],pair['scenario_id']);views.append(view)
                    if set(view.index)!=set(pair['targets']) or len(view.index)!=len(pair['targets']):
                        raise RuntimeError('A target identity closure failure')
                left,right=views;bufferpeak=max(bufferpeak,left.buffer.peak,right.buffer.peak)
                pairedpeak=max(pairedpeak,left.buffer.peak+right.buffer.peak)
                if pairedpeak>1024**3:raise MemoryError('paired HDF5 ceiling')
                row={'kind':'scene','identity':pair['identity'],'scenario_id':pair['scenario_id'],'model':model,
                     'expected_targets':len(pair['targets']),'native_target_order':[v.native_order for v in views],
                     'filter_calls':[v.filter_calls for v in views],'warnings':[v.warnings for v in views],
                     'memory_h5_bytes':[v.buffer.peak for v in views],'preprocess_seconds':[v.seconds for v in views]}
                events.write(json.dumps(row)+'\n');events.flush()
                # Fixed A identity batches of one; never sort or align tensor slots.
                for tid in pair['targets']:
                    bt=time.monotonic();lr,lb=left.get(tid);rr,rb=right.get(tid)
                    dr=compare(lr,rr);db=compare(lb,rb);batch_seconds+=time.monotonic()-bt
                    diff=bool(dr or db);scene_diff|=diff;counts[model]+=1
                    events.write(json.dumps({'kind':'target','model':model,'identity':pair['identity']+[tid],
                        'scenario_id':pair['scenario_id'],'batch_size':1,'old_batch_position':0,'new_batch_position':0,
                        'old_native_target_index':left.index[tid],'new_native_target_index':right.index[tid],
                        'hdf5_keys':[left.key_orders[tid],right.key_orders[tid]],'getitem_differences':dr,
                        'collate_differences':db,'equal':not diff},
                        default=lambda x:int(x) if isinstance(x,np.integer) else str(x))+'\n')
                events.flush();summary.append({'model':model,'identity':pair['identity'],'targets':len(pair['targets']),
                    'preprocess_seconds':[v.seconds for v in views],
                    'getitem_collate_compare_seconds':batch_seconds,'total_seconds':time.monotonic()-t0})
            finally:
                for view in views:view.close()
        if scene_diff:
            different=True;break  # Finish BOTH configurations of this scene, then branch3.
    if not different and (counts!={'autobot':1463,'wayformer':1463} or len(summary)!=302):
        raise RuntimeError('full expected sample count not reached')
    return {'status':'DIFFERENCES_BRANCH_3' if different else 'DATASET_BOUNDARY_EQUAL_ONLY',
        'checks':checks,'target_pairs':counts,'scene_pairs_completed':len(summary)//2,
        'h5_buffer_peak_per_side':bufferpeak,'h5_buffer_peak_paired':pairedpeak,'timing':summary,
        'model_forward_endpoint_verified':False,'acceptance_released':False,
        'scope':'native __getitem__/collate only; downstream transfer/precision contract unresolved'}
