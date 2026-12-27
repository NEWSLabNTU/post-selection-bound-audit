"""One Windows CPU fixture; all native history/scoring inputs generated here, no real paths."""
import csv
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace
import tempfile

import numpy as np

from wfledger.history import Window, action_key, save_cache
from wfledger.scoring import window_best
from . import features_v1 as features, convert, assemble, labels, core
from .native_scores import project_scores
from .run_pipeline import write_actions


def synthetic_window():
    def hist(x):
        tr = np.zeros((len(x),21,39), np.float32)
        tr[:,:,0] = np.asarray(x)[:,None]
        tr[:,:,features.COL_TYPE[0]] = 1
        tr[:,:,features.COL_COS] = 1
        tr[0,:,35] = 1
        return dict(obj_trajs=tr, obj_trajs_mask=np.ones((len(x),21), bool),
                    obj_trajs_pos=tr[:,:,:3].copy(), obj_trajs_last_pos=tr[:,-1,:3].copy())
    return Window(dict(recording_id='synthetic_recording', anchor_us=1000000, center_id='ego'),
                  'synthetic_day','original',('ego', *(f'slot{i:02}' for i in range(1,32))),
                  ('a','b'),hist(range(32)),hist((33,32)),
                  dict(map_polylines=np.zeros((384,30,29),np.float32),
                       map_polylines_mask=np.ones((384,30),bool),
                       track_index_to_predict=np.array(0,np.int64)))


def emit_score(root, w, seed_ix):
    root.mkdir()
    actions = [action_key(w, a) for a in w.actions]
    sh = lambda b: hashlib.sha256(b).hexdigest()
    inputs = [sh(f'generated-input-{j}'.encode()) for j, _ in enumerate(actions)]
    ledger_sha = sh(f'generated-ledger-{seed_ix}'.encode())
    base = 100.0 + 10*seed_ix
    gains, rows = [], []
    for j,(a,h) in enumerate(zip(actions,inputs)):
        if a['kind']=='R':
            gain = (float(a['slot']*2 + a['candidate']) + seed_ix) if seed_ix != 1 else -float(a['slot']*2 + a['candidate'])
            # Slots 31/a and 31/b are tied on positive seeds; receipt must choose 31/a.
            if seed_ix != 1 and a['slot']==31:
                gain = float(65+seed_ix)
        elif a['kind']=='D':
            gain = float(a['slot'])/4
        else:
            gain = 0.0
        gains.append(gain)
        rows.append(dict(window_id=w.identity, action=a, input_sha256=h,
                         gains={'top1_ade_mm': gain},
                         losses=dict(top1_ade_mm=base-gain, minade_mm=base/2-gain/2,
                                     weighted_ade_mm=base*0.75-gain*0.75,
                                     top1=int(a['kind']=='R' and a['slot']==31))))
    meta = dict(window_id=w.identity, actions=actions, input_sha256=inputs,
                candidate_ids=list(w.candidate_ids), vehicle_day=w.vehicle_day, key=w.key)
    wr = dict(window_id=w.identity, scorable=True, vehicle_day=w.vehicle_day,
              recording_id=w.key['recording_id'], best=window_best(actions,gains))
    adata=''.join(json.dumps(r)+'\n' for r in rows).encode()
    wdata=(json.dumps(wr)+'\n').encode()
    receipt=json.dumps(dict(status='passed', split='synthetic',ledger_sha256=ledger_sha,
                            actions_sha256=sh(adata),windows_sha256=sh(wdata))).encode()
    for file, blob in [('ACTIONS.jsonl',adata),('WINDOWS.jsonl',wdata),('RECEIPT.json',receipt)]:
        (root/file).write_bytes(blob)
    return sh(receipt), SimpleNamespace(sha256=ledger_sha, windows=[meta])


