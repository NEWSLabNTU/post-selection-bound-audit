"""Persistent H5/sidecar consumer; no default cache scan or training launcher."""
import json
from pathlib import Path
from h5_contract import Rejected, bound, load
from h5_identity import fingerprint, verify_target

def native_readback(cls, config, sidecar_binding, expected_collate):
    side = load(sidecar_binding); ds = cls.__new__(cls)
    ds.config=config;ds.file_cache={};ds.data_loaded={};ds.data_loaded_keys=[]
    for row in side['targets']:
        verify_target(row); h5=bound(row['h5']); group=row['group']
        if group in ds.data_loaded: raise Rejected('duplicate reader group')
        ds.data_loaded[group]={'h5_path':str(h5)}; ds.data_loaded_keys.append(group)
    checked=[]
    try:
        for i,row in enumerate(side['targets']):
            record=ds[i]
            if str(record['center_objects_id'])!=row['target_id'] or str(record['scenario_id'])!=row['scenario_id']:
                raise Rejected('persistent native reader identity')
            if int(record['track_index_to_predict'])!=row['returned_center_index']:
                raise Rejected('persistent native reader center')
            if fingerprint(record)!=row['native_postprocess_fingerprint']:
                raise Rejected('persistent H5 differs from actual native output')
            if fingerprint(ds.collate_fn([record]))!=expected_collate[row['target_id']]:
                raise Rejected('native B1 collate differs from same-source baseline')
            checked.append(row['target_id'])
    finally: ds.close_files(); ds._get_file.cache_clear()
    return {'status':'PASS','invoke_mode':'native_getitem_collate_B1','targets_checked':checked,
            'training_executed':False,'model_forward_executed':False}

def accepted_dataset(cls, config, config_binding, acceptance_binding, status):
    """Consumer requires COMMITTED publication AND parent exit/close receipt.
    No recursive discovery; it opens only hash-bound files named in acceptance."""
    accepted=load(acceptance_binding)
    if accepted.get('status')!='ACCEPTED_H5_RECORDING': raise Rejected('not accepted publication')
    if config_binding['sha256']!=accepted['input_binding']['config_sha256']:
        raise Rejected('reader read-config SHA binding')
    from omegaconf import OmegaConf
    actual_config=OmegaConf.to_container(config,resolve=True) if OmegaConf.is_config(config) else config
    if actual_config!=load(config_binding):raise Rejected('reader actual configuration differs')
    if cls.__module__!='unitraj.datasets.autobot_dataset' or cls.__name__!='AutoBotDataset':
        raise Rejected('reader must use native AutoBotDataset')
    for token,state in ((accepted['publish_token'],'COMMITTED'),(accepted['runtime_token'],'CLOSED_RESIDUAL')):
        rows=[r for r in status['reservations'] if r['token']==token]
        if len(rows)!=1 or rows[0]['state']!=state: raise Rejected('downstream ledger terminal state')
        if token==accepted['publish_token'] and Path(rows[0]['output_root'])!=Path(accepted['manifest']['path']).parent:
            raise Rejected('accepted publication root/ledger mismatch')
    from runtime_contract import tree_snapshot
    if tree_snapshot(Path(accepted['manifest']['path']).parent)!=accepted['publish_snapshot']:
        raise Rejected('committed publication tree changed')
    record=load(accepted['manifest'])
    if record['input_binding']!=accepted['input_binding']: raise Rejected('consumer input binding')
    if accepted['exit_fence']['status']!='PASS' or accepted['second_exit_fence']['status']!='PASS':
        raise Rejected('consumer writer-exit proof')
    ds=cls.__new__(cls);ds.config=config;ds.file_cache={};ds.data_loaded={};ds.data_loaded_keys=[]
    identities={}
    for artifact in record['artifacts']:
        bound(artifact['h5']); checker=load(artifact['checker']); side=load(artifact['sidecar'])
        if checker['invoke_mode']!='in_process' or checker['result']['status']!='PASS': raise Rejected('consumer checker')
        for row in side['targets']:
            verify_target(row)
            if row['h5']!=artifact['h5'] or row['input_binding']!=record['input_binding']: raise Rejected('consumer sidecar binding')
            group=row['group']
            if group in ds.data_loaded: raise Rejected('ambiguous native H5 key')
            ds.data_loaded[group]={'h5_path':str(bound(row['h5']))};ds.data_loaded_keys.append(group);identities[group]=row
    if len(ds.data_loaded)!=record['targets']: raise Rejected('consumer complete count')
    return ds, identities  # identities stay out of native input_dict

def accepted_split_dataset(cls, config, config_binding, final_binding, status):
    final=load(final_binding)
    if final.get('status')!='ACCEPTED_AUTOBOT_H5_SPLIT':raise Rejected('incomplete split')
    plan=load(final['plan']);registry=load(final['registry'])
    if final['registry']!=plan['registry'] or final['counts']!=plan['expected'][final['split']]:
        raise Rejected('split acceptance/plan binding')
    ds=cls.__new__(cls);ds.config=config;ds.file_cache={};ds.data_loaded={};ds.data_loaded_keys=[]
    ids={};seen=[]
    for accepted_binding in final['accepted_recordings']:
        one,side=accepted_dataset(cls,config,config_binding,accepted_binding,status)
        if set(ds.data_loaded)&set(one.data_loaded):raise Rejected('duplicate cross-recording H5 group')
        ds.data_loaded.update(one.data_loaded);ds.data_loaded_keys.extend(one.data_loaded_keys);ids.update(side)
        seen.extend((r['recording_id'],r['actual_anchor_timestamp_us'],r['target_id']) for r in side.values())
    expected=[(r['recording_id'],s['actual_anchor_timestamp_us'],tid)
              for r in registry['recordings'] for s in r['scenes'] for tid in s['target_ids']]
    if sorted(seen)!=sorted(expected) or len(seen)!=len(set(seen)):raise Rejected('reader complete split identity multiset')
    return ds,ids
