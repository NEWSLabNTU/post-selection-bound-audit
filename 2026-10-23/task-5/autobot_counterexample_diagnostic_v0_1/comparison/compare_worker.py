"""Real pipeline, imported only inside the guarded worker; stdlib until run()."""
import hashlib
import ast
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
DIAGNOSTIC_STATUS='DIAGNOSTIC_SCOPE_COMPLETE_NOT_FULL_VALIDATION'
BASE_SHA='c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3'
FIXED_ID=['2021.08.25.17.55.51_veh-41',1629914490000122]
FIXED_TARGETS=['28b16d36213d5ca0','ego']
FIXED_SCOPE='original frozen pair index13 (scene14), AutoBot only, two fixed targets'
FIXED_EXPECTED={'scene_pairs':1,'target_pairs':{'autobot':2},'total_target_pairs':2}
DIAGNOSTIC_FIELDS=('obj_trajs','obj_trajs_pos','obj_trajs_last_pos','obj_trajs_mask')


def scalar_evidence(value):
    """Small numeric scalar only: exact storage bits plus a lossless readable value."""
    import numpy as np
    a=np.asarray(value)
    if a.shape or a.dtype.kind not in 'biuf' or a.dtype.itemsize>8:
        raise TypeError('bounded numeric scalar required')
    v=a.item()
    if a.dtype.kind=='f' and not math.isfinite(v):
        readable='NaN' if math.isnan(v) else ('+Inf' if v>0 else '-Inf')
    else: readable=v
    return {'dtype':a.dtype.str,'bits_hex':a.tobytes().hex(),'value':readable}


def numeric_observation(value):
    import numpy as np
    a=np.asarray(value)
    if a.size>2*1024 or a.dtype.kind not in 'biuf' or a.dtype.itemsize>8:
        raise RuntimeError('numeric observation bound/type')
    return {'dtype':a.dtype.str,'shape':list(a.shape),'order':'C',
            'bits_hex':a.tobytes(order='C').hex(),
            'values':[scalar_evidence(x)['value'] for x in a.reshape(-1)]}


