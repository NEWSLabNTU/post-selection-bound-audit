"""Dataset-only pipeline. Called AFTER the unchanged runtime/process guard."""
import csv
import gzip
import hashlib
import io
import json
import os
import pickle
import sys
import types
from importlib.machinery import ModuleSpec
from pathlib import Path
from h5_contract import UNITRAJ, BASE_SHA, Rejected, binding, bound, encoded, load, sha
from h5_bounded import BoundedFile, runtime_write
from h5_identity import NativeIdentity, fingerprint, verify_target

def selected_dataset_packages(native):
    root = Path(native['root'])
    if str(root) != UNITRAJ or root.resolve() != root: raise Rejected('selected native root')
    known = {r['path']:r['sha256'] for r in native['files']}
    for r in native['files']: bound(r)
    if os.path.lexists(root/'unitraj/__init__.py'): raise Rejected('unexpected root initializer')
    for name in ('unitraj/datasets/__init__.py','unitraj/utils/__init__.py'):
        if str(root/name) not in known or sha(root/name) != known[str(root/name)]: raise Rejected('initializer SHA')
    if (root/'unitraj/utils/__init__.py').stat().st_size: raise Rejected('utils initializer changed')
    if any(n == 'unitraj' or n.startswith('unitraj.') for n in sys.modules): raise Rejected('preloaded unitraj')
    shells = {}
    for name in ('unitraj','unitraj.datasets'):
        path = root/name.replace('.','/')
        spec = ModuleSpec(name, loader=None, is_package=True); spec.submodule_search_locations = [str(path)]
        mod = types.ModuleType(name); mod.__package__ = name; mod.__spec__ = spec; mod.__loader__ = None
        mod.__path__ = spec.submodule_search_locations
        sys.modules[name] = mod; shells[name] = mod
        if '.' in name: setattr(shells['unitraj'], 'datasets', mod)
    # Explicit ordinary directories only: no site.addsitedir, .pth or sitecustomize.
    for p in native['sys_path']:
        if Path(p).resolve() != Path(p) or not Path(p).is_dir(): raise Rejected('native sys.path')
        if p not in sys.path: sys.path.append(p)
    from unitraj.datasets import base_dataset
    from unitraj.datasets.autobot_dataset import AutoBotDataset
    from omegaconf import OmegaConf
    import h5py
    import torch
    if sha(base_dataset.__file__) != BASE_SHA: raise Rejected('actual BaseDataset source')
    sources = []
    for name, mod in list(sys.modules.items()):
        if name == 'unitraj' or name.startswith('unitraj.'):
            if name in shells: continue
            file = getattr(mod, '__file__', None)
            if file not in known or sha(file) != known[file]: raise Rejected('unbound native module '+name)
            sources.append({'module':name, 'path':file, 'sha256':known[file]})
    if any(n.startswith(('unitraj.models','pytorch_lightning','lightning.')) for n in sys.modules):
        raise Rejected('H5 path unexpectedly imported model/Trainer')
    if AutoBotDataset.__module__ != 'unitraj.datasets.autobot_dataset': raise Rejected('native dataset class')
    torch.set_num_threads(1)
    return base_dataset, AutoBotDataset, OmegaConf, h5py, sources

def new_dataset(cls, config, cache):
    ds = cls.__new__(cls)
    ds.config = config; ds.is_validation = False; ds.starting_frame = 0
    ds.cache_path = str(cache); ds.data_loaded = {}; ds.data_loaded_keys = []; ds.file_cache = {}
    return ds

