"""Real pipeline, imported only inside the guarded worker; stdlib until run()."""
import hashlib
from importlib.machinery import ModuleSpec
import json
import math
import os
from pathlib import Path
import platform
import sys
import time
import types
from linux_kernel import error_record, stage_call
from contract import comparison_scope, plan_scope, check_comparison_scope, check_comparison_result

FILE_LIMIT=8*1024**2
UNITRAJ_ROOT='/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch'
PACKAGE_DIRS={'unitraj':'unitraj','unitraj.datasets':'unitraj/datasets','unitraj.models':'unitraj/models'}


def install_selected_packages(root,bindings,events):
    """Skip only the two audited all-model registries, never a native leaf module."""
    root=Path(root)
    if str(root)!=UNITRAJ_ROOT or root.resolve()!=root:
        raise RuntimeError('selected package root mismatch')
    if os.path.lexists(root/'unitraj/__init__.py'):
        raise RuntimeError('bound absent unitraj root initializer now exists')
    known={r['path']:r['sha256'] for r in bindings['files']}
    # Check the registered files again immediately before replacing package discovery.
    for relative in ('unitraj/datasets/__init__.py','unitraj/models/__init__.py',
                     'unitraj/models/autobot/__init__.py','unitraj/models/wayformer/__init__.py',
                     'unitraj/models/base_model/__init__.py','unitraj/utils/__init__.py'):
        path=root/relative
        if str(path) not in known or sha(path)!=known[str(path)]:
            raise RuntimeError('selected package initializer binding mismatch '+relative)
        if relative not in ('unitraj/datasets/__init__.py','unitraj/models/__init__.py') and path.stat().st_size:
            raise RuntimeError('bound empty target initializer changed '+relative)
    loaded=[n for n in sys.modules if n=='unitraj' or n.startswith('unitraj.')]
    if loaded: raise RuntimeError('preexisting unitraj module conflict '+repr(sorted(loaded)))
    shells={}
    for name,relative in PACKAGE_DIRS.items():
        directory=root/relative
        if not directory.is_dir() or directory.resolve()!=directory:
            raise RuntimeError('selected package directory mismatch '+name)
        spec=ModuleSpec(name,loader=None,is_package=True)
        spec.submodule_search_locations=[str(directory)]
        module=types.ModuleType(name)
        module.__package__=name;module.__loader__=None;module.__spec__=spec
        module.__path__=spec.submodule_search_locations
        shells[name]=module
    for name,module in shells.items():
        sys.modules[name]=module
        if '.' in name:
            parent,attribute=name.rsplit('.',1)
            setattr(shells[parent],attribute,module)
    events.emit('selected_package_paths',packages=[{
        'name':n,'path':m.__path__,'package':m.__package__,
        'spec_search_locations':m.__spec__.submodule_search_locations,
        'initializer_executed':False,
        'skipped_initializer_sha256':known.get(str(root/PACKAGE_DIRS[n]/'__init__.py'))
    } for n,m in shells.items()],
        scope='three package shells only; native leaf modules execute unchanged; registry factories unused')
    return shells


def audit_selected_imports(root,bindings,shells,events,classes):
    """Record and reject any imported UniTraj file outside the frozen source bindings."""
    root=Path(root);known={r['path']:r['sha256'] for r in bindings['files']};observed=[]
    for name,module in sorted(list(sys.modules.items())):
        if name!='unitraj' and not name.startswith('unitraj.'): continue
        if name in shells:
            expected=[str(root/PACKAGE_DIRS[name])]
            if (module is not shells[name] or module.__path__!=expected or
                module.__package__!=name or module.__spec__.name!=name or
                module.__spec__.submodule_search_locations!=expected):
                raise RuntimeError('selected package shell changed '+name)
        else:
            raw=getattr(module,'__file__',None)
            if raw is None: raise RuntimeError('native module missing file '+name)
            path=Path(raw);spec=getattr(module,'__spec__',None)
            relative=name.replace('.','/')
            if (path not in (root/(relative+'.py'),root/relative/'__init__.py') or
                path.resolve()!=path or spec is None or spec.origin!=raw or
                str(path) not in known or sha(path)!=known[str(path)]):
                raise RuntimeError('native module source binding mismatch '+name)
            observed.append({'module':name,'file':raw,'spec_origin':spec.origin,'sha256':known[str(path)]})
        if '.' in name:
            parent,attribute=name.rsplit('.',1)
            if getattr(sys.modules.get(parent),attribute,None) is not module:
                raise RuntimeError('native parent attribute mismatch '+name)
    identities=[]
    for cls,expected_module in classes:
        module=sys.modules.get(expected_module)
        if cls.__module__!=expected_module or getattr(module,cls.__name__,None) is not cls:
            raise RuntimeError('native class source mismatch '+cls.__name__)
        identities.append({'class':cls.__name__,'module':cls.__module__,
                           'file':module.__file__,'sha256':known[str(Path(module.__file__))]})
    events.emit('native_import_sources',modules=observed,classes=identities)


