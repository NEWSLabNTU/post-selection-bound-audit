"""Prepare bound production inputs, never approval or a pretend runnable plan."""
from __future__ import annotations
import argparse
import csv
import gzip
import json
from math import ceil
from pathlib import Path
from bound_io import binding, load_bound, load_module, read_bound, write_new


def main():
    p=argparse.ArgumentParser();p.add_argument('--delivery',type=Path,required=True)
    p.add_argument('--output',type=Path,required=True);a=p.parse_args();a.output.mkdir()
    formal_path=a.delivery/'task_D_v0_24_frozen_sample_runtime_binding/outputs/MACHINE_PLAN_V0_24.json'
    formal_binding={'path':str(formal_path),'sha256':'ce6cd0d19ee4b1bfcdaaaf8a600392c3ca42ba0d4df1cc0389913befc2e1e7a4'}
    formal=load_bound(formal_binding)
    with gzip.open(read_bound(formal['fixed_dispatch']),'rt',encoding='utf-8-sig',newline='') as f:
        rows=list(csv.DictReader(f))
    e6path=a.delivery/'task_E/v0_6/FINAL_ANALYSIS.json';e6=json.loads(e6path.read_text(encoding='utf-8'))
    e2path=a.delivery/'task_E/v0_2/COST_ANALYSIS.json';e2=json.loads(e2path.read_text(encoding='utf-8'))
    shared=binding(a.delivery/'task_C_v1_3/code/reservation_semantics_v1.py')
    semantics=load_module(shared,'task_d_prepare_shared')
    means=formal['budget']['strata']['scenario_allocated_mean_per_anchor_bytes']
    aux=e6['auxiliary_cost_model'];per_record=aux['fixed_auxiliary_total_bytes_once']
    per_anchor=aux['index_manifest_scalable_bytes_per_anchor']
    per_batch=aux['index_manifest_fixed_allocation_floor_bytes_once']
    # Operational capacity, not a new statistical estimate: 2x existing pilot
    # allocated cost for the sample target count, plus known fixed runtime cost.
    pilot=e2['models']['autobot'];target_rate=pilot['h5_allocated_bytes']/e2['targets_per_model'] if 'targets_per_model' in e2 else pilot['allocated_bytes_per_target']
    limits={};stats=[]
    for b in formal['batches'][1:]:
        selected=[r for r in rows if r['batch_id']==b['batch_id']]
        order=list(dict.fromkeys(r['recording_id'] for r in selected))
        records={}
        for rid in order:
            rr=[r for r in selected if r['recording_id']==rid]
            estimate=sum(means[r['cost_stratum']]+per_anchor for r in rr)+per_record
            logical=2*estimate
            size=semantics.reservation_for_logical_limit(logical_limit_bytes=logical)
            records[rid]={'anchors':len(rr),'logical_limit_bytes':logical,
                          'reservation_bytes':size.reservation_bytes}
        hlogical=ceil(2*target_rate*b['sample_targets_per_model'])+per_record
        hsize=semantics.reservation_for_logical_limit(logical_limit_bytes=hlogical)
        limits[b['batch_id']]={'recording_order':order,'recording_limits':records,
          'max_recording_reservation_bytes':max(x['reservation_bytes'] for x in records.values()),
          'autobot_logical_bytes':hlogical,'autobot_reservation_bytes':hsize.reservation_bytes}
        stats.append({'batch_id':b['batch_id'],'recordings':len(order),
                      'sample_anchors_expected':b['sample_anchors'],
                      'sample_targets_expected':b['sample_targets_per_model'],
                      'sample_ego_targets_expected':b['sample_ego_training_targets'],
                      'scene_sdc_mappings_expected_not_verified':b['expected_scene_sdc_mappings']})
    # Common runtime overhead is not per anchor; scalable index cost is separate.
    policy={'basis':[binding(e6path),binding(e2path)],
      'per_recording_overhead_upper_bytes':2*per_record,
      'per_batch_index_overhead_upper_bytes':2*per_batch,
      'index_scalable_bytes_per_remaining_anchor':per_anchor,
      'reservation_capacity_multiplier':2,
      'capacity_multiplier_is_not_mean_or_s_star_change':True,
      'fixed_stage_overhead_count':'once from live ledger status',
      'scene_point_means':means,'first_stress_batch_updates_means':False,
      'stress_h5_sample_costs_update_population_mean':False,
      'real_df_floor_bytes':4000000000000}
    out={'schema':'task-d-production-input-bindings-v0.25','status':'PENDING_C_E_EXECUTABLE_HANDOFF_NOT_A_LAUNCH_PLAN',
      'formal_plan':formal_binding,'batch_ids':[b['batch_id'] for b in formal['batches'][1:]],
      'already_completed_batch_ids':[formal['batches'][0]['batch_id']],
      'authorization':{k:False for k in ('production','continuation','wayformer','full_h5','training')},
      'shared_reservation_function':shared,'batch_limits':limits,'budget_policy':policy,
      'expected_ordinary_samples':stats,'ordinary_sample_totals':formal['ordinary_sample_totals'],
      'pending':['C actual dispatcher CLI/result contract/code hashes','E dynamic AutoBot writer/checker CLI/result/code hashes',
                 'bind exact server paths/interpreters/scheduler identity without changing historical inputs',
                 'two original tiny cohorts real isolated end-to-end acceptance',
                 'new final executable plan hash and external production approval']}
    write_new(a.output/'PRODUCTION_INPUT_BINDINGS.json',out)
    print(json.dumps({'status':out['status'],'path':str(a.output/'PRODUCTION_INPUT_BINDINGS.json'),
                      'binding':binding(a.output/'PRODUCTION_INPUT_BINDINGS.json'),
                      'ordinary_sample_totals':formal['ordinary_sample_totals']}))


if __name__=='__main__':main()
