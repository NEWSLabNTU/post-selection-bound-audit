"""CL v0.51 step D: four hard gates with candidate quotas (local computation on read-only server inputs),
plus the four-column headroom table for batches 2-6. Uses the actual v0.46 budget_forecast.Forecast.check."""
import copy,hashlib,json,sys
from pathlib import Path
HERE=Path(__file__).resolve().parent;BASE=HERE.parent.parent
sys.path[:0]=[str(BASE/'task_D_v0_46_c1103_final_isolated_acceptance/package/D'),str(BASE/'task_C_v1_10_3/code')]
from budget_forecast import Forecast
from bound_io import Rejected
from reservation_semantics_v1 import reservation_for_logical_limit
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
PLAN=BASE/'task_D_v0_27_production_contract/outputs_final/MACHINE_PLAN_V0_27.json'
assert sha(PLAN)=='29da9469d2c5a2eeb44a07ae7df4442cb6b20f6d25a7bb65455f6f736a5f2c47'
FC=BASE/'task_D_v0_46_c1103_final_isolated_acceptance/package/D/budget_forecast.py'
plan27=json.loads(PLAN.read_text(encoding='utf-8'))
INDEX_MAX=134217728
RUNTIME_LOGICAL=67108864;RUNTIME_RES=reservation_for_logical_limit(logical_limit_bytes=RUNTIME_LOGICAL).reservation_bytes
def new_logical(old):return ((5*old+16383)//16384)*4096   # +25%, 4 KiB rounded (C v1.9 candidate), initial == maximum
done=['train-s02-batch-0001','train-s02-batch-0002','train-s02-batch-0003','train-s02-batch-0004','train-s02-batch-0005']
limits={}
for bid in plan27['batch_ids']:
    old=plan27['batch_limits'][bid];n=int(bid[-4:])
    rec={}
    if n>=7:
        for rid,r in old['recording_limits'].items():
            lg=new_logical(r['logical_limit_bytes'])
            rec[rid]={'old_logical_limit_bytes':r['logical_limit_bytes'],'logical_limit_bytes':lg,
                      'reservation_bytes':reservation_for_logical_limit(logical_limit_bytes=lg).reservation_bytes,
                      'runtime':{'logical_limit_bytes':RUNTIME_LOGICAL,'reservation_bytes':RUNTIME_RES},'initial_equals_maximum':True}
    limits[bid]={'recording_limits':rec,'index_maximum_reservation_bytes':INDEX_MAX if n>=6 else None,
                 'autobot_reservation_bytes':old['autobot_reservation_bytes'],
                 'note':'batch 6: 24 recordings already COMMITTED (not future); only the new index and its AutoBot gate remain' if n==6 else None}
plan={'already_completed_batch_ids':done,'batch_ids':plan27['batch_ids'],'mode':'PRODUCTION','stage_budgets':plan27['stage_budgets'],
      'budget_policy':{'future_index_policy':'MAXIMUM_RESERVED_PER_REMAINING_INDEX'},'batch_limits':limits}
source={'batches':[{'batch_id':b} for b in ['train-s02-batch-0001']+plan27['batch_ids']],'budget':{'strata':{'scenario_allocated_mean_per_anchor_bytes':{}}}}
by_batch={b['batch_id']:[] for b in source['batches']}
srv=json.loads((HERE/'server_readonly/RESULT.json').read_text(encoding='utf-8'))
prod=srv['result']['production'];iso=srv['result']['isolation_ledgers']
iso_unwritten=sum(x.get('own_unwritten_bytes',0) for x in iso)
status={'stages':prod['stages'],'reserve_free_bytes':prod['reserve_free_bytes'],'current_free_bytes':prod['current_free_bytes'],
        'inflight_unwritten_bytes':prod['inflight_unwritten_bytes']+iso_unwritten}
fc=Forecast(plan,source,by_batch,[])
future_rec=[v['reservation_bytes'] for b in limits.values() for v in b['recording_limits'].values()]
nexts={'batch6_index':(INDEX_MAX,'scenes'),
       'largest_recording_publication_plus_runtime':(max(v['reservation_bytes']+v['runtime']['reservation_bytes'] for b in limits.values() for v in b['recording_limits'].values()),'scenes'),
       'largest_autobot_sample':(max(limits[b]['autobot_reservation_bytes'] for b in plan27['batch_ids'] if b not in done),'autobot_h5')}
def gates(nb,stage):
    # Same four expressions as budget_forecast.Forecast.check, reported individually.
    rem=[b for b in plan27['batch_ids'] if b not in done]
    fut={'scenes':sum(limits[b]['index_maximum_reservation_bytes'] for b in rem)+sum(future_rec)+sum(v['runtime']['reservation_bytes'] for b in rem for v in limits[b]['recording_limits'].values()),
         'autobot_h5':sum(limits[b]['autobot_reservation_bytes'] for b in rem),'wayformer_h5':0}
    out={'live_disk':{'value':status['current_free_bytes']-status['inflight_unwritten_bytes']-nb,'floor':status['reserve_free_bytes']},
         'completion_disk':{'value':status['current_free_bytes']-status['inflight_unwritten_bytes']-sum(fut.values()),'floor':status['reserve_free_bytes']},
         'stage_completion':{},'stage_next':{}}
    for k in ('live_disk','completion_disk'):out[k]['pass']=out[k]['value']>=out[k]['floor'];out[k]['margin']=out[k]['value']-out[k]['floor']
    for s,u in status['stages'].items():
        base=u['committed_bytes']+u['reserved_bytes']+u['fixed_overhead_bytes']
        out['stage_completion'][s]={'projected':base+fut.get(s,0),'cap':u['cap_bytes'],'pass':base+fut.get(s,0)<=u['cap_bytes'],'margin':u['cap_bytes']-base-fut.get(s,0),'future':fut.get(s,0)}
        nx=base+(nb if s==stage else 0)
        out['stage_next'][s]={'projected':nx,'cap':u['cap_bytes'],'pass':nx<=u['cap_bytes'],'margin':u['cap_bytes']-nx}
    try:actual=fc.check(copy.deepcopy(status),nb,stage);verdict='PASS'
    except Rejected as exc:actual=None;verdict='REJECTED: '+str(exc)
    return {'next_bytes':nb,'next_stage':stage,'gates':out,'actual_Forecast_check':verdict,'actual_Forecast_result':actual}
results={k:gates(*v) for k,v in nexts.items()}
# Four-column headroom table (batches 2-6 recordings + batch indexes) from the step-B read-only ledger stream.
stream=[json.loads(l) for f in sorted((BASE/'task_CL_v0_51_recovery_prep/B_rebinding/collect').glob('stream-*.jsonl')) for l in f.read_text(encoding='utf-8').splitlines()]
table=[]
def row(bid,comp,rid,L,maximum,extra=None):
    res=L['reservations'][0] if len(L['reservations'])==1 else None
    actual=res['actual_written_bytes'] if res else None;reserved=res['reserved_bytes'] if res else None
    peak=L['peak_write_authorization_bytes']
    r={'batch_id':bid,'component':comp,'recording_id':rid,'state':res['state'] if res else None,
       'actual_committed_or_recorded_bytes':actual,'reserved_initial_bytes':(L['created_bytes'] or [None])[0],'reserved_final_bytes':reserved,
       'maximum_reservation_bytes':maximum,'prewrite_peak_demand_bytes':peak if peak is not None else '无记录',
       'utilization_actual_over_reserved':(actual/reserved) if actual is not None and reserved else None,
       'utilization_peak_over_maximum':(peak/maximum) if peak is not None and maximum else None}
    if extra:r.update(extra)
    table.append(r)
for d in stream:
    if d['kind']=='recording':
        bid=d['batch_id'];lim=plan27['batch_limits'][bid]['recording_limits'][d['recording_id']]
        row(bid,'recording',d['recording_id'],d['ledger'],lim['reservation_bytes'])
    elif d['kind']=='index':
        bid=d['batch_id'];lim=plan27['batch_limits'][bid]
        ex={'note':'HELD failed index: rejected production_manifest.json pre-write demand 38,604,800 B (known fact; not in events because authorization was refused)'} if bid.endswith('0006') else None
        row(bid,'batch_index',None,d['ledger'],lim['index_reservation_bytes'],ex)
top=sorted([r for r in table if r['utilization_peak_over_maximum'] is not None],key=lambda r:-r['utilization_peak_over_maximum'])[:10]
out={'schema':'cl51-d-budget-v1','inputs':{'plan_v0_27':{'path':str(PLAN),'sha256':sha(PLAN)},'budget_forecast_v0_46':{'path':str(FC),'sha256':sha(FC)},
   'server_readonly':str(HERE/'server_readonly/RESULT.json'),'server_ns':srv['result']['server_ns']},
  'candidate_quotas':{'index_maximum_reservation_bytes':INDEX_MAX,'recording_logical':'((5*old+16383)//16384)*4096, initial=maximum','runtime_per_recording_reservation_bytes':RUNTIME_RES},
  'live_status_used':status,'production_inflight_unwritten_bytes':prod['inflight_unwritten_bytes'],'isolation_own_unwritten_bytes':iso_unwritten,
  'isolation_unsettled':[{k:x.get(k) for k in ('path','unsettled','mirror_of_production','own_unwritten_bytes','error')} for x in iso if x.get('unsettled') or x.get('error')],
  'future_counts':{'recordings_7_to_20':len(future_rec),'recording_reservation_sum':sum(future_rec),'runtime_sum':len(future_rec)*RUNTIME_RES,
     'index_count_6_to_20':sum(1 for b in plan27['batch_ids'] if b not in done),'autobot_batches_remaining':sum(1 for b in plan27['batch_ids'] if b not in done)},
  'gate_results':results,'headroom_table':table,'top10_by_peak_over_maximum':top,
  'note':'Hard gates keep reject power; numbers are a snapshot at server_ns, not approval. No new automatic threshold is introduced.'}
(HERE/'BUDGET_GATES.json').write_text(json.dumps(out,indent=2,ensure_ascii=False),encoding='utf-8')
for k,v in results.items():
    g=v['gates'];print(k,v['next_bytes'],v['actual_Forecast_check'],'live',g['live_disk']['pass'],g['live_disk']['margin'],'compl',g['completion_disk']['pass'],g['completion_disk']['margin'],
          {s:(x['pass'],x['margin']) for s,x in g['stage_completion'].items()},{s:(x['pass'],x['margin']) for s,x in g['stage_next'].items()})
print(len(table),'rows');[print(r['batch_id'],r['component'],r['recording_id'],round(r['utilization_peak_over_maximum'],4)) for r in top]
