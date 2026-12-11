import argparse
import os
import sys


def main():
    os.environ['OMP_NUM_THREADS']='8'
    os.environ['MKL_NUM_THREADS']='8'
    os.environ['CUBLAS_WORKSPACE_CONFIG']=':4096:8'
    parser=argparse.ArgumentParser(description='Complete full-pool r2 on the fixed observed Val100 and three controlled seeds')
    sub=parser.add_subparsers(dest='command',required=True)
    q=sub.add_parser('export')
    q.add_argument('--extension',default='/root/autodl-tmp/controlled_seed_extension_workspace_v1')
    q.add_argument('--output',default='/root/autodl-tmp/val_r2_reference_export_v1')
    for name in ('prepare','run','status','worker','backup'):
        q=sub.add_parser(name)
        q.add_argument('--workspace',default='/root/autodl-tmp/val_r2_three_seed_workspace_v1')
        if name=='prepare':
            q.add_argument('--archive',default='/root/autodl-tmp/val100_three_seed_r1_reference_v1.tar.gz')
            q.add_argument('--new-logs',default='/root/autodl-tmp/new_log_seed_workspace_v1')
            q.add_argument('--previous',default='/root/autodl-tmp/confirmation_workspace_v1')
        if name=='worker':
            q.add_argument('--model',required=True,choices=('skillformer_seed_20261003','skillformer_seed_20261004','skillformer_seed_20261005'))
            q.add_argument('--stage',required=True,choices=('benchmark','infer'))
        if name=='backup':
            q.add_argument('--output',default='/root/autodl-tmp/val_r2_three_seed_results_v1.tar.gz')
    a=parser.parse_args()
    try:
        from . import workflow
        if a.command=='worker':
            from .locking import lock
            from pathlib import Path
            with lock(Path(a.workspace)/('worker_'+a.model+'.lock')):
                getattr(workflow,a.stage)(a)
        elif a.command=='run':
            from .locking import lock
            from pathlib import Path
            with lock(Path(a.workspace)/'pipeline.lock'):
                workflow.run(a)
        else:
            getattr(workflow,a.command)(a)
    except Exception as exc:
        print('Stopped: '+type(exc).__name__+': '+str(exc),file=sys.stderr,flush=True)
        raise


if __name__=='__main__':
    main()