class NativeObserver:
    """One native SceneView call, four exact code objects; read-only local copies.

    No frame/locals/return replacement. A failed observer is raised after tracing
    has been removed, even if native process_data_chunk catches a native error.
    """
    def __init__(self, base, source, source_sha):
        self.source=Path(source);raw=self.source.read_bytes()
        if hashlib.sha256(raw).hexdigest()!=source_sha: raise RuntimeError('observer source SHA mismatch')
        tree=ast.parse(raw);cls=next(n for n in tree.body if isinstance(n,ast.ClassDef) and n.name==base.__name__)
        names=('preprocess','process','trajectory_filter','get_agent_data')
        nodes={n.name:n for n in cls.body if isinstance(n,ast.FunctionDef) and n.name in names}
        if set(nodes)!=set(names): raise RuntimeError('observer function binding incomplete')
        self.codes={}
        for name,node in nodes.items():
            code=getattr(base,name).__code__
            if Path(code.co_filename)!=self.source or code.co_firstlineno!=node.lineno:
                raise RuntimeError('observer code identity mismatch '+name)
            self.codes[code]=name
        body=nodes['get_agent_data'].body
        sort=[i for i,n in enumerate(body) if isinstance(n,ast.Assign) and
              any(isinstance(t,ast.Name) and t.id=='topk_idxs' for t in n.targets) and
              any(isinstance(x,ast.Attribute) and x.attr=='argsort' for x in ast.walk(n))]
        if len(sort)!=1 or sort[0]+1>=len(body): raise RuntimeError('unique native argsort site required')
        self.sorted_line=body[sort[0]+1].lineno
        self.evidence={'source':str(self.source),'source_sha256':source_sha,
            'functions':{n:{'first_line':v.lineno,'last_line':v.end_lineno} for n,v in nodes.items()},
            'observe_after_argsort_before_line':self.sorted_line,'observer_writes_locals':False}
        self.calls={n:0 for n in names};self.finished=set();self.error=None;self.prior=None
        self.copies_bytes=0;self.history=None;self.ids=None;self.target_rows={};self.sorted=False

    @staticmethod
    def ids_of(values):
        import numpy as np
        values=list(values)
        if len(values)>1024 or any(not isinstance(v,(str,np.str_)) or len(v)>256 for v in values):
            raise RuntimeError('identity observation bound/type')
        return [str(v) for v in values]

    def copy(self,value):
        import numpy as np
        if type(value) is not np.ndarray or value.dtype.kind not in 'biuf' or value.nbytes>2*1024**2:
            raise RuntimeError('observer numeric copy bound/type')
        self.copies_bytes+=value.nbytes
        if self.copies_bytes>4*1024**2: raise RuntimeError('observer total copies bound')
        result=value.copy();result.flags.writeable=False
        return result

    def __enter__(self):
        self.prior=sys.gettrace()
        if self.prior is not None: raise RuntimeError('preexisting tracing rejected')
        sys.settrace(self.trace)
        return self

    def __exit__(self,typ,value,tb):
        sys.settrace(self.prior)
        if self.error is not None: raise RuntimeError('native observation failed') from self.error
        if typ is None and (self.finished!=set(self.calls) or any(v!=1 for v in self.calls.values()) or not self.sorted):
            raise RuntimeError('native observation coverage incomplete')
        return False

    def trace(self,frame,event,arg):
        name=self.codes.get(frame.f_code)
        if name is None or self.error is not None: return None
        try: self.observe(name,frame.f_locals,event,arg,frame.f_lineno)
        except BaseException as exc: self.error=exc
        return self.trace

    def observe(self,name,loc,event,arg,line):
        import numpy as np
        from exact_inputs import compare
        if event=='call':
            self.calls[name]+=1
            if self.calls[name]!=1: raise RuntimeError('unexpected repeated native observation '+name)
            if name=='preprocess':
                scenario=loc['scenario']
                self.evidence['tracks_order']=self.ids_of(scenario['tracks'])
                self.evidence['object_summary_order']=self.ids_of(scenario['metadata']['object_summary'])
            elif name=='trajectory_filter':
                data=loc['data'];ids=self.ids_of(data['track_infos']['object_id'])
                summary=self.ids_of(data['object_summary'])
                self.evidence['filter_position_identity']=[{'enumeration_index':i,'summary_id':tid,
                    'trajs_row_id':ids[i] if i<len(ids) else None,'same_id':i<len(ids) and tid==ids[i]}
                    for i,tid in enumerate(summary)]
            elif name=='process':
                info=loc['internal_format'];self.ids=self.ids_of(info['track_infos']['object_id'])
                self.evidence['track_infos_object_id']=self.ids
                self.evidence['requested_target_track_indices']=[int(i) for i in info['tracks_to_predict']['track_index']]
            elif name=='get_agent_data':
                self.history=self.copy(loc['obj_trajs_past'])
                if self.history.shape!=(len(self.ids),21,10): raise RuntimeError('bound history shape mismatch')
                selected=[int(i) for i in loc['track_index_to_predict']]
                if (len(selected)!=2 or len(set(selected))!=2 or any(i<0 or i>=len(self.ids) for i in selected)
                        or set(self.ids[i] for i in selected)!=set(FIXED_TARGETS)):
                    raise RuntimeError('observed target indices do not map to the two fixed identities')
                self.evidence['selected_targets']=[{'target_id':self.ids[i],'track_index':i,
                    'actual_center_matches_selected_history_last':not compare(loc['center_objects'][c],self.history[i,-1]),
                    'center_bits_sha256':hashlib.sha256(loc['center_objects'][c].tobytes()).hexdigest(),
                    'history_last_bits_sha256':hashlib.sha256(self.history[i,-1].tobytes()).hexdigest()}
                    for c,i in enumerate(selected)]
        elif name=='get_agent_data' and event=='line' and line==self.sorted_line:
            if self.sorted: raise RuntimeError('native sort observation repeated')
            self.sorted=True
            valid=self.copy(loc['valid_past_mask']);topk=self.copy(loc['topk_idxs'])
            dist=self.copy(loc['object_dist_to_center']);last=self.copy(loc['obj_trajs_mask'][...,-1])
            if valid.shape!=(len(self.ids),) or valid.dtype.kind!='b' or topk.ndim!=2 or topk.shape[0]!=2:
                raise RuntimeError('native sort/filter observation shape')
            filtered=[i for i,v in enumerate(valid) if bool(v)]
            if (dist.shape!=(2,len(filtered)) or last.shape!=dist.shape or
                    topk.dtype.kind not in 'iu' or topk.shape[1]!=min(15,len(filtered))):
                raise RuntimeError('distance/mask/15-slot identity shape')
            self.evidence.update(valid_past_mask=[bool(v) for v in valid],
                filtered_to_original_index=filtered,filtered_object_ids=[self.ids[i] for i in filtered],
                actual_object_dist_to_center=numeric_observation(dist),
                actual_last_history_validity=numeric_observation(last),actual_topk_idxs=topk.tolist())
            self.selected_slots=[]
            self.evidence['pretruncate_candidates_by_target']={}
            for c,row in enumerate(topk):
                if (any(int(i)<0 or int(i)>=len(filtered) for i in row) or
                        len(set(int(i) for i in row))!=len(row)):
                    raise RuntimeError('native topk index bound/duplicates')
                self.selected_slots.append([{'slot':s,'padding':False,'filtered_index':int(i),
                    'track_index':filtered[int(i)],'object_id':self.ids[filtered[int(i)]]} for s,i in enumerate(row)])
                # Diagnostic grouping of the actually observed distances, in native
                # candidate order. No argsort or replacement of native selection.
                groups={};nonfinite=[];candidates=[];selected_set={int(i) for i in row}
                for i,original in enumerate(filtered):
                    value=dist[c,i].item()
                    candidate={'filtered_index':i,'track_index':original,'object_id':self.ids[original],
                        'distance':scalar_evidence(dist[c,i]),'last_history_validity':scalar_evidence(last[c,i]),
                        'selected_by_native_topk':i in selected_set}
                    candidates.append(candidate)
                    if not math.isfinite(value): nonfinite.append(i)
                    if not math.isnan(value): groups.setdefault(value,[]).append(i)
                self.evidence['pretruncate_candidates_by_target'][self.evidence['selected_targets'][c]['target_id']]={
                    'candidates':candidates,'same_distance_groups':[
                        {'distance':scalar_evidence(dist[c,indices[0]]),'filtered_indices':indices,
                         'object_ids':[self.ids[filtered[i]] for i in indices],
                         'selected_filtered_indices':[i for i in indices if i in selected_set]}
                        for indices in groups.values() if len(indices)>1],
                    'nonfinite_distance_indices':nonfinite,
                    'grouping':'numeric equality of actual distances; native encounter order; NaN not grouped',
                    'actual_selected_ids':[r['object_id'] for r in self.selected_slots[-1]],
                    'actual_excluded_ids':[self.ids[original] for i,original in enumerate(filtered) if i not in selected_set]}
        elif event=='return':
            if arg is None: raise RuntimeError('native function returned no observation '+name)
            self.finished.add(name)
            if name=='preprocess':
                self.evidence['preprocess_object_ids']=self.ids_of(arg['track_infos']['object_id'])
            elif name=='trajectory_filter':
                self.evidence['filter_return']=[{'id':str(k),'track_index':int(v['track_index']),
                    'track_id':str(v['track_id'])} for k,v in arg.items()]
            elif name=='get_agent_data':
                if not self.sorted or len(arg)!=10 or arg[0].shape[0]!=2: raise RuntimeError('native agent return shape')
                slots=arg[0].shape[1]
                if slots!=15: raise RuntimeError('unexpected bound AutoBot max agents')
                for c,selected in enumerate(self.evidence['selected_targets']):
                    row=list(self.selected_slots[c])
                    row.extend({'slot':s,'padding':True,'object_id':None,'filtered_index':None,'track_index':None}
                               for s in range(len(row),slots))
                    self.target_rows[selected['target_id']]={'selected':selected,'slot_to_id':row,
                        'agent_return_shapes':[list(a.shape) for a in arg]}
            elif name=='process':
                returned=self.ids_of([v['center_objects_id'] for v in arg])
                if len(returned)!=2 or set(returned)!=set(FIXED_TARGETS):
                    raise RuntimeError('native process return target closure')
                self.evidence['process_center_objects_id']=returned
                self.evidence['process_target_mapping_matches']=returned==[v['target_id'] for v in self.evidence['selected_targets']]
                for tid,row in zip(returned,arg):
                    if tid not in self.target_rows: raise RuntimeError('unmapped process target')
                    self.target_rows[tid]['postprocess_input_array_descriptors']={n:{'dtype':row[n].dtype.str,'shape':list(row[n].shape)} for n in DIAGNOSTIC_FIELDS}

    def report(self):
        if self.error or self.finished!=set(self.calls): raise RuntimeError('incomplete observer cannot report success')
        return dict(self.evidence,targets=self.target_rows,copy_bytes=self.copies_bytes,
                    trace_restored=sys.gettrace() is self.prior,
                    identity_scope='sample ordinals are not agent slots; no order normalization')