def sha(path):
    h=hashlib.sha256()
    with Path(path).open('rb') as f:
        for block in iter(lambda:f.read(1024**2),b''): h.update(block)
    return h.hexdigest()


COUNT_SEMANTICS='fully serialized, written and flushed target events (equal or different); not attempted comparisons'


def report_value(value, path='$', active=None, depth=0):
    """Non-mutating report-only copy. Never coerce scientific inputs or arrays."""
    if depth > 64: raise ValueError('report nesting limit at '+path)
    kind=type(value)
    if value is None or kind in (bool,int,str): return value
    if kind is float:
        if not math.isfinite(value): raise ValueError('non-finite report float at '+path)
        return value  # Python binary64, including signed zero; no cast/rounding.
    # NumPy is already loaded by the scientific path. Do not import SDKs here.
    np=sys.modules.get('numpy')
    if np is not None:
        if kind is np.bool_: return bool(value)
        if kind in (np.int8,np.int16,np.int32,np.int64,np.uint8,np.uint16,np.uint32,np.uint64):
            return int(value)  # Exact, including uint64 above 2**53. No float intermediary.
    if kind not in (dict,list,tuple):
        raise TypeError('unsupported report type '+kind.__module__+'.'+kind.__name__+' at '+path)
    active=set() if active is None else active
    marker=id(value)
    if marker in active: raise ValueError('cyclic report container at '+path)
    active.add(marker)
    try:
        if kind is dict:
            result={}
            for key,item in value.items():
                if type(key) is not str: raise TypeError('non-string report key at '+path)
                result[key]=report_value(item,path+'['+repr(key)+']',active,depth+1)
            return result
        return [report_value(item,path+'['+str(i)+']',active,depth+1) for i,item in enumerate(value)]
    finally:
        active.remove(marker)


def report_bytes(value, sort_keys=False):
    raw=json.dumps(report_value(value),ensure_ascii=True,allow_nan=False,sort_keys=sort_keys).encode()
    if len(raw)>FILE_LIMIT: raise RuntimeError('report file limit; no truncation')
    return raw


def scientific_report(result, counts, completed, elapsed_seconds, maxrss, scope=None):
    """All outcomes cross this boundary before the unchanged shared write_json."""
    common={'target_pairs':counts,'target_pair_count_semantics':COUNT_SEMANTICS,
            'scene_pairs_completed':completed,'elapsed_seconds':elapsed_seconds,
            'worker_ru_maxrss_bytes':maxrss,'production_authorized':False}
    if scope is not None:
        common.update(scope)
        common['comparison_scope_pass']=result.get('status')=='EXACT_MATCH_ALL'
        common['full_dual_model_comparison_pass']=(common['comparison_scope_pass'] and
                                                  scope['model_scope']==['autobot','wayformer'])
    try:
        normalized=report_value(dict(result,**common))
        report_bytes(normalized,sort_keys=True)
        return normalized
    except BaseException as exc:
        common.update(comparison_scope_pass=False,full_dual_model_comparison_pass=False)
        failure=report_value(dict(error_record(exc,'SCIENTIFIC_REPORT_BOUNDARY'),status='STOPPED',**common))
        report_bytes(failure,sort_keys=True)
        return failure


class Events:
    def __init__(self,path): self.file=open(path,'xb');self.size=0;self.stage='WORKER_ENTERED'
    def emit(self,kind,**fields):
        if kind=='stage': self.stage=fields['name']
        raw=stage_call('EVENT_REPORT_BOUNDARY',report_bytes,dict(kind=kind,time_ns=time.time_ns(),**fields))+b'\n'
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


def verdict(counts,scenes,different,models=('autobot','wayformer')):
    scope=comparison_scope(list(models));status='DIFFERENCES_BRANCH_3' if different else 'EXACT_MATCH_ALL'
    check_comparison_result(dict(scope,status=status,target_pairs=counts,scene_pairs_completed=scenes,
        identity_closure_complete=not different,comparison_scope_pass=not different,
        full_dual_model_comparison_pass=not different and list(models)==['autobot','wayformer']),scope)
    return status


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
    events.emit('stage',name='SELECTED_PACKAGE_PATH_SETUP')
    shells=install_selected_packages(plan['sys_path_roots'][0],bindings,events)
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
    from unitraj.datasets.base_dataset import BaseDataset
    from unitraj.datasets.autobot_dataset import AutoBotDataset
    from unitraj.datasets.wayformer_dataset import WayformerDataset
    audit_selected_imports(plan['sys_path_roots'][0],bindings,shells,events,[
        (BaseDataset,'unitraj.datasets.base_dataset'),(AutoBotDataset,'unitraj.datasets.autobot_dataset'),
        (WayformerDataset,'unitraj.datasets.wayformer_dataset')])
    events.emit('stage',name='SCIENCE_IMPORT_COMPLETE')
    return plan,compare,selftest,compatibility,SceneView,NativeRoute,DataLoader,bindings,shells


