"""CL v0.51 step B: classify every batch 2-6 recording from the read-only stream; write REBINDING_REGISTRY.json.
No original record is rewritten; this is a D-side registration, not the C approval registry."""
import glob,hashlib,json
from pathlib import Path
HERE=Path(__file__).resolve().parent;BASE=HERE.parent.parent
COL=HERE/'collect'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
rows=[];where={}
for f in sorted(COL.glob('stream-*.jsonl')):
    for i,l in enumerate(f.read_text(encoding='utf-8').splitlines()):
        d=json.loads(l);rows.append(d)
        if d['kind']=='recording':where[(d['batch_id'],d['ordinal'])]=f'{f.name}:{i+1}'
final=json.loads((HERE/'prod_after/RESULT.json').read_text(encoding='utf-8'))  # collector POSTAMBLE refused by its own hook; separate closing summary
batches={d['batch_id']:d for d in rows if d['kind']=='batch'}
indexes={d['batch_id']:d for d in rows if d['kind']=='index'}
recs=[d for d in rows if d['kind']=='recording'];scenes=[d for d in rows if d['kind']=='scene']
# v0.33 batch-6 scene SHAs (prompt: use directly)
v33={}
for f in sorted((BASE/'task_D_v0_33_index_recovery_integration/readonly_evidence').glob('scenes-*.jsonl')):
    for l in f.read_text(encoding='utf-8').splitlines():
        d=json.loads(l);v33[(d['recording_id'],int(d['actual_anchor_timestamp_us']))]=d
assert len(v33)==3532
by_rec={}
for s in scenes:by_rec.setdefault((s['batch_id'],s['recording_ordinal']),[]).append(s)
registry=[];counts={1:0,2:0,3:0}
for r in recs:
    bid=r['batch_id'];n=int(bid[-4:]);sc=by_rec[(bid,r['ordinal'])]
    art=r['artifact'] or {};res=r['reservation'] or {}
    commit_ns=(r['ledger']['committed_events'] or [{}])[0].get('unix_ns')
    manifest_ok=all(x['pass_manifest'] for x in sc) and len(sc)==r['scenes']==r['scene_files']
    if n<=5:
        ind=indexes[bid];index_ok=all(x['pass_index'] is True for x in sc)
        prov={'source':'committed batch index scene_manifest.json','index_committed_tree_match':ind.get('committed_tree_match'),
              'index_committed_alloc_match':ind.get('committed_alloc_match'),'all_scene_sha_equal_index_rows':index_ok}
        orig_ok=manifest_ok and index_ok and ind.get('committed_tree_match') is True
    else:
        m=[v33.get((x['recording_id'],x['actual_anchor_timestamp_us'])) for x in sc]
        v33_ok=all(v is not None and v['expected_sha256']==x['actual_sha256']==x['manifest_sha256'] and v['pass'] for v,x in zip(m,sc))
        prov={'source':'D v0.33 per-scene SHA capture (2026-10-24, post-exit; 3532/3532 PASS) as instructed; partial index is HELD/uncommitted',
              'all_scene_sha_equal_v0_33':v33_ok,'all_scene_sha_equal_partial_index_rows':all(x['pass_index'] is True for x in sc)}
        orig_ok=manifest_ok and v33_ok
    tree,alloc=r['tree_match'],r['alloc_match']
    order_ok=r['identity_order_matches_sublist'] and r['summary_mapping_order_ok'] and r['mapping_all_scenarios']
    after=[x for x in r['dirs'] if commit_ns and x['ctime_ns']>commit_ns]
    after_files=[k for k,v in r['nonscene_files'].items() if commit_ns and v['ctime_ns']>commit_ns]
    nonruntime=sorted(k for k in r['nonscene_files'] if not k.startswith('.runtime/'))
    entry={'batch_id':bid,'batch_ordinal':n,'recording_ordinal':r['ordinal'],'recording_id':r['recording_id'],'task_id':r['task_id'],
      'token':res.get('token'),'artifact_id':art.get('artifact_id'),'output_root':r['root'],
      'committed_bytes':r['committed_bytes'],'current_allocated_bytes':r['current_allocated'],'allocated_decrease_bytes':r['alloc_decrease'],
      'committed_tree_sha256':r['committed_tree_sha256'],'current_tree_sha256':r['current_tree_sha256'],
      'scenes':r['scenes'],'scene_sha_equal_recording_manifest':manifest_ok,'original_scene_sha_provenance':prov,
      'identity_order_and_summary_mapping_key_order_ok':order_ok,'unstable_files_during_read':r['unstable_files'],
      'nonscene_files':{k:{x:v[x] for x in ('sha256','size','alloc','mtime_ns','ctime_ns')} for k,v in r['nonscene_files'].items()},
      'nonruntime_nonscene_files':nonruntime,'entries_changed_after_commit_by_ctime':{'dirs':after,'files':after_files},
      'commit_unix_ns':commit_ns,'evidence':{'stream_line':where[(bid,r['ordinal'])]},
      'original_records':'UNCHANGED: ledger reservation/artifact/commit event and prior PASS kept as-is; this registry does not rewrite them'}
    if orig_ok and tree and alloc and order_ok:
        cat=1;entry['category']='1_PROVEN_BY_ORIGINAL_SCENE_HASH_AND_WHOLE_TREE'
    elif orig_ok and order_ok and not tree:
        cat=2;entry['category']='2_SCENES_EQUAL_WHOLE_TREE_DIFFERS'
        entry['known_differences']={'allocated_decrease_bytes':r['alloc_decrease'],'runtime_entries_ctime_after_commit':after,
            'current_runtime_files':{k:v for k,v in entry['nonscene_files'].items() if k.startswith('.runtime/')},
            'mechanism_evidence':'D v0.37 isolated reproduction: torch.distributed.nn.jit.instantiator TemporaryDirectory atexit cleanup under first-recording .runtime/tmp (2,355 B file + 4,096 B dir)'}
        entry['semantic_review_scope']=['C published_revalidation: every published scene SHA vs original expectation, frozen identity/order, summary-vs-scene metadata nested semantics, summary/mapping key order, manifest fixed fields/list/dispatch context',
            'exact CURRENT whole tree (including .runtime) pinned; no wildcard runtime exclusion','metadata files compared with v0.36 post-exit observation (not a commit baseline)']
        entry['category_3_gaps']=['commit-time per-file auxiliary inventory never recorded: removed .runtime file names/bytes/hashes unrecoverable from existing records',
            'commit-time SHA of dataset_summary.pkl/dataset_mapping.pkl/production_manifest.json not individually recorded (only post-exit observations)']+(
            ['batch 6 has no committed index: original scene SHA expectations rest on the post-exit v0.33 capture and the uncommitted HELD partial index'] if n==6 else [])
    else:
        cat=3;entry['category']='3_MISSING_BASELINE_OR_UNEXPLAINED'
        entry['reasons']={'original_scene_sha_ok':orig_ok,'tree_match':tree,'alloc_match':alloc,'order_ok':order_ok}
    counts[cat]+=1;registry.append(entry)
