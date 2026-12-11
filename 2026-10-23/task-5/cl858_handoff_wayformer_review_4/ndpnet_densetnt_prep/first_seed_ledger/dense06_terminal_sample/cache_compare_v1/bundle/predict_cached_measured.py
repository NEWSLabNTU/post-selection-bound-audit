"""Seed-specific prediction ledger. Invoke once per model/checkpoint; never scores labels."""
import argparse,gzip,hashlib,io,json,math,os,sqlite3,sys,time
from probe import input_digest
from pathlib import Path
import numpy as np
import torch
from shared_actions import actions
from registered_pool import eligible_ids
HERE=Path(__file__).parent
NROOT=Path('/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/sources')
DROOT=Path('/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/sources')
def sha(p):
    h=hashlib.sha256()
    with Path(p).open('rb') as f:
        for b in iter(lambda:f.read(8*1024*1024),b''):h.update(b)
    return h.hexdigest()
def check_ids(observed,expected):
    if list(observed)!=list(expected):raise ValueError('Consumed ordered physical IDs differ')
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--model',choices=['ndpnet','densetnt'],required=True);ap.add_argument('--seed',type=int,required=True)
    ap.add_argument('--checkpoint',type=Path,required=True);ap.add_argument('--inputs',type=Path,required=True);ap.add_argument('--output',type=Path,required=True)
    ap.add_argument('--tie-rehearsal',action='store_true');ap.add_argument('--device',default='cpu');ap.add_argument('--rehearsal',action='store_true');args=ap.parse_args();main_started=time.perf_counter();timings=[];input_trace=[];window_timings=[]
    assert not args.tie_rehearsal or args.rehearsal
    assert sha(args.inputs/'windows.jsonl')=='7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90'
    torch.set_num_threads(1);torch.manual_seed(args.seed);np.random.seed(args.seed)
    args.output.mkdir(parents=True,exist_ok=False)
    checkpoint_bytes=args.checkpoint.read_bytes()
    checkpoint_hash=hashlib.sha256(checkpoint_bytes).hexdigest()
    state=torch.load(io.BytesIO(checkpoint_bytes),map_location='cpu',weights_only=False)
    del checkpoint_bytes
    if args.model=='ndpnet':
        sys.path[:0]=[str(NROOT/'deps'),str(NROOT/'ndpnet/formal')]
        from womd_data import native_scene,target_graph,SingleSceneFeatures,load_scenario
        from train_womd import build_model,center_prediction
        from torch_geometric.data import Batch
        model=build_model();model.load_state_dict(state['state_dict'],strict=True)
        if not args.rehearsal:
            cfg=json.loads((args.checkpoint.parent/'training_config.json').read_text())
            assert args.checkpoint.name=='epoch32.ckpt' and state['epoch']==32 and cfg['seed']==args.seed and cfg['members']==387903
            assert state['global_step']==math.ceil(cfg['members']/(cfg['batch_size']*cfg['accumulate']))*32
        features=None  # load_scenario installs native map protobuf classes before feature initialization
    else:
        sys.path[:0]=[str(DROOT/'densetnt/formal')]
        from womd_dense import model_args,VectorNet
        import scenario_to_m2i_cached as bridge
        from google.protobuf import descriptor_pb2,descriptor_pool,message_factory
        pool=descriptor_pool.DescriptorPool()
        for d in descriptor_pb2.FileDescriptorSet.FromString((HERE/'scenario_descriptor_set.pb').read_bytes()).file:pool.Add(d)
        cls=message_factory.GetMessageClass(pool.FindMessageTypeByName('waymo.open_dataset.Scenario'))
        dargs=model_args(args.output);dargs.do_train=False;dargs.do_eval=True
        model=VectorNet(dargs);model.load_state_dict(state['model'],strict=True)
        if not args.rehearsal:
            expected_order={20261006:'0ac5dd553f093291dc618f186bba06f6e3b7b1b9e0f6a9992a285342bead653d',20261007:'2aaba10e6c563ce7fbffa5faf46c7e20958ba2384c03d7ce9c3c77813dafc611'}
            assert args.checkpoint.name=='last.pt' and state['epoch']==30 and state['run']==dict(seed=args.seed,order_sha256=expected_order[args.seed],members=387903,batch_size=16,updates_per_epoch=24244)
    model.to(args.device).eval();del state
    rows=[json.loads(x) for x in (args.inputs/'windows.jsonl').read_text().splitlines()]
    if args.tie_rehearsal:rows=[next(r for r in rows if r['window_id']=='c9584e07f386939f')]
    elif args.rehearsal:rows=[next(r for r in rows if r['outside'] and len(r['roster'])>2)]
    assert args.rehearsal and args.model=='densetnt'
    assert len(rows)==1 and rows[0]['window_id']=='637f20cafde22ff8' and rows[0]['sdc_id']==2406
    torch.cuda.synchronize()
    actions_started=time.perf_counter()
    db=sqlite3.connect(args.output/'predictions.sqlite')
    db.execute('CREATE TABLE metadata (key TEXT PRIMARY KEY,value TEXT)')
    db.execute('CREATE TABLE predictions (model TEXT,seed INTEGER,checkpoint_sha256 TEXT,window_id TEXT,sdc_id INTEGER,anchor INTEGER,action TEXT,consumed_ids TEXT,outgoing INTEGER,incoming INTEGER,top_index INTEGER,xy60 BLOB,scores BLOB,PRIMARY KEY(window_id,action)) WITHOUT ROWID')
    metadata=dict(model=args.model,seed=args.seed,checkpoint=str(args.checkpoint),checkpoint_sha256=checkpoint_hash,rehearsal=args.rehearsal,frame='WOMD world xy metres',xy_dtype='<f8',xy_shape=[6,60,2],scores_dtype='<f8',mode_order='native unchanged; zero-based; top_index=argmax(scores)',comparison='xy60[:, :30, :]',action_table_sha256=sha(args.inputs/'windows.jsonl'),adapter_sha256=sha(__file__),action_code_sha256=sha(HERE/'shared_actions.py'))
    db.executemany('INSERT INTO metadata VALUES (?,?)',[(k,json.dumps(v)) for k,v in metadata.items()]);db.commit()
    evidence=[];count=0
    with torch.inference_mode():
        for row in rows:
            window_started=time.perf_counter()
            raw=gzip.decompress((args.inputs/row['payload']).read_bytes());assert hashlib.sha256(raw).hexdigest()==row['payload_sha256']
            if args.model=='ndpnet':
                scene=load_scenario(raw,(HERE/'scenario_descriptor_set.pb').read_bytes())
                if features is None:features=SingleSceneFeatures(str(args.output/'feature_runtime'),split='test',num_historical_steps=21,num_future_steps=60)
                record=native_scene(scene,features,[row['sdc_id']])
                pool=eligible_ids(scene);accepted=row['roster']+row['outside']
                assert len(accepted)==len(set(accepted)) and set(pool)==set(accepted)
                assert set(record['ranks'][row['sdc_id']])==set(accepted)
            else:
                scene=cls.FromString(raw);worldmap=bridge.roadgraph(scene)
                history_cache=bridge.WindowHistoryCache(scene,row['roster']+row['outside'],row['sdc_id'])
                # Independent reference: build directly from protobuf, not cache slots.
                reference_tracks={t.id:t for t in scene.tracks}
                reference={}
                for track_id in row['roster']+row['outside']:
                    track=reference_tracks[track_id]
                    expected=np.asarray([[(v.center_x,v.center_y,v.length,v.width,v.heading,v.velocity_x,v.velocity_y) for v in track.states[:21]]],np.float32)
                    expected[:,:,:2]=bridge.utils_cython.get_normalized(expected[:,:,:2],history_cache.normalizer)
                    reference[track_id]=(expected[0],np.asarray([v.valid for v in track.states[:21]]),track.object_type)
            window_timings.append(time.perf_counter()-window_started)
            selected=actions(row,args.rehearsal and not args.tie_rehearsal)
            if args.tie_rehearsal:selected=(a for a in selected if a[0]=='R:1:194')
            for key,roster,outgoing,incoming in selected:
                action_started=time.perf_counter()
                if args.tie_rehearsal:assert outgoing==302 and incoming==3213 and roster[-1]==3213
                if args.model=='ndpnet':
                    graph=Batch.from_data_list([target_graph(record,row['sdc_id'],roster,training=False)]).to(args.device)
                    consumed=graph['agent'].id.tolist();check_ids(consumed,roster)
                    modes,scores,_=center_prediction(model,graph)
                    local=modes[0,:,:,:2].cpu().numpy().astype(np.float64);scores=scores[0].cpu().numpy()
                    x,y,h=row['pose'];c,s=math.cos(h),math.sin(h)
                    xy=local@np.array([[c,s],[-s,c]])+np.array([x,y])
                else:
                    # Verify ordered physical state rows at the native Cython encoder boundary.
                    original=bridge.utils_cython.get_agents;capture={}
                    def capture_agents(states,valid,types,*rest,**kwargs):
                        capture.update(states=states.copy(),valid=valid.copy(),types=types.copy())
                        result=original(states,valid,types,*rest,**kwargs);capture['spans']=result[1].copy();return result
                    bridge.utils_cython.get_agents=capture_agents
                    prepare_started=time.perf_counter()
                    try:item=bridge.vector_input(scene,roster,20,60,dargs,False,worldmap,history_cache=history_cache)
                    finally:bridge.utils_cython.get_agents=original
                    prepare_seconds=time.perf_counter()-prepare_started
                    verify_started=time.perf_counter()
                    expected=np.stack([reference[i][0] for i in roster])
                    assert np.array_equal(capture['states'],expected)
                    assert np.array_equal(capture['valid'],np.stack([reference[i][1] for i in roster]))
                    assert capture['types'].tolist()==[reference[i][2] for i in roster]
                    assert capture['spans'].tolist()==[[20*i,20*(i+1)] for i in range(len(roster))]
                    assert item['map_start_polyline_idx']==len(roster)
                    consumed=list(roster);check_ids(consumed,roster)
                    verify_seconds=time.perf_counter()-verify_started
                    trace_started=time.perf_counter()
                    input_trace.append(dict(action=key,consumed=list(consumed),digest=input_digest(item,capture)))
                    trace_seconds=time.perf_counter()-trace_started
                    torch.cuda.synchronize();forward_started=time.perf_counter()
                    result=model([item],torch.device(args.device));xy=np.asarray(result[0][0]);scores=np.asarray(result[1][0])
                    torch.cuda.synchronize();forward_seconds=time.perf_counter()-forward_started
                assert xy.shape==(6,60,2) and scores.shape==(6,) and np.isfinite(xy).all() and np.isfinite(scores).all()
                top=int(scores.argmax());xy=np.asarray(xy,dtype='<f8');scores=np.asarray(scores,dtype='<f8')
                db.execute('INSERT INTO predictions VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)',(args.model,args.seed,checkpoint_hash,row['window_id'],row['sdc_id'],20,key,json.dumps(consumed),outgoing,incoming,top,xy.tobytes(),scores.tobytes()))
                timings.append(dict(action=key,prepare_seconds=prepare_seconds,verify_seconds=verify_seconds,trace_seconds=trace_seconds,forward_seconds=forward_seconds,total_seconds=time.perf_counter()-action_started))
                count+=1
                if args.rehearsal:evidence.append(dict(window_id=row['window_id'],action=key,outgoing=outgoing,incoming=incoming,consumed_ids=consumed,top_index=top,scores=scores.tolist(),xy60=xy.tolist(),pose=row['pose']))
            db.commit()
    actual=db.execute('SELECT COUNT(*) FROM predictions').fetchone()[0];assert actual==count
    if args.rehearsal:
        assert count==(1 if args.tie_rehearsal else 4)
        for key,ids,top,blob,scoreblob in db.execute('SELECT action,consumed_ids,top_index,xy60,scores FROM predictions'):
            e=next(e for e in evidence if e['action']==key)
            assert json.loads(ids)==e['consumed_ids'] and top==e['top_index']
            assert np.array_equal(np.frombuffer(blob,dtype='<f8').reshape(6,60,2),e['xy60'])
            assert np.array_equal(np.frombuffer(scoreblob,dtype='<f8'),e['scores'])
        (args.output/'rehearsal.json').write_text(json.dumps(evidence))
    db.close()
    (args.output/'input_trace.json').write_text(json.dumps(input_trace,indent=2))
    (args.output/'timing.json').write_text(json.dumps(dict(window_prepare_seconds=window_timings,actions=timings,post_initialization_seconds=time.perf_counter()-actions_started,main_seconds=time.perf_counter()-main_started),indent=2))
    summary=dict(**metadata,predictions=count,sqlite_bytes=(args.output/'predictions.sqlite').stat().st_size,prediction_sha256=sha(args.output/'predictions.sqlite'))
    (args.output/'receipt.json').write_text(json.dumps(summary,indent=2));print('LEDGER_RESULT',json.dumps(summary),flush=True)
if __name__=='__main__':main()
