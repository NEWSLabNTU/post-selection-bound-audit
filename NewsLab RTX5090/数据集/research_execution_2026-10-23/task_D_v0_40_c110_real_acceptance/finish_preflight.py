import copy,hashlib,json
from pathlib import Path
r=Path(__file__).resolve().parent;w=r.parent
c=Path(r'D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_C_v1_10')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def load(p):return json.loads(p.read_text(encoding='utf-8'))
def save(p,x):
    with p.open('x',encoding='utf-8') as f:json.dump(x,f,ensure_ascii=False,indent=2,sort_keys=True);f.write('\n')
assert sha(c/'HANDOFF.json')=='784a923d6a0e489ecd41c88b1c9d94df25367aba4b4f14c239d76f5bfbbc1a22'
checked=[]
for line in (c/'SHA256SUMS.txt').read_text().splitlines():
    digest,path=line.split(None,1);p=c/path.strip();assert sha(p)==digest;checked.append({'path':path.strip(),'sha256':digest})
for name,digest in load(c/'CODE_SHA256.json').items():assert sha(c/'code'/name)==digest
save(r/'C_DELIVERY_VERIFICATION.json',{'status':'HASH_PASS_NOT_RUNTIME_ACCEPTANCE','handoff_sha256':sha(c/'HANDOFF.json'),'files':checked,'code_files':load(c/'CODE_SHA256.json')})
p=load(r/'PROC_PREFLIGHT_RAW.json');helper=next(x for x in p['processes'] if x['pid']==1722555)
assert helper['proc_owner_uid']==p['uid']==1000090 and helper['uids']==[1000090]*4
assert helper['cwd']['errno']==helper['fd']['errno']==13
assert p['production_config']['sha256']=='1fea061fd6537ea27f01a47fafac49291ede93b0faae82860f2a567474e7d7a3'
stat=p['service_stat'].rsplit(')',1)[1].split();assert int(stat[19])==629264735
assert all(x['exit_code']==0 and x['stdout'].split()==['893054'] for x in p['openers'].values())
source=w/'task_D_v0_34_c19_real_index_integration/reports/BUDGET_NUMERIC_CHECK.json';old=load(source)
runtime=67174400;future_runtime=436*runtime
assert future_runtime==29288038400
future=dict(old['remaining_future_by_stage']);future['scenes']+=future_runtime
stages={}
for name,s in old['stages'].items():
    base=s['committed']+s['reserved']+s['fixed_once']
    nxt=s['largest_next_reservation_bytes']+(runtime if name=='scenes' else 0)
    stages[name]={'committed':s['committed'],'reserved':s['reserved'],'fixed':s['fixed_once'],'cap':s['cap_bytes'],
     'next_pair_or_task':nxt,'next_projection':base+nxt,'next_hard_gate_pass':base+nxt<=s['cap_bytes'],
     'future':future[name],'completion_projection':base+future[name],'completion_hard_gate_pass':base+future[name]<=s['cap_bytes']}
avail=old['current_available_bytes'];unwritten=old['inflight_unwritten_bytes'];floor=old['floor_bytes'];nxt=old['new_recording_peak_reservation']+runtime
preview={'status':'DRAFT_HISTORICAL_SNAPSHOT_ARITHMETIC_ONLY_NOT_CURRENT_PREFLIGHT_NOT_AUTHORIZATION','approved':False,
 'source_snapshot':{'path':str(source),'sha256':sha(source),'server_date':old['server_date']},
 'runtime_logical_per_recording':67108864,'runtime_reserved_per_recording':runtime,'runtime_remaining_count':436,
 'runtime_future_max_sum':future_runtime,'future_index_count':15,'index_max_reserved':134217728,'future_index_sum':2013265920,
 'new_max_publish_runtime_coexistence':nxt,'stages':stages,
 'current_available_from_old_snapshot':avail,'inflight_unwritten_from_old_snapshot':unwritten,
 'next_projected_free':avail-unwritten-nxt,'next_disk_hard_gate_pass':avail-unwritten-nxt>=floor,
 'completion_projected_free':avail-unwritten-sum(future.values()),'completion_disk_hard_gate_pass':avail-unwritten-sum(future.values())>=floor,
 'runtime_final_residual_observed':'NOT_RUN','runtime_final_planning_envelope':future_runtime,
 'same_runtime_not_counted_twice':True,'remaining_7_20_verified':{'recordings':436,'anchors':49751},
 'production_flags':{k:False for k in ('close_held','index6','gate6','resume7_20','wayformer','full_h5','training')},
 'runtime_margin_table':{'actual_committed':None,'planned_reservation':runtime,'maximum_reserved':runtime,'observed_prewrite_peak':None,
 'missing_values_reason':'new real lifecycle did not start; no peak or residue claimed'}}
save(r/'BUDGET_DRAFT_PREVIEW_NOT_AUTHORIZATION.json',preview)
save(r/'HANDOFF.json',{'version':'D-0.40','ready_state':'C110_LINUX_PROCESS_FENCE_PREFLIGHT_BLOCKED_NO_REAL_TEST_STARTED',
 'report':'PREFLIGHT_BLOCKER.md','C_handoff_sha256':sha(c/'HANDOFF.json'),'C_files_verified':len(checked),
 'server_preflight':{'path':'PROC_PREFLIGHT_RAW.json','sha256':sha(r/'PROC_PREFLIGHT_RAW.json')},
 'blocker':{'action':'C v1.10 no_writers after child exit','target':'same-UID PID1722555 cwd/fd',
 'reason':'live EACCES13; frozen code includes process and propagates PermissionError','status':'PRECHECK_BLOCKED_NOT_TOOL_DENIED',
 'C_function_executed':False,'required_owner':'C/root to explicitly resolve real Linux process-fence contract; D must not skip or edit'},
 'new_server_files':0,'new_reservations':0,'new_conversions':0,'close_calls':0,'production_mutations':0,
 'historical_rebind_records_created':0,'real_index_only':'NOT_RUN','budget_preview':'BUDGET_DRAFT_PREVIEW_NOT_AUTHORIZATION.json'})
save(r/'VERSION_MANIFEST.json',{'files':[{'path':p.relative_to(r).as_posix(),'sha256':sha(p)} for p in sorted(r.rglob('*')) if p.is_file()]})
print(json.dumps({'verified_C_files':len(checked),'runtime_future_bytes':future_runtime,'next_peak_pair':nxt,
 'scenes_completion':stages['scenes']['completion_projection'],'old_snapshot_completion_free':preview['completion_projected_free'],
 'handoff_sha256':sha(r/'HANDOFF.json'),'evidence_sha256':sha(r/'PROC_PREFLIGHT_RAW.json')},indent=2))