def history_by_id(left,right,compare):
    if len(set(left.ids))!=len(left.ids) or len(set(right.ids))!=len(right.ids):
        raise RuntimeError('duplicate original object ID; cannot align diagnostic history')
    old={tid:i for i,tid in enumerate(left.ids)};new={tid:i for i,tid in enumerate(right.ids)}
    rows=[]
    for tid in sorted(set(old)&set(new)):
        a=left.history[old[tid]];b=right.history[new[tid]];diff=compare(a,b)
        rows.append({'object_id':tid,'old_track_index':old[tid],'new_track_index':new[tid],
            'old_dtype':a.dtype.str,'new_dtype':b.dtype.str,'old_shape':list(a.shape),'new_shape':list(b.shape),
            'old_sha256':hashlib.sha256(a.tobytes()).hexdigest(),'new_sha256':hashlib.sha256(b.tobytes()).hexdigest(),
            'exact_equal':not diff,'differences':diff})
    return {'diagnostic_only_not_slot_verdict':True,'missing_new_ids':sorted(set(old)-set(new)),
            'unexpected_new_ids':sorted(set(new)-set(old)),'rows':rows}


def bounded_array_differences(left,right,compare):
    """Frozen comparator counts; bounded scalar mask comparisons expose all <=34 coordinates."""
    import numpy as np
    result={}
    for name in DIAGNOSTIC_FIELDS:
        a=left['input_dict'][name];b=right['input_dict'][name]
        if type(a).__module__=='torch' and type(a).__name__=='Tensor':
            if a.device.type!='cpu' or b.device.type!='cpu' or a.requires_grad or b.requires_grad:
                raise RuntimeError('diagnostic requires CPU non-grad tensors')
            a=a.numpy();b=b.numpy()
        if type(a) is not np.ndarray or type(b) is not np.ndarray: raise TypeError('array observation required')
        row={'old_dtype':a.dtype.str,'new_dtype':b.dtype.str,'old_shape':list(a.shape),'new_shape':list(b.shape),
             'exact_comparator_result':compare(a,b),'coordinate_limit':34 if name=='obj_trajs_mask' else 16}
        if a.shape!=b.shape or a.dtype!=b.dtype:
            row['coordinates_unavailable']='descriptor mismatch';result[name]=row;continue
        if a.ndim<3 or a.shape[0]!=1 or a.shape[1]!=15: raise RuntimeError('bound AutoBot forward array shape')
        slots=[];coordinates={};total=0
        for slot in range(a.shape[1]):
            diff=compare(a[:,slot],b[:,slot]);count=sum(d['count'] for d in diff)
            total+=count;slots.append({'slot':slot,'count':count})
            coordinates[slot]=[[int(i[0]),slot]+[int(v) for v in i[1:]] for d in diff for i in d['indices']]
        chosen=[]
        if name=='obj_trajs_mask':
            if a.shape!=(1,15,21) or a.dtype.kind!='b': raise RuntimeError('bound mask descriptor')
            # compare() emits at most16 coordinates. Calling the same predicate on
            # at most315 scalar mask elements avoids losing a slot's 17th mismatch.
            for c in np.ndindex(a.shape):
                if compare(a[c],b[c]) and len(chosen)<34:chosen.append(list(c))
            selection='mask-only cap34, natural coordinate order; full iff total<=34'
        else:
            for s in (11,13,14): chosen.extend(coordinates.get(s,[])[:5])
            for s in [11,13,14]+[i for i in range(a.shape[1]) if i not in (11,13,14)]:
                for c in coordinates.get(s,[]):
                    if len(chosen)<16 and c not in chosen:chosen.append(c)
            selection='slots11/13/14 up to5 each first, then fill; cap16'
        if sum(d.get('count',0) for d in row['exact_comparator_result'])!=total: raise RuntimeError('slot count reconciliation')
        row.update(difference_count=total,per_slot=slots,coordinates_saved=len(chosen),
            coordinates_truncated=total>len(chosen),selection=selection,
            examples=[{'coordinate':c,'old':scalar_evidence(a[tuple(c)]),'new':scalar_evidence(b[tuple(c)])} for c in chosen])
        result[name]=row
    return result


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


