"""ScenarioNet conversion only; no model, prediction, or trajectory-error code.

Calls the pinned converter directly, retaining full converted source fields.
CL206 training: standard SD.update_summaries is required for trajectory_filter.
"""
import argparse
import collections
import hashlib
import json
import os
import pickle
import time
import traceback
from pathlib import Path

os.environ['CUDA_VISIBLE_DEVICES'] = ''
os.environ['TF_NUM_INTRAOP_THREADS'] = '1'
os.environ['TF_NUM_INTEROP_THREADS'] = '1'
import s3_guard as cl133_guard  # CL992-S3: copy of cl133_guard.py with a read-deny list (diff delivered)
from s3_paths import P,ROOT as DATA_ROOT,SHARD,CONVERTED,PILOT,ALLOWED,DENY_READ  # CL992-S3: write paths under cl992_s3
GUARD_EVENTS=cl133_guard.install(ALLOWED, True, deny_read=DENY_READ)
import tensorflow as tf
from scenarionet.converter.waymo.utils import preprocess_waymo_scenarios, convert_waymo_scenario
from metadrive.scenario import ScenarioDescription as SD

ROOT = P
SHARDS = [int(SHARD)]
STATE_FIELDS = {'position','length','width','height','heading','velocity','valid'}

def sha(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for b in iter(lambda:f.read(8388608),b''): h.update(b)
    return h.hexdigest()

def convert_shard(number):
    raw=Path('/mnt/evo/thsxw/womd_train/raw/training')/('training.tfrecord-%05d-of-01000'%number)
    out=CONVERTED
    out.mkdir(parents=True, exist_ok=False)
    started=time.monotonic()
    result=dict(shard=number,raw_bytes=raw.stat().st_size,scenarios=0,converted=0,failures=0,failure_reasons={})
    summary={}
    mapping={}
    with (out/'raw_identity.jsonl').open('x') as identities, (out/'conversion_failures.jsonl').open('x') as errors:
        for scenario in preprocess_waymo_scenarios([str(raw)],0):
            result['scenarios']+=1
            sid=scenario.scenario_id.split('|')[0]
            try:
                ids=[str(t.id) for t in scenario.tracks]
                id_counts=collections.Counter(ids)
                if not 0 <= scenario.sdc_track_index < len(ids):
                    raise ValueError('invalid_sdc_track_index')
                sdc=scenario.tracks[scenario.sdc_track_index]
                sdc_id=str(sdc.id)
                identity=dict(scenario_id=sid,sdc_id=sdc_id,sdc_type=int(sdc.object_type),
                    timestamps=len(scenario.timestamps_seconds),
                    duration_seconds=(scenario.timestamps_seconds[-1]-scenario.timestamps_seconds[0]) if len(scenario.timestamps_seconds)>1 else None,
                    track_ids=ids,track_id_counts=dict(id_counts),
                    sdc_current_valid=(len(sdc.states)>20 and bool(sdc.states[20].valid)),
                    sdc_score_valid=(len(sdc.states)>50 and all(s.valid for s in sdc.states[21:51])),
                    sdc_history_valid_count=sum(s.valid for s in sdc.states[:21]))
                if len(id_counts)!=len(ids):
                    raise ValueError('duplicate_raw_track_ids_conversion_would_overwrite')
                converted=convert_waymo_scenario(scenario,'v1.1')
                assert converted[SD.ID]==sid
                assert converted[SD.METADATA]['sdc_id']==sdc_id
                assert list(converted[SD.TRACKS])==ids
                assert {'tracks','metadata','map_features','dynamic_map_states','length','id','version'} <= set(converted)
                for track in converted[SD.TRACKS].values():
                    assert STATE_FIELDS <= set(track['state'])
                    assert all(len(track['state'][key])==identity['timestamps'] for key in STATE_FIELDS)
                assert converted[SD.TRACKS][sdc_id]['metadata']['object_id']==sdc_id
                SD.update_summaries(converted)  # CL206: the sole conversion-semantic difference from CL196
                value=converted.to_dict()
                assert 'tracks_to_predict' in value['metadata']
                del value['metadata']['tracks_to_predict']
                SD.sanity_check(value,check_self_type=True)
                filename=SD.get_export_file_name('waymo','v1.1',sid)
                with (out/filename).open('xb') as f: pickle.dump(value,f,protocol=pickle.HIGHEST_PROTOCOL)
                with (out/filename).open('rb') as f: reread=pickle.load(f)
                assert reread['metadata']['sdc_id']==sdc_id
                identity['converted_file']=str(out/filename)
                identities.write(json.dumps(identity)+'\n')
                summary[filename]=dict(value['metadata'])
                mapping[filename]=''
                result['converted']+=1
            except Exception as exc:
                result['failures']+=1
                reason=type(exc).__name__+': '+str(exc)
                result['failure_reasons'][reason]=result['failure_reasons'].get(reason,0)+1
                errors.write(json.dumps(dict(scenario_id=sid,reason=reason,traceback=traceback.format_exc()))+'\n')
    for name,value in [(SD.DATASET.SUMMARY_FILE,summary),(SD.DATASET.MAPPING_FILE,mapping)]:
        with (out/name).open('xb') as f: pickle.dump(value,f,protocol=pickle.HIGHEST_PROTOCOL)
    result['elapsed_seconds']=time.monotonic()-started
    result['output_bytes']=sum(p.stat().st_size for p in out.iterdir() if p.is_file())
    result['scenario_pickle_bytes']=sum((out/name).stat().st_size for name in summary)
    result['failure_rate']=result['failures']/result['scenarios'] if result['scenarios'] else None
    result['raw_identity_sha256']=sha(out/'raw_identity.jsonl')
    result['stop']=not result['scenarios'] or result['failure_rate']>0.01
    (out/'conversion_stats.json').write_text(json.dumps(result,indent=2))
    print(json.dumps(result),flush=True)
    if result['stop']: raise SystemExit('STOP: conversion failure rate >1% or no records')
    return result

if __name__=='__main__':
    # CL992-S3: this run's P1 receipt replaces CL211's raw_verification.json gate; CL211's config_audit.json gate (the
    # AutoBot writer config of the same shard) has no counterpart in a reconversion-only run on 241.
    assert json.loads((PILOT/'P1_RESULT.json').read_text())['status']=='PASS'
    tf.config.set_visible_devices([], 'GPU')
    assert not tf.config.list_physical_devices('GPU')
    convert_shard(int(SHARD))
    (ROOT/'conversion_guard.json').write_text(json.dumps(GUARD_EVENTS))
