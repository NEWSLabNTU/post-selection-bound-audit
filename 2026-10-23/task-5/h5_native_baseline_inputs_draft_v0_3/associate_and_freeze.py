"""Use only successful mapping JSON plus existing JSON/CSV evidence. No pickle."""
import ast,csv,difflib,gzip,hashlib,io,json,time
from pathlib import Path,PurePosixPath
OUT=Path(__file__).resolve().parent;ROOT=OUT.parent
READ=ROOT/'readonly_h5_four_indices_20261027';PRIOR=ROOT/'h5_native_baseline_inputs_draft_v0_2'
EVIDENCE=[]
def sha(raw):return hashlib.sha256(raw).hexdigest()
def read(path,expected=None):
    p=Path(path);raw=p.read_bytes();h=sha(raw)
    if expected and h!=expected:raise RuntimeError('source changed '+str(p))
    EVIDENCE.append({'path':str(p.resolve()),'sha256':h,'bytes':len(raw)});return raw
def doc(p,h=None):return json.loads(read(p,h).decode('utf-8-sig'))
def put(name,obj):
    raw=obj if isinstance(obj,bytes) else (json.dumps(obj,ensure_ascii=True,indent=2,allow_nan=False)+'\n').encode('ascii')
    with (OUT/name).open('xb') as f:f.write(raw)
