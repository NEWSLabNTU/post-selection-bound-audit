import argparse
import subprocess
import sys
from pathlib import Path


def main():
    p=argparse.ArgumentParser(description='Frozen common-panel full-r1 oracle transfer pilots')
    sub=p.add_subparsers(dest='command',required=True)
    q=sub.add_parser('inventory',help='Read-only checkpoint/source inventory; no GPU')
    q.add_argument('--project',required=True)
    q.add_argument('--search-roots',nargs='*',default=[])
    q.add_argument('--output',required=True)
    q=sub.add_parser('configure',help='Generate known checkpoint paths; no inference')
    q.add_argument('--project',required=True)
    q.add_argument('--output',required=True)
    q=sub.add_parser('panel',help='Freeze an outcome-blind recording-balanced common panel')
    q.add_argument('--pools',required=True)
    q.add_argument('--groups-audit',required=True)
    q.add_argument('--output',required=True)
    q.add_argument('--size',type=int,default=50)
    q.add_argument('--seed',type=int,default=20260930)
    q=sub.add_parser('probe-direct',help='Inspect native direct model output before enabling it')
    q.add_argument('--spec',required=True)
    q.add_argument('--panel',required=True)
    q.add_argument('--pools',required=True)
    q.add_argument('--device',default='cuda:0')
    q.add_argument('--output',required=True)
    for name in ['infer','run']:
        q=sub.add_parser(name,help='One-model inference' if name=='infer' else 'Sequential isolated model workers')
        q.add_argument('--config',required=True)
        q.add_argument('--panel',required=True)
        q.add_argument('--pools',required=True)
        q.add_argument('--output',required=True)
        q.add_argument('--device',default='cuda:0')
        if name=='infer':q.add_argument('--model',required=True)
        else:q.add_argument('--models',nargs='+',required=True)
    q=sub.add_parser('summarize',help='Verify and analyze complete shared results; NumPy only')
    q.add_argument('--panel',required=True)
    q.add_argument('--pools',required=True)
    q.add_argument('--results',required=True)
    q.add_argument('--models',nargs='+',required=True)
    q.add_argument('--bootstrap',type=int,default=2000)
    q.add_argument('--output',required=True)
    args=p.parse_args()
    if args.command=='inventory':
        from .audit import inventory
        inventory(args)
    elif args.command=='configure':
        from .audit import configure
        configure(args)
    elif args.command=='panel':
        from .panel import prepare
        prepare(args)
    elif args.command=='probe-direct':
        from .audit import probe_direct
        probe_direct(args)
    elif args.command=='infer':
        from .inference import infer
        infer(args)
    elif args.command=='run':
        from .inference import model_spec
        from .common import validate_panel
        validate_panel(args.panel,args.pools)
        for model in args.models:model_spec(args.config,model)
        # Each native repo calls its package "Wayformer". Fresh interpreters
        # prevent accidental module/class reuse across independent source roots.
        package_parent=str(Path(__file__).resolve().parent.parent)
        import os
        env=dict(os.environ)
        env['PYTHONPATH']=package_parent+os.pathsep+env.get('PYTHONPATH','')
        for model in args.models:
            cmd=[sys.executable,'-u','-m','transfer_pilots_p2_v1','infer',
                 '--config',str(Path(args.config).resolve()),'--panel',str(Path(args.panel).resolve()),
                 '--pools',str(Path(args.pools).resolve()),'--output',str(Path(args.output).resolve()),
                 '--device',args.device,'--model',model]
            subprocess.run(cmd,check=True,env=env)
    else:
        if args.bootstrap < 200: p.error('Use at least 200 descriptive bootstrap repetitions')
        from .analysis import summarize
        summarize(args)


if __name__=='__main__':main()
