import argparse
import importlib
import os
import sys


def main():
    os.environ['OMP_NUM_THREADS'] = '8'
    os.environ['MKL_NUM_THREADS'] = '8'
    os.environ['CUBLAS_WORKSPACE_CONFIG'] = ':4096:8'
    p = argparse.ArgumentParser(description='Controlled two-seed predictor training; numeric mini cache only')
    s = p.add_subparsers(dest='command', required=True)
    q = s.add_parser('prepare', help='CPU-only verify/freeze data and training contract')
    q.add_argument('--samples', default='/root/autodl-tmp/mini_training_samples_v1')
    q.add_argument('--models', default='/root/autodl-tmp/confirmation_workspace_v1/models.json')
    q.add_argument('--panel', default='/root/autodl-tmp/confirmation_workspace_v1/panel/panel.json')
    q.add_argument('--output', default='/root/autodl-tmp/controlled_seed_workspace_v1_1')
    for command in ('smoke', 'train', 'status'):
        q = s.add_parser(command)
        q.add_argument('--workspace', default='/root/autodl-tmp/controlled_seed_workspace_v1_1')
        if command != 'status':
            q.add_argument('--device', default='cuda:0')
        if command == 'train':
            q.add_argument('--seed', type=int, required=True)
            q.add_argument('--resume', action='store_true', help='Resume only from a completed-epoch checkpoint')
    a = p.parse_args()
    module = 'protocol' if a.command == 'prepare' else 'runtime'
    try:
        getattr(importlib.import_module('.' + module, __package__), a.command)(a)
    except (ValueError, FileNotFoundError) as e:
        print('Stopped: ' + str(e), file=sys.stderr, flush=True)
        sys.exit(2)


if __name__ == '__main__':
    main()
