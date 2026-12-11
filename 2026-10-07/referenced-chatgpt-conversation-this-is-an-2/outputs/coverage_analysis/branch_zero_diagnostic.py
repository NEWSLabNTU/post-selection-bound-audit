"""Diagnostic only: zero coverage input in already trained COVERAGE checkpoints. No fitting."""
import argparse,ast,json
from pathlib import Path
import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F
from analyze_coverage import coverage,table,dump


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--capture',type=Path,default=Path('/root/autodl-tmp/coverage_multiseed_v3_recovery_v1'))
    p.add_argument('--root',type=Path,default=Path('/root/autodl-tmp/skill_context_selector_workspace_v2'))
    p.add_argument('--source',type=Path,default=Path('/root/autodl-tmp/run_coverage_multiseed_v3.py'))
    p.add_argument('--report',type=Path,default=Path('/root/autodl-tmp/coverage_diagnostics_v1/full_report_v1'))
    p.add_argument('--scenes',nargs='+',default=['0473517ac5465df7__0','311393c245f35d9d__0',
                                               '039381c771f1590a__0','04fb968f062c5d8e__0','688d2ed8f2a6558e__0'])
    args=p.parse_args()
    tree=ast.parse(args.source.read_text())
    node=next(n for n in tree.body if isinstance(n,ast.ClassDef) and n.name=='Net')
    ns={'torch':torch,'nn':nn,'F':F,'COVERAGE_DIM':36}
    exec(compile(ast.Module(body=[node],type_ignores=[]),'<frozen-original-Net>','exec'),ns)
    rows=json.loads((args.capture/'rows.json').read_text())['rows']
    models,output={},[]
    for row in rows:
        if row['variant']!='COVERAGE' or row['scene'] not in args.scenes:
            continue
        seed,fold,sid=row['seed'],row['fold'],row['scene']
        key=f'seed{seed}_fold{fold}_COVERAGE'
        if key not in models:
            ckpt=torch.load(args.capture/(key+'.pt'),map_location='cpu',weights_only=True)
            model=ns['Net']().to('cuda:0')
            model.load_state_dict(ckpt['state_dict'],strict=True)
            model.eval()
            models[key]=(model,ckpt['coverage_mu'].numpy(),ckpt['coverage_sd'].numpy())
        model,mu,sd=models[key]
        with np.load(args.root/'folds'/str(fold)/'features'/'test'/(sid+'.npz'),allow_pickle=False) as z:
            X=z['X'].astype(np.float32)
        with np.load(args.root/'prepared'/sid/'gains.npz',allow_pickle=False) as z:
            d=z['D'].astype(np.float32).ravel()
        full_extra=((coverage(X)-mu)/sd).astype(np.float32)
        with torch.no_grad():
            base=torch.from_numpy(X).to('cuda:0')
            full=model(base,torch.from_numpy(full_extra).to('cuda:0')).cpu().numpy()
            zero=model(base,torch.zeros((len(X),36),device='cuda:0')).cpu().numpy()
        with np.load(args.capture/'scores'/f'{key}_{sid}.npz',allow_pickle=False) as z:
            np.testing.assert_array_equal(full,z['score'])
        ix=int(zero.argmax())
        swap=bool(zero[ix]>0)
        m=len(d)//18
        output.append(dict(scene=sid,seed=seed,fold=fold,
            original_COVERAGE_U=row['U'],original_outgoing=row['action_index']//m if row['swapped'] else None,
            zero_branch_U=float(d[ix]) if swap else 0.,zero_branch_swapped=swap,
            zero_branch_action_index=ix if swap else None,zero_branch_outgoing=ix//m if swap else None,
            full_minus_zero_U=row['U']-(float(d[ix]) if swap else 0.),
            note='Same COVERAGE-trained weights; inference intervention, not a retrained BASE comparator'))
    assert len(output)==5*len(args.scenes)
    table(args.report/'branch_zero_diagnostic.csv',output)
    summary=[dict(scene=sid,n_seeds=5,
        full_U_mean=float(np.mean([r['original_COVERAGE_U'] for r in output if r['scene']==sid])),
        zero_branch_U_mean=float(np.mean([r['zero_branch_U'] for r in output if r['scene']==sid])),
        full_minus_zero_U_mean=float(np.mean([r['full_minus_zero_U'] for r in output if r['scene']==sid])),
        original_outgoing_slots=[r['original_outgoing'] for r in output if r['scene']==sid],
        zero_branch_outgoing_slots=[r['zero_branch_outgoing'] for r in output if r['scene']==sid]) for sid in args.scenes]
    dump(args.report/'branch_zero_summary.json',summary)
    print(json.dumps(summary,indent=2))


if __name__=='__main__':
    main()
