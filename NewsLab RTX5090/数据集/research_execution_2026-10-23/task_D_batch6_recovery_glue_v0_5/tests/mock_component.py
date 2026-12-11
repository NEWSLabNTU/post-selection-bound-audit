"""Executable SYNTHETIC-ONLY call boundary. Never imports a ledger/converter/H5."""
import argparse
import hashlib
import json
import time
from pathlib import Path


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def write(p, value):
    with Path(p).open('x', encoding='utf-8') as f:
        json.dump(value, f, sort_keys=True)
    return {'path': str(p), 'sha256': sha(p)}


def main():
    p=argparse.ArgumentParser();p.add_argument('--request',type=Path,required=True)
    p.add_argument('--request-sha256',required=True);p.add_argument('--result',type=Path,required=True)
    a=p.parse_args()
    assert sha(a.request)==a.request_sha256
    r=json.loads(a.request.read_text());assert r['synthetic'] is True
    plan=json.loads(Path(r['plan']['path']).read_text());assert plan['mode']=='SYNTHETIC_CLI'
    work=a.result.parent;bid=r['batch_id'];batch=r['batch']
    base={'request_sha256':a.request_sha256,'plan_sha256':r['plan_sha256'], 'batch_id':bid,
          'status':'PASS','synthetic':True}
    write(work/(a.result.stem+'.CALLED.json'),{'batch_id':bid,'plan_sha256':r['plan_sha256'],
          'request_sha256':a.request_sha256,'argv_request':str(a.request)})
    if r['schema']=='task-d-dispatch-request-v1':
        if plan['test_case']=='dispatch_timeout':
            time.sleep(2)
            return
        if plan['test_case']=='dispatch_error':
            raise RuntimeError('SYNTHETIC requested dispatcher failure')
        if plan['test_case']=='receipt_wrong_plan':
            write(a.result,{**base,'plan_sha256':'0'*64,'hard_stop':True});return
        if plan['test_case']=='hard_stop':
            write(a.result,{**base,'hard_stop':True});return
        ids=json.loads(Path(batch['identities']['path']).read_text())
        scene=write(work/'SYNTHETIC_scene_manifest.json',{'batch_id':bid,'scenes':[
            {'recording_id':rid,'actual_anchor_timestamp_us':ts} for rid,ts in ids]})
        index=write(work/'SYNTHETIC_batch_index.json',{'batch_id':bid,'synthetic':True})
        cb=write(work/'SYNTHETIC_binding.json',{'batch_id':bid,'synthetic':True})
        rec={'recording_id':ids[0][0],'token':bid+'-c','task_id':bid+'-convert',
             'output_root':r['output_root'],'committed_bytes':4096}
        result={**base,'schema':'task-c-recording-dispatch-result-v1','recordings':[rec],
                'scene_manifest':scene,'batch_index':index,'conversion_binding':cb,
                'runtime_reservations':[{'recording_id':ids[0][0],'token':bid+'-runtime',
                    'task_id':bid+'-runtime','output_root':str(work/'runtime'),'committed_bytes':4096}],
                'scene_costs':[{'recording_id':rid,'actual_anchor_timestamp_us':ts,'allocated_bytes':4096}
                               for rid,ts in ids],'total_committed_bytes':8192}
    else:
        model=json.loads(Path(batch['models']['autobot']['path']).read_text())
        sample=json.loads(Path(batch['sample']['path']).read_text())
        fields=('recording','canonical_sdc','track_present','track_type','object_id','nuplan_id',
                'metadata_type','track_length','state_lengths')
        triples=model['expected_training_triplets'];ego=sum(t[2]=='ego' for t in triples)
        gate={'batch_id':bid,'sample_sha256':batch['sample']['sha256'],'a_sha256':batch['a_targets']['sha256'],
              'status':'PASS','targets_expected':len(triples),'targets_actual':len(triples),
              'identity_count_table':[{'identity':t,'expected':1,'actual':1} for t in triples],
              'missing_count':0,'unexpected_count':0,'duplicate_identity_count':0,'unmapped_count':0,
              'expected_ego_training_targets':ego,'expected_ego_training_targets_present':ego,
              'scene_sdc_evidence':[{'identity':[s['recording_id'],s['actual_anchor_timestamp_us']],
                  'pass':True,'checks':{x:True for x in fields}} for s in sample['anchors']]}
        if plan['test_case']=='gate_fail' and bid==plan['batch_ids'][0]:
            gate['identity_count_table'][0]['actual']=0
        if plan['test_case']=='sdc_fail':
            gate['scene_sdc_evidence'][0]['checks']['object_id']=False
        artifact=write(work/'SYNTHETIC_TARGETS.json',{'synthetic':True,'triples':triples})
        artifact['format']='synthetic_target_table_json'
        result={**base,'schema':'task-e-autobot-result-v1','target_artifact':artifact,
                'checker_result':write(work/'SYNTHETIC_GATE.json',gate),
                'checker_sha256':plan['corrected_checker']['sha256'],
                'reservation':{'token':bid+'-e','task_id':bid+'-autobot','output_root':r['output_root'],
                               'committed_bytes':4096}}
    write(a.result,result)


if __name__=='__main__':main()
