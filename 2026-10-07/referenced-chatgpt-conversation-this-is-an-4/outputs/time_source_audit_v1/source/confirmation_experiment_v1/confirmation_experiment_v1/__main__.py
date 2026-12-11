"""Staged CLI: no module imports a model until replay or inference is requested."""
import argparse
from pathlib import Path


def main():
    p = argparse.ArgumentParser(description='Frozen three-model independent-recording confirmation; no training')
    sub = p.add_subparsers(dest='command', required=True)
    q = sub.add_parser('inspect-zip', help='ZIP directory size/space inspection; no decompression')
    q.add_argument('--zip',required=True); q.add_argument('--output',required=True)
    q = sub.add_parser('extract-db', help='Safely extract DB files only; CRC and disk checks')
    q.add_argument('--zip',required=True); q.add_argument('--data-root',required=True); q.add_argument('--output',required=True)
    q = sub.add_parser('inventory', help='Read-only metadata; exclude old recordings and lock candidate order')
    q.add_argument('--data-root',required=True); q.add_argument('--audit',required=True); q.add_argument('--output',required=True)
    q.add_argument('--size',type=int,default=100); q.add_argument('--seed',type=int,default=20261001)
    q.add_argument('--max-candidates-per-recording',type=int,default=100)
    q = sub.add_parser('export-assets', help='LOCAL original environment: package the exact predictors/maps/one old scene')
    q.add_argument('--audit',required=True); q.add_argument('--output',required=True)
    q.add_argument('--map-root',default='/home/thsxw/Wayformer-Nuplan-dataset/maps')
    q.add_argument('--sdk-root'); q.add_argument('--pools')
    q = sub.add_parser('unpack-assets',help='SERVER: safely unpack portable assets and verify every exported hash')
    q.add_argument('--archive',required=True); q.add_argument('--output',required=True)
    q = sub.add_parser('configure',help='SERVER: relocate model paths; clear all old result reuse')
    q.add_argument('--assets',required=True); q.add_argument('--output',required=True)
    q = sub.add_parser('extract-pools',help='Native preprocessing only; no prediction or fitted selector')
    q.add_argument('--plan',required=True); q.add_argument('--project',required=True)
    q.add_argument('--map-root',required=True); q.add_argument('--map-version',default='nuplan-maps-v1.0')
    q.add_argument('--output',required=True)
    q = sub.add_parser('freeze-panel',help='Lock exactly 100 scenes from 100 new parent recordings')
    q.add_argument('--plan',required=True); q.add_argument('--pools',required=True); q.add_argument('--output',required=True)
    q.add_argument('--model-seed',type=int,default=20260930)
    for name in ('replay','run','replay-worker','infer-worker'):
        q = sub.add_parser(name,help='Old-scene replay' if 'replay' in name else 'Fresh exact r1 with isolated model workers')
        q.add_argument('--config',required=True); q.add_argument('--output',required=True); q.add_argument('--device',default='cuda:0')
        if 'worker' in name:q.add_argument('--model',required=True,choices=('skillformer_v3','skillformer_v2','direct_wayformer'))
        if name in ('run','infer-worker'):
            q.add_argument('--panel',required=True); q.add_argument('--pools',required=True); q.add_argument('--replay-gate',required=True)
    for name in ('summarize','progress'):
        q = sub.add_parser(name,help='Verify persisted results and report fixed estimands' if name=='summarize' else 'Verified completion counts')
        q.add_argument('--panel',required=True); q.add_argument('--pools',required=True); q.add_argument('--results',required=True)
        if name=='summarize':q.add_argument('--config',required=True); q.add_argument('--output',required=True)
    q = sub.add_parser('backup',help='Package confirmation records/pools/gains, without models or raw databases')
    q.add_argument('--workspace',required=True); q.add_argument('--output',required=True)
    args = p.parse_args()
    dispatch = {'inspect-zip':('data','inspect_zip'),'extract-db':('data','extract_db'),
        'inventory':('data','inventory'),'export-assets':('assets','export_assets'),
        'unpack-assets':('deployment','unpack'),'configure':('deployment','configure'),
        'extract-pools':('extract','extract_pools'),'freeze-panel':('extract','freeze_panel'),
        'replay':('run','replay'),'replay-worker':('run','replay_worker'),
        'run':('run','run'),'infer-worker':('run','infer_worker'),
        'summarize':('analysis','summarize'),'progress':('analysis','progress'),
        'backup':('backup','backup')}
    import importlib
    module, function = dispatch[args.command]
    getattr(importlib.import_module('.'+module,__package__),function)(args)


if __name__=='__main__':main()