def run(pkg,report_root,execution_binding):
    started=time.monotonic();events=Events(report_root/'events.jsonl')
    counts={};scope=None;completed=0;bufferpeak=0;pairedpeak=0;different=False
    summary=[];result=None
    try:
        events.emit('stage',name='GUARDED_WORKER_ENTERED',execution_binding=execution_binding)
        scope=plan_scope(json.loads((pkg/'COMPARISON_PLAN.json').read_text(encoding='utf-8')))
        check_comparison_scope(execution_binding,scope)
        models=scope['model_scope'];counts={m:0 for m in models}
        plan,compare,selftest,compatibility,SceneView,NativeRoute,DataLoader,bindings,shells=load_dependencies(pkg,events)
        if sha(pkg/'COMPARISON_PLAN.json')!=execution_binding['comparison_plan_sha256']:
            raise RuntimeError('execution plan binding mismatch')
        events.emit('stage',name='COMPARATOR_HDF5_COMPATIBILITY')
        checks={'exact_comparator':selftest(),'native_hdf5':compatibility()}
        pairs=json.loads((pkg/'pairs.json').read_text(encoding='utf-8'));check_pairs(pairs)
        events.emit('stage',name='NATIVE_MODEL_CONSTRUCTION')
        routes={m:NativeRoute(m,json.loads((pkg/(m+'_model_config.json')).read_text(encoding='utf-8')))
                for m in counts}
        classes=[(type(routes[m].model),'unitraj.models.'+m+'.'+m) for m in models]
        classes.append((sys.modules['unitraj.models.base_model.base_model'].BaseModel,'unitraj.models.base_model.base_model'))
        if 'wayformer' in models:
            classes.append((sys.modules['unitraj.models.wayformer.wayformer_utils'].PerceiverEncoder,
                            'unitraj.models.wayformer.wayformer_utils'))
        audit_selected_imports(plan['sys_path_roots'][0],bindings,shells,events,classes)
        events.emit('stage',name='NATIVE_MODELS_CONSTRUCTED',routes={m:r.constructor_evidence for m,r in routes.items()})
        for pair in pairs:
            if time.monotonic()-started>3600: raise TimeoutError('worker deadline between scenes')
            for side in ('old','new'):
                if sha(pair[side]['path'])!=pair[side]['sha256']: raise RuntimeError('source scene SHA changed')
            events.emit('stage',name='SCENE_HASHES_VERIFIED',identity=pair['identity'])
            scene_diff=False
            for model in models:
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
                        capture_seconds+=time.monotonic()-bt
                        events.emit('target',model=model,identity=pair['identity']+[tid],scenario_id=pair['scenario_id'],
                            batch_size=1,positions=[0,0],native_target_indices=[v.index[tid] for v in views],
                            hdf5_keys=[v.key_orders[tid] for v in views],native_calls=[x[1] for x in captured],
                            forward_input_differences=differences,equal=not differences)
                        # Count only a fully serialized/written/flushed target event.
                        scene_diff|=bool(differences);counts[model]+=1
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
            if scene_diff: different=True;break  # All selected models of current scene finished.
        result={'status':verdict(counts,completed,different,models),'target_pairs':counts,'scene_pairs_completed':completed,
            'checks':checks,'timing':summary,'h5_buffer_peak_per_side':bufferpeak,'h5_buffer_peak_paired':pairedpeak,
            'endpoint':'actual model.forward argument intercepted before its body',
            'scope':'selected model_scope only; 151 frozen pairs; native CPU/32-true/B1/no-DM path only',
            'identity_closure_complete':not different,
            'forward_body_called':False,'train_predict_loop_called':False,'production_authorized':False}
    except BaseException as exc:
        result=dict(error_record(exc,events.stage),status='STOPPED',target_pairs=counts,
                    scene_pairs_completed=completed,production_authorized=False)
    finally:
        import resource
        elapsed=time.monotonic()-started
        maxrss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss*1024
        events.close()
    return scientific_report(result,counts,completed,elapsed,maxrss,scope)
