import argparse
import os
from pathlib import Path

def main():
    os.environ['OMP_NUM_THREADS']='4';os.environ['MKL_NUM_THREADS']='4'
    os.environ['CUBLAS_WORKSPACE_CONFIG']=':4096:8'
    p=argparse.ArgumentParser(description='Shared-history interaction-aware frozen-skill selector')
    p.add_argument('command',choices=['prepare','smoke','fit','report','replay','backup','status','check'])
    p.add_argument('--source',default='/root/autodl-tmp/skill_future_selector_workspace_v1_1')
    p.add_argument('--output',default='/root/autodl-tmp/skill_context_selector_workspace_v2')
    p.add_argument('--device',default='cuda:0')
    args=p.parse_args();root=Path(args.output)
    if args.command=='prepare':
        from .data import prepare
        prepare(args)
    elif args.command=='status':
        from .core import read
        progress=root/'progress.json'
        print(read(progress) if progress.exists() else 'No committed progress yet')
        print('Completed outer folds:',len(list((root/'folds').glob('*/complete.json'))),'/5')
        exitfile=root/'logs/run.exitcode'
        print('Exit status:',exitfile.read_text().strip() if exitfile.exists() else 'not recorded')
        print('Saved progress is not a process-liveness check.')
    else:
        from . import workflow
        getattr(workflow,args.command)(args)

if __name__=='__main__':
    try:main()
    except Exception:
        import traceback
        traceback.print_exc()
        print('Stopped; preserve previous results and logs. Resolve the failed gate before restarting.',flush=True)
        raise SystemExit(2)
