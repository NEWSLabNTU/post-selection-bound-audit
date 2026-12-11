"""CL197 input adapter; native transforms and CL131 cache primitives remain unchanged."""
import os
os.environ['CUDA_VISIBLE_DEVICES'] = ''
os.environ['PYTHONDONTWRITEBYTECODE'] = '1'
import sys, json, hashlib, pickle, time, shutil, copy, traceback
from pathlib import Path

ROOT = Path('/mnt/evo/thsxw/womd_probe')
OUT = ROOT / 'stage1'
CODE = Path('/home/thsxw/cl131/formal_s20261008/code')
sys.path[:0] = [str(CODE), '/home/thsxw/cl131/cl196_womd_stage0']
import window_candidates_stage0_v2 as S0
import numpy as np
from cl131 import native_rows as NR, cache_build as CB, semantics as S
from cl131.common import AGENT_FIELDS, WINDOW_FIELDS, T1_FIELDS, tools_sha256
from input_exclusion import allowed_empty_mask
READ_COUNT=0
LAST_WINDOW=None

def access_record(kind,**values):
    row=dict(kind=kind,time=time.strftime('%Y-%m-%dT%H:%M:%S%z'),pid=os.getpid(),
        purpose='生成输入；反序列化后立即清除未来帧',
        file_set='/mnt/evo/thsxw/womd_probe/converted/*/ raw_identity.jsonl referenced converted_file; stage0/windows.jsonl indices >=484',
        **values)
    with (OUT/'INPUT_PROCESS_ACCESS.jsonl').open('a') as f:
        f.write(json.dumps(row,ensure_ascii=False)+'\n');f.flush();os.fsync(f.fileno())


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def new_json(path, obj):
    data=(json.dumps(obj, sort_keys=True, indent=2, allow_nan=False)+'\n').encode()
    tmp=Path(str(path)+'.part')
    if Path(path).exists() or tmp.exists():
        raise RuntimeError('STOP: existing output '+str(path))
    with tmp.open('xb') as f:
        f.write(data); f.flush(); os.fsync(f.fileno())
    tmp.rename(path)