def scientific_report(result, counts, completed, elapsed_seconds, maxrss):
    """All outcomes cross this boundary before the unchanged shared write_json."""
    common={'target_pairs':counts,'target_pair_count_semantics':COUNT_SEMANTICS,
            'scene_pairs_completed':completed,'elapsed_seconds':elapsed_seconds,
            'worker_ru_maxrss_bytes':maxrss,'production_authorized':False,
            'model_scope':['autobot'],'scope':FIXED_SCOPE,'full_comparison_pass':False}
    try:
        normalized=report_value(dict(result,**common))
        report_bytes(normalized,sort_keys=True)
        return normalized
    except BaseException as exc:
        failure=report_value(dict(error_record(exc,'SCIENTIFIC_REPORT_BOUNDARY'),status='STOPPED',diagnostic_complete=False,**common))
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
    if len(pairs)!=1: raise RuntimeError('fixed original scene14 only')
    p=pairs[0]
    if p['identity']!=FIXED_ID or p['targets']!=FIXED_TARGETS or p['scenario_id']!='34adbac142005c59':
        raise RuntimeError('scene14 identity/target binding mismatch')
    if (p['old']['sha256']!='257688441abe1e282da5b49906257d1c35ecbf13e081d644def2a65c8099cb42' or
        p['new']['sha256']!='e433bd26498e4e63c647534ddf2e4a341d2263691f9dbfd060159c8f4964fabd'):
        raise RuntimeError('scene14 source binding mismatch')


