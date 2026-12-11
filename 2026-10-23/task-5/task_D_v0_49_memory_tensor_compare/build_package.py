"""Local deterministic package/config generation, no server access."""
import ast,hashlib,json,shutil,sys
from pathlib import Path
HERE=Path(__file__).resolve().parent;BASE=HERE.parent
C=Path(r'D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_C_v1_10_3\code')
sys.path.insert(0,str(C))
from reservation_semantics_v1 import reservation_for_logical_limit
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def write(p,v):
    with Path(p).open('x',encoding='utf-8') as f:json.dump(v,f,indent=2,ensure_ascii=False)
def main():
    pkg=HERE/'package_v2';pkg.mkdir();(pkg/'C').mkdir()
    cnames=['cross_stage_ledger.py','ledger_client.py','native_h5_ledger_adapter.py','reservation_semantics_v1.py','runtime_contract.py','sync_font_discovery.py']
    for n in cnames:shutil.copyfile(C/n,pkg/'C'/n)
    for n in ['exact_inputs.py','native_memory.py','compare_worker.py','run_comparison.py']:shutil.copyfile(HERE/n,pkg/n)
    v47=BASE/'task_D_v0_47_scene_structure_readonly';v48=BASE/'task_D_v0_48_streaming_feasibility'
    assert sha(v47/'PAIR_RESULTS.jsonl')=='ad098804a7e803823af6ebd6452bcea544663525acf46e35bdee00342c2551f4'
    assert sha(v47/'A_TARGETS_VERIFICATION.json')=='5f49bb173b3f417528b262b7714df1083ed7fbad7ba5f6930a36e4e2306b3950'
    targets=json.loads((v47/'A_TARGETS_VERIFICATION.json').read_text(encoding='utf-8'))
    amap={(a['recording_id'],a['actual_anchor_timestamp_us']):a for a in targets['anchors']}
    pairs=[]
    for line in (v47/'PAIR_RESULTS.jsonl').read_text(encoding='utf-8').splitlines():
        r=json.loads(line);a=amap[tuple(r['identity'])]
        assert r['comparison']['deep_content_equal_ignoring_dict_order'] and a['actual_anchor_token']==r['actual_anchor_token']
        pairs.append({'identity':r['identity'],'scenario_id':r['scenario_id'],'actual_anchor_token':r['actual_anchor_token'],
                      'old':{k:r['old_file'][k] for k in ('path','sha256')},'new':{k:r['new_file'][k] for k in ('path','sha256')},
                      'targets':a['target_ids'],'ego_target_present':a['ego_target_present']})
    assert len(pairs)==151 and sum(len(r['targets']) for r in pairs)==1463
    write(pkg/'pairs.json',pairs)
    for model in ('autobot','wayformer'):shutil.copyfile(v47/(model+'_read_config.json'),pkg/(model+'_read_config.json'))
    font=json.loads((BASE/'task_D_v0_46_c1103_final_isolated_acceptance/package/font_discovery_policy.json').read_text())
    pre=json.loads((HERE/'PREFLIGHT.json').read_text())
    for role,key in [('subprocess','subprocess_module'),('font_manager','font_manager')]:
        s=next(x for x in pre['sources'] if x['role']==role);font[key]={k:s[k] for k in ('path','sha256')}
    write(pkg/'font_policy.json',font)
    tree=ast.parse((HERE/'subprocess.py.source').read_text(encoding='utf-8'))
    calls=[n for n in ast.walk(tree) if isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute) and n.func.attr=='fork_exec']
    assert len(calls)==1 and len(calls[0].args)==21 and not calls[0].keywords
    sources=json.loads((v48/'SOURCE_BINDINGS.json').read_text())['sources']
    assert all(x['kind']=='source' for x in sources)
    unitraj=next(x['path'].split('/unitraj/')[0] for x in sources if x['relative_path']=='unitraj/datasets/base_dataset.py')
    unit=8*1024**2;sizing=reservation_for_logical_limit(logical_limit_bytes=unit).reservation_bytes
    per={'file_logical_limit':unit,'publish_files':4,'publish_reservation':4*sizing+4096,
         'runtime_files':8,'runtime_directories_including_root':17,'runtime_reservation':8*sizing+17*4096}
    plan={'schema':'d49-native-memory-input-comparison-v1','production_authorized':False,'unitraj_root':unitraj,
        'external_sources':[{k:x[k] for k in ('path','sha256')} for x in sources],
        'font_policy':{'path':'/mnt/disk1/thsxw/unitraj_av2_v1/isolation/d49_mem_a1/pkg/font_policy.json','sha256':sha(pkg/'font_policy.json')},'font_guard_compatibility':{'fork_exec_args':21,'line':calls[0].lineno,'source_sha256':sha(HERE/'subprocess.py.source')},
        'source_pairs_sha256':sha(pkg/'pairs.json'),'a_sha256':targets['verified_a_sha256'],
        'read_configs':{m:sha(pkg/(m+'_read_config.json')) for m in ('autobot','wayformer')},
        'per_phase':per,'phases':['compatibility','comparison'],
        'persistent_logical_totals':{'reports':64*1024**2,'runtime':128*1024**2,'code_identity':64*1024**2,'fixed':16*1024**2},
        'total_reports_reserved':2*per['publish_reservation'],'total_runtime_reserved':2*per['runtime_reservation'],
        'memory_h5_each':512*1024**2,'memory_h5_both':1024**3,'rlimit_as':16*1024**3,'comparison_timeout_seconds':3600,
        'batch_size':1,'threads':1,'worker':1,'scene_pairs':151,'targets_per_model':1463,
        'difference_policy':'finish current scene for both models then stop, branch3; no recovery',
        'endpoint':'native __getitem__ and collate_fn complete outputs only',
        'maps':'not consumed; materialized maps in read-only scenes; no NuPlan/GPKG loader invoked',
        'runtime_guard_scope':'C Python audit + RLIMIT_FSIZE + counted file/directory units; not absolute native syscall sandbox'}
    write(pkg/'plan.json',plan)
    files={p.relative_to(pkg).as_posix():sha(p) for p in sorted(pkg.rglob('*')) if p.is_file()}
    write(pkg/'FILES.json',files)
    write(HERE/'PACKAGE_RESULT_V2.json',{'plan_sha256':sha(pkg/'plan.json'),'files':files,'per_phase':per,
       'total_report_runtime_reservations':plan['total_reports_reserved']+plan['total_runtime_reserved'],
       'native_preprocessing_run':False,'code':len(files)})
    print(json.dumps({'plan_sha256':sha(pkg/'plan.json'),'files':len(files),'per_phase':per}))
if __name__=='__main__':main()
