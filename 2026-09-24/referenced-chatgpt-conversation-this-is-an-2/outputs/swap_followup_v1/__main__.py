import argparse
import sys
from .analysis import run


def main():
    p=argparse.ArgumentParser(description='CPU-only, read-only follow-up analysis of archived full r1 matrices')
    sub=p.add_subparsers(dest='command',required=True)
    q=sub.add_parser('confirmation',help='Analyze unchanged observed confirmation100 workspace')
    q.add_argument('--workspace',required=True)
    q.add_argument('--output',required=True)
    q=sub.add_parser('pilot',help='Analyze unchanged old50 panel with original P1/P2 results')
    q.add_argument('--panel',required=True)
    q.add_argument('--pools',required=True)
    q.add_argument('--p1-results',required=True)
    q.add_argument('--p2-results',required=True)
    q.add_argument('--output',required=True)
    q=sub.add_parser('retrain-plan',help='Read-only 20/6/6 candidate-parent preparation; does not launch training')
    q.add_argument('--workspace',required=True)
    q.add_argument('--output',required=True)
    args=p.parse_args()
    try:
        if args.command=='retrain-plan':
            from .retrain_plan import run as prepare
            prepare(args)
        else:
            run(args)
    except (ValueError,KeyError,FileNotFoundError) as e:
        print('Stopped: '+str(e),file=sys.stderr,flush=True)
        print('Do not edit manifests or bypass checks. No model inference or training was performed.',file=sys.stderr)
        raise SystemExit(2)


if __name__=='__main__':
    main()
