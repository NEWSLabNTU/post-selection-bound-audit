"""Read-only reuse of first-batch evidence. No H5 processing or new acceptance."""
import hashlib
import json
from bound_io import Rejected, load_bound


def validate_completed(plan, source, expected, status=None):
    if plan['mode'] != 'PRODUCTION':
        return None
    spec=plan['first_batch_reuse']; first=source['batches'][0]; bid=first['batch_id']
    if plan['already_completed_batch_ids'] != [bid] or spec['batch_id'] != bid:
        raise Rejected('completed batch reuse binding differs')
    morning=load_bound(spec['conversion_evidence'])
    gate=load_bound(spec['corrected_gate_evidence'])
    detail=load_bound(spec['scene_identity_evidence'])
    batch=morning['batch']; cheap=morning['cheap_full_batch_identity_gate']
    if (batch['batch_id']!=bid or batch['scene_state']!='COMMITTED'
        or batch['expected_anchors']!=first['anchors']
        or batch['actual_converted_scenarios']!=first['anchors']
        or batch['expected_recordings']!=first['recordings']
        or batch['expected_eligible_targets']!=first['all_targets_per_model']):
        raise Rejected('completed full scene counts differ from frozen batch')
    if (cheap['status']!='PASS' or cheap['rows']!=first['anchors']
        or cheap['recordings']!=first['recordings'] or any(cheap[k] is not True for k in
          ('scenario_files_exact','summary_exact','mapping_exact','manifest_identity_count_exact','manifest_list_hash_bound'))):
        raise Rejected('completed full scene identity closure missing')
    for name,field in [('batch_index','batch_index_sha256'),('manifest','production_manifest_sha256')]:
        if spec[name]['sha256']!=cheap[field]:raise Rejected('completed index/manifest evidence differs')
        # The retained artifact itself, not a new index and not an H5 reread.
        load_bound(spec[name])
    triples=expected[bid]['triples']; ids=set(expected[bid]['sample_ids'])
    target_sha=hashlib.sha256(json.dumps(triples,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    ego=sum(t[2]=='ego' for t in triples)
    if (gate['status']!='PASS' or gate['read_only'] is not True or gate['h5_rewritten'] is not False
        or gate['a_list_sha256']!=source['a_list']['sha256'] or gate['sample_sha256']!=first['sample']['sha256']
        or gate['corrected_result_sha256']!=spec['scene_identity_evidence']['sha256']
        or gate['expected_target_ids_sha256']!=target_sha or gate['observed_target_ids_sha256']!=target_sha
        or gate['targets_expected']!=len(triples) or gate['targets_actual']!=len(triples)
        or gate['expected_ego_training_targets']!=ego or gate['expected_ego_training_targets_present']!=ego
        or gate['scene_sdc_mappings_expected']!=len(ids) or gate['scene_sdc_mappings_passed']!=len(ids)
        or any(gate[k]!=0 for k in ('missing_count','unexpected_count','duplicate_identity_count','unmapped_count'))):
        raise Rejected('completed AutoBot frozen target proof differs')
    if detail['status']!='PASS' or detail['ego_evaluation_entry_invoked'] is not False:
        raise Rejected('completed scene identity scope differs')
    rows=detail['ego_scene_identity']['evidence']
    observed=[(r['recording_id'],int(r['actual_anchor_timestamp_us'])) for r in rows]
    required=('metadata_sdc_id_is_expected_ego','recording_log_prefix_matches','sdc_track_key_present',
      'state_fields_all_length_81','track_length_81','track_metadata_nuplan_id_is_ego',
      'track_metadata_object_id_matches_sdc','track_metadata_type_vehicle','track_type_vehicle')
    if len(observed)!=len(ids) or set(observed)!=ids or any(r['pass'] is not True or
       any(r['checks'].get(k) is not True for k in required) for r in rows):
        raise Rejected('completed scene sdc mapping evidence differs')
    if status is not None:
        matches=[r for r in status['reservations'] if r['token']==batch['scene_reservation_token']]
        if len(matches)!=1:raise Rejected('completed scene reservation missing/duplicate')
        row=matches[0]
        if (row['state']!='COMMITTED' or row['actual_written_bytes']!=batch['scene_ledger_committed_bytes']
            or row['output_root']!=spec['scene_root']):
            raise Rejected('live completed scene reservation differs')
    return {'batch_id':bid,'target_count':len(triples),'expected_ego_targets':ego,'scene_sdc_mappings':len(ids),
      'scope':'Existing AutoBot frozen stress sample; no claim about all map/non-target contents or Wayformer',
      'h5_training_approved':False,'preprocessing_rerun':False}