def verdict(counts,scenes,different):
    if counts!={'autobot':2} or scenes!=1:
        raise RuntimeError('incomplete diagnostic identity/target closure')
    if different: return 'DIFFERENCES_BRANCH_3'
    return DIAGNOSTIC_STATUS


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
    counts={'autobot':0};completed=0;bufferpeak=0;pairedpeak=0;different=False
    summary=[];result=None
    try:
        events.emit('stage',name='GUARDED_WORKER_ENTERED',execution_binding=execution_binding)
        plan,compare,selftest,compatibility,SceneView,NativeRoute,DataLoader,bindings,shells=load_dependencies(pkg,events)
        if sha(pkg/'COMPARISON_PLAN.json')!=execution_binding['comparison_plan_sha256']:
            raise RuntimeError('execution plan binding mismatch')
        if plan['model_scope']!=['autobot'] or plan['expected']!=FIXED_EXPECTED or plan['outcome_scope']!=FIXED_SCOPE:
            raise RuntimeError('fixed AutoBot diagnostic plan scope mismatch')
        events.emit('stage',name='COMPARATOR_HDF5_COMPATIBILITY')
        checks={'exact_comparator':selftest(),'native_hdf5':compatibility()}
        pairs=json.loads((pkg/'pairs.json').read_text(encoding='utf-8'));check_pairs(pairs)
        events.emit('stage',name='NATIVE_MODEL_CONSTRUCTION')
        routes={m:NativeRoute(m,json.loads((pkg/(m+'_model_config.json')).read_text(encoding='utf-8')))
                for m in counts}
        audit_selected_imports(plan['sys_path_roots'][0],bindings,shells,events,[
            (type(routes['autobot'].model),'unitraj.models.autobot.autobot'),
            (sys.modules['unitraj.models.base_model.base_model'].BaseModel,'unitraj.models.base_model.base_model')])
        events.emit('stage',name='NATIVE_MODELS_CONSTRUCTED',routes={m:r.constructor_evidence for m,r in routes.items()})
        for pair in pairs:
            if time.monotonic()-started>3600: raise TimeoutError('worker deadline between scenes')
            for side in ('old','new'):
                if sha(pair[side]['path'])!=pair[side]['sha256']: raise RuntimeError('source scene SHA changed')
            events.emit('stage',name='SCENE_HASHES_VERIFIED',identity=pair['identity'])
            scene_diff=False
            for model in ('autobot',):
                config=json.loads((pkg/(model+'_read_config.json')).read_text(encoding='utf-8'))
                views=[];observations=[];t0=time.monotonic();capture_seconds=0
                try:
                    for side in ('old','new'):
                        events.emit('stage',name='NATIVE_PREPROCESS',model=model,side=side)
                        observer=NativeObserver(sys.modules['unitraj.datasets.base_dataset'].BaseDataset,
                            Path(UNITRAJ_ROOT)/'unitraj/datasets/base_dataset.py',BASE_SHA)
                        with observer:
                            view=SceneView(model,config,pair[side]['path'],pair['scenario_id']);views.append(view)
                        observations.append(observer)
                        events.emit('native_agent_observation',model=model,side=side,
                            identity=pair['identity'],observation=observer.report())
                        if set(view.index)!=set(pair['targets']) or len(view.index)!=len(pair['targets']):
                            raise RuntimeError('A target identity closure failure')
                    left,right=views
                    events.emit('history_by_object_id',model=model,identity=pair['identity'],
                        diagnostic=history_by_id(observations[0],observations[1],compare))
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
                        diagnostic=bounded_array_differences(captured[0][0],captured[1][0],compare)
                        capture_seconds+=time.monotonic()-bt
                        events.emit('target',model=model,identity=pair['identity']+[tid],scenario_id=pair['scenario_id'],
                            batch_size=1,positions=[0,0],native_target_indices=[v.index[tid] for v in views],
                            hdf5_keys=[v.key_orders[tid] for v in views],native_calls=[x[1] for x in captured],
                            forward_input_differences=differences,equal=not differences,
                            array_diagnostics=diagnostic,
                            agent_slot_mapping=[o.target_rows[tid] for o in observations])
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
            if scene_diff: different=True;break  # Both fixed AutoBot targets have finished.
        result={'status':verdict(counts,completed,different),'target_pairs':counts,'scene_pairs_completed':completed,
            'checks':checks,'timing':summary,'h5_buffer_peak_per_side':bufferpeak,'h5_buffer_peak_paired':pairedpeak,
            'endpoint':'actual model.forward argument intercepted before its body',
            'scope':FIXED_SCOPE,'diagnostic_complete':True,'full_comparison_pass':False,
            'forward_body_called':False,'train_predict_loop_called':False,'production_authorized':False}
    except BaseException as exc:
        result=dict(error_record(exc,events.stage),status='STOPPED',target_pairs=counts,
                    scene_pairs_completed=completed,production_authorized=False,
                    diagnostic_complete=False,full_comparison_pass=False,scope=FIXED_SCOPE)
    finally:
        import resource
        elapsed=time.monotonic()-started
        maxrss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss*1024
        events.close()
    return scientific_report(result,counts,completed,elapsed,maxrss)