def main():
    with tempfile.TemporaryDirectory(prefix='policy31_synthetic_') as scratch:
        p=Path(scratch)
        w=synthetic_window()
        native_cache=p/'history'
        keys=('h5_sha256','window_manifest_sha256','projection_sha256','source_sha256')
        cache_sha=save_cache(native_cache,[w],{k: hashlib.sha256(('synthetic-'+k).encode()).hexdigest() for k in keys})
        folds=p/'folds.csv'
        folds.write_text('vehicle_day,city_stratum,fold\nsynthetic_day,synthetic,0\n',encoding='utf-8')
        f=p/'features'
        rc=features.main(['--cache',str(native_cache),'--cache-index-sha256',cache_sha,
                          '--folds-csv',str(folds),'--folds-sha256',features.sha256_file(folds),'--out',str(f)])
        assert rc==0
        slices=[]
        for i,seed in enumerate(core.SYSTEMS):
            s=p/f'score{i}'
            rsha,stub=emit_score(s,w,i)
            projection=p/f'projection{i}'
            assert project_scores(s,rsha,stub,projection)['n_actions']==94
            out=p/f'slice{i}'
            assert convert.main(['--system',str(seed),'--kind','synthetic','--actions',str(projection/'actions.csv'),
                                 '--windows',str(projection/'windows.csv'),'--store',str(projection/'store.npz'),
                                 '--cache',str(native_cache),'--features',str(f),'--out',str(out)])==0
            slices.append(out)
        out=p/'assembled'
        assemble.assemble(slices,f,out,'synthetic')
        dev=core.Dev(f)
        lab=labels.open_label_table(out,f)
        assert (dev.n,dev.n_repl,dev.n_oi,dev.n_o)==(1,1,62,31)
        assert dev.x_oi.shape==(62,111) and dev.x_o.shape==(31,43)
        assert dev.row_o[-2:].tolist()==[31,31] and dev.row_i[-2:].tolist()==[0,1]
        assert lab['D'].shape==(3,3,62) and lab['Gdel'].shape==(3,3,31)
        assert lab['D'][0,0,-2:].tolist()==[65,65] and lab['Gdel'][0,0,-1]==31/4
        assert lab['switch'][:,0].tolist()==[1,-1,1]
        assert features.X_OI_NAMES[0]=='rank_o_slot_div31'
        assert np.load(f/'index_oi.npy',allow_pickle=False)[:2,3].tolist()==[33,32]
        # One window can run a real fit/apply unit; it cannot support independent OOF folds.
        cfg=core.Config(budgets=(1,),batch=8,rank_windows=2,rank_pairs=4,threads=1,device='cpu')
        logs=[]
        result={}
        for arm in ('H_cv','G_direct','P_del','G_rank'):
            if arm=='H_cv':
                e,score,best=core.hcv_scored(dev,np.array([0]))
                pred=score
                step=None
            else:
                e=np.array([0])
                fit,_,_=core.fit_and_score(dev,lab,0,arm,{0},np.array([0]),7001,cfg,(1,),logs)
                score,best,pred,_=fit[1]
                step=1
            kind=core.kind_of(arm)
            cand=core.candidate_table(dev,lab,0,kind,{0},{step:(e,score,best,pred)})
            chosen=core.select_candidate(cand)
            actions=core.apply_threshold(dev,kind,score,best,chosen['tau'],e,pred,T=step or 0)
            component=core.components(dev,lab,0,actions)
            report=p/f'report_{arm}.csv'
            write_actions(report,dev,actions)
            with report.open(encoding='utf-8',newline='') as h:
                rows=list(csv.DictReader(h))
            assert len(rows)==1 and rows[0]['window_id']==w.identity and np.isfinite(component['U']).all()
            result[arm]=dict(apply_rows=len(rows),selection_rows=len(cand),optimizer_updates=step or 0)
        print(json.dumps(dict(result='PASS',fixture='one synthetic native Wayformer history window; no independent OOF',
                              device='cpu',slots=31,candidates=2,action_rows_per_seed=94,systems=3,
                              feature_swap=[62,111],feature_del=[31,43],strategy=result),sort_keys=True))


if __name__ == '__main__':
    main()