def ident(row):return row['recording_id'],int(row['actual_anchor_timestamp_us'])
def main():
    verification=doc(OUT/'ORIGINAL_VERIFICATION.json');execution=doc(OUT/'EXECUTION.json')
    results=[doc(OUT/('index_%d_result.json'%i)) for i in range(4)]
    # Failed summary export is terminal for this turn. No retry or alternate parser.
    assert [r['status'] for r in results]==['STOPPED','PARSED_RESTRICTED','STOPPED','PARSED_RESTRICTED']
    source=doc(ROOT/'h5_native_baseline_inputs_draft_v0_1/INPUT_MANIFEST.json','6fdf66b1b7dfaa878c61cda7f84b6d32cf602150f1d100b6c4c11229dffead32')
    byid={r['id']:r for r in source['inputs']}
    originals={}
    for key in ('I049','I062','I066','I088'):
        r=byid[key];originals[key]=read(r['path'],r['sha256'])
    index=json.loads(originals['I066']);arts={r['path']:r for r in index['artifacts']}
    cb=json.loads(originals['I049']);cbmap={ident(r):r for r in cb['rows']}
    train=doc(PRIOR/'PARTIAL_REGISTRY_TRAIN.json');dev=doc(PRIOR/'PARTIAL_REGISTRY_DEV.json')
    tr=[s for r in train['recordings'] for s in r['scenes']];dv=[s for r in dev['recordings'] for s in r['scenes']]
    a=csv.DictReader(io.StringIO(gzip.decompress(originals['I062']).decode('utf-8-sig'),newline=''))
    a_headers=a.fieldnames;amap={};a_targets=0
    for line,row in enumerate(a,2):
        key=ident(row)
        if key in amap:raise RuntimeError('A identity duplicated')
        ids=json.loads(row['eligible_vehicle_track_ids_json'])
        if len(ids)!=len(set(ids)) or len(ids)!=int(row['eligible_vehicle_target_count']):raise RuntimeError('A target mismatch')
        amap[key]={'line':line,'row':row};a_targets+=len(ids)
    if set(amap)!={ident(s) for s in tr}:raise RuntimeError('A identity closure')
    for s in tr:
        if json.loads(amap[ident(s)]['row']['eligible_vehicle_track_ids_json'])!=s['target_ids']:raise RuntimeError('prior target set differs')
    b=csv.DictReader(io.StringIO(originals['I088'].decode('utf-8-sig'),newline=''));b_headers=b.fieldnames;bmap={}
    for line,row in enumerate(b,2):
        key=ident(row)
        if key in bmap:raise RuntimeError('B duplicate identity')
        bmap[key]={'line':line,'row':row}
    if set(bmap)!=set(cbmap) or set(bmap)!={ident(s) for s in dv}:raise RuntimeError('B/cbound identity closure')
    mappings=[];conflicts=[];existing_confirmation=[]
    for i,split in ((1,'train'),(3,'dev')):
        mapping=doc(OUT/('index_%d_metadata.json'%i));r=results[i]
        root=PurePosixPath(r['source']).parent;seen=set();boundrows=[]
        for key,directory in mapping.items():
            if type(key) is not str or type(directory) is not str or PurePosixPath(key).name!=key or PurePosixPath(directory).is_absolute() or '..' in PurePosixPath(directory).parts:
                raise RuntimeError('mapping relative-path schema')
            path=str(root/directory/key)
            if path in seen:conflicts.append({'split':split,'path':path,'reason':'mapping duplicate destination'})
            seen.add(path);old=arts.get(path) if split=='train' else None
            boundrows.append({'mapping_key':key,'mapping_directory':directory,'source_path_from_mapping_parts':path,
               'source_sha256_from_existing_index':old['sha256'] if old else None,
               'scenario_token':None,'recording_id':None,'anchor_timestamp_us':None,
               'note':'mapping has filename and directory only; no token parsed from filename; no scene opened'})
        if split=='train':
            bp={x['source_path_from_mapping_parts']:x for x in boundrows}
            for s in tr:
                if s['batch_id']=='train-s02-batch-0001' and s['source']['path'] in bp:
                    item=bp[s['source']['path']]
                    if item['source_sha256_from_existing_index']!=s['source']['sha256']:conflicts.append({'identity':ident(s),'reason':'existing sample SHA mismatch'})
                    else:existing_confirmation.append({'identity':ident(s),'source':s['source'],'mapping_key':item['mapping_key'],
                        'existing_A_csv_row':amap[ident(s)]['line'],'new_anchor_join':False})
        mappings.append({'split':split,'index_sha256':r['sha256'],'mapping_rows':len(mapping),'paths_unique':len(seen),
          'existing_scene_sha_matches':sum(x['source_sha256_from_existing_index'] is not None for x in boundrows),'rows':boundrows})
    put('MAPPING_SOURCE_BINDINGS.json',{'mappings':mappings,'existing_anchor_confirmations':existing_confirmation,'conflicts':conflicts})
    for reg,name in ((train,'TRAIN'),(dev,'DEV')):
        reg['status']='DRAFT_NOT_EXECUTION_AUTHORIZATION'
        reg['current_index_parse_evidence']={'mapping_status':'PARSED_RESTRICTED','summary_status':'STOPPED_AT_METADATA_EXPORT_SET',
             'directory':str(OUT),'new_anchor_associations':0,'source_rows_unchanged':True,'production_authorized':False}
        put('PARTIAL_REGISTRY_'+name+'.json',reg)
    summary={'status':'PARTIAL_MAPPING_ONLY_SUMMARY_EXPORT_STOPPED','production_authorized':False,'new_anchor_joins':0,
       'train':{'recordings':len(train['recordings']),'anchors':len(tr),'A_registered_targets':a_targets,
          'source_path_sha_coverage':sum(bool(s['source']['path'] and s['source']['sha256']) for s in tr),
          'first_batch_unresolved':sum(s['batch_id']=='train-s02-batch-0001' and s['source']['path'] is None for s in tr)},
       'dev':{'recordings':len(dev['recordings']),'anchors':len(dv),'B_cbound_identity_matches':len(cbmap),
          'source_path_sha_coverage':sum(bool(s['source']['path'] and s['source']['sha256']) for s in dv),'target_ids':None,'target_count':None},
       'mappings':[{'split':m['split'],'rows':m['mapping_rows'],'unique_paths':m['paths_unique'],'existing_scene_sha_matches':m['existing_scene_sha_matches']} for m in mappings],
       'already_known_train_sample_bindings_confirmed':len(existing_confirmation),'mapping_conflicts':conflicts,
       'summary_identity_conflicts':'NOT_EVALUATED_EXPORT_FAILED','A_headers':a_headers,'B_headers':b_headers,
       'target_semantics':'existing A eligibility expectation only; no native filtering or target recovery from summaries performed',
       'failures':[{'file_index':i,'error':results[i]['error'],'stage':'metadata() after Restricted.load returned; no summary metadata file emitted'} for i in (0,2)]}
    put('SUMMARY.json',summary)
    # Budget source is read-only. Extract exact full requested functions with lines.
    fp=ROOT/'autobot_native_baseline_h5_candidate_v0_3/future_obligations.py';body=read(fp,'e148a8b3d4b2e8bf6b8bfe2350b274cdad6147c877c40072a18f88eedee6578b').decode('utf-8');lines=body.splitlines();fragments=[]
    for node in ast.walk(ast.parse(body)):
        if isinstance(node,ast.FunctionDef) and node.name in ('scope_names','h5_ids','validate_documents','forecast','reserved','control_reserved'):
            fragments.append({'name':node.name,'start_line':node.lineno,'end_line':node.end_lineno,'source':'\n'.join('%d: %s'%(j+1,lines[j]) for j in range(node.lineno-1,node.end_lineno))})
    scopepath=fp.parent/'FUTURE_SCOPE_DRAFT.json';scope=doc(scopepath,'2d6eb08ed1d9801e834ab0a45437242ab39e4dbe0f011505d91642c39198d102')
    keyscope={k:scope[k] for k in ('schema','complete','status','stage_budgets','stage_budget_evidence')}
    keyscope['scopes']=[{k:v for k,v in g.items() if k not in ('recording_ids','task_ids')}|{'recording_count':len(g['recording_ids']) if g.get('recording_ids') is not None else None,
       'task_count':len(g['task_ids']) if g.get('task_ids') is not None else None,'task_ids_first_last':g['task_ids'][:2]+g['task_ids'][-2:] if g.get('task_ids') else g.get('task_ids')} for g in scope['scopes']]
    put('BUDGET_EXCERPTS.json',{'source':str(fp),'sha256':sha(body.encode()),'fragments':fragments,'scope_structure_projection_not_full_json':keyscope})
    put('INPUT_MANIFEST.json',{'files_read':EVIDENCE,'scene_or_database_reads':0,'sdk_imports':0,'network_actions':0})
    before=(READ/'parse_restricted.py').read_text(encoding='utf-8').splitlines(True);after=(OUT/'restricted_indices.py').read_text(encoding='utf-8').splitlines(True)
    diff=''.join(difflib.unified_diff(before,after,fromfile='prior/parse_restricted.py',tofile='new/restricted_indices.py'))
    for name in ('run_local.py','associate_and_freeze.py'):
        diff+=''.join(difflib.unified_diff([], (OUT/name).read_text(encoding='utf-8').splitlines(True),fromfile='/dev/null',tofile='new/'+name))
    put('FINAL.diff',diff.encode('utf-8'))
    unchanged=[]
    for r in verification['manifests']:
        p=ROOT/r['root']/'FILES.json'
        if sha(p.read_bytes())!=r['manifest_sha256']:raise RuntimeError('original manifest changed at end')
        for rel,h in json.loads(p.read_text(encoding='utf-8'))['files'].items():
            if sha((p.parent/rel).read_bytes())!=h:raise RuntimeError('original file changed at end')
        unchanged.append(r)
    put('FINAL_ORIGINALS_UNCHANGED.json',{'manifests':unchanged,'parser_sha_before':execution['parser_before'],
       'parser_sha_after':sha((OUT/'restricted_indices.py').read_bytes()),'no_repeat_after_summary_failure':True})
    put('FILES.json',{'files':{p.name:{'sha256':sha(p.read_bytes()),'bytes':p.stat().st_size} for p in sorted(OUT.iterdir()) if p.is_file() and p.name!='FILES.json'}})
    print(json.dumps({'summary':summary,'FILES_sha256':sha((OUT/'FILES.json').read_bytes()),'FINAL_diff_sha256':sha((OUT/'FINAL.diff').read_bytes())},ensure_ascii=True))
if __name__=='__main__':main()
