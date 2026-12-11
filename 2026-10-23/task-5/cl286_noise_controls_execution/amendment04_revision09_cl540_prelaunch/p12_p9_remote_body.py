"""Read-only P12 then P9, with column projection; no scores, coordinates, truth or writes."""
from pathlib import Path
import csv,datetime,hashlib,json,os,sys,time,traceback
def emit(value):print(json.dumps(value,ensure_ascii=True),flush=True)
def audit(event,args):
    if event=='open' and args and isinstance(args[0],(str,bytes)):
        p=Path(os.fsdecode(args[0]));flags=args[2]
        if p.suffix.lower() in ('.h5','.hdf5') or p.name=='DEV_TRUTH_ACCESS_LOG.md':raise RuntimeError('forbidden truth/log open')
        if any(x.lower() in ('confirmation','sealed') for x in p.parts):raise RuntimeError('forbidden dataset path')
        if flags & (os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC|os.O_APPEND):raise RuntimeError('remote writes forbidden')
sys.addaudithook(audit)
import numpy as np
def load(path):return json.loads(Path(path).read_bytes())
def lines(path):
    with Path(path).open('r',encoding='utf-8') as f:
        for line in f:
            if line.strip():yield json.loads(line)
def selected(path,columns):
    # CSV syntax is read as text; only these named fields are selected or used.
    # No numerical score column is accessed, converted, hashed or returned.
    with Path(path).open('r',encoding='utf-8',newline='') as f:
        reader=csv.reader(f);header=next(reader);positions=[header.index(name) for name in columns]
        for row in reader:yield tuple(row[pos] for pos in positions)
def project_hash(h,row):h.update((json.dumps(row,ensure_ascii=True,separators=(',',':'))+'\n').encode())
results=[];p9=[];error=None;started=time.time()
try:
    cache=Path(CONFIG['paths']['cache']);crows={row['window_id']:row for row in lines(cache/'WINDOWS.jsonl')}
    data=Path(CONFIG['paths']['data'])
    for seed in sorted(BINDING['seeds']):
        original=BINDING['seeds'][seed]
        for ai in (0,1):
            beginning=time.time();ledger=data/'N2'/seed/str(ai)
            ledger_rows=list(lines(ledger/'LEDGER.jsonl'));by={row['window_id']:row for row in ledger_rows}
            assert len(by)==len(ledger_rows)==CONFIG['windows'],'ledger count/duplicate mismatch'
            # Bound scoring.py:147 sorts _ledger_rows(...).items(); do the same.
            order=sorted(by)
            actions=iter(selected(original['actions'],('window_id','a_type','o_slot','i_id')))
            windows=iter(selected(original['windows'],('window_id','vehicle_day','recording_id','L_w','n_occ')))
            ah,eh,wh,mh=(hashlib.sha256() for _ in range(4));count=0
            emit(dict(kind='P12_begin',seed=seed,amplitude_index=ai,ledger=str(ledger),windows=len(order),at=time.time()))
            for wi,wid in enumerate(order):
                lrow=by[wid];path=(ledger/lrow['file']).resolve()
                assert path.is_relative_to(ledger.resolve()),'ledger shard escaped directory'
                with np.load(path,allow_pickle=False) as z:
                    types=z['a_type'];slots=z['o_slot'];indices=z['i_index'];side=json.loads(z['side_json'].tobytes().decode('utf-8'))
                assert side['window_id']==wid and len(types)==len(slots)==len(indices)==int(lrow['n_actions']), 'shard action metadata identity/length'
                for kind,slot,index in zip(types,slots,indices):
                    expected=(wid,str(int(kind)),str(int(slot)),str(side['cand_ids'][int(index)]) if int(index)>=0 else '')
                    got=next(actions,None)
                    assert got==expected,dict(task='P12',seed=seed,amplitude_index=ai,action_row=count,expected=expected,actual=got)
                    project_hash(ah,got);project_hash(eh,expected);count+=1
                meta_path=(cache/crows[wid]['meta_file']).resolve()
                assert meta_path.is_relative_to(cache.resolve()),'cache metadata escaped directory'
                meta=load(meta_path)
                expected_window=(wid,str(meta['vehicle_day']),str(meta['recording_id']),str(len(side['cand_ids'])),str(int((types==1).sum())))
                got_window=next(windows,None)
                assert got_window==expected_window,dict(task='P12',seed=seed,amplitude_index=ai,window_index=wi,expected=expected_window,actual=got_window)
                project_hash(wh,got_window);project_hash(mh,expected_window)
                if (wi+1)%500==0:emit(dict(kind='P12_progress',seed=seed,amplitude_index=ai,windows_checked=wi+1,actions_checked=count))
            assert next(actions,None) is None and next(windows,None) is None,'historical trailing rows'
            result=dict(seed=seed,amplitude_index=ai,windows=len(order),actions=count,action_columns=4,window_metadata_columns=4,
                        historical_action_projection_sha256=ah.hexdigest(),ledger_action_projection_sha256=eh.hexdigest(),historical_window_projection_sha256=wh.hexdigest(),ledger_window_projection_sha256=mh.hexdigest(),
                        score_ledger_order='sorted window_id keys, then shard array order',ledger_storage_order_matches_emit_order=[row['window_id'] for row in ledger_rows]==order,
                        bytes_or_fields_from_scores_used=False,seconds=time.time()-beginning,passed=True)
            results.append(result);emit(dict(kind='P12_result',**result))
    seeds=sorted(BINDING['seeds'])
    for key,(s,t) in zip(('p12','p13','p23'),((seeds[0],seeds[1]),(seeds[0],seeds[2]),(seeds[1],seeds[2]))):
        parent=Path(BINDING[key]).parent;rcpath=parent/'RUN_CHECKS.json';raw=rcpath.read_bytes();record=json.loads(raw)
        recorded=record['checks']['input_sha256'];pairs=[]
        for side,seed in (('s',s),('t',t)):
            for column in ('actions','windows'):
                label=column+'_'+side;expected=BINDING['files'][seed+'_'+column]['sha256'];actual=recorded[label]
                row=dict(pair=key,side=side,seed=seed,column=column,recorded_sha256=actual,bound_sha256=expected,equal=actual==expected);pairs.append(row)
                assert actual==expected,row
        result=dict(pair=key,record=str(rcpath),record_sha256=hashlib.sha256(raw).hexdigest(),comparisons=pairs,passed=True)
        p9.append(result);emit(dict(kind='P9_result',**result))
except BaseException as exc:
    error=dict(type=type(exc).__name__,message=str(exc),traceback=traceback.format_exc())
emit(dict(kind='FINAL_RESULT',at=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),P12=results,P9=p9,error=error,seconds=time.time()-started,
          no_remote_writes=True,development_h5_opens=0,truth_gets=0,projection_only=True,source_versions=dict(python=sys.version,numpy=np.__version__)))
raise SystemExit(1 if error else 0)