idx=[{'batch_id':b,'root':d['root'],'exists':d.get('exists',True),'committed_tree_match':d.get('committed_tree_match'),
      'committed_alloc_match':d.get('committed_alloc_match'),'state':[x['state'] for x in d['ledger']['reservations']],
      'reserved':[x['reserved_bytes'] for x in d['ledger']['reservations']],'actual':[x['actual_written_bytes'] for x in d['ledger']['reservations']],
      'files':sorted(d.get('files',{}))} for b,d in indexes.items()]
out={'schema':'cl51-d-rebinding-registry-v1','scope':'D-side registration of batch 2-6 committed recordings; NOT the C approval registry; NOT production authority',
  'production_authorized':False,'generated_from':{'stream_chunks':{f.name:sha(f) for f in sorted(COL.glob('stream-*.jsonl'))},'collector_run_meta':json.loads((COL/'RUN_META.json').read_text()),'closing_summary':sha(HERE/'prod_after/RESULT.json'),
     'production_business_sha256_closing':final['prod_before']['business_sha256'],'production_business_sha256_step_A_before_B':'53ea93eac51f2bce94bf5f18703c3793e30809489f00034707a09cbc29ecb771'},
  'totals':{'recordings':len(registry),'scenes':len(scenes),'category_counts':{'1':counts[1],'2':counts[2],'3':counts[3]},
     'scene_sha_mismatch_vs_manifest':sum(not x['pass_manifest'] for x in scenes),
     'batch6_scene_sha_vs_v0_33_mismatch':sum(1 for x in scenes if x['batch_id'].endswith('0006') and v33[(x['recording_id'],x['actual_anchor_timestamp_us'])]['expected_sha256']!=x['actual_sha256'])},
  'batch_indexes':idx,'entries':registry,
  'data_rule_note':'Raw scene files and identity bindings are retained; no rewrite/reorder/reconversion. Scene-dict key-order impact on model inputs remains an UNRESOLVED gate before H5/training; nothing here marks it excluded or harmless.'}
(HERE/'REBINDING_REGISTRY.json').write_text(json.dumps(out,indent=2,ensure_ascii=False),encoding='utf-8')
print(json.dumps(out['totals'],indent=1));print(json.dumps(idx,indent=1)[:3000])
for e in registry:
    if e['category'][0]!='1':print(e['batch_id'],e['recording_ordinal'],e['category'],e.get('reasons'),e['allocated_decrease_bytes'])
