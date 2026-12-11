import argparse
import os
from pathlib import Path

def main():
    os.environ['OMP_NUM_THREADS']='4'
    os.environ['MKL_NUM_THREADS']='4'
    os.environ['CUBLAS_WORKSPACE_CONFIG']=':4096:8'
    p=argparse.ArgumentParser(description='Frozen-skill future selector: grouped exploratory pilot')
    p.add_argument('command',choices=['export-ego-fix','repair','smoke','fit','report','replay','backup','status'])
    p.add_argument('--output',default='/root/autodl-tmp/skill_future_selector_workspace_v1_1')
    p.add_argument('--previous',default='/root/autodl-tmp/skill_future_selector_workspace_v1')
    p.add_argument('--patch',default='/root/autodl-tmp/skill_selector_ego_velocity_patch_v1_1.json')
    p.add_argument('--reference',default='/root/autodl-tmp/val_r2_three_seed_workspace_v1')
    p.add_argument('--data-root',default='/root/autodl-tmp/nuplan_confirmation_v1_1/databases')
    p.add_argument('--map-root',default='/root/autodl-tmp/confirmation_assets_v1/maps')
    p.add_argument('--device',default='cuda:0')
    args=p.parse_args()
    if args.command=='status':
        root=Path(args.output)
        print('Prepared scenes:',len(list((root/'prepared').glob('*/complete.json'))),'/100')
        print('Completed outer folds:',len(list((root/'folds').glob('*/complete.json'))),'/5')
        print('Smoke gate:',(root/'smoke/gate.json').is_file())
        print('Selection summary:',(root/'tables/summary.json').is_file())
        print('Native replay/timing:',(root/'tables/replay_latency.json').is_file())
        path=root/'logs/run.exitcode'
        print('Exit status:',path.read_text().strip() if path.exists() else 'not recorded')
        print('Saved progress does not prove process liveness.')
    elif args.command in ('export-ego-fix','repair'):
        from .fix import export_patch, repair
        (export_patch if args.command=='export-ego-fix' else repair)(args)
    else:
        from . import workflow
        getattr(workflow,args.command)(args)

if __name__=='__main__':
    try:
        main()
    except Exception:
        import traceback
        traceback.print_exc()
        print('Stopped; preserve logs and existing outputs. Do not bypass alignment/leakage gates.',flush=True)
        raise SystemExit(2)
