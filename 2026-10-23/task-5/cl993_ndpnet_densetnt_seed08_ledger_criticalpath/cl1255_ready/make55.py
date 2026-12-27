from pathlib import Path
import json,hashlib
p=Path(__file__).resolve().parent
original=p.parent/'dense08_ledger/entry_s08/predict_ledger_133.py'
assert hashlib.sha256(original.read_bytes()).hexdigest()=='cbe4d07fa950cd9380ffe7bf433b13ca09460630f70c2c9b771e256a80e4bf9e'
lines=original.read_text().splitlines(True)
def section(a,b):return ''.join(lines[a-1:b])
code="""import sys
from pathlib import Path
if not __debug__ or sys.argv[1:]!=['CL1255A']:raise SystemExit(22)
J=Path('/mnt/p5plus/thsxw/cl1255_dense08_replay')
W=Path('/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203')
N=Path('/var/tmp/thsxw_dense08_root_20261211')
HERE=W/'entry_s08'
assert Path.cwd()==HERE and Path(__file__)==J/'replay.py'
sys.path[0]=str(HERE)
"""+section(2,7)+section(9,18)+"""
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
"""+section(24,28)+"""
    assert checkpoint_hash==info['checkpoint_sha256']
"""+section(29,30)+"""
    if args.model=='densetnt':
"""+section(43,56)+"""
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
"""+section(67,67)+"""
            if args.model=='densetnt':
"""+section(76,76)+section(79,79)+"""
                if args.model=='densetnt':
"""+section(89,105)+"""
                    with (J/('started_%02d'%idx)).open('x') as marker:marker.write(str(idx))
                    print('BEGIN',idx,key.split(':')[0],flush=True)
"""+section(106,108)+"""
                xx=xy[:,:30,:]
                equal_xy=xx.tobytes()==rx.tobytes()
                equal_scores=scores.tobytes()==rs.tobytes()
                metrics=dict(index=idx,group=key.split(':')[0],xy_equal=equal_xy,scores_equal=equal_scores,top_equal=bool(top==rt),max_xy=float(np.abs(xx-rx).max()),max_score=float(np.abs(scores-rs).max()),elapsed_s=time.monotonic()-start)
                print('RESULT',json.dumps(metrics),flush=True)
                if not (equal_xy and equal_scores and top==rt):raise SystemExit(3)
    print('COMPLETE',len(todo),flush=True)
main()
"""
compile(code,'replay.py','exec')
with (p/'replay.py').open('x',newline='\n') as f:f.write(code)
with (p/'prior.json').open('x') as f:json.dump([[w,k,'uncovered'] for w,k,t in json.loads((p/'selected.json').read_text())],f)
