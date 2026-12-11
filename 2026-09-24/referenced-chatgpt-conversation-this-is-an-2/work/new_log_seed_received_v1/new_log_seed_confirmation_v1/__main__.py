import argparse
import os
import sys


def main():
    os.environ['OMP_NUM_THREADS']='8';os.environ['MKL_NUM_THREADS']='8';os.environ['CUBLAS_WORKSPACE_CONFIG']=':4096:8'
    p=argparse.ArgumentParser(description='Fixed three seeds on unattempted Val recordings; no training')
    sub=p.add_subparsers(dest='command',required=True)
    q=sub.add_parser('export');q.add_argument('--extension',default='/root/autodl-tmp/controlled_seed_extension_workspace_v1');q.add_argument('--output',default='/root/autodl-tmp/new_log_seed_export_v1')
    for name in ('prepare','extract','run','status','worker'):
        q=sub.add_parser(name);q.add_argument('--workspace',default='/root/autodl-tmp/new_log_seed_workspace_v1')
        if name=='prepare':
            q.add_argument('--archive',default='/root/autodl-tmp/seed_checkpoints_for_new_logs_v1.tar.gz')
            q.add_argument('--previous',default='/root/autodl-tmp/confirmation_workspace_v1');q.add_argument('--assets',default='/root/autodl-tmp/confirmation_assets_v1')
        if name=='worker':q.add_argument('--model',required=True);q.add_argument('--stage',choices=('replay','infer'),required=True)
    a=p.parse_args()
    try:
        from . import workflow
        getattr(workflow,a.command)(a)
    except Exception as e:
        print('Stopped: '+type(e).__name__+': '+str(e),file=sys.stderr,flush=True)
        raise


if __name__=='__main__':main()
