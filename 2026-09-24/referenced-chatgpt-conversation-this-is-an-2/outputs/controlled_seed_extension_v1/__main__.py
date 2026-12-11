import argparse
import os
from pathlib import Path
import sys


def main():
    os.environ['OMP_NUM_THREADS']='8'
    os.environ['MKL_NUM_THREADS']='8'
    os.environ['CUBLAS_WORKSPACE_CONFIG']=':4096:8'
    parser=argparse.ArgumentParser(description='Prespecified third seed; retain old pair; full r1 and all six directions')
    commands=parser.add_subparsers(dest='command',required=True)
    default='/root/autodl-tmp/controlled_seed_extension_workspace_v1'
    for name in ('prepare','smoke','train','infer','summarize','status'):
        q=commands.add_parser(name)
        q.add_argument('--workspace',default=default)
        if name=='prepare':
            q.add_argument('--previous-diagnostics',default='/root/autodl-tmp/controlled_seed_diagnostic_workspace_v1')
        if name in ('smoke','train'):q.add_argument('--device',default='cuda:0')
        if name=='train':q.add_argument('--resume',action='store_true')
    a=parser.parse_args()
    try:
        from . import workflow
        if a.command in ('smoke','train'):
            from .protocol import verify_prepared,SEED,verify_plan
            from . import runtime
            plan,_,_,_=verify_plan(a.workspace)
            a.workspace=str(Path(a.workspace)/'training')
            c,_,_=verify_prepared(a.workspace)
            _,current=runtime.environment(c,a.device)
            if current!=plan['runtime']:raise ValueError('GPU/runtime must remain identical to original controlled pair')
            if a.command=='train':a.seed=SEED
            getattr(runtime,a.command)(a)
        else:getattr(workflow,a.command)(a)
    except (ValueError,FileNotFoundError) as e:
        print('Stopped: '+str(e),file=sys.stderr,flush=True)
        sys.exit(2)


if __name__=='__main__':main()
