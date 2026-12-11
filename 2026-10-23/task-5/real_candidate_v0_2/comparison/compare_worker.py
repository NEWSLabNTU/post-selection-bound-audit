"""Real pipeline, imported only inside the guarded worker; stdlib until run()."""
import hashlib
import json
import os
from pathlib import Path
import platform
import sys
import time
from linux_kernel import error_record, stage_call

FILE_LIMIT=8*1024**2


def sha(path):
    h=hashlib.sha256()
    with Path(path).open('rb') as f:
        for block in iter(lambda:f.read(1024**2),b''): h.update(block)
    return h.hexdigest()


class Events:
    def __init__(self,path): self.file=open(path,'xb');self.size=0;self.stage='WORKER_ENTERED'
    def emit(self,kind,**fields):
        if kind=='stage': self.stage=fields['name']
        raw=(json.dumps(dict(kind=kind,time_ns=time.time_ns(),**fields),ensure_ascii=True)+'\n').encode()
        if self.size+len(raw)>FILE_LIMIT: raise RuntimeError('events report limit; no truncation')
        self.file.write(raw);self.file.flush();self.size+=len(raw)
    def close(self): self.file.close()


def check_pairs(pairs):
    if len(pairs)!=151: raise RuntimeError('151 scene pairs required')
    seen=set();targets=0
    for pair in pairs:
        identity=tuple(pair['identity'])
        if identity in seen or not pair['targets'] or len(set(pair['targets']))!=len(pair['targets']):
            raise RuntimeError('duplicate/missing frozen identity')
        seen.add(identity);targets+=len(pair['targets'])
    if targets!=1463: raise RuntimeError('1463 targets/model required')


def verdict(counts,scenes,different):
    if different: return 'DIFFERENCES_BRANCH_3'
    if counts!={'autobot':1463,'wayformer':1463} or scenes!=151:
        raise RuntimeError('incomplete scene/target closure; cannot claim match')
    return 'EXACT_MATCH_ALL'


def check_batch_identity(batch, sid, tid):
    inputs=batch['input_dict']
    if batch['batch_size']!=1 or len(inputs['scenario_id'])!=1 or len(inputs['center_objects_id'])!=1:
        raise RuntimeError('native batch identity size mismatch')
    if inputs['scenario_id'][0]!=sid or inputs['center_objects_id'][0]!=tid:
        raise RuntimeError('native batch target identity mismatch')


def load_dependencies(pkg,events):
    plan=json.loads((pkg/'COMPARISON_PLAN.json').read_text(encoding='utf-8'))
    if platform.python_version()!=plan['python_version'] or os.path.realpath(sys.executable)!=plan['python_realpath']:
        raise RuntimeError('deployed Python binding mismatch')
    if not sys.flags.no_site or not sys.flags.isolated: raise RuntimeError('-I -S required')
    for name,digest in plan['inputs'].items():
        if sha(pkg/name)!=digest: raise RuntimeError('scientific input hash mismatch '+name)
    bindings=json.loads((pkg/'CONSUMER_BINDINGS.json').read_text(encoding='utf-8'))
    for row in bindings['files']:
        if sha(row['path'])!=row['sha256']: raise RuntimeError('deployed source changed '+row['path'])
    events.emit('stage',name='SOURCES_VERIFIED_BEFORE_SCIENTIFIC_IMPORT',count=len(bindings['files']))
    # No site.main(), addsitedir(), .pth or sitecustomize execution. All roots fixed in plan.
    sys.path[:0]=[str(pkg)]+plan['sys_path_roots']
    events.emit('stage',name='SCIENCE_IMPORT_BEGIN',sys_path_roots=plan['sys_path_roots'])
    import torch
    import pytorch_lightning as pl
    if torch.__version__!=plan['torch_version'] or pl.__version__!=plan['lightning_version']:
        raise RuntimeError('installed distribution version mismatch')
    torch.set_num_threads(1);torch.set_num_interop_threads(1)
    torch.set_default_dtype(torch.float32)
    from exact_inputs import compare,selftest
    from native_memory import compatibility,SceneView
    from forward_capture import NativeRoute
    from torch.utils.data import DataLoader
    events.emit('stage',name='SCIENCE_IMPORT_COMPLETE')
    return plan,compare,selftest,compatibility,SceneView,NativeRoute,DataLoader