def main():
    global READ_COUNT,LAST_WINDOW
    started=time.monotonic()
    access_record('start',supplement='03',resume_from_zero_based=484)
    assert tools_sha256()=='914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26'
    assert sha(ROOT/'stage0/windows.jsonl')=='2dc8724f422dad61a50ac636c1284bd5af87d0a072b9047ac8ec8384eaa8f544'
    for seed,name,want in [
        (20261007,'epoch=100-b32f9d9371c094e85.ckpt','e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645'),
        (20261008,'epoch=100-b64f61b32ff894cdf.ckpt','2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381')]:
        assert sha(Path('/home/thsxw/cl131')/('formal_s%d'%seed)/'ckpt'/name)==want
    bound=json.loads((CODE/'bound_seed2.json').read_text())
    for rel,want in bound.items():
        assert sha(S0.UR/rel)==want, 'STOP: bound UniTraj source mismatch '+rel
    windows=[json.loads(s) for s in (ROOT/'stage0/windows.jsonl').read_text().splitlines()]
    assert len(windows)==5954
    assert len({w['scenario_id'] for w in windows})==5954
    paths={}
    for p in sorted((ROOT/'converted').glob('*/raw_identity.jsonl')):
        for line in p.read_text().splitlines():
            r=json.loads(line); paths[r['scenario_id']]=r['converted_file']
    assert sha(CODE/'autobot_read_config.json')=='c99862092c8ae3445968f6cdca3250eae4d524dc0efa6140584fb543fbdb4103'
    readconf=json.loads((CODE/'autobot_read_config.json').read_text())
    readconf['only_train_on_ego']=True
    native_cls,_=NR.load_native_class(str(S0.UR),str(CODE/'base_dataset_provenance_cl133.py'),
        '651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7')
    cfg=S0.OmegaConf.load(S0.UR/'unitraj/configs/config.yaml')
    method=S0.OmegaConf.load(S0.UR/'unitraj/configs/method/autobot.yaml')
    cfg.method=method; cfg=S0.OmegaConf.merge(cfg,method)
    for key,val in readconf.items():
        if key!='method': cfg[key]=val
    cfg.debug=True
    dataset=S0.Stage0Dataset(cfg,is_validation=True); dataset.starting_frame=0
    cache=OUT/'cache'
    prior=[json.loads(s) for s in (cache/'WINDOWS.jsonl').read_text().splitlines()]
    assert len(prior)==484 and [r['window_index'] for r in prior]==list(range(484))
    assert sha(cache/'WINDOWS.jsonl')=='e5c61d3d8828c08921c3894f23eb198e3e68dc5e8a25ac244d094e122be10c23'
    counts={'windows':484,'native_bitwise':484,'slot_identity':484,'writebacks':0}
    for r in prior:
        meta,_=CB.load_window(str(cache),r)
        assert all(meta['t1'].values())
        counts['writebacks']+=meta['n_occ']
    assert counts['writebacks']==6408
    hist=[o['history_valid_frames'] for w in windows[:484] for o in w['context']+w['outside']]
    included=list(range(484));excluded=[]
    with (cache/'WINDOWS.jsonl').open('a') as index, (OUT/'EXCLUDED_INPUT_WINDOWS.jsonl').open('x') as exclusions:
        for k,w in enumerate(windows):
            if k<484:continue
            if shutil.disk_usage('/mnt/evo').free<50_000_000_000:
                raise RuntimeError('STOP: disk free below 50 GB')
            sid=w['scenario_id']; path=Path(paths[sid])
            # Same blind boundary as CL131.native_rows: deserialize, immediately erase future;
            # no future value is indexed, scored, printed, or retained in the input cache.
            LAST_WINDOW=k
            with path.open('rb') as f:
                READ_COUNT+=1
                scene=pickle.load(f)
            for track in scene['tracks'].values():
                for arr in track['state'].values(): arr[21:]=0
            for light in scene['dynamic_map_states'].values():
                for key,arr in light['state'].items(): light['state'][key]=arr[:21]
            scene['metadata'].pop('object_summary',None)
            past=copy.deepcopy(scene)
            kept=[str(tid) for tid,tr in scene['tracks'].items() if np.asarray(tr['state']['valid'][:21]).any()]
            try:
                outputs=dataset.process(dataset.preprocess(scene))
            except Exception as exc:
                detail=allowed_empty_mask(exc,S0.UR/'unitraj/datasets/common_utils.py')
                if detail is None:raise
                detail['window_index']=k
                exclusions.write(json.dumps(detail)+'\n');exclusions.flush();os.fsync(exclusions.fileno())
                excluded.append(k)
                print('EXCLUDED',k,'count',len(excluded),flush=True)
                if len(excluded)>59:raise RuntimeError('STOP: excluded input windows exceed 59')
                continue
            assert len(outputs)==1,'STOP: native output count'
            native=outputs[0]
            collated=dataset.collate_fn(outputs)['input_dict']
            expected=[w['sdc_id']]+[o['track_id'] for o in w['context']]
            actual=[kept[j] for j in dataset.actual_sort[:15]]
            assert actual==expected,'STOP: Track.id slot mismatch at window %d'%k
            slot_ids=expected+[None]*(15-len(expected))
            rec=NR.recompute(native_cls,readconf,past,w['sdc_id'],centers='ego')
            rebuilt=CB.rebuild_s0(rec,slot_ids)
            check=CB.t1_compare(native,rebuilt)
            assert all(check.values()),'STOP: native bitwise mismatch window %d fields %s'%(k,[f for f,v in check.items() if not v])
            for f in AGENT_FIELDS+('map_polylines','map_polylines_mask'):
                assert S.arrays_equal(collated[f][0].numpy(),rebuilt[f]),'STOP: collated bitwise mismatch'
            assert set(rec['rows'])==set(expected+[o['track_id'] for o in w['outside']])
            cand_ids=[o['track_id'] for o in w['outside']]
            arrays={'s0_'+f:np.asarray(native[f]) for f in AGENT_FIELDS}
            arrays.update({'w_'+f:np.asarray(native[f]) for f in WINDOW_FIELDS})
            for f in AGENT_FIELDS:
                proto=arrays['s0_'+f][0]
                arrays['cand_'+f]=np.stack([rec['rows'][oid][f] for oid in cand_ids]) if cand_ids else np.zeros((0,)+proto.shape,dtype=proto.dtype)
            feats=CB.object_features(rec['rows'],expected[1:]+cand_ids)
            arrays.update({'feat_'+f:v for f,v in feats.items()})
            s0={f:arrays['s0_'+f] for f in AGENT_FIELDS}
            cand={f:arrays['cand_'+f] for f in AGENT_FIELDS}
            for o in range(1,len(expected)):
                deleted=S.build_actions(s0,cand,[(1,o,-1)])
                back=S.writeback({f:deleted[f][0] for f in AGENT_FIELDS},o,{f:s0[f][o] for f in AGENT_FIELDS})
                assert all(S.arrays_equal(back[f],s0[f]) for f in AGENT_FIELDS),'STOP: writeback'
                counts['writebacks']+=1
            meta=dict(window_id=sid,window_index=k,scenario_id=sid,source_file=str(path),
                vehicle_day=sid,recording_id=sid,slot_ids=slot_ids,cand_ids=cand_ids,
                feat_ids=expected[1:]+cand_ids,n_occ=len(expected)-1,N_w=w['N'],L_w=w['L'],status='cached',
                t1=check,**CB.ego_features(s0))
            stem='w/%06d'%k
            new_json(cache/(stem+'.json'),meta)
            npz=cache/(stem+'.npz'); tmp=Path(str(npz)+'.part')
            with tmp.open('xb') as f:
                np.savez(f,**arrays); f.flush(); os.fsync(f.fileno())
            tmp.rename(npz)
            row=dict(window_id=sid,window_index=k,status='cached',meta_file=stem+'.json',npz_file=stem+'.npz',
                meta_sha256=sha(cache/(stem+'.json')),npz_sha256=sha(npz))
            index.write(json.dumps(row)+'\n'); index.flush()
            counts['windows']+=1;counts['native_bitwise']+=1;counts['slot_identity']+=1
            included.append(k)
            hist.extend(o['history_valid_frames'] for o in w['context']+w['outside'])
            if (k+1)%100==0: print('INPUTS',k+1,flush=True)
    cuts=np.quantile(hist,[1/3,2/3]).tolist()
    # No-error metadata, fixed before all model inference.
    kept_windows=[windows[k] for k in included]
    actions=dict(native=len(kept_windows),deletion=sum(w['context_occupancy'] for w in kept_windows),
        replacement=sum(14*w['L'] for w in kept_windows),order=sum(w['context_occupancy'] for w in kept_windows))
    actions['per_seed_total']=sum(actions.values()); actions['two_seed_total']=2*actions['per_seed_total']
    timing=dict(cl165_actions=1688922,cl165_forward_seconds=1515.6,cl167_score_seconds=295.25)
    timing['forward_seconds_per_seed']=actions['per_seed_total']/1688922*1515.6
    timing['score_seconds_per_seed']=actions['per_seed_total']/1688922*295.25
    labels=json.loads((ROOT/'stage0/label_join_details.json').read_text())
    assert sha(ROOT/'stage0/label_join_details.json')=='fdd3baa92941d98e67d9c9efdfd9dd745f12802bb996f260e538eb37ba029bb3'
    label_ids={r['scenario_id'] for r in labels}
    new_json(OUT/'INCLUDED_WINDOW_INDICES.json',included)
    summary=dict(checks=counts,history_valid_tertiles=cuts,actions=actions,timing_estimate=timing,
        original_windows=5954,excluded_windows=len(excluded),final_windows=len(included),
        annotated_windows=sum(w['scenario_id'] in label_ids for w in kept_windows),
        deserialized_this_process=READ_COUNT,prior_process_deserialized=485,
        source_window_indices_preserved=True,included_indices_sha256=sha(OUT/'INCLUDED_WINDOW_INDICES.json'),
        elapsed_s=time.monotonic()-started,cache_index_sha256=sha(cache/'WINDOWS.jsonl'))
    new_json(OUT/'INPUT_SUMMARY.json',summary)
    new_json(OUT/'DONE_inputs_shared',dict(summary_sha256=sha(OUT/'INPUT_SUMMARY.json'),
        cache_index_sha256=summary['cache_index_sha256'],elapsed_s=summary['elapsed_s']))
    with (OUT/'RUN_STATE.md').open('a') as f:
        f.write('\nInput generation complete. Counts and historical speed estimates (not measurements of this run):\n')
        f.write('```json\n'+json.dumps(summary,indent=2)+'\n```\n')
    print(json.dumps(summary),flush=True)


if __name__=='__main__':
    try: main()
    except BaseException as exc:
        traceback.print_exc()
        p=OUT/'STOP_inputs_supp03'
        if not p.exists(): new_json(p,dict(reason=str(exc),time=time.strftime('%Y-%m-%dT%H:%M:%S%z')))
        sys.exit(1)
    finally:
        access_record('end',deserialized_scenarios=READ_COUNT,last_window_zero_based=LAST_WINDOW,
            done=(OUT/'DONE_inputs_shared').exists())