def checker_rows(a_binding, scenes, runtime, guard, limits):
    """Read frozen A once per recording, preserve exact CSV row values in bounded
    per-anchor checker views. Hash provenance links each derived view to full A.
    These views select no new targets and are NOT production approvals."""
    keys = {(s['recording_id'],s['actual_anchor_timestamp_us']):s for s in scenes}
    found = {}; result = {}
    with gzip.open(bound(a_binding),'rt',encoding='utf-8-sig',newline='') as f:
        reader = csv.DictReader(f); fields = reader.fieldnames
        for row in reader:
            key = (row['recording_id'],int(row['actual_anchor_timestamp_us']))
            if key not in keys: continue
            if key in found: raise Rejected('duplicate anchor in full frozen A')
            ids = json.loads(row['eligible_vehicle_track_ids_json'])
            if ids != keys[key]['target_ids'] or len(ids) != int(row['eligible_vehicle_target_count']):
                raise Rejected('registry/full A target mismatch')
            found[key] = row
    if set(found) != set(keys): raise Rejected('registry anchor absent from full A')
    for i,s in enumerate(scenes):
        row = found[(s['recording_id'],s['actual_anchor_timestamp_us'])]
        text = io.StringIO(newline=''); writer = csv.DictWriter(text,fieldnames=fields)
        writer.writeheader();writer.writerow(row)
        path = runtime/('a-%06d.csv.gz'%i)
        runtime_write(path,gzip.compress(text.getvalue().encode('utf-8'),mtime=0),guard,limits)
        result[i] = {'binding':binding(path),'source_full_A':a_binding,
                     'source_row_sha256':hashlib.sha256(encoded(row)).hexdigest()}
    return result