def run(pkg,report_root,execution_binding):
    started=time.monotonic();events=Events(report_root/'events.jsonl')
    counts={'autobot':0,'wayformer':0};completed=0;bufferpeak=0;pairedpeak=0;different=False
    summary=[];result=None
    try:
        events.emit('stage',name='GUARDED_WORKER_ENTERED',execution_binding=execution_binding)
        plan,compare,selftest,compatibility,SceneView,NativeRoute,DataLoader=load_dependencies(pkg,events)
        if sha(pkg/'COMPARISON_PLAN.json')!=execution_binding['comparison_plan_sha256']:
            raise RuntimeError('execution plan binding mismatch')
        events.emit('stage',name='COMPARATOR_HDF5_COMPATIBILITY')
        checks={'exact_comparator':selftest(),'native_hdf5':compatibility()}
        pairs=json.loads((pkg/'pairs.json').read_text(encoding='utf-8'));check_pairs(pairs)
        events.emit('stage',name='NATIVE_MODEL_CONSTRUCTION')
        routes={m:NativeRoute(m,json.loads((pkg/(m+'_model_config.json')).read_text(encoding='utf-8')))
                for m in counts}
        events.emit('stage',name='NATIVE_MODELS_CONSTRUCTED',routes={m:r.constructor_evidence for m,r in routes.items()})
        for pair in pairs:
            if time.monotonic()-started>3600: raise TimeoutError('worker deadline between scenes')
            for side in ('old','new'):
                if sha(pair[side]['path'])!=pair[side]['sha256']: raise RuntimeError('source scene SHA changed')
            events.emit('stage',name='SCENE_HASHES_VERIFIED',identity=pair['identity'])
            scene_diff=False
            for model in ('autobot','wayformer'):
                config=json.loads((pkg/(model+'_read_config.json')).read_text(encoding='utf-8'))
                views=[];t0=time.monotonic();capture_seconds=0
                try:
                    for side in ('old','new'):
                        events.emit('stage',name='NATIVE_PREPROCESS',model=model,side=side)
                        view=SceneView(model,config,pair[side]['path'],pair['scenario_id']);views.append(view)
                        if set(view.index)!=set(pair['targets']) or len(view.index)!=len(pair['targets']):
                            raise RuntimeError('A target identity closure failure')
                    left,right=views
                    bufferpeak=max(bufferpeak,left.buffer.peak,right.buffer.peak)
                    pairedpeak=max(pairedpeak,left.buffer.peak+right.buffer.peak)
                    if pairedpeak>1024**3: raise MemoryError('paired HDF5 ceiling')
                    events.emit('scene',identity=pair['identity'],model=model,
                        native_target_order=[v.native_order for v in views],filter_calls=[v.filter_calls for v in views],
                        warnings=[v.warnings for v in views],h5_bytes=[v.buffer.peak for v in views],
                        preprocess_seconds=[v.seconds for v in views])
                    # Only identity batches are aligned. No tensor/agent/road slot is sorted.
                    # num_workers=0 means one current scientific worker, no DataLoader subprocess.
                    loaders=[DataLoader(v.dataset,batch_size=1,sampler=[v.index[t] for t in pair['targets']],
                        num_workers=0,drop_last=False,pin_memory=False,collate_fn=v.dataset.collate_fn) for v in views]
                    streams=[iter(loader) for loader in loaders]
                    for tid in pair['targets']:
                        events.emit('stage',name='GETITEM_COLLATE_CAPTURE_COMPARE',model=model)
                        bt=time.monotonic();batches=[next(s) for s in streams]
                        for b in batches: check_batch_identity(b,pair['scenario_id'],tid)
                        captured=[stage_call('FORWARD_BOUNDARY_CAPTURE', routes[model].capture, b) for b in batches]
                        for final,trace in captured: check_batch_identity(final,pair['scenario_id'],tid)
                        differences=compare(captured[0][0],captured[1][0])
                        capture_seconds+=time.monotonic()-bt;scene_diff|=bool(differences);counts[model]+=1
                        events.emit('target',model=model,identity=pair['identity']+[tid],scenario_id=pair['scenario_id'],
                            batch_size=1,positions=[0,0],native_target_indices=[v.index[tid] for v in views],
                            hdf5_keys=[v.key_orders[tid] for v in views],native_calls=[x[1] for x in captured],
                            forward_input_differences=differences,equal=not differences)
                    for stream in streams:
                        try: next(stream)
                        except StopIteration: pass
                        else: raise RuntimeError('unexpected extra native batch')
                    summary.append(dict(model=model,identity=pair['identity'],targets=len(pair['targets']),
                        preprocess_seconds=[v.seconds for v in views],capture_compare_seconds=capture_seconds,
                        total_seconds=time.monotonic()-t0))
                finally:
                    for view in views: stage_call('SCENE_VIEW_CLOSE', view.close)
            completed+=1
            if scene_diff: different=True;break  # Both models of current scene finished.
        result={'status':verdict(counts,completed,different),'target_pairs':counts,'scene_pairs_completed':completed,
            'checks':checks,'timing':summary,'h5_buffer_peak_per_side':bufferpeak,'h5_buffer_peak_paired':pairedpeak,
            'endpoint':'actual model.forward argument intercepted before its body',
            'scope':'151 frozen pairs; native CPU/32-true/B1/no-DM path only',
            'forward_body_called':False,'train_predict_loop_called':False,'production_authorized':False}
    except BaseException as exc:
        result=dict(error_record(exc,events.stage),status='STOPPED',target_pairs=counts,
                    scene_pairs_completed=completed,production_authorized=False)
    finally:
        import resource
        result.update(elapsed_seconds=time.monotonic()-started,
            worker_ru_maxrss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss*1024)
        events.close()
    return result
