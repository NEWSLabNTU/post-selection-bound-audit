"""Verify persisted rows/scores/checkpoints after an authorized original-selector rerun."""
import argparse
import ast
import hashlib
import json
from pathlib import Path
import numpy as np


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--capture',type=Path,default=Path('/root/autodl-tmp/coverage_multiseed_v3_recovery_v1'))
    p.add_argument('--root',type=Path,default=Path('/root/autodl-tmp/skill_context_selector_workspace_v2'))
    p.add_argument('--source',type=Path,default=Path('/root/autodl-tmp/run_coverage_multiseed_v3.py'))
    p.add_argument('--out',type=Path,default=Path('/root/autodl-tmp/coverage_diagnostics_v1/full_report_v1/persistence_verification.json'))
    p.add_argument('--checkpoint-replay',action='store_true',help='Inference only; no optimizer or model training')
    args=p.parse_args()
    from analyze_coverage import coverage, pair_rows, SEEDS, dump
    manifest=json.loads((args.capture/'manifest.json').read_text())
    assert manifest['status']=='complete; all 50 fold reproduction gates passed'
    assert len(manifest['completed_folds'])==50
    assert hashlib.sha256(args.source.read_bytes()).hexdigest()==manifest['original_v3_sha256']
    rows=json.loads((args.capture/'rows.json').read_text())['rows']
    pair_rows(rows,SEEDS,100,5,1e-5)
    assert len(rows)==1000
    assert len(list((args.capture/'scores').glob('*.npz')))==1000
    assert len(list(args.capture.glob('*.pt')))==50
    replay_models={}
    if args.checkpoint_replay:
        import torch
        import torch.nn as nn
        import torch.nn.functional as F
        tree=ast.parse(args.source.read_text())
        node=next(n for n in tree.body if isinstance(n,ast.ClassDef) and n.name=='Net')
        ns={'torch':torch,'nn':nn,'F':F,'COVERAGE_DIM':36}
        exec(compile(ast.Module(body=[node],type_ignores=[]),'<original-Net-only>','exec'),ns)
        Net=ns['Net']
    max_score_difference=0.
    for row in rows:
        seed,fold,arm,sid=row['seed'],row['fold'],row['variant'],row['scene']
        key=f'seed{seed}_fold{fold}_{arm}'
        with np.load(args.capture/'scores'/f'{key}_{sid}.npz',allow_pickle=False) as z:
            score=z['score'].copy()
            action_index=int(z['action_index'])
            assert float(z['U'])==row['U'] and float(z['J0'])==row['J0']
            assert np.isfinite(score).all()
            ix=int(score.argmax())
            swapped=bool(score[ix]>0)
            assert int(z['proposed_action_index'])==ix==row['proposed_action_index']
            assert swapped==row['swapped']
            assert float(score[ix])==row['score_max']
            assert action_index==(ix if swapped else -1)
            assert row['action_index']==(ix if swapped else None)
        with np.load(args.root/'prepared'/sid/'gains.npz',allow_pickle=False) as z:
            d=z['D'].ravel().astype(np.float32)
            assert float(z['J0'])==row['J0']
        assert len(score)==len(d)
        assert row['U']==(float(d[ix]) if swapped else 0.)
        if args.checkpoint_replay:
            if key not in replay_models:
                ckpt=torch.load(args.capture/(key+'.pt'),map_location='cpu',weights_only=True)
                assert (ckpt['seed'],ckpt['fold'],ckpt['variant'],ckpt['updates'])==(seed,fold,arm,100)
                assert ckpt['original_source_sha256']==manifest['original_v3_sha256']
                model=Net().to('cuda:0')
                model.load_state_dict(ckpt['state_dict'],strict=True)
                model.eval()
                replay_models[key]=(model,ckpt['coverage_mu'].numpy(),ckpt['coverage_sd'].numpy())
            model,mu,sd=replay_models[key]
            with np.load(args.root/'folds'/str(fold)/'features'/'test'/(sid+'.npz'),allow_pickle=False) as z:
                X=z['X'].astype(np.float32)
            extra=np.zeros((len(X),36),np.float32) if arm=='BASE' else ((coverage(X)-mu)/sd).astype(np.float32)
            with torch.no_grad():
                actual=model(torch.from_numpy(X).to('cuda:0'),torch.from_numpy(extra).to('cuda:0')).cpu().numpy()
            np.testing.assert_allclose(actual,score,rtol=1e-6,atol=1e-7)
            assert int(actual.argmax())==ix
            assert bool(actual[ix]>0)==swapped
            max_score_difference=max(max_score_difference,float(np.max(np.abs(actual-score))))
    result=dict(status='PASS',n_rows=1000,n_score_files=1000,n_checkpoints=50,
                verified_fold_gates=50,checkpoint_inference_replayed=args.checkpoint_replay,
                max_score_difference=max_score_difference if args.checkpoint_replay else None,
                note='Checks the new repeated run, not unavailable historical scene decisions')
    dump(args.out,result)
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