def build_recording(request, guard, quota):
    from corrected_target_gate import evaluate
    from h5_reader import native_readback
    limits = request['plan']['limits']; runtime = guard.task_root
    rec = request['recording']; pub = quota.root; config = load(request['plan']['read_config'])
    if config['max_num_agents'] != 15 or config['remove_outliers'] is not False:
        raise Rejected('fixed CPU AutoBot config required')
    base, cls, omega, h5py, imports = selected_dataset_packages(request['native'])
    cfg = omega.create(config)
    views = checker_rows(request['plan']['a_targets'],rec['scenes'],runtime,guard,limits)
    artifacts = []; total = 0; expected_ids = set(); actual_ids = set()
    for i,scene in enumerate(rec['scenes']):
        source = bound(scene['source']); ds = new_dataset(cls,cfg,pub)
        # Baseline invocation uses the same approved source and unchanged methods;
        # no observer, no load_data, no model. One scene's records at a time.
        with source.open('rb') as f: original = pickle.load(f)
        baseline = ds.postprocess(ds.process(ds.preprocess(original)))
        if baseline is None: raise Rejected('native baseline skipped scene')
        baseline_records = {str(r['center_objects_id']):fingerprint(r) for r in baseline}
        baseline_collate = {str(r['center_objects_id']):fingerprint(ds.collate_fn([r])) for r in baseline}
        if len(baseline_records)!=len(baseline) or set(baseline_records)!=set(scene['target_ids']):
            raise Rejected('baseline target closure')
        del baseline, original
        # The native read_scenario receives only this registered basename under
        # its exact parent; no directory scanning or default cache loader.
        tuple_data = (str(source.parent),{source.name:''},[source.name],rec['recording_id'])
        runtime_write(runtime/'tmp'/('%d.pkl'%i),pickle.dumps(tuple_data),guard,limits)
        target = pub/('%d.h5'%i); opened = []; old_h5 = base.h5py
        def fileobj(path, mode, *args, **kwargs):
            if Path(path) != target or mode != 'w' or args or kwargs or opened:
                raise Rejected('unexpected native H5 write call')
            bf = BoundedFile(quota,target); opened.append(bf)
            return h5py.File(bf,'w',driver='fileobj')
        observer = NativeIdentity(base.BaseDataset,base.__file__,scene,limits)
        old_cwd = os.getcwd(); base.h5py = types.SimpleNamespace(File=fileobj)
        try:
            bound(scene['source'])
            os.chdir(runtime)
            with observer: index = ds.process_data_chunk(i)
        finally:
            os.chdir(old_cwd); base.h5py = old_h5
            for f in opened:
                try: f.flush(); os.fsync(f.fileno())
                finally: f.close()
        quota.check()
        if len(opened)!=1 or observer.post_records != baseline_records:
            raise Rejected('identity observation changed native numeric output')
        groups = {}
        with h5py.File(target,'r') as h:
            if set(h) != set(index): raise Rejected('native returned H5 group inventory')
            for group in h:
                tid = h[group]['center_objects_id'][()]
                tid = tid.decode('utf-8') if isinstance(tid,bytes) else str(tid)
                if tid in groups: raise Rejected('duplicate H5 target')
                groups[tid] = group
        if set(groups) != set(scene['target_ids']): raise Rejected('native skipped/missing/extra targets')
        sidecar = observer.sidecar(binding(target),groups,request['input_binding'])
        side_name = '%d.identity.json'%i; quota.write_json(side_name,sidecar)
        readback = native_readback(cls,cfg,binding(pub/side_name),baseline_collate)
        batch_id = 'h5-recording-%s-shard-%d'%(rec['recording_id'],i)
        docs = {'sample':{'batch_id':batch_id,'anchors':[scene['anchor']]},
                'identities':[[scene['recording_id'],scene['actual_anchor_timestamp_us']]],
                'scene_manifest':{'batch_id':batch_id,'scenes':[dict(scene['source'],
                    recording_id=scene['recording_id'],actual_anchor_timestamp_us=scene['actual_anchor_timestamp_us'])]}}
        batch = {'batch_id':batch_id,'a_targets':views[i]['binding'],'model_window_frames':81,
                 'target_artifact':dict(binding(target),format='native_h5')}
        for key,value in docs.items():
            path = runtime/('%d.%s.json'%(i,key)); runtime_write(path,encoded(value),guard,limits)
            batch[key] = binding(path)
        result = evaluate(batch=batch,synthetic=False)
        bound(scene['source'])
        if (result['status']!='PASS' or result['targets_expected']!=len(scene['target_ids']) or
            result['targets_actual']!=len(scene['target_ids']) or
            any(result[k] for k in ('missing_count','unexpected_count','duplicate_identity_count','unmapped_count'))):
            raise Rejected('native in-process checker rejected recording shard')
        receipt = {'invoke_mode':'in_process','checker_source_sha':sha(Path(__file__).with_name('corrected_target_gate.py')),
                   'input_binding':request['input_binding'],'checker_batch':batch,'frozen_A_projection':views[i],
                   'result':result,'native_readback':readback,
                   'ledger_committed':False,'legacy_outputs_committed_literal_not_authority':True}
        check_name = '%d.checker.json'%i; quota.write_json(check_name,receipt)
        artifacts.append({'h5':binding(target),'sidecar':binding(pub/side_name),'checker':binding(pub/check_name),
                          'targets':len(groups),'scene_source':scene['source']})
        for tid in scene['target_ids']:
            key=(scene['recording_id'],scene['actual_anchor_timestamp_us'],tid)
            if key in expected_ids: raise Rejected('duplicate recording target')
            expected_ids.add(key)
        for tid in groups: actual_ids.add((scene['recording_id'],scene['actual_anchor_timestamp_us'],tid))
        total += len(groups); guard.authorize_remaining()
        ds.close_files(); ds._get_file.cache_clear()
    if expected_ids!=actual_ids or total!=len(expected_ids): raise Rejected('complete recording multiset mismatch')
    manifest={'schema':'autobot-h5-recording-v1','status':'PREPARED_NOT_COMMITTED',
              'recording_id':rec['recording_id'],'scenes':len(rec['scenes']),'targets':total,
              'input_binding':request['input_binding'],'artifacts':artifacts,'native_imports':imports,
              'identity_sha256':hashlib.sha256(encoded(sorted(expected_ids))).hexdigest(),
              'reader':'h5_reader.accepted_dataset; native getitem/collate; no load_data',
              's0_swap':'NOT_IMPLEMENTED; preserve frozen slot order on future consumers'}
    quota.write_json('recording.json',manifest)
    return {'manifest':binding(pub/'recording.json'),'scenes':manifest['scenes'],'targets':total,
            'identity_sha256':manifest['identity_sha256'],'checker_status':'PASS',
            'native_readback_status':'PASS','source_code_config':request['input_binding']}
