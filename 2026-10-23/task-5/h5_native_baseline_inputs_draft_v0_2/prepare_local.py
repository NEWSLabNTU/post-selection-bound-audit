"""Local metadata association/projection only. Never opens pickle, DB or scenes.
Only inputs enumerated by prior manifests and exact referenced source files.
"""
import ast
import csv
import gzip
import hashlib
import io
import json
import time
from collections import defaultdict
from pathlib import Path, PurePosixPath

ROOT=Path(__file__).resolve().parent.parent
OUT=Path(__file__).resolve().parent
OLD=ROOT/'h5_native_baseline_inputs_draft_v0_1'
CAND=ROOT/'autobot_native_baseline_h5_candidate_v0_2'
STATUS='DRAFT_NOT_EXECUTION_AUTHORIZATION'
READS=[]


def digest(raw): return hashlib.sha256(raw).hexdigest()
def encoded(value): return (json.dumps(value,ensure_ascii=True,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode('ascii')


def read(path,expected=None):
    p=Path(path).resolve()
    if not p.name.endswith(('.json','.py','.txt','.md','.csv','.csv.gz')):
        raise RuntimeError('metadata-only suffix: '+str(p))
    a=p.stat();raw=p.read_bytes();b=p.stat();sha=digest(raw)
    if (a.st_size,a.st_mtime_ns,a.st_ino)!=(b.st_size,b.st_mtime_ns,b.st_ino):raise RuntimeError('input changed')
    if expected and sha!=expected:raise RuntimeError('SHA mismatch: '+str(p))
    READS.append({'path':str(p),'sha256':sha,'bytes':len(raw),'mtime_ns':b.st_mtime_ns})
    return raw


def doc(path,expected=None):return json.loads(read(path,expected).decode('utf-8-sig'))
def put(name,value):
    p=OUT/name;p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('xb') as f:f.write(encoded(value))


def walk(value,pointer=''):
    if isinstance(value,dict):
        yield pointer,value
        for k,v in value.items():yield from walk(v,pointer+'/'+str(k).replace('~','~0').replace('/','~1'))
    elif isinstance(value,list):
        for i,v in enumerate(value):yield from walk(v,pointer+'/'+str(i))


def identity(row):return str(row['recording_id']),int(row['actual_anchor_timestamp_us'])
def flattened(reg):return [s for r in reg['recordings'] for s in r['scenes']]


def excerpt(path,selectors,expected=None):
    raw=read(path,expected);text=raw.decode('utf-8-sig');lines=text.splitlines();out=[]
    for n in ast.walk(ast.parse(text)):
        if isinstance(n,(ast.FunctionDef,ast.ClassDef)) and n.name in selectors:
            out.append({'path':str(Path(path).resolve()),'sha256':digest(raw),'name':n.name,
                'start_line':n.lineno,'end_line':n.end_lineno,
                'source':'\n'.join('%d: %s'%(i+1,lines[i]) for i in range(n.lineno-1,n.end_lineno))})
    return out


def main():
    start=time.time_ns()
    oldfiles=doc(OLD/'DELIVERY_FILES.json','a2cf0d685ad59a32be07504b5a258698ce3f8c942b26c337dfcd513e3a6a0711')
    manifest=doc(OLD/'INPUT_MANIFEST.json','6fdf66b1b7dfaa878c61cda7f84b6d32cf602150f1d100b6c4c11229dffead32')
    originals={};meta=[]
    for x in manifest['inputs']:
        raw=read(x['path'],x['sha256']);originals[x['id']]=(x,raw)
        if x['path'].endswith('.json'):meta.append((x,json.loads(raw.decode('utf-8-sig'))))
    train=doc(OLD/'PARTIAL_REGISTRY_TRAIN.json','c172d20eddba9d97d8512e0b9d7c876c79590fe27d4f548cac579b28c079497f')
    dev=doc(OLD/'PARTIAL_REGISTRY_DEV.json','1582b7942f2cbe4f244ca92ebefd9dfd06cd5154552999e3256399c1300aaed4')
    tr=flattened(train);dv=flattened(dev);first=[s for s in tr if s['batch_id']=='train-s02-batch-0001']
    missing={identity(s):s for s in first if s['source']['path'] is None}
    explicit=defaultdict(list);conflicts=[]
    for x,j in meta:
        for ptr,r in walk(j):
            if {'recording_id','actual_anchor_timestamp_us'}<=r.keys():
                try:key=identity(r)
                except (ValueError,TypeError):continue
                if key not in missing:continue
                # Only a same-object exact identity+source binding counts as a new
                # association. No positional propagation or fabricated filename.
                token=r.get('scenario_id',r.get('start_token'))
                source=r.get('source') if isinstance(r.get('source'),dict) else r
                path=source.get('path');sha=source.get('sha256')
                if token or path or sha:
                    explicit[key].append({'input_id':x['id'],'pointer':ptr,'scenario_id':token,
                                          'source':{'path':path,'sha256':sha}})
    index=json.loads(originals['I066'][1]);arts={r['path']:r for r in index['artifacts']}
    joins=[];unresolved=[]
    for key,s in missing.items():
        candidates=explicit[key];good=[]
        for c in candidates:
            src=c['source'];path=src['path']
            if type(c['scenario_id']) is str and path in arts and src['sha256']==arts[path]['sha256']:
                good.append(c)
        vals={(c['scenario_id'],c['source']['path'],c['source']['sha256']) for c in good}
        if len(vals)==1:
            token,path,sha=next(iter(vals));s['scenario_id']=token;s['source']={'path':path,'sha256':sha}
            s['evidence']+=good;joins.append({'identity':list(key),'matches':good})
        else:
            if len(vals)>1:conflicts.append({'identity':list(key),'matches':good})
            unresolved.append({'identity':list(key),'available_explicit_rows':candidates,
                'missing':'same-object anchor + scenario token + indexed source path/SHA association'})
    paths=[s['source']['path'] for s in first if s['source']['path']]
    if len(paths)!=len(set(paths)):raise RuntimeError('association not one-to-one')
    # Dev has explicit start token/anchor rows but not per-scene hashes or target IDs.
    cb=json.loads(originals['I049'][1]);cbmap={identity(r):r for r in cb['rows']}
    if len(cbmap)!=len(cb['rows']):raise RuntimeError('duplicate dev cbound identity')
    if set(cbmap)!={identity(s) for s in dv}:raise RuntimeError('dev identity coverage changed')
    for s in dv:
        if s['registered_start_token']!=cbmap[identity(s)]['start_token']:raise RuntimeError('dev token changed')
    # Preserve accepted sample associations and all historic boundary references.
    for reg in (train,dev):
        reg['status']=STATUS;reg['source_manifest']={'path':str(OLD/'INPUT_MANIFEST.json'),
            'sha256':'6fdf66b1b7dfaa878c61cda7f84b6d32cf602150f1d100b6c4c11229dffead32'}
    train['summary']['source_path_covered_anchors']=sum(s['source']['path'] is not None for s in tr)
    train['summary']['source_sha_covered_anchors']=sum(s['source']['sha256'] is not None for s in tr)
    train['summary']['source_sha_anchor_coverage']=train['summary']['source_sha_covered_anchors']/len(tr)
    put('PARTIAL_REGISTRY_TRAIN.json',train);put('PARTIAL_REGISTRY_DEV.json',dev)
    put('ASSOCIATION_EVIDENCE.json',{'status':STATUS,'rule':'explicit equality only; no order/filename inference',
        'new_joins':joins,'unresolved_first_batch':unresolved,'conflicts':conflicts,
        'prior_8_sample_joins':'preserved as historical evidence, not newly inferred',
        'dev_anchor_to_start_token_verified':len(cbmap),'dev_target_ids_present':False})

    # Project A once by recording, unchanged strings and exact CSV physical row.
    ax,raw=originals['I062'];a=csv.DictReader(io.StringIO(gzip.decompress(raw).decode('utf-8-sig'),newline=''))
    headers=a.fieldnames;groups=defaultdict(list);seen=set();triples=set();target_count=0
    trmap={identity(s):s for s in tr}
    for line,row in enumerate(a,2):
        key=identity(row);ids=json.loads(row['eligible_vehicle_track_ids_json'])
        if key in seen or key not in trmap:raise RuntimeError('A duplicate/extra anchor')
        if ids!=trmap[key]['target_ids'] or len(ids)!=int(row['eligible_vehicle_target_count']):raise RuntimeError('A target changed')
        seen.add(key);target_count+=len(ids)
        for tid in ids:
            t=key+(tid,)
            if t in triples:raise RuntimeError('duplicate target identity')
            triples.add(t)
        groups[key[0]].append({'csv_physical_row':line,'identity':list(key),
                              'row_sha256':digest(encoded(row)),'row':row})
    if seen!=set(trmap):raise RuntimeError('A missing anchor')
    projections=[]
    for number,(rid,rows) in enumerate(sorted(groups.items())):
        name='A_BY_RECORDING/%04d.json'%number
        item={'schema':'unchanged-A-rows-by-recording-v1','status':STATUS,'source_A':
            {'path':ax['path'],'sha256':ax['sha256']},'headers':headers,'recording_id':rid,'rows':rows,
            'row_count':len(rows),'targets':sum(int(r['row']['eligible_vehicle_target_count']) for r in rows)}
        put(name,item);projections.append({'recording_id':rid,'path':name,'sha256':digest(encoded(item)),
                                         'anchors':item['row_count'],'targets':item['targets']})
    put('A_PROJECTIONS.json',{'status':STATUS,'source_A':{'path':ax['path'],'sha256':ax['sha256']},
        'row_encoding':'ASCII canonical sorted compact JSON plus LF; no row/value normalization',
        'headers':headers,'projections':projections,'connected_to_writer':False})

    # Index pickle references only, never open or deserialize them. Presence
    # lookup is bounded to returned/deployment maps and exact adjacent locations.
    dep=json.loads(originals['I003'][1]);rb=json.loads(originals['I001'][1]);recon=json.loads(originals['I089'][1])
    pickle_refs=[]
    for r in index['artifacts']:
        if PurePosixPath(r['path']).name in ('dataset_summary.pkl','dataset_mapping.pkl'):
            pickle_refs.append(dict(r,scope='batch1',evidence={'input_id':'I066','field':'artifacts'}))
    for name,sha in recon['outputs']['hashes'].items():
        if name.endswith('.pkl'):pickle_refs.append({'path':recon['outputs']['root']+'/'+name,'sha256':sha,
            'scope':'dev','evidence':{'input_id':'I089','field':'outputs/hashes/'+name}})
    known=[]
    for r in rb['records']+rb['reuse']:
        if r.get('local_path'):known.append({'path':r['path'],'sha256':r.get('sha256'),'local':r['local_path']})
    for r in dep['files']:known.append({'path':r.get('destination'),'sha256':r['sha256'],'local':r['source']})
    for r in pickle_refs:
        matches=[x for x in known if x['path']==r['path'] and x['sha256']==r['sha256']]
        r['registered_local_copies']=[]
        for x in matches:
            p=Path(x['local']);p=p if p.is_absolute() else ROOT/'readonly_h5_inputs_and_filelock_20261026'/p
            r['registered_local_copies'].append({'path':str(p),'exists':p.is_file(),
                'sha_rechecked_this_turn':False})
        # Explicit local acquisition folders, not recursive data-tree searches.
        exact=[]
        if r['scope']=='batch1':
            folder=Path(originals['I066'][0]['path']).parent
            exact=[folder/PurePosixPath(r['path']).name,folder.parent/PurePosixPath(r['path']).name]
        else:exact=[Path(originals['I089'][0]['path']).parent/PurePosixPath(r['path']).name]
        mirror=ROOT/'readonly_h5_inputs_and_filelock_20261026/originals'/r['path'].split('/unitraj_av2_v1/',1)[1]
        exact.append(mirror)
        r['exact_local_path_checks']=[{'path':str(p),'exists':p.is_file()} for p in exact]
        r['local_complete_copy_confirmed']=False
        r['presence_scope']='only registered readback/deployment maps and listed exact paths; not whole computer'
        r['content_read_or_unpickled']=False
        r['required_fields_to_inspect_if_separately_authorized']=(
            ['scenario key/file identifier -> relative scenario path (exact mapping)'] if r['path'].endswith('mapping.pkl') else
            ['scenario key/file identifier','metadata recording_id and actual anchor timestamp or token',
             'per-scene target-ID semantics if actually stored; cannot infer native-filtered targets from counts'])
        r['will_supply_all_missing_fields']='UNKNOWN; per-scene SHA may still be absent'
    put('PICKLE_REFERENCE_GAPS.json',{'status':STATUS,'items':pickle_refs})

    # Whole functions, exact source hashes and line numbers. ast.parse only.
    efficiency=[]
    for name,selectors in [('h5_native.py',{'checker_rows','build_recording'}),
        ('h5_identity.py',{'fingerprint','NativeIdentity','verify_target'}),('h5_reader.py',{'native_readback'})]:
        efficiency.extend(excerpt(CAND/name,selectors))
    runtime=excerpt(originals['I112'][0]['path'],{'authorize_write','hold','close_held','commit'},originals['I112'][0]['sha256'])
    runtime+=excerpt(CAND/'runtime_contract.py',{'RuntimeGuard'})
    runtime+=excerpt(CAND/'h5_bounded.py',{'WorkerLedger'})
    for name,rows in [('EFFICIENCY_SOURCE_EXCERPTS.json',efficiency),('RUNTIME_SOURCE_EXCERPTS.json',runtime)]:
        put(name,{'status':STATUS,'execution_performed':False,'excerpts':rows})
        p=OUT/name.replace('.json','.txt')
        with p.open('xb') as f:f.write(('\n\n'.join(x['path']+'\nSHA256 '+x['sha256']+'\n'+x['source'] for x in rows)+'\n').encode('utf-8'))
    put('EFFICIENCY_DEPENDENCIES.json',{'status':STATUS,'SDK_run':False,
        'same_scene_processing':[
            {'input':'registered scene source after SHA check; unchanged config','call':'ds.postprocess(ds.process(ds.preprocess(original)))',
             'outputs':['baseline_records[target_id] -> fingerprint(record)','baseline_collate[target_id] -> fingerprint(native collate B1)']},
            {'input':'same registered source via one-source tuple; unchanged config','call':'with NativeIdentity: ds.process_data_chunk(i)',
             'outputs':['native H5 and returned index','observer.post_records','actual topk/filtered identity/slots/center evidence']}],
        'consumers':['observer.post_records == baseline_records','native_readback fingerprint == sidecar fingerprint',
                     'native_readback collate fingerprint == baseline_collate','sidecar identity and six agent-axis selection checks'],
        'A_scan':'checker_rows reads full A once per recording, emits one bounded checker view per scene',
        'projection_prepared_only':True,'scientific_checks_removed':False,
        'existing_fingerprint_observer_runtime_artifacts':'NOT_RUN for persistent H5 candidate; only source contract exists',
        'historical_diagnostic_results_reused_as_H5_measurement':False})
    summary={'status':STATUS,'train':{'recordings':len(groups),'anchors':len(seen),'targets':target_count,
        'source_associated_before':67741,'source_associated_after':sum(bool(s['source']['sha256']) for s in tr),
        'first_batch_new_joins':len(joins),'first_batch_unresolved':len(unresolved)},
        'dev':{'recordings':len(dev['recordings']),'anchors':len(dv),'targets':None,
               'explicit_anchor_start_token':len(cbmap),'per_scene_path_sha':0},
        'association_conflicts':len(conflicts),'projection_files':len(projections),
        'production_authorized':False,'elapsed_ns':time.time_ns()-start}
    put('SUMMARY.json',summary)
    for x in READS:
        if digest(Path(x['path']).read_bytes())!=x['sha256']:raise RuntimeError('source changed at end')
    put('INPUT_MANIFEST.json',{'status':STATUS,'reads':READS,'all_read_inputs_unchanged':True,
        'pickles_scenes_databases_opened':False,'no_network':True})
    print(json.dumps(summary,ensure_ascii=True,sort_keys=True))


if __name__=='__main__':main()
