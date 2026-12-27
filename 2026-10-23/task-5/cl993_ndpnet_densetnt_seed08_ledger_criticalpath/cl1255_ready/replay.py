import sys
from pathlib import Path
if not __debug__ or sys.argv[1:]!=['CL1255A']:raise SystemExit(22)
J=Path('/mnt/p5plus/thsxw/cl1255_dense08_replay')
W=Path('/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203')
N=Path('/var/tmp/thsxw_dense08_root_20261211')
HERE=W/'entry_s08'
assert Path.cwd()==HERE and Path(__file__)==J/'replay.py'
sys.path[0]=str(HERE)
import argparse,gzip,hashlib,io,json,math,os,sqlite3,sys
from pathlib import Path
import numpy as np
import torch
from shared_actions import actions
from registered_pool import eligible_ids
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

    import time
    start=time.monotonic()
    ref=N/'ledger_densetnt_20261008'
    info=json.loads((ref/'receipt.json').read_text())
    args=argparse.Namespace(model='densetnt',seed=20261008,device='cuda:0',checkpoint=N/'checkpoints/densetnt/20261008/last.pt',inputs=W/'native_v1',output=J/'output',rehearsal=False,tie_rehearsal=False)
    assert str(args.checkpoint)==info['checkpoint'] and info['model']==args.model and info['seed']==args.seed
    assert np.__version__=='1.26.4' and Path(np.__file__).is_relative_to(W/'runtime/dense06_np1264')
    assert Path(torch.__file__).is_relative_to(W/'venv') and str(torch.__version__)=='2.8.0+cu128'
    assert sha(HERE/'predict_ledger_133.py')==info['adapter_sha256'] and sha(HERE/'shared_actions.py')==info['action_code_sha256']
    assert info['xy_dtype']==info['scores_dtype']=='<f8' and info['xy_shape']==[6,60,2]
    db=sqlite3.connect((ref/'predictions.sqlite').as_uri()+'?mode=ro&immutable=1',uri=True)
    md={k:json.loads(v) for k,v in db.execute('SELECT key,value FROM metadata')}
    for k in ('model','seed','checkpoint','checkpoint_sha256','action_table_sha256','adapter_sha256','action_code_sha256','xy_dtype','xy_shape','scores_dtype','mode_order','comparison','rehearsal'):
        assert md[k]==info[k],k
    todo=json.loads((J/'selected.json').read_text())
    prior=json.loads((J/'prior.json').read_text())
    assert len(todo)==len(set((w,k) for w,k,t in todo))==47 and len(prior)==len(todo)
    assert all(prior[i]==[w,k,'uncovered'] for i,(w,k,t) in enumerate(todo))
    assert sha(args.inputs/'windows.jsonl')=='7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90'
    torch.set_num_threads(1);torch.manual_seed(args.seed);np.random.seed(args.seed)
    args.output.mkdir(parents=True,exist_ok=False)
    checkpoint_bytes=args.checkpoint.read_bytes()
    checkpoint_hash=hashlib.sha256(checkpoint_bytes).hexdigest()

    assert checkpoint_hash==info['checkpoint_sha256']
    state=torch.load(io.BytesIO(checkpoint_bytes),map_location='cpu',weights_only=False)
    del checkpoint_bytes

    if args.model=='densetnt':
        sys.path[:0]=[str(DROOT/'densetnt/formal')]
        from womd_dense import model_args,VectorNet
        import scenario_to_m2i as bridge
        from google.protobuf import descriptor_pb2,descriptor_pool,message_factory
        pool=descriptor_pool.DescriptorPool()
        for d in descriptor_pb2.FileDescriptorSet.FromString((HERE/'scenario_descriptor_set.pb').read_bytes()).file:pool.Add(d)
        cls=message_factory.GetMessageClass(pool.FindMessageTypeByName('waymo.open_dataset.Scenario'))
        dargs=model_args(args.output);dargs.do_train=False;dargs.do_eval=True
        model=VectorNet(dargs);model.load_state_dict(state['model'],strict=True)
        if not args.rehearsal:
            expected_order={20261006:'0ac5dd553f093291dc618f186bba06f6e3b7b1b9e0f6a9992a285342bead653d',20261007:'2aaba10e6c563ce7fbffa5faf46c7e20958ba2384c03d7ce9c3c77813dafc611',20261008:'9e516fca6f479349c235a7141ced33317e56c34e97a0074e682771620e6ca34d'}
            assert args.checkpoint.name=='last.pt' and state['epoch']==30 and state['run']==dict(seed=args.seed,order_sha256=expected_order[args.seed],members=387903,batch_size=16,updates_per_epoch=24244)
    model.to(args.device).eval();del state
    rows=[json.loads(x) for x in (args.inputs/'windows.jsonl').read_text().splitlines()]

    assert Path(bridge.__file__).is_relative_to(DROOT/'densetnt/formal')
    assert Path(bridge.utils_cython.__file__).is_relative_to(DROOT/'densetnt/formal/native')
    table={r['window_id']:r for r in rows}
    assert len(table)==len(rows)==5858
    with torch.inference_mode():
        for idx,(wid,act,chosen) in enumerate(todo):
            assert json.loads((J/'prior.json').read_text())[idx]==[wid,act,'uncovered']
            row=table[wid]
            assert row['payload']=='payloads/'+wid+'.pb.gz'
            selected=[a for a in actions(row) if a[0]==act]
            assert len(selected)==1
            key,roster,outgoing,incoming=selected[0]
            got=db.execute('SELECT model,seed,checkpoint_sha256,window_id,sdc_id,anchor,action,consumed_ids,outgoing,incoming,top_index,xy60,scores FROM predictions WHERE window_id=? AND action=?',(wid,key)).fetchall()
            assert len(got)==1
            item0=got[0]
            assert item0[:10]==(args.model,args.seed,checkpoint_hash,wid,row['sdc_id'],20,key,json.dumps(roster),outgoing,incoming)
            rt,rx,rs=item0[10:]
            rx=np.frombuffer(rx,'<f8').reshape(6,60,2)[:,:30,:]
            rs=np.frombuffer(rs,'<f8').reshape(6)
            assert np.isfinite(rx).all() and np.isfinite(rs).all() and rt==chosen==int(rs.argmax())
            raw=gzip.decompress((args.inputs/row['payload']).read_bytes());assert hashlib.sha256(raw).hexdigest()==row['payload_sha256']

            if args.model=='densetnt':
                scene=cls.FromString(raw);worldmap=bridge.roadgraph(scene)
            for key,roster,outgoing,incoming in selected:

                if args.model=='densetnt':
                    # Verify ordered physical state rows at the native Cython encoder boundary.
                    original=bridge.utils_cython.get_agents;capture={}
                    def capture_agents(states,valid,types,*rest,**kwargs):
                        capture.update(states=states.copy(),valid=valid.copy(),types=types.copy())
                        result=original(states,valid,types,*rest,**kwargs);capture['spans']=result[1].copy();return result
                    bridge.utils_cython.get_agents=capture_agents
                    try:item=bridge.vector_input(scene,roster,20,60,dargs,False,worldmap)
                    finally:bridge.utils_cython.get_agents=original
                    tracks={t.id:t for t in scene.tracks}
                    expected=np.asarray([[ (v.center_x,v.center_y,v.length,v.width,v.heading,v.velocity_x,v.velocity_y) for v in tracks[i].states[:21]] for i in roster],np.float32)
                    expected[:,:,:2]=bridge.utils_cython.get_normalized(expected[:,:,:2],item['normalizer'])
                    assert np.array_equal(capture['states'],expected)
                    assert np.array_equal(capture['valid'],[[v.valid for v in tracks[i].states[:21]] for i in roster])
                    assert capture['types'].tolist()==[tracks[i].object_type for i in roster]
                    assert capture['spans'].tolist()==[[20*i,20*(i+1)] for i in range(len(roster))]
                    assert item['map_start_polyline_idx']==len(roster)
                    consumed=list(roster);check_ids(consumed,roster)

                    with (J/('started_%02d'%idx)).open('x') as marker:marker.write(str(idx))
                    print('BEGIN',idx,key.split(':')[0],flush=True)
                    result=model([item],torch.device(args.device));xy=np.asarray(result[0][0]);scores=np.asarray(result[1][0])
                assert xy.shape==(6,60,2) and scores.shape==(6,) and np.isfinite(xy).all() and np.isfinite(scores).all()
                top=int(scores.argmax());xy=np.asarray(xy,dtype='<f8');scores=np.asarray(scores,dtype='<f8')

                xx=xy[:,:30,:]
                equal_xy=xx.tobytes()==rx.tobytes()
                equal_scores=scores.tobytes()==rs.tobytes()
                metrics=dict(index=idx,group=key.split(':')[0],xy_equal=equal_xy,scores_equal=equal_scores,top_equal=bool(top==rt),max_xy=float(np.abs(xx-rx).max()),max_score=float(np.abs(scores-rs).max()),elapsed_s=time.monotonic()-start)
                print('RESULT',json.dumps(metrics),flush=True)
                if not (equal_xy and equal_scores and top==rt):raise SystemExit(3)
    print('COMPLETE',len(todo),flush=True)
main()
